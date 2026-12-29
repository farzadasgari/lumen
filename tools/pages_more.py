from parts import (avatar, badge, btn, card, chart, datatable, demo, empty,
                   field, gauge, grid, icon_btn, media_rows, metric, progress,
                   ranked, row, row_check, section, status, table, tabs,
                   theme_swatches, timeline)


def task_list(head):
    tasks = [
        ("Ship the 4.2 canary to 100%", "ATL-120", "DR", "High", "danger", "Today", "In progress", "info", True),
        ("Rewrite the invoice totals calculation", "ATL-118", "IC", "High", "danger", "Tomorrow", "In progress", "info",
         False),
        ("Search latency postmortem", "OPS-19", "TV", "Medium", "warning", "Friday", "In review", "warning", False),
        ("Mobile table strategy for orders", "DS-38", "AB", "Medium", "warning", "12 Sep", "In progress", "info",
         False),
        ("Audit colour contrast in neon light", "DS-42", "AB", "Low", "", "18 Sep", "Backlog", "", False),
        ("Replace the legacy CSV export", "ATL-101", "TV", "Low", "", "24 Sep", "Backlog", "", False),
        ("Helix pricing proposal", "CRM-77", "MB", "Medium", "warning", "10 Sep", "In review", "warning", False),
        ("Reconcile invoice totals", "ATL-114", "IC", "High", "danger", "Done", "Done", "success", True),
        ("Nightly backup verification", "OPS-12", "SY", "Low", "", "Done", "Done", "success", True),
        ("Rotate production API key", "OPS-22", "DR", "High", "danger", "Done", "Done", "success", True),
    ]
    body = ""
    for title, ref, who, prio, ptone, due, st, stone, done in tasks:
        body += f'''<tr data-status="{st.lower().replace(' ', '-')}">
  {row_check(title)}
  <td data-sort="{title}">
    <div class="d-flex align-items-center gap-2">
      <input class="form-check-input" type="checkbox" {"checked" if done else ""}
             aria-label="Mark “{title}” complete">
      <span class="fw-medium{' u-muted' if done else ''}">{title}</span>
    </div>
  </td>
  <td class="p-2 u-mono">{ref}</td>
  <td class="p-3">{avatar(who, cls="avatar-xs")}</td>
  <td>{badge(prio, ptone)}</td>
  <td class="p-2 u-muted">{due}</td>
  <td>{status(st, stone)}</td>
</tr>'''

    return f'''{head("Task list", "The same board, as a list you can sort and filter.",
                     actions=f'{btn("Board view", variant="outline-secondary", icon="bi-kanban", href="kanban.html")} '
                             f'{btn("New task", icon="bi-plus-lg")}')}
{grid([
        metric("Open", "0", note="Assigned across the team", icon="bi-check2-square", count_to="342"),
        metric("Due this week", "0", delta="3 overdue", dir_="down", note="Needs attention",
               icon="bi-calendar-event", count_to="27"),
        metric("In review", "0", note="Waiting on a second pair of eyes", icon="bi-eye", count_to="15"),
        metric("Closed this sprint", "0", delta="18%", dir_="up", note="Ahead of last sprint",
               icon="bi-check-circle", count_to="112"),
    ], 4)}
<div class="mt-3 mt-xl-4">
{datatable(
        tid="tl", page_size=8, table_cls="table-hover t-priority",
        headers=[("Task", True, ""), ("Ref", True, "p-2"), ("Owner", False, "p-3"),
                 ("Priority", True, ""), ("Due", True, "p-2"), ("Status", True, "")],
        body=body,
        filters=[("status", "All statuses",
                  [("backlog", "Backlog"), ("in-progress", "In progress"),
                   ("in-review", "In review"), ("done", "Done")])],
        bulk=[("assign", "Reassign", "outline-secondary"), ("delete", "Delete", "outline-danger")],
        empty_html=empty("bi-check2-circle", "No tasks match",
                         "Try a different filter, or clear the search."),
        caption="Tasks assigned across the team")}
</div>'''


def product_edit(head):
    basics = f'''<div class="row g-3">
  {field("Product name", '<input class="form-control" type="text" value="Atlas Mechanical Keyboard" required data-label="Product name"><div class="invalid-feedback"></div>', required=True)}
  {field("SKU", '<input class="form-control u-mono" type="text" value="ATL-884" required data-label="SKU"><div class="invalid-feedback"></div>', col="col-12 col-md-6", required=True)}
  {field("Barcode", '<input class="form-control u-mono" type="text" value="5391520447112">', col="col-12 col-md-6")}
  {field("Description", '<textarea class="form-control" rows="4">A 75% mechanical board with hot-swappable switches, a machined aluminium case and USB-C passthrough.</textarea>', hint="Shown on the product page and in search results.")}
</div>'''

    pricing = f'''<div class="row g-3">
  {field("Price", '<div class="input-group"><span class="input-group-text">$</span><input class="form-control" type="number" value="189.00" step="0.01" min="0" required data-label="Price"><span class="input-group-text">USD</span></div><div class="invalid-feedback"></div>', col="col-12 col-md-4", required=True)}
  {field("Compare at", '<div class="input-group"><span class="input-group-text">$</span><input class="form-control" type="number" value="219.00" step="0.01"></div>', col="col-12 col-md-4", hint="Shown struck through.")}
  {field("Cost", '<div class="input-group"><span class="input-group-text">$</span><input class="form-control" type="number" value="104.50" step="0.01"></div>', col="col-12 col-md-4", hint="Margin 44.7%.")}
  {field("Tax class", '<select class="form-select"><option>Standard rate (23%)</option><option>Reduced rate (13.5%)</option><option>Zero rated</option></select>', col="col-12 col-md-6")}
  {field("Charge tax", '<div class="form-check form-switch mt-2"><input class="form-check-input" type="checkbox" id="pe-tax" role="switch" checked><label class="form-check-label" for="pe-tax">Collect tax on this product</label></div>', col="col-12 col-md-6")}
</div>'''

    inventory = f'''<div class="row g-3">
  {field("Stock on hand", '<input class="form-control" type="number" value="4" min="0">', col="col-12 col-md-4")}
  {field("Low stock alert at", '<input class="form-control" type="number" value="15" min="0">', col="col-12 col-md-4", hint="Below this we flag it.")}
  {field("Warehouse", '<select class="form-select"><option>Dublin — DUB1</option><option>Rotterdam — RTM2</option></select>', col="col-12 col-md-4")}
  {field("Weight", '<div class="input-group"><input class="form-control" type="number" value="1.1" step="0.01"><span class="input-group-text">kg</span></div>', col="col-12 col-md-4")}
  {field("Track inventory", '<div class="form-check form-switch mt-2"><input class="form-check-input" type="checkbox" id="pe-track" role="switch" checked><label class="form-check-label" for="pe-track">Reduce stock on each sale</label></div>', col="col-12 col-md-8")}
</div>'''

    organise = f'''<div class="row g-3">
  {field("Category", '<select class="form-select"><option>Peripherals</option><option>Audio</option><option>Lighting</option><option>Desk</option></select>')}
  {field("Tags", '''<div class="tag-field">
      <span class="tag-pill">mechanical<button type="button" aria-label="Remove mechanical"><i class="bi bi-x"></i></button></span>
      <span class="tag-pill">hot-swap<button type="button" aria-label="Remove hot-swap"><i class="bi bi-x"></i></button></span>
      <input type="text" placeholder="Add a tag…" aria-label="Add a tag"></div>''')}
  {field("Status", '''<div class="d-flex flex-wrap gap-3 mt-1">
      <div class="form-check"><input class="form-check-input" type="radio" name="pe-st" id="pe-pub" checked><label class="form-check-label" for="pe-pub">Published</label></div>
      <div class="form-check"><input class="form-check-input" type="radio" name="pe-st" id="pe-draft"><label class="form-check-label" for="pe-draft">Draft</label></div>
      <div class="form-check"><input class="form-check-input" type="radio" name="pe-st" id="pe-arch"><label class="form-check-label" for="pe-arch">Archived</label></div>
    </div>''')}
</div>'''

    media = f'''<label class="dropzone" for="pe-img">
  <i class="bi bi-cloud-arrow-up" aria-hidden="true"></i>
  <span class="fw-semibold">Drop product images here</span>
  <span class="u-muted" style="font-size:var(--fs-sm)">PNG or JPG, at least 1200px on the long edge</span>
  <input class="sr-only" type="file" id="pe-img" multiple accept="image/*">
</label>
<ul class="stack-list mt-3" data-file-list></ul>'''

    return f'''{head("Add product", "Create a new item in the catalogue.",
                     actions=f'{btn("Discard", variant="outline-secondary", href="products.html")} '
                             f'{btn("Save product", icon="bi-check-lg", attrs='form="product-form" type="submit"')}')}
<form id="product-form" data-validate data-success-title="Product saved"
      data-success-text="This is a front-end demo, so nothing was sent to a server.">
{row([
        card(basics, title="Basics") + '<div class="mb-3"></div>'
        + card(pricing, title="Pricing") + '<div class="mb-3"></div>'
        + card(inventory, title="Inventory"),
        card(media, title="Images") + '<div class="mb-3"></div>'
        + card(organise, title="Organisation"),
    ], ["col-12 col-xl-7", "col-12 col-xl-5"])}
<div class="d-flex gap-2 mt-3">
  <button class="btn btn-primary" type="submit">Save product</button>
  <a class="btn btn-outline-secondary" href="products.html">Cancel</a>
</div>
</form>'''


def inventory(head):
    items = [
        ("Atlas Mechanical Keyboard", "ATL-884", 4, 15, "DUB1", 189),
        ("Meridian Desk Lamp", "MRD-210", 68, 20, "DUB1", 129),
        ("Cadence Studio Monitor", "CAD-540", 22, 10, "RTM2", 399),
        ("Nimbus USB-C Dock", "NIM-201", 11, 15, "DUB1", 89),
        ("Vertex Laptop Stand", "VTX-045", 0, 12, "RTM2", 59),
        ("Halcyon Noise Filter", "HAL-330", 34, 10, "DUB1", 249),
        ("Orbit Cable Tray", "ORB-118", 120, 30, "RTM2", 39),
        ("Lumen Key Switch Set", "LUM-006", 240, 50, "DUB1", 24),
    ]
    body = ""
    for name, sku, qty, low, wh, price in items:
        state = "out" if qty == 0 else ("low" if qty < low else "in")
        pill = (status("Out of stock", "danger") if state == "out"
                else status("Low stock", "warning") if state == "low"
        else status("In stock", "success"))
        pct = min(100, round(qty / max(low * 3, 1) * 100))
        tone = "danger" if state == "out" else ("warning" if state == "low" else "")
        body += f'''<tr data-status="{state}">
  {row_check(name)}
  <td data-sort="{name}"><span class="fw-medium">{name}</span></td>
  <td class="p-2 u-mono">{sku}</td>
  <td class="p-3">{badge(wh, "")}</td>
  <td class="u-num" data-sort="{qty}">{qty}</td>
  <td class="p-2 u-num u-muted">{low}</td>
  <td style="min-width:120px">{progress(pct, tone=tone, label="")}</td>
  <td>{pill}</td>
</tr>'''

    return f'''{head("Inventory", "Stock on hand, by warehouse.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} '
                             f'{btn("Receive stock", icon="bi-box-arrow-in-down")}')}
{grid([
        metric("Units in stock", "0", note="Across 2 warehouses", icon="bi-boxes", count_to="499"),
        metric("Below reorder point", "0", delta="2 since Monday", dir_="down", note="Needs a purchase order",
               icon="bi-exclamation-triangle", count_to="3"),
        metric("Out of stock", "0", note="Losing sales now", icon="bi-x-octagon", count_to="1"),
        metric("Stock value", "$0", note="At cost", icon="bi-safe", count_to="128400", prefix="$", compact=True),
    ], 4)}
<div class="mt-3 mt-xl-4">
{datatable(
        tid="inv", page_size=8,
        headers=[("Product", True, ""), ("SKU", True, "p-2"), ("Warehouse", True, "p-3"),
                 ("On hand", True, ""), ("Reorder at", True, "p-2"),
                 ("Level", False, ""), ("Status", True, "")],
        body=body,
        filters=[("status", "All stock levels",
                  [("in", "In stock"), ("low", "Low stock"), ("out", "Out of stock")])],
        bulk=[("order", "Create purchase order", "outline-secondary"),
              ("export", "Export", "outline-secondary")],
        empty_html=empty("bi-boxes", "Nothing matches", "Try a different search or filter."),
        caption="Stock on hand by product and warehouse")}
</div>'''


def order_detail(head):
    lines = [
        ("Atlas Mechanical Keyboard", "ATL-884", 1, "189.00"),
        ("Lumen Key Switch Set", "LUM-006", 2, "48.00"),
        ("Orbit Cable Tray", "ORB-118", 1, "39.00"),
    ]
    trs = "".join(f'''<tr>
  <td data-label="Item"><span class="fw-medium">{n}</span><br>
    <span class="u-mono u-subtle" style="font-size:var(--fs-xs)">{s}</span></td>
  <td data-label="Qty" class="text-center u-num">{q}</td>
  <td data-label="Amount" class="text-end u-num">${a}</td>
</tr>''' for n, s, q, a in lines)

    items = card(f'''<div class="table-wrap"><table class="table t-stack">
  <caption class="sr-only">Items in this order</caption>
  <thead><tr><th scope="col">Item</th><th scope="col" class="text-center">Qty</th>
    <th scope="col" class="text-end">Amount</th></tr></thead>
  <tbody>{trs}</tbody></table></div>
<div class="invoice-totals mt-3">
  <div class="invoice-total-row"><span>Subtotal</span><span class="u-num">$276.00</span></div>
  <div class="invoice-total-row"><span>Shipping</span><span class="u-num">$8.00</span></div>
  <div class="invoice-total-row is-grand"><span>Total paid</span><span class="u-num">$284.00</span></div>
</div>''', title="Items", sub="3 items · 4 units")

    progress_card = card(f'''<ol class="steps mb-0">
  <li class="step is-done"><span class="step-label">Placed</span></li>
  <li class="step is-done"><span class="step-label">Paid</span></li>
  <li class="step is-active"><span class="step-label">Packed</span></li>
  <li class="step"><span class="step-label">Shipped</span></li>
  <li class="step"><span class="step-label">Delivered</span></li>
</ol>''', title="Fulfilment")

    customer = card(f'''<div class="d-flex align-items-center gap-3 mb-3">
  {avatar("PR", cls="avatar-lg avatar-primary")}
  <div><div class="fw-semibold">Priya Raman</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">priya@example.com</div></div>
</div>
<div class="detail-grid">
  <div class="detail-item"><div class="k">Customer since</div><div class="v">March 2024</div></div>
  <div class="detail-item"><div class="k">Orders</div><div class="v u-num">14</div></div>
  <div class="detail-item"><div class="k">Lifetime value</div><div class="v u-num">$2,940</div></div>
</div>
<hr class="my-3">
<p class="invoice-party-label">Shipping address</p>
<p class="u-muted mb-3" style="font-size:var(--fs-sm)">12 Pearse Street<br>Dublin 2, D02 KX88<br>Ireland</p>
<p class="invoice-party-label">Billing address</p>
<p class="u-muted mb-0" style="font-size:var(--fs-sm)">Same as shipping</p>''', title="Customer")

    payment = card(f'''<div class="detail-grid">
  <div class="detail-item"><div class="k">Method</div><div class="v">Visa ending 4242</div></div>
  <div class="detail-item"><div class="k">Authorised</div><div class="v">04 Sep, 09:24</div></div>
  <div class="detail-item"><div class="k">Captured</div><div class="v">04 Sep, 09:24</div></div>
  <div class="detail-item"><span class="u-muted">Reference</span><span class="u-mono">ch_3PqL2x</span></div>
</div>
<div class="d-flex gap-2 mt-3">
  {btn("Refund", variant="outline-danger", size="sm", icon="bi-arrow-counterclockwise")}
  {btn("Receipt", variant="outline-secondary", size="sm", icon="bi-receipt")}
</div>''', title="Payment")

    history = card(timeline([
        ("bi-box-seam", "info", "Order packed", "Picked at DUB1 by Lars Kohl.", "Today, 11:02"),
        ("bi-credit-card", "success", "Payment captured", "$284.00 on Visa ending 4242.", "Today, 09:24"),
        ("bi-bag-check", "primary", "Order placed", "Through the storefront checkout.", "Today, 09:24"),
    ]), title="History")

    return f'''{head("Order #48210", "Placed 4 September 2026 by Priya Raman",
                     actions=f'{btn("Back to orders", variant="outline-secondary", icon="bi-arrow-left", href="orders.html")} '
                             f'{btn("Print packing slip", variant="outline-secondary", icon="bi-printer", attrs='data-action="print"')} '
                             f'{btn("Mark shipped", icon="bi-truck")}')}
<div class="d-flex flex-wrap gap-2 mb-3">
  {status("Paid", "success")}{status("Packed", "info")}{badge("Express shipping", "")}
</div>
{row([progress_card + '<div class="mb-3"></div>' + items + '<div class="mb-3"></div>' + history,
      customer + '<div class="mb-3"></div>' + payment],
     ["col-12 col-xl-8", "col-12 col-xl-4"])}'''


def customers(head):
    people = [
        ("PR", "Priya Raman", "priya@example.com", "Dublin, IE", 14, "2,940", "active"),
        ("MB", "Marcus Bell", "marcus@example.com", "London, UK", 8, "1,180", "active"),
        ("IC", "Ines Costa", "ines@example.com", "Lisbon, PT", 22, "6,410", "vip"),
        ("TV", "Tomás Vidal", "tomas@example.com", "Madrid, ES", 3, "412", "active"),
        ("AB", "Aoife Byrne", "aoife@example.com", "Cork, IE", 11, "2,120", "active"),
        ("MK", "Mei Kwan", "mei@example.com", "Singapore, SG", 31, "9,840", "vip"),
        ("LK", "Lars Kohl", "lars@example.com", "Berlin, DE", 1, "118", "new"),
        ("SN", "Sofia Nunes", "sofia@example.com", "Porto, PT", 6, "884", "active"),
    ]
    tone = {"active": "success", "vip": "primary", "new": "info"}
    body = ""
    for init, name, email, loc, orders, ltv, seg in people:
        body += f'''<tr data-status="{seg}">
  {row_check(name)}
  <td data-sort="{name}"><div class="d-flex align-items-center gap-2">{avatar(init, cls="avatar-sm")}
    <span><span class="fw-medium d-block">{name}</span>
    <span class="u-subtle" style="font-size:var(--fs-xs)">{loc}</span></span></div></td>
  <td class="p-2"><a href="mailto:{email}">{email}</a></td>
  <td class="u-num p-3" data-sort="{orders}">{orders}</td>
  <td class="u-num" data-sort="{ltv.replace(',', '')}">${ltv}</td>
  <td>{badge(seg.upper() if seg == "vip" else seg.capitalize(), tone[seg])}</td>
</tr>'''

    return f'''{head("Customers", "Everyone who has bought something.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} '
                             f'{btn("Add customer", icon="bi-person-plus")}')}
{grid([
        metric("Customers", "0", delta="4.4%", dir_="up", note="All time", icon="bi-people", count_to="1642"),
        metric("New this month", "0", delta="12%", dir_="up", note="First purchase", icon="bi-person-plus",
               count_to="184"),
        metric("Repeat rate", "0", delta="1.8pt", dir_="up", note="Bought more than once",
               icon="bi-arrow-repeat", count_to="38", suffix="%"),
        metric("Avg. lifetime value", "$0", delta="6.1%", dir_="up", note="Per customer",
               icon="bi-gem", count_to="412", prefix="$"),
    ], 4)}
<div class="mt-3 mt-xl-4">
{datatable(
        tid="cust", page_size=8,
        headers=[("Customer", True, ""), ("Email", True, "p-2"), ("Orders", True, "p-3"),
                 ("Lifetime value", True, ""), ("Segment", True, "")],
        body=body,
        filters=[("status", "All segments",
                  [("vip", "VIP"), ("active", "Active"), ("new", "New")])],
        bulk=[("email", "Email selected", "outline-secondary"), ("export", "Export", "outline-secondary")],
        empty_html=empty("bi-people", "No customers match", "Try a shorter search term."),
        caption="Customers by order count and lifetime value")}
</div>'''


def invoices(head):
    data = [
        ("INV-2214", "Northwind Labs", "29 Aug 2026", "12 Sep 2026", "142,000.00", "Sent", "info"),
        ("INV-2211", "Helix Systems", "22 Aug 2026", "06 Sep 2026", "88,500.00", "Overdue", "danger"),
        ("INV-2208", "Corvus Data", "18 Aug 2026", "01 Sep 2026", "64,000.00", "Paid", "success"),
        ("INV-2204", "Brightline", "11 Aug 2026", "25 Aug 2026", "21,400.00", "Paid", "success"),
        ("INV-2198", "Northwind Labs", "29 Jul 2026", "12 Aug 2026", "7,192.00", "Paid", "success"),
        ("INV-2192", "Meridian Co", "24 Jul 2026", "07 Aug 2026", "12,800.00", "Paid", "success"),
        ("INV-2187", "Helix Systems", "18 Jul 2026", "01 Aug 2026", "88,500.00", "Paid", "success"),
        ("INV-2181", "Corvus Data", "29 Jun 2026", "13 Jul 2026", "6,844.00", "Draft", ""),
    ]
    body = ""
    for ref, who, issued, due, amt, st, tone in data:
        body += f'''<tr data-status="{st.lower()}">
  {row_check("invoice " + ref)}
  <td><a href="invoice-detail.html" class="u-mono fw-medium">{ref}</a></td>
  <td class="p-1">{who}</td>
  <td class="p-3 u-muted">{issued}</td>
  <td class="p-2 u-muted">{due}</td>
  <td class="u-num" data-sort="{amt.replace(',', '')}">${amt}</td>
  <td>{status(st, tone)}</td>
</tr>'''

    return f'''{head("Invoices", "Everything billed, paid and outstanding.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} '
                             f'{btn("New invoice", icon="bi-plus-lg", href="invoice-detail.html")}')}
{grid([
        metric("Outstanding", "$0", note="Not yet paid", icon="bi-hourglass-split",
               count_to="230500", prefix="$", compact=True),
        metric("Overdue", "$0", delta="1 invoice", dir_="down", note="Past the due date",
               icon="bi-exclamation-triangle", count_to="88500", prefix="$", compact=True),
        metric("Paid this quarter", "$0", delta="11.2%", dir_="up", note="Collected",
               icon="bi-check-circle", count_to="642400", prefix="$", compact=True),
        metric("Avg. days to pay", "0", delta="2 days", dir_="down", note="Faster than last quarter",
               icon="bi-calendar-check", count_to="19"),
    ], 4)}
<div class="mt-3 mt-xl-4">
{datatable(
        tid="inv2", page_size=8, table_cls="table-hover t-priority",
        headers=[("Invoice", True, ""), ("Customer", True, "p-1"), ("Issued", True, "p-3"),
                 ("Due", True, "p-2"), ("Amount", True, ""), ("Status", True, "")],
        body=body,
        filters=[("status", "All statuses",
                  [("paid", "Paid"), ("sent", "Sent"), ("overdue", "Overdue"), ("draft", "Draft")])],
        bulk=[("remind", "Send reminder", "outline-secondary"), ("export", "Export", "outline-secondary")],
        empty_html=empty("bi-file-earmark-text", "No invoices match",
                         "Try a different status filter."),
        caption="Invoices by customer and status")}
</div>'''


def teams(head):
    def team_card(name, purpose, members, lead, count, tone):
        stack = ('<div class="avatar-stack">' + "".join(avatar(m, cls="avatar-sm") for m in members)
                 + (f'<span class="avatar avatar-sm avatar-more">+{count - len(members)}</span>'
                    if count > len(members) else "") + '</div>')
        return card(f'''<div class="d-flex align-items-start gap-3 mb-3">
  <span class="metric-icon"><i class="bi bi-diagram-3" aria-hidden="true"></i></span>
  <div class="flex-fill">
    <h3 class="h6 mb-1">{name}</h3>
    <p class="u-muted mb-0" style="font-size:var(--fs-sm)">{purpose}</p>
  </div>
  {badge(f"{count} people", tone)}
</div>
{stack}
<div class="detail-item mt-3"><div class="k">Lead</div><div class="v">{lead}</div></div>
<div class="d-flex gap-2 mt-3">
  {btn("View team", variant="outline-secondary", size="sm")}
  {btn("Invite", variant="ghost", size="sm", icon="bi-person-plus")}
</div>''')

    cards = grid([
        team_card("Platform", "Billing infrastructure and anything that pages people at night.",
                  ["FA", "DR", "TV", "IC"], "Farah Adler", 12, "primary"),
        team_card("Design", "The design system, and every surface a customer touches.",
                  ["AB", "MK", "SN"], "Aoife Byrne", 7, ""),
        team_card("Revenue", "Sales, renewals and the pipeline behind them.",
                  ["MB", "PR", "LK"], "Marcus Bell", 18, ""),
        team_card("Support", "First response, escalations and the status page.",
                  ["OB", "EL", "RH"], "Omar Baraka", 9, ""),
    ], 2)

    invites = card(f'''<ul class="stack-list">
  <li class="media-row">{avatar("JW", cls="avatar-sm")}
    <div class="media-row-main"><div class="media-row-title">jonas@acme.dev</div>
      <div class="media-row-sub">Platform · Member · sent 2 days ago</div></div>
    <div class="media-row-end d-flex gap-1">
      {btn("Resend", variant="ghost", size="xs")}{icon_btn("bi-x", "Cancel this invitation")}</div></li>
  <li class="media-row">{avatar("CN", cls="avatar-sm")}
    <div class="media-row-main"><div class="media-row-title">clara@acme.dev</div>
      <div class="media-row-sub">Design · Admin · sent 5 days ago</div></div>
    <div class="media-row-end d-flex gap-1">
      {btn("Resend", variant="ghost", size="xs")}{icon_btn("bi-x", "Cancel this invitation")}</div></li>
</ul>''', title="Pending invitations", sub="Invitations expire after seven days")

    activity = card(timeline([
        ("bi-person-plus", "success", "Mei Kwan joined Design", "Invited by Aoife Byrne.", "2 hours ago"),
        ("bi-arrow-left-right", "info", "Tomás Vidal moved to Platform", "From Support.", "Yesterday"),
        ("bi-shield-check", "primary", "Revenue team granted Billing access",
         "Approved by Farah Adler.", "3 days ago"),
    ]), title="Team activity")

    return f'''{head("Teams", "How the workspace is organised.",
                     actions=f'{btn("Invite people", variant="outline-secondary", icon="bi-person-plus")} '
                             f'{btn("New team", icon="bi-plus-lg")}')}
{cards}
<div class="mt-3 mt-xl-4">{row([invites, activity], ["col-12 col-xl-6", "col-12 col-xl-6"])}</div>'''


def wizard(head):
    step_nav = '''<ol class="steps mb-4">
  <li class="step is-done"><span class="step-label">Account</span></li>
  <li class="step is-active"><span class="step-label">Workspace</span></li>
  <li class="step"><span class="step-label">Invite team</span></li>
  <li class="step"><span class="step-label">Finish</span></li>
</ol>'''

    body = f'''{step_nav}
<div class="mb-4">
  <h2 class="h5 mb-1">Set up your workspace</h2>
  <p class="u-muted mb-0">You can change any of this later in Settings.</p>
</div>
<form data-validate data-success-title="Workspace created" class="row g-3">
  {field("Workspace name", '<input class="form-control form-control-lg" type="text" value="Acme Cloud" required data-label="Workspace name"><div class="invalid-feedback"></div>', required=True)}
  {field("Workspace URL", '<div class="input-group"><span class="input-group-text">lumen.dev/</span><input class="form-control" type="text" value="acme-cloud" pattern="[a-z0-9-]{3,}" data-pattern-message="Use lower-case letters, numbers and hyphens only."></div><div class="invalid-feedback"></div>', hint="This appears in every link you share.")}
  {field("What will you use this for?", '''<div class="row g-2 mt-1">
      <div class="col-12 col-md-4"><label class="option-card"><input class="form-check-input" type="radio" name="wz-use" checked>
        <span class="option-card-text"><span class="option-card-title">Engineering</span>
        <span class="u-muted">Deploys and incidents</span></span></label></div>
      <div class="col-12 col-md-4"><label class="option-card"><input class="form-check-input" type="radio" name="wz-use">
        <span class="option-card-text"><span class="option-card-title">Commerce</span>
        <span class="u-muted">Orders and stock</span></span></label></div>
      <div class="col-12 col-md-4"><label class="option-card"><input class="form-check-input" type="radio" name="wz-use">
        <span class="option-card-text"><span class="option-card-title">Finance</span>
        <span class="u-muted">Invoices and cash flow</span></span></label></div>
    </div>''')}
  {field("Region", '<select class="form-select"><option>eu-west-1 · Ireland</option><option>us-east-1 · Virginia</option><option>ap-southeast-1 · Singapore</option></select>', col="col-12 col-md-6", hint="Where your data is stored. This cannot be changed later.")}
  {field("Time zone", '<select class="form-select"><option>Europe/Dublin</option><option>UTC</option><option>America/New_York</option></select>', col="col-12 col-md-6")}
  <div class="col-12 d-flex gap-2 mt-4">
    <button class="btn btn-outline-secondary" type="button"><i class="bi bi-arrow-left" aria-hidden="true"></i>Back</button>
    <button class="btn btn-primary ms-auto" type="submit">Continue<i class="bi bi-arrow-right" aria-hidden="true"></i></button>
  </div>
</form>'''

    notes = card('''<p class="u-muted">A wizard is the right pattern when the steps are genuinely
   sequential and each one narrows what the next asks. It is the wrong pattern for a settings page,
   where people arrive knowing which single field they came to change.</p>
<ul class="stack-list" style="font-size:var(--fs-sm)">
  <li class="media-row"><i class="bi bi-check2 text-success nav-icon" aria-hidden="true"></i>
    <div class="media-row-main">Completed steps stay clickable, so going back costs nothing.</div></li>
  <li class="media-row"><i class="bi bi-check2 text-success nav-icon" aria-hidden="true"></i>
    <div class="media-row-main">Each step validates on its own, so a mistake surfaces immediately
      rather than at the end.</div></li>
  <li class="media-row"><i class="bi bi-check2 text-success nav-icon" aria-hidden="true"></i>
    <div class="media-row-main">The irreversible choice is labelled as irreversible, at the moment
      it is made.</div></li>
</ul>''', title="When to use a wizard")

    return f'''{head("Multi-step wizard", "A sequential form, one decision at a time.")}
{row([card(body), notes], ["col-12 col-xl-8", "col-12 col-xl-4"])}'''


def appearance(head):
    return f'''{head("Appearance", "How this interface looks, for you.")}
<div class="alert alert-info" role="alert"><i class="bi bi-info-circle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">These settings are yours alone</p>
  <p class="mb-0">Appearance is stored per person in this browser, not per workspace. Nobody else
  sees your choices, and switching them changes nothing for your team.</p></div></div>

{row([
        card(f'''<p class="u-muted mb-3">Ten palettes, each with a full contrast-checked ramp. Pick one and
      the whole system follows — including the charts.</p>
    <div class="swatch-grid">{theme_swatches()}</div>''', title="Colour theme"),
        card(f'''<p class="form-label">Mode</p>
    <div class="seg mb-4" role="group" aria-label="Mode">
      <button type="button" class="seg-btn" data-set="mode" data-value="light">Light</button>
      <button type="button" class="seg-btn" data-set="mode" data-value="dark">Dark</button>
      <button type="button" class="seg-btn" data-set="mode" data-value="system">System</button>
    </div>
    <p class="form-label">Visual style</p>
    <div class="seg mb-2" role="group" aria-label="Visual style">
      <button type="button" class="seg-btn" data-set="style" data-value="standard">Standard</button>
      <button type="button" class="seg-btn" data-set="style" data-value="neon">Neon</button>
    </div>
    <p class="form-hint mb-0">Neon adds luminous edges and lit active states. It keeps the same
       spacing and type, so nothing moves when you switch.</p>''', title="Mode & style"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}

<div class="mt-3">{row([
        card('''<p class="form-label">Sidebar</p>
    <div class="seg mb-4" role="group" aria-label="Sidebar">
      <button type="button" class="seg-btn" data-set="sidebar" data-value="fixed">Fixed</button>
      <button type="button" class="seg-btn" data-set="sidebar" data-value="collapsed">Collapsed</button>
      <button type="button" class="seg-btn" data-set="sidebar" data-value="mini">Mini</button>
      <button type="button" class="seg-btn" data-set="sidebar" data-value="hover">Hover</button>
    </div>
    <p class="form-label">Navbar</p>
    <div class="seg" role="group" aria-label="Navbar">
      <button type="button" class="seg-btn" data-set="navbar" data-value="fixed">Fixed</button>
      <button type="button" class="seg-btn" data-set="navbar" data-value="static">Static</button>
      <button type="button" class="seg-btn" data-set="navbar" data-value="floating">Floating</button>
    </div>''', title="Layout chrome"),
        card('''<p class="form-label">Content width</p>
    <div class="seg mb-4" role="group" aria-label="Content width">
      <button type="button" class="seg-btn" data-set="layout" data-value="fluid">Fluid</button>
      <button type="button" class="seg-btn" data-set="layout" data-value="boxed">Boxed</button>
      <button type="button" class="seg-btn" data-set="layout" data-value="compact">Compact</button>
    </div>
    <p class="form-label">Density</p>
    <div class="seg mb-2" role="group" aria-label="Density">
      <button type="button" class="seg-btn" data-set="density" data-value="comfortable">Comfortable</button>
      <button type="button" class="seg-btn" data-set="density" data-value="compact">Compact</button>
      <button type="button" class="seg-btn" data-set="density" data-value="spacious">Spacious</button>
    </div>
    <p class="form-hint mb-0">Density changes spacing and row height. It never shrinks type, because
       that is how dashboards become unreadable.</p>''', title="Density & width"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}</div>

<div class="mt-3">{card(f'''<p class="form-label">Text direction</p>
<div class="seg mb-3" role="group" aria-label="Text direction">
  <button type="button" class="seg-btn" data-set="dir" data-value="ltr">Left to right</button>
  <button type="button" class="seg-btn" data-set="dir" data-value="rtl">Right to left</button>
</div>
<p class="u-muted mb-3">RTL mirrors the entire layout — sidebar, icons, tables, charts and the
   customizer itself — not just the text alignment.</p>
<div class="d-flex flex-wrap gap-2">
  {btn("Reset to defaults", variant="outline-secondary", icon="bi-arrow-counterclockwise", attrs="data-theme-reset")}
  {btn("Copy this configuration", icon="bi-clipboard", attrs="data-theme-copy")}
</div>''', title="Direction & reset")}</div>'''


def settings_notifications(head):
    events = [
        ("Deploys and releases", True, True, True),
        ("Failed payments", True, True, False),
        ("New team members", False, True, False),
        ("Mentions and comments", True, True, True),
        ("Weekly summary", True, False, False),
        ("Incidents and alerts", True, True, True),
        ("Product announcements", False, True, False),
    ]
    rows_ = "".join(f'''<tr>
  <td data-label="Event">{n}</td>
  <td data-label="Email" class="text-center"><input class="form-check-input" type="checkbox"
      {"checked" if a else ""} aria-label="Email for {n}"></td>
  <td data-label="In-app" class="text-center"><input class="form-check-input" type="checkbox"
      {"checked" if b else ""} aria-label="In-app for {n}"></td>
  <td data-label="Slack" class="text-center"><input class="form-check-input" type="checkbox"
      {"checked" if c else ""} aria-label="Slack for {n}"></td>
</tr>''' for n, a, b, c in events)

    matrix = card(f'''<div class="table-wrap"><table class="table t-stack">
  <caption class="sr-only">Notification preferences by channel</caption>
  <thead><tr><th scope="col">Event</th><th scope="col" class="text-center">Email</th>
    <th scope="col" class="text-center">In-app</th><th scope="col" class="text-center">Slack</th></tr></thead>
  <tbody>{rows_}</tbody></table></div>''', title="What we tell you about",
                  sub="Choose a channel per event")

    quiet = card(f'''<div class="form-check form-switch mb-3">
  <input class="form-check-input" type="checkbox" id="qh" role="switch" checked>
  <label class="form-check-label" for="qh">Pause notifications outside working hours</label>
</div>
<div class="row g-3">
  {field("From", '<input class="form-control" type="time" value="19:00">', col="col-6")}
  {field("Until", '<input class="form-control" type="time" value="08:00">', col="col-6")}
</div>
<p class="form-hint">Incidents and alerts always come through, regardless of this setting —
   an on-call notification that respects quiet hours is not an on-call notification.</p>''',
                 title="Quiet hours")

    digest = card(f'''<p class="form-label">Email digest</p>
<div class="seg mb-3" role="group" aria-label="Digest frequency">
  <button type="button" class="seg-btn">Off</button>
  <button type="button" class="seg-btn active" aria-pressed="true">Daily</button>
  <button type="button" class="seg-btn">Weekly</button>
</div>
<p class="u-muted mb-0" style="font-size:var(--fs-sm)">A digest batches everything that is not urgent
   into one message, which is usually the difference between reading your notifications and
   filtering them into a folder you never open.</p>''', title="Digest")

    return f'''{head("Notification settings", "Which events reach you, and how.",
                     actions=btn("Save changes", icon="bi-check-lg"))}
{row([matrix, quiet + '<div class="mb-3"></div>' + digest],
     ["col-12 col-xl-7", "col-12 col-xl-5"])}'''


def pricing(head):
    def plan(name, price, unit, blurb, features, cta, accent=False, tag=""):
        feats = "".join(f'''<li class="media-row"><i class="bi bi-check2 text-success" aria-hidden="true"></i>
      <div class="media-row-main">{f}</div></li>''' for f in features)
        return card(f'''<div class="d-flex justify-content-between align-items-start mb-2">
  <p class="metric-label mb-0">{name}</p>{tag}</div>
<p class="metric-value mb-1">{price}<small class="u-muted" style="font-size:var(--fs-md)">{unit}</small></p>
<p class="u-muted mb-3">{blurb}</p>
<ul class="stack-list mb-3" style="font-size:var(--fs-sm)">{feats}</ul>
{cta}''', cls="card-accent" if accent else "")

    plans = grid([
        plan("Starter", "$9", "/user/mo", "For small teams finding their feet.",
             ["Up to 10 members", "20 GB storage", "Community support", "1 workspace"],
             btn("Choose Starter", variant="outline-secondary", cls="w-100")),
        plan("Team", "$29", "/user/mo", "For teams that ship together.",
             ["Unlimited members", "200 GB storage", "Priority support",
              "Unlimited workspaces", "Role-based access"],
             btn("Choose Team", cls="w-100"), accent=True, tag=badge("Most popular", "primary")),
        plan("Enterprise", "Custom", "", "SSO, audit logs and a signed DPA.",
             ["Everything in Team", "SAML single sign-on", "Audit logs",
              "99.95% uptime SLA", "Named support engineer"],
             btn("Talk to sales", variant="outline-secondary", cls="w-100")),
    ], 3)

    compare_rows = [
        ("Members", "10", "Unlimited", "Unlimited"),
        ("Storage", "20 GB", "200 GB", "Unlimited"),
        ("Workspaces", "1", "Unlimited", "Unlimited"),
        ("Role-based access", "—", "✓", "✓"),
        ("SAML single sign-on", "—", "—", "✓"),
        ("Audit logs", "—", "—", "✓"),
        ("Uptime SLA", "—", "99.9%", "99.95%"),
        ("Support", "Community", "Priority", "Named engineer"),
    ]
    crows = "".join(f'''<tr><td data-label="Feature">{f}</td>
  <td data-label="Starter" class="text-center">{a}</td>
  <td data-label="Team" class="text-center">{b}</td>
  <td data-label="Enterprise" class="text-center">{c}</td></tr>'''
                    for f, a, b, c in compare_rows)

    faq = '''<div class="accordion" id="pricing-faq">
  <div class="accordion-item"><h3 class="accordion-header">
    <button class="accordion-button" data-bs-toggle="collapse" data-bs-target="#pf1"
            aria-expanded="true" aria-controls="pf1">Can I change plan mid-cycle?</button></h3>
    <div class="accordion-collapse collapse show" id="pf1" data-bs-parent="#pricing-faq">
      <div class="accordion-body">Yes. Upgrades take effect immediately and we bill the difference
        pro rata. Downgrades take effect at the end of the current period.</div></div></div>
  <div class="accordion-item"><h3 class="accordion-header">
    <button class="accordion-button collapsed" data-bs-toggle="collapse" data-bs-target="#pf2"
            aria-expanded="false" aria-controls="pf2">What counts as a member?</button></h3>
    <div class="accordion-collapse collapse" id="pf2" data-bs-parent="#pricing-faq">
      <div class="accordion-body">Anyone who can sign in. Viewers count; pending invitations do not
        until they are accepted.</div></div></div>
  <div class="accordion-item"><h3 class="accordion-header">
    <button class="accordion-button collapsed" data-bs-toggle="collapse" data-bs-target="#pf3"
            aria-expanded="false" aria-controls="pf3">Do you offer annual billing?</button></h3>
    <div class="accordion-collapse collapse" id="pf3" data-bs-parent="#pricing-faq">
      <div class="accordion-body">Annual billing saves two months on Starter and Team. Enterprise is
        annual by default.</div></div></div>
</div>'''

    return f'''{head("Plans & pricing", "Three plans. No usage surprises.")}
<div class="d-flex justify-content-center mb-4">
  <div class="seg" role="group" aria-label="Billing period">
    <button type="button" class="seg-btn">Monthly</button>
    <button type="button" class="seg-btn active" aria-pressed="true">Annual — save 2 months</button>
  </div>
</div>
{plans}
<div class="mt-3 mt-xl-4">{card(f'''<div class="table-wrap"><table class="table t-stack">
  <caption class="sr-only">Feature comparison across plans</caption>
  <thead><tr><th scope="col">Feature</th><th scope="col" class="text-center">Starter</th>
    <th scope="col" class="text-center">Team</th>
    <th scope="col" class="text-center">Enterprise</th></tr></thead>
  <tbody>{crows}</tbody></table></div>''', title="Compare plans")}</div>
<div class="mt-3 mt-xl-4">{row([card(faq, title="Common questions")], ["col-12 col-xl-8"])}</div>'''


def search_results(head):
    results = [
        ("bi-box-seam", "Atlas Mechanical Keyboard", "Product · ATL-884",
         "A 75% mechanical board with hot-swappable switches and a machined aluminium case.",
         "../e-commerce/product-detail.html"),
        ("bi-receipt", "Order #48210", "Order · Priya Raman · $284.00",
         "Paid on 4 September 2026, packed at DUB1, awaiting collection.",
         "../e-commerce/order-detail.html"),
        ("bi-people", "Dana Reyes", "Person · Platform lead",
         "Owner on Acme Cloud. Two-factor enabled. Last seen two minutes ago.",
         "../users/profile.html"),
        ("bi-file-earmark-text", "INV-2214", "Invoice · Northwind Labs · $142,000.00",
         "Issued 29 August 2026, due 12 September 2026. Currently sent, not yet paid.",
         "../e-commerce/invoice-detail.html"),
        ("bi-boxes", "Inventory — low stock", "Report",
         "Three products are below their reorder point, one is out of stock entirely.",
         "../e-commerce/inventory.html"),
        ("bi-activity", "Search latency incident", "Incident · resolved",
         "A replica reindex pushed p99 above 400ms for six minutes on 3 September.",
         "status.html"),
    ]
    items = "".join(f'''<li class="media-row">
  <span class="metric-icon"><i class="bi {i}" aria-hidden="true"></i></span>
  <div class="media-row-main">
    <a href="{href}" class="media-row-title">{t}</a>
    <div class="u-subtle" style="font-size:var(--fs-xs)">{meta}</div>
    <p class="u-muted mb-0" style="font-size:var(--fs-sm)">{d}</p>
  </div>
</li>''' for i, t, meta, d, href in results)

    return f'''{head("Search results", "6 results for “atlas”")}
<section class="card mb-3">
  <div class="card-body">
    <div class="field-affix">
      <i class="bi bi-search" aria-hidden="true"></i>
      <input class="form-control form-control-lg" type="search" value="atlas"
             aria-label="Search everything">
    </div>
    <div class="d-flex flex-wrap gap-2 mt-3">
      <span class="chip chip-active">Everything</span>
      <span class="chip">Products</span><span class="chip">Orders</span>
      <span class="chip">People</span><span class="chip">Invoices</span>
      <span class="chip">Files</span>
    </div>
  </div>
</section>

{row([
        card(f'<ul class="stack-list mb-0">{items}</ul>', title="Results", flush=False),
        card(f'''<p class="form-label">Recent searches</p>
    <div class="d-flex flex-wrap gap-2 mb-4">
      <span class="chip">northwind</span><span class="chip">refund 48207</span>
      <span class="chip">low stock</span><span class="chip">api key</span>
    </div>
    <p class="form-label">Search tips</p>
    <ul class="stack-list" style="font-size:var(--fs-sm)">
      <li class="media-row"><code class="u-mono">order:48210</code>
        <div class="media-row-main u-muted">Jump straight to a record</div></li>
      <li class="media-row"><code class="u-mono">status:overdue</code>
        <div class="media-row-main u-muted">Filter by any status field</div></li>
      <li class="media-row"><code class="u-mono">"exact phrase"</code>
        <div class="media-row-main u-muted">Match the whole phrase</div></li>
    </ul>
    <hr class="my-3">
    <p class="u-muted mb-0" style="font-size:var(--fs-sm)">Press
      <kbd class="kbd">Ctrl</kbd><kbd class="kbd">K</kbd> anywhere to search without leaving the page.</p>''',
             title="Refine"),
    ], ["col-12 col-xl-8", "col-12 col-xl-4"])}

<div class="mt-3">{card(empty("bi-search", "No results in Files",
                              "Nothing in Files matches “atlas”. Try a shorter term, or search everything instead.",
                              btn("Search everything", variant="outline-secondary", size="sm")), title="Files")}</div>'''


def maintenance(head):
    return '''<div class="error-page">
  <div class="error-body">
    <a class="auth-brand" href="../../index.html">
      <span class="brand-mark">N</span><span class="brand-name">LUMEN</span>
    </a>
    <div class="empty-art mx-auto mb-3" style="width:96px;height:96px">
      <i class="bi bi-cone-striped" style="font-size:2.5rem" aria-hidden="true"></i>
    </div>
    <h1 class="h3 mb-2">Back in about an hour</h1>
    <p class="u-muted mb-4">We are upgrading the database. Nothing you have saved is affected, and
       the window closes at 04:00 UTC.</p>
    <div class="mb-4" style="max-width:360px;margin-inline:auto">
      <div class="d-flex justify-content-between mb-1" style="font-size:var(--fs-sm)">
        <span class="u-muted">Migration progress</span><span class="u-num">68%</span>
      </div>
      <div class="progress" role="progressbar" aria-valuenow="68" aria-valuemin="0" aria-valuemax="100"
           aria-label="Migration progress">
        <div class="progress-bar" style="width:68%"></div>
      </div>
    </div>
    <div class="error-actions">
      <a class="btn btn-primary" href="../utilities/status.html">
        <i class="bi bi-activity" aria-hidden="true"></i>System status</a>
      <a class="btn btn-outline-secondary" href="#">
        <i class="bi bi-bell" aria-hidden="true"></i>Notify me when it is back</a>
    </div>
  </div>
</div>'''


def coming_soon(head):
    return '''<div class="error-page">
  <div class="error-body">
    <a class="auth-brand" href="../../index.html">
      <span class="brand-mark">N</span><span class="brand-name">LUMEN</span>
    </a>
    <p class="u-subtle u-mono mb-2" style="letter-spacing:0.08em">SHIPPING OCTOBER 2026</p>
    <h1 class="h3 mb-2">Workflow automation</h1>
    <p class="u-muted mb-4">Rules that act on your data without you watching it: reorder stock when
       it drops, escalate an invoice the day it goes overdue, page someone when latency moves.</p>

    <form class="d-flex gap-2 mb-3" style="max-width:420px;margin-inline:auto" data-validate
          data-success-title="You are on the list"
          data-success-text="We will email you the day it ships.">
      <label class="sr-only" for="cs-email">Email address</label>
      <input class="form-control" id="cs-email" type="email" required
             placeholder="name@company.com" data-label="Email">
      <button class="btn btn-primary" type="submit">Notify me</button>
    </form>
    <p class="u-subtle mb-4" style="font-size:var(--fs-xs)">One email, on launch day. Nothing else.</p>

    <div class="error-actions">
      <a class="btn btn-outline-secondary" href="../../index.html">
        <i class="bi bi-arrow-left" aria-hidden="true"></i>Back to dashboard</a>
    </div>
  </div>
</div>'''
