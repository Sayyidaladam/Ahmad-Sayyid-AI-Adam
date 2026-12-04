#!/usr/bin/env python3
"""Check that the public lab's research-state displays agree with the vault.

Added VER-036 after the VER-026 audit found the lab's Indonesian strings
live in two layers (static HTML fallback + JS language data) and had
drifted apart repeatedly (benchmark counts, stage numbers, dossier
status). This script checks the specific agreements that kept breaking:

  1. vault/manifest.yaml state == the state named in the lab's hero chip
     (all three languages), the citation box, and the vault-summary JSON
     generator.
  2. The static HTML fallback for the hero chip and the dashboard stage
     card matches the Indonesian JS strings exactly.
  3. The 13-stage pipe's "now" index equals the manifest state's index
     in the canonical STATES list.

Run: python3 scripts/check_lab_consistency.py  (exit 1 on any mismatch)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

manifest = (ROOT / "vault" / "manifest.yaml").read_text(encoding="utf-8")
m = re.search(r"^state:\s*(\S+)\s*$", manifest, flags=re.M)
if not m:
    print("FAIL: no state: line in vault/manifest.yaml")
    sys.exit(1)
state = m.group(1)

lab = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")

# 1a. hero chip, all three JS language blocks + static fallback
chips = re.findall(r"chip2:'([^']*)'", lab)
if len(chips) != 3:
    errors.append(f"expected 3 chip2 strings, found {len(chips)}")
for c in chips:
    if state not in c:
        errors.append(f"chip2 does not name state {state}: {c!r}")
static_chip = re.search(r'data-i18n="chip2">([^<]*)', lab)
if not static_chip:
    errors.append("static chip2 element not found")
elif chips and static_chip.group(1) != chips[0]:
    errors.append(
        f"static chip2 {static_chip.group(1)!r} != JS chip2 {chips[0]!r}"
    )

# 1b. citation box state
cite = re.search(r"state ([A-Z_]+)\)", lab)
if not cite:
    errors.append("citation-box state not found")
elif cite.group(1) != state:
    errors.append(f"citation box says state {cite.group(1)}, manifest says {state}")

# 1c. vault-summary JSON generator state
vs = re.search(r"vault_state:'([^']*)'", lab)
if not vs:
    errors.append("vault_state in JSON generator not found")
elif vs.group(1) != state:
    errors.append(f"JSON generator vault_state {vs.group(1)!r} != manifest {state!r}")

# 2. dashboard stage card: static fallback == Indonesian JS string
dash_js = re.findall(r"dash3p:'([^']*)'", lab)
static_dash = re.search(r'data-i18n="dash3p"[^>]*>([^<]*)', lab)
if len(dash_js) != 3:
    errors.append(f"expected 3 dash3p strings, found {len(dash_js)}")
if not static_dash:
    errors.append("static dash3p element not found")
elif dash_js and static_dash.group(1) != dash_js[0]:
    errors.append("static dash3p != JS dash3p (Indonesian)")

# 3. pipe "now" index == index of state in STATES
states_m = re.search(r"var STATES=\[([^\]]*)\]", lab)
pipe_m = re.search(r"i<(\d+)\?' done':i===(\d+)\?' now'", lab)
if not states_m or not pipe_m:
    errors.append("STATES list or pipe renderer not found")
else:
    states = [s.strip().strip("'") for s in states_m.group(1).split(",")]
    if state not in states:
        errors.append(f"state {state} not in lab STATES list")
    else:
        want = states.index(state)
        got = (int(pipe_m.group(1)), int(pipe_m.group(2)))
        if got != (want, want):
            errors.append(f"pipe now-index {got} != state index {want}")

if errors:
    for e in errors:
        print("FAIL:", e)
    sys.exit(1)
print(f"Lab consistency: OK (state {state} agrees across manifest, chips, citation, JSON, pipe)")
