#!/usr/bin/env python3
"""Lane manager pipeline bug bounty: klaim atomik, status, remainder, ledger.
Pakai: lane.py claim <program> | status | remainder <program> <teks> | done <program> <verdict>"""
import json, pathlib, sys, datetime
ROOT = pathlib.Path.home() / "workspace/bugbounty/lanes"
ROOT.mkdir(parents=True, exist_ok=True)
def lane(name): return ROOT / name
cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
if cmd == "claim":
    d = lane(sys.argv[2])
    try:
        d.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        print(f"LANE SUDAH DIKLAIM: {sys.argv[2]}"); sys.exit(1)
    (d / ".claim-slot").write_text(datetime.datetime.now().isoformat())
    for sub in ("evidence", "poc", "kit"): (d / sub).mkdir()
    (d / "FINDINGS.md").write_text(f"# FINDINGS {sys.argv[2]}\n")
    print(f"claimed {d}")
elif cmd == "status":
    for d in sorted(ROOT.iterdir()):
        if d.is_dir():
            rem = (d / "remainder.md").read_text().count("\n- ") if (d / "remainder.md").exists() else 0
            print(d.name, "remainder:", rem, "done:" , (d / "DONE").exists())
elif cmd == "remainder":
    d = lane(sys.argv[2]); d.mkdir(parents=True, exist_ok=True)
    with open(d / "remainder.md", "a") as f: f.write(f"- [{datetime.date.today()}] {' '.join(sys.argv[3:])}\n")
    print("remainder dicatat")
elif cmd == "done":
    d = lane(sys.argv[2])
    (d / "DONE").write_text(f"{datetime.datetime.now().isoformat()} {' '.join(sys.argv[3:])}\n")
    print("lane ditutup:", sys.argv[2])
