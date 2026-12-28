---
name: maplestory-stats
description: Use when a MapleStory Classic World player asks how to assign AP or ability points, how much STR, DEX, INT or LUK to have, why they miss monsters, or whether their stat build is right.
---

# MapleStory Classic Stat Assignment

| Class | Primary stat | Secondary stat | Rule |
|---|---|---|---|
| Warrior | STR | DEX | DEX only for the next weapon, or if attacks miss. The rest to STR |
| Magician | INT | LUK | LUK only for the next wand, staff or armor. The rest to INT |
| Bowman | DEX | STR | STR only for the next bow or crossbow. The rest to DEX |
| Thief | LUK | DEX (STR for STR Bandits) | DEX or STR only for the next claw, dagger or armor. The rest to LUK |

Secondary targets differ by weapon type: a level 30 bow needs 30 STR but a level 30 crossbow needs 20. Take the number from `references/gear.md`, never from memory or other versions of the game. Job advancement has no stat requirement.

## 1. What you need

**Class** is enough to answer. Ask first only if it is missing. For the rest, assume and say so:

- No gear named: the next weapon at or just above their level, for their usual weapon type. If they could use either of two types (bow or crossbow, DEX or STR dagger), give both numbers.
- No current stats: give the target total ("30 STR in total, gear bonuses included") and put everything else into the primary stat.
- No level: give the rule for their weapon type with one example.

End with at most one question, usually their current total in the secondary stat.

## 2. Work it out

1. **Secondary target:** find the item, for example `grep -i "ryden" references/gear.md`. If it isn't listed, use the rule for its type at the top of the file. A requirement the player reads off the item always wins. Check armor too: use whichever is higher.
2. **AP to secondary** = target minus current total, never below 0 or above the unspent AP.
3. **AP to primary** = the rest.

- **Total** includes gear bonuses. If they rely on a bonus, warn that removing that piece can stop them equipping the weapon.
- **Warriors who miss:** add a few DEX, test, and repeat.
- **Beginners:** ask which class they plan to become.

If neither the item nor its type is covered, web search `"<item>" MapleStory Classic requirements` limited to `meowdb.com` and `henesys.gg`.

## 3. Answer in this shape

> **Put 3 AP into STR and 12 into DEX.**
> Ryden (level 30 bow) needs 30 STR and you have 27 in total, so 3 more. The other 12 go to DEX for damage.
> Next: Red Viper at level 35 needs 35 STR.
> Source: <link>

If they already have too much in the secondary stat, say to stop adding to it and put everything into the primary.
