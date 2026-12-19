#!/usr/bin/env python3
"""Read-only offline health check for patelsahil2k03.github.io.

Runs the repository's own safety, claims, card, index, and unit checks and reports git/runtime state.
Exit 0 if all checks pass, 1 otherwise.
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


def run(label, cmd):
    r = subprocess.run(cmd, cwd=ROOT, env=ENV, capture_output=True, text=True)
    ok = r.returncode == 0
    detail = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or [""])[-1]
    print(f"  {'OK  ' if ok else 'FAIL'} {label:28s} {detail}")
    if not ok and r.stderr.strip():
        for line in r.stderr.strip().splitlines()[:8]:
            print(f"       {line}")
    return ok


def main():
    print(f"doctor: {ROOT}")
    node = subprocess.run(["node", "-v"], capture_output=True, text=True)
    node_ver = node.stdout.strip() if node.returncode == 0 else "missing"
    git_st = subprocess.run(["git", "status", "-sb"], cwd=ROOT, capture_output=True, text=True)
    branch_line = (git_st.stdout.strip().splitlines() or ["?"])[0]
    dirty = max(0, len(git_st.stdout.strip().splitlines()) - 1)
    print(f"  INFO node={node_ver}  git={branch_line}  changed_entries={dirty}")

    required = ["public/resume.pdf", "public/images/hero/profile.jpg", "public/preview.png", "docs/CLAIMS_LEDGER.md"]
    missing = [p for p in required if not (ROOT / p).is_file()]
    assets_ok = not missing
    print(f"  {'OK  ' if assets_ok else 'FAIL'} {'required assets':28s} {'all present' if assets_ok else ', '.join(missing)}")

    checks = [
        ("claims ledger", [sys.executable, "tools/checks/check_claims.py"]),
        ("public safety", [sys.executable, "tools/checks/check_public_safe.py"]),
        ("agent card", [sys.executable, "tools/agent-guard/build_card.py", "--check"]),
        ("pending index", [sys.executable, "tools/checks/build_pending_index.py", "--check"]),
        ("agent-guard tests", [sys.executable, "-m", "unittest", "discover", "-s", "tools/agent-guard/tests"]),
        ("portfolio tests", [sys.executable, "-m", "unittest", "discover", "-s", "tests"]),
    ]
    results = [assets_ok, *(run(name, cmd) for name, cmd in checks)]
    passed = sum(results)
    print(f"doctor: {passed}/{len(results)} passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
