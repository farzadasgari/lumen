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
