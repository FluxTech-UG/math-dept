"""Ledger invariants I1 to I23.

Run: `python -m mdept.check [--root PATH] [--run-counterexamples] [--family] [--lean]`
or, scoped: `python -m mdept.check --entry MD_0007 [--entry MD_0008 ...]`

A violation names the invariant, the offending path, and the offending field.
A run reports every failing invariant: `run()` goes on past each failure and
raises one `CheckError` carrying them all, one per line, in invariant order.
Within an invariant, most stop at their first violation. Eight collect: I15
(consumer citations), I20 (the sorry fence), I21 (unlisted citations) and
I23 (public text) report every violation, I7 every failing anchor, I13 every
failing request, I14 every failing entry and Outcome id, and I22 every entry
whose fidelity is stale, each by its first violation. There is no warnings tier and no
partial pass. Notices are informational: I9b's and I7's text-anchor notices
also land in `ledger/INDEX.md` section 7, and I15 reports a stale citation in a
consumer `repos.yaml` marks `retired` as a notice. With `--family`, a failure
`repos.yaml` declares in its `baseline` as consumer-owned is a `baseline:`
notice, and a declared item that no longer fails is a failure
(`apply_baseline`). The CLI prints notices on a
failing run too, starts every failing line with `FAIL `, and ends a failing run
on one count line, `FAIL total 25: I7 1, I15 24` (`failure_report`).

Modes:

- plain, the default: everything that needs only this repo's markdown.
- `--run-counterexamples`: additionally executes each counterexample artifact
  and requires its witness to verify.
- `--family`: additionally resolves sibling repos through `repos.yaml`. A repo
  listed there and absent from disk fails; it never skips.
- `--lean`: additionally reads `audit/latest.json` and checks formal pointers,
  axioms, and statement hashes against it. A stale audit fails.
- `--entry ID` (repeatable): the scoped run, one prover's gate while other
  sessions work in the same checkout. Every invariant runs over the named
  entries only. The invariants that walk the tree (I6 orphan artifacts, I11
  extracts, I12 references, I17 prose, I19 role lines, I20 the sorry fence)
  consider only the files that belong to a named entry: a stem that is the ID
  or starts with the ID and an underscore, or a path the entry names in
  `evidence`, `formal.file` or `source`. Another entry's files are ignored,
  tracked or untracked; a file on an entry surface that belongs to no entry of
  either ledger is still reported, since only the running session can own it.
  I13 and I14 check the requests that name a scoped entry. I16 (the generated
  views, rendered from the whole ledger) is skipped and left to the full run,
  and so is I23 (public text, which reads every file). The private repo's run
  skips I23 too: it guards what the public repo publishes. `--entry` excludes `--family` and `--lean`, which read the whole family and
  a digest over every Lean source.

Two scoping decisions worth knowing before reading the code:

- I12 scans the surfaces that make claims about entries (the ledger, proofs,
  counterexample notes, the bibliography, and on the private side triage,
  inbox and sources). It does not scan instructional prose (`docs/`, `README.md`,
  `CLAUDE.md`, the skills), where an ID like MD_0007 is an illustration, nor the
  templates, whose placeholder IDs are the point. I21 is the mirror of it
  pointed outward: it scans a listed consumer's own files, where an ID is a
  reliance rather than an illustration.
- HTML comments are stripped before any token scan, which is what makes a
  commented-out example in `bibliography.md` legal.
- The private repo's full run (plain or `--family`) also walks the public
  sibling's entries through I8 and I9a, and its reference surfaces through
  I12, resolving through both ledgers. The public run reads an ID it holds no
  entry for as held (`family.held`), so this is where a public link to an ID in
  neither ledger, or to a merged private entry, fails. A failure there names
  the file as `public sibling <path>`. A scoped run leaves the sibling out, as
  it leaves out every file that is not its entries'.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

from . import CheckError, ConfigError
from . import anchors
from . import audit as audit_mod
from . import config, parse, schema
from . import family as family_mod
from . import release as release_mod
from .comments import COMMENTS_DIR

#: Surfaces I12 scans for MD_#### and MDR: tokens.
REFERENCE_SURFACES = (
    "ledger",
    "proofs",
    "counterexamples",
    "bibliography.md",
    "triage",
    "inbox",
    "sources",
)

#: Markdown that records someone's words verbatim: the tracker comments `mdept.comments`
#: files. A quote keeps its punctuation and the IDs its writer typed, so neither I12 nor
#: I17 reads these folders.
QUOTED_SURFACES = (COMMENTS_DIR,)

#: Markdown outside the em-dash sweep. `tests/fixtures` carries a deliberate
#: violation as a test case. `docs/MAP.md` is swept like any other doc; an em
#: dash there comes from a source docstring, which is where it is fixed.
EM_DASH_EXCLUDE = ("tests/fixtures", *QUOTED_SURFACES)

#: Docs whose line 2 must be a role line. `docs/MAP.md` is generated by a tool
#: that owns its own header.
ROLE_LINE_SURFACES = ("docs", "proofs", "triage")

#: I23 reads every tracked or new (untracked, not ignored) text file for these words, in any case: the names of the private
#: working setup of the machine this repo is worked on, which public text never
#: carries. The list lives here alone, so this file is exempt by path, and so is
#: `tests/fixtures`, whose I23 case plants one of the words on purpose.
PRIVATE_MACHINERY = (
    ".fluxtech-outside",
    "dangerouslyDisableSandbox",
    "sandbox-hatch-gate",
    "bash-shape-guard",
    "fluxtech-meta",
    "mirror install-guards",
    "install-checkout",
    "permission-triage",
    "guardrail/inbox",
    "cache-keeper",
)
PUBLIC_TEXT_EXEMPT = ("mdept/check.py", "tests/fixtures")
#: I23 also reads the repo's code, skills and documents for a statement number with no
#: entry in this ledger: an unreleased entry's number written into tooling text. Ledger
#: entries, proofs, Lean files and counterexamples cite unreleased siblings on purpose and
#: are not read for it, and `docs/MAP.md` is generated from them. The sample numbers the
#: documents use as their examples, MD_0000 to MD_0009, pass.
PUBLIC_ID_SURFACES = ("mdept", "scripts", ".claude", "docs", "tests", "CLAUDE.md", "README.md")
PUBLIC_ID_EXEMPT = ("docs/MAP.md",)
PUBLIC_ID_SAMPLE_MAX = 9
_PUBLIC_ID_RE = re.compile(r"MD_(\d{4})(?!\d)")

STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")


def violation(invariant: str, path, field_name: str, message: str) -> str:
    """One violation line: the invariant, the offending path and field, and what is wrong."""
    return f"{invariant}: {path}: field '{field_name}': {message}"


def fail(invariant: str, path, field_name: str, message: str) -> None:
    raise CheckError(violation(invariant, path, field_name, message))


def collected(violations: list[str]) -> CheckError:
    """Every violation found, one per line in the order found, as one error."""
    return CheckError("\n".join(violations))


@contextmanager
def recording(violations: list[str]):
    """Record a `CheckError` raised in the block into `violations` and carry on.

    A loop that wraps each item's checks in this reports the first violation of
    every item, not only of the first failing one. The raise still ends that
    item's block, which is what keeps a later line from dereferencing the value
    a failed check found missing.
    """
    try:
        yield
    except CheckError as exc:
        violations.append(str(exc))


@dataclass
class Context:
    root: Path
    kind: str
    entries: list
    by_id: dict
    bibliography: dict
    requests: list
    run_counterexamples: bool
    family: bool
    lean: bool
    consumers: dict | None = None
    sibling: Path | None = None
    audit: dict | None = None
    notices: list = field(default_factory=list)
    scope: frozenset | None = None
    all_entries: list = field(default_factory=list)
    baseline: list = field(default_factory=list)
    _sibling_entries: list | None = field(default=None, repr=False)
    _sibling_root: Path | None = field(default=None, repr=False)
    _family_by_id: dict | None = field(default=None, repr=False)
    _resolve: object = field(default=None, repr=False)

    @property
    def private(self) -> bool:
        return self.kind == "private"

    @property
    def scoped(self) -> bool:
        return self.scope is not None

    def owns(self, path) -> bool:
        """True when `path` belongs to an entry in scope (always, unscoped).

        A file belongs to an entry when its stem is the entry's ID or starts
        with the ID and an underscore (`triage/MD_0007.md`,
        `counterexamples/MD_0007_slug.py`, `MathDeptPrivate/Conjectures/MD_0007.lean`),
        or when the entry names it in `evidence`, `formal.file` or, for its
        source extract, `source`.
        """
        if self.scope is None:
            return True
        owner = owner_id(Path(path))
        if owner is not None and owner in self.scope:
            return True
        return self.rel(path) in self._owned_paths()

    def unowned_by_any(self, path) -> bool:
        """True when no entry of either ledger claims `path` by stem or by field."""
        owner = owner_id(Path(path))
        if owner is not None and owner in self.family_by_id():
            return False
        rel = self.rel(path)
        return not any(rel in _entry_paths(e) for e in self.all_entries)

    def counts(self, path) -> bool:
        """Whether a scoped run reports on an entry-file surface's `path`.

        Unscoped, every file counts. Scoped, a file counts when it belongs to a
        named entry, or when it belongs to no entry at all (an orphan that can
        only be the running session's own); a file of another entry is left to
        that entry's own run and to the lead's full check.
        """
        return self.owns(path) or self.unowned_by_any(path)

    def checked_requests(self) -> list:
        """The requests whose lifecycle this run checks: all, or those naming an entry in scope."""
        if self.scope is None:
            return self.requests
        stems = set()
        for entry in self.entries:
            token = entry.at("provenance.stipulated_by.request")
            if token is not None:
                stems.add(schema.REQUEST_TOKEN_RE.fullmatch(token).group(1))
        return [r for r in self.requests
                if r.stem in stems or self.scope & parse.id_tokens(r.outcome())]

    def _owned_paths(self) -> set[str]:
        owned: set[str] = set()
        for entry in self.entries:
            owned |= _entry_paths(entry)
        return owned

    def rel(self, path) -> str:
        """The path relative to this repo, or `public sibling <path>` for a file of the sibling.

        The prefix is what tells a failure in the private run apart from one in
        the public repo's own run, which names the same file without it.
        """
        resolved = Path(path).resolve()
        try:
            return str(resolved.relative_to(self.root))
        except ValueError:
            pass
        if self._family_by_id is not None and self._sibling_root is not None:
            try:
                return f"public sibling {resolved.relative_to(self._sibling_root)}"
            except ValueError:
                pass
        return str(path)

    def family_by_id(self) -> dict:
        """Both ledgers' entries by ID: an ID resolves wherever it lives.

        Releasing an entry moves it to the public repo, so a consumer's citation
        of a released ID is checked against the public entry while the private
        repo is the one running the family check. Built once per run: the
        Context lives for one run, and nothing changes the ledgers under it.
        """
        if self._family_by_id is None:
            sibling = self.sibling if self.sibling is not None else config.public_root(self.root)
            if sibling is not None and Path(sibling).resolve() != self.root and (sibling / "ledger").is_dir():
                self._sibling_root = Path(sibling).resolve()
                self._sibling_entries = parse.load_entries(self._sibling_root)
            else:
                self._sibling_entries = []
            self._family_by_id = {
                e.id: e for e in [*self._sibling_entries, *(self.all_entries or self.entries)]
            }
        return self._family_by_id

    def sibling_entries(self) -> list:
        """The public sibling's entries this run also walks through I8, I9a and I12.

        Only the private repo's full run walks them: the public run imports
        nothing private, and a scoped run checks its own entries' files only.
        """
        if not self.private or self.scoped:
            return []
        self.family_by_id()
        return self._sibling_entries

    def sibling_reference_surfaces(self) -> list[Path]:
        """The public sibling's I12 surfaces, when this run walks the sibling (`sibling_entries`)."""
        if not self.sibling_entries():
            return []
        return reference_surfaces(self._sibling_root)

    def resolve(self, entry_id: str):
        """The entry an ID names, as this repo's links and references see it, or None.

        The rule is `family.resolver`'s: a private repo resolves through both
        ledgers, the public repo only through its own. The resolver is built on
        first use and kept for the run.
        """
        if self._resolve is None:
            self._resolve = family_mod.resolver(self.private, self.by_id, self.family_by_id)
        return self._resolve(entry_id)

    def held(self, entry_id: str) -> bool:
        """True when this is the public repo and the ID is unreleased (`family.held`), never a failure."""
        return family_mod.held(self.private, self.resolve, entry_id)


_OWNER_RE = re.compile(r"^(MD_\d{4})(?:_|$)")


def owner_id(path: Path) -> str | None:
    """The entry ID a file's stem names, or None."""
    match = _OWNER_RE.match(path.stem)
    return match.group(1) if match else None


def _entry_paths(entry) -> set[str]:
    """The repo-relative paths an entry claims through its own fields."""
    paths = {entry.rel}
    paths |= {item["path"] for item in entry.front.get("evidence") or []}
    formal_file = (entry.front.get("formal") or {}).get("file")
    if formal_file:
        paths.add(formal_file)
    source = entry.front.get("source")
    match = schema.BIB_TAG_RE.match(source) if isinstance(source, str) else None
    if match:
        paths.add(f"sources/{match.group(1)}_extract.md")
    return paths


# --- I1 filename = id -------------------------------------------------------


def i1_filename_is_id(ctx: Context) -> None:
    for entry in ctx.entries:
        if entry.front.get("id") != entry.path.stem:
            fail("I1 filename", ctx.rel(entry.path), "id",
                 f"front matter says {entry.front.get('id')!r}, the filename says {entry.path.stem!r}")


def _precheck_filenames(root: Path) -> None:
    for path in parse.entry_paths(root):
        if not schema.ID_RE.match(path.stem):
            fail("I1 filename", path.name, "<filename>",
                 "a ledger entry filename is MD_ plus four digits, for example MD_0007.md")


# --- I2 permanence ----------------------------------------------------------


def i2_permanence(ctx: Context) -> None:
    seen: dict[str, Path] = {}
    for entry in ctx.entries:
        if entry.id in seen:
            fail("I2 permanence", ctx.rel(entry.path), "id",
                 f"{entry.id} is already used by {ctx.rel(seen[entry.id])}; IDs are never reused")
        seen[entry.id] = entry.path
    if not ctx.family:
        return
    union = dict(seen)
    if ctx.sibling is not None:
        for entry in parse.load_entries(ctx.sibling):
            if entry.id in union:
                fail("I2 permanence", ctx.rel(union[entry.id]), "id",
                     f"{entry.id} also exists in the sibling repo at {entry.path}; "
                     "IDs are allocated across both repos")
            union[entry.id] = entry.path
    if not union:
        return
    numbers = sorted(int(mid.split("_")[1]) for mid in union)
    expected = list(range(1, len(numbers) + 1))
    if numbers != expected:
        missing = sorted(set(expected) - set(numbers))
        fail("I2 permanence", ctx.rel(ctx.root), "<union>",
             f"the union of both repos must be MD_0001..MD_{len(numbers):04d} with no gap; "
             f"missing {['MD_%04d' % n for n in missing]}")


# --- I3 schema --------------------------------------------------------------


def i3_schema(ctx: Context) -> None:
    for entry in ctx.entries:
        schema.validate_front(entry.front, ctx.rel(entry.path), ctx.kind)
        headings = list(entry.sections())
        required = schema.required_headings()
        for heading in required:
            if heading not in headings:
                fail("I3 schema", ctx.rel(entry.path), "<body>",
                     f"every entry carries a '## {heading}' section; the required sections are {list(required)}")
        plain = entry.sections().get(schema.PLAIN_WORDS_HEADING)
        if plain is None:
            continue
        if not plain.strip():
            fail("I3 schema", ctx.rel(entry.path), "<body>",
                 f"the '## {schema.PLAIN_WORDS_HEADING}' section is present but empty")
        problems = schema.plain_words_problems(entry.id, entry.status, plain)
        if problems:
            fail("I3 schema", ctx.rel(entry.path), f"## {schema.PLAIN_WORDS_HEADING}", problems[0][1])


# --- I4 status and evidence -------------------------------------------------


def i4_status_evidence(ctx: Context) -> None:
    for entry in ctx.entries:
        status = entry.status
        settled = entry.at("provenance.settled_by")
        evidence = entry.front["evidence"]
        for i, item in enumerate(evidence):
            target = ctx.root / item["path"]
            if not target.exists():
                fail("I4 status/evidence", ctx.rel(entry.path), f"evidence[{i}].path",
                     f"{item['path']} does not exist in this repo")

        if status in schema.UNSETTLED_STATUSES:
            if settled is not None:
                fail("I4 status/evidence", ctx.rel(entry.path), "provenance.settled_by",
                     f"status {status!r} is unsettled, so settled_by must be null")
        elif settled is None:
            fail("I4 status/evidence", ctx.rel(entry.path), "provenance.settled_by",
                 f"status {status!r} is settled, so settled_by is required")

        problem = schema.settled_support_problem(status, evidence, entry.at("formal.file"),
                                                 entry.front["source"])
        if problem:
            fail("I4 status/evidence", ctx.rel(entry.path), "evidence", problem)

        if status == "cited":
            if entry.front["source"] is None:
                fail("I4 status/evidence", ctx.rel(entry.path), "source",
                     "a cited entry names the bibliography tag it rests on")
            _require_how(ctx, entry, settled)
        elif status == "proven-formal":
            if entry.at("formal.decl") is None:
                fail("I4 status/evidence", ctx.rel(entry.path), "formal.decl",
                     "a proven-formal entry points at the Lean declaration that proves it")
            _require_how(ctx, entry, settled)
        elif status == "proven-informal":
            expected = f"proofs/{entry.id}.md"
            problem = schema.settling_evidence_problem(entry.id, status, evidence)
            if problem:
                fail("I4 status/evidence", ctx.rel(entry.path), "evidence", problem)
            proof_text = (ctx.root / expected).read_text(encoding="utf-8")
            if "Formalization blockers" not in proof_text:
                fail("I4 status/evidence", expected, "<body>",
                     "an informal proof states what blocks its formalization "
                     "under a 'Formalization blockers' heading")
            _require_how(ctx, entry, settled)
            if settled.get("checked_by") is None:
                fail("I4 status/evidence", ctx.rel(entry.path), "provenance.settled_by.checked_by",
                     "an informal proof is only proven once a second session has checked it")
        elif status == "refuted":
            problem = schema.settling_evidence_problem(entry.id, status, evidence)
            if problem:
                fail("I4 status/evidence", ctx.rel(entry.path), "evidence", problem)
            _require_how(ctx, entry, settled)
        elif status == "merged":
            if entry.front["merged_into"] is None:
                fail("I4 status/evidence", ctx.rel(entry.path), "merged_into",
                     "a merged entry names the entry it merged into")


def _require_how(ctx: Context, entry, settled) -> None:
    how = schema.SETTLING_HOW[entry.status]
    if settled.get("how") != how:
        fail("I4 status/evidence", ctx.rel(entry.path), "provenance.settled_by.how",
             f"status {entry.status!r} requires how {how!r}, found {settled.get('how')!r}")


# --- I5 formal pointer ------------------------------------------------------


def i5_formal_pointer(ctx: Context) -> None:
    if not ctx.lean:
        return
    data = ctx.audit
    declarations = data.get("declarations") or {}
    fresh = audit_mod.sources_sha256(ctx.root)
    if data.get("sources_sha256") != fresh:
        fail("I5 formal pointer", "audit/latest.json", "sources_sha256",
             "the cached audit is stale against the Lean sources and version files on disk; "
             "run `make lean`")
    allowlist = audit_mod.read_allowlist(ctx.root)
    for entry in ctx.entries:
        decl = entry.at("formal.decl")
        if decl is None:
            continue
        lean_file = ctx.root / entry.at("formal.file")
        if not lean_file.is_file():
            fail("I5 formal pointer", ctx.rel(entry.path), "formal.file",
                 f"{entry.at('formal.file')} does not exist")
        record = declarations.get(decl)
        if record is None:
            fail("I5 formal pointer", ctx.rel(entry.path), "formal.decl",
                 f"{decl} is not in audit/latest.json; it did not compile or was renamed")
        if entry.status == "proven-formal" and ".Results." not in record["module"]:
            fail("I5 formal pointer", ctx.rel(entry.path), "formal.decl",
                 f"{decl} lives in module {record['module']}; a proven entry lives under Results/")
        permitted = set(STANDARD_AXIOMS) | {a for d, a in allowlist if d == decl}
        offending = sorted(set(record.get("axioms") or []) - permitted)
        if offending:
            fail("I5 formal pointer", ctx.rel(entry.path), "formal.decl",
                 f"{decl} depends on {offending}; add a line to audit/axiom-allowlist.txt "
                 "only with an explicit reason")
        expected_hash = audit_mod.type_hash(record["type"])
        if entry.front["statement_hash"] != expected_hash:
            fail("I5 formal pointer", ctx.rel(entry.path), "statement_hash",
                 f"the frozen statement hash does not match the compiled type of {decl}; "
                 "a changed statement is a new entry with `revises`, never an edit")


# --- I6 counterexample artifacts --------------------------------------------


def i6_counterexamples(ctx: Context) -> None:
    claimed: set[Path] = set()
    for entry in ctx.entries:
        for item in entry.front["evidence"]:
            if item["kind"] != "counterexample":
                continue
            target = ctx.root / item["path"]
            claimed.add(target.resolve())
            if target.suffix != ".py":
                fail("I6 counterexample", ctx.rel(entry.path), "evidence.path",
                     f"{item['path']} is not a Python artifact")
            if not schema.COUNTEREXAMPLE_STEM_RE.match(target.stem):
                fail("I6 counterexample", item["path"], "<filename>",
                     "a counterexample filename is MD_####_slug.py with a lower-case slug")
            if not target.stem.startswith(entry.id + "_"):
                fail("I6 counterexample", ctx.rel(entry.path), "evidence.path",
                     f"{item['path']} does not belong to {entry.id}")
            source = target.read_text(encoding="utf-8")
            if "def refute(" not in source:
                fail("I6 counterexample", item["path"], "refute",
                     "a counterexample artifact defines `def refute() -> Witness`")
            if ctx.run_counterexamples:
                from . import refute as refute_mod

                witness = refute_mod.load(target)
                if witness.entry != entry.id:
                    fail("I6 counterexample", item["path"], "Witness.entry",
                         f"the witness names {witness.entry!r}, the artifact belongs to {entry.id}")
                if not witness.verify():
                    fail("I6 counterexample", item["path"], "Witness.verify",
                         "the claim did not evaluate to False at the witness point")
    directory = ctx.root / "counterexamples"
    if directory.is_dir():
        for path in sorted(directory.glob("*.py")):
            if path.name.startswith("_"):
                continue
            if path.resolve() not in claimed and ctx.counts(path):
                fail("I6 counterexample", ctx.rel(path), "<orphan>",
                     "no ledger entry lists this artifact as evidence")


# --- I7 raised-by resolves --------------------------------------------------


def i7_raised_by(ctx: Context) -> None:
    """Every anchor is a form of the grammar, and resolves to one place.

    An entry's `provenance.raised_by` and a request's `from` both point into a
    consumer document, so both are resolved here. `mdept.anchors` owns the
    grammar; this invariant owns what a failure to resolve means.
    """
    if not (ctx.family and ctx.private):
        return
    from . import index as index_mod

    ctx.notices.extend(index_mod.anchor_notices(ctx.entries, ctx.requests))
    # Every failing anchor is reported, each by its first violation, so a
    # baselined anchor (`apply_baseline`) hides no anchor behind it.
    violations: list[str] = []
    for entry in ctx.entries:
        with recording(violations):
            _check_anchor(ctx, ctx.rel(entry.path), "provenance.raised_by",
                          entry.at("provenance.raised_by"))
    for request in ctx.requests:
        with recording(violations):
            _check_anchor(ctx, request.rel, "from", request.front.get("from"))
    if violations:
        raise collected(violations)


def _check_anchor(ctx: Context, where: str, field_name: str, source) -> None:
    if source is None:
        return
    repo = source.get("repo")
    if repo not in ctx.consumers:
        fail("I7 raised-by", where, f"{field_name}.repo",
             f"{repo!r} is not a key of repos.yaml consumers {sorted(ctx.consumers)}")
    doc = source.get("doc")
    if doc is None:
        return
    consumer = ctx.consumers[repo]
    if consumer.archived is not None:
        # The document is off-line with the rest of the repo: the key resolves,
        # and the anchor stays as written for whoever reopens the archive.
        return
    doc_path = _consumer_path(ctx, repo) / doc
    if not doc_path.is_file():
        fail("I7 raised-by", where, f"{field_name}.doc", f"{doc_path} does not exist")
    anchor = source.get("anchor")
    if anchor is None:
        return
    form = anchors.classify(anchor)
    if form == "unknown":
        fail("I7 raised-by", where, f"{field_name}.anchor",
             f"{anchor!r} is no form of the anchor grammar: {anchors.GRAMMAR}")
    text = consumer.text(doc_path)
    if text is None:
        fail("I7 raised-by", where, f"{field_name}.doc",
             f"{doc_path} is not a text file, so no anchor can resolve in it")
    found = anchors.matches(anchor, text)
    if not found:
        fail("I7 raised-by", where, f"{field_name}.anchor",
             f"{anchor!r} (form {form}) resolves nowhere in {doc_path}")
    if form in anchors.UNIQUE_FORMS and len(found) > 1:
        fail("I7 raised-by", where, f"{field_name}.anchor",
             f"{anchor!r} (form {form}) resolves at lines {[hit.line for hit in found]} "
             f"of {doc_path}; an anchor names one place")


def _consumer_path(ctx: Context, repo: str, invariant: str = "I7 raised-by") -> Path:
    consumer = ctx.consumers[repo]
    if consumer.archived is not None:
        fail(invariant, "repos.yaml", f"consumers.{repo}",
             f"is archived ({consumer.archived}), so it has no files to read")
    path = consumer.path
    if not path.is_dir():
        others = [str(candidate) for candidate in consumer.candidates if candidate != path]
        tried = f" (candidates also tried, none on disk: {', '.join(others)})" if others else ""
        fail(invariant, "repos.yaml", f"consumers.{repo}",
             f"{path} is listed but absent from disk{tried}; a listed repo is required, never skipped")
    return path


# --- I8 links resolve -------------------------------------------------------


def i8_links(ctx: Context) -> None:
    for entry in [*ctx.entries, *ctx.sibling_entries()]:
        for field_name, targets in entry.linked_ids().items():
            for target in targets:
                if target == entry.id:
                    fail("I8 links", ctx.rel(entry.path), field_name, f"{target} links to itself")
                other = ctx.resolve(target)
                if other is None:
                    if ctx.held(target):
                        continue
                    fail("I8 links", ctx.rel(entry.path), field_name, f"{target} does not exist")
                if other.status == "merged" and field_name != "merged_into":
                    fail("I8 links", ctx.rel(entry.path), field_name,
                         f"{target} is merged into {other.front['merged_into']}; link to that instead")
        merged_into = entry.front["merged_into"]
        target = ctx.resolve(merged_into) if merged_into is not None else None
        if target is not None and target.status == "merged":
            fail("I8 links", ctx.rel(entry.path), "merged_into",
                 f"{merged_into} is itself merged; merged_into resolves to a live entry")


# --- I9 contradiction and inheritance ---------------------------------------

_IMPLIED_BY = ("below_of", "special_case_of")
_IMPLIES = ("above_of", "generalizes")
_ESTABLISHED = ("cited", "proven-formal", "proven-informal")


def i9a_no_contradiction(ctx: Context) -> None:
    """A pair this repo cannot resolve is skipped: in the public repo that is a held ID
    (`family.held`), whose status is not known here; in the private repo I8 has failed it.
    The private run walks the public sibling's entries too, so a public refuted entry
    against a proven private one is caught on the side that can see both."""
    for entry in [*ctx.entries, *ctx.sibling_entries()]:
        between = entry.front["between"]
        if entry.status == "refuted":
            for relation in _IMPLIED_BY:
                for target in between[relation]:
                    other = ctx.resolve(target)
                    if other is not None and other.status in _ESTABLISHED:
                        fail("I9a contradiction", ctx.rel(entry.path), f"between.{relation}",
                             f"{entry.id} is refuted but {target} ({other.status}) implies it; "
                             "one of the two is wrong")
        if entry.status in _ESTABLISHED:
            for relation in _IMPLIES:
                for target in between[relation]:
                    other = ctx.resolve(target)
                    if other is not None and other.status == "refuted":
                        fail("I9a contradiction", ctx.rel(entry.path), f"between.{relation}",
                             f"{entry.id} ({entry.status}) implies {target}, which is refuted; "
                             "one of the two is wrong")


def i9b_inheritance_notice(ctx: Context) -> None:
    """The one informational check. Its notices are section 7 of the generated index."""
    from . import index as index_mod

    ctx.notices.extend(index_mod.inheritance_notices(ctx.entries, ctx.resolve))


# --- I10 cited sources ------------------------------------------------------


def i10_cited_sources(ctx: Context) -> None:
    for entry in ctx.entries:
        source = entry.front["source"]
        if source is None:
            continue
        tag = schema.BIB_TAG_RE.match(source).group(1)
        bib = ctx.bibliography.get(tag)
        if bib is None:
            fail("I10 cited source", ctx.rel(entry.path), "source",
                 f"[{tag}] has no entry in bibliography.md")
        kind = bib.source_kind
        if kind not in schema.SOURCE_KINDS:
            fail("I10 cited source", "bibliography.md", f"[{tag}].Kind",
                 f"{kind!r} is not one of {list(schema.SOURCE_KINDS)}")
        if entry.status == "cited" and kind not in schema.TRUSTED_SOURCE_KINDS:
            fail("I10 cited source", ctx.rel(entry.path), "source",
                 f"[{tag}] is Kind {kind!r}; a cited entry rests only on {list(schema.TRUSTED_SOURCE_KINDS)}")
        if ctx.private:
            extract = ctx.root / "sources" / f"{tag}_extract.md"
            if not extract.is_file():
                fail("I10 cited source", ctx.rel(entry.path), "source",
                     f"[{tag}] has no extract at sources/{tag}_extract.md")


# --- I11 tag and extract sync -----------------------------------------------


def i11_tag_sync(ctx: Context) -> None:
    if not ctx.private:
        return
    sources = ctx.root / "sources"
    on_disk = {p.stem[: -len("_extract")] for p in sources.glob("*_extract.md")} if sources.is_dir() else set()
    tags = set(ctx.bibliography)
    if ctx.scoped:
        # A scoped run checks the extracts its entries rest on, and no other.
        tags = {schema.BIB_TAG_RE.match(e.front["source"]).group(1)
                for e in ctx.entries if e.front["source"] is not None}
        on_disk &= tags
    for tag in sorted(tags & set(ctx.bibliography)):
        if tag not in on_disk:
            fail("I11 tag sync", "bibliography.md", f"[{tag}]",
                 f"no extract at sources/{tag}_extract.md")
    for tag in sorted(on_disk):
        if tag not in ctx.bibliography:
            fail("I11 tag sync", f"sources/{tag}_extract.md", "<tag>",
                 f"no bibliography entry '### [{tag}]'")
        text = (sources / f"{tag}_extract.md").read_text(encoding="utf-8")
        if f"**Bibliography tag:** [{tag}]" not in text:
            fail("I11 tag sync", f"sources/{tag}_extract.md", "Bibliography tag",
                 f"the extract does not declare '**Bibliography tag:** [{tag}]'")


# --- I12 no dangling references ---------------------------------------------


def i12_dangling_references(ctx: Context) -> None:
    # The sibling's surfaces are the public repo's: their MDR tokens are its own
    # run's business, and only their entry IDs need both ledgers to resolve.
    for path in ctx.sibling_reference_surfaces():
        _dangling_ids(ctx, path, path.read_text(encoding="utf-8"))
    for path in [p for p in reference_surfaces(ctx.root) if ctx.owns(p)]:
        text = path.read_text(encoding="utf-8")
        _dangling_ids(ctx, path, text)
        if not ctx.private:
            _released_lean_pointers(ctx, path, text)
            if path.resolve() == (ctx.root / "bibliography.md").resolve():
                _bibliography_ledger_lines(ctx)
            continue
        stems = {r.stem: r for r in ctx.requests}
        for stem, candidate in sorted(parse.request_tokens(text)):
            request = stems.get(stem)
            if request is None:
                fail("I12 dangling", ctx.rel(path), "<MDR token>",
                     f"MDR:{stem}#{candidate} names no request in inbox/ or inbox/done/")
            if candidate not in request.candidates():
                fail("I12 dangling", ctx.rel(path), "<MDR token>",
                     f"{request.rel} has no '### {candidate}' heading")


def _released_lean_pointers(ctx: Context, path: Path, text: str) -> None:
    """Public run: a prose pointer into the private library at a Lean file this repo holds fails.

    The file was released and the pointer did not follow it. A pointer to a
    private Lean file this repo lacks names a file that is still private, and passes.
    """
    for match in release_mod.PROSE_POINTER_RE.finditer(parse.strip_html_comments(text)):
        pointer = match.group(0)
        public = release_mod.publicize(pointer)
        if (ctx.root / public).is_file():
            fail("I12 dangling", ctx.rel(path), "<Lean pointer>",
                 f"{pointer} was released; the file is {public}")


def _bibliography_ledger_lines(ctx: Context) -> None:
    """Public run: a bibliography `Ledger` line names only entries the public ledger holds.

    Elsewhere the public run reads an unreleased ID as held and passes it
    (`Context.held`). The bibliography is public text that lists the entries
    resting on a source, and an unreleased ID there points readers at nothing.
    """
    for tag, bib in ctx.bibliography.items():
        line = bib.fields.get("Ledger")
        if line is None:
            continue
        unreleased = sorted(t for t in parse.id_tokens(line) if t not in ctx.by_id)
        if unreleased:
            fail("I12 dangling", "bibliography.md", f"[{tag}].Ledger",
                 f"{', '.join(unreleased)} has no file in ledger/; a public Ledger line "
                 "names released entries only")


def _dangling_ids(ctx: Context, path: Path, text: str) -> None:
    for token in sorted(parse.id_tokens(text)):
        if ctx.resolve(token) is None and not ctx.held(token):
            fail("I12 dangling", ctx.rel(path), "<MD token>",
                 f"{token} does not resolve to a ledger entry")


def reference_surfaces(root: Path) -> list[Path]:
    """Every markdown file under `root` that I12 scans (`REFERENCE_SURFACES`), templates,
    indexes and quoted text (`QUOTED_SURFACES`) aside."""
    paths: list[Path] = []
    for surface in REFERENCE_SURFACES:
        target = Path(root) / surface
        if target.is_file() and target.suffix == ".md":
            paths.append(target)
        elif target.is_dir():
            paths.extend(parse.iter_markdown(target))
    quoted = tuple(Path(root).resolve() / q for q in QUOTED_SURFACES)
    return [p for p in sorted(set(paths)) if not parse.is_ledger_view(p.name)
            and not any(p.resolve().is_relative_to(q) for q in quoted)]


# --- I13 inbox lifecycle ----------------------------------------------------


def i13_inbox(ctx: Context) -> None:
    """Each request's lifecycle; every failing request is reported, each by its first violation."""
    if not ctx.private:
        return
    violations: list[str] = []
    for request in ctx.checked_requests():
        with recording(violations):
            _check_request(request)
    if violations:
        raise collected(violations)


def _check_request(request) -> None:
    if not schema.REQUEST_STEM_RE.match(request.stem):
        fail("I13 inbox", request.rel, "<filename>",
             "a request filename is YYYY-MM-DD-slug.md with a lower-case hyphenated slug")
    if request.front.get("request") != request.stem:
        fail("I13 inbox", request.rel, "request",
             f"front matter says {request.front.get('request')!r}, the filename stem is {request.stem!r}")
    state = request.state
    if request.closed and state != "closed":
        fail("I13 inbox", request.rel, "state",
             f"a request in inbox/done/ is state 'closed', found {state!r}")
    if not request.closed and state not in ("new", "triaged"):
        fail("I13 inbox", request.rel, "state",
             f"a request in inbox/ is state 'new' or 'triaged', found {state!r}")
    if not request.candidates():
        fail("I13 inbox", request.rel, "<body>", "a request offers at least one '### C1' candidate")
    if not request.closed:
        return
    outcome = request.outcome()
    if not outcome.strip():
        fail("I13 inbox", request.rel, "Outcome", "a closed request carries an Outcome block")
    for candidate in request.candidates():
        line = request.outcome_line(candidate)
        if line is None:
            fail("I13 inbox", request.rel, "Outcome",
                 f"{candidate} has no line in the Outcome block")
        if not (schema.ID_TOKEN_RE.search(line) or "declined:" in line):
            fail("I13 inbox", request.rel, "Outcome",
                 f"{candidate} maps to neither an MD_#### id nor 'declined: <reason>'")


# --- I14 request back-links -------------------------------------------------


def i14_request_backlinks(ctx: Context) -> None:
    """Entries and requests name each other; every failing entry and every failing Outcome id
    is reported, each by its first violation."""
    if not ctx.private:
        return
    violations: list[str] = []
    stems = {r.stem: r for r in ctx.requests}
    for entry in ctx.entries:
        token = entry.at("provenance.stipulated_by.request")
        if token is None:
            continue
        with recording(violations):
            _check_entry_backlink(ctx, entry, token, stems)
    for request in ctx.checked_requests():
        for token in sorted(parse.id_tokens(request.outcome())):
            with recording(violations):
                _check_outcome_claim(ctx, request, token)
    if violations:
        raise collected(violations)


def _check_entry_backlink(ctx: Context, entry, token: str, stems: dict) -> None:
    stem, candidate = schema.REQUEST_TOKEN_RE.fullmatch(token).groups()
    request = stems.get(stem)
    if request is None:
        fail("I14 back-link", ctx.rel(entry.path), "provenance.stipulated_by.request",
             f"{token} names no request in inbox/ or inbox/done/")
    if candidate not in request.candidates():
        fail("I14 back-link", ctx.rel(entry.path), "provenance.stipulated_by.request",
             f"{request.rel} has no '### {candidate}' heading")
    if request.closed and entry.id not in parse.id_tokens(request.outcome()):
        fail("I14 back-link", request.rel, "Outcome",
             f"{entry.id} cites this request but the Outcome does not name it")


def _check_outcome_claim(ctx: Context, request, token: str) -> None:
    entry = ctx.resolve(token)
    if entry is None:
        fail("I14 back-link", request.rel, "Outcome", f"{token} does not exist")
    back = entry.at("provenance.stipulated_by.request")
    if back is None or not back.startswith(f"MDR:{request.stem}#"):
        fail("I14 back-link", ctx.rel(entry.path), "provenance.stipulated_by.request",
             f"{request.rel} claims {token}, but the entry points at {back!r}")


# --- I15 consumer citations -------------------------------------------------

#: A citation may wrap: an ID that starts within this many characters of its
#: line's end may carry its status word at the start of the next line.
WRAP_WINDOW = 20


def citation_text(lines: list[str], index: int, token: str) -> str:
    """The text that must carry `token`'s status word for its citation on `lines[index]`.

    That is the line itself, and the next line with it when the token starts in
    the line's last `WRAP_WINDOW` characters: prose wrapped at a fixed width puts
    the ID at the end of one line and its status word at the start of the next.
    """
    line = lines[index].rstrip()
    start = line.rfind(token)
    if start >= 0 and start >= len(line) - WRAP_WINDOW and index + 1 < len(lines):
        return line + "\n" + lines[index + 1]
    return line


def i15_consumer_citations(ctx: Context) -> None:
    """Every line of a listed file that names an entry carries its status word.

    `cited_by` may name any text file the consumer owns, code included: a
    comment or a docstring that leans on an unsettled statement is a citation,
    and a line is a line wherever it sits. The status word is what makes the
    reliance readable where it is written, without a trip to the ledger. A
    citation wrapped at a line break counts as one line (`citation_text`).

    Every violation across the family is collected and reported together, one
    per line, so a fix that spans several files is one round, not one per file.

    A consumer marked `retired` in `repos.yaml` is read-only for good: a line
    there that lacks its status word can never be fixed, so it is a notice, not
    a failure. Every other I15 violation in a retired consumer still fails.
    """
    if not ctx.family:
        return
    violations: list[str] = []

    def note(path, field_name: str, message: str) -> None:
        violations.append(violation("I15 citation", path, field_name, message))

    for entry in ctx.entries:
        for i, citation in enumerate(entry.front["cited_by"]):
            where = ctx.rel(entry.path)
            repo, rel, _locator = schema.split_cited_by(citation)
            if repo not in ctx.consumers:
                note(where, f"cited_by[{i}]",
                     f"{repo!r} is not a key of repos.yaml consumers {sorted(ctx.consumers)}")
                continue
            consumer = ctx.consumers[repo]
            if consumer.archived is not None:
                note(where, f"cited_by[{i}]",
                     f"{repo!r} is archived ({consumer.archived}); a citation lives in a "
                     "file the check can read, so an archived repo cites nothing")
                continue
            doc = _consumer_path(ctx, repo, "I15 citation") / rel
            if not doc.is_file():
                note(where, f"cited_by[{i}]", f"{doc} does not exist")
                continue
            text = consumer.text(doc)
            if text is None:
                note(where, f"cited_by[{i}]",
                     f"{doc} is not a text file, so it carries no citation line")
                continue
            all_lines = text.splitlines()
            citing = [k for k, l in enumerate(all_lines) if entry.id in l]
            if not citing:
                note(where, f"cited_by[{i}]", f"{doc} does not mention {entry.id}")
                continue
            required = schema.citation_words(entry.status)
            if not required:
                continue
            for k in citing:
                cited = citation_text(all_lines, k, entry.id).lower()
                if any(word in cited for word in required):
                    continue
                stale = (f"cites {entry.id} without any of {list(required)}; "
                         f"the entry is {entry.status}")
                if consumer.retired:
                    ctx.notices.append(f"I15: {repo}:{rel}:{k + 1}: {stale}; {repo} is retired, "
                                       "so the citation stays as written")
                else:
                    note(f"{repo}:{rel}:{k + 1}", "<line>", stale)
    if violations:
        raise collected(violations)


# --- I16 generated views fresh ----------------------------------------------


def i16_generated_views(ctx: Context) -> None:
    if ctx.scoped:
        # The views are rendered from the whole ledger, so another entry's
        # in-flight edit stales them; they are regenerated and checked by the
        # lead after the wave.
        return
    from . import index as index_mod

    rendered = index_mod.render(ctx.root)
    for rel in index_mod.drift(ctx.root, rendered):
        if rel not in rendered:
            fail("I16 generated", rel, "<file>",
                 "a catalog topic file the views no longer produce; run `make regen`, which deletes it")
        if not (ctx.root / rel).is_file():
            fail("I16 generated", rel, "<file>", "the generated view is missing; run `make regen`")
        fail("I16 generated", rel, "<content>",
             "the generated view drifted from the ledger; run `make regen`")


# --- I17 prose --------------------------------------------------------------


def i17_prose(ctx: Context) -> None:
    for path in parse.iter_markdown(ctx.root, exclude=EM_DASH_EXCLUDE):
        if not ctx.owns(path):
            continue
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), start=1):
            if schema.EM_DASH in line:
                fail("I17 prose", f"{ctx.rel(path)}:{number}", "<em dash>",
                     "an em dash (U+2014) is never house style; use a period, a comma, a colon, or parentheses")


# --- I18 dates --------------------------------------------------------------


def i18_dates(ctx: Context) -> None:
    for entry in ctx.entries:
        stipulated = entry.at("provenance.stipulated_by.date")
        settled = entry.at("provenance.settled_by")
        if settled is None or stipulated is None:
            continue
        if settled["date"] < stipulated:
            fail("I18 dates", ctx.rel(entry.path), "provenance.settled_by.date",
                 f"settled {settled['date']} precedes stipulated {stipulated}")
        checked_by = settled.get("checked_by")
        if checked_by is not None and checked_by <= settled["date"]:
            fail("I18 dates", ctx.rel(entry.path), "provenance.settled_by.checked_by",
                 f"{checked_by} is not strictly after {settled['date']}; "
                 "the check is a second session, on a later day")


# --- I19 attempt records and role lines -------------------------------------


def i19_attempt_records(ctx: Context) -> None:
    for surface in ROLE_LINE_SURFACES:
        directory = ctx.root / surface
        if not directory.is_dir():
            continue
        for path in parse.iter_markdown(directory):
            if path.name in ("MAP.md", "TEMPLATE.md", "INDEX.md") or not ctx.owns(path):
                continue
            parse.parse_role_line(path)
    if not ctx.private:
        return
    for entry in ctx.entries:
        needs_record = entry.status == "open" or (
            entry.at("provenance.settled_by") is not None
            and entry.at("provenance.settled_by.how") != "citation"
        )
        if not needs_record:
            continue
        record = ctx.root / "triage" / f"{entry.id}.md"
        if not record.is_file():
            fail("I19 attempt record", ctx.rel(entry.path), "<triage>",
                 f"status {entry.status!r} requires an attempt record at triage/{entry.id}.md")
        role, _ = parse.parse_role_line(record)
        if role != "record":
            fail("I19 attempt record", f"triage/{entry.id}.md", "<role line>",
                 f"role is {role!r}; a triage record carries role 'record'")


# --- I20 sorry fence --------------------------------------------------------


def i20_sorry_fence(ctx: Context) -> None:
    """Every breach of the sorry fence in a file this run counts, one per line."""
    violations = [violation("I20 sorry fence", v["file"], "sorry", f"line {v['line']}: {v['reason']}")
                  for v in audit_mod.sorry_violations(ctx.root)
                  if ctx.counts(ctx.root / v["file"])]
    if violations:
        raise collected(violations)


# --- I21 no unlisted consumer citation --------------------------------------


def i21_unlisted_citations(ctx: Context) -> None:
    """Every entry mention in a listed consumer appears in that entry's `cited_by`.

    I15 checks the citations the ledger knows about. This checks the other
    direction, which is the one that rots: a consumer adds a reliance and the
    ledger never hears, so a refutation reaches every document but that one.
    An archived consumer is skipped whole, since its files are off-line. Within a
    repo on disk, three things are skipped, each for a reason that is not "it is noisy":
    a file that declares itself generated is a mirror whose source is the
    editable surface, the consumer's own generated view is this package's
    output, and an `ignore` glob is the consumer's own declaration that a tree
    (build output, vendored code, fleet results) is not a citation surface.
    """
    if not ctx.family:
        return
    cited = {}
    for entry in ctx.family_by_id().values():
        pairs = set()
        for citation in entry.front["cited_by"]:
            split = schema.split_cited_by(citation)
            if split is not None:
                pairs.add((split[0], split[1]))
        cited[entry.id] = pairs
    # Every violation is collected and reported together, so a fix that spans
    # several files is one round, not one per file.
    violations = []
    for name in sorted(ctx.consumers):
        consumer = ctx.consumers[name]
        if consumer.archived is not None:
            continue
        _consumer_path(ctx, name, "I21 unlisted citation")
        view = consumer.view_path
        for path in consumer.files():
            if path == view:
                continue
            text = consumer.text(path)
            if text is None or consumer.is_generated(path, text):
                continue
            rel = consumer.rel(path)
            for token in sorted(parse.id_tokens(text)):
                where = f"{name}:{rel}"
                if token not in cited:
                    violations.append(violation("I21 unlisted citation", where, "<MD token>",
                                                f"{token} resolves to no entry in either ledger"))
                elif (name, rel) not in cited[token]:
                    violations.append(violation(
                        "I21 unlisted citation", where, "<MD token>",
                        f"{token} is relied on here but its cited_by does not list "
                        f"'{schema.cited_by_form(name, rel)}'; add it, or the next "
                        "status change misses this file"))
    if violations:
        raise collected(violations)


# --- I22 fidelity after a statement edit ------------------------------------


def i22_fidelity_after_statement(ctx: Context) -> None:
    """A `statement` row in an attempt record is followed by a `fidelity` row.

    An edit to an entry's Statement or Hypotheses is recorded as a `statement`
    row and re-opens fidelity (`docs/triage.md`, section 1): the round trip ran
    on the old wording. Table order is the order, since rows carry dates only.
    The rule holds whatever the entry's status: a settled statement is frozen,
    so a stale row there means it was settled on a wording nobody round-tripped.
    Every failing entry is reported; an entry without a record is I19's.
    """
    if not ctx.private:
        return
    violations: list[str] = []
    for entry in ctx.entries:
        record = ctx.root / "triage" / f"{entry.id}.md"
        if not record.is_file():
            continue
        where = f"triage/{entry.id}.md"
        with recording(violations):
            try:
                stages = parse.attempt_stages(record, where)
            except CheckError as exc:
                fail("I22 fidelity", where, "<attempts table>", str(exc))
            stale = parse.stale_statement_row(stages)
            if stale is not None:
                fail("I22 fidelity", where, "<attempts table>",
                     f"row {stale + 1} of the attempts table is a statement edit ({stages[stale]!r}) "
                     "with no later fidelity row; the round trip runs again after an edit to the "
                     "Statement or its Hypotheses (docs/triage.md, section 1)")
    if violations:
        raise collected(violations)


# --- I23 public text --------------------------------------------------------


def _public_text_files(root: Path) -> list[Path]:
    """The files I23 reads: git's tracked and untracked-but-not-ignored files when `root`
    is a checkout's top (so a new file is read before it is added), else a walk.

    A tree that is not a checkout (a test fixture, an exported tarball) is walked,
    skipping `parse.IGNORE_DIRS`, the way `family` walks such a consumer. A tracked
    path absent from the working tree (skip-worktree, or deleted and not yet
    committed) has no text to read and is left out.
    """
    root = Path(root).resolve()
    top = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                         capture_output=True, text=True, check=False)
    if top.returncode == 0 and Path(top.stdout.strip()).resolve() == root:
        listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--cached",
                                 "--others", "--exclude-standard"],
                                capture_output=True, check=False)
        if listed.returncode != 0:
            raise CheckError(violation("I23 public text", root, "<files>",
                                       "git ls-files failed: "
                                       + listed.stderr.decode("utf-8", "replace").strip()))
        names = [n for n in listed.stdout.decode("utf-8", "surrogateescape").split("\0") if n]
        paths = [root / name for name in names]
    else:
        paths = [p for p in root.rglob("*")
                 if not any(part in parse.IGNORE_DIRS for part in p.relative_to(root).parts)]
    return sorted(p for p in paths if p.is_file() and not p.is_symlink())


def i23_public_text(ctx: Context) -> None:
    """Public run: no tracked text file names the private working setup (`PRIVATE_MACHINERY`).

    The code, skills and documents (`PUBLIC_ID_SURFACES`) also name no statement number
    without an entry in this ledger, the sample numbers excepted.

    A file with a NUL byte is binary and is not read, as `git grep -I` has it. The
    match ignores case. Every hit is reported as `path:line`. The private repo and a scoped run skip it: the
    rule guards what the public repo publishes, and the full run reads every file.
    """
    if ctx.private or ctx.scoped:
        return
    violations: list[str] = []
    released = {entry.id for entry in ctx.entries}

    def under(rel: str, prefixes: tuple[str, ...]) -> bool:
        return any(rel == p or rel.startswith(p + "/") for p in prefixes)

    for path in _public_text_files(ctx.root):
        rel = ctx.rel(path)
        if under(rel, PUBLIC_TEXT_EXEMPT):
            continue
        read_ids = under(rel, PUBLIC_ID_SURFACES) and not under(rel, PUBLIC_ID_EXEMPT)
        data = path.read_bytes()
        if b"\0" in data:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            violations.append(violation("I23 public text", rel, "<encoding>",
                                        f"a text file that is not UTF-8 cannot be checked ({exc})"))
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            lowered = line.lower()
            named = [word for word in PRIVATE_MACHINERY if word.lower() in lowered]
            if named:
                violations.append(violation(
                    "I23 public text", f"{rel}:{number}", "<private machinery>",
                    f"names {', '.join(repr(w) for w in named)}, the private working setup of the "
                    "machine this repo is worked on; public text never carries it"))
            if not read_ids:
                continue
            unreleased = sorted({f"MD_{m.group(1)}" for m in _PUBLIC_ID_RE.finditer(line)
                                 if int(m.group(1)) > PUBLIC_ID_SAMPLE_MAX
                                 and f"MD_{m.group(1)}" not in released})
            if unreleased:
                violations.append(violation(
                    "I23 public text", f"{rel}:{number}", "<unreleased id>",
                    f"names {', '.join(unreleased)}, which has no entry in this ledger; code, "
                    "skills and documents here name a released entry or a sample number "
                    f"(MD_0000 to MD_{PUBLIC_ID_SAMPLE_MAX:04d})"))
    if violations:
        raise collected(violations)


INVARIANTS = (
    i1_filename_is_id,
    i2_permanence,
    i3_schema,
    i4_status_evidence,
    i5_formal_pointer,
    i6_counterexamples,
    i7_raised_by,
    i8_links,
    i9a_no_contradiction,
    i9b_inheritance_notice,
    i10_cited_sources,
    i11_tag_sync,
    i12_dangling_references,
    i13_inbox,
    i14_request_backlinks,
    i15_consumer_citations,
    i16_generated_views,
    i17_prose,
    i18_dates,
    i19_attempt_records,
    i20_sorry_fence,
    i21_unlisted_citations,
    i22_fidelity_after_statement,
    i23_public_text,
)


def bibliography_path(root: Path, kind: str) -> Path:
    """The bibliography this repo checks against.

    There is one bibliography and it lives in the public repo, because citations
    are public even while the reading behind them is not. A private repo with no
    local copy therefore resolves the public sibling's, which is what makes the
    tag-to-extract sync (I11) meaningful across the pair.
    """
    local = Path(root) / "bibliography.md"
    if local.is_file() or kind == "public":
        return local
    sibling = config.public_root(root)
    if sibling is None:
        raise ConfigError(
            f"{root} has no bibliography.md and no public sibling to read one from. "
            "Set repos.yaml public_sibling, or MATHDEPT_PUBLIC."
        )
    return sibling / "bibliography.md"


def build_context(root: Path, run_counterexamples: bool, family: bool, lean: bool,
                  scope: list[str] | None = None) -> Context:
    root = Path(root).resolve()
    _precheck_filenames(root)
    located = family_mod.locate(root)
    repo = located.repo_at(root)
    entries = repo.entries()
    kind = repo.kind
    bibliography = parse.parse_bibliography(bibliography_path(root, kind))
    ctx = Context(
        root=root,
        kind=kind,
        entries=entries,
        by_id={e.front.get("id"): e for e in entries},
        bibliography=bibliography,
        requests=repo.requests(),
        run_counterexamples=run_counterexamples,
        family=family,
        lean=lean,
        all_entries=entries,
    )
    if scope is not None:
        _apply_scope(ctx, scope, family, lean)
    if family:
        repos_yaml = root / "repos.yaml"
        if not repos_yaml.is_file():
            raise ConfigError(
                f"--family needs {repos_yaml}, which maps consumer names to paths. "
                "It lives in the private repo; run --family from a session there."
            )
        ctx.consumers = located.consumers
        ctx.baseline = located.baseline
        for i, item in enumerate(ctx.baseline):
            if item["invariant"] not in BASELINE_INVARIANTS:
                raise ConfigError(
                    f"{repos_yaml}: field 'baseline[{i}].invariant': {item['invariant']} reads no "
                    f"consumer; a baseline item names a failure a consumer owns, so its invariant "
                    f"is one that reads a consumer, {list(BASELINE_INVARIANTS)}")
        ctx.sibling = located.sibling_of(root)
        # Eagerly, not lazily: the design's rule is that a repo listed in
        # repos.yaml and absent from disk FAILS. Resolving only the repos some
        # entry happens to name would let a stale path sit unnoticed until the
        # first entry that needs it, which is the wrong time to find out. An
        # archived consumer declares that its files are off-line, so it has no
        # path to resolve.
        for consumer in sorted(ctx.consumers):
            if ctx.consumers[consumer].archived is None:
                _consumer_path(ctx, consumer)
    if lean:
        cached = root / "audit" / "latest.json"
        if not cached.is_file():
            raise ConfigError(f"--lean needs {cached}; generate it with `make lean`")
        ctx.audit = audit_mod.read_cached_audit(root)
    return ctx


def _apply_scope(ctx: Context, scope: list[str], family: bool, lean: bool) -> None:
    """Narrow the context to the named entries, refusing the modes that read the whole tree."""
    if family:
        raise ConfigError(
            "--entry and --family are exclusive: --family reads every consumer and both "
            "ledgers, which is the lead's full check, not one entry's gate")
    if lean:
        raise ConfigError(
            "--entry and --lean are exclusive: audit/latest.json is one digest over every "
            "Lean source, so another entry's edit stales it; the entry's gate is "
            "`lake build` of its own module")
    if not scope:
        raise ConfigError("--entry names at least one entry ID")
    for entry_id in scope:
        if not schema.ID_RE.match(entry_id):
            raise ConfigError(f"--entry {entry_id!r} is not an entry ID like MD_0007")
        if entry_id not in ctx.by_id:
            raise ConfigError(
                f"--entry {entry_id} has no ledger file in {ctx.root / 'ledger'}; "
                "a scoped run checks entries of the repo it runs in")
    ctx.scope = frozenset(scope)
    ctx.entries = [e for e in ctx.all_entries if e.id in ctx.scope]


def run(root: Path | str | None = None,
        run_counterexamples: bool = False,
        family: bool = False,
        lean: bool = False,
        entries: list[str] | None = None) -> Context:
    """Run every invariant in order and report every one that fails.

    A failing invariant's message is recorded and the run goes on to the next
    one; at the end a single `CheckError` carries every failure, one per line, in
    invariant order. A later invariant reads a tree an earlier failure already
    found wrong, and it may crash on a value that failure reports missing. Such a
    crash ends the run: it joins the report as one line naming the invariant
    function and the exception, raised `from` it. A crash with nothing failed
    before it is a fault in the checker and is raised as itself.

    `entries` scopes the run to those entry IDs (the CLI's `--entry`).
    """
    resolved = config.find_repo_root(root) if root is None else Path(root).resolve()
    ctx = build_context(resolved, run_counterexamples, family, lean, entries)
    failures: list[str] = []
    for invariant in INVARIANTS:
        try:
            invariant(ctx)
        except CheckError as exc:
            failures.append(str(exc))
        except Exception as exc:
            if not failures:
                raise
            failures = apply_baseline(failures, ctx, complete=False)
            failures.append(f"{invariant.__name__}: {type(exc).__name__}: {exc}")
            raise _with_notices(collected(failures), ctx) from exc
    failures = apply_baseline(failures, ctx, complete=True)
    if failures:
        raise _with_notices(collected(failures), ctx)
    return ctx


#: The invariants that read a consumer repo, and so the only ones a baseline item may name.
BASELINE_INVARIANTS = ("I7", "I15", "I21")


def _baseline_matches(item: dict, line: str) -> bool:
    return (line.startswith(item["invariant"] + " ")
            and item["file"] in line and item["text"] in line)


def apply_baseline(failures: list[str], ctx: Context, complete: bool) -> list[str]:
    """The failures left once the declared consumer-owned ones are taken out.

    `repos.yaml` may list failures a consumer owns (`ctx.baseline`, read with
    `--family` only): an item names its invariant and two literal substrings,
    `file` and `text`, that pin the failure line without its line number. A
    failure line an item matches is not a failure of this run; it is printed as
    a `baseline:` notice with the item's date and reason, so nothing is hidden.
    Every other line fails as before. An item that matches no line fails as
    `baseline stale`, so the list cannot outlive the failures it declares. A run
    that crashed part way (`complete` False) did not reach every invariant, so
    only the matching applies there.
    """
    if not ctx.baseline:
        return failures
    hit = [False] * len(ctx.baseline)
    kept: list[str] = []
    for failure in failures:
        lines = []
        for line in failure.splitlines():
            matched = [i for i, item in enumerate(ctx.baseline) if _baseline_matches(item, line)]
            for i in matched:
                hit[i] = True
            if matched:
                item = ctx.baseline[matched[0]]
                ctx.notices.append(f"baseline: {line} (consumer-owned since {item['since']}: {item['reason']})")
            else:
                lines.append(line)
        if lines:
            kept.append("\n".join(lines))
    if complete:
        for i, item in enumerate(ctx.baseline):
            if not hit[i]:
                kept.append(violation(
                    "baseline stale", "repos.yaml", f"baseline[{i}]",
                    f"{item['invariant']} with file {item['file']!r} and text {item['text']!r}, "
                    f"listed since {item['since']}, matches no failure; baseline item no longer "
                    "fails, remove it"))
    return kept


def _with_notices(error: CheckError, ctx: Context) -> CheckError:
    """Carry the run's notices on its failure, so a red run still prints them."""
    error.notices = list(ctx.notices)
    return error


#: A violation line opens with its invariant's ID: `I15 citation: ...` counts under I15;
#: a stale baseline item (`apply_baseline`) counts under `baseline`.
_FAILURE_INVARIANT_RE = re.compile(r"^(I\d+[ab]?|baseline) ")
#: A crash `run` joins to the report: `<invariant function>: <exception type>: ...`.
_FAILURE_CRASH_RE = re.compile(r"^[A-Za-z_]\w*: [A-Za-z_][\w.]*: ")


def failure_report(message: str, config_error: bool) -> list[str]:
    """A failed run's stderr: every line of the report opening with `FAIL `, then the count.

    The count line is `FAIL total <n>: I7 1, I15 24`, per invariant in the order
    the run met them. A configuration error counts as `config`, a crash `run`
    joined to the report as `crash`. A line that opens with neither an invariant
    ID nor a crash is the continuation of a multi-line message: it is printed
    with its prefix and counted with the line it continues, or, standing first,
    as `unlabelled`, so the total never hides a line it could not place.
    """
    keyed = _keyed_lines(message, config_error)
    counts: dict[str, int] = {}
    for key, _line in keyed:
        if key is not None:
            counts[key] = counts.get(key, 0) + 1
    per_invariant = ", ".join(f"{key} {n}" for key, n in counts.items())
    return [f"FAIL {line}" for _key, line in keyed] + [f"FAIL total {sum(counts.values())}: {per_invariant}"]


def _keyed_lines(message: str, config_error: bool) -> list[tuple[str | None, str]]:
    """Each line of a failed run's message with the key it counts under, None for a continuation."""
    keyed = []
    for number, line in enumerate(message.splitlines() or [message]):
        if config_error:
            key = "config" if number == 0 else None
        elif match := _FAILURE_INVARIANT_RE.match(line):
            key = match.group(1)
        elif _FAILURE_CRASH_RE.match(line):
            key = "crash"
        else:
            key = "unlabelled" if number == 0 else None
        keyed.append((key, line))
    return keyed


def failure_lines(message: str, config_error: bool) -> list[str]:
    """The failures of a failed run, one string each, as `failure_report` counts them.

    A continuation line is joined to the line it continues, so the list is as
    long as the report's total.
    """
    found: list[str] = []
    for key, line in _keyed_lines(message, config_error):
        if key is None:
            found[-1] += "\n" + line
        else:
            found.append(line)
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m mdept.check", description=__doc__.splitlines()[0],
        epilog="A scoped run, `--entry MD_0007 [--entry MD_0008 ...]`, is one entry's gate while "
               "other sessions work in the same checkout: every invariant over the named entries "
               "and the files that belong to them, other entries' files ignored, an orphan file "
               "that belongs to no entry still reported. The generated views (I16) are left to "
               "the full run. It excludes --family and --lean.")
    parser.add_argument("--root", default=None, help="repo root (default: nearest ancestor with ledger/)")
    parser.add_argument("--run-counterexamples", action="store_true",
                        help="execute every counterexample artifact and require its witness to verify")
    parser.add_argument("--family", action="store_true",
                        help="resolve sibling and consumer repos through repos.yaml")
    parser.add_argument("--lean", action="store_true",
                        help="check formal pointers against the cached audit/latest.json")
    parser.add_argument("--entry", action="append", default=None, metavar="ID",
                        help="scope the run to this entry and its files; repeatable; "
                             "excludes --family and --lean")
    args = parser.parse_args(argv)
    try:
        ctx = run(args.root, args.run_counterexamples, args.family, args.lean, args.entry)
    except (CheckError, ConfigError) as exc:
        for notice in getattr(exc, "notices", ()):
            print(f"notice {notice}")
        for line in failure_report(str(exc), isinstance(exc, ConfigError)):
            print(line, file=sys.stderr)
        return 1
    modes = [name for name, on in
             (("counterexamples", args.run_counterexamples), ("family", args.family), ("lean", args.lean)) if on]
    print(f"ok {len(ctx.entries)} entries, {len(INVARIANTS)} invariants"
          f"{', modes: ' + ', '.join(modes) if modes else ''}"
          f"{', scope: ' + ', '.join(sorted(ctx.scope)) if ctx.scoped else ''} [{ctx.kind} repo]")
    for notice in ctx.notices:
        print(f"notice {notice}")
    return 0


if __name__ == "__main__":
    # Dispatch to the canonical module: under `python -m`, this file runs as `__main__`
    # and its classes would be distinct from the `mdept.check` ones that artifacts and
    # callers import, breaking isinstance checks.
    from mdept.check import main as _main

    raise SystemExit(_main())
