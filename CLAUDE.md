# math-dept

A public ledger of the mathematical statements that sit between a published result
and an application of it. Applying a theorem quietly stipulates a few statements in
between: a hypothesis the application only nearly satisfies, a discrete version of a
continuous claim, an ordering nobody proved. Each such stipulation becomes one entry
here, and each entry is proven, conjectured, or refuted, with provenance. Proofs are
Lean 4 + Mathlib + Tau Ceti; validation and refutation are Python (the `mdept`
package). The repo is consumed by reading and citation. It imports nothing: no consumer
code, no simulation, no application internals.

These house rules are self-contained and this file `@import`s nothing. The repo is
public, so a session that has never seen the wider family conventions must be able to
work here from this file and the pages it names.

## Place in the family

Consumers cite entries by ID and read them. They never import this repo, and it never
reaches back into them.

A private sibling, `math-dept-private`, holds the source extracts, the request inbox,
the triage records, and unreleased entries with their Lean modules. It depends on this
package; the dependency never runs the other way, so nothing public imports, builds on
or points at a private file. Releasing an entry moves its files from private to public
without renaming anything, so an outside citation keeps resolving.

A public entry may name an unreleased ID (an entry is private because it is still being
worked on, not because it is secret): the public checks read a well-formed ID the public
ledger lacks as held in the private ledger, and the private repo resolves every ID
through both ledgers (`resolver` and `held` in `mdept/family.py`; the checks:
`docs/CONVENTIONS.md`, "One statement per entry, and IDs are permanent").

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
| `docs/commands.md` | Every command and its flags. Read it before running an `mdept` module or a make target you have not used here. |
| `.claude/rules/lean.md` | Loads by itself on a Lean, Lake or audit file: Tau Ceti, the version step, the audit. |
| `ledger/INDEX.md` | Generated. Grep the ID here first; it is the fastest route to an entry. |
| `ledger/CATALOG.md` | Generated. Every entry in one line by topic. `ledger/EDGES.tsv` is every link as a row. |
| `ledger/TEMPLATE.md` | The entry template: closed key set plus the five body headings. |
| `bibliography.md` | Citations only, topic-indexed. Nothing is paraphrased here. |
| `counterexamples/` | `MD_0007_slug.py` files, each defining `refute() -> Witness`. |
| `proofs/` | Informal proofs, each with a Formalization blockers section. |
| `MathDept/` | Lean: `Defs/` (shared definitions), `Results/` (settled), `Conjectures/` (`sorry` allowed), `Smoke.lean`. |
| `.claude/skills/{prove,refute,math-extract,lean-review}/` | The working procedures for each job. |
| `.claude/skills/math-rounds/` | The entry point of a math run: the worklist of what is open, put to John, then handed to `math-orchestration`. |
| `docs/MAP.md` | Generated file map (`repo-outline`). Read it to find a symbol. |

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
- **A lead sets status with `python -m mdept.settle`**, which keeps the edit only when the
  entry's scoped check passes.
- **A release of several entries is one batch call** of `python -m mdept.release`, never
  a loop of single releases, and a loop of runs that change state stops at its first
  failure (41 single releases launched in a loop written to carry on all failed and
  rolled back on 26 October 2026).

## Statement fidelity comes before any proof effort

Write the statement with every quantifier and every hypothesis explicit, then round trip
it before spending anything on a proof: a different context (a different agent, not the
one that wrote the formalization) informalizes the formal statement back into prose, and
the two prose versions are compared. Do this for the ledger statement, and again for the
Lean statement before the first proof attempt. An hour spent proving the wrong statement
produces a confident wrong entry that others cite. A Tau Ceti definition used in a
Statement is read in the round trip like our own: its unfolded meaning is compared.

Three signals mean the formalization is probably wrong, not the mathematics: the
statement is **false**, the statement is **suspiciously easy**, or the statement **does
not imply the downstream use**. On any of them, re-examine the statement before touching
the proof.

Search Tau Ceti and Mathlib for a statement before proving it.

## `sorry` lives only under `MathDept/Conjectures/`

`Conjectures/` may carry `sorry`, and its statements must still typecheck.
`MathDept/Results/`, `MathDept/Defs/`, and `MathDept/Smoke.lean` are audited: every
declaration's axioms must lie within {`propext`, `Classical.choice`, `Quot.sound`} plus
the per-declaration lines in `audit/axiom-allowlist.txt`. The audit (`make lean`) is the
real fence; the `sorry` grep is only the cheap first pass. A `native_decide` proof is
refused unless that declaration has an allowlist line, because it moves the trust from
the kernel to the compiler and that trade should be a recorded decision.

## Provenance is required on every non-merged entry

Public provenance is abstract: `raised_by` carries a `repo` name and one neutral
`domain` line; the application's document, its anchor and the rationale stay in the
private repo, which is what lets released entries be public at all. `stipulated_by` and
`settled_by` are public and carry who (john, claude, or both), the date, and the model:
the ledger reconstructs who and what settled each statement, years later, from the repo
alone. An anchor names the consumer document's own identifier, not its wording; the
grammar is `mdept/anchors.py` and `docs/CONVENTIONS.md`, "An anchor names an
identifier, not wording".

## Trust tiers

`forum` and `draft` bibliography sources are never the source of a `cited` entry: a
`cited` entry rests on a paper, book, notes, or mathlib source. A forum answer or a draft
may inform an entry, appear in its notes, or seed a conjecture, never settle one.

## Prose

- **No em dashes.** Use a period, a comma, a colon, or parentheses. Invariant I17 greps
  every `.md` for U+2014 and fails the check.
- **LaTeX readable as source.** Inline `$...$` and display `$$...$$`, with every symbol
  defined in the Statement or Hypotheses of the same entry.
- **Living documents.** Every file states what is. When an approach changes, rewrite the
  passage and delete what it replaced; git holds the history.

## Commands

`make check` before every commit (the validator, the generated-view drift guards, the
search bench gate, the site check, the `sorry` fence); `make regen` rewrites the
generated views; `make lean` builds and audits the Lean; `make counterexamples`,
`make test`, `make site`, `make figures`. `python -m mdept.query "<question>"` is step
0 of `docs/protocol.md`. Every flag and every other command: `docs/commands.md`.

## Git

This repo owns its own `.git`, and git operations here scope to it.

- `git pull` on `main` is the first action of a session here, before reading deeply or
  editing, so every change starts from the current remote state.
- Commit to `main` when working solo. A branch and a pull request are for a collaborator's
  review, not a solo ritual.
- Commit generated views in the same commit as the change that caused them, so any
  checkout passes `make check`.
- Push before ending the session.
