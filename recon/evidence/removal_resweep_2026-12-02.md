# Deep removal-resweep — v1.20.0..v1.21.2 (re-pin pass 2026-12-02)

Script: `recon/scripts/removal_resweep_window.py` (stdlib; window constants edited per re-pin).
Window: old pin `8512d836` (v1.20.0) → new pin `e5ca5a7d` (v1.21.2), 92 non-merge commits / 138 total.

Results:
- **Commit cites**: 70 unique `[commit <12-hex>]` cites across `specs_draft/*.md` — all
  cat-file-resolvable in `.repo` AND `merge-base --is-ancestor` to the new pin. 0 failures.
- **Removal-keyword subject triage**: 1 hit — `3bff8c8` "send_retry_limit: leave
  receive-only recovery alone; drop stale reconnect attempts" (part of the #754 series;
  behavior covered by RELEASE.md v1.21.0 § Send retries and the re-pin edit to
  device-control "set_multiple_values adapts…"; internal reconnect-queue mechanics,
  no requirement asserts the dropped behavior).
- **Anchor-file deletions/renames**: none — no anchor-cited file was deleted or renamed
  away at the new pin (gate at the new pin GREEN independently confirms every anchor).
- **Tier-A window review**: full RELEASE.md v1.21.0/1.21.1/1.21.2 read at the pin
  (#748/#762/#767/#754/#735/#770/#759/#761/#755/#756/#757/#758/#750/#765/#766/#769/#763,
  plus v1.21.2 #775 set_bulb_type fix + #774 CI) — the 12 survey behavioral re-read
  candidates dispositioned: 2 spec contradictions fixed (packaging interpreter floor;
  set_multiple_values retry-limit clause), 10 additive/no-assertion (no draft clause
  contradicted; new surfaces queued for the NEXT-PASS Tier-A grounding wave).

Verdict: 0 dead requirements, 0 non-ancestral cites, 0 orphaned anchors at v1.21.2.
