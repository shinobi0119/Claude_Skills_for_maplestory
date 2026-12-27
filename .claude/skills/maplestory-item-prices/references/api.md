# Cozy Markets Data API

Condensed from https://cozy.markets/developers (as of 2026-12-27). Read this if the script can't run or a field is unclear.

- Base URL: `https://cozy.markets/trade-api/dev/v1`. JSON, GET only.
- Auth: `Authorization: Bearer cozy_...` or `X-Api-Key: cozy_...`. Server-side only (no CORS).
- World: Windia by default. Add `?world=zenith` for Zenith. Every response has `world`.
- Updated at 00:00, 06:00, 12:00 and 18:00 UTC. Keep a copy until `next_update_at`, then send its `ETag` as `If-None-Match`; 304 means unchanged.
- Limit: 60 requests a minute per key, per endpoint.

```bash
curl --compressed -H "Authorization: Bearer $COZY_KEY" "https://cozy.markets/trade-api/dev/v1/usual-prices?world=windia"
```

## Endpoints

All start with `source`, `attribution`, `terms`, `updated_at`, `next_update_at`, `world`.

| Path | Adds |
|---|---|
| `/usual-prices` | `count`, `items[]`: every item, sorted by name (about 0.5 MB, so don't print it) |
| `/items/{item_id}` | `item`: the fields below plus `change_7d`, `low_7d`, `high_7d`, `history[]` (`day`, `usual`) |
| `/trends` | `basis`, `indexes[]` (`group`, `now`, `change_1d`, `change_7d`, `points[]`), `movers` (`1d`/`7d`/`30d`, each `up` and `down`), `most_traded[]` |
| `/scammers` | `count`, `scammers[]` (`name`, `level`, `source`, `labelled_at`, `until`, `evidence`, `reports`) |

There is no search endpoint: find the name in `/usual-prices` to get its `item_id`.

## Item fields

| Field | Meaning |
|---|---|
| `item_id` | Cozy Markets id, used in `/items/{id}` and in page addresses |
| `game_id` | The game's own id, or null. Not accepted by `/items/{id}` |
| `name`, `gender` | `gender` is "men" or "women" only when two items share a name |
| `usual` | Usual price in mesos, each |
| `basis`, `window` | "listed" or "sold"; "day", "3d" or "week" |
| `listings`, `sales` | Seen this week |
| `avg_stats`, `avg_stats_usual`, `avg_stats_listings`, `avg_stats_sales` | Equipment with exactly its average stats, any slots left. Price is null when too few |
| `clean_slots`, `clean_usual`, `clean_listings`, `clean_sales` | Equipment never scrolled, whatever its stats rolled. Price is null when too few |
| `url` | Item page |

The `usual` price of equipment mixes every stat roll and scroll result. The `avg_stats_usual` and `clean_usual` prices are always listed prices.

## Status codes

200 data; 304 unchanged; 400 not an item id; 401 no key or an old key; 403 app not approved; 404 no usual price now; 429 over the limit; 503 not ready. Errors are `{"error": "..."}`. A 403 with an HTML page is the site's bot check, not the API.

## Rules

Keep the key private. Fetch a few times a day at most. Don't resell or republish the whole data set. Don't claim to be, or be backed by, Cozy Markets. A "Prices from Cozy Markets" link is appreciated. Prices are estimates.
