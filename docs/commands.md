# Commands
<!-- role: runbook | status: current 2026-12-07 | cited-by: CLAUDE.md -->

Every command of the repo, what it runs and when to use it. A module's docstring holds
its full rules.

| Command | Runs | Use it |
|---|---|---|
| `make check` | `python -m mdept.check`, `python -m mdept.index --check`, `python -m mdept.bench --check`, `python -m mdept.site --repo . --check`, `python -m mdept.audit sorry`, `python scripts/gen_root.py --check`, `repo-outline --check` | before every commit |
| `make regen` | `python scripts/gen_root.py --write`, `python -m mdept.index`, `repo-outline --write` | after adding or moving an entry, a Lean file, or a symbol |
| `make lean` | `python -m mdept.audit all --json --write audit/latest.json`: `lake build`, then the axiom audit, cached with the toolchain, the Mathlib and Tau Ceti revisions Lake resolved, and one digest over the Lean sources, `lean-toolchain` and `lake-manifest.json` | after any Lean change or version step, to refresh what `--lean` reads |
| `make counterexamples` | `python -m mdept.refute --all` | to re-verify every witness |
| `make test` | `python -m pytest -v`: the axiom audit of the real Lean results, every counterexample witness, the validator's refusals of a status without its support, a drifted statement and private words in public text, and a release that keeps private provenance private | before a milestone commit |
| `make site` | `python -m mdept.site --repo . --out build/site` | to read the site locally; `build/site/` is gitignored and the `site` workflow publishes it to GitHub Pages on every push to `main` |
| `make site-check` | `python -m mdept.site --repo . --check` | after editing an entry body or `mdept/site.py`, the site's part of `make check` alone |
| `make figures` | `python -m mdept.figures --repo .` | after adding or changing a counterexample script that carries `--svg`; commit the redrawn `figures/` |
| `python -m mdept.query "<question>"` | both ledgers ranked by words, the hits above the score floor as cards; `-k N` hits, `--exact` (substrings as typed), `--topic`, `--status`, `--consumer`, `--resolve MDR:...` (what a request token became), `--json`; one `MD_####` prints that entry's card | step 0 of `docs/protocol.md`, from any repo in the family |
| `python -m mdept.bench` | the search benchmark over `bench/queries.yaml`: recall@1, recall@5, mean reciprocal rank, no-answer rows; `--check` fails when the mined split's recall@5 falls below its floor or a held-out split misses its target, `--misses` lists every missed row, `--file`, `--json` | after a change to the ranker, the synonyms, or an entry's `aka` or `phrasings` |
| `python -m mdept.view --consumer NAME --write` | the consumer's own `docs/MATH.md` (what it raised, where it cites, what is still pending); `--check` fails on drift, `--out` previews elsewhere | after any status change that reaches a consumer |

`python -m pytest -v` skips the Lean-dependent tests loudly without `lake` unless
`MATHDEPT_REQUIRE_LEAN=1`. Lean directly: `lake build`, then `lake env lean
scripts/AxiomAudit.lean`.

## The validator

`python -m mdept.check` also takes `--run-counterexamples`, `--lean` and `--family`.
`--lean` reads the cached audit JSON and fails if it is stale against the Lean sources or
the version files (a version step with no `make lean` is stale), and refuses a record of
an older schema. `--family` resolves sibling repos through the private repo's
`repos.yaml`, so it belongs to a session in `math-dept-private`. A repo listed in
`repos.yaml` by path that is absent fails the family check; it never skips.
`--entry MD_0007` (repeatable) is the scoped run, one entry's gate while other sessions
share the checkout: every invariant over the named entries and the files that belong to
them, other entries' files ignored, a file that belongs to no entry still reported, I16
and I23 left to the full run (I23 also skips in the private repo's run); it excludes
`--family` and `--lean`.

`python -m mdept.audit all --json` is the contract the validator consumes: sorry scan,
per-declaration axioms and pretty-printed types, counterexample results.
`python -m mdept.index --check` regenerates the views in memory and fails on drift.

`repos.yaml` lists each consumer as a bare path, as `{path, ignore, view}`, or as
`{archived: <where>}` for a repo whose files are kept off-line. A mapping may add
`retired: true` for a repo on disk that is read-only for good: every invariant reads it
as before, and only I15's missing status word there turns into a notice. The mapping's `path` may
be a list of candidate paths, each expanded (`~`) and resolved against the `repos.yaml`
directory when relative: the first that is a directory on disk is the consumer's path,
and when none is, the first fails the family check with every candidate named, so one
`repos.yaml` serves checkouts laid out differently. An archived consumer
takes no other key. Its name still resolves, so the entries and requests it raised keep
their provenance as written: I7 checks the `repo` key and leaves `doc` and `anchor`
unresolved, I21 skips the repo, I15 fails on a `cited_by` that names it (a citation
lives in a file the check can read), and `mdept.view` refuses it. `ignore`
is a list of globs matched against the repo-relative path with `*` crossing directory
separators (`outputs/*` skips that whole tree), naming what is not a citation surface;
`view` is where `mdept.view` writes, `docs/MATH.md` by default. Three things are always
skipped without being listed: tool and build directories, a nested checkout (any
subdirectory with its own `.git`, which is what a git worktree is, so a family check
does not pass or fail by whether someone is working in one), and a file that declares
itself generated in its first eight lines.

`repos.yaml` may also carry a `baseline`: a short dated list of failures a consumer owns
and fixes in its own repo. Each item has every one of `invariant` (I7, I15 or I21, the
invariants that read a consumer), `file` and `text` (literal substrings that pin the
failure line without its line number), `reason` (one sentence) and `since` (an ISO
date). With `--family`, a failure line that starts with the item's invariant and holds
both substrings prints as a `baseline:` notice carrying the date and reason, and does not
fail; every other failure fails as before; and an item that matches no failure fails as
`baseline stale`, so the list is pruned the run its failure is fixed. `apply_baseline`
in `mdept/check.py` holds the rule. I7, I15 and I21 report every violation, so a
baselined line hides none behind it.

## Writing to the ledger

- `python -m mdept.new` allocates the next ID with provenance pre-filled and writes, in
  the same call, the ledger file and, in the private repo, the attempt record
  `triage/MD_####.md` (role line and an empty attempts table, ready for `mdept.row`); it
  writes neither when either exists. Its last line of output is `allocated MD_####`.
- `python -m mdept.row MD_0007 --stage S3 --tried T --showed S --time "12 min" --model M
  [--date D]`, or `--from-file FILE` for a batch, appends attempt rows to
  `triage/MD_####.md` from either repo (`--root` defaults to the nearest ancestor with
  `ledger/`). It validates every row before writing any and prints `row MD_0007 S3` per
  row. `--check` with either form is the dry run: every refusal applied, nothing written,
  `ok <n> rows would be written` or the `FAIL` line a real run prints.
- `python -m mdept.settle MD_0007 --status S --by WHO --model M [--how H] [--date D]
  [--checked-by D] [--decl NAME] [--merged-into ID]` writes `status` and
  `provenance.settled_by` (for `proven-formal` also the formal pointer and
  `statement_hash` from `audit/latest.json`), touches no other line, and keeps the edit
  only when the entry's scoped check passes.
- `python -m mdept.release MD_0007 [MD_0008 ...]` moves one or several settled entries
  from private to public as one batch and abstracts their provenance; `--dry-run` reports
  the whole batch's plan and preflight. The rules are under Release in
  `docs/protocol.md`.
- `python scripts/gen_root.py --write` regenerates `MathDept.lean` after adding or moving
  a module; `repo-outline --write` regenerates `docs/MAP.md` after adding or moving a
  symbol. Both have `--check` guards that fail while stale.

## The private side

- `python -m mdept.inbox_status`, run in the private repo, prints an inbox run's measure
  on one line, `new=<n> closable_open=<n> entries_without_current_fidelity=<n>
  check_fails=<n> later_day_owed=<n> unsettled=<n> parked=<n>`, then the names behind
  each nonzero count; its module docstring defines each count, `check_fails` is the
  family check run in-process, baseline hits not counted, `later_day_owed` lists each
  conjectured entry with a proof whose last change has no later-day check after it, with
  the first day the check may run and the settle date, and the last two lines,
  `unsettled` and `parked`, split the open and conjectured entries that are not
  proof-owed by their attempt days since the last statement edit or unpark (the parking
  rule, as the docstring defines it), each with its last attempt and the minutes and
  tokens its rows record.
- `python -m mdept.comments` (run in `math-dept-private`) files every `comment`-labelled
  issue of the private tracker into `inbox/comments/` once; `--from-json` reads a saved
  listing instead of calling `gh`.

## The reading site

`python -m mdept.site --repo R --out DIR|--check` builds the reading site: from this repo
the public ledger, from `math-dept-private` both ledgers with the private fields. An
entry without `## In plain words` fails the build while `config.REQUIRE_PLAIN_WORDS` is
on, and shows a pending placeholder only while the flag is off; with the section, it is
badged unreviewed until `plain_words_checked` carries the date John cleared it. `--check`
fails on an unclosed `$`, a dangling link inside the site, or a non-SVG figure.
`site.toml` holds its settings for both builds: GitHub coordinates, the comment label,
the giscus values.
