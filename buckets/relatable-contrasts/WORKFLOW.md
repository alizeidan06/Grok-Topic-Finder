# Bucket 4 — Relatable Contrasts & Comedy

Bucket 4 finds **one** funny, instantly visual Roblox contrast or comedy concept and delivers it as a stripped-down **Concept + Rules** card. It is a concept bucket at the idea level only. It does not write a script.

This file is self-contained. Follow the four steps in order.

---

## The root problem this workflow fixes

Bucket 4 used to keep cloning **one** trick: *"everyone has a visible rank or label, and one kid has a blank label that makes them immune."* The same idea came back as a `FREE` price tag, an `N/A` grade, a `STANDING` ticket, and a `NONE` power. Every "new" concept was a reskin of the last one.

It also borrowed Bucket 1's long Concept Card (Opening line, The catch, How life works here, Hook shape & source, Story potential), which buried the actual concept under filler.

**The fix:** rotate across **5 completely different comedy/contrast engines**, and deliver **only Concept + Rules**.

---

## The 5 comedy/contrast engines

Rotate across all 5. **Never use the same engine twice in a row.**

| # | Engine | What it is |
| --- | --- | --- |
| 1 | **Normal Job vs. Insane World** | An ordinary worker stuck dealing with absurd chaos. |
| 2 | **Ridiculous Everyday Rule / Cost** | A normal daily action triggers a hilarious physical consequence. |
| 3 | **Backwards Status** | The thing everyone normally wants is actually the worst thing to have. |
| 4 | **Inconvenient Power / Side Effect** | A cool ability ruined by one funny everyday catch. |
| 5 | **The System Loophole** | The `FREE` / unranked outsider. This is now strictly **1 of 5** engines, never the whole bucket. |

---

## Workflow

### Step 1: Pick ONE engine

```bash
python3 scripts/draw_bucket.py --comedy
```

The script randomly prints ONE of the 5 engines. Use that engine.

- If the printed engine is the same engine as the most recent Bucket 4 output you delivered (or the creator names a recent engine), rotate away from it: use a different engine, so the same engine is never used twice in a row.
- If the creator asks for a specific engine, use that one.
- If you can't run the script, pick one of the 5 engines yourself, still avoiding the most recent one.

### Step 2: Brainstorm 8–10 concepts strictly inside that engine

- Every candidate must clearly belong to the chosen engine.
- **Kill** any candidate that drifts back into another engine. In particular, kill anything that turns into "everyone has a rank/label, one kid has a blank label" unless the chosen engine is **The System Loophole**.
- **Kill** any candidate that clones a recent concept (same premise, same trick, or a reskin with a new prop).

### Step 3: Filter

Keep only candidates that pass all three checks:

1. **Instant 1-second visual comedy in Roblox.** The funny thing can be seen at a glance, with the sound off.
2. **Dead-simple plain English.** A 10-year-old gets it on one listen. No lore, no extra invented mechanics.
3. **2–3 clear rules that naturally generate funny conflict.** The rules should make trouble happen by themselves.

### Step 4: Deliver ONE winner

Pick the single best surviving concept and deliver it in the format below, then stop.

---

## Strict output format (Concept + Rules ONLY)

```markdown
- **Concept:** One crisp, plain-English concept sentence (no forced `"In this world"` opener required)
- **Rules:**
  - Rule 1 (one clear sentence)
  - Rule 2 (one clear sentence)
  - Rule 3 (optional; 2–3 rules total)
```

Do **NOT** include:

- NO "Opening line"
- NO "How life works here"
- NO "Hook shape & source"
- NO "Story potential"
- NO "The catch / cost" line, process notes, or lists of rejected ideas

---

## Reference examples (approved)

### Example 1 — Normal Job vs. Insane World

- **Concept:** A city full of giant anime-level superhero fights, told from the perspective of the one exhausted guy whose job is delivering hot pizza into the middle of active battles.
- **Rules:**
  - If the pizza arrives cold or crushed, it comes out of his paycheck, even if a villain just threw a bus at him.
  - Both heroes and villains pause their fights whenever he walks through, because nobody wants to get banned from the only pizza shop in town.

### Example 2 — Ridiculous Everyday Rule / Cost

- **Concept:** Every time someone tells a lie, their shoes permanently grow one size bigger.
- **Rules:**
  - Honest people walk around in normal sneakers, while scammers, politicians, and school bullies have to drag clown-sized boots down the hallway.
  - You can't take the shoes off until you admit the exact lie out loud.

### Example 3 — Backwards Status

- **Concept:** A town where being completely boring makes you a rich celebrity, and doing anything cool or dramatic gets you fined by the police.
- **Rules:**
  - People pay top dollar to watch the #1 most boring guy eat plain toast and stare at beige paint.
  - One kid accidentally does a backflip in public and goes viral for all the wrong reasons, forcing him to fake being boring to avoid going broke.
