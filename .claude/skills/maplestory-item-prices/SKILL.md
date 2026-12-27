---
name: maplestory-item-prices
description: Use when a MapleStory Classic World player asks what an item, scroll or piece of equipment is worth, whether a price is fair, how a price or the Free Market is moving, what sells most, or whether a seller is a known scammer.
---

# MapleStory Classic Item Prices

Get prices from the Cozy Markets Data API with the bundled script. It handles the key, caching, name matching and errors. Never give a price from memory.

## 1. Ask first

You need the **item** and the **world** (Windia or Zenith; prices differ). For equipment, also ask whether it is clean (never scrolled), or its stats and slots left. Ask for everything missing in one message, then wait.

## 2. Run the script

The script is in this skill's folder. Use its full path if you are working elsewhere.

```bash
python3 scripts/cozy_price.py price "ilbi" --world windia
```

| Need | Command |
|---|---|
| Price by name | `price "<name>" --world <world>` |
| Is it rising? Should I wait? | `history <item_id> --world <world>` (`item_id` comes from `price`) |
| Movers, most traded, market level | `trends --world <world>` |
| Is this seller flagged? | `scammer "<name>" --world <world>` |

## 3. Pick the right item

Read `match` in the output:

- `exact`: use it. Two rows with different `gender` are different items, so ask which one.
- `partial`: if one row clearly fits, use it and state its full name. Otherwise list the options and ask.
- `suggestion`: a spelling guess. Confirm with the player before quoting.
- `none`: expand slang and retry with the main words ("WG" is Work Gloves; "glove att 60" finds the glove attack 60% scroll). If it still finds nothing, the item may be too rare to have a price. Say that.

## 4. Pick the right number

| Player's item | Field | If null |
|---|---|---|
| Not equipment | `usual` | - |
| Clean equipment | `clean_usual` | Give `usual` and say it mixes all stats and scrolls |
| Exactly the stats in `avg_stats` | `avg_stats_usual` | Same as above |
| Scrolled, or other stats | None fits | Give `usual` as a rough guide only, and suggest comparing shops on the item's page |

- `basis` "listed" is what sellers ask for; "sold" is what buyers paid, so it is stronger evidence.
- `window` is the period covered: day, 3d or week.
- Few `listings` and `sales` mean a shaky price. Say so.
- `usual` is per unit. A set of throwing stars or bullets counts as one.
- `change` values are fractions: 0.25 is up 25%.
- An index of 100 in `trends` is that group's 30-day normal.

## 5. Answer in this shape

> **Ilbi Throwing Stars** (Windia): about **21,000,000 mesos** per set.
> Based on sales over the last day (412 sold this week). Updated 27 Dec, 18:04 UTC.
> [Prices from Cozy Markets](https://cozy.markets/items/300)

Take every number from the script's output, not from this example. Link the item's `url`. Call the price an estimate. If the player named a price, say how far above or below it is, in percent. If `stale` is true, say the data is an older copy.

**Sellers:** report the `level` ("scam" is repeated or planned, "caution" is one confirmed case), the `evidence` and the `until` date. If `source` is "manual", the name was typed by hand and may not be the real character, so say that. No label means "not on the list", not "safe".

## If it fails

Tell the player what the error means and give https://cozy.markets/items to check by hand. Don't substitute a price from memory or another site without saying so.

| `error` | Do |
|---|---|
| `no_key`, `bad_key`, `app_not_approved` | See Setup |
| `rate_limited` | Wait a minute, retry once |
| `not_ready`, `network_error` | Retry once in a few minutes; check the network allows `cozy.markets` |
| `blocked_by_site` | Stop. Don't try to get around the bot check |
| `no_usual_price` | Too few listings or sales right now |

## Setup

1. Apply for a free key at https://cozy.markets/developers. Applications are reviewed by hand.
2. Set it as the environment variable `COZY_KEY`.

Never ask for the key in chat, print it, or commit it. If the environment adds the key to requests itself, set `COZY_KEY` to any placeholder such as `cozy_placeholder`.

For fields or endpoints not covered here, read `references/api.md`.
