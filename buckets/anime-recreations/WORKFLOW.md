# Bucket 6 — Anime Recreations: Workflow

## Goal

Start from an **actual, real anime** and recreate its iconic Episode-1 premise or single-mechanic hook as a 1–2 minute Roblox **"In this town / In this world"** short video (TikTok, YouTube Shorts, Instagram Reels). The result is **idea level only**: one ultra-short topic (the source anime, the Direct or Disguised tag, one Roblox opening line, and at most 1–2 short sentences of extra detail if needed). No script, no locked plot.

### How Bucket 6 differs from Bucket 1

| | Bucket 1 — Anime world-concept subcategories | Bucket 6 — Anime Recreations |
| --- | --- | --- |
| Starts from | An abstract world-concept code (for example `6g`: scarcity of something basic) | A specific, real anime (for example *Death Note*) |
| Uses from anime | Only the general kind of world idea | The anime's own iconic Episode-1 premise or mechanic |
| Creates | A brand-new town rule that is not a copy of any show | A Roblox version of that real anime |
| Output | Concept Card | Ultra-short topic |

In Bucket 1, "not a famous existing story in a new coat" is a core rule. Bucket 6 is the deliberate exception: the point is to recreate a real anime, either recognizably or disguised.

## Adaptation style: mix of both (required)

For each pick, choose whichever style fits that specific anime better. This is an internal selection step; the reason is not printed in the output.

- **Direct Roblox Recreation:** Keeps the iconic visual or setup clearly recognizable, so anime fans flood the comments naming the show, while still making 100% sense to a 10-year-old who has never watched it. Best when the anime has an instantly recognizable image (a black notebook, giant walls, a yellow octopus teacher, a spirit bathhouse).
- **Disguised Roblox-ified:** Keeps the exact real anime hook or mechanic, stripped of anime names and lore and reskinned into an everyday Roblox town or school setting, so it plays like a native Roblox story. Best when the hook is a situation or rule rather than an iconic look, or when the original setting is too adult or too tied to anime lore.

Each entry in [anime-bank.md](anime-bank.md) carries a suggested tag (`[Direct]`, `[Disguised]`, or `[Either]`). The tag is a hint, not a rule: make the final choice for the specific anime internally.

## Source pool (curated + live)

- **Primary bank:** [buckets/anime-recreations/anime-bank.md](anime-bank.md), 56 real anime in 8 mechanic categories (7 each). It is drawn automatically by `python3 scripts/draw_bucket.py --anime-recreation`, which prints 3 random anime from 3 different categories, so runs don't keep landing on the same 5 mainstream shows.
- **Optional live scan:** When web access is available, also check the current trending and top-rated anime on public charts ([AniList](https://anilist.co/search/anime/trending) or [MyAnimeList](https://myanimelist.net/topanime.php)) for fresh Episode-1 hooks. A live pick is allowed as a fourth candidate, but it must pass the same filter below.

## The 1-Minute Roblox Filter (hard gates)

A candidate must pass **every** gate:

1. **Zero lore dump:** a 10-year-old who has never seen the anime gets the hook in 10 seconds.
2. **Single iconic Episode-1 mechanic:** reject slow training arcs, sprawling power systems, and lore-heavy politics.
3. **Family-friendly, non-graphic Roblox translation:** adapt dark violence or gore into tense, eerie, or funny blocky Roblox equivalents (vanishing, freezing, turning to stone, getting eliminated) without losing the stakes.
4. **Visual clarity:** the hook is easy to read in blocky 3D Roblox at a glance.
5. **Freshness:** never repeat the same anime or the same mechanic category back-to-back with recent Bucket 6 picks.

## Workflow steps

1. **Draw candidates:** run `python3 scripts/draw_bucket.py --anime-recreation` (or use the 3 anime it printed when Bucket 6 came up in a random draw). Optionally add one live trending pick.
2. **Filter:** apply the 1-Minute Roblox Filter to every candidate and drop any that fail a gate.
3. **Pick ONE winner:** the candidate with the strongest instant hook and the clearest Roblox visuals.
4. **Choose the style (internal):** Direct Roblox Recreation or Disguised Roblox-ified, whichever fits this anime best. Only the Direct or Disguised tag appears in the output.
5. **Deliver ONE ultra-short topic** in the format below: the anime title with its Direct or Disguised tag, the one-sentence Roblox opening line, and at most 1–2 short sentences of extra detail only if needed. No multi-bullet card, no scene list, no style explanation. Then stop.

## Output format (ultra-short topic — one winner)

```markdown
**<Anime Title> (Direct | Disguised):** "In this town / In this world, ..."

1–2 short sentences of extra detail only if needed. Nothing else.
```

No multi-bullet card, no scene list, no style explanation, no wall of text.

## Example (illustrative only)

**The Promised Neverland (Direct):** "In this town, every kid at the Sunny Home orphanage gets adopted on their 12th birthday—but nobody has ever come back to visit."

Two kids sneak past the locked gate and find the empty suitcases of every "adopted" kid piled up outside.
