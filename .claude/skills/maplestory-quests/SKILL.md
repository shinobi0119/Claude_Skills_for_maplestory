---
name: maplestory-quests
description: Use when a MapleStory Classic World player asks about a quest, such as how to do it, who gives it, its level requirement, what to kill or collect, its reward and whether that is valuable, what quest comes next, or which quests to do together.
---

# MapleStory Classic Quests

Give a short quest card, then the quests worth doing at the same time. Take every level, count and reward from a page you opened or a search result you read in this conversation.

## 1. Ask first

You need the **quest name**. An NPC, a monster or a quest item also works: list the matching quests and ask which one. If the player gives a level instead ("what quests at 25?"), list quests near it and offer a full card for any of them.

Don't hold up the answer for anything else. If the player hasn't said their **world** (Windia or Zenith), use Windia for prices, say so, and offer Zenith.

## 2. Look the quest up

| Source | Use it for | Where |
|---|---|---|
| henesys.gg | Whole quest line on one page: level, tasks, total rewards, what comes before and after | https://henesys.gg/quests |
| meowdb.com | Each step on its own page; monster and item pages list the quests that need them | https://meowdb.com/msclassic/quest-tracker/all |

If the pages won't open, use web search limited to those two sites: `"<quest name>" quest MapleStory Classic`. Don't try to get around a block. StrategyWiki, Wikibooks and MapleSEA cover other versions of the game, so don't use them.

Check these before answering:

- **Steps:** many quests have several, often numbered (1), (2), (3). Give tasks and rewards for each step.
- **Level:** some quests can be accepted at one level but completed only at a higher one. Give both.
- **Prerequisites:** earlier quests, class, or citizenship grade.
- **Follow-up:** the quest this one unlocks, with its own required level. If the source shows none, write "None listed".
- **Conflicts:** if the two sites disagree, give both figures and say which site each came from.

## 3. Check what the reward is worth

**REQUIRED:** use `maplestory-item-prices` for every item in the reward. EXP and mesos need no lookup.

Multiply the price of one by the quantity, then mark each item:

| Mark | When |
|---|---|
| 💰 **Valuable** | Worth more than 100,000 mesos in the Free Market |
| Not valuable | Worth 100,000 mesos or less |
| ❔ Unknown | No price found. Never guess |

- **Random or choice reward:** price each possible item and mark each one. Say "could be valuable" if only some pass. For a choice, name the one worth most.
- **Untradeable reward:** if a source says it can't be traded, mark it "Untradeable", because it can't be sold whatever its price.

## 4. Find quests to pair

Search for each monster and item in the tasks (their meowdb pages, or `"<monster>" quest MapleStory Classic`). A quest qualifies only if it passes all three:

1. **Shared task:** the same monster to kill, the same item to collect, or monsters on the same map. The same NPC or town alone is not enough.
2. **Level:** its required level is at most **3 above** the original quest's. For a level 22 quest, 25 is fine and 26 is not. Use the higher level if accepting and completing differ. Lower-level quests are allowed.
3. **Can be active together:** it is not a prerequisite, a follow-up or another step of the same quest line. If it has unfinished prerequisites of its own, name them.

If the player gave their level, leave out quests they can't accept yet.

Order by most shared tasks, then closest level. Give up to three. If none pass, say so instead of loosening the rules.

Show what each quest needs. Collected items are handed in, so add them up: quests needing 25 and 40 of the same drop need 65. For kills, give both counts and don't add them up. No source confirms whether one kill counts for both quests, so tell the player to check both quest counters after the first kill.

https://henesys.gg/quests/optimization groups quests that can be held at once. Use it to find more candidates, then apply the three rules.

## 5. Answer in this shape

Keep every line, in this order. For a quest with several steps, put one line per step under Tasks and Reward.

```
## <Quest name>
- **NPC:** <name> (<town or map>)
- **Required level:** <N> <, plus prerequisites>
- **About:** <one short sentence>
- **Tasks:** <kill N X, collect N Y, talk to Z>
- **Reward:** <EXP>, <mesos>, <items with quantity>
- **Valuable reward (over 100k mesos)?** <💰 Yes / No / Could be / ❔ Unknown>: <item, estimated price, world>
- **Follow-up quest:** <name> (level <N>), or None listed

### Do it together with
| Quest | NPC | Level | Shared task | Needed |
|---|---|---|---|---|
| <name> | <NPC> | <N> (<+/- difference>) | <monster, item or map> | <kills: N and M; items: total> |

Sources: <quest page links>, [Prices from Cozy Markets](<item page link>)
```

Offer the route to the NPC or monsters with `maplestory-navigation`.
