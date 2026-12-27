# Claude Code Skills for MapleStory Classic World

Skills that help an AI agent answer questions about global MapleStory Classic World. Each one asks for missing details (class, level, world, location) before it answers.

| Skill | Answers |
|---|---|
| `maplestory-classic` | Any question: picks the right skill and asks what is missing |
| `maplestory-navigation` | Where is this NPC, monster or map, and how do I get there? |
| `maplestory-item-prices` | What is this worth, and is the price fair? |
| `maplestory-stats` | Where should my AP go? |
| `maplestory-grinding` | Where should I train? |

## Install

The skills load by themselves when you open this repository in Claude Code. To use them everywhere:

```bash
mkdir -p ~/.claude/skills && cp -r .claude/skills/maplestory-* ~/.claude/skills/
```

## Set up item prices

1. Apply for a free key at https://cozy.markets/developers.
2. Set it as the environment variable `COZY_KEY`. Never commit it.
3. Try it (needs Python 3.9 or later):

```bash
python3 .claude/skills/maplestory-item-prices/scripts/cozy_price.py price "white potion" --world windia
```

## Tests

```bash
python3 tests/test_cozy_price.py
```

## Credits

[Prices from Cozy Markets](https://cozy.markets). Prices are estimates. This project is not affiliated with Cozy Markets or Nexon.
