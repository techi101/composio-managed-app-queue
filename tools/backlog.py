import os
"""Rank Composio OAuth toolkits that still have no Composio-managed app.

Inputs (all public): docs.composio.dev/data/toolkits.json (today), our 3 Nov 2026
snapshot of the same file, and request.composio.dev posts (open + done).
Only classic user-consent OAuth (OAUTH2/OAUTH1) needs a managed app; DCR_OAUTH
registers itself and S2S_OAUTH2 is machine credentials, so both are excluded.
"""
import json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from match import norm
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data") + os.sep
cat = json.load(open(D + "toolkits.json", encoding="utf-8"))
old = json.load(open(os.environ.get("OLD_TOOLKITS_JSON", "composio-toolkits-3nov.json"), encoding="utf-8"))
reqs = json.load(open(D + "requests_open.json", encoding="utf-8")) + json.load(open(D + "requests_done.json", encoding="utf-8"))

old_managed = {t["slug"] for t in old["toolkits"] if t.get("managed")}
old_slugs = {t["slug"] for t in old["toolkits"]}
def user_oauth(t): return any(s in ("OAUTH2", "OAUTH1") for s in t["authSchemes"])
managed_now = {t["slug"] for t in cat if t.get("composioManagedAuthSchemes")}

# demand: request posts whose normalized title equals the toolkit's name or slug
votes = {}
for r in reqs:
    if r.get("is_spam"): continue
    votes.setdefault(norm(r["title"]), []).append(r)
def demand(t):
    rs = votes.get(norm(t["name"]), []) + (votes.get(norm(t["slug"].replace("_", " ")), []) if norm(t["slug"].replace("_"," ")) != norm(t["name"]) else [])
    return sum(1 + r["total_upvotes"] for r in rs), [("https://request.composio.dev" + r["url"], r["total_upvotes"]) for r in rs]

rows = []
for t in cat:
    if not user_oauth(t) or t["slug"] in managed_now: continue
    d, links = demand(t)
    other = [s for s in t["authSchemes"] if s not in ("OAUTH2", "OAUTH1")]
    rows.append({"slug": t["slug"], "name": t["name"], "category": t["category"], "tools": t["toolCount"],
                 "triggers": t["triggerCount"], "other_auth": other, "demand": d, "request_links": links,
                 "instant": bool(t.get("instant")), "new_since_3nov": t["slug"] not in old_slugs})
# score: tool surface + trigger surface + request demand; toolkits with an API-key fallback score lower
for r in rows:
    r["score"] = round((min(r["tools"], 300) / 30) + r["triggers"] * 0.5 + r["demand"] * 2 - (3 if r["other_auth"] else 0), 1)
rows.sort(key=lambda r: -r["score"])
added = sorted(managed_now - old_managed)
removed = sorted(old_managed - managed_now)
summary = {"toolkits": len(cat), "user_oauth": sum(user_oauth(t) for t in cat),
           "user_oauth_managed": sum(user_oauth(t) and t["slug"] in managed_now for t in cat),
           "backlog": len(rows), "backlog_no_fallback": sum(not r["other_auth"] for r in rows),
           "managed_added_since_3nov": added, "managed_removed_since_3nov": removed,
           "old_retrieved": old["retrieved"], "new_user_oauth_since_3nov": sorted(t["slug"] for t in cat if user_oauth(t) and t["slug"] not in old_slugs)}
json.dump({"summary": summary, "rows": rows}, open(D + "backlog.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(summary, indent=1))
for r in rows[:30]: print(r["score"], r["slug"], r["tools"], r["triggers"], r["other_auth"], r["demand"], r["category"])
