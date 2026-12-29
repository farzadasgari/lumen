#!/usr/bin/env python3

import json
import pathlib
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/tmp/chromium"

PAGES = sorted(
    [p for p in ROOT.rglob("*.html")],
    key=lambda p: (len(p.relative_to(ROOT).parts), str(p)),
)


def main():
    widths = [int(a) for a in sys.argv[1:]] or [1440, 320]
    problems = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=CHROME,
            args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"],
        )

        for width in widths:
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors, failed = [], []

            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("requestfailed", lambda r: failed.append(r.url.split("/")[-1]))

            for path in PAGES:
                errors.clear()
                failed.clear()
                rel = path.relative_to(ROOT)

                page.goto(path.as_uri(), wait_until="load")
                page.wait_for_timeout(500)

                overflow = page.evaluate("""() => {
                    const d = document.documentElement;
                    if (d.scrollWidth <= d.clientWidth + 1) return null;
                    // Blame only elements that actually leak: a fixed panel
                    // sits off-viewport by design, and an element inside its
                    // own scroll container is contained, not overflowing.
                    let worst = null, max = d.clientWidth;
                    document.querySelectorAll('body *').forEach((el) => {
                        if (getComputedStyle(el).position === 'fixed') return;
                        for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
                            const ox = getComputedStyle(a).overflowX;
                            if (ox === 'auto' || ox === 'scroll' || ox === 'hidden') return;
                        }
                        const r = el.getBoundingClientRect();
                        if (r.right > max + 1) { max = r.right; worst = el; }
                    });
                    return {
                        page: d.scrollWidth, view: d.clientWidth,
                        el: worst ? (worst.tagName.toLowerCase() +
                             (worst.className && typeof worst.className === 'string'
                              ? '.' + worst.className.trim().split(/\\s+/).slice(0,3).join('.') : '')) : '(contained)',
                        right: Math.round(max)
                    };
                }""")

                if errors or failed or overflow:
                    problems.append({
                        "page": str(rel), "width": width,
                        "errors": list(dict.fromkeys(errors))[:4],
                        "failed": list(dict.fromkeys(failed))[:4],
                        "overflow": overflow,
                    })

            page.close()
        browser.close()

    if not problems:
        print(f"CLEAN — {len(PAGES)} pages x {len(widths)} widths, no errors, no overflow")
        return 0

    print(f"{len(problems)} problem(s) across {len(PAGES)} pages:\n")
    for p in problems:
        print(f"  {p['page']}  @{p['width']}px")
        for e in p["errors"]:
            print(f"      js: {e[:150]}")
        for f in p["failed"]:
            print(f"      404: {f}")
        if p["overflow"]:
            o = p["overflow"]
            print(f"      overflow: {o['page']}px > {o['view']}px — {o['el']} reaches {o['right']}px")
    return 1


if __name__ == "__main__":
    sys.exit(main())
