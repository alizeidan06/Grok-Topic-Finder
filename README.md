# Grok Topic Finder

A standalone AI workflow for finding viral opening concepts for Roblox **"In this town / In this world"** short story videos (TikTok, YouTube Shorts, Instagram Reels). It works with any creator and any AI assistant: Cursor, Claude, ChatGPT, Grok, Grok Bot, or a plain chat window.

It delivers **opening concepts only**, at the idea level. It does **not** write scripts.

## What it does

**Roblox Topic Finder** ([skills/roblox-topic-finder/SKILL.md](skills/roblox-topic-finder/SKILL.md))
Finds **one** striking opening concept. It draws an idea bucket at random from Buckets 1–9:

- **Buckets 1–4:** it brainstorms 12–15 opening lines internally, filters them against the core rules, stress-tests the top 3, and returns a single **Concept Card**: the opening line, the catch, 3–5 "how life works here" glimpses, the hook shape, and story potential. No villain, twist, or plot is locked in, and the response ends after the Concept Card.
- **Bucket 5 — Goopie:** it runs the dedicated Goopie workflow instead: a fresh public-source scan across 26 routes, an independent three-reviewer chatroom (with manual or solo fallbacks), a source progression check, and a one-topic selection. It returns only the **4-part winner brief**: Topic, Why it won, Where it came from, and How it progresses (idea level only).
- **Bucket 6 — Anime Recreations:** it starts from an actual real anime and recreates its iconic Episode-1 premise or single-mechanic hook as a Roblox video. It draws 3 real anime from a 56-anime bank, filters them with the 1-Minute Roblox Filter, picks one, and chooses **Direct Roblox Recreation** or **Disguised Roblox-ified**, whichever fits that anime best. It returns an ultra-short topic (idea level only): the anime title with its Direct or Disguised tag, the one-line Roblox opening, and 1–2 short sentences of extra detail if needed. Unlike Bucket 1, which borrows an abstract world concept and invents a new rule, Bucket 6 recreates a real anime.
- **Bucket 7 — Anthology:** it randomly picks one unused episode from all 247 original episodes of *The Twilight Zone* (1959–1964) and *Are You Afraid of the Dark?* (1992–2000), marks it used in `buckets/anthology/used_episodes.json` so it is never reused, strips away the literal plot/props to extract the coolest underlying concept, and turns that concept live into one dead-simple `"In this town / In this world..."` Roblox town rule that passes the Tuesday Morning Test (everyone lives around it daily) and the One-Clause Law Test (one visible rule, no plot beats or spoilers crammed in).
- **Bucket 8 — Viral IG Story Breakdown:** it finds the #1 most-viewed unused Roblox `"In this world"` Reel posted in the last 48 hours with at least 300,000 views (checking a 6-hour scan cache first, then the seed accounts in `buckets/viral-ig/seed_accounts.json`), downloads and watches the actual video, logs the Reel in `buckets/viral-ig/used_reels.json` so it is never repeated, and returns one clean, story-only breakdown: Source, Hook / Topic Rule, Underlying Substance, Characters & Roles, Conflict & Stakes, Retention Loops, Story Blocks, and Why It Went Viral. No script-writing instructions, word counts, timestamps, or visual/production notes.
- **Bucket 9 — Grounded Ritual:** it builds a zero-magic, zero-sci-fi, 100% real-world possible concept around a weird, stubborn, everyday two-person ritual or catchphrase between people who care about each other. It follows `buckets/grounded-ritual/WORKFLOW.md`: all 4 locked ingredients in one single chain (the ritual hook, a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo), checked against the kill-switch filters. It returns one winner as a title plus a 4-part card: Hook, Comedy Act 1, The Inversion, and Closing Echo (idea level only). Unlike Buckets 1–7, it never opens with `"In this world..."`.

## Quick start

### In an AI coding assistant or agent (Cursor, Claude Code, Grok Bot, etc.)
1. Clone or download this repository.
2. Copy the skill folder `skills/roblox-topic-finder/` into your tool's skills directory, keeping `data/`, `scripts/` and `buckets/` available in the project:
   - Cursor: `.cursor/skills/`
   - Claude Code: `.claude/skills/`
   - Other agents: wherever your tool loads `SKILL.md` files.
3. Ask for a topic, for example: *"Find me a Roblox topic idea."* The assistant runs the workflow and replies with one opening concept (a Concept Card for Buckets 1–4, the 4-part Goopie brief for Bucket 5, an ultra-short topic for Bucket 6, an ultra-short topic for Bucket 7, a story-only breakdown for Bucket 8, or a Grounded Ritual card for Bucket 9).

### In any chat LLM (ChatGPT, Claude, Grok, Gemini, etc.)
1. Paste the contents of `skills/roblox-topic-finder/SKILL.md` into the chat, plus the reference files it points to (`data/taxonomy.md`, `data/viral-20-analysis.md`, files in `data/topic-sources/`, and `buckets/`) if you want the model to use them.
2. Ask: *"Run the Grok Topic Finder workflow."* The model replies with one opening concept.

### The random bucket draw
The workflow picks its idea source at random so ideas don't all come from the same place:

```bash
python3 scripts/draw_bucket.py                     # draws Bucket 1-9; Bucket 1 also draws 3 taxonomy codes, Bucket 6 draws 3 anime
python3 scripts/draw_bucket.py --anime             # force Bucket 1 (anime world concepts) and draw 3 codes
python3 scripts/draw_bucket.py --goopie            # force Bucket 5 (Goopie workflow)
python3 scripts/draw_bucket.py --anime-recreation  # force Bucket 6 (Anime Recreations) and draw 3 anime
python3 scripts/draw_bucket.py --anthology         # force Bucket 7 (Anthology), pick one unused idea and mark it used
python3 scripts/draw_bucket.py --viral-ig          # force Bucket 8 (Viral IG Story Breakdown)
python3 scripts/draw_bucket.py --grounded-ritual   # force Bucket 9 (Grounded Ritual)
python3 scripts/draw_bucket.py --seed 42 # reproducible draw
```

Requires Python 3.7+ and only the standard library. If you can't run scripts, just pick a bucket from 1 to 9 yourself.

## Idea buckets

| Bucket | Source | Output |
| --- | --- | --- |
| 1 — Anime world-concept subcategories | [data/taxonomy.md](data/taxonomy.md), [data/topic-sources/](data/topic-sources/) | Concept Card |
| 2 — The 4 viral hook shapes | [data/viral-20-analysis.md](data/viral-20-analysis.md) | Concept Card |
| 3 — Everyday feelings & acts as triggers | Listed in the skill | Concept Card |
| 4 — Relatable contrasts & comedy | Listed in the skill | Concept Card |
| 5 — Goopie | [buckets/goopie/](buckets/goopie/) | 4-part winner brief |
| 6 — Anime Recreations | [buckets/anime-recreations/](buckets/anime-recreations/) | Ultra-short topic |
| 7 — Anthology | [buckets/anthology/](buckets/anthology/) | Ultra-short topic, one unused idea picked at random |
| 8 — Viral IG Story Breakdown | [buckets/viral-ig/](buckets/viral-ig/) | Story-only breakdown of the top unused viral Roblox Instagram Reel (last 48h, 300K+ views) |
| 9 — Grounded Ritual | [buckets/grounded-ritual/](buckets/grounded-ritual/) | Title + 4-part card (Hook, Comedy Act 1, The Inversion, Closing Echo) |

### Bucket 5 — Goopie
When Bucket 5 is drawn (`python3 scripts/draw_bucket.py --goopie` forces it), the assistant follows the Goopie workflow instead of the Concept Card steps:

1. Read [buckets/goopie/START-HERE.md](buckets/goopie/START-HERE.md), then [buckets/goopie/WORKFLOW.md](buckets/goopie/WORKFLOW.md).
2. Run a fresh public-source scan across all 26 routes and the independent three-reviewer chatroom, or the manual chatroom / one-chat solo fallback described in `START-HERE.md`.
3. Deliver only the 4-part winner brief: Topic, Why it won, Where it came from, How it progresses.

The recorded "Grocery Train" run in [buckets/goopie/replay/](buckets/goopie/replay/) can be checked offline:

```bash
python3 buckets/goopie/replay/verify_replay.py
```

If the recorded fixture passes, the checker prints the saved brief. A fresh scan follows the same decision process but can pick a different winning topic.

### Bucket 6 — Anime Recreations
When Bucket 6 is drawn (`python3 scripts/draw_bucket.py --anime-recreation` forces it), the script prints 3 random real anime from 3 different mechanic categories in [buckets/anime-recreations/anime-bank.md](buckets/anime-recreations/anime-bank.md). The assistant then follows [buckets/anime-recreations/WORKFLOW.md](buckets/anime-recreations/WORKFLOW.md):

1. Optionally add a live trending pick from AniList or MyAnimeList when web access is available.
2. Apply the 1-Minute Roblox Filter (zero lore dump, one iconic Episode-1 mechanic, family-friendly Roblox translation, visual clarity, freshness) and pick ONE anime.
3. Choose **Direct Roblox Recreation** (keep the iconic look recognizable for fans) or **Disguised Roblox-ified** (keep the exact hook, reskinned as an everyday Roblox town or school), whichever fits that anime best.
4. Deliver ONE ultra-short topic: the anime title with its Direct or Disguised tag, the one-line Roblox opening, and 1–2 short sentences of extra detail if needed. No multi-bullet card.

### Bucket 7 — Anthology
When Bucket 7 is drawn (`python3 scripts/draw_bucket.py --anthology` forces it), the script picks one unused idea at random from the 247 ideas in [buckets/anthology/episodes.json](buckets/anthology/episodes.json) and adds it to [buckets/anthology/used_episodes.json](buckets/anthology/used_episodes.json), so it is never picked again. Follow [buckets/anthology/WORKFLOW.md](buckets/anthology/WORKFLOW.md) and deliver that one idea:

```markdown
**<Episode Title> (<Show>, S#E#):** "In this town / In this world, ..."
```

Each of the 3 variations from an episode is its own idea. Check what remains with `python3 buckets/anthology/pick_episode.py status`.

### Bucket 8 — Viral IG Story Breakdown
When Bucket 8 is drawn (`python3 scripts/draw_bucket.py --viral-ig` forces it), the assistant follows [buckets/viral-ig/WORKFLOW.md](buckets/viral-ig/WORKFLOW.md):

1. Check the 6-hour scan cache with `python3 buckets/viral-ig/manage_reels.py cache-next`.
2. On a cache miss, scan the seed accounts on Instagram for unused Roblox `"In this world"` story Reels from the last 48 hours with at least 300,000 views, cache the ranked list with `manage_reels.py cache-set`, and take the #1 Reel. If none qualify: search Instagram for new accounts, then relax to 72 hours at 300K, then 48 hours at 150K, and flag the fallback.
3. Download the winner with `buckets/viral-ig/fetch_reel.sh <REEL_URL>` (files over 40 MB are compressed to 480p), watch it, and extract the story only.
4. Record the Reel with `manage_reels.py record ...` so it is never repeated, delete the temp folder, and deliver the 8-section story-only breakdown.

Check the state with `python3 buckets/viral-ig/manage_reels.py status`.

### Bucket 9 — Grounded Ritual
When Bucket 9 is drawn (`python3 scripts/draw_bucket.py --grounded-ritual` forces it), the assistant follows [buckets/grounded-ritual/WORKFLOW.md](buckets/grounded-ritual/WORKFLOW.md):

1. Brainstorm 8–12 weird, stubborn, real-life rituals or catchphrases between two people who care about each other.
2. Keep only concepts with all 4 locked ingredients in ONE single chain: the ritual hook, a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo.
3. Apply the kill-switch filters: single chain, no secret in line 1, zero magic or sci-fi, and a fresh relationship pair and hidden truth.
4. Deliver ONE winner as a title plus the 4-part card: Hook, Comedy Act 1, The Inversion, Closing Echo.

## Repository structure

```
Grok-Topic-Finder/
├── README.md
├── LICENSE
├── skills/
│   └── roblox-topic-finder/SKILL.md          # one opening concept (Buckets 1-9)
├── scripts/
│   └── draw_bucket.py                        # random idea-bucket draw (1-9)
├── buckets/
│   ├── goopie/                               # Bucket 5 — Goopie workflow
│   │   ├── START-HERE.md                     # how to launch a Goopie run or replay
│   │   ├── WORKFLOW.md                       # 26-route scan, chatroom, selection, brief
│   │   └── replay/
│   │       ├── SOURCE-RECORD.md              # frozen 26-route source record
│   │       ├── REVIEW-RECORD.md              # recorded reviewer judgments
│   │       ├── ballots.json                  # recorded ballots
│   │       ├── EXPECTED-BRIEF.md             # the recorded "Grocery Train" brief
│   │       └── verify_replay.py              # offline replay checker
│   └── anime-recreations/                    # Bucket 6 — Anime Recreations
│       ├── WORKFLOW.md                       # filter, Direct vs Disguised, ultra-short topic format
│       └── anime-bank.md                     # 56 real anime in 8 mechanic categories
│   └── anthology/                            # Bucket 7 — Anthology
│       ├── WORKFLOW.md                       # random pick of one unused idea, never reused
│       ├── pick_episode.py                      # picks an unused idea and marks it used
│       ├── episodes.json                        # 247 ideas from The Twilight Zone and Are You Afraid of the Dark?
│       ├── all_doable_roblox_topics.md       # the same 247 ideas, grouped by episode
│       └── used_episodes.json                         # ideas already used
│   └── viral-ig/                             # Bucket 8 — Viral IG Story Breakdown
│       ├── WORKFLOW.md                       # find the top viral unused Reel, watch it, story-only breakdown
│       ├── seed_accounts.json                # Instagram accounts to scan (starts with 6)
│       ├── used_reels.json                   # Reels already delivered, never repeated
│       ├── queue.json                        # 6-hour scan cache of ranked qualifying Reels
│       ├── manage_reels.py                   # state tool: seeds, no-repeat log, cache
│       └── fetch_reel.sh                     # downloads a Reel, compresses it if over 40 MB
│   └── grounded-ritual/                      # Bucket 9 — Grounded Ritual
│       └── WORKFLOW.md                       # zero-magic two-person rituals, 4 locked ingredients, 4-part card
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

1. Add a reference file under `data/`, `data/topic-sources/`, or a folder under `buckets/`.
2. Describe the new bucket in the "Idea buckets" section of `skills/roblox-topic-finder/SKILL.md`.
3. Add it to the `BUCKETS` dictionary in `scripts/draw_bucket.py` so it can be drawn at random.

To add anime to Bucket 6, add a line in the same `- **Title** [Direct | Disguised | Either]: hook — *Roblox angle:* phrase` format under a numbered category in `buckets/anime-recreations/anime-bank.md`; the draw script picks up every such line automatically.

To add new world-concept codes to Bucket 1, add a row to the right category table in `data/taxonomy.md` using the next free code in that category; the draw script picks up every coded row automatically.

## Background

See [docs/methodology.md](docs/methodology.md) for why the workflow focuses on the opening concept, why the old "mild ban + friendly mayor" frame fails, and what makes an opening concept go viral.

## License

[MIT](LICENSE)
