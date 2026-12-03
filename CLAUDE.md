# math-dept

A public ledger of the mathematical statements that sit between a published result
and an application of it. Applying a theorem quietly stipulates a few statements in
between: a hypothesis the application only nearly satisfies, a discrete version of a
continuous claim, an ordering nobody proved. Each such stipulation becomes one entry
here, and each entry is proven, conjectured, or refuted, with provenance. Proofs are
Lean 4 + Mathlib + Tau Ceti; validation and refutation are Python (the `mdept`
package). The repo is consumed by reading and citation. It imports nothing: no consumer code, no
simulation, no application internals.

These house rules are self-contained and this file `@import`s nothing. The repo is
public, so a session that has never seen the wider family conventions must be able to
work here from this file alone.

## Place in the family

Consumers cite entries by ID and read them. They never import this repo, and it never
reaches back into them.

A private sibling, `math-dept-private`, holds the source extracts, the request inbox,
the triage records, and unreleased entries with their Lean modules. It depends on this
package (a Lake `require` by path, plus an editable install of `mdept`); the dependency
never runs the other way, so nothing public imports, builds on or points at a private
file. Releasing an entry moves its files from private to public without renaming
anything: the ID and the Lean declaration name are the same before and after, so an
outside citation keeps resolving.

A public entry may name an unreleased ID, in a link field (`revises`, `between.*`,
`provenance.connects`, `merged_into`) or in its entry or proof text. An entry is
private because it is still being worked on, not because that part of the corpus is
secret. The public checks read a well-formed ID the public ledger holds no entry for
as unreleased, held in the private ledger, and pass it (a self-link and a link to a
merged entry still fail); the generated views (`ledger/INDEX.md`, `ledger.json`) name
it as such. The private repo resolves every ID through both ledgers, and an ID in
neither fails there. The resolver and the held rule are `resolver` and `held` in
`mdept/family.py`.

Point at another repo's axioms, definitions, and results by reference; never copy them
into an entry. A copied axiom drifts from its source the moment the source is edited,
and the drift is silent. An entry that needs an external definition names it and states
the hypotheses it actually uses.

## Where to look

| Path | What it holds |
|---|---|
| `docs/protocol.md` | The flow end to end, both sides: how a request is filed and how it is worked. |
| `docs/triage.md` | The math-side ladder (cheap stages first), its budgets, and close-out. |
| `docs/CONVENTIONS.md` | The repo contract: front-matter schema, the invariants, the generated views. |
| `ledger/INDEX.md` | Generated. Grep the ID here first; it is the fastest route to an entry. |
| `ledger/CATALOG.md` | Generated. Every entry in one line by topic: the whole ledger at a glance. `ledger/EDGES.tsv` is every link as a row. |
| `ledger/SYNONYMS.yaml`, `bench/` | Hand-written search inputs: the phrase pairs `mdept.query` ranks with, and the queries `mdept.bench` scores it on. |
| `ledger/TEMPLATE.md` | The entry template: closed key set plus the five body headings. |
| `bibliography.md` | Citations only, topic-indexed. Nothing is paraphrased here. |
| `counterexamples/` | `MD_0007_slug.py` files, each defining `refute() -> Witness`. |
| `proofs/` | Informal proofs, each with a Formalization blockers section. |
| `MathDept/` | Lean: `Defs/` (shared definitions), `Results/` (settled), `Conjectures/` (`sorry` allowed), `Smoke.lean`. |
| `.claude/skills/{prove,refute,math-extract,lean-review}/` | The working procedures for each job. |
| `.claude/skills/math-rounds/` | The entry point of a math run: the worklist of what is open, put to John, then handed to `math-orchestration`. |
| `docs/MAP.md` | Generated file map (`repo-outline`). Read it to find a symbol. |
| `mdept/anchors.py` | The anchor grammar: what a provenance anchor may say and how it resolves. |
| `mdept/family.py` | Where the department is, seen from anywhere: both ledgers and the listed consumers. |
| `site.toml` | The reading site's settings for both builds: GitHub coordinates, the comment label, the giscus values. |
| `figures/` | `MD_0007.svg`, drawn by the entry's counterexample script (`--svg`) and committed; the site shows it. |

## Writes stay inside this repo

A session working here edits files here and nowhere else. When work in this repo raises
something a consumer needs to change, say so in the report and let a session in that
repo make the change.

Requests for the math side are filed as a new file in the private repo's `inbox/`, by
the consumer session that needs the statement, never from here. That single inbox file
is the only write any foreign session makes into either math repo.

## Ledger discipline

- **One statement per entry**, and the filename is the ID: `ledger/MD_0007.md`.
- **IDs are permanent and never reused.** Entry files are never deleted or renamed. A
  duplicate becomes `status: merged` with `merged_into`; a restated theorem is a new
  entry with `revises`. Outside citations name IDs, so an ID has to resolve forever.
- **A settled entry's Statement and Hypotheses are frozen.** A change of either is a new
  entry with `revises` pointing back. The freeze is what makes a citation mean one
  definite thing, and the Lean type is hashed into `statement_hash` to enforce it.
- **Partial results are their own entry**, linked by `special_case_of`. A partial result
  is never expressed as a status.
- **Attempts live in the private repo's `triage/MD_0007.md`**, dated, one record per
  stage. The entry body states the current state only.

## Statement fidelity comes before any proof effort

Write the statement with every quantifier and every hypothesis explicit, then round trip
it before spending anything on a proof: a different context (a different agent, not the
one that wrote the formalization) informalizes the formal statement back into prose, and
the two prose versions are compared. Do this for the ledger statement, and again for the
Lean statement before the first proof attempt. An hour spent proving the wrong statement
does not just waste the hour, it produces a confident wrong entry that others cite.

Three signals mean the formalization is probably wrong, not the mathematics: the
statement is **false**, the statement is **suspiciously easy**, or the statement **does
not imply the downstream use**. On any of them, re-examine the statement before touching
the proof.

## Lean dependencies: Mathlib and Tau Ceti

Tau Ceti (Apache 2.0, formal mathematics on top of Mathlib, strong in analysis and PDE:
the Dirichlet problem, the weak Laplacian, Green functions, the Poisson integral, maximum
principles, Harnack) is a dependency beside Mathlib, pinned in `lakefile.toml` at its
release tag matching the toolchain. Search Tau Ceti and Mathlib for a statement before
proving it. A Tau Ceti definition used in a Statement is read in the fidelity check like
our own: its unfolded meaning is what the round trip compares. Tau Ceti has no binary
cache here, so only the modules our files import are built, from source. A version step
moves Mathlib, Tau Ceti and `lean-toolchain` together, to the release tags of one
toolchain, and ends with `make lean`: the cached audit records both revisions, and its
digest covers `lean-toolchain` and `lake-manifest.json`, so it reads as stale until then.

## `sorry` lives only under `MathDept/Conjectures/`

The directory encodes the state of the work. `Conjectures/` may carry `sorry`, and its
statements must still typecheck. `MathDept/Results/`, `MathDept/Defs/`, and
`MathDept/Smoke.lean` are audited: every declaration's axioms must lie within
{`propext`, `Classical.choice`, `Quot.sound`} plus the per-declaration lines in
`audit/axiom-allowlist.txt`.

The audit is the real fence, and the `sorry` grep is only the cheap first pass: a
`sorryAx` that reaches a Result through an imported conjecture is invisible to grep and
fails the audit. A `native_decide` proof is refused unless that declaration has an
allowlist line, because it moves the trust from the kernel to the compiler and that
trade should be a recorded decision. On the pinned toolchain it surfaces as a
generated per-declaration axiom, so copy the axiom name from what `make lean`
reports rather than guessing it.

## Provenance is required on every non-merged entry

Public provenance is abstract. `raised_by` carries a `repo` name and one neutral `domain`
line naming the mathematical area. The application's document, its anchor, and the
rationale for needing the statement stay in the private repo, which is what lets released
entries be public at all.

An anchor names the consumer document's own identifier, not its wording: `A8`,
`§21.3`, `§5 item 20`, `label:eq:name`, or `text:"..."` for a document that has no ID
space. `mdept/anchors.py` owns that grammar and `docs/CONVENTIONS.md` states it; I7
requires every non-`text` form to resolve to exactly one place, and reports a `text:`
anchor as a notice, because wording is retitled and a retitle unanchors every entry
that quoted it.

`stipulated_by` and `settled_by` are public and carry who (john, claude, or both), the
date, and the model. That credit trail is the reason provenance is a required field
rather than a courtesy: the ledger is meant to reconstruct who and what settled each
statement, years later, from the repo alone.

## Trust tiers: `forum` and `draft` are never the source of a `cited` entry

Every bibliography entry declares a `Kind`: paper, book, notes, mathlib, forum, or draft.
A `cited` entry is a published result taken as-is, with no proof of our own behind it,
so it must rest on a paper, book, notes, or mathlib source. A forum answer or an
unpublished draft can inform an entry, appear in its notes, or seed a conjecture. It can
never be the evidence that settles one.

## Prose

- **No em dashes.** Use a period, a comma, a colon, or parentheses. Invariant I17 greps
  every `.md` for U+2014 and fails the check.
- **LaTeX readable as source.** Inline `$...$` and display `$$...$$`, with every symbol
  defined in the Statement or Hypotheses of the same entry.
- **Living documents.** Every file states what is. When an approach changes, rewrite the
  passage and delete what it replaced; git holds the history.

## Commands

| Command | What it runs |
|---|---|
| `make check` | The validator, the generated-view drift guards, the search bench gate, the site check, and the `sorry` fence. Counterexamples and the Lean audit are their own targets. |
| `make regen` | Rewrites the generated views: `ledger/INDEX.md`, `ledger/CATALOG.md`, `ledger/EDGES.tsv`, `ledger.json`, `MathDept.lean`, `docs/MAP.md`. |
| `make lean` | `lake build`, then the axiom audit, cached to `audit/latest.json` with the toolchain, the Mathlib and Tau Ceti revisions Lake resolved, and one digest over the Lean sources, `lean-toolchain` and `lake-manifest.json`. |
| `make counterexamples` | Loads and verifies every script in `counterexamples/`. |
| `make test` | The pytest suite: the axiom audit of the real Lean results, every counterexample witness, the validator's refusals of a status without its support, a drifted statement and private words in public text, and a release that keeps private provenance private. |
| `make site` | Builds the reading site into `build/site/` (gitignored); the `site` workflow publishes it to GitHub Pages on every push to `main`. |
| `make figures` | Redraws `figures/MD_####.svg` from every counterexample script that carries `--svg`; commit the result. |

Underneath those:

- `python -m mdept.query "<question>" [-k N] [--exact] [--topic T] [--status S]
  [--consumer NAME] [--resolve MDR:...] [--json]` ranks both ledgers against the words
  from any directory in the family, prints the hits above the score floor as cards, and
  reports what a request token became; `--exact` matches substrings as typed, and one
  `MD_####` prints that entry's card. It is step 0 of `docs/protocol.md`.
- `python -m mdept.bench [--check] [--misses]` scores the search on `bench/queries.yaml`.
- `python -m mdept.view --consumer NAME --write|--check [--out PATH]` generates that
  consumer's own `docs/MATH.md`: what it raised, where it cites, what is still pending.
- `python -m mdept.site --repo R --out DIR|--check` builds the reading site: from this
  repo the public ledger, from `math-dept-private` both ledgers with the private fields.
  An entry without `## In plain words` fails the build while `config.REQUIRE_PLAIN_WORDS` is
  on, and shows a pending placeholder only while the flag is off; with the section, it is badged
  unreviewed until `plain_words_checked` carries the date John cleared it. `--check`
  fails on an unclosed `$`, a dangling link inside the site, or a non-SVG figure.
- `python -m mdept.comments` (run in `math-dept-private`) files every `comment`-labelled
  issue of the private tracker into `inbox/comments/` once; `--from-json` reads a saved
  listing instead of calling `gh`.
- `python -m mdept.check [--run-counterexamples] [--family] [--lean]` validates the
  ledger. `--lean` reads the cached audit JSON and fails if it is stale against the Lean
  sources or the version files (a version step with no `make lean` is stale), and
  refuses a record of an older schema. `--family` resolves sibling repos through the private repo's `repos.yaml`, so
  it belongs to a session in `math-dept-private`.
- `python -m mdept.check --entry MD_0007 [--entry ...]` is one entry's gate while other
  sessions share the checkout: every invariant over the named entries and their own
  files, other entries' files ignored, I16 and I23 left to the full run (the module
  docstring has the rules). I23 (public text) also skips in the private repo's run.
- `python -m mdept.inbox_status` (run in `math-dept-private`) prints an inbox run's
  measure, `new=<n> closable_open=<n> entries_without_current_fidelity=<n>
  check_fails=<n> later_day_owed=<n> unsettled=<n> parked=<n>`, then the names behind
  each nonzero count (the module docstring defines them; `later_day_owed` names each
  conjectured entry with a proof that owes its later-day check, the first day it may run
  and the settle date; the last two lines split the open and conjectured entries that are
  not proof-owed into `unsettled` and `parked` by their attempt days since the last
  statement edit or unpark, each with its last attempt and its minutes and tokens spent).
- `python -m mdept.index --check` regenerates the views in memory and fails on drift.
- `python -m mdept.audit all --json` is the contract the validator consumes: sorry scan,
  per-declaration axioms and pretty-printed types, counterexample results.
- `python -m mdept.refute --all` verifies every counterexample witness.
- `python -m mdept.new` allocates the next ID with provenance pre-filled and writes, in
  the same call, the ledger file and, in the private repo, the attempt record
  `triage/MD_####.md` (role line and an empty attempts table, ready for `mdept.row`); it
  writes neither when either exists. Its last line of output is `allocated MD_####`.
- `python -m mdept.row MD_0007 --stage S3 --tried T --showed S --time "12 min" --model M
  [--date D]`, or `--from-file FILE` for a batch, appends attempt rows to
  `triage/MD_####.md` from either repo (`--root` defaults to the nearest ancestor with
  `ledger/`). It validates every row before writing any and prints `row MD_0007 S3` per
  row; the rules are in its module docstring. `--check` with either form is the dry run:
  every refusal applied, nothing written, `ok <n> rows would be written` or the `FAIL`
  line a real run prints.
- `python -m mdept.settle MD_0007 --status S --by WHO --model M [--how H] [--date D]
  [--checked-by D] [--decl NAME] [--merged-into ID]` is the way a lead sets status: it
  writes `status` and `provenance.settled_by` (for `proven-formal` also the formal
  pointer and `statement_hash` from `audit/latest.json`), touches no other line, and
  keeps the edit only when the entry's scoped check passes.
- `python -m mdept.release MD_0007 [MD_0008 ...]` moves one or several settled entries
  from private to public as one batch and abstracts their provenance; `--dry-run` reports
  the whole batch's plan and preflight. A release of several entries is one batch call,
  never a loop of single releases, and a loop of runs that change state stops at its
  first failure (41 single releases launched in a loop written to carry on all failed and
  rolled back on 26 October 2026). The rules are under Release in `docs/protocol.md`.
- `python scripts/gen_root.py --write` regenerates `MathDept.lean` after adding or moving
  a module; `repo-outline --write` regenerates `docs/MAP.md` after adding or moving a
  symbol. Both have `--check` guards that fail while stale.
- `python -m pytest -v` runs everything. Lean-dependent tests skip loudly without `lake`
  unless `MATHDEPT_REQUIRE_LEAN=1`.
- Lean directly: `lake build`, then `lake env lean scripts/AxiomAudit.lean`.

## Git

This repo owns its own `.git`, and git operations here scope to it.

- `git pull` on `main` is the first action of a session here, before reading deeply or
  editing, so every change starts from the current remote state.
- Commit to `main` when working solo. A branch and a pull request are for a collaborator's
  review, not a solo ritual.
- Commit generated views in the same commit as the change that caused them, so any
  checkout passes `make check`.
- Push before ending the session.
