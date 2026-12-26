from parts import (avatar, badge, btn, card, chart, datatable, demo, empty, field,
                   gauge, grid, icon_btn, media_rows, metric, progress, ranked, row,
                   row_check, section, status, table, tabs, theme_swatches,
                   timeline, toolbar)


def users_list(head):
    people = [
        ("DR", "Dana Reyes", "dana@northwind.dev", "Owner", "active", "Dublin, IE"),
        ("MB", "Marcus Bell", "marcus@northwind.dev", "Admin", "active", "London, UK"),
        ("IC", "Ines Costa", "ines@northwind.dev", "Member", "active", "Lisbon, PT"),
        ("TV", "Tomás Vidal", "tomas@northwind.dev", "Member", "invited", "Madrid, ES"),
        ("AB", "Aoife Byrne", "aoife@northwind.dev", "Admin", "active", "Cork, IE"),
        ("PR", "Priya Raman", "priya@northwind.dev", "Member", "suspended", "Bengaluru, IN"),
        ("MK", "Mei Kwan", "mei@northwind.dev", "Admin", "active", "Singapore, SG"),
        ("SN", "Sofia Nunes", "sofia@northwind.dev", "Billing", "active", "Porto, PT"),
    ]
    tone = {"active": "success", "invited": "info", "suspended": "danger"}
    trs = "".join(f'''<tr data-status="{st}">
  {row_check(n)}
  <td data-sort="{n}"><div class="d-flex align-items-center gap-2">{avatar(i, cls="avatar-sm")}
    <span><span class="fw-medium d-block">{n}</span>
    <span class="u-subtle" style="font-size:var(--fs-xs)">{loc}</span></span></div></td>
  <td class="p-2"><a href="mailto:{e}">{e}</a></td>
  <td class="p-3">{badge(r, "primary" if r == "Owner" else "")}</td>
  <td>{status(st.capitalize(), tone[st])}</td>
  <td class="text-end">{icon_btn("bi-three-dots", "Actions for " + n, attrs='data-bs-toggle="dropdown"')}</td>
</tr>''' for i, n, e, r, st, loc in people)

    stats = grid([
        metric("Total members", "0", note="Across 3 workspaces", icon="bi-people", count_to="248"),
        metric("Active today", "0", note="Signed in within 24h", icon="bi-person-check", count_to="164"),
        metric("Pending invites", "0", note="Expire after 7 days", icon="bi-envelope-paper", count_to="12"),
        metric("Suspended", "0", note="No access", icon="bi-person-slash", count_to="4"),
    ], 4)

    return f'''{head("Users", "Everyone with access to this workspace.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} {btn("Invite people", icon="bi-person-plus")}')}
{stats}
{datatable(
        tid="u", page_size=8,
        headers=[("Name", True, ""), ("Email", True, "p-2"), ("Role", True, "p-3"),
                 ("Status", True, ""), ("Actions", False, "text-end")],
        body=trs,
        filters=[("status", "All statuses",
                  [("active", "Active"), ("invited", "Invited"), ("suspended", "Suspended")])],
        bulk=[("export", "Export", "outline-secondary"), ("delete", "Remove", "outline-danger")],
        empty_html=empty("bi-people", "No people match", "Try a shorter search term."),
        caption="Workspace members")}
'''


def user_profile(head):
    overview = f'''<div class="text-center">
  {avatar("FA", cls="avatar-2xl avatar-primary avatar-ring mb-3")}
  <h2 class="h5 mb-1">Farah Adler</h2>
  <p class="u-muted mb-2">Platform lead · Dublin, Ireland</p>
  <div class="d-flex justify-content-center gap-2 mb-3">
    {badge("Owner", "primary")}{badge("2FA on", "success")}
  </div>
  <p class="u-muted" style="font-size:var(--fs-sm)">Runs the platform team. Spends most of her time on
     billing infrastructure and the parts of the product that page people at night.</p>
  <div class="d-flex justify-content-center gap-2 mt-3">
    {btn("Message", variant="outline-secondary", size="sm", icon="bi-chat")}
    {btn("Edit profile", size="sm", icon="bi-pencil")}
  </div>
</div>'''

    stats = f'''<div class="grid-cards grid-3 text-center">
  <div><div class="metric-value" style="font-size:var(--fs-2xl)">128</div><div class="u-muted" style="font-size:var(--fs-sm)">Deploys</div></div>
  <div><div class="metric-value" style="font-size:var(--fs-2xl)">64</div><div class="u-muted" style="font-size:var(--fs-sm)">Reviews</div></div>
  <div><div class="metric-value" style="font-size:var(--fs-2xl)">18</div><div class="u-muted" style="font-size:var(--fs-sm)">Projects</div></div>
</div>'''

    skills = "".join(f'<span class="chip">{s}</span> ' for s in
                     ["PostgreSQL", "Go", "Kubernetes", "Billing systems", "Incident response", "Terraform"])

    detail = f'''<div class="detail-grid">
  <div class="detail-item"><div class="k">Email</div><div class="v">farah@lumen.dev</div></div>
  <div class="detail-item"><div class="k">Phone</div><div class="v u-num">+353 1 234 5678</div></div>
  <div class="detail-item"><div class="k">Team</div><div class="v">Platform</div></div>
  <div class="detail-item"><div class="k">Manager</div><div class="v">Dana Reyes</div></div>
  <div class="detail-item"><div class="k">Joined</div><div class="v">14 March 2023</div></div>
  <div class="detail-item"><div class="k">Time zone</div><div class="v">Europe/Dublin</div></div>
</div>'''

    activity = timeline([
        ("bi-rocket-takeoff", "primary", "Deployed atlas 4.2 to production", "Canary held 20 minutes",
         "12 minutes ago"),
        ("bi-check2", "success", "Approved “Reconcile invoice totals”", "Atlas — billing rewrite", "2 hours ago"),
        ("bi-key", "info", "Rotated the production API key", "Old key revoked immediately", "Yesterday"),
        ("bi-person-plus", "info", "Invited Jonas Weber", "Member role on Northwind Labs", "3 days ago"),
    ])

    sessions = f'''<ul class="stack-list">
  <li class="media-row"><i class="bi bi-laptop nav-icon" aria-hidden="true"></i>
    <div class="media-row-main"><div class="media-row-title">macOS · Chrome 128</div>
      <div class="media-row-sub">Dublin, IE · current session</div></div>
    <div class="media-row-end">{badge("This device", "success")}</div></li>
  <li class="media-row"><i class="bi bi-phone nav-icon" aria-hidden="true"></i>
    <div class="media-row-main"><div class="media-row-title">iOS · Safari</div>
      <div class="media-row-sub">Dublin, IE · 2 hours ago</div></div>
    <div class="media-row-end">{btn("Revoke", variant="ghost", size="xs")}</div></li>
  <li class="media-row"><i class="bi bi-display nav-icon" aria-hidden="true"></i>
    <div class="media-row-main"><div class="media-row-title">Windows · Edge 127</div>
      <div class="media-row-sub">London, UK · 6 days ago</div></div>
    <div class="media-row-end">{btn("Revoke", variant="ghost", size="xs")}</div></li>
</ul>'''

    connected = f'''<ul class="stack-list">
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-github" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title">GitHub</div>
      <div class="media-row-sub">farah-adler</div></div>
    <div class="media-row-end">{btn("Disconnect", variant="ghost", size="xs")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-slack" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title">Slack</div>
      <div class="media-row-sub">northwind-labs.slack.com</div></div>
    <div class="media-row-end">{btn("Disconnect", variant="ghost", size="xs")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-google" aria-hidden="true"></i></span>
    <div class="media-row-main"><div class="media-row-title">Google</div>
      <div class="media-row-sub">Not connected</div></div>
    <div class="media-row-end">{btn("Connect", variant="outline-secondary", size="xs")}</div></li>
</ul>'''

    body = tabs("profile", [
        ("overview", "Overview",
         row([card(detail, title="Details"), card(activity, title="Recent activity")],
             ["col-12 col-xl-5", "col-12 col-xl-7"]), True),
        ("security", "Security",
         row([card(f'{gauge(82, "Security score", "Score")}<p class="u-muted mt-3 mb-0">Two-factor is on and '
                   f'the password is 4 months old. Rotating it would take this to 94.</p>', title="Security score"),
              card(sessions, title="Active sessions")],
             ["col-12 col-xl-4", "col-12 col-xl-8"]), False),
        ("accounts", "Connected accounts", card(connected, title="Connected accounts"), False),
    ])

    return f'''{head("Profile", "Farah Adler")}
{row([card(overview + '<hr class="my-4">' + stats + '<hr class="my-4">'
           + f'<p class="form-label">Skills</p>{skills}'),
      body], ["col-12 col-xl-4", "col-12 col-xl-8"])}'''


def roles(head):
    perms = [
        ("View dashboards", True, True, True, True),
        ("Manage products", True, True, True, False),
        ("Issue refunds", True, True, False, False),
        ("Invite members", True, True, False, False),
        ("Change billing", True, False, False, False),
        ("Manage API keys", True, False, False, False),
        ("Delete the workspace", True, False, False, False),
    ]

    def cell(v):
        return ('<i class="bi bi-check-lg text-success" aria-label="Allowed"></i>' if v
                else '<i class="bi bi-dash u-subtle" aria-label="Not allowed"></i>')

    trs = "".join(f'<tr><td>{p}</td><td class="text-center">{cell(a)}</td><td class="text-center">{cell(b)}</td>'
                  f'<td class="text-center">{cell(c)}</td><td class="text-center">{cell(d)}</td></tr>'
                  for p, a, b, c, d in perms)

    role_cards = grid([
        card(
            f'<div class="d-flex align-items-start gap-3"><span class="metric-icon"><i class="bi bi-shield-lock"></i></span>'
            f'<div><h3 class="h6 mb-1">Owner</h3><p class="u-muted mb-2">Full control, including billing and deletion.</p>'
            f'{badge("2 people", "primary")}</div></div>'),
        card(
            f'<div class="d-flex align-items-start gap-3"><span class="metric-icon"><i class="bi bi-shield-check"></i></span>'
            f'<div><h3 class="h6 mb-1">Admin</h3><p class="u-muted mb-2">Everything except billing and deletion.</p>'
            f'{badge("8 people", "")}</div></div>'),
        card(
            f'<div class="d-flex align-items-start gap-3"><span class="metric-icon"><i class="bi bi-person"></i></span>'
            f'<div><h3 class="h6 mb-1">Member</h3><p class="u-muted mb-2">Day-to-day work, no administration.</p>'
            f'{badge("212 people", "")}</div></div>'),
        card(f'<div class="d-flex align-items-start gap-3"><span class="metric-icon"><i class="bi bi-eye"></i></span>'
             f'<div><h3 class="h6 mb-1">Viewer</h3><p class="u-muted mb-2">Read-only across every dashboard.</p>'
             f'{badge("26 people", "")}</div></div>'),
    ], 4)

    return f'''{head("Roles & permissions", "What each role can do in this workspace.",
                     actions=btn("New role", icon="bi-plus-lg"))}
{role_cards}
<div class="mt-3 mt-xl-4">
{card(f"""<div class="table-wrap"><table class="table table-hover">
  <caption class="sr-only">Permissions by role</caption>
  <thead><tr><th scope="col">Permission</th><th scope="col" class="text-center">Owner</th>
    <th scope="col" class="text-center">Admin</th><th scope="col" class="text-center">Member</th>
    <th scope="col" class="text-center">Viewer</th></tr></thead>
  <tbody>{trs}</tbody></table></div>""", title="Permission matrix")}
</div>'''


def products(head):
    items = [
        ("Atlas Mechanical Keyboard", "ATL-884", "$189.00", 4, "Peripherals"),
        ("Meridian Desk Lamp", "MRD-210", "$129.00", 68, "Lighting"),
        ("Cadence Studio Monitor", "CAD-540", "$399.00", 22, "Audio"),
        ("Nimbus USB-C Dock", "NIM-201", "$89.00", 11, "Peripherals"),
        ("Vertex Laptop Stand", "VTX-045", "$59.00", 0, "Desk"),
        ("Halcyon Noise Filter", "HAL-330", "$249.00", 34, "Audio"),
        ("Orbit Cable Tray", "ORB-118", "$39.00", 120, "Desk"),
        ("Lumen Key Switch Set", "LUM-006", "$24.00", 240, "Peripherals"),
    ]

    def stock_status(n):
        if n == 0: return status("Out of stock", "danger")
        if n < 15: return status("Low stock", "warning")
        return status("In stock", "success")

    trs = "".join(f'''<tr data-status="{'out' if n == 0 else 'low' if n < 15 else 'in'}">
  {row_check(name)}
  <td data-sort="{name}"><div class="d-flex align-items-center gap-2">
    <span class="avatar avatar-square"><i class="bi bi-box" aria-hidden="true"></i></span>
    <a href="product-detail.html" class="fw-medium">{name}</a></div></td>
  <td class="p-2 u-mono">{sku}</td>
  <td class="p-3">{badge(cat, "")}</td>
  <td class="u-num" data-sort="{price.strip('$')}">{price}</td>
  <td class="u-num p-2" data-sort="{n}">{n}</td>
  <td>{stock_status(n)}</td>
</tr>''' for name, sku, price, n, cat in items)

    return f'''{head("Products", "Everything in the catalogue.",
                     actions=f'{btn("Import", variant="outline-secondary", icon="bi-upload")} {btn("Add product", icon="bi-plus-lg")}')}
{grid([
        metric("Products", "0", note="Published", icon="bi-box-seam", count_to="184"),
        metric("Out of stock", "0", note="Needs a reorder", icon="bi-exclamation-triangle", count_to="6"),
        metric("Catalogue value", "$0", note="At retail", icon="bi-tags", count_to="482100", prefix="$", compact=True),
        metric("Avg. margin", "0", note="After fees", icon="bi-percent", count_to="42", suffix="%"),
    ], 4)}
{datatable(
        tid="p", page_size=8,
        headers=[("Product", True, ""), ("SKU", True, "p-2"), ("Category", True, "p-3"),
                 ("Price", True, ""), ("Stock", True, "p-2"), ("Status", True, "")],
        body=trs,
        filters=[("status", "All stock levels",
                  [("in", "In stock"), ("low", "Low stock"), ("out", "Out of stock")])],
        bulk=[("export", "Export", "outline-secondary"), ("delete", "Delete", "outline-danger")],
        empty_html=empty("bi-box", "No products match", "Try a different search or filter."),
        caption="Product catalogue")}
'''


def product_detail(head):
    gallery = '''<div class="card">
  <div class="card-body">
    <div class="bordered d-flex align-items-center justify-content-center"
         style="aspect-ratio:4/3;background:var(--surface-2)">
      <i class="bi bi-box" style="font-size:4rem;color:var(--text-subtle)" aria-hidden="true"></i>
    </div>
    <div class="d-flex gap-2 mt-3">''' + "".join(
        f'<div class="bordered flex-fill d-flex align-items-center justify-content-center" '
        f'style="aspect-ratio:1;background:var(--surface-2)">'
        f'<i class="bi bi-image u-subtle" aria-hidden="true"></i></div>' for _ in range(4)) + '''</div>
  </div></div>'''

    info = f'''<div class="d-flex flex-wrap align-items-start gap-2 mb-2">
  <h2 class="h4 mb-0">Atlas Mechanical Keyboard</h2>
  {status("Low stock", "warning")}
</div>
<p class="u-mono u-subtle mb-3">SKU ATL-884</p>
<p class="metric-value mb-3">$189.00</p>
<p class="u-muted">A 75% mechanical board with hot-swappable switches, a machined aluminium case and
   USB-C passthrough. Ships with linear switches; tactile and clicky are available as options.</p>
<div class="detail-grid my-4">
  <div class="detail-item"><div class="k">Category</div><div class="v">Peripherals</div></div>
  <div class="detail-item"><div class="k">Stock</div><div class="v u-num">4 units</div></div>
  <div class="detail-item"><div class="k">Weight</div><div class="v">1.1 kg</div></div>
  <div class="detail-item"><div class="k">Warranty</div><div class="v">2 years</div></div>
</div>
<div class="d-flex flex-wrap gap-2">{btn("Edit product", icon="bi-pencil")}
  {btn("Duplicate", variant="outline-secondary", icon="bi-files")}
  {icon_btn("bi-trash", "Delete product")}</div>'''

    perf = chart("chart-product", title="Units sold", sub="Last 12 weeks")

    reviews = f'''<ul class="stack-list">
  <li class="media-row">{avatar("PR", cls="avatar-sm")}
    <div class="media-row-main"><div class="media-row-title">Priya Raman
      <span class="u-subtle">★★★★★</span></div>
      <div class="u-muted" style="font-size:var(--fs-sm)">The case is heavier than I expected, which is
      exactly what I wanted. Hot-swap sockets are solid.</div></div></li>
  <li class="media-row">{avatar("MB", cls="avatar-sm")}
    <div class="media-row-main"><div class="media-row-title">Marcus Bell
      <span class="u-subtle">★★★★☆</span></div>
      <div class="u-muted" style="font-size:var(--fs-sm)">Great board. The USB-C passthrough is fiddly
      to reach behind the case.</div></div></li>
</ul>'''

    return f'''{head("Atlas Mechanical Keyboard", "Product detail",
                     actions=btn("Back to products", variant="outline-secondary", icon="bi-arrow-left", href="products.html"))}
{row([gallery, card(info)], ["col-12 col-lg-5", "col-12 col-lg-7"])}
<div class="mt-3 mt-xl-4">{row([perf, card(reviews, title="Reviews", sub="4.6 average from 84 reviews")],
                               ["col-12 col-xl-7", "col-12 col-xl-5"])}</div>'''


def orders(head):
    data = [
        ("48210", "Priya Raman", 3, "284.00", "Paid", "success", "04 Sep"),
        ("48209", "Marcus Bell", 1, "79.00", "Shipped", "info", "04 Sep"),
        ("48208", "Ines Costa", 5, "612.50", "Pending", "warning", "03 Sep"),
        ("48207", "Tomás Vidal", 2, "158.00", "Refunded", "danger", "03 Sep"),
        ("48206", "Aoife Byrne", 4, "430.00", "Paid", "success", "02 Sep"),
        ("48205", "Mei Kwan", 1, "249.00", "Shipped", "info", "02 Sep"),
        ("48204", "Sofia Nunes", 7, "884.00", "Paid", "success", "01 Sep"),
        ("48203", "Lars Kohl", 2, "118.00", "Pending", "warning", "01 Sep"),
    ]
    trs = "".join(f'''<tr data-status="{s.lower()}">
  {row_check("order " + o)}
  <td><a href="invoice-detail.html" class="u-mono fw-medium">#{o}</a></td>
  <td class="p-1">{c}</td>
  <td class="p-2 u-num">{n}</td>
  <td class="u-num" data-sort="{t}">${t}</td>
  <td>{status(s, tone)}</td>
  <td class="p-3 u-muted">{d}</td>
</tr>''' for o, c, n, t, s, tone, d in data)

    return f'''{head("Orders", "Everything customers have bought.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} {btn("New order", icon="bi-plus-lg")}')}
{grid([
        metric("Orders", "0", delta="6.2%", dir_="up", note="Last 30 days", icon="bi-bag-check", count_to="3184"),
        metric("Revenue", "$0", delta="9.8%", dir_="up", note="Last 30 days", icon="bi-currency-dollar",
               count_to="142880", prefix="$", compact=True),
        metric("Avg. order", "$0", delta="2.1%", dir_="up", note="Last 30 days", icon="bi-receipt",
               count_to="45", prefix="$"),
        metric("Awaiting action", "0", note="Pending or disputed", icon="bi-hourglass-split", count_to="18"),
    ], 4)}
{datatable(
        tid="o", page_size=8, table_cls="table-hover t-priority",
        headers=[("Order", True, ""), ("Customer", True, "p-1"), ("Items", True, "p-2"),
                 ("Total", True, ""), ("Status", True, ""), ("Placed", True, "p-3")],
        body=trs,
        filters=[("status", "All statuses",
                  [("paid", "Paid"), ("shipped", "Shipped"), ("pending", "Pending"),
                   ("refunded", "Refunded")])],
        bulk=[("export", "Export", "outline-secondary"), ("fulfil", "Mark fulfilled", "outline-secondary")],
        empty_html=empty("bi-bag", "No orders match", "Try a different search or status filter."),
        caption="Customer orders")}
'''


def invoice(head):
    lines = [
        ("Atlas Mechanical Keyboard", "ATL-884", 1, "189.00", "189.00"),
        ("Lumen Key Switch Set", "LUM-006", 2, "24.00", "48.00"),
        ("Orbit Cable Tray", "ORB-118", 1, "39.00", "39.00"),
        ("Express shipping", "SHIP-EX", 1, "12.00", "12.00"),
    ]
    trs = "".join(f'''<tr><td><span class="fw-medium">{n}</span><br>
  <span class="u-mono u-subtle" style="font-size:var(--fs-xs)">{s}</span></td>
  <td class="text-center u-num">{q}</td><td class="text-end u-num">${p}</td>
  <td class="text-end u-num">${t}</td></tr>''' for n, s, q, p, t in lines)

    return f'''{head("Invoice INV-2214", "Northwind Labs",
                     actions=btn("Print", variant="outline-secondary", icon="bi-printer",
                                 attrs='data-action="print"') + " " + btn("Send invoice", icon="bi-send"))}

<div class="invoice-sheet card">
  <div class="card-body">
    <div class="invoice-head">
      <div>
        <div class="d-flex align-items-center gap-2 mb-2">
          <span class="brand-mark">N</span>
          <span class="fw-semibold" style="font-size:var(--fs-lg)">LUMEN</span>
        </div>
        <p class="u-muted mb-0" style="font-size:var(--fs-sm)">14 Harcourt Street<br>Dublin 2, D02 XY45<br>Ireland</p>
      </div>
      <div class="text-end">
        <h2 class="h4 mb-1">Invoice</h2>
        <p class="u-mono mb-1">INV-2214</p>
        {status("Sent", "info")}
      </div>
    </div>

    <div class="invoice-parties">
      <div>
        <p class="invoice-party-label">Billed to</p>
        <p class="fw-semibold mb-1">Northwind Labs</p>
        <p class="u-muted mb-0" style="font-size:var(--fs-sm)">88 Kingsway<br>London WC2B 6AA<br>United Kingdom</p>
      </div>
      <div>
        <p class="invoice-party-label">Details</p>
        <div class="detail-item"><div class="k">Issued</div><div class="v">29 August 2026</div></div>
        <div class="detail-item"><div class="k">Due</div><div class="v">12 September 2026</div></div>
        <div class="detail-item"><div class="k">Terms</div><div class="v">Net 14</div></div>
      </div>
    </div>

    <div class="table-wrap mt-4">
      <table class="table t-stack">
        <caption class="sr-only">Invoice line items</caption>
        <thead><tr><th scope="col">Item</th><th scope="col" class="text-center">Qty</th>
          <th scope="col" class="text-end">Unit</th><th scope="col" class="text-end">Amount</th></tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>

    <div class="invoice-totals">
      <div class="invoice-total-row"><span>Subtotal</span><span class="u-num">$288.00</span></div>
      <div class="invoice-total-row"><span>Discount (10%)</span><span class="u-num">−$28.80</span></div>
      <div class="invoice-total-row"><span>VAT (23%)</span><span class="u-num">$59.62</span></div>
      <div class="invoice-total-row is-grand"><span>Total due</span><span class="u-num">$318.82</span></div>
    </div>

    <div class="mt-4 pt-4 border-top">
      <p class="invoice-party-label">Notes</p>
      <p class="u-muted mb-0" style="font-size:var(--fs-sm)">Payment by bank transfer to IE29 AIBK 9311 5212 3456 78.
        Please quote INV-2214 as the reference. Late payments accrue interest at 8% above the ECB rate.</p>
    </div>
  </div>
</div>'''


def settings_general(head):
    general = f'''<form data-validate class="row g-3" data-success-title="Settings saved">
  {field("Workspace name", '<input class="form-control" type="text" value="Northwind Labs" required data-label="Workspace name"><div class="invalid-feedback"></div>', col="col-12 col-md-6", required=True)}
  {field("Workspace URL", '<div class="input-group"><span class="input-group-text">lumen.dev/</span><input class="form-control" type="text" value="northwind-labs"></div>', col="col-12 col-md-6")}
  {field("Description", '<textarea class="form-control" rows="3">Internal tooling for the Acme platform team.</textarea>', hint="Shown to anyone you invite.")}
  {field("Default region", '<select class="form-select"><option>eu-west-1 · Ireland</option><option>us-east-1 · Virginia</option><option>ap-southeast-1 · Singapore</option></select>', col="col-12 col-md-6")}
  {field("Time zone", '<select class="form-select"><option>Europe/Dublin</option><option>UTC</option><option>America/New_York</option></select>', col="col-12 col-md-6")}
  <div class="col-12 d-flex gap-2"><button class="btn btn-primary" type="submit">Save changes</button>
    <button class="btn btn-outline-secondary" type="reset">Discard</button></div>
</form>'''

    appearance = f'''<p class="u-muted">Appearance is set per person, not per workspace. Open the customizer
  to change the palette, mode, style, layout, density and direction — 40 combinations in all.</p>
<div class="d-flex flex-wrap gap-2 mb-4">
  {btn("Open the customizer", icon="bi-sliders2", attrs='data-bs-toggle="offcanvas" data-bs-target="#customizer"')}
  {btn("Toggle neon", variant="outline-secondary", icon="bi-lightning-charge", attrs="data-style-toggle")}
  {btn("Toggle mode", variant="outline-secondary", icon="bi-circle-half", attrs="data-mode-toggle")}
</div>
<p class="form-label">Quick palette</p>
<div class="swatch-grid">{theme_swatches()}</div>'''

    notifications = f'''<div class="table-wrap"><table class="table">
  <caption class="sr-only">Notification preferences</caption>
  <thead><tr><th scope="col">Event</th><th scope="col" class="text-center">Email</th>
    <th scope="col" class="text-center">In-app</th><th scope="col" class="text-center">Slack</th></tr></thead>
  <tbody>''' + "".join(f'''<tr><td>{n}</td>
    <td class="text-center"><input class="form-check-input" type="checkbox" {"checked" if a else ""} aria-label="Email for {n}"></td>
    <td class="text-center"><input class="form-check-input" type="checkbox" {"checked" if b else ""} aria-label="In-app for {n}"></td>
    <td class="text-center"><input class="form-check-input" type="checkbox" {"checked" if c else ""} aria-label="Slack for {n}"></td></tr>'''
                       for n, a, b, c in [
                                                   ("Deploys and releases", True, True, True),
                                                   ("Failed payments", True, True, False),
                                                   ("New team members", False, True, False),
                                                   ("Weekly summary", True, False, False),
                                                   ("Incidents and alerts", True, True, True),
                                               ]) + '''</tbody></table></div>'''

    integrations = f'''<ul class="stack-list">
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-slack"></i></span>
    <div class="media-row-main"><div class="media-row-title">Slack</div>
      <div class="media-row-sub">Posts alerts to #platform-ops</div></div>
    <div class="media-row-end">{status("Connected", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-github"></i></span>
    <div class="media-row-main"><div class="media-row-title">GitHub</div>
      <div class="media-row-sub">Links deploys to commits</div></div>
    <div class="media-row-end">{status("Connected", "success")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-stripe"></i></span>
    <div class="media-row-main"><div class="media-row-title">Stripe</div>
      <div class="media-row-sub">Not connected</div></div>
    <div class="media-row-end">{btn("Connect", variant="outline-secondary", size="xs")}</div></li>
</ul>'''

    advanced = f'''<div class="alert alert-warning" role="alert">
  <i class="bi bi-exclamation-triangle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">These actions cannot be undone</p>
  <p class="mb-0">Transferring or deleting a workspace removes access for all 248 members immediately.</p></div>
</div>
<div class="d-flex flex-wrap gap-2">
  {btn("Export all data", variant="outline-secondary", icon="bi-download")}
  {btn("Transfer ownership", variant="outline-secondary", icon="bi-arrow-left-right")}
  {btn("Delete workspace", variant="outline-danger", icon="bi-trash")}
</div>'''

    return f'''{head("Settings", "Workspace configuration.")}
{tabs("settings", [
        ("general", "General", card(general, title="Workspace"), True),
        ("appearance", "Appearance", card(appearance, title="Appearance"), False),
        ("notifications", "Notifications", card(notifications, title="What we tell you about"), False),
        ("integrations", "Integrations", card(integrations, title="Connected services"), False),
        ("advanced", "Advanced", card(advanced, title="Danger zone"), False),
    ], pills=True)}'''


def settings_security(head):
    score = card(f'''{gauge(82, "Security score", "Score")}
<p class="u-muted mt-3 mb-0">Two-factor is on and there are no unrecognised sessions. Rotating a
   password older than 90 days would take this to 94.</p>''', title="Security score")

    checks = card(f'''<ul class="stack-list">
  <li class="media-row"><i class="bi bi-check-circle-fill text-success nav-icon"></i>
    <div class="media-row-main"><div class="media-row-title">Two-factor authentication</div>
      <div class="media-row-sub">Required for all admins</div></div>
    <div class="media-row-end">{status("On", "success")}</div></li>
  <li class="media-row"><i class="bi bi-exclamation-triangle-fill text-warning nav-icon"></i>
    <div class="media-row-main"><div class="media-row-title">Password age</div>
      <div class="media-row-sub">Last changed 122 days ago</div></div>
    <div class="media-row-end">{btn("Change", variant="ghost", size="xs")}</div></li>
  <li class="media-row"><i class="bi bi-check-circle-fill text-success nav-icon"></i>
    <div class="media-row-main"><div class="media-row-title">Recovery codes</div>
      <div class="media-row-sub">8 of 10 unused</div></div>
    <div class="media-row-end">{status("Ready", "success")}</div></li>
  <li class="media-row"><i class="bi bi-check-circle-fill text-success nav-icon"></i>
    <div class="media-row-main"><div class="media-row-title">Single sign-on</div>
      <div class="media-row-sub">Okta SAML, enforced</div></div>
    <div class="media-row-end">{status("On", "success")}</div></li>
</ul>''', title="Checks")

    history = card(f'''<div class="table-wrap"><table class="table table-hover">
  <caption class="sr-only">Recent sign-in history</caption>
  <thead><tr><th scope="col">When</th><th scope="col" class="p-2">Location</th>
    <th scope="col" class="p-3">Device</th><th scope="col">Result</th></tr></thead>
  <tbody>
    <tr><td class="u-muted">Today, 09:02</td><td class="p-2">Dublin, IE</td>
      <td class="p-3">Chrome on macOS</td><td>{status("Success", "success")}</td></tr>
    <tr><td class="u-muted">Yesterday, 18:41</td><td class="p-2">Dublin, IE</td>
      <td class="p-3">Safari on iOS</td><td>{status("Success", "success")}</td></tr>
    <tr><td class="u-muted">3 Sep, 22:14</td><td class="p-2">Kyiv, UA</td>
      <td class="p-3">Unknown</td><td>{status("Blocked", "danger")}</td></tr>
    <tr><td class="u-muted">1 Sep, 08:30</td><td class="p-2">London, UK</td>
      <td class="p-3">Edge on Windows</td><td>{status("Success", "success")}</td></tr>
  </tbody></table></div>''', title="Sign-in history")

    return f'''{head("Security", "Account protection and recent access.")}
{row([score, checks], ["col-12 col-xl-4", "col-12 col-xl-8"])}
<div class="mt-3 mt-xl-4">{row([history], ["col-12"])}</div>'''


def settings_billing(head):
    plans = grid([
        card(f'''<p class="metric-label mb-2">Starter</p>
<p class="metric-value mb-1">$9<small class="u-muted" style="font-size:var(--fs-md)">/user/mo</small></p>
<p class="u-muted mb-3">For small teams finding their feet.</p>
<ul class="stack-list mb-3" style="font-size:var(--fs-sm)">
  <li class="media-row"><i class="bi bi-check2 text-success"></i> Up to 10 members</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> 20 GB storage</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> Community support</li>
</ul>{btn("Downgrade", variant="outline-secondary", cls="w-100")}'''),
        card(f'''<div class="d-flex justify-content-between align-items-start mb-2">
  <p class="metric-label mb-0">Team</p>{badge("Current plan", "primary")}</div>
<p class="metric-value mb-1">$29<small class="u-muted" style="font-size:var(--fs-md)">/user/mo</small></p>
<p class="u-muted mb-3">For teams that ship together.</p>
<ul class="stack-list mb-3" style="font-size:var(--fs-sm)">
  <li class="media-row"><i class="bi bi-check2 text-success"></i> Unlimited members</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> 200 GB storage</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> Priority support</li>
</ul>{btn("Your plan", variant="outline-secondary", cls="w-100", attrs="disabled")}''', cls="card-accent"),
        card(f'''<p class="metric-label mb-2">Enterprise</p>
<p class="metric-value mb-1">Custom</p>
<p class="u-muted mb-3">SSO, audit logs and a signed DPA.</p>
<ul class="stack-list mb-3" style="font-size:var(--fs-sm)">
  <li class="media-row"><i class="bi bi-check2 text-success"></i> SAML single sign-on</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> Unlimited storage</li>
  <li class="media-row"><i class="bi bi-check2 text-success"></i> 99.95% uptime SLA</li>
</ul>{btn("Talk to sales", cls="w-100")}'''),
    ], 3)

    usage = card(f'''<div class="row g-4">
  <div class="col-12 col-md-4">{progress(62, label="Seats — 248 of 400")}</div>
  <div class="col-12 col-md-4">{progress(32, label="Storage — 64 of 200 GB")}</div>
  <div class="col-12 col-md-4">{progress(88, label="API calls — 4.4M of 5M")}</div>
</div>''', title="Usage this period", sub="Resets on 1 October")

    methods = card(f'''<ul class="stack-list">
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-credit-card-2-front"></i></span>
    <div class="media-row-main"><div class="media-row-title">Visa ending 4242</div>
      <div class="media-row-sub">Expires 09/27</div></div>
    <div class="media-row-end">{badge("Default", "primary")}</div></li>
  <li class="media-row"><span class="avatar avatar-square"><i class="bi bi-bank"></i></span>
    <div class="media-row-main"><div class="media-row-title">SEPA direct debit</div>
      <div class="media-row-sub">IE29 •••• 5678</div></div>
    <div class="media-row-end">{btn("Make default", variant="ghost", size="xs")}</div></li>
</ul>''', title="Payment methods",
                   actions=btn("Add method", variant="outline-secondary", size="sm", icon="bi-plus-lg"))

    invoices = card(f'''<div class="table-wrap"><table class="table table-hover t-stack">
  <caption class="sr-only">Billing history</caption>
  <thead><tr><th scope="col">Invoice</th><th scope="col">Date</th>
    <th scope="col">Amount</th><th scope="col">Status</th><th scope="col"></th></tr></thead>
  <tbody>''' + "".join(f'''<tr><td data-label="Invoice" class="u-mono">{n}</td>
    <td data-label="Date" class="u-muted">{d}</td><td data-label="Amount" class="u-num">{a}</td>
    <td data-label="Status">{status(s, t)}</td>
    <td class="text-end"><a href="../e-commerce/invoice-detail.html" class="btn btn-ghost btn-xs">View</a></td></tr>'''
                       for n, d, a, s, t in [
                                                   ("INV-2214", "29 Aug 2026", "$7,192.00", "Sent", "info"),
                                                   ("INV-2198", "29 Jul 2026", "$7,192.00", "Paid", "success"),
                                                   ("INV-2181", "29 Jun 2026", "$6,844.00", "Paid", "success"),
                                                   ("INV-2166", "29 May 2026", "$6,844.00", "Paid", "success"),
                                               ]) + '''</tbody></table></div>''', title="Billing history")

    return f'''{head("Billing & plans", "Your subscription, usage and invoices.")}
{plans}
<div class="mt-3 mt-xl-4">{usage}</div>
<div class="mt-3 mt-xl-4">{row([invoices, methods], ["col-12 col-xl-7", "col-12 col-xl-5"])}</div>'''


def api_keys(head):
    keys = [
        ("Production server", "nx_live_", "8f2a…4c91", "Read, write", "2 minutes ago", "14 Mar 2023", "success"),
        ("CI pipeline", "nx_live_", "b71e…0d33", "Read", "6 hours ago", "02 Jan 2026", "success"),
        ("Staging sandbox", "nx_test_", "c904…7a12", "Read, write", "3 days ago", "18 Jul 2025", "success"),
        ("Legacy importer", "nx_live_", "1de5…9f47", "Read", "8 months ago", "09 Nov 2024", "warning"),
    ]
    trs = "".join(f'''<tr>
  <td><span class="fw-medium">{n}</span></td>
  <td class="p-2"><code class="u-mono">{p}{k}</code>
    <button class="btn btn-ghost btn-icon btn-xs" data-copy="true" data-copy-text="{p}{k}"
            aria-label="Copy the key for {n}"><i class="bi bi-clipboard"></i></button></td>
  <td class="p-3">{badge(s, "")}</td>
  <td class="p-2 u-muted">{u}</td>
  <td class="u-muted">{c}</td>
  <td class="text-end">{btn("Revoke", variant="ghost", size="xs")}</td>
</tr>''' for n, p, k, s, u, c, t in keys)

    return f'''{head("API keys", "Keys that can act on this workspace.",
                     actions=btn("Create key", icon="bi-plus-lg", attrs='data-bs-toggle="modal" data-bs-target="#key-modal"'))}

<div class="alert alert-info" role="alert"><i class="bi bi-info-circle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">Keys are shown once</p>
  <p class="mb-0">The full value appears only when the key is created. After that only the last four
  characters are stored, so a lost key has to be replaced rather than recovered.</p></div></div>

<section class="card">
  <div class="table-wrap table-scroll">
    <table class="table table-hover">
      <caption class="sr-only">Active API keys</caption>
      <thead><tr><th scope="col">Name</th><th scope="col" class="p-2">Key</th>
        <th scope="col" class="p-3">Scopes</th><th scope="col" class="p-2">Last used</th>
        <th scope="col">Created</th><th scope="col" class="text-end">Actions</th></tr></thead>
      <tbody>{trs}</tbody></table>
  </div>
</section>

<div class="modal fade" id="key-modal" tabindex="-1" aria-labelledby="key-title" aria-hidden="true">
  <div class="modal-dialog"><div class="modal-content">
    <div class="modal-header"><h2 class="modal-title h5" id="key-title">Create an API key</h2>
      <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button></div>
    <form data-validate data-success-title="Key created" data-success-text="Copy it now — it will not be shown again.">
      <div class="modal-body">
        <div class="mb-3"><label class="form-label" for="k-name">Name</label>
          <input class="form-control" id="k-name" type="text" required placeholder="Production server"
                 data-label="Name"><div class="invalid-feedback"></div>
          <p class="form-hint">So you can tell your keys apart later.</p></div>
        <p class="form-label">Scopes</p>
        <div class="form-check"><input class="form-check-input" type="checkbox" id="k-read" checked>
          <label class="form-check-label" for="k-read">Read</label></div>
        <div class="form-check"><input class="form-check-input" type="checkbox" id="k-write">
          <label class="form-check-label" for="k-write">Write</label></div>
        <div class="form-check"><input class="form-check-input" type="checkbox" id="k-del">
          <label class="form-check-label" for="k-del">Delete</label></div>
      </div>
      <div class="modal-footer"><button class="btn btn-outline-secondary" data-bs-dismiss="modal" type="button">Cancel</button>
        <button class="btn btn-primary" type="submit">Create key</button></div>
    </form>
  </div></div></div>'''


def colors(head):
    roles = [
        ("--primary", "Primary", "Brand actions, active states, focus"),
        ("--success", "Success", "Confirmed, healthy, paid"),
        ("--warning", "Warning", "Needs attention, degraded"),
        ("--danger", "Danger", "Failed, destructive, blocked"),
        ("--info", "Info", "Neutral information"),
    ]
    surfaces = [
        ("--bg", "Background", "The page itself"),
        ("--surface", "Surface", "Cards, panels, menus"),
        ("--surface-2", "Surface 2", "Headers, inset rows"),
        ("--surface-3", "Surface 3", "Hover fills"),
        ("--border", "Border", "Every resting edge"),
        ("--text", "Text", "Primary copy"),
        ("--text-muted", "Text muted", "Secondary copy"),
        ("--text-subtle", "Text subtle", "Captions and hints"),
    ]

    def swatch_rows(items):
        return "".join(f'''<div class="token-row">
  <span class="token-chip" style="background:var({v})"></span>
  <span class="token-name u-mono">{v}</span>
  <span class="token-value">{n} — {d}</span>
</div>''' for v, n, d in items)

    themes = theme_swatches()

    return f'''{head("Colour", "Every colour is a token. Switch the theme and this page repaints itself.")}
{card(f'<div class="swatch-grid">{themes}</div>', title="The ten palettes",
      sub="Choose one — the whole system follows, including the charts")}
<div class="mt-3">{row([
        card(swatch_rows(roles), title="Semantic roles",
             sub="What a colour means, not what it looks like"),
        card(swatch_rows(surfaces), title="Surfaces & text",
             sub="Four surface levels give depth without shadows"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}</div>
<div class="mt-3">{card(f"""
<p class="u-muted">Contrast was measured for every role against the surface it renders on, in both modes
   and both styles, so all 40 combinations clear WCAG 2.1 AA for body text. Status is never carried by
   colour alone: every state pairs its colour with a word, an icon or a shape.</p>
<div class="d-flex flex-wrap gap-2">
  {status("Operational", "success")}{status("Degraded", "warning")}{status("Down", "danger")}
  {status("Shipped", "info")}{status("Draft", "")}
</div>""", title="How colour carries meaning")}</div>'''


def typography(head):
    scale = "".join(f'''<div class="token-row">
  <span class="token-name u-mono">{v}</span>
  <span style="font-size:var({v});line-height:1.2;font-weight:{w}">{s}</span>
</div>''' for v, s, w in [
        ("--fs-4xl", "Display", 700), ("--fs-3xl", "Heading 1", 700),
        ("--fs-2xl", "Heading 2", 600), ("--fs-xl", "Heading 3", 600),
        ("--fs-lg", "Heading 4", 600), ("--fs-md", "Body text", 400),
        ("--fs-sm", "Small text", 400), ("--fs-xs", "Caption", 400),
        ("--fs-2xs", "Micro label", 500),
    ])

    samples = '''<h1>The quick brown fox</h1>
<h2>Jumps over the lazy dog</h2>
<h3>Pack my box with five dozen jugs</h3>
<p>Body copy is set in IBM Plex Sans at a measure of roughly 70 characters, which is where prose stays
   comfortable to read. Line height is looser than a heading needs because the eye has further to travel
   back to the start of the next line.</p>
<p><small class="u-muted">Small text carries captions, hints and metadata.</small></p>
<blockquote class="blockquote"><p>A dashboard is read at a glance, so its type has to work at a
   glance too.</p></blockquote>
<p>Inline <code>code</code> and <a href="#">links</a> sit inside body copy without disturbing the line.</p>
<p class="u-num">Tabular figures: 1,284,300 · 09/27 · $318.82 · 148ms</p>'''

    return f'''{head("Typography", "One family for the interface, one for anything machine-readable.")}
{row([
        card(scale, title="Type scale", sub="Nine steps, fluid where it earns it"),
        card(samples, title="In use"),
    ], ["col-12 col-xl-5", "col-12 col-xl-7"])}
<div class="mt-3">{card(f"""
<div class="row g-4">
  <div class="col-12 col-md-6">
    <p class="form-label">IBM Plex Sans — the interface</p>
    <p style="font-size:var(--fs-lg)">Sidebar labels, headings, body copy, buttons, form fields.</p>
    <p class="u-muted mb-0">Chosen because it was drawn for screens and for data-heavy software, and
       because its numerals stay distinct at 12px where most grotesques blur.</p>
  </div>
  <div class="col-12 col-md-6">
    <p class="form-label">IBM Plex Mono — machine-readable content</p>
    <p class="u-mono" style="font-size:var(--fs-lg)">SKU ATL-884 · nx_live_8f2a…4c91</p>
    <p class="u-muted mb-0">Reserved for figures in tables, identifiers, keys, timings and code —
       anywhere character alignment does real work. Never used decoratively.</p>
  </div>
</div>""", title="The two families")}</div>'''


def spacing(head):
    steps = "".join(f'''<div class="token-row">
  <span class="token-name u-mono">{v}</span>
  <span class="token-chip" style="background:var(--primary-soft);width:var({v});height:20px;border-radius:2px"></span>
  <span class="token-value u-num">{px}</span>
</div>''' for v, px in [("--sp-1", "4px"), ("--sp-2", "8px"), ("--sp-3", "12px"), ("--sp-4", "16px"),
                        ("--sp-5", "24px"), ("--sp-6", "32px"), ("--sp-7", "48px"), ("--sp-8", "64px"),
                        ("--sp-9", "96px")])

    radii = "".join(f'''<div class="token-row">
  <span class="token-name u-mono">{v}</span>
  <span class="token-chip" style="background:var(--primary-soft);border:1px solid var(--primary);
        width:56px;height:36px;border-radius:var({v})"></span>
  <span class="token-value">{d}</span>
</div>''' for v, d in [("--radius-sm", "Chips, badges, small controls"),
                       ("--radius-md", "Buttons, inputs, cards"),
                       ("--radius-lg", "Panels, modals, popovers"),
                       ("--radius-xl", "Feature surfaces"),
                       ("--radius-pill", "Pills and toggles")])

    shadows = "".join(f'''<div class="token-row">
  <span class="token-name u-mono">{v}</span>
  <span class="token-chip" style="background:var(--surface);box-shadow:var({v});width:56px;height:36px;
        border-radius:var(--radius-md)"></span>
  <span class="token-value">{d}</span>
</div>''' for v, d in [("--shadow-xs", "Barely lifted"), ("--shadow-sm", "Resting cards, if any"),
                       ("--shadow-md", "Dropdowns, popovers"), ("--shadow-lg", "Modals, toasts"),
                       ("--shadow-xl", "The customizer panel")])

    return f'''{head("Spacing & radius", "A 4px grid, five radii and five elevations. Nothing else.")}
{row([
        card(steps, title="Spacing scale", sub="Every gap in the system is one of these nine"),
        card(radii, title="Radius scale", sub="Size follows the size of the thing it wraps"),
        card(shadows, title="Elevation", sub="Shadow is reserved for what genuinely floats"),
    ], ["col-12 col-lg-4"] * 3)}
<div class="mt-3">{card('''
<p class="u-muted mb-0">Surfaces at rest are defined by a 1px border, not a shadow. This is the single
   biggest reason the interface reads as software rather than as a deck of marketing cards — and it is
   why dark mode needed four distinct surface levels instead of one surface and a lot of drop shadow.</p>''',
                        title="Why cards have borders, not shadows")}</div>'''


def icons(head):
    groups = [
        ("Navigation", ["house", "grid-1x2", "list", "chevron-right", "chevron-down", "arrow-left",
                        "arrow-right", "box-arrow-right", "three-dots", "layout-sidebar"]),
        ("Actions", ["plus-lg", "pencil", "trash", "files", "download", "upload", "arrow-clockwise",
                     "check-lg", "x-lg", "clipboard"]),
        ("Status", ["check-circle-fill", "exclamation-triangle-fill", "x-circle-fill", "info-circle-fill",
                    "shield-check", "activity", "hourglass-split", "flag"]),
        ("Communication", ["envelope", "chat-dots", "bell", "send", "telephone", "megaphone",
                           "chat-left-text", "reply"]),
        ("Files", ["folder2-open", "file-earmark", "file-earmark-pdf", "file-earmark-image",
                   "file-earmark-code", "file-earmark-zip", "cloud-arrow-up", "paperclip"]),
        ("Commerce", ["bag", "bag-check", "cart", "credit-card", "receipt", "tags", "box-seam", "truck"]),
        ("Analytics", ["graph-up-arrow", "bar-chart", "pie-chart", "speedometer2", "funnel",
                       "percent", "calculator", "clipboard-data"]),
        ("Technology", ["cpu", "gpu-card", "hdd-network", "database", "terminal", "code-slash",
                        "diagram-3", "git"]),
    ]
    out = ""
    for name, ic in groups:
        cells = "".join(f'''<div class="icon-cell">
  <i class="bi bi-{i}" aria-hidden="true"></i>
  <span class="u-mono">{i}</span>
</div>''' for i in ic)
        out += card(f'<div class="icon-grid">{cells}</div>', title=name) + '<div class="mb-3"></div>'

    return f'''{head("Icons", "Bootstrap Icons, used consistently. Every icon has a text label or an aria-label.")}
{out}'''


def charts_page(head):
    ids = [
        ("chart-line", "Line", "Trend over time"),
        ("chart-area", "Area", "Trend with volume"),
        ("chart-bar", "Bar", "Comparison across categories"),
        ("chart-hbar", "Horizontal bar", "Comparison with long labels"),
        ("chart-pie", "Pie", "Parts of a whole, few slices"),
        ("chart-doughnut", "Doughnut", "Parts of a whole, with a centre"),
        ("chart-radar", "Radar", "Several axes at once"),
        ("chart-polar", "Polar area", "Magnitude around a circle"),
        ("chart-scatter", "Scatter", "Correlation between two values"),
        ("chart-bubble", "Bubble", "Correlation with a third dimension"),
        ("chart-mixed", "Mixed", "Bars and a line together"),
    ]
    cards_ = [chart(i, title=n, sub=d, height="chart-h-sm") for i, n, d in ids]

    spark = card('''<div class="row g-3">
  <div class="col-6 col-md-3"><p class="metric-label mb-1">Revenue</p>
    <canvas data-spark="30,34,33,38,40,44,42,48,51,55,58,62" height="40"></canvas></div>
  <div class="col-6 col-md-3"><p class="metric-label mb-1">Sessions</p>
    <canvas data-spark="60,58,59,55,54,52,53,49,48,47,45,44" height="40"></canvas></div>
  <div class="col-6 col-md-3"><p class="metric-label mb-1">Signups</p>
    <canvas data-spark="12,14,15,14,17,19,18,22,24,23,26,29" height="40"></canvas></div>
  <div class="col-6 col-md-3"><p class="metric-label mb-1">Errors</p>
    <canvas data-spark="18,16,17,14,13,14,11,10,9,8,8,6" height="40"></canvas></div>
</div>''', title="Sparklines",
                 sub="Drawn straight to canvas — a dashboard row can carry a dozen without a chart instance each")

    return f'''{head("Charts", "Every chart follows the theme. Switch palette, mode or style and watch.")}
<div class="alert alert-info" role="alert"><i class="bi bi-info-circle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">Try it</p>
  <p class="mb-0">Change the palette in the customizer: series colours are derived from the active
  primary, so they stay related to the theme instead of dropping in a stock ramp. Switch to neon and
  the strokes and arcs pick up a canvas glow.</p></div></div>
{spark}
<div class="mt-3">{row(cards_, ["col-12 col-md-6 col-xl-4"] * len(cards_))}</div>'''


def maps(head):
    def schematic(pins, cls=""):
        pin_html = "".join(
            f'<span class="map-pin {p[3]}" style="left:{p[0]}%;top:{p[1]}%" title="{p[2]}">'
            f'<span class="sr-only">{p[2]}</span></span>' for p in pins)
        return f'''<div class="map-shell {cls}">
  <svg viewBox="0 0 400 240" preserveAspectRatio="none" aria-hidden="true">
    <rect class="map-land" x="18" y="30" width="120" height="86" rx="14"></rect>
    <rect class="map-land" x="152" y="18" width="96" height="64" rx="12"></rect>
    <rect class="map-land" x="196" y="96" width="150" height="104" rx="18"></rect>
    <rect class="map-land" x="40" y="132" width="112" height="76" rx="16"></rect>
    ''' + "".join(f'<line class="map-grid-line" x1="{x}" y1="0" x2="{x}" y2="240"></line>'
                  for x in range(0, 401, 40)) + "".join(
            f'<line class="map-grid-line" x1="0" y1="{y}" x2="400" y2="{y}"></line>'
            for y in range(0, 241, 40)) + '''
  </svg>
  ''' + pin_html + '''
</div>'''

    basic = schematic([(30, 40, "Dublin", ""), (58, 30, "London", ""), (72, 62, "Berlin", "")])
    markers = schematic([(22, 52, "Lisbon", ""), (38, 36, "Dublin", "map-pulse"),
                         (60, 28, "London", ""), (74, 58, "Berlin", ""), (48, 74, "Madrid", "")])
    heat = schematic([(28, 44, "High demand", "map-pulse"), (56, 34, "High demand", "map-pulse"),
                      (70, 60, "Medium demand", ""), (40, 70, "Low demand", "")])

    controls = '''<div class="map-controls">
  <button type="button" class="btn btn-ghost btn-icon" aria-label="Zoom in"><i class="bi bi-plus-lg"></i></button>
  <button type="button" class="btn btn-ghost btn-icon" aria-label="Zoom out"><i class="bi bi-dash-lg"></i></button>
  <button type="button" class="btn btn-ghost btn-icon" aria-label="Recentre"><i class="bi bi-crosshair"></i></button>
</div>'''

    locations = card(ranked([
        ("Ireland", 4820, "4,820"), ("United Kingdom", 3910, "3,910"),
        ("Germany", 2640, "2,640"), ("Portugal", 1880, "1,880"), ("Spain", 1420, "1,420"),
    ]), title="Sessions by country")

    return f'''{head("Maps", "Schematic maps drawn in CSS and SVG — no tiles, no API key, no network call.")}
<div class="alert alert-info" role="alert"><i class="bi bi-info-circle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">Why these are schematic</p>
  <p class="mb-0">A real tile layer needs an API key and a network connection, which would break the
  promise that this template runs from a folder. These are honest placeholders: swap in Leaflet or
  Mapbox and keep the surrounding chrome.</p></div></div>
{row([
        card(basic, title="Basic map", flush=False),
        card(markers + controls, title="Marker map", sub="With controls and a live pin"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}
<div class="mt-3">{row([
        card(heat, title="Demand overlay", sub="Pulse marks the busiest regions"),
        locations,
    ], ["col-12 col-xl-7", "col-12 col-xl-5"])}</div>'''


def responsive_lab(head):
    widths = [320, 375, 430, 768, 1024, 1440]
    buttons = "".join(
        f'<button type="button" class="seg-btn{" active" if w == 375 else ""}" data-viewport="{w}" '
        f'aria-pressed="{"true" if w == 375 else "false"}">{w}</button>' for w in widths)

    return f'''{head("Responsive lab", "Preview any page of this template at a real device width.")}
<section class="card">
  <div class="card-header flex-wrap gap-2">
    <div class="seg" role="group" aria-label="Viewport width" id="vp-widths">{buttons}</div>
    <div class="card-actions">
      <select class="form-select form-select-sm" id="vp-page" aria-label="Page to preview" style="max-width:240px">
        <option value="../../index.html">Analytics dashboard</option>
        <option value="../dashboards/ai.html">AI dashboard</option>
        <option value="../applications/kanban.html">Kanban board</option>
        <option value="../applications/chat.html">Chat</option>
        <option value="../tables/data-table.html">Data table</option>
        <option value="../tables/mobile.html">Mobile table strategies</option>
        <option value="../forms/elements.html">Form controls</option>
        <option value="../e-commerce/invoice-detail.html">Invoice</option>
        <option value="../authentication/login.html">Sign in</option>
      </select>
    </div>
  </div>
  <div class="card-body">
    <div class="viewport-bar">
      <span class="u-mono" id="vp-label">375 × 812</span>
      <span class="u-subtle">iPhone-class width</span>
    </div>
    <div class="viewport-frame" id="vp-frame" style="width:375px">
      <iframe id="vp-iframe" src="../../index.html" title="Responsive preview" loading="lazy"></iframe>
    </div>
  </div>
</section>

<div class="mt-3">{card('''
<p class="u-muted">Every page in this template was designed at these widths rather than scaled down
   from the desktop layout. Three things change structurally, not just visually:</p>
<ul class="stack-list" style="font-size:var(--fs-sm)">
  <li class="media-row"><i class="bi bi-1-circle nav-icon"></i>
    <div class="media-row-main">The sidebar stops being a rail and becomes an overlay with a backdrop,
      a focus trap and Escape-to-close — a dialog in every way that matters to a keyboard user.</div></li>
  <li class="media-row"><i class="bi bi-2-circle nav-icon"></i>
    <div class="media-row-main">Three-pane applications collapse to one pane with explicit back
      navigation, because a shrunken three-pane layout is unusable at 375px.</div></li>
  <li class="media-row"><i class="bi bi-3-circle nav-icon"></i>
    <div class="media-row-main">Each table picks a strategy that suits its data: scroll, stack,
      priority columns or expandable rows.</div></li>
</ul>''', title="What actually changes")}</div>'''


def system_status(head):
    services = [
        ("API", "Operational", "success", 99.98),
        ("Database", "Operational", "success", 99.99),
        ("Object storage", "Operational", "success", 99.97),
        ("Authentication", "Operational", "success", 100.0),
        ("Email delivery", "Degraded", "warning", 98.42),
        ("Search", "Operational", "success", 99.61),
    ]

    def bars(seed):
        out = ""
        for i in range(60):
            v = (seed * 7 + i * 13) % 100
            tone = "is-down" if v > 96 else ("is-warn" if v > 90 else "is-ok")
            out += f'<span class="{tone}"></span>'
        return f'<div class="uptime-bar" aria-hidden="true">{out}</div>'

    rows_ = "".join(f'''<div class="card mb-3"><div class="card-body">
  <div class="d-flex flex-wrap align-items-center gap-2 mb-2">
    <span class="fw-semibold">{n}</span>
    <span class="ms-auto d-flex align-items-center gap-3">
      <span class="u-num u-muted" style="font-size:var(--fs-sm)">{u}% uptime</span>
      {status(s, t)}</span>
  </div>
  {bars(i + 1)}
  <div class="d-flex justify-content-between u-subtle mt-1" style="font-size:var(--fs-xs)">
    <span>60 days ago</span><span>Today</span></div>
</div></div>''' for i, (n, s, t, u) in enumerate(services))

    incidents = card(timeline([
        ("bi-exclamation-triangle", "warning", "Email delivery delayed",
         "Our provider is throttling outbound mail. Messages are queued, not lost.", "Investigating · 40 minutes ago"),
        ("bi-check2", "success", "Search latency resolved",
         "A replica finished reindexing and p99 returned to 120ms.", "Resolved · yesterday"),
        ("bi-check2", "success", "Scheduled maintenance complete",
         "Database upgraded to 16.4 with no downtime.", "Completed · 28 Aug"),
    ]), title="Recent incidents")

    return f'''{head("System status", "Live health of every service.",
                     actions=btn("Subscribe to updates", variant="outline-secondary", icon="bi-bell"))}
<div class="alert alert-warning" role="alert"><i class="bi bi-exclamation-triangle-fill" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">One service is degraded</p>
  <p class="mb-0">Email delivery is slower than usual. Everything else is operating normally.</p></div></div>
{row([f'<div>{rows_}</div>', incidents], ["col-12 col-xl-7", "col-12 col-xl-5"])}'''


def notifications(head):
    def item(icon, tone, title, text, when, unread):
        return f'''<li class="media-row{" is-unread" if unread else ""}">
  <span class="timeline-marker is-{tone}"><i class="bi {icon}" aria-hidden="true"></i></span>
  <div class="media-row-main">
    <div class="media-row-title">{title}</div>
    <div class="u-muted" style="font-size:var(--fs-sm)">{text}</div>
    <time class="timeline-time">{when}</time>
  </div>
  <div class="media-row-end">
    {'<span class="nav-dot" title="Unread"></span>' if unread else ''}
    {icon_btn("bi-x", "Dismiss this notification")}
  </div>
</li>'''

    today = "".join([
        item("bi-rocket-takeoff", "primary", "Dana Reyes approved your deploy",
             "Release 4.2 went to 100% of traffic.", "4 minutes ago", True),
        item("bi-bag-check", "success", "Order #48210 needs a refund decision",
             "Priya Raman requested a return within the window.", "22 minutes ago", True),
        item("bi-exclamation-triangle", "warning", "Email delivery is degraded",
             "Outbound mail is queued while our provider throttles.", "40 minutes ago", True),
    ])
    earlier = "".join([
        item("bi-person-plus", "info", "Jonas Weber accepted your invitation",
             "They joined as a Member on Northwind Labs.", "Yesterday", False),
        item("bi-key", "info", "Production API key rotated",
             "The previous key was revoked immediately.", "Yesterday", False),
        item("bi-credit-card", "warning", "Card ending 4242 expires soon",
             "Update it before 09/27 to avoid a failed charge.", "3 days ago", False),
        item("bi-check2-circle", "success", "Nightly backup verified",
             "1.8 TB written with zero errors.", "4 days ago", False),
    ])

    return f'''{head("Notifications", "Everything that happened, newest first.",
                     actions=f'{btn("Mark all read", variant="outline-secondary", icon="bi-check2-all")} '
                             f'{btn("Settings", variant="ghost", icon="bi-gear", href="../settings/general.html")}')}
<div class="d-flex flex-wrap gap-2 mb-3">
  <span class="chip chip-active">All</span><span class="chip">Unread</span>
  <span class="chip">Deploys</span><span class="chip">Billing</span><span class="chip">Team</span>
</div>
{row([
        card(f'<ul class="stack-list mb-0">{today}</ul>', title="Today", flush=False)
        + '<div class="mb-3"></div>'
        + card(f'<ul class="stack-list mb-0">{earlier}</ul>', title="Earlier"),
        card(empty("bi-bell-slash", "Nothing muted",
                   "Notifications you mute will collect here so they stay out of the main list.",
                   btn("Manage muted topics", variant="outline-secondary", size="sm")),
             title="Muted"),
    ], ["col-12 col-xl-8", "col-12 col-xl-4"])}'''
