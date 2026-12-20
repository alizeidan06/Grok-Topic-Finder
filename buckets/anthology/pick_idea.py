#!/usr/bin/env python3
"""Bucket 7 - Anthology: randomly pick one unused Roblox topic idea and mark it used.

The pool has 741 ideas: 3 variations for each of 247 original episodes,
156 from The Twilight Zone (1959-1964) and 91 from Are You Afraid of the Dark? (1992-2000).

Usage (from anywhere):
    python3 buckets/anthology/pick_idea.py pick      # pick one unused idea at random and mark it used
    python3 buckets/anthology/pick_idea.py status    # show how many ideas are used and unused
    python3 buckets/anthology/pick_idea.py used      # list the ideas already used
    python3 buckets/anthology/pick_idea.py pick --seed 42   # reproducible pick, for testing only
"""
import argparse
import fcntl
import json
import random
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDEAS = HERE / "ideas.json"
USED = HERE / "used.json"
LOCK = HERE / ".used.lock"


def load_json(path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_used(rows):
    tmp = USED.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(USED)


def format_topic(idea):
    return f'**{idea["episode"]}:** "{idea["line"]}"'


def pick(seed=None):
    """Pick one unused idea at random, record it as used, and return (idea, unused_left)."""
    ideas = load_json(IDEAS, [])
    with LOCK.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        used = load_json(USED, [])
        used_ids = {u["id"] for u in used}
        unused = [i for i in ideas if i["id"] not in used_ids]
        if not unused:
            return None, 0
        rng = random.Random(seed) if seed is not None else random.SystemRandom()
        choice = rng.choice(unused)
        used.append(dict(choice, used_at=datetime.now().isoformat(timespec="seconds")))
        save_used(used)
        return choice, len(unused) - 1


def main():
    parser = argparse.ArgumentParser(description="Bucket 7 Anthology: random unused idea, never repeated.")
    parser.add_argument("command", nargs="?", default="status", choices=["pick", "status", "used"])
    parser.add_argument("--seed", type=int, default=None, help="reproducible pick, for testing only")
    args = parser.parse_args()

    if args.command == "pick":
        choice, left = pick(args.seed)
        if choice is None:
            print("No unused ideas left.")
            return
        print(format_topic(choice))
        print(f"Marked {choice['id']} as used. Unused left: {left}")
        return

    ideas = load_json(IDEAS, [])
    used = load_json(USED, [])
    if args.command == "used":
        for u in used:
            print(f'{u["id"]} | {u["episode"]} | variation {u["variation"]} | "{u["line"]}" | {u["used_at"]}')
        return
    used_ids = {u["id"] for u in used}
    print(f"total {len(ideas)} | used {len(used_ids)} | unused {len([i for i in ideas if i['id'] not in used_ids])}")


if __name__ == "__main__":
    main()
