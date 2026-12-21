# Bucket 7 — Anthology (Concept-First Town Rules)

Pool: all **247** original episodes of *The Twilight Zone* (1959–1964, 156 episodes) and *Are You Afraid of the Dark?* (1992–2000, 91 episodes), stored with full plot summaries in `episodes.json`.

No episode is ever reused once drawn (`used_episodes.json` tracks used episode IDs with file locking).

## How to run Bucket 7

1. **Draw one unused episode:**
   ```bash
   python3 buckets/anthology/pick_episode.py
   ```
   (Use `--peek` or `--peek N` for dry-run testing without marking episodes used; use `status` to check remaining counts.)

2. **Extract and rebuild live in 3 steps:**
   - **Step 1 — Strip the costume:** Throw out the episode's literal props, era, setting, and character names (no hockey sticks, thrift-store dummies, 1950s diners, or spaceships).
   - **Step 2 — Pull the core concept:** Identify the single coolest underlying human, social, or supernatural idea inside the episode.
   - **Step 3 — Turn it into a Public Town Rule:** Ask: *"If this episode's core idea were enforced as a public, everyday law on the entire town, what would that ONE simple rule be?"*

## Quality bar (non-negotiable)

Every Bucket 7 topic must pass both first-principles tests before you output it:

1. **The Tuesday Morning Test:** Drop a camera into town at 9 AM on a random Tuesday. Can you immediately see everyday people living around this rule (at school, on the street, at home)? If it only triggers for one person in a rare scene (diving in a pool while crying, inviting a guest inside, putting on headphones alone), it is a **plot beat**, not a town rule—rewrite it until the whole town lives under it.
2. **The One-Clause Law Test:** State **one public, visible law or mechanic**—never an `if X + condition Y -> secret twist Z` chain, and never cram the villain's secret or Act-2 twist into the opening line. Save the twist for the script; the opening line is just the clean surface everyone lives under.

Additional checks:
- **No goofy cursed-object gimmicks:** Never build the rule around a random one-off prop ("a magic hockey stick", "a talking dummy", "a potion").
- **Dead simple on one listen:** Clear in one sentence with instant 1–2 minute Roblox script potential.
- **No recent twist repeats:** Avoid repeating the exact mechanic of recent topics.

## Output format

```markdown
**<Episode Title> (<Show>, S#E#):** "In this town / In this world, ..."
```

One optional short sentence of extra detail only if needed; never a long multi-bullet card. No scripts.
