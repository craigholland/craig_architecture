"""Read and check repository documents without executing their contents."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import date
import json
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml


CLASSES = {
    "authoritative": ("Purpose", "Scope", "Binding Decisions", "Constraints", "Non-Goals", "Related Artifacts"),
    "planning": ("Objective", "Inputs", "Proposed Work", "Sequencing", "Risks And Unknowns", "Exit Criteria", "Related Artifacts"),
    "reviews": ("Context", "Content", "Notes Or Findings", "Related Artifacts"),
    "exploratory": ("Context", "Content", "Notes Or Findings", "Related Artifacts"),
    "releases": ("Context", "Content", "Notes Or Findings", "Related Artifacts"),
}
CONTENT = {c: ("authoritative_content" if c == "authoritative" else "planning_content" if c == "planning" else "general_content") for c in CLASSES}
FIELDS = {"id", "title", "summary", "doc_class", "template_refs", "status", "created", "last_reviewed", "owners", "tags", "related", "supersedes"}
IGNORED = {".git", ".venv", "__pycache__", "node_modules", ".pytest_cache"}
STATES = {"draft", "active", "superseded", "archived"}
LOCAL_SECTIONS = {"Architectural Rules", "Allowed Dependencies", "Public API / Key Exports", "File Index", "Known Gaps / Future-State Notes", "Cross-Folder Contracts", "Verification Contract", "Verification Evidence"}
LEGACY = re.compile(r"\b(?:old\s+coots|oldcoots|simba|context[ -]atlas|koios[ _]cold|multi-agent\s+environment|multiagent_environment)\b", re.I)


class DocumentError(ValueError):
    pass


class UniqueSafeLoader(yaml.SafeLoader):
    """Safe YAML 1.1 loading with duplicate mapping keys rejected."""

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        result = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                if key in result:
                    raise DocumentError(f"duplicate YAML key: {key}")
                result[key] = self.construct_object(value_node, deep=deep)
            except TypeError as exc:
                raise DocumentError("YAML mapping keys must be scalar") from exc
        return result


@dataclass
class Document:
    path: Path
    meta: dict
    body: str
    visible: str

    @property
    def native(self):
        return "template_id" in self.meta


def visible_markdown(body: str) -> str:
    """Ignore fenced code; an inner shorter fence cannot close an outer fence."""
    lines, opened = [], None
    for line in body.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if opened:
            if match and match[1][0] == opened[0] and len(match[1]) >= opened[1] and not match[2].strip():
                opened = None
            lines.append("")
        elif match:
            opened = (match[1][0], len(match[1]))
            lines.append("")
        else:
            lines.append(line)
    if opened:
        raise DocumentError("unclosed Markdown code fence")
    return "\n".join(lines)


def read_document(path: Path) -> Document:
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        raise DocumentError("missing YAML front matter")
    try:
        meta = yaml.load(match[1], Loader=UniqueSafeLoader)
    except yaml.YAMLError as exc:
        raise DocumentError(f"invalid safe YAML: {exc}") from exc
    if not isinstance(meta, dict) or any(not isinstance(k, str) for k in meta):
        raise DocumentError("front matter must be a string-keyed mapping")
    body = text[match.end():]
    return Document(path, meta, body, visible_markdown(body))


def markdown_paths(root: Path):
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED)
        for name in sorted(files):
            if name.endswith(".md"):
                yield Path(base) / name


def anchors(text: str) -> set[str]:
    used, result = Counter(), set()
    for heading in re.findall(r"^#{1,6} (.+?)\s*#*\s*$", text, re.M):
        base = re.sub(r"[^\w\- ]", "", re.sub(r"<[^>]*>", "", heading).lower()).replace(" ", "-")
        key = base if not used[base] else f"{base}-{used[base]}"
        used[base] += 1
        result.add(key)
    result.update(re.findall(r"\bid=[\"']([^\"']+)[\"']", text))
    return result


def link_targets(visible: str) -> list[str]:
    # Supported forms: inline links/images (angle-wrapped paths allowed), reference
    # definitions and explicit reference uses. Fenced examples are already removed.
    text = re.sub(r"`+[^`\n]*`+", "", visible)
    definitions = dict((" ".join(k.lower().split()), v) for k, v in re.findall(r"^ {0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+)", text, re.M))
    targets = list(definitions.values())
    for label, key in re.findall(r"\[([^\]]+)\]\[([^\]]*)\]", text):
        key = " ".join((key or label).lower().split())
        if key not in definitions:
            raise DocumentError(f"undefined reference link: {key}")
    for match in re.finditer(r"\]\(", text):
        start, pos, depth = match.end(), match.end(), 1
        angle = text[start:start + 1] == "<"
        if angle:
            end = text.find(">", start + 1)
            if end < 0:
                raise DocumentError("unclosed angle-wrapped link")
            targets.append(text[start + 1:end])
            continue
        while pos < len(text) and depth:
            if text[pos] == "\\":
                pos += 2
                continue
            if text[pos] == "(":
                depth += 1
            elif text[pos] == ")":
                depth -= 1
            pos += 1
        if depth:
            raise DocumentError("unclosed inline link")
        target = text[start:pos - 1].strip().split(' "', 1)[0].split(" '", 1)[0]
        targets.append(target)
    return [t.strip("<>") for t in targets]


def catalog(documents: list[Document], root: Path) -> dict:
    rows, templates = [], []
    for doc in documents:
        m = doc.meta
        path = doc.path.relative_to(root).as_posix()
        if doc.native:
            if not isinstance(m.get("template_id"), str) or not re.fullmatch(r"[a-z][a-z0-9_]*", m["template_id"]):
                issue(p, "invalid native template ID")
            templates.append({"id": m.get("template_id"), "version": m.get("template_version"), "kind": m.get("template_kind"), "path": path})
        elif m.get("doc_class") == "authoritative" and m.get("status") == "active":
            rows.append({k: m.get(k) for k in ("id", "title", "summary", "doc_class", "status", "tags", "template_refs")} | {"path": path})
    return {"artifact_schema": "craig-architecture-catalog-v1", "governing_document": "docs/Authoritative/Identity/repository-authoring.md", "purpose": "Navigation to active authoritative documents and local templates; scope and approval still govern. This catalog is not an adoption profile.", "documents": sorted(rows, key=lambda r: r["id"]), "templates": sorted(templates, key=lambda r: (r["id"], r["version"]))}


def catalog_text(documents: list[Document], root: Path) -> str:
    return json.dumps(catalog(documents, root), ensure_ascii=False, indent=2) + "\n"


def validate(root: Path, *, check_catalog=True, allow_catalog_output=False) -> tuple[list[Document], list[str]]:
    root = root.resolve()
    docs, errors = [], []

    def issue(path, message):
        errors.append(f"{path.relative_to(root).as_posix()}: {message}")

    for path in markdown_paths(root):
        try:
            docs.append(read_document(path))
        except (DocumentError, OSError, UnicodeError) as exc:
            issue(path, str(exc))
    ids, templates = {}, {}
    for doc in docs:
        m, p = doc.meta, doc.path
        if doc.native:
            if not {"template_id", "template_kind", "template_version", "status", "supersedes"} <= m.keys():
                issue(p, "incomplete native template metadata")
            if not isinstance(m.get("template_kind"), str) or m["template_kind"] not in {"metadata", "content"} or not re.fullmatch(r"\d+\.\d+\.\d+", str(m.get("template_version", ""))):
                issue(p, "invalid template kind/version")
            key = f"{m.get('template_id')}@{m.get('template_version')}"
            if key in templates:
                issue(p, f"duplicate template identity: {key}")
            templates[key] = doc
            if m.get("template_kind") == "content" and (not isinstance(m.get("applies_to"), list) or not m["applies_to"] or any(not isinstance(c, str) or c not in CLASSES for c in m["applies_to"])):
                issue(p, "invalid template applies_to")
        else:
            if FIELDS - m.keys():
                issue(p, f"missing fields: {sorted(FIELDS - m.keys())}")
            if m.keys() - FIELDS:
                issue(p, f"unrecognized metadata fields: {sorted(m.keys() - FIELDS)}")
            ident = m.get("id")
            if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident):
                issue(p, "id must be lowercase kebab-case")
            elif ident in ids:
                issue(p, f"duplicate document ID: {ident}")
            else:
                ids[ident] = doc
            cls = m.get("doc_class")
            if not isinstance(cls, str) or cls not in CLASSES:
                issue(p, "invalid doc_class")
            elif tuple(re.findall(r"^## (.+)$", doc.visible, re.M)) != CLASSES[cls]:
                issue(p, "body sections do not match class template")
            for region, expected in (("Authoritative", "authoritative"), ("Planning", "planning"), ("Reviews", "reviews"), ("Exploratory", "exploratory"), ("Releases", "releases")):
                if region in p.relative_to(root).parts and cls != expected:
                    issue(p, f"folder/class disagreement: {region}")
            for key in ("title", "summary"):
                if not isinstance(m.get(key), str) or not m[key].strip():
                    issue(p, f"{key} must be nonempty text")
            for key in ("owners", "tags", "related", "supersedes"):
                if not isinstance(m.get(key), list) or any(not isinstance(x, str) or not x.strip() for x in m.get(key, [])):
                    issue(p, f"{key} must be a text list")
            if not m.get("owners"):
                issue(p, "owners must identify an accountable owner")
            dates = []
            for key in ("created", "last_reviewed"):
                try:
                    value = m.get(key)
                    dates.append(value if type(value) is date else date.fromisoformat(value))
                except (TypeError, ValueError):
                    issue(p, f"{key} must be an ISO date")
            if len(dates) == 2 and dates[1] < dates[0]:
                issue(p, "last_reviewed predates created")
        if not isinstance(m.get("status"), str) or m["status"] not in STATES:
            issue(p, "invalid lifecycle status")
        levels = [len(x) for x in re.findall(r"^(#{1,6}) ", doc.visible, re.M)]
        if levels.count(1) != 1:
            issue(p, "expected exactly one title")
        if any(b > a + 1 for a, b in zip(levels, levels[1:])):
            issue(p, "skipped heading level")
        if p.name == "__ai__.md" and not LOCAL_SECTIONS <= set(re.findall(r"^### (.+)$", doc.visible, re.M)):
            issue(p, "missing repository-bound local contract sections")

    for doc in docs:
        p, m = doc.path, doc.meta
        if not doc.native:
            refs = m.get("template_refs")
            if not isinstance(refs, dict) or set(refs) != {"metadata", "content"}:
                issue(p, "template_refs must separately identify metadata and content")
            else:
                for kind, ref in refs.items():
                    target = templates.get(ref) if isinstance(ref, str) else None
                    if target is None or target.meta.get("template_kind") != kind:
                        issue(p, f"unresolved {kind} template: {ref}")
                    elif kind == "content" and m.get("doc_class") not in target.meta.get("applies_to", []):
                        issue(p, "content template is inapplicable to class")
        try:
            links = link_targets(doc.visible)
        except DocumentError as exc:
            issue(p, str(exc))
            links = []
        links += m.get("related", []) if isinstance(m.get("related"), list) else []
        guide = m.get("doc_class") == "authoritative" or doc.native
        if guide and LEGACY.search(doc.body + "\n" + str(m.get("title", "")) + "\n" + str(m.get("summary", ""))):
            issue(p, "historical source-project framing in authoritative guidance")
        for link in links:
            if not isinstance(link, str):
                continue
            try:
                parsed = urlsplit(link)
            except ValueError:
                issue(p, f"malformed link: {link}")
                continue
            if parsed.scheme or parsed.netloc:
                if guide:
                    issue(p, f"external reference in authoritative guidance: {link}")
                continue  # research remote provenance is syntax-only; no network request
            target = (p.parent / unquote(parsed.path)).resolve() if parsed.path else p
            if guide and (not target.is_relative_to(root) or "studies" in target.relative_to(root).parts):
                issue(p, f"guide depends on research or external path: {link}")
            if not guide and not target.is_relative_to(root):
                continue  # optional authoring provenance must not require old checkouts
            if not target.exists():
                if not (allow_catalog_output and target == root / "catalog.json" and not parsed.fragment):
                    issue(p, f"broken local link: {link}")
            elif parsed.fragment and target.suffix == ".md":
                try:
                    if unquote(parsed.fragment) not in anchors(read_document(target).visible):
                        issue(p, f"missing local fragment: {link}")
                except DocumentError as exc:
                    issue(p, f"fragment target unreadable: {exc}")
        for previous in m.get("supersedes", []) if isinstance(m.get("supersedes"), list) else []:
            if not isinstance(previous, str):
                continue  # the metadata type error has already been reported
            target = ids.get(previous)
            if target is None and isinstance(previous, str):
                match = (p.parent / previous).resolve()
                target = next((d for d in docs if d.path == match), None)
            if target is None or target.path == p:
                issue(p, f"unresolved or self supersession: {previous}")
    if check_catalog and not errors:
        path = root / "catalog.json"
        if not path.exists() or path.read_text(encoding="utf-8") != catalog_text(docs, root):
            errors.append("catalog.json: missing or stale; run tools/docs.py catalog")
    return docs, errors


def validate_sources(root: Path) -> tuple[Counter, list[str]]:
    path = root / "docs/Planning/initial-release-source-disposition.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return Counter(), [f"source ledger unreadable: {exc}"]
    errors, seen, counts = [], set(), Counter()
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list) or not isinstance(data.get("source_sets"), list) or not isinstance(data.get("allowed_dispositions"), list):
        return counts, ["source ledger requires entries, source_sets, and allowed_dispositions lists"]
    if data.get("artifact_schema") != "craig-architecture-source-disposition-v1":
        errors.append("unsupported source-disposition format")
    governing = data.get("governing_document")
    if not isinstance(governing, str) or not (path.parent / governing).is_file():
        errors.append("missing ledger governing document")
    for row in data["entries"]:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) for k in ("source_id", "repository", "path", "disposition", "rationale")) or any(not isinstance(row.get(k), list) or any(not isinstance(ref, str) for ref in row[k]) for k in ("destinations", "review_evidence")):
            errors.append("malformed source row: required identity/text/list fields")
            continue
        ident, status = row["source_id"], row["disposition"]
        if ident in seen:
            errors.append(f"duplicate source ID: {ident}")
        seen.add(ident)
        counts[status] += 1
        if status not in data["allowed_dispositions"]:
            errors.append(f"{ident}: unsupported disposition")
        if status != "unassessed" and (not row.get("rationale") or not row.get("review_evidence")):
            errors.append(f"{ident}: completed disposition lacks rationale/evidence")
        if status in {"incorporated", "split", "revised", "superseded", "project-example"} and not row.get("destinations"):
            errors.append(f"{ident}: destination required")
        for ref in row.get("destinations", []) + row.get("review_evidence", []):
            target = (root / ref.split("#", 1)[0]).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"{ident}: invalid repository-relative destination/evidence: {ref}")
    for source in data["source_sets"]:
        if not isinstance(source, dict) or not isinstance(source.get("repository"), str) or type(source.get("entry_count")) is not int:
            errors.append("malformed source-set identity/count")
            continue
        actual = sum(isinstance(r, dict) and r.get("repository") == source["repository"] for r in data["entries"])
        if actual != source["entry_count"]:
            errors.append(f"{source['repository']}: entry count mismatch")
    return counts, errors
