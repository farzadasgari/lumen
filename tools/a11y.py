#!/usr/bin/env python3

import json
import os
import pathlib
import sys
from collections import defaultdict
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
AXE = pathlib.Path(os.environ.get("AXE_PATH", "/tmp/axe.min.js"))
CHROME = os.environ.get("CHROME_PATH") or None
KEY = "lumen.settings.v1"

BASE = dict(theme="purple", mode="light", style="standard", sidebar="fixed",
            navbar="fixed", layout="fluid", dir="ltr", density="comfortable")

PAGES = [
    "index.html",
    "pages/dashboards/ai.html",
    "pages/applications/chat.html",
    "pages/applications/kanban.html",
    "pages/applications/mail.html",
    "pages/tables/data-table.html",
    "pages/forms/elements.html",
    "pages/forms/validation.html",
    "pages/components/buttons.html",
    "pages/components/overlays.html",
    "pages/e-commerce/order-detail.html",
    "pages/utilities/status.html",
    "pages/utilities/pricing.html",
    "pages/authentication/login.html",
    "pages/errors/404.html",
]

THEMES = ["crimson", "purple", "cyan", "navy", "emerald",
          "amber", "rose", "indigo", "teal", "slate"]


def run(page, path, settings, rules=None):
    page.goto((ROOT / path).as_uri(), wait_until="load")
    page.evaluate(f"s => localStorage.setItem('{KEY}', s)", json.dumps(settings))
    page.reload(wait_until="load")
    page.wait_for_timeout(450)
    page.add_script_tag(path=str(AXE))
    opts = {"runOnly": {"type": "tag", "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]}}
    if rules:
        opts = {"runOnly": {"type": "rule", "values": rules}}
    return page.evaluate("o => axe.run(document, o).then(r => r.violations)", opts)


def main():
    findings = defaultdict(list)

    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME,
                               args=["--no-sandbox", "--disable-gpu"])
        p = b.new_page(viewport={"width": 1440, "height": 900})

        print("Full WCAG 2.1 AA sweep — light and dark, standard and neon")
        for path in PAGES:
            for mode in ("light", "dark"):
                for style in ("standard", "neon"):
                    s = {**BASE, "mode": mode, "style": style}
                    for v in run(p, path, s):
                        findings[v["id"]].append(
                            (path, f"{mode}/{style}", v["impact"], len(v["nodes"]),
                             v["nodes"][0]["html"][:110] if v["nodes"] else "")
                        )
            print("  .", path)

        print("\nContrast sweep — all ten palettes")
        for theme in THEMES:
            for mode in ("light", "dark"):
                for style in ("standard", "neon"):
                    s = {**BASE, "theme": theme, "mode": mode, "style": style}
                    for v in run(p, "index.html", s, rules=["color-contrast"]):
                        findings["color-contrast"].append(
                            (f"index.html [{theme}]", f"{mode}/{style}", v["impact"],
                             len(v["nodes"]), v["nodes"][0]["html"][:110] if v["nodes"] else "")
                        )
            print("  .", theme)

        print("\nRTL pass")
        for path in ["index.html", "pages/tables/data-table.html", "pages/applications/mail.html"]:
            for v in run(p, path, {**BASE, "dir": "rtl"}):
                findings[v["id"]].append((path + " [rtl]", "ltr/standard", v["impact"],
                                          len(v["nodes"]),
                                          v["nodes"][0]["html"][:110] if v["nodes"] else ""))
            print("  .", path)

        b.close()

    print("\n" + "=" * 68)
    if not findings:
        print("NO VIOLATIONS — WCAG 2.1 A/AA clean across the sweep")
        return 0

    for rule, hits in sorted(findings.items(), key=lambda kv: -len(kv[1])):
        print(f"\n{rule}  ({len(hits)} occurrences, impact: {hits[0][2]})")
        seen = set()
        for path, combo, impact, n, html in hits:
            k = (path, html)
            if k in seen:
                continue
            seen.add(k)
            print(f"   {path} [{combo}] x{n}")
            print(f"      {html}")
            if len(seen) >= 4:
                break
    return 1


if __name__ == "__main__":
    sys.exit(main())
