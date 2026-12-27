#!/usr/bin/env python3
"""Look up MapleStory Classic Free Market prices from the Cozy Markets Data API.

Reads the API key from COZY_KEY. Prints JSON. Needs only the standard library.
"""
import argparse, datetime as dt, difflib, gzip, json, os, pathlib, re, sys, time
import urllib.error, urllib.request

BASE = "https://cozy.markets/trade-api/dev/v1"
RECHECK_SECONDS = 300  # after next_update_at passes, ask the server at most this often
STATUS = {
    400: ("bad_item_id", "Use item_id from a price result, not game_id."),
    401: ("bad_key", "The key is missing or was replaced. Use the newest key from https://cozy.markets/developers."),
    403: ("app_not_approved", "The key's app is no longer approved. See https://cozy.markets/developers."),
    404: ("no_usual_price", "The item has no usual price right now (too few listings or sales)."),
    429: ("rate_limited", "Over 60 requests a minute. Wait a minute, then try once more."),
    503: ("not_ready", "The data is not ready yet. Try again in a few minutes."),
}


class ApiError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """urllib resends the Authorization header after a redirect, which could leak the key."""
    def redirect_request(self, *args):
        return None


def parse_time(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def is_past(text):
    return parse_time(text) <= dt.datetime.now(dt.timezone.utc)


def request(path, world, etag=None):
    """Return (data, etag), or (None, etag) when the server says nothing changed."""
    key = os.environ.get("COZY_KEY", "").strip()
    if not key:
        raise ApiError("no_key", "COZY_KEY is not set. Apply for a key at https://cozy.markets/developers.")
    headers = {"Authorization": f"Bearer {key}", "Accept": "application/json",
               "Accept-Encoding": "gzip", "User-Agent": "maplestory-item-prices-skill/1.0"}
    if etag:
        headers["If-None-Match"] = etag
    req = urllib.request.Request(f"{BASE}/{path}?world={world}", headers=headers)
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=30) as res:
            body = res.read()
            if res.headers.get("Content-Encoding") == "gzip":
                body = gzip.decompress(body)
            return json.loads(body), res.headers.get("ETag")
    except urllib.error.HTTPError as e:
        with e:
            if e.code == 304:
                return None, etag
            if e.code == 403 and "json" not in e.headers.get("Content-Type", ""):
                raise ApiError("blocked_by_site", "The site's bot check answered instead of the API. The key may be "
                               "fine. Do not try to get around it; run this from another network or ask Cozy Markets.")
            raise ApiError(*STATUS.get(e.code, ("http_error", f"Unexpected HTTP status {e.code}.")))
    except (OSError, ValueError, EOFError) as e:
        raise ApiError("network_error", f"Could not get a valid answer from cozy.markets: {e}")


def cache_file(path, world):
    root = pathlib.Path(os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache")
    return root / "cozy-markets" / f"{world}-{path.replace('/', '-')}.json"


def save(file, entry):
    try:
        file.parent.mkdir(parents=True, exist_ok=True)
        tmp = file.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(entry), encoding="utf-8")
        tmp.replace(file)
    except OSError:
        pass  # a read-only disk only costs us the cache


def fetch(path, world):
    """Data for path, from the local copy when it is still current."""
    file = cache_file(path, world)
    try:
        entry = json.loads(file.read_text(encoding="utf-8"))
        recent = 0 <= time.time() - entry["checked"] < RECHECK_SECONDS
        if recent or not is_past(entry["data"]["next_update_at"]):
            return entry["data"], None
    except (OSError, ValueError, KeyError, TypeError):
        entry = None
    try:
        data, etag = request(path, world, entry and entry["etag"])
    except ApiError as e:
        if entry and e.code in ("rate_limited", "not_ready", "network_error", "blocked_by_site"):
            return entry["data"], f"Could not refresh ({e.code}); this is an older saved copy."
        raise
    if data is None:
        data = entry["data"]
    save(file, {"checked": time.time(), "etag": etag, "data": data})
    return data, None


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower().replace("'", ""))


def find(items, query, limit):
    """Return (match kind, items). Kinds: exact, partial, suggestion, none."""
    want = words(query)
    if not want:
        return "none", []
    exact = [i for i in items if words(i["name"]) == want]
    if exact:
        return "exact", exact

    def hit(word, name_words):  # numbers match whole, so "10" does not find "100%"
        return any(n == word or (not word.isdigit() and n.startswith(word)) for n in name_words)

    partial = [i for i in items if all(hit(w, words(i["name"])) for w in want)]
    if partial:
        return "partial", sorted(partial, key=lambda i: (len(i["name"]), i["name"]))[:limit]
    by_name = {}
    for i in items:
        by_name.setdefault(" ".join(words(i["name"])), []).append(i)
    close = difflib.get_close_matches(" ".join(want), by_name, n=limit, cutoff=0.6)
    found = [i for name in close for i in by_name[name]][:limit]
    return ("suggestion" if found else "none"), found


def run(args):
    path = {"price": "usual-prices", "trends": "trends", "scammer": "scammers"}.get(args.command)
    data, warning = fetch(path or f"items/{args.item_id}", args.world)
    out = {k: data.get(k) for k in ("world", "updated_at", "next_update_at")}
    out["stale"] = bool(warning)
    if warning:
        out["warning"] = warning
    out["credit"] = "Prices from Cozy Markets (https://cozy.markets)"
    if args.command == "price":
        out["query"] = args.name
        out["match"], out["matches"] = find(data["items"], args.name, args.limit)
    elif args.command == "history":
        out["item"] = data["item"]
    elif args.command == "scammer":
        name = args.name.strip().lower()
        out["labels"] = [s for s in data["scammers"] if s["name"].lower() == name and not is_past(s["until"])]
    else:
        out.update({k: data[k] for k in ("basis", "movers", "most_traded") if k in data})
        out["indexes"] = [{k: v for k, v in i.items() if k != "points"} for i in data.get("indexes", [])]
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("price", help="usual price by item name")
    p.add_argument("name")
    p.add_argument("--limit", type=int, default=10, help="most partial matches to print")
    p = sub.add_parser("history", help="7-day change and 30-day history for one item")
    p.add_argument("item_id", type=int, help="item_id from a price result (not game_id)")
    p = sub.add_parser("scammer", help="check one seller name against current warnings")
    p.add_argument("name")
    sub.add_parser("trends", help="market indexes, movers and most traded items")
    for p in sub.choices.values():
        p.add_argument("--world", required=True, type=str.lower, choices=["windia", "zenith"])
    args = parser.parse_args(argv)
    try:
        out, code = run(args), 0
    except ApiError as e:
        out, code = {"error": e.code, "message": str(e)}, 1
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
