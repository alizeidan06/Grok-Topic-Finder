---
name: Roblox Topic Finder
description: >-
  Use when generating a viral Roblox "In this town / In this world" opening
  concept, then automatically hand off into Roblox Storyline Execution in the
  same turn unless openings-only was requested. Step 1 stays openings only—no
  locked-in villain, twist, or full plot—but by default do not stop after it:
  immediately continue into skills/roblox-storyline-execution/SKILL.md in the
  same response to deliver the 2–3 story paths and the Quick Vibe Debate
  Verdict.
---
# Roblox Topic Finder

This is **Step 1** of the Grok Topic Finder workflow. **Step 2** is [Roblox Storyline Execution](../roblox-storyline-execution/SKILL.md).

> **Default behavior: run end-to-end automatically.** Step 1 and Step 2 run straight through in **one response**. Do **not** stop after the Concept Card to ask whether to continue or wait for approval. As soon as Step 1 picks the opening, continue straight into `skills/roblox-storyline-execution/SKILL.md` in the same turn and deliver the Concept Card, the 2–3 story paths, and the Quick Vibe Debate Verdict together. Only stop after Step 1 if the creator **explicitly** asks for openings only (e.g., "just the topic", "opening concept only", "don't go past the topic").

## When to use
Use when generating a new **opening concept** for a viral Roblox "In this town / In this world" short story video (TikTok, YouTube Shorts, Instagram Reels, 1–2 minutes), and then automatically hand off into **Roblox Storyline Execution** in the same turn unless openings-only was requested.
**Step 1 itself is openings only.** Do NOT lock in a villain, twist, or full plot during Step 1—storyline development belongs to **Roblox Storyline Execution**. But that split is about which step does which job, not a pause: by default, do NOT stop and wait for approval after Step 1. Immediately continue straight into `skills/roblox-storyline-execution/SKILL.md` in the same response (only pause after Step 1 if the creator explicitly asks for openings only).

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
Draw randomly across buckets by default with `python3 scripts/draw_bucket.py` (or run `python3 scripts/draw_bucket.py --anime` to force Bucket 1). If Bucket 1 is drawn, the script also prints 3 random codes from the 43 in `data/taxonomy.md`; borrow the *world concept*, never the plot.

All paths below are relative to the repository root.
- **Bucket 1 — Anime world-concept subcategories (43 codes):** `data/taxonomy.md` and the source notes in `data/topic-sources/` (`anime-concept-bank.md`, `anime-top10.md`, `anime-viral-concepts.md`, `everyday-ideas-43.md`).
- **Bucket 2 — The 4 viral hook shapes:** impossible mechanic, costly rule as fact, "everyone does X except me", sharp relatable contrast. Reference patterns in `data/viral-20-analysis.md`.
- **Bucket 3 — Everyday feelings & acts as triggers:** fear, crying, lying, wishing, waving, sneezing, blinking, being ignored, being left out, growing up, embarrassment, jealousy.
- **Bucket 4 — Relatable contrasts & comedy:** mundane underdog vs absurd crowd ("everyone is at the party while I..."), absurd status ladders, everyday chores turned extreme.

## Workflow
1. **Draw:** Unless the creator specifies a vibe or bucket, pick a bucket at random with `python3 scripts/draw_bucket.py` (if Bucket 1 is drawn, the script prints 3 random codes).
2. **Brainstorm 12–15 raw opening lines internally**, spanning different hook shapes and moods (funny, eerie, wondrous, emotional).
3. **Hard-filter every candidate** against the Core Rules above. Drop anything that feels like a mild ban, a repeat, confusing, or weak on vehicle fit.
4. **Stress-test the top 3** by sketching 3–5 "how life works here" glimpses (funny or eerie everyday consequences). If the concept can't produce vivid, instantly visual everyday consequences, drop it.
5. **Pick ONE winner** and present it cleanly as the Concept Card. Then, **by default, do NOT stop and wait for approval**—immediately continue straight into `skills/roblox-storyline-execution/SKILL.md` in the same response to build the 2–3 distinct story paths and run the Quick Vibe Debate Verdict for that opening. Only pause after Step 1 if the creator explicitly asks for openings only.

## Output format (Concept Card — one winner)
- **Opening line:** `"In this town / In this world, ..."` (plain fact, 1–2 crisp sentences)
- **The catch / cost:** One line (if there is one; omit if the opening line already carries it)
- **How life works here (3–5 quick glimpses):** Vivid, visual, funny or eerie everyday consequences that prove the concept has legs
- **Hook shape & source:** Which of the 4 hook shapes + which bucket/code it came from
- **Story potential:** One short line on what kinds of vibes it could carry (no plot, no villain, no twist locked in)

Do not end your response here by default. In the same response, continue with **Roblox Storyline Execution** on this opening and deliver its 2–3 story paths and Quick Vibe Debate Verdict right below the Concept Card. End after the Concept Card only if the creator explicitly asked for openings only.
