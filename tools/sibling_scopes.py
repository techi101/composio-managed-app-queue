import os
"""For each BYO user-OAuth toolkit, measure how many of its default scopes an
already-managed toolkit from the same provider already requests.
Scopes come from authConfigDetails[].fields.auth_config_creation 'scopes' default."""
import json, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data") + os.sep
cat = json.load(open(D + "toolkits.json", encoding="utf-8"))
FAM = {"zoho": "zoho", "microsoft": "microsoft", "outlook": "microsoft", "one_drive": "microsoft", "onedrive": "microsoft", "excel": "microsoft",
       "share_point": "microsoft", "sharepoint": "microsoft", "google": "google", "gmail": "google", "youtube": "google",
       "salesforce": "salesforce", "linkedin": "linkedin", "tiktok": "tiktok", "dropbox": "dropbox", "box": "box",
       "atlassian": "atlassian", "jira": "atlassian", "confluence": "atlassian", "procore": "procore", "azure": "microsoft",
       "workday": "workday", "intuit": "intuit", "quickbooks": "intuit", "hubspot": "hubspot", "meta": "meta", "facebook": "meta",
       "instagram": "meta", "threads": "meta", "whatsapp": "meta", "twitter": "x", "x_": "x"}
def family(slug):
    for p, f in FAM.items():
        if slug.startswith(p): return f
    return None
def scopes(t):
    out = set()
    for a in t["authConfigDetails"]:
        if a["mode"] not in ("OAUTH2", "OAUTH1"): continue
        f = a["fields"]["auth_config_creation"]
        for x in f["required"] + f["optional"]:
            if x["name"] == "scopes" and x["default"]:
                out |= {s.strip().lower() for s in re.split(r"[,\s]+", x["default"]) if s.strip()}
    return out
user_oauth = [t for t in cat if any(s in ("OAUTH2", "OAUTH1") for s in t["authSchemes"])]
managed = [t for t in user_oauth if t.get("composioManagedAuthSchemes")]
BASIC = {"openid", "profile", "email", "offline_access", "user.read", "refresh_token"}
rows = []
for t in user_oauth:
    if t.get("composioManagedAuthSchemes"): continue
    fam = family(t["slug"])
    if not fam: continue
    sibs = [m for m in managed if family(m["slug"]) == fam]
    need = scopes(t) - BASIC
    if not sibs or not need: 
        rows.append({"slug": t["slug"], "family": fam, "siblings": [m["slug"] for m in sibs], "scopes": sorted(need), "covered": [], "missing": sorted(need), "best": None, "coverage": 0.0}); continue
    union = set().union(*(scopes(m) for m in sibs))
    best = max(sibs, key=lambda m: len(need & scopes(m)))
    cov = need & union
    rows.append({"slug": t["slug"], "family": fam, "tools": t["toolCount"], "siblings": [m["slug"] for m in sibs],
                 "scopes": sorted(need), "covered": sorted(cov), "missing": sorted(need - union),
                 "best": best["slug"], "best_covers": len(need & scopes(best)), "coverage": round(len(cov) / len(need), 2)})
rows.sort(key=lambda r: (-r["coverage"], r["slug"]))
json.dump(rows, open(D + "sibling_scopes.json", "w", encoding="utf-8"), indent=1)
for r in rows:
    print(f'{r["coverage"]:.2f} {r["slug"]:28} fam={r["family"]:10} need={len(r["scopes"]):3} miss={r["missing"][:4]} best={r.get("best")}')
