# Claude Code Skills for MapleStory Classic World

Skills that help an AI agent answer questions about global MapleStory Classic World. Each one asks for missing details (class, level, world, location, goals) before it answers.

| Skill | Answers |
|---|---|
| `maplestory-classic` | Any question: picks the right skill and asks what is missing |
| `maplestory-navigation` | Where is this NPC, monster or map, and how do I get there? |
| `maplestory-item-prices` | What is this worth, and is the price fair? |
| `maplestory-stats` | Where should my AP go? |
| `maplestory-skill-points` | Which skills should I put SP into, and in what order? |
| `maplestory-grinding` | Where should I train? |
| `maplestory-quests` | What does this quest need, is the reward valuable, and which quests pair with it? |

## Install

The skills load by themselves when you open this repository in Claude Code. To use them everywhere:

```bash
mkdir -p ~/.claude/skills && cp -r .claude/skills/maplestory-* ~/.claude/skills/
```

## Item prices

Prices come from https://cozy.markets/items. Some AI tools can't open that page because of its bot check. For those, the skill can use the Cozy Markets Data API instead:

1. Apply for a free key at https://cozy.markets/developers.
2. Set it as the environment variable `COZY_KEY`. Never commit it.

## Credits

[Prices from Cozy Markets](https://cozy.markets). Prices are estimates. This project is not affiliated with Cozy Markets or Nexon.
