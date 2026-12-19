# Methodology: why Grok Topic Finder works the way it does

A short summary of the research behind the Roblox Topic Finder skill in this repo. It draws on several rounds of creator feedback on generated ideas, 45 transcripts of 2M+ view Roblox "In this town" videos, and an analysis of 19 viral Roblox Reels (7M–25M views, see [`data/viral-20-analysis.md`](../data/viral-20-analysis.md)).

## 1. Why the workflow focuses on the opening concept

The strongest finding was structural: **the opening premise drives views far more than the section order of the story.**

- In the 45 hit transcripts, the same creator using the same section structure got 2 to 8 times different views across videos; the premise was what changed.
- In feedback rounds, ideas were repeatedly praised or rejected on the strength of the opening concept itself, separate from anything that followed.

An earlier system that picked the topic and the plot together locked every idea into the same plot frame, and a full round of 10 ideas from it got zero approvals. So Grok Topic Finder does one job well:

- **Roblox Topic Finder:** finds **one** striking opening concept and delivers it as a Concept Card. No villain, twist, or plot is locked in, so the opening stays free to go in any direction.

## 2. Why the old "mild ban + friendly mayor" frame fails

The old template was: a mild ban or custom on a harmless act + a kind official with a soft catchphrase + a needy sick relative + the catchphrase repeated + a twist that reveals a giant hidden view.

- It got **0 approvals in 12 tries** across feedback rounds ("horrible, everything about it").
- **0 of the 19 viral Reels** use it.
- Viral openings instead state a huge, visual premise as plain fact in the first sentence, and the premise itself is the spectacle.

So the Topic Finder bans that frame outright. Rules that used to be mandatory topic requirements (a trusted villain, a famous low-status job, a catchphrase that comes true, a needy relative, "every piece connects") are **no longer requirements** for a topic. Coherence is treated as a minimum bar: it makes a story tidy, but it does not make an idea wanted.

## 3. What makes an opening concept pull

These are working principles, not proven laws, and they are encoded as checks in the Topic Finder:

- **Concept pull:** line 1 alone makes you picture it and ask "what happens?" or "which would I be?", through one of four hook shapes: an impossible mechanic, a deadly or costly rule stated as fact, "everyone does X, except me", or a sharp relatable contrast. A ban on a harmless act fails.
- **The catch:** viral openings usually state the price or danger right after the premise ("cutting onions doesn't work... your eyes close forever"), so the Concept Card carries a one-line catch when the opening has one.
- **Everyday consequences:** almost every viral reel spends its early stretch on 3–6 concrete, often funny or eerie consequences of the premise ("every rich person here is blind", "our swimming pool drives down the highway"). If a concept can't produce vivid, instantly visual everyday consequences, it doesn't have legs.
- **Personal trigger (preferred):** rules set off by something everyone feels or does (being scared, crying, lying, wishing, waving, being left out) tend to hit harder. The creator's own example: "whenever you're scared to do something, your shadow becomes alive and does it for you."
- **Vehicle fit:** the mechanic must be able to carry the big moment inside its own world. A weak prop (a cardboard dog saving a drowning kid) fails where superpowers, shadows or time would work.
- **Scale:** viral premises are huge ("the rules aren't crazy enough" was a real rejection): a snail chases a whole city, houses reach space, five million straws.
- **Simple and visual:** one sentence a 10-year-old gets, easy to picture in Roblox, family-friendly. Every idea the creator called confusing or "doesn't make sense" was rejected.
- **Sayings:** never take a saying literally unless it becomes a huge impossible mechanic (like "nobody may touch grass", where touching grass physically traps or transforms you).
