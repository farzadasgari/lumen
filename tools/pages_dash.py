from parts import (avatar, badge, btn, card, chart, empty, gauge, grid, icon_btn,
                   media_rows, metric, progress, ranked, row, section, status,
                   table, timeline, toolbar)


def _range_picker():
    return '''<div class="btn-group" role="group" aria-label="Date range">
  <button type="button" class="btn btn-outline-secondary btn-sm">7d</button>
  <button type="button" class="btn btn-outline-secondary btn-sm active" aria-pressed="true">30d</button>
  <button type="button" class="btn btn-outline-secondary btn-sm">90d</button>
</div>'''


def analytics(head):
    metrics = grid([
        metric("Revenue", "$0", delta="12.4%", dir_="up", note="vs previous 30 days",
               icon="bi-currency-dollar", spark="42,45,44,50,48,56,54,61,58,66,64,72",
               count_to="284120", prefix="$", compact=True),
        metric("Active users", "0", delta="8.1%", dir_="up", note="30-day rolling",
               icon="bi-people", spark="30,32,31,36,38,37,41,44,43,48,52,55",
               count_to="18942", compact=True),
        metric("Sessions", "0", delta="3.2%", dir_="down", note="Down after the release",
               icon="bi-window-stack", spark="60,58,59,55,54,52,53,49,48,47,45,44",
               count_to="64310", compact=True),
        metric("Conversion", "0", delta="0.6pt", dir_="up", note="Checkout funnel",
               icon="bi-funnel", spark="20,22,21,24,26,25,28,30,29,33,35,36",
               count_to="3.8", suffix="%", ),
    ], 4)

    main_chart = chart(
        "chart-revenue",
        title="Revenue and sessions",
        sub="Daily totals for the last 30 days",
        actions=_range_picker(),
        height="chart-h-lg",
        legend='''<div class="chart-legend">
  <span class="chart-legend-item"><span class="chart-legend-swatch" data-legend="0"></span>Revenue
    <span class="chart-legend-value u-num">$284.1k</span></span>
  <span class="chart-legend-item"><span class="chart-legend-swatch" data-legend="1"></span>Sessions
    <span class="chart-legend-value u-num">64.3k</span></span>
</div>''')

    traffic = chart("chart-traffic", title="Traffic sources",
                    sub="Where this month's sessions came from")

    top_pages = card(ranked([
        ("/pricing", 18420, "18.4k"),
        ("/docs/getting-started", 14210, "14.2k"),
        ("/changelog", 9840, "9.8k"),
        ("/integrations", 7320, "7.3k"),
        ("/blog/scaling-postgres", 5110, "5.1k"),
    ]), title="Top pages", sub="By unique views",
        actions=f'{btn("View all", variant="link", size="xs", href="#")}')

    activity = card(timeline([
        ("bi-rocket-takeoff", "primary", "Release 4.2 shipped to production",
         "Rolled out to 100% of traffic after a 20-minute canary.", "12 minutes ago"),
        ("bi-person-plus", "success", "Northwind Labs upgraded to Enterprise",
         "Seat count moved from 40 to 260.", "1 hour ago"),
        ("bi-exclamation-triangle", "warning", "Search latency crossed 400ms",
         "Auto-resolved once the replica finished reindexing.", "3 hours ago"),
        ("bi-chat-left-text", "info", "Dana Reyes commented on INV-2214",
         "“Can we confirm the tax rate before this goes out?”", "5 hours ago"),
    ]), title="Recent activity", sub="Across the workspace")

    devices = card(f'''<div class="d-flex align-items-center gap-4 flex-wrap">
  {gauge(68, "Desktop share", "Desktop")}
  <div class="flex-fill" style="min-width:180px">
    {progress(68, label="Desktop")}
    {progress(26, label="Mobile")}
    {progress(6, label="Tablet")}
  </div>
</div>''', title="Devices", sub="Share of sessions")

    funnel = card(ranked([
        ("Visited pricing", 18420, "18,420"),
        ("Started trial", 6240, "6,240"),
        ("Invited a teammate", 3110, "3,110"),
        ("Added billing", 1480, "1,480"),
        ("Converted", 712, "712"),
    ]), title="Checkout funnel", sub="Last 30 days")

    return f'''{head("Analytics", "How the product performed over the last 30 days.",
                     actions=f"{btn('Export', variant='outline-secondary', icon='bi-download')} {btn('Add widget', icon='bi-plus-lg')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([main_chart, traffic], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([activity, top_pages, devices], ["col-12 col-lg-6 col-xl-5", "col-12 col-lg-6 col-xl-4", "col-12 col-xl-3"])}
</div>
<div class="mt-3 mt-xl-4">
{row([funnel], ["col-12 col-xl-6"])}
</div>'''
