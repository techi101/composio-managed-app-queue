# Managed App Queue: Composio integrations work queue

![Managed App Queue: two bring-your-own toolkits whose scopes a managed sibling already requests](docs/screenshot.png)

**Live:** https://composio-managed-app-queue.cf-hub.workers.dev

182 Composio toolkits use user-consent OAuth but still make the customer register their own OAuth app, and 108 of them have no API-key alternative. This page turns Composio's public toolkit catalogue and request board into a work queue for the integrations team. Data pulled 27 Nov 2026.

## What it finds

1. **Quick wins.** Microsoft Planner and Salesforce Service Cloud ask only for scopes that a managed toolkit from the same provider already requests (`microsoft_365` and `salesforce`). If they share that provider app, giving them managed auth is a configuration change, not a new approval. This is a hypothesis: confirming it needs dashboard access.
2. **Approval queue.** The 182 bring-your-own toolkits ranked by tools, triggers and request-board votes. For the top 20, I researched each provider's approval path and difficulty (`data/approval_paths.json`, with sources). Since 3 Nov, 7 toolkits got a managed app while 39 gained user OAuth, so the gap is growing.
3. **Request board.** 1,729 of 1,743 open requests have no status. Demand for 132 apps is split across 353 duplicate posts, 6 open requests are for toolkits that already exist, and 8 of the 28 most-requested apps I checked have no official API.

## How it works

| Script | Does |
|---|---|
| `tools/fetch_board.py` | Downloads the public request board (request.composio.dev) into `data/requests_*.json`, which are not committed because posts contain people's emails |
| `tools/backlog.py` | Ranks user-OAuth toolkits that have no managed app (needs `data/toolkits.json` from docs.composio.dev/data/toolkits.json) |
| `tools/sibling_scopes.py` | Compares each toolkit's default scopes with managed toolkits from the same provider |
| `tools/clusters.py`, `tools/match.py` | Merges duplicate requests and matches them to existing toolkits |
| `tools/build_site_data.py` | Writes `site/data.json` for the static page (`site/index.html`, plain HTML/CSS/JS) |

## Limits

- Scope matching uses default scopes from the public catalogue, not the scopes a managed app actually has approved.
- Whether two toolkits share one provider app is untested.
- Request names are matched exactly after normalising, so demand is undercounted.
- Approval paths and API availability were researched from public docs with an AI assistant and spot-checked. Single unofficial sources are marked unverified.

Independent work by Nitesh Kumar Yadav from public data. Not affiliated with or endorsed by Composio. App logos are served by Composio's public logo service.
