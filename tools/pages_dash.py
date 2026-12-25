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


def crm(head):
    metrics = grid([
        metric("Open leads", "0", delta="14 new", dir_="up", note="This week", icon="bi-person-lines-fill",
               count_to="248"),
        metric("Deals in play", "0", delta="6.1%", dir_="up", note="Weighted pipeline", icon="bi-briefcase",
               count_to="1240000", prefix="$", compact=True),
        metric("Win rate", "0", delta="2.4pt", dir_="up", note="Trailing quarter", icon="bi-trophy",
               count_to="31", suffix="%"),
        metric("Avg. cycle", "0", delta="3 days", dir_="down", note="Faster than last quarter",
               icon="bi-hourglass-split", count_to="42", suffix=" days"),
    ], 4)

    pipeline = chart("chart-pipeline", title="Pipeline by stage",
                     sub="Weighted value in each stage", height="chart-h-lg")

    stages = card(ranked([
        ("Qualified", 420000, "$420k"),
        ("Discovery", 310000, "$310k"),
        ("Proposal", 268000, "$268k"),
        ("Negotiation", 180000, "$180k"),
        ("Closing", 62000, "$62k"),
    ]), title="Stage value", sub="Weighted")

    deals = card(f'''<div class="table-wrap">
<table class="table table-hover">
  <caption class="sr-only">Deals closing soon</caption>
  <thead><tr><th scope="col">Deal</th><th scope="col" class="p-2">Owner</th>
    <th scope="col">Value</th><th scope="col" class="p-3">Stage</th><th scope="col">Close</th></tr></thead>
  <tbody>
    <tr><td><span class="fw-medium">Northwind renewal</span></td><td class="p-2">{avatar("DR", cls="avatar-xs")} Dana</td>
        <td class="u-num">$142,000</td><td class="p-3">{badge("Negotiation", "info")}</td><td class="u-muted">12 Sep</td></tr>
    <tr><td><span class="fw-medium">Helix Systems expansion</span></td><td class="p-2">{avatar("MB", cls="avatar-xs")} Marcus</td>
        <td class="u-num">$88,500</td><td class="p-3">{badge("Proposal", "warning")}</td><td class="u-muted">18 Sep</td></tr>
    <tr><td><span class="fw-medium">Corvus migration</span></td><td class="p-2">{avatar("IC", cls="avatar-xs")} Ines</td>
        <td class="u-num">$64,000</td><td class="p-3">{badge("Discovery", "")}</td><td class="u-muted">30 Sep</td></tr>
    <tr><td><span class="fw-medium">Brightline pilot</span></td><td class="p-2">{avatar("TV", cls="avatar-xs")} Tomás</td>
        <td class="u-num">$21,400</td><td class="p-3">{badge("Qualified", "success")}</td><td class="u-muted">04 Oct</td></tr>
  </tbody></table></div>''', title="Closing this month",
                 actions=btn("All deals", variant="link", size="xs", href="#"))

    tasks = card(f'''<ul class="stack-list">
  <li class="media-row"><span class="form-check mb-0"><input class="form-check-input" type="checkbox" id="crm-t1" aria-label="Complete task"></span>
    <div class="media-row-main"><div class="media-row-title">Send the Northwind security packet</div>
    <div class="media-row-sub">Due today · Dana Reyes</div></div><div class="media-row-end">{badge("High", "danger")}</div></li>
  <li class="media-row"><span class="form-check mb-0"><input class="form-check-input" type="checkbox" id="crm-t2" aria-label="Complete task"></span>
    <div class="media-row-main"><div class="media-row-title">Follow up with Helix on pricing</div>
    <div class="media-row-sub">Due tomorrow · Marcus Bell</div></div><div class="media-row-end">{badge("Medium", "warning")}</div></li>
  <li class="media-row"><span class="form-check mb-0"><input class="form-check-input" type="checkbox" id="crm-t3" aria-label="Complete task"></span>
    <div class="media-row-main"><div class="media-row-title">Schedule Corvus technical review</div>
    <div class="media-row-sub">Due Friday · Ines Costa</div></div><div class="media-row-end">{badge("Low", "")}</div></li>
</ul>''', title="My tasks", sub="Next three days")

    return f'''{head("CRM", "Leads, pipeline and the work in front of the team.",
                     actions=f"{btn('Import leads', variant='outline-secondary', icon='bi-upload')} {btn('New deal', icon='bi-plus-lg')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([pipeline, stages], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([deals, tasks], ["col-12 col-xl-7", "col-12 col-xl-5"])}
</div>'''


def finance(head):
    metrics = grid([
        metric("Balance", "$0", note="Across 3 accounts", icon="bi-wallet2",
               count_to="1284300", prefix="$", compact=True),
        metric("Income", "$0", delta="7.2%", dir_="up", note="This month", icon="bi-arrow-down-left",
               count_to="482100", prefix="$", compact=True),
        metric("Expenses", "$0", delta="2.8%", dir_="up", note="This month", icon="bi-arrow-up-right",
               count_to="318400", prefix="$", compact=True),
        metric("Net margin", "0", delta="1.9pt", dir_="up", note="Trailing 12 months", icon="bi-percent",
               count_to="34", suffix="%"),
    ], 4)

    cash = chart("chart-cashflow", title="Cash flow",
                 sub="Income against expenses, by month", height="chart-h-lg",
                 actions=_range_picker())

    breakdown = chart("chart-expenses", title="Expenses by category",
                      sub="This month")

    txns = card(f'''<div class="table-wrap">
<table class="table table-hover">
  <caption class="sr-only">Recent transactions</caption>
  <thead><tr><th scope="col">Description</th><th scope="col" class="p-3">Category</th>
    <th scope="col" class="p-2">Date</th><th scope="col" class="text-end">Amount</th></tr></thead>
  <tbody>
    <tr><td>Stripe payout</td><td class="p-3">{badge("Revenue", "success")}</td><td class="p-2 u-muted">04 Sep</td>
        <td class="text-end u-num text-success">+$48,210.00</td></tr>
    <tr><td>AWS — September</td><td class="p-3">{badge("Infrastructure", "info")}</td><td class="p-2 u-muted">03 Sep</td>
        <td class="text-end u-num">−$18,940.00</td></tr>
    <tr><td>Payroll run</td><td class="p-3">{badge("People", "")}</td><td class="p-2 u-muted">01 Sep</td>
        <td class="text-end u-num">−$164,300.00</td></tr>
    <tr><td>Northwind Labs — INV-2214</td><td class="p-3">{badge("Revenue", "success")}</td><td class="p-2 u-muted">29 Aug</td>
        <td class="text-end u-num text-success">+$142,000.00</td></tr>
    <tr><td>Office lease</td><td class="p-3">{badge("Facilities", "")}</td><td class="p-2 u-muted">28 Aug</td>
        <td class="text-end u-num">−$22,000.00</td></tr>
  </tbody></table></div>''', title="Transactions",
                actions=btn("Statement", variant="link", size="xs", href="#"))

    invoices = card(media_rows([
        ('<span class="avatar avatar-square">NW</span>', "Northwind Labs",
         "INV-2214 · due 12 Sep", f'<span class="u-num">$142,000</span> {status("Sent", "info")}'),
        ('<span class="avatar avatar-square">HX</span>', "Helix Systems",
         "INV-2211 · due 06 Sep", f'<span class="u-num">$88,500</span> {status("Overdue", "danger")}'),
        ('<span class="avatar avatar-square">CV</span>', "Corvus Data",
         "INV-2208 · paid", f'<span class="u-num">$64,000</span> {status("Paid", "success")}'),
    ]), title="Invoices", sub="Awaiting payment",
        actions=btn("Open", variant="link", size="xs", href="../e-commerce/invoice-detail.html"))

    return f'''{head("Finance", "Balance, cash flow and the invoices that need chasing.",
                     actions=f"{btn('Export CSV', variant='outline-secondary', icon='bi-filetype-csv')} {btn('New invoice', icon='bi-plus-lg', href='../e-commerce/invoice-detail.html')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([cash, breakdown], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([txns, invoices], ["col-12 col-xl-7", "col-12 col-xl-5"])}
</div>'''


def project(head):
    metrics = grid([
        metric("Active projects", "0", note="4 at risk", icon="bi-diagram-3", count_to="18"),
        metric("Open tasks", "0", delta="12%", dir_="down", note="Burned down this sprint",
               icon="bi-check2-square", count_to="342"),
        metric("Team load", "0", note="Average across 24 people", icon="bi-people", count_to="78", suffix="%"),
        metric("Due this week", "0", delta="3 overdue", dir_="down", note="Needs attention",
               icon="bi-calendar-event", count_to="27"),
    ], 4)

    burndown = chart("chart-burndown", title="Sprint burndown",
                     sub="Remaining points against the ideal line", height="chart-h-lg")

    projects = card(f'''<ul class="stack-list">
  <li class="media-row"><span class="avatar avatar-square avatar-primary">AT</span>
    <div class="media-row-main"><div class="media-row-title">Atlas — billing rewrite</div>
      <div class="media-row-sub">Due 24 Sep · 12 open tasks</div>
      {progress(72)}</div>
    <div class="media-row-end">{status("On track", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square">MR</span>
    <div class="media-row-main"><div class="media-row-title">Meridian — mobile app</div>
      <div class="media-row-sub">Due 08 Oct · 31 open tasks</div>
      {progress(44)}</div>
    <div class="media-row-end">{status("At risk", "warning")}</div></li>
  <li class="media-row"><span class="avatar avatar-square">NB</span>
    <div class="media-row-main"><div class="media-row-title">Nimbus — data pipeline</div>
      <div class="media-row-sub">Due 15 Sep · 6 open tasks</div>
      {progress(91)}</div>
    <div class="media-row-end">{status("On track", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square">VX</span>
    <div class="media-row-main"><div class="media-row-title">Vertex — compliance audit</div>
      <div class="media-row-sub">Overdue by 4 days · 9 open tasks</div>
      {progress(38, tone="danger")}</div>
    <div class="media-row-end">{status("Blocked", "danger")}</div></li>
</ul>''', title="Projects", sub="Sorted by due date",
                    actions=btn("All projects", variant="link", size="xs", href="#"))

    kanban_summary = card(f'''<div class="grid-cards grid-4">
  <div class="bordered p-3 text-center"><div class="metric-value" style="font-size:var(--fs-2xl)">64</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">Backlog</div></div>
  <div class="bordered p-3 text-center"><div class="metric-value" style="font-size:var(--fs-2xl)">28</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">In progress</div></div>
  <div class="bordered p-3 text-center"><div class="metric-value" style="font-size:var(--fs-2xl)">15</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">In review</div></div>
  <div class="bordered p-3 text-center"><div class="metric-value" style="font-size:var(--fs-2xl)">112</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">Done</div></div>
</div>''', title="Board summary", sub="Current sprint",
                          actions=btn("Open board", variant="link", size="xs", href="../applications/kanban.html"))

    team = card(media_rows([
        (avatar("DR", cls="avatar-primary", status="online"), "Dana Reyes", "6 tasks · 2 due today", progress(88)),
        (avatar("MB", status="online"), "Marcus Bell", "4 tasks · 1 due today", progress(62)),
        (avatar("IC", status="away"), "Ines Costa", "9 tasks · 3 overdue", progress(96, tone="danger")),
        (avatar("TV", status="offline"), "Tomás Vidal", "2 tasks", progress(31)),
    ]), title="Team load", sub="Assigned work this sprint")

    activity = card(timeline([
        ("bi-check2", "success", "Ines closed “Reconcile invoice totals”", "Atlas — billing rewrite", "20 minutes ago"),
        ("bi-arrow-repeat", "info", "Marcus moved 3 tasks to In review", "Meridian — mobile app", "1 hour ago"),
        ("bi-flag", "warning", "Vertex — compliance audit marked blocked", "Waiting on the external auditor",
         "yesterday"),
    ]), title="Activity")

    return f'''{head("Projects", "Delivery status across every active project.",
                     actions=f"{btn('Board', variant='outline-secondary', icon='bi-kanban', href='../applications/kanban.html')} {btn('New project', icon='bi-plus-lg')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([burndown, kanban_summary], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([projects, team], ["col-12 col-xl-7", "col-12 col-xl-5"])}
</div>
<div class="mt-3 mt-xl-4">
{row([activity], ["col-12 col-xl-7"])}
</div>'''


def ai(head):
    """The showcase dashboard. The hero is a live neural-network canvas rather
    than another big number, because this page has to argue that the system can
    carry a genuinely visual product."""

    hero = f'''<section class="card card-accent overflow-hidden">
  <div class="card-body position-relative card-fill">
    <div class="d-flex flex-wrap align-items-start gap-3 mb-3">
      <div>
        <h2 class="h6 mb-1">Inference network</h2>
        <p class="card-title-sub mb-0">Live routing across 6 serving nodes</p>
      </div>
      <div class="ms-auto d-flex align-items-center gap-3">
        <span class="status is-success">All nodes healthy</span>
        <span class="u-mono u-subtle" style="font-size:var(--fs-xs)">p99 148ms</span>
      </div>
    </div>
    <div class="chart-box chart-h-lg chart-fill">
      <canvas id="neural-net" aria-label="Animated diagram of inference requests routing between serving nodes"
              role="img"></canvas>
    </div>
  </div>
</section>'''

    metrics = grid([
        metric("Inference requests", "0", delta="18.2%", dir_="up", note="Last 24 hours",
               icon="bi-cpu", spark="30,36,34,42,48,45,52,58,56,64,70,74",
               count_to="4820000", compact=True),
        metric("Avg. latency", "0", delta="12ms", dir_="down", note="p50 across models",
               icon="bi-speedometer2", spark="60,58,55,52,54,50,47,46,44,42,41,38",
               count_to="86", suffix="ms"),
        metric("GPU utilisation", "0", delta="6pt", dir_="up", note="8× A100 cluster",
               icon="bi-gpu-card", spark="52,55,58,62,60,68,72,70,76,80,78,82",
               count_to="74", suffix="%"),
        metric("Error rate", "0", delta="0.04pt", dir_="down", note="5xx from serving",
               icon="bi-exclamation-octagon", spark="18,16,17,14,13,14,11,10,9,8,8,6",
               count_to="0.12", suffix="%"),
    ], 4)

    training = chart("chart-training", title="Training run — atlas-7b-instruct",
                     sub="Loss and accuracy over 40 epochs", height="chart-h-lg",
                     legend='''<div class="chart-legend">
  <span class="chart-legend-item"><span class="chart-legend-swatch" data-legend="0"></span>Training loss</span>
  <span class="chart-legend-item"><span class="chart-legend-swatch" data-legend="1"></span>Validation accuracy</span>
</div>''')

    models = card(f'''<ul class="stack-list">
  <li class="media-row"><span class="avatar avatar-square avatar-primary"><i class="bi bi-box" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title u-mono">atlas-7b-instruct</div>
      <div class="media-row-sub">v4.2 · 2.1M requests today</div></div>
    <div class="media-row-end">{status("Serving", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title u-mono">meridian-embed-v2</div>
      <div class="media-row-sub">v2.0 · 1.6M requests today</div></div>
    <div class="media-row-end">{status("Serving", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title u-mono">nimbus-rerank-sm</div>
      <div class="media-row-sub">v1.4 · canary at 5%</div></div>
    <div class="media-row-end">{status("Canary", "warning")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title u-mono">vertex-vision-b</div>
      <div class="media-row-sub">v0.9 · training</div></div>
    <div class="media-row-end">{status("Training", "info")}</div></li>
</ul>''', title="Models", sub="Deployed and in flight",
                  actions=btn("Registry", variant="link", size="xs", href="#"))

    gpus = card(f'''<div class="d-flex align-items-center gap-4 flex-wrap">
  {gauge(74, "GPU utilisation", "Cluster")}
  <div class="flex-fill" style="min-width:200px">
    {progress(92, label="node-a1")}
    {progress(88, label="node-a2")}
    {progress(71, label="node-b1")}
    {progress(64, label="node-b2")}
    {progress(48, label="node-c1")}
  </div>
</div>''', title="GPU utilisation", sub="Per serving node")

    datasets = card(ranked([
        ("common-crawl-filtered", 4200, "4.2 TB"),
        ("internal-docs-2026", 1800, "1.8 TB"),
        ("code-permissive", 940, "940 GB"),
        ("eval-harness-v3", 120, "120 GB"),
    ]), title="Datasets", sub="By size")

    jobs = card(f'''<div class="table-wrap">
<table class="table table-hover">
  <caption class="sr-only">Training jobs</caption>
  <thead><tr><th scope="col">Job</th><th scope="col" class="p-3">Model</th>
    <th scope="col" class="p-2">GPUs</th><th scope="col">Progress</th><th scope="col">Status</th></tr></thead>
  <tbody>
    <tr><td class="u-mono">job-8841</td><td class="p-3 u-mono">vertex-vision-b</td><td class="p-2 u-num">8</td>
        <td style="min-width:140px">{progress(64)}</td><td>{status("Running", "info")}</td></tr>
    <tr><td class="u-mono">job-8836</td><td class="p-3 u-mono">atlas-7b-instruct</td><td class="p-2 u-num">16</td>
        <td style="min-width:140px">{progress(100, tone="success")}</td><td>{status("Complete", "success")}</td></tr>
    <tr><td class="u-mono">job-8834</td><td class="p-3 u-mono">nimbus-rerank-sm</td><td class="p-2 u-num">4</td>
        <td style="min-width:140px">{progress(28, tone="danger")}</td><td>{status("Failed", "danger")}</td></tr>
  </tbody></table></div>''', title="Training jobs",
                actions=btn("All jobs", variant="link", size="xs", href="#"))

    return f'''{head("AI platform", "Inference, training and the health of the serving cluster.",
                     actions=f"{btn('Logs', variant='outline-secondary', icon='bi-terminal')} {btn('Deploy model', icon='bi-rocket-takeoff')}")}
{metrics}
<div class="mt-3 mt-xl-4">
{row([hero, models], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([training, gpus], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>
<div class="mt-3 mt-xl-4">
{row([jobs, datasets], ["col-12 col-xl-8", "col-12 col-xl-4"])}
</div>'''
