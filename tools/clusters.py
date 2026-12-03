import os
"""Group duplicate open toolkit requests so split votes add up to true demand."""
import json, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from match import norm, match
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data") + os.sep
def key(title):
    s = title.lower().strip()
    s = re.sub(r"https?://", "", s); s = re.sub(r"^www\.", "", s)
    s = re.sub(r"\.(com|ai|io|app|co|dev|so|net|org)(/.*)?$", "", s)
    s = re.sub(r"\b(ai|hq|inc|official|meetings?|integration)\b", " ", s)
    return norm(s)
open_ = [r for r in json.load(open(D + "requests_open.json", encoding="utf-8")) if r["status"] != "Closed" and not r["is_spam"]]
groups = {}
for r in open_:
    k = key(r["title"])
    if len(k) >= 3: groups.setdefault(k, []).append(r)
clusters = []
for k, rs in groups.items():
    rs.sort(key=lambda r: -r["total_upvotes"])
    tk = match(rs[0]["title"])
    clusters.append({"key": k, "title": rs[0]["title"].strip(), "posts": len(rs), "votes": sum(r["total_upvotes"] for r in rs),
                     "top_post_votes": rs[0]["total_upvotes"], "oldest": min(r["created_at"][:10] for r in rs),
                     "statuses": sorted({r["status"] for r in rs}), "in_catalog": tk["slug"] if tk else None,
                     "links": ["https://request.composio.dev" + r["url"] for r in rs]})
clusters.sort(key=lambda c: -c["votes"])
dups = [c for c in clusters if c["posts"] > 1]
stats = {"open_posts": len(open_), "untriaged": sum(r["status"] == "Not set" for r in open_),
         "clusters": len(clusters), "dup_clusters": len(dups), "posts_in_dup_clusters": sum(c["posts"] for c in dups),
         "zero_vote_posts": sum(r["total_upvotes"] == 0 for r in open_)}
json.dump({"stats": stats, "clusters": clusters}, open(D + "clusters.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(stats)
for c in dups[:25]: print(c["votes"], c["posts"], c["top_post_votes"], c["title"][:40], c["in_catalog"])
