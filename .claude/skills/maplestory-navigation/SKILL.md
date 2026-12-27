---
name: maplestory-navigation
description: Use when a MapleStory Classic World player asks where an NPC, monster, town or map is, how to get somewhere, which portal to take, or says they are lost.
---

# MapleStory Classic Navigation

Give a map-by-map route from where the player is. Every step must come from a source, because one wrong portal sends the player somewhere else.

## 1. Ask first

You need the **destination** and the **player's current map**. If the current map is missing, ask and wait:

> Which map or town are you in right now? (The name is at the top of your minimap.)

Also ask which one they mean if the name fits several NPCs, monsters or maps.

## 2. Find the destination

Use a Classic World database, and search by the exact name:

- https://meowdb.com/msclassic/maps/all (all maps by region; also has monster and NPC databases)
- https://mapleclassic.wiki
- Web search: `MapleStory Classic World "<name>" map location`

An NPC usually has one map. A monster often has several: choose the one that is closest or has the most spawns, and mention one alternative.

## 3. Build the route

1. Open the destination's map page and note its connected maps and portals.
2. Work back map by map until you reach the player's map, or a town they can travel to.
3. Between towns, check the transport options (taxi, ship, warp NPC) and their cost or level limits.
4. Check that each pair of neighbouring maps is connected in the source.

If one connection can't be confirmed, give the route up to there, mark the gap, and suggest the in-game world map (W by default). Never fill a gap with a guess.

## 4. Answer in this shape

```
**<Target>** is in **<Map>** (<region>).

From <current map>:
1. Take the <left/right/top/named> portal to **<Map A>**.
2. In **<Map A>**, <what to do> to reach **<Map B>**.
3. Arrive at **<Map>**. <Target> is <position in the map, if the source says>.

Watch out: <dangerous monsters or level limits on the way, if any>
Source: <links>
```

Leave out a portal's side if the source doesn't give it, and name the next map instead.
