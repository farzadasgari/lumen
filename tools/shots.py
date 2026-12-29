#!/usr/bin/env python3

import json
import pathlib
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "shots"
CHROME = "/tmp/chromium"
KEY = "lumen.settings.v1"

DEFAULTS = {
    "theme": "purple", "mode": "dark", "style": "standard",
    "sidebar": "fixed", "navbar": "fixed", "layout": "fluid",
    "dir": "ltr", "density": "comfortable",
}

SHOTS = [
    ("01-analytics-purple-dark", "index.html", (1440, 950), {}),
    ("02-analytics-crimson-light", "index.html", (1440, 950), {"theme": "crimson", "mode": "light"}),
    ("03-ai-neon-dark", "pages/dashboards/ai.html", (1440, 1050), {"style": "neon", "theme": "cyan"}),
    ("04-ai-neon-light", "pages/dashboards/ai.html", (1440, 1050),
     {"style": "neon", "mode": "light", "theme": "indigo"}),
    ("05-ecommerce-emerald-light", "pages/dashboards/ecommerce.html", (1440, 950),
     {"theme": "emerald", "mode": "light"}),
    ("06-finance-amber-dark", "pages/dashboards/finance.html", (1440, 950), {"theme": "amber"}),
    ("07-datatable-light", "pages/tables/data-table.html", (1440, 900),
     {"mode": "light", "theme": "navy"}),
    ("08-kanban-neon", "pages/applications/kanban.html", (1440, 800),
     {"style": "neon", "theme": "rose"}),
    ("09-chat", "pages/applications/chat.html", (1440, 850), {"theme": "teal", "mode": "light"}),
    ("10-mail", "pages/applications/mail.html", (1440, 850), {"theme": "slate", "mode": "light"}),
    ("11-calendar", "pages/applications/calendar.html", (1440, 950), {"theme": "indigo"}),
    ("12-file-manager", "pages/applications/file-manager.html", (1440, 850), {"mode": "light"}),
    ("13-login-split", "pages/authentication/login.html", (1440, 900), {"theme": "purple"}),
    ("14-login-neon", "pages/authentication/login.html", (1440, 900),
     {"theme": "crimson", "style": "neon"}),
    ("15-invoice-light", "pages/e-commerce/invoice.html", (1200, 1100), {"mode": "light"}),
    ("16-colors", "pages/utilities/colors.html", (1440, 950), {"mode": "light"}),
    ("17-typography", "pages/utilities/typography.html", (1440, 900), {"mode": "light"}),
    ("18-charts-gallery", "pages/utilities/charts.html", (1440, 1000), {"theme": "cyan"}),
    ("19-buttons", "pages/components/buttons.html", (1440, 1000), {"mode": "light"}),
    ("20-empty-states", "pages/components/empty-states.html", (1440, 900), {}),
    ("21-error-404", "pages/errors/404.html", (1440, 800), {"theme": "amber", "style": "neon"}),
    ("22-status", "pages/utilities/status.html", (1440, 950), {"mode": "light", "theme": "emerald"}),
    ("23-rtl-analytics", "index.html", (1440, 950), {"dir": "rtl", "theme": "teal", "mode": "light"}),
    ("24-rtl-datatable", "pages/tables/data-table.html", (1440, 900), {"dir": "rtl"}),
    ("25-mini-sidebar", "index.html", (1440, 950), {"sidebar": "mini", "mode": "light"}),
    ("26-compact-density", "pages/tables/data-table.html", (1440, 900),
     {"density": "compact", "mode": "light"}),
    # mobile
    ("30-m-analytics", "index.html", (375, 900), {}),
    ("31-m-analytics-light", "index.html", (375, 900), {"mode": "light", "theme": "crimson"}),
    ("32-m-kanban", "pages/applications/kanban.html", (375, 800), {"style": "neon"}),
    ("33-m-mobile-tables", "pages/tables/mobile.html", (375, 1100), {"mode": "light"}),
    ("34-m-chat", "pages/applications/chat.html", (375, 800), {"mode": "light"}),
    ("35-m-login", "pages/authentication/login.html", (375, 850), {}),
    ("36-m-form", "pages/forms/elements.html", (375, 900), {"mode": "light"}),
    ("37-m-320-analytics", "index.html", (320, 800), {"mode": "light"}),
    ("38-m-calendar", "pages/applications/calendar.html", (375, 850), {"mode": "light"}),
    ("39-m-invoice", "pages/e-commerce/invoice.html", (375, 1000), {"mode": "light"}),
    ("40-tablet-analytics", "index.html", (768, 900), {"mode": "light", "theme": "navy"}),
]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    OUT.mkdir(exist_ok=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=CHROME,
            args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
                  "--force-color-profile=srgb", "--hide-scrollbars"],
        )

        for name, rel, (w, h), overrides in SHOTS:
            if only and only not in name:
                continue

            settings = dict(DEFAULTS, **overrides)
            ctx = browser.new_context(viewport={"width": w, "height": h},
                                      device_scale_factor=2)
            ctx.add_init_script(
                f"try {{ localStorage.setItem({json.dumps(KEY)}, "
                f"{json.dumps(json.dumps(settings))}); }} catch (e) {{}}"
            )
            page = ctx.new_page()
            page.goto((ROOT / rel).as_uri(), wait_until="load")
            page.wait_for_timeout(1400)
            page.screenshot(path=str(OUT / f"{name}.png"))
            ctx.close()
            print("  ", name)

        browser.close()
    print(f"shots in {OUT}")


if __name__ == "__main__":
    main()
