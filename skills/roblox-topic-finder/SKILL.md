---
name: Roblox Topic Finder
description: >-
  Use when generating a viral Roblox "In this town / In this world" opening
  concept across the 6 active buckets: Bucket 1 (anime world-concept
  subcategories), Bucket 4 (relatable contrasts & comedy), the Goopie
  5-source story miner in Bucket 5, real Anime Recreations in
  Bucket 6, the Viral IG Story Breakdown of the top viral Roblox Instagram
  Reel in Bucket 8, and the zero-magic Grounded Ritual lane in Bucket 9;
  idea level only—no scripts.
---
# Roblox Topic Finder

**Grok Topic Finder** is a standalone workflow for finding one viral Roblox "In this town / In this world" opening concept.

## When to use
Use when generating a new **opening concept** for a viral Roblox "In this town / In this world" short story video (TikTok, YouTube Shorts, Instagram Reels, 1–2 minutes).
**Idea level only.** Deliver ONE top opening concept and stop. Do NOT lock in a villain, twist, full plot, or script.

## Core rules
1. **Deliver ONE chosen top opening concept** unless the creator explicitly asks for multiple. Brainstorm and filter internally, then hand over the single best winner.
2. **One sentence a 10-year-old gets on one listen.** No Roblox lore, anime lore, fandoms, or sequels. Family-friendly and non-graphic.
3. **Never take sayings literally—unless the saying becomes a huge impossible mechanic** (e.g., "nobody may touch grass" where touching grass physically transforms or traps you is fine; weak wordplay is out).
4. **Concept pull (required):** Line 1 alone must make you picture it and immediately ask "what happens?" or "which would I be?" through one of four hook shapes:
   - Impossible mechanic (e.g., tears turn to gold coins; gravity shuts off at midnight)
   - Deadly or costly rule stated as plain fact (e.g., when it waves at you, you have to wave back)
   - "Everyone does X, except me" (e.g., everyone is out partying while I wrap burgers; everyone gets a guardian angel on their 10th birthday, mine never came)
   - Sharp relatable contrast or comedy rule
   A mild ban on a harmless act ("singing is against the law", "whistling is banned") fails.
5. **Never use the dead frame:** no mild ban + friendly mayor/official with a soft catchphrase + sick relative + giant hidden-view twist.
6. **Vehicle fit (required):** The impossible mechanic or rule must be able to carry a big moment inside its own world (don't use a weak prop when a stronger vehicle like superpowers, shadows, or time fits better).
7. **Easy to picture in Roblox at a glance.**
8. **Fresh:** Not a famous existing story in a new coat, and never repeat the same hook shape + theme as recent concepts.
9. **Personal trigger (preferred, not required):** Rules set off by something everyone feels or does (fear, crying, lying, wishing, waving, being ignored, being left out, growing up) consistently hit harder.

## Idea buckets (pick at random unless the creator names a vibe or bucket)
The active buckets are **1, 4, 5, 6, 8 and 9**; their numbers are kept as they are and are not renumbered. Draw randomly across these 6 buckets by default, with equal odds, with `python3 scripts/draw_bucket.py` (or run `python3 scripts/draw_bucket.py --anime` to force Bucket 1, `python3 scripts/draw_bucket.py --comedy` to force Bucket 4, `python3 scripts/draw_bucket.py --goopie` to force Bucket 5, `python3 scripts/draw_bucket.py --anime-recreation` to force Bucket 6, `python3 scripts/draw_bucket.py --viral-ig` to force Bucket 8, or `python3 scripts/draw_bucket.py --grounded-ritual` to force Bucket 9). If Bucket 1 is drawn, the script also prints 3 random codes from the 43 in `data/taxonomy.md`; borrow the *world concept*, never the plot.

All paths below are relative to the repository root.
- **Bucket 1 — Anime world-concept subcategories (43 codes):** `data/taxonomy.md` and the source notes in `data/topic-sources/` (`anime-concept-bank.md`, `anime-top10.md`, `anime-viral-concepts.md`, `everyday-ideas-43.md`).
- **Bucket 4 — Relatable contrasts & comedy:** funny, instantly visual contrasts, rotated across 5 comedy/contrast engines (Normal Job vs. Insane World, Ridiculous Everyday Rule / Cost, Backwards Status, Inconvenient Power / Side Effect, and The System Loophole), delivered as **Concept + Rules** only. File: `buckets/relatable-contrasts/WORKFLOW.md`.
- **Bucket 5 — Goopie:** a 5-source story miner using only strange real history and lost jobs, folklore and local customs, weird documented true events, urban legends and folk horror, and viral human stories and confessions. Goopie and SensBlox are style inspiration only, never idea sources. Files: `buckets/goopie/START-HERE.md` (read first) and `buckets/goopie/WORKFLOW.md`.
- **Bucket 6 — Anime Recreations:** actual real anime whose worlds are recreated as 1–2 minute Roblox videos, using a mix of Direct Roblox Recreations and Disguised Roblox-ified recreations (whichever fits the specific anime best). Files: `buckets/anime-recreations/WORKFLOW.md` and the 50-anime bank `buckets/anime-recreations/anime-bank.md`. Unlike Bucket 1, which borrows an abstract world concept and invents a new rule, Bucket 6 recreates a real anime's world concept, main conflict, and twists, never a summary of its first episode.
- **Bucket 8 — Viral IG Story Breakdown:** finds the #1 most-viewed unused Roblox "In this world / In this town" Instagram Reel posted in the last 48 hours with at least 300,000 views, watches the actual video, and delivers one clean, story-only breakdown: strictly what is needed to complete the story. Files: `buckets/viral-ig/WORKFLOW.md`, `buckets/viral-ig/seed_accounts.json` (seed accounts), `buckets/viral-ig/used_reels.json` (Reels already delivered, never repeated), `buckets/viral-ig/queue.json` (6-hour scan cache), `buckets/viral-ig/manage_reels.py` (state tool), and `buckets/viral-ig/fetch_reel.sh` (download + 40 MB compression). Unlike the concept buckets, Bucket 8 does not produce a new opening concept; it breaks down a proven viral story.
- **Bucket 9 — Grounded Ritual:** zero-magic, zero-sci-fi, 100% real-world possible concepts built around a weird, stubborn, everyday two-person ritual or catchphrase between people who care about each other (a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo). File: `buckets/grounded-ritual/WORKFLOW.md`. Unlike Buckets 1, 4, 5 and 6, it never opens with `"In this world..."` and never uses a superpower or supernatural mechanic.

## Workflow
1. **Draw:** Unless the creator specifies a vibe or bucket, pick a bucket at random with `python3 scripts/draw_bucket.py` (if Bucket 1 is drawn, the script prints 3 random codes; if Bucket 4 is drawn, the script draws 1 of its 5 comedy/contrast engines and points to the Relatable Contrasts workflow; if Bucket 5 is drawn, the script points to the Goopie files; if Bucket 6 is drawn, the script prints 3 random real anime; if Bucket 8 is drawn, the script points to the Viral IG workflow and prints its current state; if Bucket 9 is drawn, the script points to the Grounded Ritual workflow). If the creator names Relatable Contrasts, comedy, or Bucket 4, use Bucket 4. If the creator names Goopie or Bucket 5, use Bucket 5. If the creator names Anime Recreations or Bucket 6, use Bucket 6. If the creator names Viral IG Story Breakdown, Viral IG, Bucket 8, or asks to break down the most viral recent Roblox "In this world" Instagram Reel, use Bucket 8. If the creator names Grounded Ritual, Bucket 9, zero-magic, real-life ritual, catchphrase flip, or "purple rice", use Bucket 9.
2. **Branch on the bucket:**
   - **Bucket 5 (Goopie) drawn or requested:** read `buckets/goopie/START-HERE.md` and `buckets/goopie/WORKFLOW.md` and run that exact workflow: a fresh public-source scan across all 5 story sources (2 verified items each), turning each item into a simple story concept, then the 7 Pass/Fail Story Gates. Keep only candidates that pass every gate; hard kill any grind loop (train, earn, upgrade, buy better tool, get rarer reward). No points scoring and no upgrade progression check. Deliver **only Concept and Hidden tension** for one winner. Keep source URLs and gate results in your work notes unless asked, keep it at the idea level, and stop.
   - **Bucket 6 (Anime Recreations) drawn or requested:** read `buckets/anime-recreations/WORKFLOW.md` and use the 3 anime candidates the script drew from `buckets/anime-recreations/anime-bank.md` (optionally add a live trending pick from AniList or MyAnimeList). Apply the **Mute Test** first to every candidate, including live picks: the core rule must be physically visible in 1 second with the sound off; automatically reject psychological voting games, debt or gambling, romance mind games, showbiz drama, and talk-only mysteries. Apply the rest of the 1-Minute Roblox Filter, pick ONE real anime, and choose **Direct Roblox Recreation** or **Disguised Roblox-ified** internally (whichever fits that anime best). Understand the whole world, its main conflict, and the twists or creative storylines its world-building generates; never summarize Episode 1. Deliver **ONE Concept Brief** in the Bucket 6 format below. Bucket 6's own format overrides the general opening-line rules and the general rule against including a twist. Keep it at the idea level and stop after the brief.
   - **Bucket 4 (Relatable Contrasts & Comedy) drawn or requested:** read `buckets/relatable-contrasts/WORKFLOW.md` and follow it: use the ONE comedy/contrast engine the script drew (Normal Job vs. Insane World, Ridiculous Everyday Rule / Cost, Backwards Status, Inconvenient Power / Side Effect, or The System Loophole), rotating away if it is the same engine as the most recent Bucket 4 output so the same engine is never used twice in a row; brainstorm 8–10 concepts strictly inside that engine, killing anything that drifts into another engine or clones a recent concept (never default to the "everyone has a visible rank/label, one kid has a blank label" trick unless The System Loophole was drawn); filter for instant 1-second visual comedy in Roblox, dead-simple plain English, and 2–3 clear rules that naturally generate funny conflict; and deliver **ONE winner** in the Bucket 4 Concept + Rules format below. Stop after it.
   - **Bucket 8 (Viral IG Story Breakdown) drawn or requested:** read `buckets/viral-ig/WORKFLOW.md` and run its four stages exactly: (1) check the 6-hour cache with `python3 buckets/viral-ig/manage_reels.py cache-next`; (2) on a cache miss, scan the seed accounts on Instagram in a signed-in browser for Reels posted within 48 hours (verify the exact `<time datetime>`, never "2d ago" labels) with at least 300,000 views, in true Roblox "In this world" story format, and not in `used_reels.json`, cache the ranked list with `manage_reels.py cache-set`, and take the #1 Reel (fallback ladder if none qualify: Instagram search for new accounts, then 72h at 300K, then 48h at 150K, always flagged); (3) download it with `buckets/viral-ig/fetch_reel.sh <REEL_URL>`, watch `final_path` with the locked story-only extraction prompt, record it with `manage_reels.py record`, and delete the temp folder; (4) deliver ONE story-only breakdown in the Bucket 8 4-section short-sentence format below and stop. Never include script-writing instructions, word counts, timestamps, or Roblox 3D visual/animation/production directions. Always translate any niche terms, slang, or domain jargon from the video into dead-simple plain English (or explain it in 3–5 words on first mention) so nothing in the breakdown is ever confusing.
   - **Bucket 9 (Grounded Ritual) drawn or requested:** read `buckets/grounded-ritual/WORKFLOW.md` and follow it: brainstorm 8–12 weird, stubborn, real-life rituals or catchphrases between two people who care about each other; keep only concepts with all 4 locked ingredients in ONE single chain (the ritual hook, a funny or annoying Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo); apply the kill-switch filters (single chain, no secret given away in line 1, zero magic or sci-fi, fresh relationship pair and hidden truth); and deliver **ONE winner** in the Bucket 9 format below. Idea level only, no full script. Stop after the card.
   - **Bucket 1 drawn or requested:** run steps 3–6 below and deliver ONE Concept Card.
3. **Brainstorm 12–15 raw opening lines internally**, spanning different hook shapes and moods (funny, eerie, wondrous, emotional).
4. **Hard-filter every candidate** against the Core Rules above. Drop anything that feels like a mild ban, a repeat, confusing, or weak on vehicle fit.
5. **Stress-test the top 3** by sketching 3–5 "how life works here" glimpses (funny or eerie everyday consequences). If the concept can't produce vivid, instantly visual everyday consequences, drop it.
6. **Pick ONE winner** and present it cleanly as the Concept Card, then stop.

## Output format (Bucket 1: Concept Card — one winner)
- **Opening line:** `"In this town / In this world, ..."` (plain fact, 1–2 crisp sentences)
- **The catch / cost:** One line (if there is one; omit if the opening line already carries it)
- **How life works here (3–5 quick glimpses):** Vivid, visual, funny or eerie everyday consequences that prove the concept has legs
- **Hook shape & source:** Which of the 4 hook shapes + which bucket/code it came from
- **Story potential:** One short line on what kinds of vibes it could carry (no plot, no villain, no twist locked in)

## Output format (Bucket 5: Goopie — one winner)

```markdown
- **Concept:** One crisp, plain-English concept sentence (or 1–2 sentences)
- **Hidden tension:** One short line naming the human conflict or mystery inside it
```

Keep source URLs in your work notes unless asked. No process notes or progression steps. See `buckets/goopie/WORKFLOW.md`.

## Output format (Bucket 6: Concept Brief — one winner)

The output does not need to be an `"In this world, ..."` sentence.

```markdown
**<Anime Title> (Direct | Disguised)**
- **World Concept & Rules:** The core visible world-building mechanic (1–2 sentences)
- **Main Conflict:** The central tension/stakes that world naturally creates (1 sentence)
- **Twists / Creative Storylines:** 1–2 standout twists or creative story angles unlocked by the world-building (never an Episode 1 plot recap)
```

See `buckets/anime-recreations/WORKFLOW.md` for the full Bucket 6 rules and an example.

## Output format (Bucket 4: Relatable Contrasts & Comedy — Concept + Rules only)

```markdown
- **Concept:** One crisp, plain-English concept sentence (no forced `"In this world"` opener required)
- **Rules:**
  - Rule 1 (one clear sentence)
  - Rule 2 (one clear sentence)
  - Rule 3 (optional; 2–3 rules total)
```

NO "Opening line", NO "How life works here", NO "Hook shape & source", NO "Story potential". See `buckets/relatable-contrasts/WORKFLOW.md` for the 5-engine rotation, the filters, and the 3 approved reference examples.

## Output format (Bucket 8: Viral IG Story Breakdown — 4-section short-sentence, story only)

```markdown
**1. The Full Story (Step by Step)**
1. Short one-idea sentence (max 12–15 words).
2. Next beat...
(Numbered chronological steps from opening rule to final payoff.)

**2. Exact Rules & Mechanics**
- **Mechanic / Rule:** Short plain-English explanation.
- **Villain's / Conflict's trick:** Exact cause-and-effect link.
- **How the hero wins:** Exact cause-and-effect link.

**3. Characters**
- **Name:** Short plain-English role.

**4. Key Beats**
- **Planted details:** Short plain-English list.
- **False defeat:** One short sentence.
- **Final line:** Exact quote (translate any jargon in brackets if needed).
```

**Clarity rules:** One idea per sentence, max 12–15 words per sentence. No dense paragraphs or run-on sentences; tell the story as short, numbered steps, like texting a friend what happened in a movie. **Plain-English / No Unexplained Jargon:** always translate any niche terms, slang, or domain jargon from the video (for example, orchestra terms like "first chair" / "no chair" → "#1 ranked musician" / "no rank at all") into dead-simple plain English on first mention. **Zero missing causal links:** explicitly state *why* each rule or trick works, so someone who never saw the video gets 100% of the story on one read. Omit Source and Why It Went Viral, and never include script-writing instructions, word counts, timestamps, or Roblox 3D visual/animation/production directions. See `buckets/viral-ig/WORKFLOW.md` for the full rules and the gold-standard "The Singer" example.

## Output format (Bucket 9: Grounded Ritual — one winner)

```markdown
### <Title> (<Relationship Pair>)
- **Hook:** 1–2 sentences stating the weird ritual plainly (no spoiler)
- **Comedy Act 1:** 2–3 vivid, funny everyday beats
- **The Inversion:** The hidden human truth + the exact moment the goal flips
- **Closing Echo:** One short callback line
```

Idea level only, no full script. See `buckets/grounded-ritual/WORKFLOW.md` for the 4 locked ingredients, the kill-switch filters, and the reference examples.

End your response after the Concept Card (Bucket 1), the Concept + Rules card (Bucket 4), the Concept and Hidden tension (Bucket 5), the Concept Brief (Bucket 6), the story-only Viral IG breakdown (Bucket 8), or the Grounded Ritual card (Bucket 9). This workflow delivers opening concepts at the idea level only—no scripts (Bucket 8 delivers a story breakdown of a viral Reel, also with no script).
