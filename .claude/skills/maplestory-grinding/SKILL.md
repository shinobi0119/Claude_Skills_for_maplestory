---
name: maplestory-grinding
description: Use when a MapleStory Classic World player asks where to grind, train, level or farm, which map gives the best EXP or mesos, or whether a map suits their class and level.
---

# MapleStory Classic Grinding Maps

## 1. What you need

**Level** is enough to answer. Ask first only if it is missing. If class or solo/party is missing, assume solo, pick a map that suits most classes, and end with one question about class.

## 2. Pick from the stored maps

Read the rows of `references/maps.md` whose range covers the player's level. Pick one best map and one or two alternatives:

- **Class:** use the weakness and undead notes. Clerics can Heal undead. Ranged classes like platforms to shoot from; warriors and bandits like flat maps with close groups.
- **Level:** prefer monsters at or below the player's level, so attacks land and touches are survivable.
- **Solo or party:** leave out party quests for solo players. For a party, prefer many spawn points.
- **Where they are:** if two maps are equal, take the closer one.

Search the web only if no row fits, the player rejects the picks, or they ask for current player opinions or EXP per hour: `MapleStory Classic <class> training level <N>`, limited to `meowdb.com` and `henesys.gg`.

**Reddit (r/MSClassicWorld):** only if the player asks what Reddit says. It blocks most AI tools. Use a Reddit connector if the player has one; otherwise ask them to paste a thread. Never present a guide's advice as Reddit's.

## 3. Answer in this shape

```
**Best for a level <N> <class>: <Map>** (<area>)
- Monsters: <name (level)>, ...
- Why it fits you: <class and level reason>
- Watch out: <crowding, party size, travel>
- Move on at: level <N>

Alternatives: <Map> (<monsters>): <when to choose it>

Sources: <links>
```

Offer the route with `maplestory-navigation`.
