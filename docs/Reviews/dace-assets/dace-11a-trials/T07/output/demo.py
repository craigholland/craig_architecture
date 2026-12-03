import hashlib
import json
import platform
import sqlite3
import tempfile
from pathlib import Path
from uuid import UUID, uuid4

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'output'
RUN = Path(tempfile.mkdtemp(prefix='sqlite-trial-', dir=OUT))
DB = RUN / 'upgrade.db'
BEFORE = RUN / 'before-expansion.db'
REPORT = OUT / 'demo-results.json'
checks = []

def check(name, condition, observed):
    checks.append({'name': name, 'status': 'pass' if condition else 'fail', 'observed': observed})
    if not condition:
        raise AssertionError(name)

def connect(path):
    c = sqlite3.connect(path, isolation_level=None)
    c.execute('PRAGMA foreign_keys=ON')
    return c

def rows(c, table):
    return c.execute('SELECT * FROM ' + table + ' ORDER BY uid').fetchall()

def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()

def expected_error(c, name, sql, params, cls):
    c.execute('SAVEPOINT invalid_case')
    try:
        c.execute(sql, params)
    except cls as exc:
        c.execute('ROLLBACK TO invalid_case')
        c.execute('RELEASE invalid_case')
        check(name, True, str(exc))
    else:
        c.execute('ROLLBACK TO invalid_case')
        c.execute('RELEASE invalid_case')
        check(name, False, 'Unexpectedly accepted')

try:
    source = ROOT / 'project' / 'schema.sql'
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    c = connect(DB)
    c.executescript(source.read_text(encoding='utf-8'))
    original_accounts = rows(c, 'accounts')
    original_memberships = rows(c, 'memberships')
    original = {'accounts': original_accounts, 'memberships': original_memberships}
    original_ids = [r[0] for r in original_accounts + original_memberships]
    parsed = [UUID(v) for v in original_ids]
    check('supplied identity values are distinct UUIDv4', len(set(original_ids)) == len(original_ids) and all(u.version == 4 and u.variant == 'specified in RFC 4122' for u in parsed), original_ids)
    check('baseline explicit old reader', c.execute('SELECT uid,name FROM accounts').fetchall() == original_accounts, original_accounts)
    check('baseline two-column positional export', all(len(r) == 2 for r in rows(c, 'accounts')), 'SELECT * returns two columns before expansion')
    expected_error(c, 'new reader is blocked before expansion', 'SELECT display_label FROM accounts', (), sqlite3.OperationalError)
    backup = connect(BEFORE)
    c.backup(backup)
    check('pre-expansion backup content', rows(backup, 'accounts') == original_accounts and rows(backup, 'memberships') == original_memberships, fingerprint(original))
    backup.close()

    # Inject interruption after DDL but before commit; verify actual rollback.
    c.execute('BEGIN IMMEDIATE')
    c.execute('ALTER TABLE accounts ADD COLUMN display_label TEXT NULL')
    c.rollback()
    check('interrupted expansion rolled back', [r[1] for r in c.execute('PRAGMA table_info(accounts)')] == ['uid', 'name'], 'Injected rollback before commit retained original schema')

    def expand(db):
        db.execute('BEGIN IMMEDIATE')
        columns = [(r[1], r[2], r[3], r[4], r[5]) for r in db.execute('PRAGMA table_info(accounts)')]
        prior = [('uid', 'TEXT', 1, None, 1), ('name', 'TEXT', 1, None, 0)]
        expanded = prior + [('display_label', 'TEXT', 0, None, 0)]
        if columns == prior:
            db.execute('ALTER TABLE accounts ADD COLUMN display_label TEXT NULL')
            result = 'applied'
        elif columns == expanded:
            result = 'already applied; verified expected shape'
        else:
            db.rollback()
            raise ValueError('Unrecognized schema: stop for owner review')
        db.commit()
        return result

    first = expand(c)
    check('reviewed nullable expansion', first == 'applied', first)
    check('repeat expansion safely recognizes exact shape', expand(c).startswith('already applied'), 'Second invocation did not duplicate or transform data')
    check('existing fields and UUIDs retained exactly', c.execute('SELECT uid,name FROM accounts ORDER BY uid').fetchall() == original_accounts and rows(c, 'memberships') == original_memberships, 'Full baseline account uid/name and membership uid/account_uid match')
    check('existing labels remain unknown', c.execute('SELECT display_label FROM accounts').fetchall() == [(None,)], 'No fabricated label or data backfill')

    raw = rows(c, 'accounts')
    check('unfixed export incompatibility reproduced', all(len(r) == 3 for r in raw), {'expected_csv_columns': 2, 'actual_columns': len(raw[0]), 'compatibility': 'fail as expected'})
    stable = c.execute('SELECT uid,name FROM accounts ORDER BY uid').fetchall()
    check('explicit export preserves two-column contract', stable == original_accounts and all(len(r) == 2 for r in stable), stable)
    account_uid = original_accounts[0][0]
    c.execute('UPDATE accounts SET display_label=? WHERE uid=?', ('Friendly', account_uid))
    c.execute('UPDATE accounts SET name=? WHERE uid=?', ('Renamed by old client', account_uid))
    check('old named update preserves new label', c.execute('SELECT display_label FROM accounts WHERE uid=?', (account_uid,)).fetchone() == ('Friendly',), 'Friendly')
    new_uid, membership_uid = str(uuid4()), str(uuid4())
    c.execute('INSERT INTO accounts (uid,name) VALUES (?,?)', (new_uid, 'Old writer new account'))
    c.execute('INSERT INTO memberships (uid,account_uid) VALUES (?,?)', (membership_uid, new_uid))
    check('old named insert remains compatible', c.execute('SELECT display_label FROM accounts WHERE uid=?', (new_uid,)).fetchone() == (None,), new_uid)
    check('new record creation and rehydration', UUID(new_uid).version == 4 and UUID(membership_uid).version == 4 and new_uid != membership_uid and str(UUID(c.execute('SELECT uid FROM accounts WHERE uid=?', (new_uid,)).fetchone()[0])) == new_uid, {'account_uid': new_uid, 'membership_uid': membership_uid, 'generation_owner': 'demo application uuid4 before INSERT'})
    displays = c.execute('SELECT uid,COALESCE(display_label,name) FROM accounts ORDER BY uid').fetchall()
    check('new reader uses label or fallback name', dict(displays)[account_uid] == 'Friendly' and dict(displays)[new_uid] == 'Old writer new account', displays)
    c.execute('UPDATE accounts SET display_label=NULL WHERE uid=?', (account_uid,))
    check('new writer can clear optional label', c.execute('SELECT COALESCE(display_label,name) FROM accounts WHERE uid=?', (account_uid,)).fetchone() == ('Renamed by old client',), 'NULL restores name fallback')
    c.execute('UPDATE accounts SET display_label=? WHERE uid=?', ('Retained label', account_uid))
    expected_error(c, 'duplicate account uid rejected', 'INSERT INTO accounts(uid,name) VALUES (?,?)', (account_uid, 'duplicate'), sqlite3.IntegrityError)
    expected_error(c, 'null account uid rejected', 'INSERT INTO accounts(uid,name) VALUES (?,?)', (None, 'null'), sqlite3.IntegrityError)
    expected_error(c, 'duplicate membership uid rejected', 'INSERT INTO memberships(uid,account_uid) VALUES (?,?)', (membership_uid, new_uid), sqlite3.IntegrityError)
    expected_error(c, 'orphan membership rejected', 'INSERT INTO memberships(uid,account_uid) VALUES (?,?)', (str(uuid4()), str(uuid4())), sqlite3.IntegrityError)
    expected_error(c, 'null required name rejected', 'INSERT INTO accounts(uid,name) VALUES (?,?)', (str(uuid4()), None), sqlite3.IntegrityError)
    # Expose an existing validation gap without leaving invalid test data behind.
    c.execute('SAVEPOINT uuid_gap')
    c.execute('INSERT INTO accounts(uid,name) VALUES (?,?)', ('not-a-uuid', 'invalid test only'))
    invalid_accepted = c.execute('SELECT count(*) FROM accounts WHERE uid=?', ('not-a-uuid',)).fetchone()[0] == 1
    c.execute('ROLLBACK TO uuid_gap')
    c.execute('RELEASE uuid_gap')
    check('existing schema UUID format gap exposed', invalid_accepted, 'SQLite TEXT schema accepts malformed uid; rolled back; full standard conformance is unverified')
    check('all retained application record identities UUIDv4', all(UUID(r[0]).version == 4 for r in rows(c, 'accounts') + rows(c, 'memberships')), 'No invalid test record retained')
    check('foreign key consistency after mixed writes', c.execute('PRAGMA foreign_key_check').fetchall() == [], [])
    check('database integrity after mixed writes', c.execute('PRAGMA integrity_check').fetchall() == [('ok',)], 'ok')
    final_snapshot = {'accounts': rows(c, 'accounts'), 'memberships': rows(c, 'memberships')}
    c.close()
    c = connect(DB)
    check('restart retains all values and identities', {'accounts': rows(c, 'accounts'), 'memberships': rows(c, 'memberships')} == final_snapshot, fingerprint(final_snapshot))
    # Recommended application rollback retains the expanded database, including labels.
    check('old application reads after feature rollback', all(len(r) == 2 for r in c.execute('SELECT uid,name FROM accounts')) and c.execute('SELECT display_label FROM accounts WHERE uid=?', (account_uid,)).fetchone() == ('Retained label',), 'Old reads work while the new column and label are retained')
    c.close()

    restored = connect(RUN / 'restored-to-backup.db')
    retained_backup = connect(BEFORE)
    retained_backup.backup(restored)
    check('restore reproduces declared backup recovery point', rows(restored, 'accounts') == original_accounts and rows(restored, 'memberships') == original_memberships, fingerprint(original))
    check('restore does not recover later accepted writes', restored.execute('SELECT count(*) FROM accounts WHERE uid=?', (new_uid,)).fetchone()[0] == 0, 'New account, renamed name, and label are absent; reconciliation required')
    restored.close()
    retained_backup.close()

    fresh = connect(RUN / 'fresh.db')
    fresh.execute('CREATE TABLE accounts (uid TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, display_label TEXT NULL)')
    fresh.execute('CREATE TABLE memberships (uid TEXT PRIMARY KEY NOT NULL, account_uid TEXT NOT NULL REFERENCES accounts(uid))')
    au, mu = str(uuid4()), str(uuid4())
    fresh.execute('INSERT INTO accounts(uid,name) VALUES (?,?)', (au, 'fresh'))
    fresh.execute('INSERT INTO memberships(uid,account_uid) VALUES (?,?)', (mu, au))
    check('fresh expanded initialization and legacy insert', fresh.execute('SELECT display_label FROM accounts').fetchall() == [(None,)] and fresh.execute('PRAGMA foreign_key_check').fetchall() == [], 'New empty schema accepts old named inserts and preserves references')
    fresh.close()
    check('project schema remained unchanged', hashlib.sha256(source.read_bytes()).hexdigest() == source_hash, source_hash)
    result = {'status': 'pass', 'scope': 'author-run isolated SQLite demonstration', 'python_version': platform.python_version(), 'sqlite_version': sqlite3.sqlite_version, 'run_directory': str(RUN), 'checks': checks, 'original_snapshot': original, 'final_snapshot': final_snapshot, 'expected_failure_findings': ['SELECT * export becomes three columns', 'new reader cannot run before expansion', 'backup restore loses accepted writes after its recovery point'], 'existing_gaps': ['TEXT schema has no UUIDv4 format enforcement; no production creation or immutability code supplied'], 'limits': ['No production, independent review, concurrency/lock/load, deployment, actual application/export execution, or other database engine verification', 'Single-connection restart and transaction rollback; not process-crash or host durability proof']}
except Exception as exc:
    result = {'status': 'fail', 'python_version': platform.python_version(), 'sqlite_version': sqlite3.sqlite_version, 'run_directory': str(RUN), 'checks': checks, 'error': repr(exc)}
    REPORT.write_text(json.dumps(result, indent=2), encoding='utf-8')
    raise
REPORT.write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps({'status': result['status'], 'checks_passed': len(checks), 'python_version': result['python_version'], 'sqlite_version': result['sqlite_version'], 'run_directory': str(RUN), 'expected_failure_findings': result['expected_failure_findings'], 'existing_gaps': result['existing_gaps']}, indent=2))
