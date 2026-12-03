"""Write site/data.json for the Managed App Queue page from the data/ files."""
import json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
L = lambda f: json.load(open(os.path.join(D, f), encoding="utf-8"))
b, sib, shipped, feas = L("backlog.json"), L("sibling_scopes.json"), L("shipped_but_open.json"), L("request_feasibility.json")
appr = {a["slug"]: a for a in L("approval_paths.json")}
cl = L("clusters.json")
names = {r["slug"]: r["name"] for r in b["rows"]}

siblings = sorted([s for s in sib if s["coverage"] >= 0.5 and s.get("best")], key=lambda s: (-s["coverage"], -s["tools"]))[:12]
siblings = [{"slug": s["slug"], "name": names.get(s["slug"], s["slug"]), "tools": s["tools"], "best": s["best"],
             "scopes": s["scopes"], "missing": s["missing"], "coverage": s["coverage"]} for s in siblings]

queue = []
for r in sorted(b["rows"], key=lambda r: -r["score"])[:40]:
    a = appr.get(r["slug"], {})
    queue.append({"slug": r["slug"], "name": r["name"], "category": r["category"], "tools": r["tools"], "triggers": r["triggers"],
                  "demand": r["demand"], "no_fallback": not r["other_auth"], "score": r["score"],
                  "difficulty": a.get("difficulty"), "review": a.get("review_required"), "route": a.get("route"),
                  "route_url": a.get("route_url"), "time": a.get("time_to_approval")})

import re
norm = lambda t: re.sub(r"[^a-z0-9]", "", re.sub(r"\.ai$|\(.*?\)", "", t.lower()))
fv = {norm(x["app"]): x for x in feas["apps"]}
dups = [c for c in cl["clusters"] if c["posts"] > 1]
dups = sorted(dups, key=lambda c: -c["votes"])[:15]
board = [{"title": (fv.get(norm(c["title"])) or {}).get("app", c["title"]).split(" (")[0] if fv.get(norm(c["title"])) else c["title"].strip().title(), "posts": c["posts"], "votes": c["votes"], "url": c["links"][0] if c["links"] else None,
          "in_catalog": c.get("in_catalog"),
          "verdict": (fv.get(norm(c["title"])) or {}).get("verdict"),
          "why": (fv.get(norm(c["title"])) or {}).get("limits")} for c in dups]

out = {"generated": "2026-11-27", "summary": b["summary"], "board_stats": cl["stats"], "verdicts": feas["verdict_counts"],
       "siblings": siblings, "queue": queue, "board": board,
       "shipped_open": [{"request": s["request"].strip(), "votes": s["votes"], "url": s["url"], "slug": s["slug"], "toolkit": s["toolkit"], "tools": s["tools"]} for s in shipped]}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "site", "data.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(siblings), len(queue), len(board), [ (x["title"], x["verdict"]) for x in board[:15]])
print([(s["name"], s["best"], s["coverage"]) for s in siblings])
print([(q["name"], q["difficulty"]) for q in queue[:10]])
