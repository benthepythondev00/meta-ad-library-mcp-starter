# Meta Ad Library MCP Starter (Ad Radar)

Open-source starter clients, MCP configuration snippets, and JSON tool schemas for querying active US competitor ads from the public Meta Ad Library via the [Ad Radar remote MCP server](https://whop-ad-radar.listingrail.com/mcp).

- **Remote MCP endpoint:** `https://whop-ad-radar.listingrail.com/mcp` (Streamable HTTP, free public niches, no API key or Facebook login required)
- **Live interactive playground:** [whop-ad-radar.listingrail.com/mcp](https://whop-ad-radar.listingrail.com/mcp)
- **Competitor comparison (vs AdSpy, Foreplay, Minea):** [whop-ad-radar.listingrail.com/compare](https://whop-ad-radar.listingrail.com/compare)
- **Custom monitoring & Whop alerts:** [Ad Radar on Whop](https://whop.com/apps/app_rcQjQG3OYTlpqv/) ($0 Free tier / $29/mo Pro with 7-day no-card trial)

## Why use this instead of Meta's official Ads MCP?

Meta's official Ads MCP only connects to your own Meta Business ad accounts and cannot query rival brands. Ad Radar scans Meta's public Ad Library daily, strips unfilled dynamic-creative tokens, hides ads unseen for 14 days, and exposes four read-only MCP tools sorted by days running:

| Tool | Description | Key arguments |
|---|---|---|
| `list_niches` | Public niches scanned daily with active, new-today, 7+ and 30+ day counts | none |
| `search_ads` | Active US Meta ads sorted longest-running first with hook, offer, CTA, format and Ad Library URL | `niche`, `query`, `format`, `min_days_running`, `limit` |
| `get_ad_breakdown` | Full creative breakdown for a single ad (`body`, `headline`, `hook`, `offer`, `cta`, `landing_domain`) | `ad_id` |
| `top_advertisers` | Ranks advertisers by active ad count and longest-running creative | `niche`, `min_days_running`, `limit` |

## Quick start (MCP clients)

### Claude Code
```bash
claude mcp add --transport http meta-ad-library https://whop-ad-radar.listingrail.com/mcp
```

### Cursor, Claude Desktop, VS Code
Copy the ready-to-use configs in [`configs/`](./configs/):
- [`configs/cursor.json`](./configs/cursor.json) (`.cursor/mcp.json`)
- [`configs/claude-desktop.json`](./configs/claude-desktop.json)
- [`configs/vscode.json`](./configs/vscode.json) (`.vscode/mcp.json`)

## Run the starter clients

Zero third-party dependencies required:

```bash
# Python 3.10+
python3 examples/python_client.py "trading course" 30

# Node.js 18+
node examples/node_client.mjs "trading course" 30
```

## Schemas & sample data

- [`schemas/mcp-tools.schema.json`](./schemas/mcp-tools.schema.json): live `tools/list` input schemas
- [`schemas/sample-response.json`](./schemas/sample-response.json): real `list_niches` output from `https://whop-ad-radar.listingrail.com/mcp`

## License

MIT
