# Grok Topic Finder

A standalone, two-step AI workflow for finding viral topic ideas for Roblox **"In this town / In this world"** short story videos (TikTok, YouTube Shorts, Instagram Reels). It works with any creator and any AI assistant: Cursor, Claude, ChatGPT, Grok, Grok Bot, or a plain chat window.

It stops at topics and storyline paths. It does **not** write full scripts.

## What it does

**Step 1 — Roblox Topic Finder** ([skills/roblox-topic-finder/SKILL.md](skills/roblox-topic-finder/SKILL.md))
Finds **one** striking opening concept. It draws an idea bucket at random, brainstorms 12–15 opening lines internally, filters them against the core rules, stress-tests the top 3, and returns a single **Concept Card**: the opening line, the catch, 3–5 "how life works here" glimpses, the hook shape, and story potential. No villain, twist, or plot is locked in.

**Step 2 — Roblox Storyline Execution** ([skills/roblox-storyline-execution/SKILL.md](skills/roblox-storyline-execution/SKILL.md))
Takes the opening the creator picked (or one they bring themselves) and builds **2–3 distinct story paths** on the 7-beat skeleton found in 19 viral Roblox Reels:
1. Hook + cost
2. How life works here
3. Named underdog hero + one loved one
4. The system breaks
5. Escalation with countable stakes + vibe shift
6. The turn
7. Ending (callback line or final image)

Each path uses a different **two-vibe blend** (for example comedy → heartfelt, eerie → emotional, comedy → horror) and a different twist family. Near the end, a **Quick Vibe Debate** checks the paths from three angles (emotional rollercoaster, Roblox visuals and replay value, and a skeptic's stress test) and recommends the best vibe, while still showing every path so the creator has the final call.

## Quick start

### In an AI coding assistant or agent (Cursor, Claude Code, Grok Bot, etc.)
1. Clone or download this repository.
2. Copy the two skill folders into your tool's skills directory, keeping `data/` and `scripts/` available in the project:
   - Cursor: `.cursor/skills/`
   - Claude Code: `.claude/skills/`
   - Other agents: wherever your tool loads `SKILL.md` files.
3. Ask for a topic, for example: *"Find me a Roblox topic idea."* Then, after you pick the opening: *"Develop storyline paths for this opening."*

### In any chat LLM (ChatGPT, Claude, Grok, Gemini, etc.)
1. Paste the contents of `skills/roblox-topic-finder/SKILL.md` into the chat, plus the reference files it points to (`data/taxonomy.md`, `data/viral-20-analysis.md`, and files in `data/topic-sources/`) if you want the model to use them.
2. Ask: *"Run this skill and give me one opening concept."*
3. Pick the opening, then paste `skills/roblox-storyline-execution/SKILL.md` and ask for 2–3 story paths with the vibe debate.

### The random bucket draw
Step 1 picks its idea source at random so ideas don't all come from the same place:

```bash
python3 scripts/draw_bucket.py          # draws Bucket 1-4; if Bucket 1, also draws 3 taxonomy codes
python3 scripts/draw_bucket.py --anime  # force the anime world-concept bucket and draw 3 codes
python3 scripts/draw_bucket.py --seed 42  # reproducible draw
```

Requires Python 3.7+ and only the standard library. If you can't run scripts, just pick a bucket from 1 to 4 yourself.

## Repository structure

```
Grok-Topic-Finder/
├── README.md
├── LICENSE
├── skills/
│   ├── roblox-topic-finder/SKILL.md          # Step 1: one opening concept
│   └── roblox-storyline-execution/SKILL.md   # Step 2: 2-3 two-vibe paths + vibe debate
├── scripts/
│   └── draw_bucket.py                        # random idea-bucket draw
├── data/
│   ├── taxonomy.md                           # 43 world-concept subcategories (Bucket 1)
│   ├── viral-20-analysis.md                  # analysis of viral Roblox Reels
│   └── topic-sources/
│       ├── anime-concept-bank.md             # 9 anime worlds stripped to their laws
│       ├── anime-top10.md                    # top-rated anime world concepts
│       ├── anime-viral-concepts.md           # currently viral anime world concepts
│       └── everyday-ideas-43.md              # one everyday idea per taxonomy code
└── docs/
    └── methodology.md                        # why the workflow is built this way
```

## Adding your own idea buckets

1. Add a reference file under `data/` or `data/topic-sources/`.
2. Describe the new bucket in the "Idea buckets" section of `skills/roblox-topic-finder/SKILL.md`.
3. Add it to the `BUCKETS` dictionary in `scripts/draw_bucket.py` so it can be drawn at random.

To add new world-concept codes to Bucket 1, add a row to the right category table in `data/taxonomy.md` using the next free code in that category; the draw script picks up every coded row automatically.

## Background

See [docs/methodology.md](docs/methodology.md) for why topic finding and storyline execution are separate steps, why the old "mild ban + friendly mayor" frame fails, and why the 7-beat skeleton and two-vibe rollercoaster are used.

## License

[MIT](LICENSE)
