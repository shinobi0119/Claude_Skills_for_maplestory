# Claude Code Skills for MapleStory Classic World

Skills that help an AI agent answer questions about global MapleStory Classic World. Each one answers in its first reply, says what it assumed, and asks at most one follow-up question.

| Skill | Answers |
|---|---|
| `maplestory-classic` | Any question: picks the right skill. Also what is live, and job advancement |
| `maplestory-navigation` | Where is this NPC, monster or map, and how do I get there? |
| `maplestory-item-prices` | What is this worth, and is the price fair? |
| `maplestory-stats` | Where should my AP go? |
| `maplestory-skill-points` | Which skills should I put SP into, and in what order? |
| `maplestory-grinding` | Where should I train? |
| `maplestory-quests` | What does this quest need, and what does it give? (Monster locations, reward value and paired quests on request) |

## Stored data

Facts that rarely change are stored in each skill's `references/` folder, so most answers need no web search:

| File | Holds |
|---|---|
| `maplestory-stats/references/gear.md` | Stat requirements of weapons and armor |
| `maplestory-skill-points/references/skills.md` | Maximum levels, prerequisites and skill orders |
| `maplestory-navigation/references/routes.md` | Routes, taxi towns and NPC locations |
| `maplestory-grinding/references/maps.md` | Training maps, level 1 to 70 |
| `maplestory-quests/references/quests.md` | Common quests |
| `maplestory-classic/references/game-status.md` | Level cap, live content, job advancement |

Each file has the date it was checked and its sources. After a game patch, update the rows and the date. Prices are never stored.

## Tests

`tests/cases.json` has player questions with answers and the pages that confirm them, plus questions that check how a skill behaves. Check the stored data with:

```bash
python3 tests/check.py
```

It works offline and does not run Claude. Try the `behaviour` questions by hand.

## Install

The skills load by themselves when you open this repository in Claude Code. To use them everywhere:

```bash
mkdir -p ~/.claude/skills && cp -r .claude/skills/maplestory-* ~/.claude/skills/
```

## Item prices

Prices come from https://cozy.markets. The skill finds them by web search, which can be a few days old. For current prices, give it the Cozy Markets Data API:

1. Apply for a free key at https://cozy.markets/developers.
2. Set it as the environment variable `COZY_KEY`. Never commit it.

## Credits

[Prices from Cozy Markets](https://cozy.markets). Prices are estimates. Game data comes from [henesys.gg](https://henesys.gg) and [meowdb.com](https://meowdb.com), which are fan sites. This project is not affiliated with Cozy Markets, henesys.gg, meowdb.com or Nexon.
