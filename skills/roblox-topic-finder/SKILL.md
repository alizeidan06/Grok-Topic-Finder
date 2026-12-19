---
name: Roblox Topic Finder
description: >-
  Use when generating a viral Roblox "In this town / In this world" opening
  concept across Buckets 1–6 (including the Goopie 26-route public-source
  workflow in Bucket 5 and real Anime Recreations in Bucket 6; idea level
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
Draw randomly across Buckets 1–6 by default with `python3 scripts/draw_bucket.py` (or run `python3 scripts/draw_bucket.py --anime` to force Bucket 1, `python3 scripts/draw_bucket.py --goopie` to force Bucket 5, or `python3 scripts/draw_bucket.py --anime-recreation` to force Bucket 6). If Bucket 1 is drawn, the script also prints 3 random codes from the 43 in `data/taxonomy.md`; borrow the *world concept*, never the plot.

All paths below are relative to the repository root.
- **Bucket 1 — Anime world-concept subcategories (43 codes):** `data/taxonomy.md` and the source notes in `data/topic-sources/` (`anime-concept-bank.md`, `anime-top10.md`, `anime-viral-concepts.md`, `everyday-ideas-43.md`).
- **Bucket 2 — The 4 viral hook shapes:** impossible mechanic, costly rule as fact, "everyone does X except me", sharp relatable contrast. Reference patterns in `data/viral-20-analysis.md`.
- **Bucket 3 — Everyday feelings & acts as triggers:** fear, crying, lying, wishing, waving, sneezing, blinking, being ignored, being left out, growing up, embarrassment, jealousy.
- **Bucket 4 — Relatable contrasts & comedy:** mundane underdog vs absurd crowd ("everyone is at the party while I..."), absurd status ladders, everyday chores turned extreme.
- **Bucket 5 — Goopie:** a dedicated 26-route public-source scan + 3-reviewer chatroom workflow. Files: `buckets/goopie/START-HERE.md` (read first), `buckets/goopie/WORKFLOW.md`, and the recorded offline replay in `buckets/goopie/replay/`.
- **Bucket 6 — Anime Recreations:** actual real anime recreated as 1–2 minute Roblox videos, using a mix of Direct Roblox Recreations and Disguised Roblox-ified recreations (whichever fits the specific anime best). Files: `buckets/anime-recreations/WORKFLOW.md` and the 56-anime bank `buckets/anime-recreations/anime-bank.md`. Unlike Bucket 1, which borrows an abstract world concept and invents a new rule, Bucket 6 recreates a real anime.

## Workflow
1. **Draw:** Unless the creator specifies a vibe or bucket, pick a bucket at random with `python3 scripts/draw_bucket.py` (if Bucket 1 is drawn, the script prints 3 random codes; if Bucket 5 is drawn, the script points to the Goopie files; if Bucket 6 is drawn, the script prints 3 random real anime). If the creator names Goopie or Bucket 5, use Bucket 5. If the creator names Anime Recreations or Bucket 6, use Bucket 6.
2. **Branch on the bucket:**
   - **Bucket 5 (Goopie) drawn or requested:** read `buckets/goopie/START-HERE.md` and `buckets/goopie/WORKFLOW.md` and run that exact workflow: the fresh 26-route public-source scan, then the independent 3-reviewer chatroom (or the manual chatroom / solo fallback described in `START-HERE.md` if you cannot open other chats), the source progression check, and the one-topic selection. Deliver **only the 4-part winner brief** defined in `buckets/goopie/WORKFLOW.md`: **Topic**, **Why it won**, **Where it came from**, **How it progresses** (two or three beats). Keep it at the idea level, keep the research ledger in your work notes, and stop after the brief. To check the recorded Grocery Train run offline, run `python3 buckets/goopie/replay/verify_replay.py`.
   - **Bucket 6 (Anime Recreations) drawn or requested:** read `buckets/anime-recreations/WORKFLOW.md` and use the 3 anime candidates the script drew from `buckets/anime-recreations/anime-bank.md` (optionally add a live trending pick from AniList or MyAnimeList). Apply the 1-Minute Roblox Filter, pick ONE real anime, choose **Direct Roblox Recreation** or **Disguised Roblox-ified** (whichever fits that anime best, with 1 line on why), sketch 3–5 blocky 3D Roblox visual moments, and deliver **ONE Anime Recreation Card**. Keep it at the idea level and stop after the card.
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

## Output format (Bucket 6: Anime Recreation Card — one winner)
- **Source anime & hook:** Exact anime title + the specific Episode-1 premise or iconic mechanic being recreated
- **Adaptation style:** `Direct Roblox Recreation` or `Disguised Roblox-ified` (plus 1 short line on why it fits this anime best)
- **Roblox opening line:** `"In this town / In this world, ..."` (plain fact, 1–2 crisp sentences, zero anime jargon)
- **The catch / cost:** One line (omit if already inside line 1)
- **What stays iconic vs. what gets Roblox-ified:** 2 quick bullets (what fans recognize vs. how it's simplified or made family-friendly for Roblox)
- **How scenes play out in Roblox (3–5 visual moments):** Concrete blocky 3D visual beats
- **Story potential:** One short line on the vibe or hook pull (idea level only, no plot lock-in, no script)

See `buckets/anime-recreations/WORKFLOW.md` for the full Bucket 6 rules and an example card.

End your response after the Concept Card (Buckets 1–4), the Goopie winner brief (Bucket 5), or the Anime Recreation Card (Bucket 6). This workflow delivers opening concepts at the idea level only—no scripts.
