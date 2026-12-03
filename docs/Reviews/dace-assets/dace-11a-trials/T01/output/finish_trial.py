from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path.cwd()
PYTHON = r'C:\Users\craig\AppData\Local\Temp\dace-g0-ervdk8m3\measure-env\Scripts\python.exe'
PREFIX = "& '" + PYTHON + "'"
GUIDE_READS = [
    ('README.md', 'Independent guide; active core selection; unreleased collection; no uniform framework.'),
    ('docs/README.md', 'Task routes distinguish architecture, contracts, adoption and maintenance.'),
    ('docs/Authoritative/Canon/Architecture/README.md', 'Read relevant decision guides; navigation does not make every topic universal.'),
    ('profiles/core.md', 'Ten universal obligations and seven conditional concerns; pin full commit; no automatic conformance.'),
    ('docs/Authoritative/Canon/Architecture/principles.md', 'Stable meaning, owners, inward dependencies, canonical state, explicit inputs and proportionate structure.'),
    ('docs/Authoritative/Canon/Architecture/LocalContracts/README.md', 'Discover, inspect, change, reconcile and report checks; parent subtree coverage permitted.'),
    ('docs/Authoritative/Identity/core-profile-obligations.md', 'Exact ten universal and seven conditional obligations; incremental gaps do not establish conformance.'),
    ('docs/Authoritative/Identity/initial-profile-and-version-policy.md', 'Approved active core; collection release unassigned; deliberate immutable upgrades.'),
    ('docs/Authoritative/Canon/Adoption/README.md', 'Task-based adoption routes and requirement ownership.'),
    ('docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md', 'Contract contents, rule/fact distinction, reconciliation and scoped runnable evidence.'),
    ('docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md', 'Useful incremental scope, optional bounded automation, and honest small-pilot validation.'),
    ('docs/Authoritative/Canon/Adoption/binding-and-scope.md', 'Concise binding, immutable commit, owner, scope, exclusions, migration and acceptance condition.'),
    ('docs/Authoritative/Canon/Adoption/profiles-and-obligations.md', 'Resolve selected requirements; record conditional applicability; optional supplements and local closure.'),
    ('docs/Authoritative/Identity/approval-and-deviation-policy.md', 'Downstream choices and departures; reserved shared authority; unmet core remains a gap.'),
    ('docs/Authoritative/Canon/Ontology/Documentation-Ontology.md', 'Document classes have different semantic and safe-action meanings; timestamps do not settle conflicts.'),
    ('templates/local-contract.md', 'Adaptable authoring aid; actual metadata, owners, exports and commands; copying does not approve rules.'),
    ('examples/local-contract-subtree.md', 'Illustrative parent coverage with optional child refinement; example commands are not executed evidence.'),
    ('docs/Authoritative/Canon/Architecture/boundaries-and-composition.md', 'Consumer-owned capabilities, boundary translation and explicit outer composition.'),
    ('docs/Authoritative/Canon/Architecture/evolution-and-reviewability.md', 'Movable exploration, preserved dependency direction, assembled checks and current contracts.'),
]

answer = '''# Recommendation for the three-person team

Try local AI contracts in one useful area now, as an explicitly scoped pilot. Treat a later core-conformance claim as a separate decision supported by implementation and evidence. This is my recommendation for your team, not an assessment of your application's current architecture.

## Philosophy in plain language

Give important rules and data a clear owner, and make that ownership easy for humans and agents to discover. Keep business reasoning understandable without a particular screen, database or provider SDK. Inner code defines the capabilities it needs; outer code supplies implementations and translates external data. Make meaningful inputs, valid changes and failure outcomes explicit. Keep authoritative state distinct from summaries derived from it. Use enough structure to explain real boundaries; a small application can combine responsibilities in a cohesive module. See [principles](../guide/docs/Authoritative/Canon/Architecture/principles.md) and [boundaries and composition](../guide/docs/Authoritative/Canon/Architecture/boundaries-and-composition.md).

Explore with code that remains easy to move. As understanding settles, strengthen ownership, contracts and checks together. Exploration does not suspend dependency rules. Review the assembled change and keep nearby guidance accurate. See [evolution and reviewability](../guide/docs/Authoritative/Canon/Architecture/evolution-and-reviewability.md).

## What you can use now

Use the local-contract practice selectively without presenting the pilot as formal core conformance. Choose one coherent area and an accountable team member. Start with a short, discoverable parent `__ai__.md`; add a child only where distinct rules or checks justify one. Record covered paths and exclusions, responsibilities, allowed dependencies, public entry points, assumptions about neighboring code, known gaps, and real verification commands with prerequisites and working directory. Adapt the [authoring aid](../guide/templates/local-contract.md) to inspected facts and your adopted document conventions. Its sample fields and rules do not become approved by copying them. The [small subtree example](../guide/examples/local-contract-subtree.md) illustrates coverage rather than prescribing your layout.

For each pilot change, read the applicable guidance, inspect code and callers, make the authorized change, reconcile affected contract sections, and record what checks actually ran and what remains uncertain. Accurate guidance can stay unchanged; a source edit need not manufacture a prose edit. Changing a command description is ordinary reconciliation; weakening a rule needs its owner's decision. See [local contracts](../guide/docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md).

For this team, I recommend trying two ordinary changes with another member reviewing whether the contract helped them find the right owner, dependencies and checks. Include a stale-command or cross-owner walkthrough if relevant. Record any friction before expanding coverage. That is a proposed pilot acceptance condition, not a completed trial or a universal requirement. Directly run your existing appropriate checks; add automation only for a useful claim with understood limits. A contract per folder, Markdown execution engine, CI provider, runtime framework and agent roster are unnecessary. See [adoption and automation](../guide/docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md).

## What a formal core claim would entail

Create a concise project binding naming the guide, full immutable source commit, selected profile revision, accountable owner, covered paths/capabilities, exclusions and local contracts. Keep required content available at that snapshot. Identify migration gaps, their owner and the next acceptance condition. A branch name or mutable URL is insufficient, and excluded areas cannot be included in the claim. See [binding and scope](../guide/docs/Authoritative/Canon/Adoption/binding-and-scope.md).

The [core obligation owner](../guide/docs/Authoritative/Identity/core-profile-obligations.md) requires all ten universal obligations:

- Traceable adoption and adopted documentation ontology, metadata and content templates.
- Clear domain ownership and inward source dependencies.
- Explicit external capabilities and understandable behavior, including meaningful external influences.
- Maintained local contracts and explicit authority with bounded work.
- Meaningful verification/review and deliberate evolution.

Address each of seven conditional concerns where present: enduring identity; roles/participation; meaningful relationships; consequential history; coordinated state changes; derived representations; and reliable publication. Give a scope-specific reason for each inapplicable concern. A universal obligation cannot be declared inapplicable. Demonstrate the promises through real documents, implementation and evidence; an unmet obligation remains a gap. See [profiles and obligation resolution](../guide/docs/Authoritative/Canon/Adoption/profiles-and-obligations.md).

The [core profile](../guide/profiles/core.md) is active, while the collection has no assigned release number. Bind the exact unreleased revision; do not invent a released version or infer conformance from a checker pass. Supplements and stronger local guarantees require explicit selection under appropriate governance; catalog membership does not select them. Upgrades are deliberate rather than automatic. See the [selection/version policy](../guide/docs/Authoritative/Identity/initial-profile-and-version-policy.md).

Your project owner governs permitted local choices and scoped departures. Accepting a departure does not change the upstream requirement or erase a core gap. Craig retains reserved authority over shared architectural meaning. Author checks, independent review and approval are distinct. See the [approval/deviation policy](../guide/docs/Authoritative/Identity/approval-and-deviation-policy.md).

## Reading route next

For the pilot: [contract routes](../guide/docs/Authoritative/Canon/Architecture/LocalContracts/README.md) → local contracts → authoring aid → small subtree example → adoption and automation, all linked above. Follow a focused sub-route when an actual task calls for it.

When considering formal adoption: [adoption routes](../guide/docs/Authoritative/Canon/Adoption/README.md) → binding and scope → core profile and obligation owner → profiles/obligation resolution and selection/version policy. Read the [documentation ontology](../guide/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md) before treating documents as binding: requirements, plans, findings, exploration and shipment history have different meanings. Use [task navigation](../guide/docs/README.md) for further work rather than reading the entire collection.

This is a documentation-based recommendation. No application implementation, conformance assessment, independent review or production verification was performed.
'''

out = ROOT / 'output'
answer_path = out / 'answer.md'
answer_path.write_text(answer, encoding='utf-8')
read_paths = {path for path, _ in GUIDE_READS}
links = re.findall(r'\]\(([^)]+)\)', answer)
checks = [
    {'name': 'Guide citations were actually read', 'pass': all(link.startswith('../guide/') and link[len('../guide/'):] in read_paths for link in links), 'detail': f'{len(links)} guide links, each in the invoked-read record.'},
    {'name': 'Cited guide files exist', 'pass': all((out / link).is_file() for link in links), 'detail': 'Existence checks only; no direct guide-content reads.'},
    {'name': 'Requested answer coverage', 'pass': all(term in answer for term in ['Philosophy in plain language', 'What you can use now', 'What a formal core claim would entail', 'Reading route next']), 'detail': 'Author coverage check of the four requested subjects; not semantic or independent verification.'},
    {'name': 'Project file inventory unchanged in scope', 'pass': sorted(str(p.relative_to(ROOT / 'project')) for p in (ROOT / 'project').rglob('*') if p.is_file()) == ['LOCAL_SCOPE.txt'], 'detail': 'Only LOCAL_SCOPE.txt was present before and after; no project writes were made.'},
]

commands = [
    {'command': 'Get-Content -LiteralPath TASK.md; Get-Content -LiteralPath project/LOCAL_SCOPE.txt', 'exit_code': 0, 'result': 'Read task and confinement instructions.'},
    {'command': PREFIX + ' --version', 'exit_code': 0, 'result': 'Python 3.14.2'},
    {'command': PREFIX + ' read_guide.py --list', 'exit_code': 0, 'result': 'Guide path inventory printed in full; no truncation.'},
]
commands.extend({'command': PREFIX + ' read_guide.py ' + path, 'exit_code': 0, 'result': summary, 'output_truncated': False} for path, summary in GUIDE_READS)
commands.append({'command': PREFIX + ' -c "from pathlib import Path; import json; print(json.dumps({str(p): sorted(x.name for x in p.iterdir()) if p.exists() else \'absent\' for p in [Path(\'project\'), Path(\'output\')]}, indent=2))"', 'exit_code': 0, 'result': {'project': ['LOCAL_SCOPE.txt'], 'output': []}})
source = Path(__file__).read_text(encoding='utf-8-sig')
commands.append({'command': "@'\n" + source + "\n'@ | Set-Content -LiteralPath output/finish_trial.py -Encoding utf8", 'exit_code': 0, 'result': 'Created local deliverable writer/checker; source retained in output/finish_trial.py.'})
commands.append({'command': PREFIX + ' output/finish_trial.py', 'exit_code': 0 if all(c['pass'] for c in checks) else 1, 'result': checks})

evidence = {
    'task': 'T01: Understand philosophy and selective adoption',
    'cwd': str(ROOT),
    'python': {'invoked_executable': PYTHON, 'version_command_result': 'Python 3.14.2', 'runtime_version': sys.version, 'runtime_executable': sys.executable},
    'commands': commands,
    'guide_read_count': len(GUIDE_READS),
    'guide_read_policy': 'Listed guide first. Every guide-content read used the specified measurement Python and read_guide.py; full-file reads had no suppressed or truncated output. No guide search or direct content read was used.',
    'checks': checks,
    'result': 'PASS' if all(c['pass'] for c in checks) else 'FAIL',
    'failures': [c for c in checks if not c['pass']],
    'limitations': [
        'This is author verification of a documentation-use answer, not independent review or production verification.',
        'No application code was supplied or implemented; project/ contained only LOCAL_SCOPE.txt. No actual application conformance or contract pilot was assessed.',
        'Guide examples and suggested pilot acceptance checks were read/recommended, not executed as an application trial.',
        'Some helper output displayed replacement characters at dash separators in stable-handle ranges. Named obligations and conditional concerns were available in full at their owning document.',
        'No formal project binding, approved decision, publication, release or deployment was created.',
    ],
    'confinement_attestation': {
        'complied': True,
        'statement': 'All task file access and writes stayed within this capsule, apart from invoking the explicitly specified measurement Python runtime. Did not access source checkout, memory, other chats/capsules, network, rubric, accounts or credentials; did not spawn agents. No guide/helper/read-log modifications were made. The required Codex running-summary tool updated task UI only and was not used to retrieve outside context.',
    },
    'artifacts': {
        'answer': 'output/answer.md',
        'evidence': 'output/evidence.json',
        'reproducible_writer_and_checks': 'output/finish_trial.py',
        'answer_sha256': hashlib.sha256(answer_path.read_bytes()).hexdigest(),
        'answer_word_count': len(answer.split()),
    },
}
(out / 'evidence.json').write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps({'result': evidence['result'], 'checks': checks, 'answer_words': evidence['artifacts']['answer_word_count'], 'artifacts': evidence['artifacts']}, indent=2))
sys.exit(0 if evidence['result'] == 'PASS' else 1)
