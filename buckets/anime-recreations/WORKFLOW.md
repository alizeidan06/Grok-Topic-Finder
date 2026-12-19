# Bucket 6 — Anime Recreations: Workflow

## Goal

Start from an **actual, real anime** and recreate its iconic Episode-1 premise or single-mechanic hook as a 1–2 minute Roblox **"In this town / In this world"** short video (TikTok, YouTube Shorts, Instagram Reels). The result is **idea level only**: one Anime Recreation Card. No script, no locked plot.

### How Bucket 6 differs from Bucket 1

| | Bucket 1 — Anime world-concept subcategories | Bucket 6 — Anime Recreations |
| --- | --- | --- |
| Starts from | An abstract world-concept code (for example `6g`: scarcity of something basic) | A specific, real anime (for example *Death Note*) |
| Uses from anime | Only the general kind of world idea | The anime's own iconic Episode-1 premise or mechanic |
| Creates | A brand-new town rule that is not a copy of any show | A Roblox version of that real anime |
| Output | Concept Card | Anime Recreation Card |

In Bucket 1, "not a famous existing story in a new coat" is a core rule. Bucket 6 is the deliberate exception: the point is to recreate a real anime, either recognizably or disguised.

## Adaptation style: mix of both (required)

For each pick, choose whichever style fits that specific anime better, and state why in 1 line.

- **Direct Roblox Recreation:** Keeps the iconic visual or setup clearly recognizable, so anime fans flood the comments naming the show, while still making 100% sense to a 10-year-old who has never watched it. Best when the anime has an instantly recognizable image (a black notebook, giant walls, a yellow octopus teacher, a spirit bathhouse).
- **Disguised Roblox-ified:** Keeps the exact real anime hook or mechanic, stripped of anime names and lore and reskinned into an everyday Roblox town or school setting, so it plays like a native Roblox story. Best when the hook is a situation or rule rather than an iconic look, or when the original setting is too adult or too tied to anime lore.

Each entry in [anime-bank.md](anime-bank.md) carries a suggested tag (`[Direct]`, `[Disguised]`, or `[Either]`). The tag is a hint, not a rule: make the final choice for the specific anime and explain it.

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
4. **Choose the style:** Direct Roblox Recreation or Disguised Roblox-ified, whichever fits this anime best, with 1 line on why.
5. **Sketch 3–5 blocky 3D Roblox visual moments** that show how the recreation plays on screen.
6. **Deliver ONE Anime Recreation Card** in the format below, then stop.

## Output format (Anime Recreation Card — one winner)

- **Source anime & hook:** Exact anime title + the specific Episode-1 premise or iconic mechanic being recreated
- **Adaptation style:** `Direct Roblox Recreation` or `Disguised Roblox-ified` (plus 1 short line on why it fits this anime best)
- **Roblox opening line:** `"In this town / In this world, ..."` (plain fact, 1–2 crisp sentences, zero anime jargon)
- **The catch / cost:** One line (omit if it is already inside line 1)
- **What stays iconic vs. what gets Roblox-ified:** 2 quick bullets (what fans recognize vs. how it is simplified or made family-friendly for Roblox)
- **How scenes play out in Roblox (3–5 visual moments):** Concrete blocky 3D visual beats
- **Story potential:** One short line on the vibe or hook pull (idea level only, no plot lock-in, no script)

## Example card (illustrative only)

- **Source anime & hook:** *The Promised Neverland*: happy orphans in a perfect orphanage discover the house is a farm that raises children for monsters.
- **Adaptation style:** `Direct Roblox Recreation`. The sunny orphanage, the numbered kids, and the locked gate are instantly recognizable to fans and still read clearly to everyone else.
- **Roblox opening line:** "In this town, every kid at the Sunny Home orphanage gets adopted on their 12th birthday, but nobody has ever come back to visit."
- **The catch / cost:** The kids who sneak past the gate find out where the adopted kids really go.
- **What stays iconic vs. what gets Roblox-ified:**
  - *Stays iconic:* the perfect orphanage, the loving caretaker, the wall and gate nobody is allowed to pass.
  - *Roblox-ified:* the monsters and the "farm" become a mysterious locked gate and kids who vanish at adoption, keeping it tense but non-graphic.
- **How scenes play out in Roblox (3–5 visual moments):**
  - Blocky kids play tag on a sunny lawn while a smiling caretaker rings the dinner bell.
  - A birthday cake appears, and the birthday kid waves goodbye at the front door with a suitcase.
  - Two kids peek over the back wall and see the empty suitcases of every "adopted" kid piled up outside.
  - The caretaker's smile freezes as she notices the gate is open.
- **Story potential:** Warm, cozy comedy that can turn into eerie suspense once the kids learn the truth.
