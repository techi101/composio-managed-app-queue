"""Download every post on Composio's public FeedBear request boards (read-only)."""
import json, sys, time, urllib.parse, urllib.request
BOARDS = {"tool-requests": "e3f74cf2-d03d-4587-b6fd-3d89a2d75fbb"}
def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=30))
def fetch(board_id, status):
    out, cursor = [], None
    while True:
        q = {"sort": "newest", "status": status, "filter": "All", "limit": 100}
        if cursor: q["cursor"] = cursor
        d = get(f"https://request.composio.dev/boards/{board_id}/posts_paginated?" + urllib.parse.urlencode(q))
        out += d["posts"]
        if not d.get("has_more"): return out
        cursor = d["next_cursor"]; time.sleep(0.3)
if __name__ == "__main__":
    status = sys.argv[1] if len(sys.argv) > 1 else "Not done"
    posts = fetch(BOARDS["tool-requests"], status)
    keep = ["id","title","content","created_at","updated_at","total_upvotes","comments_count","url","is_spam"]
    rows = [{**{k: p.get(k) for k in keep}, "status": p["status"]["name"], "done": p["status"]["act_as_done"]} for p in posts]
    json.dump(rows, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(status, len(rows))
