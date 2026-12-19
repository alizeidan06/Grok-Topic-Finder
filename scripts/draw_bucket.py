#!/usr/bin/env python3
"""Random idea-bucket draw for Roblox Topic Finder (Grok Topic Finder).

Draws one idea bucket at random from Buckets 1-5. If Bucket 1 (anime world
concepts) is drawn, or if --anime is passed, it also draws 3 random subcategory
codes from data/taxonomy.md and prints each code, name and one-line definition.
If Bucket 5 (Goopie) is drawn, or if --goopie is passed, it points to the
dedicated Goopie workflow files in buckets/goopie/.

Usage (from anywhere):
    python3 scripts/draw_bucket.py            # random bucket from 1-5
    python3 scripts/draw_bucket.py --anime    # force Bucket 1 and draw 3 codes
    python3 scripts/draw_bucket.py --goopie   # force Bucket 5 (Goopie workflow)
    python3 scripts/draw_bucket.py --codes 5  # draw 5 codes instead of 3
    python3 scripts/draw_bucket.py --seed 42  # reproducible draw (for testing)

Uses only the Python standard library. Works on macOS, Linux and Windows.
"""

import argparse
import random
import re
import sys
from pathlib import Path

BUCKETS = {
    1: ("Anime world-concept subcategories", "data/taxonomy.md and data/topic-sources/"),
    2: ("The 4 viral hook shapes", "data/viral-20-analysis.md"),
    3: ("Everyday feelings & acts as triggers", "fear, crying, lying, wishing, waving, sneezing, blinking, being ignored, being left out, growing up, embarrassment, jealousy"),
    4: ("Relatable contrasts & comedy", "underdog vs absurd crowd, absurd status ladders, everyday chores turned extreme"),
    5: ("Goopie", "26-route public-source scan + 3-reviewer chatroom; workflow in buckets/goopie/START-HERE.md and buckets/goopie/WORKFLOW.md"),
}

# Matches taxonomy rows like: | 5b | Forbidden places | Zones that ... | original |
ROW = re.compile(r"^\|\s*(\d[a-z])\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|")


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def clean_markdown(text: str) -> str:
    return text.replace("**", "").replace("\u0060", "").strip()


def load_codes(taxonomy_path: Path):
    if not taxonomy_path.is_file():
        sys.exit(f"Error: taxonomy file not found at {taxonomy_path}")
    codes = []
    for line in taxonomy_path.read_text(encoding="utf-8").splitlines():
        m = ROW.match(line.strip())
        if m:
            name = clean_markdown(m.group(2))
            if name.upper().startswith("NEW "):
                name = name[4:].strip()
            codes.append((m.group(1), name, clean_markdown(m.group(3))))
    if not codes:
        sys.exit(f"Error: no subcategory codes found in {taxonomy_path}")
    return codes


def print_goopie_instructions() -> None:
    print("\nRun the dedicated Goopie bucket workflow:")
    print("  1. Read buckets/goopie/START-HERE.md first, then buckets/goopie/WORKFLOW.md.")
    print("  2. Run the fresh 26-route public-source scan and the 3-reviewer chatroom")
    print("     (or the manual / solo fallback described in START-HERE.md).")
    print("  3. Deliver only the 4-part winner brief: Topic, Why it won,")
    print("     Where it came from, How it progresses (idea level only).")
    print("\nOptional offline check of the recorded Grocery Train run:")
    print("  python3 buckets/goopie/replay/verify_replay.py")


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw a random idea bucket for Roblox Topic Finder.")
    forced = parser.add_mutually_exclusive_group()
    forced.add_argument("--anime", action="store_true", help="force Bucket 1 (anime world concepts) and draw codes")
    forced.add_argument("--goopie", action="store_true", help="force Bucket 5 (Goopie 26-route public-source workflow)")
    parser.add_argument("--codes", type=int, default=3, help="how many taxonomy codes to draw for Bucket 1 (default: 3)")
    parser.add_argument("--seed", type=int, default=None, help="random seed for a reproducible draw")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    if args.anime:
        bucket = 1
    elif args.goopie:
        bucket = 5
    else:
        bucket = rng.choice(sorted(BUCKETS))
    name, source = BUCKETS[bucket]
    print(f"Bucket {bucket} - {name}")
    print(f"  Source: {source}")

    if bucket == 1:
        codes = load_codes(repo_root() / "data" / "taxonomy.md")
        k = max(1, min(args.codes, len(codes)))
        print(f"\nDrawn {k} of {len(codes)} world-concept codes (borrow the world concept, never the plot):")
        for code, cname, definition in rng.sample(codes, k):
            print(f"  [{code}] {cname}: {definition}")
    elif bucket == 5:
        print_goopie_instructions()
    else:
        print("\nBrainstorm 12-15 opening lines from this bucket, then filter down to ONE Concept Card.")


if __name__ == "__main__":
    main()
