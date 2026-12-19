# Roblox Shorts Topic Workflow

Choose one source-backed Roblox Shorts topic with a rule viewers can grasp in one sentence and a story that follows from that rule.

## Find a new topic

Open a blank chat with a web-capable agent. Attach only [WORKFLOW.md](WORKFLOW.md) and send this prompt.

> Run the attached Roblox Shorts Topic Workflow from scratch. Use a fresh public-source scan across all 26 routes, and run the independent three-reviewer chatroom if your tools support it. Follow the source progression check and choose one topic. Show me only the topic, why it won, where it came from, and how it progresses. Keep it at the idea level.

Public web access is enough. If the main chat cannot open other chats, choose one of these launch prompts.

### Run the chatroom manually

> Run the attached workflow as the moderator of a manual chatroom. Do the fresh scan, then pause and give me the three labeled first-round packets. I will run each in a separate blank chat and paste the replies back here. After each round, give me the next packets to copy and wait for my replies. Keep the research ledger in your work notes. After the final ballot, give me only the four-part winner brief.

1. Paste each first-round packet into its own blank chat. Return all three replies to the moderator, labeled by role.
2. Paste the shared debate packet into all three reviewer chats. Return the objections together. Send the moderator’s peer-reply assignments back to the reviewer chats, then return their replies. If the moderator requests a cold retest, paste its short test packet into a fourth blank chat and return the result.
3. Send each reviewer the final ballot packet on its own. Return all three private ballots to the moderator for the winner brief.

### Run the workflow in one chat

> Run the attached workflow from scratch in this chat. Do the fresh public-source scan across all 26 routes, use the solo shortlist and progression checks, and select one topic. Give me only the four-part winner brief.

## Reproduce the Grocery Train result

The recorded run fixes the public source observations, candidate wording, and reviewer decisions. It can be replayed offline.

1. Give a blank chat [WORKFLOW.md](WORKFLOW.md), the [source record](replay/SOURCE-RECORD.md), the [review record](replay/REVIEW-RECORD.md), and the [recorded ballots](replay/ballots.json). Hold back the expected brief.
2. Send this prompt.

   > Replay the recorded run. Use the frozen source observations and recorded ballots. Recalculate both rounds, verify the finalist order, then apply the single-topic filter to the recorded progression checks. Return only the winning topic, why it won, the source and adaptation, and two or three story beats. Use the recorded packet as your evidence.

3. Compare the topic, source, and story beats with the [expected brief](replay/EXPECTED-BRIEF.md). For an exact copy of the delivered Markdown, run this optional checker from the extracted folder with Python 3.9 or later.

   ```sh
   python3 replay/verify_replay.py
   ```

   The checker verifies coverage, recomputes the two rankings from the recorded ballots, and prints the saved brief if the fixture passes.

A fresh scan follows the same decision process and delivers the same four-part brief. New sources and fresh editorial votes can produce a different winning topic.
