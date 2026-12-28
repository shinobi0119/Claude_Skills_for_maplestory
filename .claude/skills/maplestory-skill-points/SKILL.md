---
name: maplestory-skill-points
description: Use when a MapleStory Classic World player asks how to spend SP or skill points, which skill to max first, what skill build or skill order to follow, whether their skill build is right, or what to put points in after a job advancement.
---

# MapleStory Classic Skill Points

Build the plan over three replies: **ask → must-have skills plus preference questions → full sequence.** The full sequence comes only after the player has answered the preference questions, because the last points depend on what they want.

For AP (STR, DEX, INT, LUK), use `maplestory-stats`.

## 1. First reply: ask

Ask for whatever is missing in one message, then wait:

- Class and job, and the next job they plan to take (Fighter, Page, Cleric, Assassin...)
- Level
- Current level of each skill, and unspent SP
- Main goal: most damage, save mesos on potions, fast leveling, survival, party play, or bossing

If they have spent nothing yet, or don't know their next job, carry on with that as a stated assumption.

## 2. Look it up

Use both sources, for this player's class and job:

| Source | Use it for | Where |
|---|---|---|
| henesys.gg | Skill order by level, maximum levels, prerequisites | `https://henesys.gg/guides/classes/<page>` |
| r/MSClassicWorld | What players recommend for each goal, and where they disagree | `https://www.reddit.com/r/MSClassicWorld/search/?q=<class>+skill+build&restrict_sr=1&sort=new` |

Known henesys.gg pages:

- First job, levels 1-30: `warrior`, `magician`, `bowman`, `thief`
- After level 30: `hero` (Fighter), `paladin` (Page), `dark-knight` (Spearman), `fire-poison`, `ice-lightning`, `bishop` (Cleric), `ranger` (Hunter), `marksman` (Crossbowman), `shadower` (Bandit)
- Any other job (Assassin included): web search `henesys.gg <job> guide`
- One skill's details: `https://henesys.gg/skills/<class>/<skill-name>`, for example `https://henesys.gg/skills/warrior/rage`

Both sites block many AI tools. For each one, try in order and stop at the first that works:

1. Open the page, with a browser tool or Reddit connector if the player has given you one.
2. Web search limited to that site. This often works for henesys.gg and rarely for Reddit. Search summaries can skip steps, so search again for any missing level range.
3. Ask the player to open the link and paste the text. Fill in the link for them.

Don't try to get around a block. If only one source worked, use it and say plainly which one you couldn't read. If neither did, say so and stop there: don't give a build from memory, since other versions of the game have different skills and numbers.

Reddit posts are opinions. Prefer recent ones and several players agreeing.

## 3. Second reply: must-have skills, then questions

A skill is **must-have** if the sources take it to the same level whatever the player's goal, or if a must-have skill requires it. Everything else is **optional**.

```
**Get these whatever your goal:**
- <Skill> to <level>: <why every build needs it>

**Your choice decides the rest.** You have about <N> SP left for <optional skills>.
1. <Question about a real trade-off, for example: Do you want Slash Blast for groups of monsters, or HP recovery to spend less on potions?>
2. <...>

Sources: <links>
```

Ask one to three questions, each about optional skills that compete for the same SP. If the player named a goal earlier, say which option fits it and ask them to confirm. Then wait.

If they have unspent SP now, tell them which must-have skill it can safely go into while they decide.

## 4. Third reply: the sequence

Start from the player's current level and skills, not from level 1. Finish at the next job advancement unless they ask for more.

```
**<Job> skill order, level <now> to <end>, for <goal>**

| Level | Put SP into | Skill level after |
|---|---|---|
| <from>-<to> | <Skill> +<points> | <before> → <after> |

Right now: put your <N> unspent SP into <Skill>.
Left out: <skill> (<why it doesn't fit the goal>)

Sources: <links, with dates for Reddit threads>
```

Check before sending:

- **SP adds up.** Points in the table = unspent SP + SP earned over those levels. Take the SP per level from the source.
- **Limits hold.** No skill goes over its maximum, and each prerequisite comes before the skill that needs it.
- **Job tiers.** Check in the source whether SP from one job can be spent on an earlier job's skills. If it can't, finish the earlier job's plan before advancing.
- **Points already spent stay spent.** If their build differs from the sources, plan the best route from where it is. Mention an SP reset only if the difference is large, and look up its current cost.
- **Sources disagree?** Name both options and say which one fits this player's goal.
