import io, json, unittest, urllib.parse
from contextlib import redirect_stdout
import douyin_index_cli as cli

class TestCli(unittest.TestCase):
    def test_request_path_and_headers(self):
        seen = {}
        def fake(req):
            seen["path"] = urllib.parse.urlparse(req.full_url).path
            seen["auth"] = req.get_header("Authorization")
            return {"ok": True}
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli.main(["--api-key", "fmk_test"] + ["keyword-history", "--keywords", "demo"], opener=fake)
        self.assertEqual(rc, 0)
        self.assertEqual(seen["path"], "/v1/douyin/index/keywords/history")
        self.assertEqual(seen["auth"], "Bearer fmk_test")
        self.assertTrue(json.loads(buf.getvalue())["ok"])

if __name__ == "__main__":
    unittest.main()
