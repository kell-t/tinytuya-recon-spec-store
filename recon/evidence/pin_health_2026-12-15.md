# Pin health survey — 2026-12-15 (read-only, readiness scope)

Trigger: GitHub `releases/latest` = **v1.22.0** (published 2026-12-14T18:09:12Z)
> store pin v1.21.2 @ `e5ca5a7de5270d259efff03d20cfebcc32d132ac`.
Annotated tag `c9b52c73105f5da8187d8b03e5b487eba9ede34f` → commit
`113611d0268ac42dd60aa962e2a5c6034bb12ace` (per pin law: tag object resolved
via `GET /git/tags/`). `compare/pin...master` → **ahead_by 5** (window = the
tag; no unreleased master commits).

Window (5 no-merge commits):
- `113611d` v1.22.0 - Clean Socket Shutdown & Preserved Spaces (#785)
- `da50347` fix(wizard): forward discover to poll_and_display() so -no-broadcasts applies (#781)
- `c97d404` XenonDevice: set_socketPersistent(False) ends a receive() blocked in another thread (#779)
- `7cd1f74` fix: opt-in set_preserve_spaces() keeps spaces inside payload JSON (#777)
- `d2cad27` build(deps-dev): bump pylint 4.1.3→4.1.4 (#778)

Diff pin→v1.22.0: 11 files modified, **0 file deletions/renames**
(API.md, README.md, RELEASE.md, requirements-dev.txt, tests.py,
Contrib/IRRemoteControlDevice.py, Contrib/RFRemoteControlDevice.py,
`__init__.py`, core/XenonDevice.py, core/core.py, wizard.py).

Method: all 306 `file:line` backticked cites extracted from `specs_draft/*.md`
(37 unique files; superset of the 2026-11-14 method — that survey counted
Anchor lines only, this probe includes prose cites) checked via
`git show <ref>:<path>` in the `.repo` cache at pin vs target. Classification:
untouched-file / byte-identical-at-cited-lines / SHIFTED (block re-located
byte-identical elsewhere) / FUZZ (difflib equal-region map, needs hand read) /
DEAD. Script promoted to `recon/scripts/pin_health_survey.py` (argv:
`<pin-ref> <target-ref>`), JSON sidecar `pin_health_2026-12-15.json`.

## Headline

- **0 DEAD-FILE, 0 dead requirements at v1.22.0.** 263 untouched, 14
  byte-identical-at-line, 26 SHIFTED, 1 FUZZ, 2 raw-DEAD — all three
  hand-cleared:
  - `tinytuya/core/core.py:104-106` (packaging-surface "Single-source version
    declaration" Anchor): same lines at target, only the value bumped
    `version_tuple = (1, 22, 0)` — anchor live (same class as the 11-14 FUZZ).
  - `tinytuya/core/core.py:104-105` in cli-wizard-tools `## Known gaps` prose:
    stale-version comment line inside a drift note, not an Anchor; prose
    refresh belongs to the re-pin lockstep sweep.
  - `tinytuya/wizard.py:283-313` (Wizard poll prompt + write-back): prompt
    block byte-identical at the cited lines; `poll_and_display(...)` call
    gained `discover=discover` (#781) shifting the write-back tail — anchor
    region live, re-check tail line numbers at re-pin.
- SHIFTED concentration (mechanical re-anchor wave at re-pin):
  `tinytuya/core/XenonDevice.py` 20 (all #779 reorderings — every block
  re-located byte-identical, largest moves `:552→:595`, `:595→:275`,
  `:893→:704`), `tinytuya/__init__.py` 3 (docstring gained the
  `set_preserve_spaces` line), `tests.py` 2, `README.md:508→509`,
  `API.md:727→745` (CAUTION / rate-limit doc lines).
- All **29 `test:` cites** resolve in `tests.py` at target (0 missing).

## Tier-A re-read vs drafts (removal-check law on OLD clauses)

`relnote_v1.22.0.txt` staged. All three behavioral entries are **additive —
zero contradiction classes**:
- **#777 preserve_spaces**: opt-in; *default still removes every space*. No
  draft clause asserts payload-space behavior beyond the default; greps for
  space/stripping clauses hit only the getpass key-whitespace requirement
  (different concern). New setter appears in the `__init__.py` docstring
  catalog — packaging "top-level namespace" requirement enumerates no fixed
  setter list, unaffected.
- **#779 socket shutdown**: changes what happens when another thread closes a
  non-persistent device's socket mid-`receive()`. No draft clause asserts the
  old wait-out-timeout-then-reconnect behavior (device-control grep:
  retry/close/persistent clauses all survive verbatim per the SHIFTED probe —
  every cited block byte-identical, merely relocated). Monitor requirement
  uses persistent sockets — untouched.
- **#781 wizard `-no-broadcasts`**: poll step now honors `discover`. The
  Wizard-poll requirement's text (prompt → `poll_and_display()` → write-back)
  is still true; flag-forwarding is additive.
- IR/RF Contrib compact `json.dumps` — relnote says bytes unchanged either
  way; no device-types clause asserts nested serialization separators.

Additive queue for the post-re-pin grounding wave: `set_preserve_spaces`
docstring-catalog + default clause (#777), wizard discover-forwarding
(#781), IR/RF compact serialization note, `set_socketPersistent(False)`
interrupt semantics (#779).

## Re-pin costing

Mechanically cheap: 26-anchor re-anchor wave (all byte-identical relocation),
1 value-bump re-check (version_tuple), wizard write-back tail re-check,
doc line re-anchors README:509 / API.md:745. Deep removal-resweep over the
5-commit window per NEXT-PASS 5 at re-pin time (0 deleted files; 0
removal-keyword subjects among the 5).

Pin and fleet/specs UNCHANGED (survey evidence only). Re-pin remains
OWNER-GATED. **OWNER ACTION: approve re-pin to v1.22.0 @
`113611d0268ac42dd60aa962e2a5c6034bb12ace`.**
