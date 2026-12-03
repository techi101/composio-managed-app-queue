import sys
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
wrap = "<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'></head><body style='margin:0'>" + open(src, encoding="utf-8").read() + "</body></html>"
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, tag, scheme in [(1440, 900, "desk", "light"), (390, 844, "mob", "dark")]:
        pg = b.new_page(viewport={"width": w, "height": h}, color_scheme=scheme)
        pg.set_content(wrap, wait_until="networkidle")
        print(tag, "scrollWidth", pg.evaluate("document.documentElement.scrollWidth"))
        pg.screenshot(path=f"{out}_{tag}.png", full_page=True)
    b.close()
