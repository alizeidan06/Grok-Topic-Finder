# Grok Topic Finder

A standalone AI workflow for finding viral opening concepts for Roblox **"In this town / In this world"** short story videos (TikTok, YouTube Shorts, Instagram Reels). It works with any creator and any AI assistant: Cursor, Claude, ChatGPT, Grok, Grok Bot, or a plain chat window.

It delivers **opening concepts only**, at the idea level. It does **not** write scripts.

## What it does

**Roblox Topic Finder** ([skills/roblox-topic-finder/SKILL.md](skills/roblox-topic-finder/SKILL.md))
Finds **one** striking opening concept. It draws an idea bucket at random from the 6 active buckets: **1, 4, 5, 6, 8 and 9** (the bucket numbers are kept as they are, not renumbered):

- **Buckets 1 and 4:** it brainstorms 12–15 opening lines internally, filters them against the core rules, stress-tests the top 3, and returns a single **Concept Card**: the opening line, the catch, 3–5 "how life works here" glimpses, the hook shape, and story potential. No villain, twist, or plot is locked in, and the response ends after the Concept Card.
- **Bucket 5 — Goopie:** it runs a 5-source story miner across strange real history and lost jobs, folklore and local customs, weird documented true events, urban legends and folk horror, and viral human stories and confessions. Goopie and SensBlox are style inspiration only. Every candidate must pass all 7 Pass/Fail Story Gates, and any grind loop is killed. It returns only **Concept** and **Hidden tension** (idea level only).
- **Bucket 6 — Anime Recreations:** it starts from an actual real anime and recreates its world as a Roblox video, based on the anime's world concept, main conflict, and the twists or creative storylines that world creates, never a summary of Episode 1. It draws 3 real anime from a 50-anime bank, applies the Mute Test first and then the rest of the 1-Minute Roblox Filter, picks one, and chooses **Direct Roblox Recreation** or **Disguised Roblox-ified**, whichever fits that anime best. It returns a **Concept Brief** (idea level only): the anime title with its Direct or Disguised tag, World Concept & Rules, Main Conflict, and Twists / Creative Storylines. Unlike Bucket 1, which borrows an abstract world concept and invents a new rule, Bucket 6 recreates a real anime.
- **Bucket 8 — Viral IG Story Breakdown:** it finds the #1 most-viewed unused Roblox `"In this world"` Reel posted in the last 48 hours with at least 300,000 views (checking a 6-hour scan cache first, then the seed accounts in `buckets/viral-ig/seed_accounts.json`), downloads and watches the actual video, logs the Reel in `buckets/viral-ig/used_reels.json` so it is never repeated, and returns one clean, story-only breakdown in exactly 6 sections: Hook / Topic Rule, Underlying Substance, Characters & Roles, Conflict & Stakes, Retention Loops, and Story Blocks. It omits Source and Why It Went Viral, and includes no script-writing instructions, word counts, timestamps, or visual/production notes. **Plain-English / No Unexplained Jargon:** any niche terms, slang, or domain jargon from the video (for example, orchestra terms like "first chair" / "no chair" → "#1 ranked musician" / "completely unranked") are always translated into dead-simple plain English (or explained in 3–5 words on first mention) so nothing in the breakdown is ever confusing.
- **Bucket 9 — Grounded Ritual:** it builds a zero-magic, zero-sci-fi, 100% real-world possible concept around a weird, stubborn, everyday two-person ritual or catchphrase between people who care about each other. It follows `buckets/grounded-ritual/WORKFLOW.md`: all 4 locked ingredients in one single chain (the ritual hook, a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo), checked against the kill-switch filters. It returns one winner as a title plus a 4-part card: Hook, Comedy Act 1, The Inversion, and Closing Echo (idea level only). Unlike Buckets 1, 4, 5 and 6, it never opens with `"In this world..."`.

## Quick start

### In an AI coding assistant or agent (Cursor, Claude Code, Grok Bot, etc.)
1. Clone or download this repository.
2. Copy the skill folder `skills/roblox-topic-finder/` into your tool's skills directory, keeping `data/`, `scripts/` and `buckets/` available in the project:
   - Cursor: `.cursor/skills/`
   - Claude Code: `.claude/skills/`
   - Other agents: wherever your tool loads `SKILL.md` files.
3. Ask for a topic, for example: *"Find me a Roblox topic idea."* The assistant runs the workflow and replies with one opening concept (a Concept Card for Buckets 1 and 4, Concept and Hidden tension for Bucket 5, a Concept Brief for Bucket 6, a story-only breakdown for Bucket 8, or a Grounded Ritual card for Bucket 9).

### In any chat LLM (ChatGPT, Claude, Grok, Gemini, etc.)
1. Paste the contents of `skills/roblox-topic-finder/SKILL.md` into the chat, plus the reference files it points to (`data/taxonomy.md`, `data/viral-20-analysis.md`, files in `data/topic-sources/`, and `buckets/`) if you want the model to use them.
2. Ask: *"Run the Grok Topic Finder workflow."* The model replies with one opening concept.

### The random bucket draw
The workflow picks its idea source at random so ideas don't all come from the same place:

```bash
python3 scripts/draw_bucket.py                     # draws from Buckets 1, 4, 5, 6, 8, 9; Bucket 1 also draws 3 taxonomy codes, Bucket 6 draws 3 anime
python3 scripts/draw_bucket.py --anime             # force Bucket 1 (anime world concepts) and draw 3 codes
python3 scripts/draw_bucket.py --comedy            # force Bucket 4 (relatable contrasts & comedy)
python3 scripts/draw_bucket.py --goopie            # force Bucket 5 (Goopie workflow)
python3 scripts/draw_bucket.py --anime-recreation  # force Bucket 6 (Anime Recreations) and draw 3 anime
python3 scripts/draw_bucket.py --viral-ig          # force Bucket 8 (Viral IG Story Breakdown)
python3 scripts/draw_bucket.py --grounded-ritual   # force Bucket 9 (Grounded Ritual)
python3 scripts/draw_bucket.py --seed 42 # reproducible draw
```

Requires Python 3.7+ and only the standard library. If you can't run scripts, just pick one of the active buckets (1, 4, 5, 6, 8 or 9) yourself.

## Idea buckets

| Bucket | Source | Output |
| --- | --- | --- |
| 1 — Anime world-concept subcategories | [data/taxonomy.md](data/taxonomy.md), [data/topic-sources/](data/topic-sources/) | Concept Card |
| 4 — Relatable contrasts & comedy | Listed in the skill | Concept Card |
| 5 — Goopie | [buckets/goopie/](buckets/goopie/) | Concept + Hidden tension |
| 6 — Anime Recreations | [buckets/anime-recreations/](buckets/anime-recreations/) | Concept Brief |
| 8 — Viral IG Story Breakdown | [buckets/viral-ig/](buckets/viral-ig/) | Story-only breakdown of the top unused viral Roblox Instagram Reel (last 48h, 300K+ views) |
| 9 — Grounded Ritual | [buckets/grounded-ritual/](buckets/grounded-ritual/) | Title + 4-part card (Hook, Comedy Act 1, The Inversion, Closing Echo) |

### Bucket 5 — Goopie
When Bucket 5 is drawn (`python3 scripts/draw_bucket.py --goopie` forces it), the assistant follows the Goopie workflow instead of the Concept Card steps:

1. Read [buckets/goopie/START-HERE.md](buckets/goopie/START-HERE.md), then [buckets/goopie/WORKFLOW.md](buckets/goopie/WORKFLOW.md).
2. Run a fresh public-source scan across all 5 story sources, with 2 verified items from each: strange real history and lost jobs, folklore and local customs, weird documented true events, urban legends and folk horror, and viral human stories and confessions. No game, simulator, or clicker sources. Goopie and SensBlox are style inspiration only.
3. Turn each item into a simple story concept and apply the 7 Pass/Fail Story Gates: someone wants something, real stakes, a curiosity question, a narrative turn, no grind loop (hard kill), one simple chain, and plain English. Keep only candidates that pass every gate.
4. Deliver only **Concept** (1–2 plain-English sentences) and **Hidden tension** (one short line). Keep source URLs in work notes unless asked.

```markdown
- **Concept:** One crisp, plain-English concept sentence (or 1–2 sentences)
- **Hidden tension:** One short line naming the human conflict or mystery inside it
```

The recorded "Grocery Train" run in [buckets/goopie/replay/](buckets/goopie/replay/) is an archive of the retired workflow and is not part of a new run.

### Bucket 6 — Anime Recreations
When Bucket 6 is drawn (`python3 scripts/draw_bucket.py --anime-recreation` forces it), the script prints 3 random real anime from 3 different visible mechanic categories in [buckets/anime-recreations/anime-bank.md](buckets/anime-recreations/anime-bank.md). The assistant then follows [buckets/anime-recreations/WORKFLOW.md](buckets/anime-recreations/WORKFLOW.md):

1. Optionally add a live trending pick from AniList or MyAnimeList when web access is available.
2. Apply the **Mute Test** first, to bank entries and live picks alike: the core rule must be physically visible in 1 second with the sound off. Automatically reject psychological voting games, debt or gambling, romance mind games, showbiz drama, and talk-only mysteries.
3. Apply the rest of the 1-Minute Roblox Filter (zero lore dump, world depth, family-friendly Roblox translation, visual clarity, freshness) and pick ONE anime.
4. Choose **Direct Roblox Recreation** (keep the iconic look recognizable for fans) or **Disguised Roblox-ified** (keep the world concept and rules, reskinned as an everyday Roblox town or school), whichever fits that anime best.
5. Understand the whole world, its main conflict, and the twists or creative storylines its world-building generates. Never summarize Episode 1.
6. Deliver ONE Concept Brief. It does not need to be an `"In this world, ..."` sentence.

```markdown
**<Anime Title> (Direct | Disguised)**
- **World Concept & Rules:** The core visible world-building mechanic (1–2 sentences)
- **Main Conflict:** The central tension/stakes that world naturally creates (1 sentence)
- **Twists / Creative Storylines:** 1–2 standout twists or creative story angles unlocked by the world-building (never an Episode 1 plot recap)
```

### Bucket 8 — Viral IG Story Breakdown
When Bucket 8 is drawn (`python3 scripts/draw_bucket.py --viral-ig` forces it), the assistant follows [buckets/viral-ig/WORKFLOW.md](buckets/viral-ig/WORKFLOW.md):

1. Check the 6-hour scan cache with `python3 buckets/viral-ig/manage_reels.py cache-next`.
2. On a cache miss, scan the seed accounts on Instagram for unused Roblox `"In this world"` story Reels from the last 48 hours with at least 300,000 views, cache the ranked list with `manage_reels.py cache-set`, and take the #1 Reel. If none qualify: search Instagram for new accounts, then relax to 72 hours at 300K, then 48 hours at 150K, and flag the fallback.
3. Download the winner with `buckets/viral-ig/fetch_reel.sh <REEL_URL>` (files over 40 MB are compressed to 480p), watch it, and extract the story only.
4. Record the Reel with `manage_reels.py record ...` so it is never repeated, delete the temp folder, and deliver the 6-section story-only breakdown: Hook / Topic Rule, Underlying Substance, Characters & Roles, Conflict & Stakes, Retention Loops, and Story Blocks (Setup, Planted Details, Escalation, Turning Point, Peak & False Defeat, Payoff, Final Line). Omit Source and Why It Went Viral, and always translate any niche terms, slang, or domain jargon from the video into dead-simple plain English (or explain it in 3–5 words on first mention) so nothing in the breakdown is ever confusing.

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
│   └── roblox-topic-finder/SKILL.md          # one opening concept (Buckets 1, 4, 5, 6, 8, 9)
├── scripts/
│   └── draw_bucket.py                        # random idea-bucket draw (1, 4, 5, 6, 8, 9)
├── buckets/
│   ├── goopie/                               # Bucket 5 — Goopie workflow
│   │   ├── START-HERE.md                     # how to launch a Goopie run
│   │   ├── WORKFLOW.md                       # 5-source story miner, pass/fail gates, output
│   │   └── replay/
│   │       ├── SOURCE-RECORD.md              # archived 26-route source record
│   │       ├── REVIEW-RECORD.md              # recorded reviewer judgments
│   │       ├── ballots.json                  # recorded ballots
│   │       ├── EXPECTED-BRIEF.md             # the recorded "Grocery Train" brief
│   │       └── verify_replay.py              # offline replay checker
│   └── anime-recreations/                    # Bucket 6 — Anime Recreations
│       ├── WORKFLOW.md                       # Mute Test, world transformation, Concept Brief format
│       └── anime-bank.md                     # 50 real anime in 6 visible mechanic categories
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

To add anime to Bucket 6, add a line in the same `- **Title** [Direct | Disguised | Either]: visible core mechanic — *Roblox angle:* wider world, conflict, or twist` format under a numbered category in `buckets/anime-recreations/anime-bank.md`; the draw script picks up every such line automatically.

To add new world-concept codes to Bucket 1, add a row to the right category table in `data/taxonomy.md` using the next free code in that category; the draw script picks up every coded row automatically.

## Background

See [docs/methodology.md](docs/methodology.md) for why the workflow focuses on the opening concept, why the old "mild ban + friendly mayor" frame fails, and what makes an opening concept go viral.

## License

[MIT](LICENSE)
