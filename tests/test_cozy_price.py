"""Offline tests: a local fake server that behaves as the Cozy Markets docs describe."""
import contextlib, importlib.util, io, json, os, pathlib, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

PATH = pathlib.Path(__file__).parents[1] / ".claude/skills/maplestory-item-prices/scripts/cozy_price.py"
spec = importlib.util.spec_from_file_location("cozy_price", PATH)
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

def item(i, name, usual=100, **kw):
    return {"item_id": i, "game_id": i + 9000, "name": name, "gender": None, "usual": usual, "basis": "sold",
            "window": "day", "listings": 50, "sales": 20, "url": f"https://cozy.markets/items/{i}", **kw}

ITEMS = [item(272, "White Potion", 320), item(300, "Ilbi Throwing Stars", 21000000),
         item(1, "Red Cloth Vest", gender="men"), item(2, "Red Cloth Vest", gender="women"),
         item(3, "Scroll for Gloves for ATT 10%"), item(4, "Scroll for Gloves for ATT 60%"),
         item(5, "Scroll for Gloves for ATT 100%"), item(6, "Work Gloves", clean_slots=5, clean_usual=None)]

class Fake(BaseHTTPRequestHandler):
    mode, seen, next_update = "ok", [], "2999-01-01T00:00:00.000Z"
    def log_message(self, *a): pass
    def reply(self, code, body=b"", ctype="application/json", **headers):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in headers.items(): self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        Fake.seen.append((self.path, dict(self.headers)))
        path, _, query = self.path.partition("?")
        if Fake.mode == "cloudflare": return self.reply(403, b"<html>Just a moment...</html>", "text/html")
        if Fake.mode == "redirect": return self.reply(302, Location="/stolen")
        if isinstance(Fake.mode, int): return self.reply(Fake.mode, b'{"error":"nope"}')
        if self.headers.get("If-None-Match") == '"v1"': return self.reply(304)
        out = {"updated_at": "2026-12-27T18:04:26.488Z", "next_update_at": Fake.next_update,
               "world": "zenith" if "zenith" in query else "windia"}
        if path == "/usual-prices": out["items"] = ITEMS
        elif path == "/items/272": out["item"] = {**ITEMS[0], "change_7d": 0.04, "history": []}
        elif path == "/scammers":
            row = {"level": "scam", "source": "scan"}
            out["scammers"] = [{**row, "name": "BadGuy", "until": "2999-01-01T00:00:00Z"},
                               {**row, "name": "OldGuy", "until": "2020-01-01T00:00:00Z"}]
        elif path == "/trends": out["most_traded"] = []
        else: return self.reply(404, b'{"error":"none"}')
        self.reply(200, json.dumps(out).encode(), ETag='"v1"')

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close()
    def setUp(self):
        Fake.mode, Fake.seen, Fake.next_update = "ok", [], "2999-01-01T00:00:00.000Z"
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        for p in (mock.patch.object(cp, "BASE", f"http://127.0.0.1:{self.server.server_port}"),
                  mock.patch.dict(os.environ, {"COZY_KEY": "cozy_test", "XDG_CACHE_HOME": tmp.name,
                                               "NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"})):
            p.start(); self.addCleanup(p.stop)
    def run_cli(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): code = cp.main(list(args))
        return code, json.loads(buf.getvalue())
    def names(self, query):
        return [m["name"] for m in self.run_cli("price", query, "--world", "windia")[1]["matches"]]

    def test_exact_price_and_provenance(self):
        code, out = self.run_cli("price", "white potion", "--world", "zenith")
        self.assertEqual((code, out["match"], out["matches"][0]["usual"]), (0, "exact", 320))
        self.assertEqual((out["world"], out["stale"]), ("zenith", False))
        self.assertIn("updated_at", out)
        self.assertIn("world=zenith", Fake.seen[0][0])
        self.assertEqual(Fake.seen[0][1]["Authorization"], "Bearer cozy_test")
    def test_partial_word_match(self):
        self.assertEqual(self.names("ilbi"), ["Ilbi Throwing Stars"])
        self.assertEqual(self.names("glove att 10"), ["Scroll for Gloves for ATT 10%"])
    def test_gender_twins_both_returned(self):
        self.assertEqual(len(self.names("Red Cloth Vest")), 2)
    def test_typo_is_only_a_suggestion(self):
        _, out = self.run_cli("price", "whte potoin", "--world", "windia")
        self.assertEqual(out["match"], "suggestion")
        self.assertIn("White Potion", [m["name"] for m in out["matches"]])
    def test_no_match(self):
        code, out = self.run_cli("price", "zzzzqqq", "--world", "windia")
        self.assertEqual((code, out["match"], out["matches"]), (0, "none", []))
    def test_world_is_required(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit): cp.main(["price", "ilbi"])
    def test_cache_used_until_next_update(self):
        self.names("ilbi"); self.names("ilbi")
        self.assertEqual(len(Fake.seen), 1)
    def test_etag_304_keeps_copy(self):
        Fake.next_update = "2020-01-01T00:00:00.000Z"
        self.names("ilbi")
        with mock.patch.object(cp, "RECHECK_SECONDS", 0): self.assertEqual(self.names("ilbi"), ["Ilbi Throwing Stars"])
        self.assertEqual(Fake.seen[1][1]["If-None-Match"], '"v1"')
    def test_outage_serves_stale_copy_and_says_so(self):
        Fake.next_update = "2020-01-01T00:00:00.000Z"
        self.names("ilbi"); Fake.mode = 503
        with mock.patch.object(cp, "RECHECK_SECONDS", 0): code, out = self.run_cli("price", "ilbi", "--world", "windia")
        self.assertEqual((code, out["stale"]), (0, True))
        self.assertIn("warning", out)
    def test_errors_are_distinct(self):
        for mode, want in ((401, "bad_key"), (403, "app_not_approved"), (429, "rate_limited"),
                           (503, "not_ready"), ("cloudflare", "blocked_by_site"), ("redirect", "http_error")):
            with self.subTest(mode=mode):
                Fake.mode = mode
                code, out = self.run_cli("price", "ilbi", "--world", "windia")
                self.assertEqual((code, out["error"]), (1, want))
        self.assertFalse([p for p, _ in Fake.seen if "stolen" in p])
    def test_missing_key(self):
        with mock.patch.dict(os.environ): 
            del os.environ["COZY_KEY"]
            code, out = self.run_cli("price", "ilbi", "--world", "windia")
        self.assertEqual((code, out["error"], Fake.seen), (1, "no_key", []))
    def test_history(self):
        _, out = self.run_cli("history", "272", "--world", "windia")
        self.assertEqual(out["item"]["change_7d"], 0.04)
        code, out = self.run_cli("history", "999", "--world", "windia")
        self.assertEqual((code, out["error"]), (1, "no_usual_price"))
    def test_scammer_expired_labels_ignored(self):
        self.assertEqual(len(self.run_cli("scammer", "badguy", "--world", "windia")[1]["labels"]), 1)
        self.assertEqual(self.run_cli("scammer", "OldGuy", "--world", "windia")[1]["labels"], [])
    def test_trends(self):
        self.assertIn("most_traded", self.run_cli("trends", "--world", "windia")[1])

if __name__ == "__main__":
    unittest.main()
