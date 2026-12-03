"""Record bounded G0 reproductions without changing repository implementation.

Run with the already installed optional fixture environment. Writes only the
explicit evidence output and newly created disposable directories/databases.
These observations supplement the preserved ChatGPT findings; they are author
verification, not a retroactive independent review or a corrective patch.
"""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from uuid import uuid4

from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from guide_fixture.adapters import MemoryStore
from guide_fixture.application import create_request
from guide_fixture.domain import Request, RequestNote
from guide_fixture.domain.errors import PersistenceFailure
from guide_fixture.orm import Base, RequestNoteRow, RequestRow
from guide_fixture.repositories import SqlAlchemyRequestStore
from guide_fixture.transactions import SqliteTransaction


def main():
    """Write exact local observations and the malformed-template CLI failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    result = {'subject': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root).decode().strip(), 'observations': {}}
    memory = MemoryStore()
    first, second = create_request(memory, 'same-reference'), create_request(memory, 'same-reference')
    result['observations']['R01'] = {'memory_accepts_duplicate_natural_reference': first.uid != second.uid and len(memory.rows) == 2,
        'meaning': 'MemoryStore permits duplicate business references while ORM storage has a separate uniqueness constraint; the shared capability wording is insufficiently precise about the substitution boundary.'}
    request = Request(uuid4(), 'x' * 81)
    note = RequestNote(uuid4(), request.uid, 'x' * 201)
    result['observations']['R03'] = {'native_reference_length_accepted': len(request.reference), 'mapped_reference_length': RequestRow.__table__.c.reference.type.length,
        'native_note_length_accepted': len(note.text), 'mapped_note_length': RequestNoteRow.__table__.c.text.type.length,
        'meaning': 'Native validation accepts values beyond the mapping lengths; SQLite does not establish enforcement of VARCHAR lengths on other dialects.'}
    engine = create_engine('sqlite://')
    try:
        Base.metadata.create_all(engine)
        uid = uuid4()
        with engine.begin() as connection:
            connection.execute(RequestRow.__table__.insert().values(uid=uid, reference='corrupt-status', status='unexpected'))
        session = Session(engine, autobegin=False)
        try:
            with SqliteTransaction(session).transaction(read_only=True):
                SqlAlchemyRequestStore(session).load(uid)
        except Exception as exc:
            result['observations']['R04'] = {'raised_type': type(exc).__name__, 'is_application_persistence_failure': isinstance(exc, PersistenceFailure), 'message': str(exc)}

        class LoseAckAndFailClose(Session):
            def commit(self):
                super().commit()
                raise OperationalError('COMMIT', {}, RuntimeError('injected lost acknowledgement'))

            def close(self):
                super().close()
                raise OperationalError('CLOSE', {}, RuntimeError('injected cleanup failure'))

        session = LoseAckAndFailClose(engine, autobegin=False, expire_on_commit=False)
        try:
            with SqliteTransaction(session).transaction():
                created = create_request(SqlAlchemyRequestStore(session), 'lost-ack-and-close')
        except Exception as exc:
            chain = []
            current = exc
            while current is not None and len(chain) < 8:
                chain.append({'type': type(current).__name__, 'outcome_unknown': getattr(current, 'outcome_unknown', None)})
                current = current.__context__
            with engine.connect() as connection:
                retained = connection.execute(RequestRow.__table__.select().where(RequestRow.uid == created.uid)).first() is not None
            result['observations']['R02'] = {'raised_type': type(exc).__name__, 'is_application_persistence_failure': isinstance(exc, PersistenceFailure),
                'raised_outcome_unknown': getattr(exc, 'outcome_unknown', None), 'exception_context_chain': chain, 'record_committed_despite_failure': retained,
                'meaning': 'The close exception supersedes the outcome-unknown PersistenceFailure at the public boundary; context retains it but the raised type/flag contract no longer does.'}
        finally:
            Session.close(session)
    finally:
        engine.dispose()
    with TemporaryDirectory(prefix='dace-r06-') as name:
        directory = Path(name)
        (directory / 'bad-template.md').write_text('---\ntemplate_id: invalid-template-id\ntemplate_kind: metadata\ntemplate_version: 1.0.0\nstatus: active\nsupersedes: []\n---\n# Invalid native identity\n', encoding='utf-8')
        # check short-circuits when catalog.json is absent; an existing catalog
        # exercises freshness generation and reaches the latent defective branch.
        (directory / 'catalog.json').write_text('{}\n', encoding='utf-8')
        command = [sys.executable, str(root / 'tools/docs.py'), 'check', '--root', str(directory)]
        run = subprocess.run(command, cwd=root, capture_output=True, text=True)
        result['observations']['R06'] = {'command': command, 'input': (directory / 'bad-template.md').read_text(), 'existing_catalog_input': '{}\n', 'exit_code': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr,
            'mechanism': 'validate() does not reject the malformed native template_id. Catalog freshness then calls catalog(); its invalid-ID branch invokes issue(p, ...), but neither name exists in catalog scope. Python raises NameError for issue before it can evaluate p.'}
        result['observations']['R06']['expected_failure_observed'] = run.returncode != 0 and "name 'issue' is not defined" in run.stderr
        assert result['observations']['R06']['expected_failure_observed'], run.stderr
    result['observations']['R05'] = {'inspection': 'templates/project-binding.md: Record the needed facts names selected supplements but has no explicit prompts for separately selected standards, their IDs/revisions, covered record/source scope or deviations. This is a documentation completeness finding, not a reproduced runtime exception.'}
    args.output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({key: {k:v for k,v in value.items() if k not in ('stderr','stdout','input','command')} for key,value in result['observations'].items()}, indent=2))


if __name__ == '__main__':
    main()
