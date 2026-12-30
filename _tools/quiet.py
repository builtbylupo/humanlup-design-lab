#!/usr/bin/env python3
"""How noisy is a lab? Opens it in a browser and counts.

    python3 _tools/quiet.py labs/49-transom      one lab, fails when it is over a limit
    python3 _tools/quiet.py --all                a table of every lab, never fails
    python3 _tools/quiet.py labs/NN-name --tool  a tool may have 6 controls instead of 4

Limits are explained in RUN.md. Text marked aria-hidden is not counted, so a split-flap board or
other decorated type can read quieter here than it looks. Trust your eye too.

Needs Playwright with Chromium, and Pillow.
"""
import asyncio, io, os, sys
from collections import Counter
from PIL import Image
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMITS = {"words": 30, "controls": 4, "sizes": 3, "empty": 60, "screens": 3, "all words": 120}
COUNT = r"""() => {
  const seen = e => { for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const s = getComputedStyle(n);
    if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .05 || n.getAttribute('aria-hidden') === 'true') return false }
    const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2 && r.right > 0 && r.left < innerWidth };
  const top = e => e.getBoundingClientRect().top < innerHeight;
  const words = t => (t.match(/[\p{L}\p{N}$][\p{L}\p{N}'’.,:$%-]*/gu) || []).length;
  let first = 0, all = 0; const sizes = new Set();
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) { const p = walk.currentNode.parentElement, n = words(walk.currentNode.textContent);
    if (!n || !p || p.closest('script,style,noscript,template') || !seen(p)) continue;
    all += n; if (top(p)) { first += n; sizes.add(Math.round(parseFloat(getComputedStyle(p).fontSize))) } }
  // Type drawn as pictures or split into letters still gets read, so count its label.
  for (const e of document.querySelectorAll('[role=img][aria-label]')) if (seen(e)) { const n = words(e.getAttribute('aria-label')); all += n; if (top(e)) first += n }
  const controls = [...document.querySelectorAll('a[href],button,input,select,textarea,[role=slider]')].filter(e => seen(e) && top(e));
  return { words: first, controls: Math.max(0, controls.length - 1), sizes: sizes.size, screens: +(document.documentElement.scrollHeight / innerHeight).toFixed(1), 'all words': all } }"""


def empty_share(png):
    """Percent of the screen covered by its most common flat color."""
    image = Image.open(io.BytesIO(png)).convert("RGB").resize((360, 225), Image.NEAREST)
    pixels = [image.getpixel((x, y)) for y in range(225) for x in range(360)]
    buckets = Counter(tuple(c // 12 for c in p) for p in pixels)
    key = buckets.most_common(1)[0][0]
    ground = [(k + .5) * 12 for k in key]
    return round(100 * sum(all(abs(c - g) <= 14 for c, g in zip(p, ground)) for p in pixels) / len(pixels))


async def measure(folders):
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for folder in folders:
            page = await browser.new_page(viewport={"width": 1440, "height": 900})
            await page.goto("file://" + os.path.join(ROOT, folder, "index.html"), wait_until="load")
            await page.wait_for_timeout(5000)
            out[folder] = {**await page.evaluate(COUNT), "empty": empty_share(await page.screenshot())}
            await page.close()
        await browser.close()
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    everything = "--all" in sys.argv
    folders = [f"labs/{d}" for d in sorted(os.listdir(os.path.join(ROOT, "labs")))] if everything else [a.strip("/") for a in args]
    if not folders:
        sys.exit(__doc__)
    limits = dict(LIMITS, controls=6) if "--tool" in sys.argv else LIMITS
    over = 0
    for folder, got in asyncio.run(measure(folders)).items():
        print(folder)
        for name, limit in limits.items():
            bad = got[name] < limit if name == "empty" else got[name] > limit
            over += bad
            print(f"  {'OVER' if bad else 'ok  '}  {name:<10} {got[name]:>5}   {'at least' if name == 'empty' else 'at most'} {limit}")
    if over and not everything:
        sys.exit(1)


if __name__ == "__main__":
    main()
