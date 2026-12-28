---
name: maplestory-item-prices
description: Use when a MapleStory Classic World player asks what an item, scroll or piece of equipment is worth, whether a price is fair, how a price or the Free Market is moving, what sells most, or whether a seller is a known scammer.
---

# MapleStory Classic Item Prices

Refer to **https://cozy.markets/items** for information about MapleStory Classic items and their prices. Never give a price from memory.

## 1. What you need

The **item** is enough to answer. Ask first only if it is missing or fits several items. If the player didn't say their **world**, use Windia, say so, and offer Zenith (prices differ). For equipment with no details, give the clean (never scrolled) price if there is one, and say that stats and scrolls change it.

## 2. Look the item up

Use the first one that works:

1. **Data API**, if the `COZY_KEY` environment variable is set (check once with `printenv COZY_KEY | wc -c`; 0 means it isn't). It is the most current.
2. **Web search** `"<item name>" price`, limited to `cozy.markets`. Results can be days old and may not name the world, so give the date if one is shown, and say when the date or world isn't stated. If two figures in the result disagree, give the range. If the lowest listing is far from the usual price, ignore it.
3. **The item's page**, `https://cozy.markets/items/<item_id>`, only if the search shows no price. It often refuses AI tools. If it does, don't retry.

The API has no name search, so filter the full list:

```bash
curl -sS --fail-with-body --compressed -H "Authorization: Bearer $COZY_KEY" \
  "https://cozy.markets/trade-api/dev/v1/usual-prices?world=windia" -o /tmp/cozy-windia.json
jq --arg q "ilbi" '{world, updated_at, next_update_at, items: [.items[] | select(.name | ascii_downcase | contains($q))]}' /tmp/cozy-windia.json
```

Write the search words in lowercase. Reuse the saved file until `next_update_at`; it is about 0.5 MB, so never print it whole. For price history, trends and seller warnings, see `references/api.md`.

## 3. Pick the right item

- **One item fits:** use it and state its full name.
- **Several fit:** list them and ask. Two items with the same name but different `gender` are different items.
- **Nothing fits:** expand slang and retry with one main word ("WG" is Work Gloves; for "glove att 60" search "gloves for att"). If it still isn't there, the item may be too rare to have a price. Say that.

## 4. Pick the right number

These are the API's field names. On the items page, use the figure that means the same.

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

> **<Item>** (<world>): about **<price> mesos** <per set, if throwing stars or bullets>.
> Based on <sales or listings> over <period> (<count>). Updated <date and time>.
> [Prices from Cozy Markets](<item page link>)

Link the item's page. Call the price an estimate. If the player named a price, say how far above or below it is, in percent.

**Sellers** (API `/scammers`): ignore labels whose `until` has passed. Report the `level` ("scam" is repeated or planned, "caution" is one confirmed case), the `evidence` and the `until` date. If `source` is "manual", the name was typed by hand and may not be the real character, so say that. No label means "not on the list", not "safe".

## If it fails

Tell the player what went wrong and give them https://cozy.markets/items to check themselves. They can paste what they see, and you can explain it. Don't use a price from memory or another site without saying so.

| Problem | Do |
|---|---|
| Page shows "Just a moment..." or a 403 web page | It's the site's bot check. Don't try to get around it. Use the API if `COZY_KEY` is set, then web search, and only then ask the player to look |
| API 401 or 403 with a JSON error | The key is missing, old or no longer approved. See Setup |
| API 404 | No usual price right now |
| API 429 | Wait a minute, retry once |
| API 503 | Retry once in a few minutes |

## Setup (optional, for the API)

1. Apply for a free key at https://cozy.markets/developers. Applications are reviewed by hand.
2. Set it as the environment variable `COZY_KEY`.

Never ask for the key in chat, print it, or commit it.

For fields or endpoints not covered here, read `references/api.md`.
