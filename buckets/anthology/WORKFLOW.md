# Bucket 7 — Anthology: Workflow

Bucket 7 uses Roblox opening ideas adapted from episodes of **The Twilight Zone** (1959–1964) and **Are You Afraid of the Dark?** (1992–2000).

Ali's rule for this bucket: "for this bucket all we'll be doing is randomly picking which one to use, and as soon as we use it, we wont use it anymore."

## The pool

- `ideas.json` holds 741 ideas: 3 different variations for each of 247 original episodes, 156 from The Twilight Zone and 91 from Are You Afraid of the Dark?.
- `all_doable_roblox_topics.md` is the same list, grouped by episode, for reading.
- `used.json` records every idea that has already been used.
- Each variation is its own idea. Using one variation does not remove the other variations from the same episode.

## Steps

1. When Bucket 7 is drawn at random, or when the creator asks for the Anthology bucket or Bucket 7, run:

   ```bash
   python3 buckets/anthology/pick_idea.py pick
   ```

   If the random bucket draw printed a Bucket 7 topic, that topic has already been picked and marked used. Use that topic and do not run the picker again.

2. The picker chooses one idea at random from the ideas not listed in `used.json`.
3. As soon as the idea is picked, the picker adds it to `used.json`, so it will never be picked again.
4. Deliver that one idea in the ultra-short format below. Do not rank ideas, do not brainstorm replacements, and do not rewrite the picked line.
5. Stop. Idea level only, no script.

To see how many ideas remain, run `python3 buckets/anthology/pick_idea.py status`. To list used ideas, run `python3 buckets/anthology/pick_idea.py used`.

If no unused ideas are left, say so instead of reusing one.

Three ideas given earlier are already marked used:

- The Tale of Oblivion, variation 1: "In this world, whatever you write down and erase with a magic eraser disappears from real life."
- The Tale of the Midnight Madness, variation 1: "In this town, movie monsters can walk out of the screen into real life."
- The After Hours, variation 1: "In this town, the store mannequins take turns living as real people for one month at a time."

## Output format (ultra-short)

```markdown
**<Episode Title> (<Show>, S#E#):** "In this town / In this world, ..."
```

Nothing else.
