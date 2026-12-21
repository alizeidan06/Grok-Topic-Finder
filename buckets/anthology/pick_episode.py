#!/usr/bin/env python3
"""Randomly pick one unused episode from the Bucket 7 Anthology pool and mark it used.

Pool: 247 original episodes — 156 from The Twilight Zone (1959-1964) and
91 from Are You Afraid of the Dark? (1992-2000).

Usage:
  python3 pick_episode.py              # pick 1 unused episode and mark it used
  python3 pick_episode.py --peek       # dry-run: pick 1 unused episode without marking it used
  python3 pick_episode.py --peek 3     # dry-run: pick 3 unused episodes without marking them used
  python3 pick_episode.py status       # show total / used / unused counts
  python3 pick_episode.py reset --yes  # clear used_episodes.json so all 247 are unused again
"""
import argparse
import datetime as dt
import fcntl
import json
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPISODES_FILE = HERE / "episodes.json"
USED_FILE = HERE / "used_episodes.json"
LOCK_FILE = HERE / ".used_episodes.lock"


def load_json(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json_atomic(path: Path, data) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def format_episode(ep: dict) -> str:
    return (
        f"ID:      {ep['id']}\n"
        f"Show:    {ep['show']}\n"
        f"Episode: {ep['title']} ({ep['code']})\n"
        f"Summary: {ep['summary']}\n"
        f"Plot:    {ep['plot']}\n"
    )


def pick(seed=None):
    """Pick one unused episode, mark it used in used_episodes.json, and return (episode, unused_left)."""
    rng = random.Random(seed)
    episodes = load_json(EPISODES_FILE, [])
    with open(LOCK_FILE, "w", encoding="utf-8") as lock_fh:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
        used = load_json(USED_FILE, [])
        used_ids = {u["id"] for u in used}
        unused = [e for e in episodes if e["id"] not in used_ids]
        if not unused:
            return None, 0
        choice = rng.choice(unused)
        used.append({
            "id": choice["id"],
            "show": choice["show"],
            "code": choice["code"],
            "title": choice["title"],
            "used_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        })
        save_json_atomic(USED_FILE, used)
        return choice, len(unused) - 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Bucket 7 Anthology no-repeat episode picker")
    parser.add_argument("command", nargs="?", default="pick", choices=["pick", "status", "reset"])
    parser.add_argument("--peek", nargs="?", const=1, type=int, default=0,
                        help="Dry-run: sample N unused episodes without marking them used")
    parser.add_argument("--yes", action="store_true", help="Confirm reset")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    episodes = load_json(EPISODES_FILE, [])

    if args.command == "status":
        with open(LOCK_FILE, "w", encoding="utf-8") as lock_fh:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
            used = load_json(USED_FILE, [])
            used_ids = {u["id"] for u in used}
            used_in_pool = len([e for e in episodes if e["id"] in used_ids])
            unused_count = len([e for e in episodes if e["id"] not in used_ids])
        print(f"total {len(episodes)} | used {used_in_pool} | unused {unused_count}")
        return 0

    if args.command == "reset":
        if not args.yes:
            print("Pass --yes to clear used_episodes.json", file=sys.stderr)
            return 2
        with open(LOCK_FILE, "w", encoding="utf-8") as lock_fh:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
            save_json_atomic(USED_FILE, [])
        print(f"Reset complete. {len(episodes)} unused episodes available.")
        return 0

    if args.peek:
        rng = random.Random(args.seed)
        with open(LOCK_FILE, "w", encoding="utf-8") as lock_fh:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
            used = load_json(USED_FILE, [])
            used_ids = {u["id"] for u in used}
            unused = [e for e in episodes if e["id"] not in used_ids]
        n = min(args.peek, len(unused))
        if n == 0:
            print("No unused episodes left in Bucket 7.", file=sys.stderr)
            return 1
        picks = rng.sample(unused, n)
        if args.json:
            print(json.dumps(picks, indent=2, ensure_ascii=False))
        else:
            for i, ep in enumerate(picks, 1):
                if n > 1:
                    print(f"=== PEEK {i}/{n} ===")
                print(format_episode(ep))
        return 0

    choice, left = pick(args.seed)
    if choice is None:
        print("No unused episodes left in Bucket 7. Run `pick_episode.py reset --yes` to reset.", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(choice, indent=2, ensure_ascii=False))
    else:
        print(format_episode(choice))
        print(f"Remaining unused: {left} / {len(episodes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
