---
name: maplestory-classic
description: Use when a player asks anything about global MapleStory Classic World (MSCW, Maple Classic), especially when the question is vague, spans several topics, or leaves out class, level, world or current location.
---

# MapleStory Classic World

## 1. Pick the skill

| Question | Skill | Can't answer without |
|---|---|---|
| Where is this NPC, monster or map? How do I get there? | `maplestory-navigation` | Destination |
| What is this worth? Is this a fair price? Is this seller safe? | `maplestory-item-prices` | Item |
| Where do my AP go? | `maplestory-stats` | Class |
| Which skills do I put SP into, and in what order? | `maplestory-skill-points` | Class |
| Where should I grind or level? | `maplestory-grinding` | Level |
| How do I do this quest? What does it give? | `maplestory-quests` | Quest name, or a level |
| What is live? Level cap, jobs, party quests, job advancement | None: read `references/game-status.md` | - |

For a question that spans several, use the skills in the order the player needs them (for example grinding map, then the route to it).

## 2. Answer first

- If the "can't answer without" detail is there, answer in this reply. State what you assumed for anything else that matters.
- End with at most **one** question, and only if its answer could change your advice.
- If that detail is missing, ask for it in one short line, and stop.

Example: "Where should I train? I'm 32" gets a map for level 32, then "What class are you? Clerics and F/P Wizards do especially well there."

## 3. Where facts come from

1. **The skill's `references/` file.** Search it for the player's row instead of reading all of it. If the row is there, answer from it without going online.
2. **Web search limited to `meowdb.com` and `henesys.gg`**, if the row is missing, marked "not stored", or the file's "Checked" date is more than 60 days old. One or two searches are enough.
3. **Opening a page**, only if the search result lacks the figure. The WebFetch tool can usually open henesys.gg and meowdb.com. Plain requests such as `curl` are refused, and so is cozy.markets. If a site refuses, don't retry it or try to get around the block.

Prices are never stored: always look them up.

## 4. Rules for every answer

- This is **global MapleStory Classic World**. Modern MapleStory, old private servers and other regions have different maps, skills, drops and prices. StrategyWiki, Wikibooks and ayumilove cover those, so don't use them.
- Don't recommend content that `references/game-status.md` lists as not live.
- State facts from a stored file or a source you read in this conversation, and link the source. If you could not check something, say so.
- Lead with the answer. Put sources at the end.

For topics with no skill here (such as drops), search, then cite.
