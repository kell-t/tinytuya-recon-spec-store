#!/usr/bin/env python3
"""Pin-readiness anchor survey (store-bespoke, 2026-12-15).

Probe every backticked `file:line[-line]` cite in specs_draft/*.md against a
pin ref and a target ref in the .repo cache WITHOUT checking anything out:
  git show <ref>:<path>

Classification per cite:
  OK-untouched          file not in pin..target diff
  OK-identical-at-line  cited block byte-identical at the same lines
  SHIFTED               block re-located byte-identical at other lines
  FUZZ                  difflib equal-region maps the line (hand read needed)
  DEAD                  block not found (hand verify: value-bumps and prose
                        cites in Known-gaps land here and are NOT dead)
Also resolves every `test: path::Seg::seg` cite against the target tree.

Usage: pin_health_survey.py <pin-ref> <target-ref> [json-out]
Run from the store root with the recon venv python (ledger tooling note).
"""
import re, subprocess, json, difflib, os, sys, collections

STORE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REPO = os.path.join(STORE, ".repo")
PIN = sys.argv[1]
TGT = sys.argv[2]
JSON_OUT = sys.argv[3] if len(sys.argv) > 3 else None


def git(*a):
    return subprocess.run(["git", "-C", REPO] + list(a),
                          capture_output=True, text=True)


changed = set(git("diff", "--name-only", PIN + ".." + TGT).stdout.split())
cite_re = re.compile(r"`([\w./\-]+\.(?:py|md|toml|txt)):(\d+)(?:-(\d+))?`")

cites = []
for fn in sorted(os.listdir(os.path.join(STORE, "specs_draft"))):
    if fn.endswith(".md"):
        text = open(os.path.join(STORE, "specs_draft", fn)).read()
        for m in cite_re.finditer(text):
            cites.append((fn, m.group(1), int(m.group(2)),
                          int(m.group(3)) if m.group(3) else int(m.group(2))))

cache = {}
def get(ref, path):
    k = (ref, path)
    if k not in cache:
        r = git("show", f"{ref}:{path}")
        cache[k] = r.stdout.splitlines() if r.returncode == 0 else None
    return cache[k]

results = collections.Counter()
findings = []
for draft, path, l1, l2 in cites:
    pin_lines = get(PIN, path)
    tgt_lines = get(TGT, path)
    if pin_lines is None:
        results["PIN-MISSING"] += 1
        findings.append(("PIN-MISSING", draft, path, l1, l2)); continue
    if tgt_lines is None:
        results["DEAD-FILE"] += 1
        findings.append(("DEAD-FILE", draft, path, l1, l2)); continue
    if path not in changed:
        results["OK-untouched"] += 1; continue
    block = pin_lines[l1 - 1:l2]
    if tgt_lines[l1 - 1:l2] == block:
        results["OK-identical-at-line"] += 1; continue
    hit = next((i + 1 for i in range(len(tgt_lines) - len(block) + 1)
                if tgt_lines[i:i + len(block)] == block), None)
    if hit:
        results["SHIFTED"] += 1
        findings.append(("SHIFTED", draft, path, l1, l2, hit)); continue
    best = next((j1 + (l1 - 1 - i1) + 1
                 for tag, i1, i2, j1, j2 in
                 difflib.SequenceMatcher(None, pin_lines, tgt_lines).get_opcodes()
                 if tag == "equal" and i1 <= l1 - 1 < i2), None)
    if best:
        results["FUZZ-equal-region"] += 1
        findings.append(("FUZZ", draft, path, l1, l2, best))
    else:
        results["DEAD"] += 1
        findings.append(("DEAD", draft, path, l1, l2))

print("total cites:", len(cites), "unique files:", len({c[1] for c in cites}))
for k, v in sorted(results.items()):
    print(f"{k}: {v}")
for f in findings:
    print(" | ".join(map(str, f)))

test_re = re.compile(r"test:\s*([\w./\-]+\.py)::([\w:<>. +\-]+)")
tcites = set()
for fn in sorted(os.listdir(os.path.join(STORE, "specs_draft"))):
    if fn.endswith(".md"):
        for m in test_re.finditer(open(os.path.join(STORE, "specs_draft", fn)).read()):
            tcites.add((fn, m.group(1), m.group(2)))
miss = []
for draft, tpath, seg in sorted(tcites):
    tl = get(TGT, tpath)
    if tl is None:
        miss.append([draft, tpath, seg, "FILE-MISSING"]); continue
    blob = "\n".join(tl)
    for p in (x.strip().rstrip(".") for x in re.split(r"::|,", seg)):
        if p and ("def " + p not in blob) and (p not in blob):
            miss.append([draft, tpath, seg, "SEGMENT-MISSING"]); break
print("test: cites:", len(tcites), "missing-at-target:", len(miss))
for m in miss:
    print("TEST-MISS", m)

payload = {"pin": PIN, "target": TGT, "cites": len(cites),
           "counts": dict(results),
           "findings": [list(map(str, f)) for f in findings],
           "test_cites": len(tcites), "test_missing": miss}
if JSON_OUT:
    json.dump(payload, open(JSON_OUT, "w"), indent=1)
    print("wrote", JSON_OUT)
