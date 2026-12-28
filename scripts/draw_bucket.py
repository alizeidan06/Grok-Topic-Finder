#!/usr/bin/env python3
"""Random idea-bucket draw for Roblox Topic Finder (Grok Topic Finder).

Draws one idea bucket at random from the 6 active buckets: 1, 4, 5, 6, 8 and 9
If Bucket 1 (anime
world concepts) is drawn, or if --anime is passed, it also draws 3 random
subcategory codes from data/taxonomy.md and prints each code, name and
one-line definition.
If Bucket 4 (Relatable contrasts & comedy) is drawn, or if --comedy is passed,
it randomly draws ONE of the 5 comedy/contrast engines and points to
buckets/relatable-contrasts/WORKFLOW.md, which delivers ONE Concept + Rules card.
If Bucket 5 (Goopie) is drawn, or if --goopie is passed, it points to the
dedicated Goopie workflow files in buckets/goopie/.
If Bucket 6 (Anime Recreations) is drawn, or if --anime-recreation is passed,
it draws 3 random real anime from different mechanic categories in
buckets/anime-recreations/anime-bank.md and points to that bucket's workflow.
If Bucket 8 (Viral IG Story Breakdown) is drawn, or if --viral-ig is passed, it
points to the Bucket 8 workflow in buckets/viral-ig/WORKFLOW.md and prints the
current state (seed accounts, delivered Reels, 6-hour cache). It does not pick
or record a Reel; the workflow does that after the breakdown is delivered.
If Bucket 9 (Grounded Ritual) is drawn, or if --grounded-ritual is passed, it
points to the Bucket 9 workflow in buckets/grounded-ritual/WORKFLOW.md.

Usage (from anywhere):
    python3 scripts/draw_bucket.py                     # random bucket from 1, 4, 5, 6, 8, 9
    python3 scripts/draw_bucket.py --anime             # force Bucket 1 and draw 3 codes
    python3 scripts/draw_bucket.py --comedy            # force Bucket 4 and draw 1 of its 5 comedy engines
    python3 scripts/draw_bucket.py --goopie            # force Bucket 5 (Goopie workflow)
    python3 scripts/draw_bucket.py --anime-recreation  # force Bucket 6 and draw 3 anime
    python3 scripts/draw_bucket.py --viral-ig          # force Bucket 8 (Viral IG Story Breakdown)
    python3 scripts/draw_bucket.py --grounded-ritual   # force Bucket 9 (Grounded Ritual)
    python3 scripts/draw_bucket.py --codes 5           # draw 5 codes (Bucket 1) or anime (Bucket 6)
    python3 scripts/draw_bucket.py --seed 42           # reproducible draw (for testing)

Uses only the Python standard library. Works on macOS, Linux and Windows.
"""

import argparse
import random
import re
import sys
from pathlib import Path

BUCKETS = {
    1: ("Anime world-concept subcategories", "data/taxonomy.md and data/topic-sources/"),
    4: ("Relatable contrasts & comedy", "5-engine rotation, Concept + Rules only; workflow in buckets/relatable-contrasts/WORKFLOW.md"),
    5: ("Goopie", "5-source story miner + pass/fail story gates; workflow in buckets/goopie/START-HERE.md and buckets/goopie/WORKFLOW.md"),
    6: ("Anime Recreations", "real anime recreated as Roblox videos; bank in buckets/anime-recreations/anime-bank.md, workflow in buckets/anime-recreations/WORKFLOW.md"),
    8: ("Viral IG Story Breakdown", "the #1 unused viral Roblox 'In this world' Instagram Reel from the last 48h (>= 300K views), broken down story-only; workflow in buckets/viral-ig/WORKFLOW.md"),
    9: ("Grounded Ritual", "zero-magic, real-life two-person rituals and catchphrases with a goal inversion; workflow in buckets/grounded-ritual/WORKFLOW.md"),
}

# Bucket 4 comedy/contrast engines, rotated so the same trick is never the whole bucket.
COMEDY_ENGINES = [
    ("Normal Job vs. Insane World", "an ordinary worker stuck dealing with absurd chaos"),
    ("Ridiculous Everyday Rule / Cost", "a normal daily action triggers a hilarious physical consequence"),
    ("Backwards Status", "the thing everyone normally wants is actually the worst thing to have"),
    ("Inconvenient Power / Side Effect", "a cool ability ruined by one funny everyday catch"),
    ("The System Loophole", "the FREE / unranked outsider (strictly 1 of 5 engines, never the whole bucket)"),
]


# Matches taxonomy rows like: | 5b | Forbidden places | Zones that ... | original |
ROW = re.compile(r"^\|\s*(\d[a-z])\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|")

# Matches anime-bank category headings like: ## 3. Deadly Games & Absurd Rules
CATEGORY = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$")

# Matches anime-bank entries like:
# - **Death Note** [Direct]: A student finds ... — *Roblox angle:* black notebook ...
ANIME = re.compile(
    r"^-\s+\*\*(.+?)\*\*\s+\[(Direct|Disguised|Either)\]:\s*(.+?)"
    r"(?:\s+[\u2014-]\s+\*Roblox angle:\*\s*(.+?))?\s*$"
)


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


def load_anime(bank_path: Path):
    """Return a list of (category, title, style, hook, roblox_angle) from anime-bank.md."""
    if not bank_path.is_file():
        sys.exit(f"Error: anime bank not found at {bank_path}")
    entries = []
    category = None
    for line in bank_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        c = CATEGORY.match(line)
        if c:
            category = f"{c.group(1)}. {clean_markdown(c.group(2))}"
            continue
        if line.startswith("## "):
            category = None  # a non-numbered section, e.g. the format notes
            continue
        if category is None:
            continue
        m = ANIME.match(line)
        if m:
            entries.append((
                category,
                clean_markdown(m.group(1)),
                m.group(2),
                clean_markdown(m.group(3)),
                clean_markdown(m.group(4) or ""),
            ))
    if not entries:
        sys.exit(f"Error: no anime entries found in {bank_path}")
    return entries


def draw_across_categories(entries, k: int, rng: random.Random):
    """Pick k anime, spreading them across different mechanic categories when possible."""
    by_category = {}
    for entry in entries:
        by_category.setdefault(entry[0], []).append(entry)
    categories = list(by_category)
    rng.shuffle(categories)
    picked = []
    while len(picked) < k:
        progressed = False
        for category in categories:
            pool = [e for e in by_category[category] if e not in picked]
            if pool and len(picked) < k:
                picked.append(rng.choice(pool))
                progressed = True
        if not progressed:
            break
    rng.shuffle(picked)
    return picked


def print_comedy(rng: random.Random) -> None:
    workflow = repo_root() / "buckets" / "relatable-contrasts" / "WORKFLOW.md"
    if not workflow.is_file():
        sys.exit(f"Error: Bucket 4 workflow not found at {workflow}")
    name, meaning = rng.choice(COMEDY_ENGINES)
    print(f"\nDrawn comedy/contrast engine: {name}")
    print(f"  {meaning[0].upper()}{meaning[1:]}.")
    print("\nRun the Bucket 4 Relatable Contrasts & Comedy workflow: buckets/relatable-contrasts/WORKFLOW.md")
    print("  1. Use the engine above, unless it is the same engine as the most recent Bucket 4 output;")
    print("     then rotate to a different engine (never the same engine twice in a row).")
    print("  2. Brainstorm 8-10 concepts strictly inside that engine. Kill anything that drifts into")
    print("     another engine or clones a recent concept.")
    print("  3. Filter: instant 1-second visual comedy in Roblox, dead-simple plain English,")
    print("     and 2-3 clear rules that naturally generate funny conflict.")
    print("  4. Deliver ONE winner as Concept + Rules only (no Opening line, How life works here,")
    print("     Hook shape & source, or Story potential) and stop.")


def print_goopie_instructions() -> None:
    print("\nRun the dedicated Goopie bucket workflow:")
    print("  1. Read buckets/goopie/START-HERE.md first, then buckets/goopie/WORKFLOW.md.")
    print("  2. Run a fresh scan across all 5 story sources and apply the 7 Pass/Fail Story Gates.")
    print("  3. Deliver only Concept and Hidden tension (idea level only).")


def print_anime_recreation(count: int, rng: random.Random) -> None:
    entries = load_anime(repo_root() / "buckets" / "anime-recreations" / "anime-bank.md")
    k = max(1, min(count, len(entries)))
    drawn = draw_across_categories(entries, k, rng)
    categories = len({e[0] for e in entries})
    print(f"\nDrawn {k} of {len(entries)} real anime from {categories} mechanic categories")
    print("(recreate the actual anime, either as a Direct Roblox Recreation or Disguised Roblox-ified):")
    for i, (category, title, style, hook, angle) in enumerate(drawn, 1):
        print(f"  {i}. {title} [{style}]  (category {category})")
        print(f"     Hook: {hook}")
        if angle:
            print(f"     Roblox angle: {angle}")
    print("\nRun the Bucket 6 Anime Recreations workflow:")
    print("  1. Read buckets/anime-recreations/WORKFLOW.md.")
    print("  2. Optionally add a live trending pick from AniList or MyAnimeList if web access is available.")
    print("  3. Apply the Mute Test first, then the rest of the 1-Minute Roblox Filter, and pick ONE anime.")
    print("  4. Choose Direct Roblox Recreation or Disguised Roblox-ified, whichever fits that anime best.")
    print("  5. Deliver ONE Concept Brief (anime + style tag, World Concept & Rules, Main Conflict,")
    print("     Twists / Creative Storylines) and stop. Never summarize Episode 1.")


def print_viral_ig() -> None:
    import subprocess

    tool = repo_root() / "buckets" / "viral-ig" / "manage_reels.py"
    print("\nRun the Bucket 8 Viral IG Story Breakdown workflow: buckets/viral-ig/WORKFLOW.md")
    print("  1. Check the 6-hour cache: python3 buckets/viral-ig/manage_reels.py cache-next")
    print("  2. On a cache miss, scan the seed accounts on Instagram (<= 48h, >= 300K views, unused, true Roblox story),")
    print("     cache the ranked results with manage_reels.py cache-set, and take the #1 Reel.")
    print("  3. Download it with buckets/viral-ig/fetch_reel.sh <REEL_URL>, watch it, and extract the story only.")
    print("  4. Record it with manage_reels.py record, delete the temp folder, and deliver the 4-section short-sentence story-only breakdown:")
    print("       1. The Full Story (Step by Step), 2. Exact Rules & Mechanics, 3. Characters, 4. Key Beats.")
    print("       One idea per sentence, max 12-15 words, and translate any jargon into plain English.")
    if tool.is_file():
        result = subprocess.run([sys.executable, str(tool), "status"], capture_output=True, text=True)
        if result.returncode == 0 and result.stdout.strip():
            print(f"\nCurrent state: {result.stdout.strip()}")


def print_grounded_ritual() -> None:
    workflow = repo_root() / "buckets" / "grounded-ritual" / "WORKFLOW.md"
    if not workflow.is_file():
        sys.exit(f"Error: Bucket 9 workflow not found at {workflow}")
    print("\nRun the Bucket 9 Grounded Ritual workflow: buckets/grounded-ritual/WORKFLOW.md")
    print("  1. Brainstorm 8-12 weird, stubborn, real-life rituals or catchphrases between two people who care about each other.")
    print("  2. Keep only concepts with all 4 locked ingredients in ONE single chain: the ritual hook,")
    print("     a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo.")
    print("  3. Apply the kill-switch filters: single chain, no secret in line 1, zero magic or sci-fi, fresh pair and truth.")
    print("  4. Deliver ONE winner as a title plus the 4-part card: Hook, Comedy Act 1, The Inversion, Closing Echo.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw a random idea bucket for Roblox Topic Finder.")
    forced = parser.add_mutually_exclusive_group()
    forced.add_argument("--anime", action="store_true", help="force Bucket 1 (anime world concepts) and draw codes")
    forced.add_argument("--comedy", action="store_true", help="force Bucket 4 (relatable contrasts & comedy)")
    forced.add_argument("--goopie", action="store_true", help="force Bucket 5 (Goopie 5-source story miner)")
    forced.add_argument("--anime-recreation", action="store_true", help="force Bucket 6 (Anime Recreations) and draw real anime")
    forced.add_argument("--viral-ig", action="store_true", help="force Bucket 8 (Viral IG Story Breakdown)")
    forced.add_argument("--grounded-ritual", action="store_true", help="force Bucket 9 (Grounded Ritual)")
    parser.add_argument("--codes", type=int, default=3, help="how many taxonomy codes (Bucket 1) or anime (Bucket 6) to draw (default: 3)")
    parser.add_argument("--seed", type=int, default=None, help="random seed for a reproducible draw")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    if args.anime:
        bucket = 1
    elif args.comedy:
        bucket = 4
    elif args.goopie:
        bucket = 5
    elif args.anime_recreation:
        bucket = 6
    elif args.viral_ig:
        bucket = 8
    elif args.grounded_ritual:
        bucket = 9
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
    elif bucket == 6:
        print_anime_recreation(args.codes, rng)
    elif bucket == 8:
        print_viral_ig()
    elif bucket == 9:
        print_grounded_ritual()
    elif bucket == 4:
        print_comedy(rng)
    else:
        print("\nBrainstorm 12-15 opening lines from this bucket, then filter down to ONE Concept Card.")


if __name__ == "__main__":
    main()
