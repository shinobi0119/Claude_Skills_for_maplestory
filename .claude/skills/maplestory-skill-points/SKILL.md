---
name: maplestory-skill-points
description: Use when a MapleStory Classic World player asks how to spend SP or skill points, which skill to max first, what skill build or skill order to follow, whether their skill build is right, or what to put points in after a job advancement.
---

# MapleStory Classic Skill Points

Give the full plan in the **first** reply. For AP (STR, DEX, INT, LUK), use `maplestory-stats`.

## 1. What you need

**Class or job** is enough to answer. Ask first only if it is missing. For the rest, assume and say so:

- No level or skill levels: start from the job advancement.
- No next job: use the 1st job order. A Thief's order depends on Assassin or Bandit, so say which one it is for.
- No goal: use the stored order.

## 2. Look it up

`references/skills.md` has maximum levels, prerequisites, SP totals, one order per job and the real choices. Read the rows for the player's job, for example `grep -iE "cleric|^\*\*SP" references/skills.md`.

Web search only for what it doesn't cover, limited to `meowdb.com` and `henesys.gg`: `MapleStory Classic <job> SP order <what is missing>`. If that fails too, say so. Don't give a build from memory, since other versions of the game have different skills.

Look at Reddit only if the player asks for Reddit's opinion. It blocks most AI tools, so ask them to paste a thread.

## 3. Answer in this shape

Start from the player's current level and skills. Finish at the next job advancement, or level 70 for a 2nd job.

```
**<Job> skill order, level <now> to <end>**

| Step | Put SP into | Skill level after |
|---|---|---|
| 1 | <Skill> +<points> | <before> → <after> |

Right now: put your <N> unspent SP into <Skill>.
Assumed: <what you assumed>
You could change: <one real choice from the file, and who it suits>

Sources: <links>
```

End with at most one question, about that choice.

Check before sending:

- **SP adds up.** 1 per job advancement plus 3 per level. Points in the table = unspent SP + SP still to be earned, or say how much is left over.
- **Limits hold.** No skill goes over its maximum, and each prerequisite comes first.
- **1st job is finished by level 30.** 2nd job SP can't go into 1st job skills.
- **Points already spent stay spent.** Plan the best route from where the build is.
