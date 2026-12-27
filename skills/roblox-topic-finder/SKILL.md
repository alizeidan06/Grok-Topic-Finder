---
name: Roblox Topic Finder
description: >-
  Use when generating a viral Roblox "In this town / In this world" opening
  concept across Buckets 1–9 (including the Goopie 26-route public-source
  workflow in Bucket 5, real Anime Recreations in Bucket 6, the Anthology
  bucket of Twilight Zone and Are You Afraid of the Dark? ideas in Bucket 7,
  the Viral IG Story Breakdown of the top viral Roblox Instagram Reel in
  Bucket 8, and the zero-magic Grounded Ritual lane in Bucket 9; idea level
  only—no scripts).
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
Draw randomly across Buckets 1–9 by default, with equal odds, with `python3 scripts/draw_bucket.py` (or run `python3 scripts/draw_bucket.py --anime` to force Bucket 1, `python3 scripts/draw_bucket.py --goopie` to force Bucket 5, `python3 scripts/draw_bucket.py --anime-recreation` to force Bucket 6, `python3 scripts/draw_bucket.py --anthology` to force Bucket 7, `python3 scripts/draw_bucket.py --viral-ig` to force Bucket 8, or `python3 scripts/draw_bucket.py --grounded-ritual` to force Bucket 9). If Bucket 1 is drawn, the script also prints 3 random codes from the 43 in `data/taxonomy.md`; borrow the *world concept*, never the plot.

All paths below are relative to the repository root.
- **Bucket 1 — Anime world-concept subcategories (43 codes):** `data/taxonomy.md` and the source notes in `data/topic-sources/` (`anime-concept-bank.md`, `anime-top10.md`, `anime-viral-concepts.md`, `everyday-ideas-43.md`).
- **Bucket 2 — The 4 viral hook shapes:** impossible mechanic, costly rule as fact, "everyone does X except me", sharp relatable contrast. Reference patterns in `data/viral-20-analysis.md`.
- **Bucket 3 — Everyday feelings & acts as triggers:** fear, crying, lying, wishing, waving, sneezing, blinking, being ignored, being left out, growing up, embarrassment, jealousy.
- **Bucket 4 — Relatable contrasts & comedy:** mundane underdog vs absurd crowd ("everyone is at the party while I..."), absurd status ladders, everyday chores turned extreme.
- **Bucket 5 — Goopie:** a dedicated 26-route public-source scan + 3-reviewer chatroom workflow. Files: `buckets/goopie/START-HERE.md` (read first), `buckets/goopie/WORKFLOW.md`, and the recorded offline replay in `buckets/goopie/replay/`.
- **Bucket 6 — Anime Recreations:** actual real anime recreated as 1–2 minute Roblox videos, using a mix of Direct Roblox Recreations and Disguised Roblox-ified recreations (whichever fits the specific anime best). Files: `buckets/anime-recreations/WORKFLOW.md` and the 56-anime bank `buckets/anime-recreations/anime-bank.md`. Unlike Bucket 1, which borrows an abstract world concept and invents a new rule, Bucket 6 recreates a real anime.
- **Bucket 7 — Anthology:** 247 original episodes (concept-first town rules) adapted from the 247 original episodes of The Twilight Zone (1959–1964) and Are You Afraid of the Dark? (1992–2000), with 3 variations per episode. Files: `buckets/anthology/WORKFLOW.md`, the pool `buckets/anthology/episodes.json`, the readable list `buckets/anthology/all_doable_roblox_topics.md`, and the record of used ideas `buckets/anthology/used_episodes.json`. This bucket only picks one unused idea at random. As soon as an idea is used, it is recorded and is never used again.
- **Bucket 8 — Viral IG Story Breakdown:** finds the #1 most-viewed unused Roblox "In this world / In this town" Instagram Reel posted in the last 48 hours with at least 300,000 views, watches the actual video, and delivers one clean, story-only breakdown: strictly what is needed to complete the story. Files: `buckets/viral-ig/WORKFLOW.md`, `buckets/viral-ig/seed_accounts.json` (seed accounts), `buckets/viral-ig/used_reels.json` (Reels already delivered, never repeated), `buckets/viral-ig/queue.json` (6-hour scan cache), `buckets/viral-ig/manage_reels.py` (state tool), and `buckets/viral-ig/fetch_reel.sh` (download + 40 MB compression). Unlike Buckets 1–7, Bucket 8 does not produce a new opening concept; it breaks down a proven viral story.
- **Bucket 9 — Grounded Ritual:** zero-magic, zero-sci-fi, 100% real-world possible concepts built around a weird, stubborn, everyday two-person ritual or catchphrase between people who care about each other (a funny Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo). File: `buckets/grounded-ritual/WORKFLOW.md`. Unlike Buckets 1–7, it never opens with `"In this world..."` and never uses a superpower or supernatural mechanic.

## Workflow
1. **Draw:** Unless the creator specifies a vibe or bucket, pick a bucket at random with `python3 scripts/draw_bucket.py` (if Bucket 1 is drawn, the script prints 3 random codes; if Bucket 5 is drawn, the script points to the Goopie files; if Bucket 6 is drawn, the script prints 3 random real anime; if Bucket 7 is drawn, the script picks one unused Anthology idea and marks it used; if Bucket 8 is drawn, the script points to the Viral IG workflow and prints its current state; if Bucket 9 is drawn, the script points to the Grounded Ritual workflow). If the creator names Goopie or Bucket 5, use Bucket 5. If the creator names Anime Recreations or Bucket 6, use Bucket 6. If the creator names Anthology or Bucket 7, use Bucket 7. If the creator names Viral IG Story Breakdown, Viral IG, Bucket 8, or asks to break down the most viral recent Roblox "In this world" Instagram Reel, use Bucket 8. If the creator names Grounded Ritual, Bucket 9, zero-magic, real-life ritual, catchphrase flip, or "purple rice", use Bucket 9.
2. **Branch on the bucket:**
   - **Bucket 5 (Goopie) drawn or requested:** read `buckets/goopie/START-HERE.md` and `buckets/goopie/WORKFLOW.md` and run that exact workflow: the fresh 26-route public-source scan, then the independent 3-reviewer chatroom (or the manual chatroom / solo fallback described in `START-HERE.md` if you cannot open other chats), the source progression check, and the one-topic selection. Deliver **only the 4-part winner brief** defined in `buckets/goopie/WORKFLOW.md`: **Topic**, **Why it won**, **Where it came from**, **How it progresses** (two or three beats). Keep it at the idea level, keep the research ledger in your work notes, and stop after the brief. To check the recorded Grocery Train run offline, run `python3 buckets/goopie/replay/verify_replay.py`.
   - **Bucket 6 (Anime Recreations) drawn or requested:** read `buckets/anime-recreations/WORKFLOW.md` and use the 3 anime candidates the script drew from `buckets/anime-recreations/anime-bank.md` (optionally add a live trending pick from AniList or MyAnimeList). Apply the 1-Minute Roblox Filter, pick ONE real anime, choose **Direct Roblox Recreation** or **Disguised Roblox-ified** internally (whichever fits that anime best), and deliver **ONE ultra-short topic** in the Bucket 6 format below: the anime title with its Direct or Disguised tag, the one-sentence Roblox opening line, and at most 1–2 short sentences of extra detail only if needed. No multi-bullet card, no scene list, no style explanation. Keep it at the idea level and stop after the topic.
   - **Bucket 7 (Anthology) drawn or requested:** read `buckets/anthology/WORKFLOW.md`. All this bucket does is randomly pick one unused idea from the 247 in `buckets/anthology/episodes.json`. If the random bucket draw already printed a Bucket 7 topic, use that topic, because it is already marked used. Otherwise run `python3 buckets/anthology/pick_episode.py pick`, which picks one unused idea at random and records it in `buckets/anthology/used_episodes.json`. As soon as an idea is used, it is never used again. Deliver that one idea exactly as picked, in the Bucket 7 ultra-short format below, and stop. Do not rank, replace, or rewrite it.
   - **Bucket 8 (Viral IG Story Breakdown) drawn or requested:** read `buckets/viral-ig/WORKFLOW.md` and run its four stages exactly: (1) check the 6-hour cache with `python3 buckets/viral-ig/manage_reels.py cache-next`; (2) on a cache miss, scan the seed accounts on Instagram in a signed-in browser for Reels posted within 48 hours (verify the exact `<time datetime>`, never "2d ago" labels) with at least 300,000 views, in true Roblox "In this world" story format, and not in `used_reels.json`, cache the ranked list with `manage_reels.py cache-set`, and take the #1 Reel (fallback ladder if none qualify: Instagram search for new accounts, then 72h at 300K, then 48h at 150K, always flagged); (3) download it with `buckets/viral-ig/fetch_reel.sh <REEL_URL>`, watch `final_path` with the locked story-only extraction prompt, record it with `manage_reels.py record`, and delete the temp folder; (4) deliver ONE story-only breakdown in the Bucket 8 format below and stop. Never include script-writing instructions, word counts, timestamps, or Roblox 3D visual/animation/production directions.
   - **Bucket 9 (Grounded Ritual) drawn or requested:** read `buckets/grounded-ritual/WORKFLOW.md` and follow it: brainstorm 8–12 weird, stubborn, real-life rituals or catchphrases between two people who care about each other; keep only concepts with all 4 locked ingredients in ONE single chain (the ritual hook, a funny or annoying Act 1, a hidden human truth, and a goal inversion or mirror flip with a short closing echo); apply the kill-switch filters (single chain, no secret given away in line 1, zero magic or sci-fi, fresh relationship pair and hidden truth); and deliver **ONE winner** in the Bucket 9 format below. Idea level only, no full script. Stop after the card.
   - **Buckets 1–4 drawn or requested:** run steps 3–6 below and deliver ONE Concept Card.
3. **Brainstorm 12–15 raw opening lines internally**, spanning different hook shapes and moods (funny, eerie, wondrous, emotional).
4. **Hard-filter every candidate** against the Core Rules above. Drop anything that feels like a mild ban, a repeat, confusing, or weak on vehicle fit.
5. **Stress-test the top 3** by sketching 3–5 "how life works here" glimpses (funny or eerie everyday consequences). If the concept can't produce vivid, instantly visual everyday consequences, drop it.
6. **Pick ONE winner** and present it cleanly as the Concept Card, then stop.

## Output format (Buckets 1–4: Concept Card — one winner)
- **Opening line:** `"In this town / In this world, ..."` (plain fact, 1–2 crisp sentences)
- **The catch / cost:** One line (if there is one; omit if the opening line already carries it)
- **How life works here (3–5 quick glimpses):** Vivid, visual, funny or eerie everyday consequences that prove the concept has legs
- **Hook shape & source:** Which of the 4 hook shapes + which bucket/code it came from
- **Story potential:** One short line on what kinds of vibes it could carry (no plot, no villain, no twist locked in)

## Output format (Bucket 5: Goopie winner brief)
Use the 4-part brief exactly as `buckets/goopie/WORKFLOW.md` defines it (Topic, Why it won, Where it came from, How it progresses). See `buckets/goopie/replay/EXPECTED-BRIEF.md` for the recorded example.

## Output format (Bucket 6: ultra-short topic — one winner)

```markdown
**<Anime Title> (Direct | Disguised):** "In this town / In this world, ..."

1–2 short sentences of extra detail only if needed. Nothing else.
```

See `buckets/anime-recreations/WORKFLOW.md` for the full Bucket 6 rules and an example.

## Output format (Bucket 7: Anthology — concept-first town rule)

```markdown
**<Episode Title> (<Show>, S#E#):** "In this town / In this world, ..."
```

Must pass the **Tuesday Morning Test** (everyone in town lives around it daily, not a rare one-person plot beat) and the **One-Clause Law Test** (one public, visible law—save the twist for the script). See `buckets/anthology/WORKFLOW.md`.

## Output format (Bucket 8: Viral IG Story Breakdown — story only)

```markdown
**1. Hook / Topic Rule**
**2. Underlying Substance**
**3. Characters & Roles**
**4. Conflict & Stakes**
**5. Retention Loops**
**6. Story Blocks** — Setup, Planted Details, Escalation, Turning Point, Peak & False Defeat, Payoff, Final Line
```

Use clear, simple language. Omit Source and Why It Went Viral, and never include script-writing instructions, word counts, timestamps, or Roblox 3D visual/animation/production directions. See `buckets/viral-ig/WORKFLOW.md`.

## Output format (Bucket 9: Grounded Ritual — one winner)

```markdown
### <Title> (<Relationship Pair>)
- **Hook:** 1–2 sentences stating the weird ritual plainly (no spoiler)
- **Comedy Act 1:** 2–3 vivid, funny everyday beats
- **The Inversion:** The hidden human truth + the exact moment the goal flips
- **Closing Echo:** One short callback line
```

Idea level only, no full script. See `buckets/grounded-ritual/WORKFLOW.md` for the 4 locked ingredients, the kill-switch filters, and the reference examples.

End your response after the Concept Card (Buckets 1–4), the Goopie winner brief (Bucket 5), the ultra-short topic (Bucket 6), the ultra-short Anthology topic (Bucket 7), the story-only Viral IG breakdown (Bucket 8), or the Grounded Ritual card (Bucket 9). This workflow delivers opening concepts at the idea level only—no scripts (Bucket 8 delivers a story breakdown of a viral Reel, also with no script).
