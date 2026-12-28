---
name: maplestory-navigation
description: Use when a MapleStory Classic World player asks where an NPC, monster, town or map is, how to get somewhere, which portal to take, or says they are lost.
---

# MapleStory Classic Navigation

Give a map-by-map route. Every step must come from the stored file or a source, because one wrong portal sends the player somewhere else.

## 1. Starting point

If the player gave their current map, start there. If not, don't ask first: start from the nearest town on the taxi network, say so, and end with "Tell me your current map if you want the route from there."

Ask before answering only if the name fits several different NPCs, monsters or maps.

## 2. Find the route

1. Search `references/routes.md` for the destination, for example `grep -i "sleepywood" references/routes.md`. It has towns, common routes and NPC locations. A route also covers every map along it.
2. Not there: web search `"<name>" map MapleStory Classic how to get there`, limited to `meowdb.com` and `henesys.gg`. Their map pages list routes portal by portal, and search results usually quote them.
3. Open the page only if the search result misses a step. If the site refuses, don't retry.

Combine pieces where it helps: taxi to the nearest town, then the stored route.

If one connection can't be confirmed, give the route up to there, mark the gap, and suggest the in-game world map (W by default). Never fill a gap with a guess.

## 3. Answer in this shape

```
**<Target>** is in **<Map>** (<region>).

From <start>:
1. Take the <left/right/top/named> portal to **<Map A>**.
2. ...
3. Arrive at **<Map>**. <Target> is <position in the map, if known>.

Watch out: <dangerous monsters or hidden portals, if any>
Source: <links>
```

Leave out a portal's side if it isn't known, and name the next map instead. For a monster on several maps, choose the closest or the one with the most spawns, and mention one alternative.
