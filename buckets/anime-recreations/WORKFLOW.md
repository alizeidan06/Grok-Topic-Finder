# Bucket 6 — Anime Recreations: Workflow

## Goal

Start from an **actual, real anime** and turn its **world** into an idea for a 1–2 minute Roblox short video (TikTok, YouTube Shorts, Instagram Reels). Understand how that whole world works, the main conflict it creates, and the twists or creative storylines its world-building makes possible. **Never summarize Episode 1.** The result is **idea level only**: one crisp Concept Brief. No script and no locked full plot.

### How Bucket 6 differs from Bucket 1

| | Bucket 1 — Anime world-concept subcategories | Bucket 6 — Anime Recreations |
| --- | --- | --- |
| Starts from | An abstract world-concept code (for example `6g`: scarcity of something basic) | A specific, real anime (for example *Death Note*) |
| Uses from anime | Only the general kind of world idea | The anime's own world concept, rules, main conflict, and twists |
| Creates | A brand-new town rule that is not a copy of any show | A Roblox version of that real anime's world |
| Output | Concept Card | Concept Brief |

In Bucket 1, "not a famous existing story in a new coat" is a core rule. Bucket 6 is the deliberate exception: the point is to recreate a real anime, either recognizably or disguised.

## Adaptation style: mix of both (required)

For each pick, choose whichever style fits that specific anime better. This is an internal selection step; the reason is not printed in the output.

- **Direct Roblox Recreation:** Keeps the iconic visual or setup clearly recognizable, so anime fans flood the comments naming the show, while still making 100% sense to a 10-year-old who has never watched it. Best when the anime has an instantly recognizable image (a black notebook, giant walls, a yellow octopus teacher, a spirit bathhouse).
- **Disguised Roblox-ified:** Keeps the real anime's world concept and rules, stripped of anime names and lore and reskinned into an everyday Roblox town or school setting, so it plays like a native Roblox story. Best when the core idea is a rule rather than an iconic look, or when the original setting is too adult or too tied to anime lore.

Each entry in [anime-bank.md](anime-bank.md) carries a suggested tag (`[Direct]`, `[Disguised]`, or `[Either]`). The tag is a hint, not a rule: make the final choice for the specific anime internally.

## Source pool (curated + live)

- **Primary bank:** [buckets/anime-recreations/anime-bank.md](anime-bank.md), 50 real anime in 6 visible mechanic categories. It is drawn automatically by `python3 scripts/draw_bucket.py --anime-recreation`, which prints 3 random anime from 3 different categories, so runs don't keep landing on the same 5 mainstream shows.
- **Optional live scan:** When web access is available, also check the current trending and top-rated anime on public charts ([AniList](https://anilist.co/search/anime/trending) or [MyAnimeList](https://myanimelist.net/topanime.php)). A live pick is allowed as a fourth candidate, but it must pass the **Mute Test** and every other gate below, exactly like bank entries.

## The 1-Minute Roblox Filter (hard gates)

A candidate must pass **every** gate, in this order:

1. **Mute Test (#1 hard gate):** With the sound **off**, a 10-year-old can see the core rule happen in **1 second** as a physical change (write a name → someone vanishes; a giant kicks through a wall; everyone turns to stone). Automatically reject psychological voting games, debt or gambling stories, romance mind games, showbiz drama, and talk-only mysteries. This applies to **both bank entries and live trending picks**.
2. **Zero lore dump:** a 10-year-old who has never seen the anime gets the core world concept in 10 seconds. If a large anime has many powers, pick its single clearest world concept and leave the rest out.
3. **World depth:** the world itself creates a main conflict and at least one twist or creative story angle beyond the opening episode.
4. **Family-friendly, non-graphic Roblox translation:** adapt dark violence or gore into tense, eerie, or funny blocky Roblox equivalents (vanishing, freezing, turning to stone, getting eliminated) without losing the stakes.
5. **Visual clarity:** the concept is easy to read in blocky 3D Roblox at a glance.
6. **Freshness:** never repeat the same anime or the same mechanic category back-to-back with recent Bucket 6 picks.

## Transform the anime into a world concept

Never retell the first episode or attach `"In this world,"` to an opening plot. For the chosen anime, work through these steps internally:

1. **Understand the whole world.** Identify the core visible rule and how everyone lives under it: who benefits, who suffers, and what the rule costs. Look beyond the first episode to later revelations about how the world really works. If unsure, check a reliable overview of the series. Do not invent facts and present them as part of the anime.
2. **Find the main conflict.** Name the central tension that this world naturally creates and what people stand to lose.
3. **Find the twists and creative storylines.** Identify the best twists, hidden truths, or unusual situations that follow directly from the world-building. These can come from the anime itself or be new angles built on the same rules.
4. **Translate it into Roblox.** Keep the same world logic, choose Direct or Disguised, and explain everything in plain English with no anime jargon. Keep it simple: one core world concept, no pile of extra mechanics.

## Workflow steps

1. **Draw candidates:** run `python3 scripts/draw_bucket.py --anime-recreation` (or use the 3 anime it printed when Bucket 6 came up in a random draw). Optionally add one live trending pick.
2. **Filter:** apply the Mute Test first, then the rest of the 1-Minute Roblox Filter, and drop any candidate that fails a gate. If none pass, draw again.
3. **Pick ONE winner:** the candidate with the clearest visible mechanic and the richest world conflict and twists.
4. **Choose the style (internal):** Direct Roblox Recreation or Disguised Roblox-ified, whichever fits this anime best.
5. **Transform it** with the steps above and **deliver ONE Concept Brief** in the format below. Then stop.

## Output format (Concept Brief — one winner)

The output does **not** need to be an `"In this world, ..."` sentence. Name the cool concepts directly.

```markdown
**<Anime Title> (Direct | Disguised)**
- **World Concept & Rules:** The core visible world-building mechanic (1–2 sentences)
- **Main Conflict:** The central tension/stakes that world naturally creates (1 sentence)
- **Twists / Creative Storylines:** 1–2 standout twists or creative story angles unlocked by the world-building (never an Episode 1 plot recap)
```

Nothing else: no scene list, no style explanation, no process notes.

## Example (illustrative only)

**Attack on Titan (Direct)**
- **World Concept & Rules:** Humans live behind three giant walls to stay safe from man-eating giants, and some humans can transform into giants themselves.
- **Main Conflict:** Humanity must protect the walls while learning what the giants really are, before the walls fall.
- **Twists / Creative Storylines:** The giants outside are transformed humans. Beyond the walls, another civilization sees the people inside as dangerous enemies, which turns the supposed monsters and heroes upside down.
