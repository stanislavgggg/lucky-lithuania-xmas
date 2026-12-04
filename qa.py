# Playwright QA: python3 qa.py [BASE_URL] [OUT_PREFIX]
import sys, json
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:4181/"
PFX = sys.argv[2] if len(sys.argv) > 2 else "local"
OUT = "/workspace/lucky-lt-xmas-shots/"
errs = []
def run(p, vp, name, age="yes", i="casino", w="bonus", full=True):
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=2, locale="lt-LT", is_mobile=vp[0] < 500, has_touch=vp[0] < 500, permissions=["clipboard-read", "clipboard-write"])
    pg = ctx.new_page()
    pg.on("console", lambda m: errs.append((name, m.type, m.text)) if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: errs.append((name, "pageerror", str(e))))
    S = lambda s: pg.screenshot(path=OUT + f"{PFX}-{name}-{s}.png")
    ov = lambda tag: print(name, tag, "overflow:", pg.evaluate("document.documentElement.scrollWidth"), "vs", pg.evaluate("innerWidth"))
    pg.goto(BASE, wait_until="networkidle"); pg.wait_for_timeout(1500)
    S("01-intro"); ov("intro")
    pg.click("#startBtn", force=True)
    pg.wait_for_selector('.chip[data-v="yes"]', timeout=20000); pg.wait_for_timeout(500); S("02-chat-age")
    pg.click(f'.chip[data-v="{age}"]', force=True)
    if age == "no":
        pg.wait_for_function("document.body.dataset.end==='underage'", timeout=10000); pg.wait_for_timeout(600); S("02b-underage"); b.close(); return
    pg.wait_for_selector(f'.chip[data-v="{i}"]', timeout=20000); pg.wait_for_timeout(500); S("03-chat-q1")
    pg.click(f'.chip[data-v="{i}"]', force=True)
    pg.wait_for_selector(f'.chip[data-v="{w}"]', timeout=20000); pg.wait_for_timeout(700); S("04-chat-q2")
    pg.click(f'.chip[data-v="{w}"]', force=True)
    pg.wait_for_selector(".gift", state="visible", timeout=20000); pg.wait_for_timeout(900); S("05-gift-choice"); ov("gift")
    pg.click('.gift[data-i="1"]', force=True); pg.wait_for_selector("#reveal.on", timeout=10000); pg.wait_for_timeout(2200)
    S("06-win-top"); ov("win")
    pg.evaluate("window.scrollTo(0,560)"); pg.wait_for_timeout(500); S("07-win-offers")
    pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(600); S("08-win-bottom")
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    if full: pg.screenshot(path=OUT + f"{PFX}-{name}-09-win-full.png", full_page=True)
    info = pg.evaluate("""() => {
      const imgs = [...document.images].map(i => i.currentSrc || i.src);
      const pixels = (window.fbq && fbq.instance && (fbq.instance.pixelsById || fbq.instance.pixels)) || {};
      const ids = Array.isArray(pixels) ? pixels.map(p => p.id || p) : Object.keys(pixels);
      return {
        offers: [...document.querySelectorAll('.offer')].map(o => ({h: (o.querySelector('h3')||{}).textContent, code: (o.querySelector('.code b')||{}).textContent||null, hasCopy: !!o.querySelector('.copy, .offerCta, a'), links: [...o.querySelectorAll('a')].map(a=>a.href)})),
        tg: [...document.querySelectorAll('a[href*="t.me"]')].map(a => ({id: a.id, href: a.href, target: a.target, rel: a.rel})),
        allHrefs: [...document.querySelectorAll('a')].map(a => a.href),
        imgs,
        foot: document.querySelector('.tFoot').textContent,
        fbq: { on: typeof window.fbq==='function', loaded: !!(window.fbq && fbq.loaded), ids, scripts: [...document.scripts].map(s=>s.src).filter(s=>/fbevents|facebook/.test(s)) },
        dl: window.dataLayer.map(x => x.event)
      };
    }""")
    print(name, json.dumps(info, ensure_ascii=False, indent=1))
    b.close()
with sync_playwright() as p:
    run(p, (390, 844), "m390")
    run(p, (360, 640), "s360", i="both", w="spins", full=False)
    run(p, (390, 844), "m390no", age="no")
    run(p, (1440, 900), "desk", full=False)
print("ERRORS:", json.dumps(errs, ensure_ascii=False))
