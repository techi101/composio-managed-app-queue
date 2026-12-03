import os
"""Match open toolkit requests to toolkits already in Composio's catalog."""
import json, re, collections as C
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data") + os.sep
cat = json.load(open(D+"toolkits.json", encoding="utf-8"))
STOP = r"\b(integration|integrations|toolkit|toolkits|tool|tools|app|api|apis|mcp|server|support|add|please|request|connector|the|for|new)\b"
def norm(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(STOP, " ", s)
    return re.sub(r"[^a-z0-9]", "", s)
index = {}
for t in cat:
    for k in {norm(t["name"]), norm(t["slug"].replace("_", " "))}:
        if len(k) >= 3: index.setdefault(k, t)
def match(title):
    return index.get(norm(title))
if __name__ == "__main__":
    reqs = json.load(open(D+"requests_open.json", encoding="utf-8"))
    hits = []
    for r in reqs:
        if r["status"] in ("Closed",) or r["is_spam"]: continue
        t = match(r["title"])
        if t: hits.append({"request": r["title"], "votes": r["total_upvotes"], "comments": r["comments_count"], "created": r["created_at"][:10],
                           "status": r["status"], "url": "https://request.composio.dev"+r["url"], "slug": t["slug"], "toolkit": t["name"],
                           "tools": t["toolCount"], "auth": t["authSchemes"], "managed": t.get("composioManagedAuthSchemes", [])})
    hits.sort(key=lambda h: -h["votes"])
    json.dump(hits, open(D+"shipped_but_open.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(len(hits), "open requests match a live toolkit; votes", sum(h["votes"] for h in hits))
    for h in hits[:45]: print(h["votes"], h["comments"], h["status"], "|", h["request"], "->", h["slug"], h["tools"], h["auth"], h["managed"], h["created"])
