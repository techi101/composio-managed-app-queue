import sys, json
from playwright.sync_api import sync_playwright
url = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_page()
    seen = []
    pg.on("response", lambda r: seen.append((r.status, r.request.resource_type, r.url, r.headers.get("content-type",""))))
    pg.goto(url, wait_until="networkidle")
    pg.wait_for_timeout(3000)
    for s in seen:
        if s[1] in ("xhr","fetch") or "json" in s[3]:
            print(s)
    print(pg.inner_text("body")[:1500])
    b.close()
