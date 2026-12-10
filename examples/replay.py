"""Replay a bundled game using only Python and this checkout."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "tests" / "data" / "replays"


def main() -> None:
    sys.path.insert(0, str(ROOT / "src"))
    from propertyrl.engine import read_log, replay_log

    hashes = json.loads((ARCHIVE / "expected_hashes.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", nargs="?", choices=[*sorted(hashes), "all"], default="official_2p")
    game = parser.parse_args().game
    for name in sorted(hashes) if game == "all" else [game]:
        log = read_log(ARCHIVE / f"{name}.jsonl")
        engine = replay_log(log)
        digest = engine.state_hash()
        if digest != hashes[name] or digest != log["header"]["final_state_hash"]:
            raise SystemExit(f"{name} failed verification. Got {digest}, expected {hashes[name]}")
        print(f"{name} | {len(log['decisions'])} decisions | final state verified")
        print(digest)


if __name__ == "__main__":
    main()
