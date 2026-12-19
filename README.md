# Grok Topic Finder

A standalone AI workflow for finding viral opening concepts for Roblox **"In this town / In this world"** short story videos (TikTok, YouTube Shorts, Instagram Reels). It works with any creator and any AI assistant: Cursor, Claude, ChatGPT, Grok, Grok Bot, or a plain chat window.

It delivers **Concept Cards only**: one striking opening concept per run. It does **not** write plots or scripts.

## What it does

**Roblox Topic Finder** ([skills/roblox-topic-finder/SKILL.md](skills/roblox-topic-finder/SKILL.md))
Finds **one** striking opening concept. It draws an idea bucket at random, brainstorms 12–15 opening lines internally, filters them against the core rules, stress-tests the top 3, and returns a single **Concept Card**: the opening line, the catch, 3–5 "how life works here" glimpses, the hook shape, and story potential. No villain, twist, or plot is locked in, and the response ends after the Concept Card.

## Quick start

### In an AI coding assistant or agent (Cursor, Claude Code, Grok Bot, etc.)
1. Clone or download this repository.
2. Copy the skill folder `skills/roblox-topic-finder/` into your tool's skills directory, keeping `data/` and `scripts/` available in the project:
   - Cursor: `.cursor/skills/`
   - Claude Code: `.claude/skills/`
   - Other agents: wherever your tool loads `SKILL.md` files.
3. Ask for a topic, for example: *"Find me a Roblox topic idea."* The assistant runs the workflow and replies with one Concept Card.

### In any chat LLM (ChatGPT, Claude, Grok, Gemini, etc.)
1. Paste the contents of `skills/roblox-topic-finder/SKILL.md` into the chat, plus the reference files it points to (`data/taxonomy.md`, `data/viral-20-analysis.md`, and files in `data/topic-sources/`) if you want the model to use them.
2. Ask: *"Run the Grok Topic Finder workflow."* The model replies with one opening Concept Card.

### The random bucket draw
The workflow picks its idea source at random so ideas don't all come from the same place:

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
│   └── roblox-topic-finder/SKILL.md          # one opening concept (Concept Card)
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

See [docs/methodology.md](docs/methodology.md) for why the workflow focuses on the opening concept, why the old "mild ban + friendly mayor" frame fails, and what makes an opening concept go viral.

## License

[MIT](LICENSE)
