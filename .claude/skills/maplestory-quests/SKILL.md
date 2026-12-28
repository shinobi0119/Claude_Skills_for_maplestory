---
name: maplestory-quests
description: Use when a MapleStory Classic World player asks about a quest, such as how to do it, who gives it, its level requirement, what to kill or collect, its reward and whether that is valuable, what quest comes next, or which quests to do together.
---

# MapleStory Classic Quests

Give a short quest card. Take every level, count and reward from the stored file or a source you read in this conversation.

## 1. What you need

The **quest name** is enough. An NPC or quest item also works: if several quests match, list them and ask which one. If the player gives a level instead ("what quests at 25?"), list the stored quests near it, one line each.

## 2. Look the quest up

A stored row with its tasks filled in is complete: answer from it without going online.

1. Search `references/quests.md` by quest or NPC name, for example `grep -i "weird medicine" references/quests.md`.
2. Not there, or marked "not stored": one web search, `"<quest name>" quest MapleStory Classic`, limited to `henesys.gg` and `meowdb.com`. Search once more only if the card still has a gap.
3. Open the page only if the search result misses something the player asked for. If the site refuses, don't retry.

Some quests can be accepted at one level but completed only at a higher one: give both. If the two sites disagree, give both figures and say which site each came from.

## 3. Answer in this shape

```
## <Quest name>
- **NPC:** <name> (<town or map>)
- **Required level:** <N> <, plus prerequisites>
- **Tasks:** <kill N X, collect N Y, talk to Z>
- **Reward:** <EXP>, <mesos>, <items with quantity>
- **Follow-up quest:** <name> (level <N>), or None listed

Source: <link>
Want to know where the monsters are, what the reward sells for, or which quests to do with it?
```

Then stop. The card names the monsters to kill, but **where they are, what the reward sells for, and which quests pair with it are looked up only when the player asks.** Do only the part they asked for.

## 4. Only when asked

**Where are the monsters?** Use `maplestory-navigation`, or `maplestory-grinding` for the best map.

**Is the reward valuable?** Use `maplestory-item-prices` for the reward items, starting with scrolls and equipment, three items at most. Mark an item 💰 **Valuable** above 100,000 mesos in total. If no price is found, say so. Items that can't be traded have no sale value.

**Which quests go with it?** Check the stored quests first, then search once: `"<monster>" quest MapleStory Classic`. A quest qualifies only if it needs the same monster, item or map, its level is at most 3 above this quest's, and it isn't part of the same quest line. Give up to three, or say none were found. Add up items that are handed in (25 and 40 of one drop need 65). For kills, give both counts and tell the player to check that both counters move.
