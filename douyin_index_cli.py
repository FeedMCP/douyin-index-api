#!/usr/bin/env python3
"""Zero-dependency CLI for 抖音指数 / 巨量算数趋势 API & CLI（Ocean Engine Douyin Index API） (powered by FeedMCP)."""
from __future__ import annotations

import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

API_BASE = os.environ.get("FEEDMCP_API_BASE", "https://api.feedmcp.com").rstrip("/")
COMMANDS = [{'name': 'keyword-history',
  'params': [('keywords', True, '关键词（逗号分隔）'),
             ('start_date', False, '开始日期 YYYY-MM-DD'),
             ('end_date', False, '结束日期 YYYY-MM-DD'),
             ('region', False, '地区')],
  'path': '/v1/douyin/index/keywords/history'},
 {'name': 'keyword-related',
  'params': [('keyword', True, '关键词'), ('end_date', False, '截止日期')],
  'path': '/v1/douyin/index/keywords/related'},
 {'name': 'keyword-audience',
  'params': [('keyword', True, '关键词'), ('start_date', False, '开始日期'), ('end_date', False, '结束日期')],
  'path': '/v1/douyin/index/keywords/audience/get'},
 {'name': 'trends', 'params': [('board', False, '榜单类型')], 'path': '/v1/douyin/index/trends/list'},
 {'name': 'videos-search',
  'params': [('keyword', True, '关键词'), ('time', False, '时间范围'), ('limit', False, '条数')],
  'path': '/v1/douyin/index/videos/search'},
 {'name': 'creator-metrics',
  'params': [('id', True, '达人 ID')],
  'path': '/v1/douyin/index/creators/metrics'},
 {'name': 'creator-audience',
  'params': [('id', True, '达人 ID')],
  'path': '/v1/douyin/index/creators/audience/get'},
 {'name': 'creator-videos',
  'params': [('id', True, '达人 ID'), ('sort', False, '排序')],
  'path': '/v1/douyin/index/creators/videos/list'}]


def _ssl_context() -> ssl.SSLContext:
    try:
        import certifi  # type: ignore
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def call_api(path: str, params: dict[str, Any], api_key: str, max_price: str | None = None, base_url: str = API_BASE, opener=None) -> dict[str, Any]:
    clean = {k: str(v) for k, v in params.items() if v is not None and v != ""}
    qs = urllib.parse.urlencode(clean)
    url = f"{base_url}{path}" + (f"?{qs}" if qs else "")
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json", "User-Agent": "feedmcp-douyin-index-api/0.1.0"}
    if max_price:
        headers["X-Max-Price"] = str(max_price)
    req = urllib.request.Request(url, headers=headers, method="GET")
    if opener is not None:
        return opener(req)
    try:
        with urllib.request.urlopen(req, timeout=45, context=_ssl_context()) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {path}: {body}") from exc


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="抖音指数 / 巨量算数趋势 API & CLI（Ocean Engine Douyin Index API） — powered by FeedMCP")
    p.add_argument("--api-key", default=os.environ.get("FEEDMCP_API_KEY", ""), help="FeedMCP API key")
    p.add_argument("--max-price", default=os.environ.get("FEEDMCP_MAX_PRICE", ""), help="X-Max-Price USD ceiling")
    p.add_argument("--out", default="", help="Write JSON output to file")
    sub = p.add_subparsers(dest="command", required=True)
    for spec in COMMANDS:
        sp = sub.add_parser(spec["name"], help=f"GET {spec['path']}")
        for pname, req, h in spec["params"]:
            sp.add_argument(f"--{pname.replace('_', '-')}", dest=pname, required=req, help=h)
    return p


def main(argv: list[str] | None = None, opener=None) -> int:
    args = build_parser().parse_args(argv)
    api_key = (args.api_key or "").strip()
    if not api_key:
        print("Error: set FEEDMCP_API_KEY or pass --api-key (https://feedmcp.com/console/keys/)", file=sys.stderr)
        return 2
    spec = next(c for c in COMMANDS if c["name"] == args.command)
    params = {pname: getattr(args, pname, None) for pname, _, _ in spec["params"]}
    data = call_api(spec["path"], params, api_key=api_key, max_price=args.max_price or None, opener=opener)
    out = json.dumps(data, indent=2, ensure_ascii=False)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(out + "\n")
    else:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
