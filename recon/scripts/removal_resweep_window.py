#!/usr/bin/env python3
# Deep removal-resweep v1.20.0..v1.21.2 for the tinytuya store (stdlib-only).
# 1) every [commit <12-hex>] cite in specs_draft resolves and is ancestral to the pin
# 2) window commit-subject removal-keyword triage vs anchor files
# 3) deleted/renamed files in the window vs the anchor set
import json, re, subprocess, sys, pathlib

STORE = pathlib.Path("/opt/data/agent-github-spec-store/github/jasonacox/tinytuya")
REPO = STORE / ".repo"
OLD, NEW = "8512d8364a9d0e351bbec2597bafa17595545b13", "e5ca5a7de5270d259efff03d20cfebcc32d132ac"

def git(*a, input=None):
    r = subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, input=input)
    return r.returncode, r.stdout

# 1) commit cites
cites = set()
for f in (STORE / "specs_draft").glob("*.md"):
    cites |= set(re.findall(r"\[commit ([0-9a-f]{12})\]", f.read_text()))
bad = []
for c in sorted(cites):
    rc, _ = git("cat-file", "-e", c + "^{commit}")
    if rc != 0:
        bad.append((c, "unresolvable")); continue
    rc, _ = git("merge-base", "--is-ancestor", c, NEW)
    if rc != 0:
        bad.append((c, "not-ancestral"))
print(f"commit cites: {len(cites)} checked, {len(bad)} bad", bad or "")

# 2) removal-keyword subjects
rc, out = git("log", "--no-merges", "--format=%h|%s", f"{OLD}..{NEW}")
REMO = re.compile(r"\b(remove|removed|removes|drop|dropped|drops|delete|deleted|deprecat)", re.I)
hits = [l for l in out.splitlines() if REMO.search(l)]
print(f"window commits: {len(out.splitlines())}, removal-keyword subjects: {len(hits)}")
for h in hits: print("  ", h)

# 3) deleted/renamed files in window vs anchor set
rc, out = git("diff", "--name-status", "-M", f"{OLD}..{NEW}")
anchors = set()
for f in (STORE / "specs_draft").glob("*.md"):
    for m in re.findall(r"`([^`]+?\.py|[^`]+?\.md|setup\.py|pyproject\.toml)(?::[\d,\- ]+)?`", f.read_text()):
        anchors.add(m)
touched_bad = []
for line in out.splitlines():
    parts = line.split("\t")
    st = parts[0]
    if st.startswith("D") or (st.startswith("R")):
        paths = parts[1:]
        for p in paths:
            if p in anchors:
                # D of an anchor path is only bad if the anchor file is gone at NEW
                rc2, _ = git("cat-file", "-e", f"{NEW}:{p}")
                if rc2 != 0:
                    touched_bad.append((st, p))
print("anchor-file deletions/renames gone at NEW:", touched_bad or "none")
print("REMOVAL-RESWEEP DONE")
