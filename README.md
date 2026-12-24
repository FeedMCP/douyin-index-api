# 抖音指数 / 巨量算数趋势 API & CLI（Ocean Engine Douyin Index API）

> 巨量算数 / 抖音指数免登录 API & 零依赖 CLI：关键词热度曲线、关联词、搜索人群画像、高指数爆款视频、实时热点与达人受众（9 个接口，$0.003–$0.01/次）

[![Docs](https://img.shields.io/badge/Docs-feedmcp.com-2563eb)](https://feedmcp.com/apis/douyin/?utm_source=github&utm_medium=repo&utm_campaign=douyin-index-api)
[![MCP](https://img.shields.io/badge/MCP-21%20Platforms-111827)](https://github.com/FeedMCP/social-media-mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 30 秒快速上手

新用户邮箱注册即送 **$0.10 免费试用额度（无需绑卡）**：[feedmcp.com/console/keys](https://feedmcp.com/console/keys/?utm_source=github&utm_medium=repo&utm_campaign=douyin-index-api)，按次透明计费，**失败 0 费用**。

### 1. cURL

```bash
export FEEDMCP_API_KEY="fmk_live_your_key"
curl -sS "https://api.feedmcp.com/v1/douyin/index/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### 2. 零依赖 Python CLI

```bash
export FEEDMCP_API_KEY="fmk_live_your_key"
python3 douyin_index_cli.py --help
```

### 3. 直接接入 Claude / Cursor / ChatGPT / Codex（MCP）

```json
{
  "mcpServers": {
    "feedmcp": {
      "command": "npx",
      "args": ["-y", "@feedmcp/mcp"],
      "env": {
        "FEEDMCP_API_KEY": "fmk_live_your_key"
      }
    }
  }
}
```

远程 OAuth 2.1 MCP 地址：`https://api.feedmcp.com/mcp` · 详细接入见 [FeedMCP/social-media-mcp](https://github.com/FeedMCP/social-media-mcp) 与 [FeedMCP/feedmcp](https://github.com/FeedMCP/feedmcp)。

---

## 全部接口与实时单价（USD）

| Operation ID | Endpoint | Price (USD) | Key Params (`*` 必填) | Description |
|---|---|---:|---|---|
| `douyin.index.creators.audience.get` | `GET /v1/douyin/index/creators/audience/get` | `$0.003` | `id`* | Douyin creator audience (Ocean Engine) |
| `douyin.index.creators.metrics` | `GET /v1/douyin/index/creators/metrics` | `$0.003` | `id`* | Douyin creator core figures |
| `douyin.index.creators.videos.list` | `GET /v1/douyin/index/creators/videos/list` | `$0.003` | `id`*, `sort`, `start_date`, `end_date` | Douyin creator top videos |
| `douyin.index.keywords.audience.get` | `GET /v1/douyin/index/keywords/audience/get` | `$0.003` | `keyword`*, `start_date`, `end_date` | Douyin keyword audience |
| `douyin.index.keywords.history` | `GET /v1/douyin/index/keywords/history` | `$0.01` | `keywords`*, `start_date`, `end_date`, `region` | Douyin keyword index |
| `douyin.index.keywords.related` | `GET /v1/douyin/index/keywords/related` | `$0.003` | `keyword`*, `end_date` | Douyin related keywords |
| `douyin.index.trends.list` | `GET /v1/douyin/index/trends/list` | `$0.003` | `board` | Douyin live topics |
| `douyin.index.videos.search` | `GET /v1/douyin/index/videos/search` | `$0.003` | `keyword`*, `time`, `type`, `limit` | Douyin high-index videos |
| `douyin.users.history` | `GET /v1/douyin/users/history` | `$0.003` | `id`*, `metric` | Douyin account daily figures |

---

## 相关链接

- [平台完整 API 文档](https://feedmcp.com/apis/douyin/?utm_source=github&utm_medium=repo&utm_campaign=douyin-index-api)
- [领取免费 $0.10 试用 Key](https://feedmcp.com/console/keys/?utm_source=github&utm_medium=repo&utm_campaign=douyin-index-api)
- [FeedMCP 主仓库（21 平台 190+ 接口）](https://github.com/FeedMCP/feedmcp)
- [Hosted Remote MCP（欧美 & 中文 21 平台）](https://github.com/FeedMCP/social-media-mcp)
