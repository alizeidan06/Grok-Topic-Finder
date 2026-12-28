# Bucket 8 — Viral IG Story Breakdown

Bucket 8 finds the **#1 most-viewed unused** Roblox "In this world / In this town" Instagram Reel posted in the last **48 hours** with at least **300,000 views**, watches the actual video, and delivers one clean, story-only breakdown of it: strictly what you need to know to complete the story.

It is a **breakdown bucket**, not a concept bucket. It does not invent a new topic, and it does not write a script.

This file is self-contained. Follow the four stages in order.

Files in `buckets/viral-ig/`:

| File | Purpose |
| --- | --- |
| `seed_accounts.json` | Living list of Instagram accounts that post Roblox "In this world" story Reels (starts with 6 verified accounts). |
| `used_reels.json` | No-repeat log of every Reel already delivered, keyed by Instagram shortcode. |
| `queue.json` | 6-hour smart pre-scan cache of qualifying unused Reels, ranked by views. |
| `manage_reels.py` | State tool for the three files above (atomic writes, file locking). |
| `fetch_reel.sh` | Downloads a Reel and compresses it to 480p if it is over 40 MB. |

All commands below are run from the repository root.

---

## Stage 1: Check the 6-hour smart cache

```bash
python3 buckets/viral-ig/manage_reels.py cache-next
```

- `{"hit": true, "item": {...}}` → use `item` as the winner and **skip Stage 2** (go straight to Stage 3). The cache only ever holds Reels that passed the full qualification gate in a scan from the last 6 hours, and `cache-next` already skips any Reel recorded since that scan.
- `{"hit": false, "reason": "stale"}` (no scan yet, or the last scan is older than 6 hours) or `{"hit": false, "reason": "empty"}` (every cached Reel has been used) → run Stage 2.

Optional: `python3 buckets/viral-ig/manage_reels.py status` shows seed count, used count and cache freshness.

---

## Stage 2: Live Instagram discovery (only on a cache miss)

Use a signed-in browser session on Instagram (for agents with a desktop/browser tool, a browser subagent). Instagram hides exact post times and full Reel grids from logged-out requests, so this stage needs the browser.

### 2.1 Compute the cutoff and load state

```bash
python3 -c "import datetime as d; n=d.datetime.now(d.timezone.utc); print('now', n.strftime('%Y-%m-%dT%H:%M:%SZ'), 'cutoff', (n-d.timedelta(hours=48)).strftime('%Y-%m-%dT%H:%M:%SZ'))"
python3 buckets/viral-ig/manage_reels.py list-seeds
cat buckets/viral-ig/used_reels.json
```

`T_cutoff = now_utc - 48h`. Keep both timestamps.

### 2.2 Scan every seed account

For each account in `seed_accounts.json`, open its `reels_url` (for example `https://www.instagram.com/robloxxerrrr/reels/`) and read the Reels grid:

1. Note each tile's view count. Only tiles with **>= 300,000 views** are candidates. Ignore pinned older Reels unless they also clear the view gate and the time gate.
2. Open each candidate Reel and check all four gates:
   - **Time:** read the exact publish time from the page's `<time datetime="...">` attribute (ISO-8601, UTC). The Reel qualifies only if that datetime is **>= T_cutoff**. **Never trust relative labels** such as "2d ago", "1 day ago" or "23h", which round and mislead near the cutoff.
   - **Views:** the view/play count is >= 300,000.
   - **Format:** it is a true Roblox "In this world" / "In this town" narrative story (blocky Roblox-style characters telling a short story that opens with a world rule). Reject gameplay clips, memes, edits, tutorials and non-Roblox animations.
   - **Unused:** the shortcode is not in `used_reels.json`. Check with:
     ```bash
     python3 buckets/viral-ig/manage_reels.py is-used <REEL_URL>
     ```
3. For each qualifying Reel record: `url`, `shortcode`, `handle`, `views` (integer), `published_utc` (the exact `datetime`), and `title` if known.

### 2.3 Rank, cache and pick

Write all qualifying unused Reels to a JSON file (a list, or `{"cutoff_utc": "<T_cutoff>", "items": [...]}`), for example `/tmp/viral-ig-scan.json`, then store them:

```bash
python3 buckets/viral-ig/manage_reels.py cache-set --file /tmp/viral-ig-scan.json --cutoff-utc <T_cutoff>
python3 buckets/viral-ig/manage_reels.py cache-next
```

`cache-set` drops anything already used, removes duplicates and sorts by views descending. `cache-next` returns the #1 item: that is the winner.

### 2.4 Fallback ladder (only if 0 unused Reels qualify on the seed accounts)

Apply in this strict order and stop at the first step that finds at least one qualifying unused Reel:

1. **Discover new accounts.** Search Instagram for `"in this world" roblox` and `"in this town" roblox`. For every new account whose Reels pass the same four gates (48h, >= 300K, true story format, unused), add it to the seed list so future runs check it:
   ```bash
   python3 buckets/viral-ig/manage_reels.py add-seed @<handle>
   ```
   Source note: `Fallback: found via Instagram search (new account added to seeds)`.
2. **Relax to 72 hours.** Keep >= 300,000 views, but set `T_cutoff = now_utc - 72h`. Source note: `Fallback: no unused Reel from the last 48h reached 300K views; used a Reel from the last 72h.`
3. **Relax the view gate.** Back to `<= 48h`, but accept **>= 150,000 views**. Source note: `Fallback: no unused Reel from the last 48h reached 300K views; used a 150K+ Reel from the last 48h.`

Cache fallback results with `cache-set` too, adding `"fallback": "<note>"` to each item so a later cache hit still carries the note. If a fallback was used, mention it in one short line above the breakdown. If even step 3 finds nothing, say so plainly instead of delivering an unqualified Reel.

---

## Stage 3: Download, watch and extract (story only)

### 3.1 Download

```bash
buckets/viral-ig/fetch_reel.sh <WINNER_URL>
```

It prints JSON: `{"final_path": "...", "size_bytes": N, "compressed": true|false, "out_dir": "..."}`. Files over 40 MB are compressed to 480p automatically so video analysis does not fail on upload size.

### 3.2 Watch the video

Send `final_path` to the video-analysis tool (`watchVideo`) with the locked prompt below. Always watch the actual video; never reconstruct the story from the caption, the title or memory.

**Locked Story-Only Extraction Prompt:**

```text
Watch this Roblox "In this world" story video in full, including the narration, dialogue and on-screen captions.
Report ONLY the story details needed to complete the story.

Clarity rules:
- One idea per sentence. Max 12-15 words per sentence.
- No dense paragraphs or run-on sentences. Tell the story as short, numbered steps, like texting a friend what happened in a movie.
- Plain-English / No Unexplained Jargon: Always translate any niche terms, slang, or domain jargon from the video (for example, orchestra terms like "first chair" / "no chair" -> "#1 ranked musician" / "no rank at all") into dead-simple plain English on first mention.
- Zero missing causal links: explicitly state WHY each rule or trick works, so someone who never saw the video gets 100% of the story on one read.
- Never invent details that are not in the video.

Return these 4 sections:
1. The Full Story (Step by Step): numbered chronological steps, from the opening rule to the final payoff. One idea per step.
2. Exact Rules & Mechanics:
   - Mechanic / Rule: short plain-English explanation.
   - Villain's / Conflict's trick: the exact cause-and-effect link (why it works).
   - How the hero wins: the exact cause-and-effect link (why it works).
3. Characters: each character and their role, in one short plain-English line.
4. Key Beats:
   - Planted details: small lines or moments early on that matter later.
   - False defeat: the moment the hero seems to have lost (one short sentence).
   - Final line: quote it exactly, and translate any jargon in brackets.

Do NOT include: timestamps or time ranges, word counts, video length, script-writing instructions or advice on how to write or rewrite it, Roblox 3D visual, camera, animation, editing, music or production notes.
```

If the analysis fails or returns an incomplete story, retry once on the same `final_path`. If it still fails, say so rather than guessing.

### 3.3 Record and clean up

After the breakdown is ready, log the winner so it is never delivered again (this also removes it from the cache):

```bash
python3 buckets/viral-ig/manage_reels.py record --url <WINNER_URL> --handle <HANDLE> --views <VIEWS> --published-utc <PUBLISHED_UTC> [--title "<TITLE>"] [--fallback "<FALLBACK NOTE>"]
rm -rf <OUT_DIR>
```

`record` is idempotent by shortcode, so running it twice does not create a duplicate.

---

## Stage 4: Locked output contract (what to send)

Deliver **ONE** clean, story-only breakdown message with exactly these **4 sections**, in this order:

```markdown
**1. The Full Story (Step by Step)**
1. Short one-idea sentence (max 12–15 words).
2. Next beat...
(Numbered chronological steps from opening rule to final payoff.)

**2. Exact Rules & Mechanics**
- **Mechanic / Rule:** Short plain-English explanation.
- **Villain's / Conflict's trick:** Exact cause-and-effect link.
- **How the hero wins:** Exact cause-and-effect link.

**3. Characters**
- **Name:** Short plain-English role.

**4. Key Beats**
- **Planted details:** Short plain-English list.
- **False defeat:** One short sentence.
- **Final line:** Exact quote (translate any jargon in brackets if needed).
```

### Strict clarity & sentence rules

- **One idea per sentence. Max 12–15 words per sentence.**
- **No dense paragraphs or run-on sentences.** Tell the story as short, numbered steps, like texting a friend what happened in a movie.
- **Plain-English / No Unexplained Jargon:** Always translate any niche terms, slang, or domain jargon from the video (for example, orchestra terms like "first chair" / "no chair" → "#1 ranked musician" / "no rank at all") into dead-simple plain English on first mention.
- **Zero missing causal links:** Explicitly state *why* each rule or trick works, so someone who never saw the video gets 100% of the story on one read.
- **100% story-only and accurate:** Never invent details that are not in the video.

### Strict negative constraints for the delivered message

- NO Source section.
- NO Why It Went Viral section.
- NO script-writing instructions or rewrite advice.
- NO word counts.
- NO timestamps or time ranges.
- NO Roblox 3D visual, animation, camera, editing or production directions.

### Clarity check before sending

Read the breakdown as someone who never saw the video. If any sentence holds more than one idea, runs past about 15 words, uses an untranslated term, or skips a *why*, rewrite it shorter and clearer.

Stop after section 4.

---

## Gold-standard reference example: "The Singer"

This is the approved short-sentence rewrite. Match this level of clarity.

**1. The Full Story (Step by Step)**
1. In this town, whatever you sing turns into a real object. Sing a hammer, and a hammer appears in your hand.
2. Musicians are ranked from best to worst. The #1 musician gets a mansion. The worst musician plays a tiny triangle.
3. The narrator has no rank at all. Their job is just playing background piano behind every singer.
4. Because of that job, the narrator knows every singer's song by heart. They know their sister Tess's song best, because Tess is #1 and sings in her sleep through their thin wall.
5. A tiny, cute girl named Mimi shows up with a secret trick. If she beats you in a music duel and gets you to hum her catchy song, she steals your voice forever.
6. Mimi steals the baker's voice, the milkman's voice, the choir's voices, and finally Tess's voice. Every stolen voice makes her stronger, until she summons a giant kitten.
7. The narrator is the last musician left. They try to fight Mimi on the piano, but her catchy song tricks their own hand into playing along.
8. Their own music turns against them and pins them under the piano.
9. Trapped there, the narrator listens closely. Inside Mimi's singing, they can still hear all the stolen townspeople trapped inside.
10. So the narrator stops fighting and just plays each person's piano intro.
11. Singers always come in on cue when they hear their intro. One by one, every trapped voice starts singing on reflex and flies back out of Mimi.
12. Finally, the narrator plays Tess's song. Tess and the whole town sing together behind the piano, summoning a giant golden bird that beats Mimi's kitten.
13. Mimi loses every stolen voice and gets stuck playing the triangle. The town offers the narrator the #1 rank, and they say no—somebody has to play behind everyone else.

**2. Exact Rules & Mechanics**
- **Music makes objects real:** Whatever you sing or play physically appears.
- **Mimi's trick:** Her song is super catchy. The second you hum her tune instead of yours, your voice transfers into her.
- **How the narrator wins:** Singers react automatically to their piano intro. Playing each victim's intro pulls their trapped voice right out of Mimi.

**3. Characters**
- **Narrator:** Unranked background piano player who knows every song in town.
- **Tess:** Narrator's sister and the #1 ranked singer.
- **Mimi:** Cute villain who steals voices using a catchy song.

**4. Key Beats**
- **Planted details:** Narrator knows every intro; singers always follow the piano; Tess sings through the thin wall.
- **False defeat:** Narrator's own hand plays Mimi's tune and traps them under the piano.
- **Final line:** *"They offered me first chair [the #1 rank]. I said no. Somebody has to play behind them."*
