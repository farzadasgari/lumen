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


def ecommerce(head):
    metrics = grid([
        metric("Sales", "$0", delta="9.8%", dir_="up", note="30 days", icon="bi-graph-up-arrow",
               spark="30,34,33,38,40,44,42,48,51,55,58,62", count_to="142880", prefix="$", compact=True),
        metric("Orders", "0", delta="6.2%", dir_="up", note="30 days", icon="bi-bag-check",
               spark="20,24,22,26,28,27,31,33,35,34,38,41", count_to="3184"),
        metric("Customers", "0", delta="4.4%", dir_="up", note="New this month", icon="bi-person-badge",
               spark="12,14,15,14,17,19,18,22,24,23,26,29", count_to="1642"),
        metric("Refund rate", "0", delta="0.3pt", dir_="down", note="Lower is better", icon="bi-arrow-counterclockwise",
               spark="18,17,17,15,16,14,13,14,12,11,11,10", count_to="1.9", suffix="%"),
    ], 4)

    sales_chart = chart("chart-sales", title="Sales by channel",
                        sub="Stacked daily revenue", height="chart-h-lg",
                        actions=_range_picker())

    top_products = card(ranked([
        ("Atlas Mechanical Keyboard", 842, "$68.2k"),
        ("Meridian Desk Lamp", 610, "$41.9k"),
        ("Cadence Studio Monitor", 480, "$38.4k"),
        ("Nimbus USB-C Dock", 395, "$22.1k"),
        ("Vertex Laptop Stand", 260, "$11.8k"),
    ]), title="Top products", sub="By revenue this month")

    orders = card(f'''<div class="table-wrap">
<table class="table table-hover table-scroll">
  <caption class="sr-only">Most recent orders</caption>
  <thead><tr>
    <th scope="col">Order</th><th scope="col">Customer</th>
    <th scope="col" class="p-3">Items</th><th scope="col">Total</th><th scope="col">Status</th>
  </tr></thead>
  <tbody>
    <tr><td class="u-mono">#48210</td><td>Priya Raman</td><td class="p-3">3</td>
        <td class="u-num">$284.00</td><td>{status("Paid", "success")}</td></tr>
    <tr><td class="u-mono">#48209</td><td>Marcus Bell</td><td class="p-3">1</td>
        <td class="u-num">$79.00</td><td>{status("Shipped", "info")}</td></tr>
    <tr><td class="u-mono">#48208</td><td>Ines Costa</td><td class="p-3">5</td>
        <td class="u-num">$612.50</td><td>{status("Pending", "warning")}</td></tr>
    <tr><td class="u-mono">#48207</td><td>Tomás Vidal</td><td class="p-3">2</td>
        <td class="u-num">$158.00</td><td>{status("Refunded", "danger")}</td></tr>
    <tr><td class="u-mono">#48206</td><td>Aoife Byrne</td><td class="p-3">4</td>
        <td class="u-num">$430.00</td><td>{status("Paid", "success")}</td></tr>
  </tbody>
</table></div>''', title="Recent orders", flush=False,
                  actions=btn("All orders", variant="link", size="xs", href="../e-commerce/orders.html"))

    inventory = card(media_rows([
        ('<span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>',
         "Atlas Mechanical Keyboard", "SKU ATL-884", f'{badge("4 left", "danger")}'),
        ('<span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>',
         "Nimbus USB-C Dock", "SKU NIM-201", f'{badge("11 left", "warning")}'),
        ('<span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>',
         "Vertex Laptop Stand", "SKU VTX-045", f'{badge("18 left", "warning")}'),
    ]), title="Low stock", sub="Reorder soon",
        actions=btn("Inventory", variant="link", size="xs", href="../e-commerce/products.html"))

    return f'''{head("E-commerce", "Storefront performance, orders and stock.",
                     actions=f"{btn('Export', variant='outline-secondary', icon='bi-download')} {btn('Add product', icon='bi-plus-lg', href='../e-commerce/products.html')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([sales_chart, top_products], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([orders, inventory], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>'''
