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
