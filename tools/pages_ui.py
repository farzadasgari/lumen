from parts import (avatar, badge, btn, card, datatable, demo, empty, field, gauge,
                   grid, icon_btn, media_rows, progress, ranked, row, row_check,
                   section, status, table, tabs, timeline, toolbar)


def buttons(head):
    variants = " ".join(btn(n.capitalize(), variant=n) for n in
                        ["primary", "secondary", "success", "danger", "warning", "info", "light", "dark"])
    outlines = " ".join(btn(n.capitalize(), variant=f"outline-{n}") for n in
                        ["primary", "secondary", "success", "danger"])
    ghosts = (btn("Ghost", variant="ghost") + " " + btn("Ghost primary", variant="ghost-primary")
              + " " + btn("Link", variant="link") + " " + btn("Gradient", variant="gradient"))
    sizes = " ".join(btn(s.upper(), variant="primary", size=s) for s in ["xs", "sm"]) + " " + \
            btn("MD", variant="primary") + " " + " ".join(
        btn(s.upper(), variant="primary", size=s) for s in ["lg", "xl"])
    shapes = (btn("Square", variant="outline-secondary", cls="btn-square") + " "
              + btn("Rounded", variant="outline-secondary") + " "
              + btn("Pill", variant="outline-secondary", cls="btn-pill") + " "
              + icon_btn("bi-heart", "Like") + " "
              + '<button type="button" class="btn btn-primary btn-circle" aria-label="Add"><i class="bi bi-plus-lg" aria-hidden="true"></i></button>')
    icons = (btn("Download", variant="primary", icon="bi-download") + " "
             + btn("Continue", variant="outline-secondary", icon_end="bi-arrow-right") + " "
             + icon_btn("bi-three-dots", "More options"))
    states = (btn("Save changes", variant="primary", attrs="data-demo-loading") + " "
              + btn("Disabled", variant="primary", attrs="disabled") + " "
              + btn("Disabled outline", variant="outline-secondary", attrs="disabled"))

    return f'''{head("Buttons", "Every variant, size, shape and state in the system.")}
{card(f"""
{demo("Solid variants", variants, '<button type="button" class="btn btn-primary">Primary</button>')}
{demo("Outline variants", outlines, '<button type="button" class="btn btn-outline-primary">Primary</button>')}
{demo("Quiet variants", ghosts, '<button type="button" class="btn btn-ghost">Ghost</button>',
      note="Ghost and link carry no border until hovered")}
{demo("Sizes", sizes, '<button type="button" class="btn btn-primary btn-sm">SM</button>')}
{demo("Shapes", shapes, '<button type="button" class="btn btn-primary btn-pill">Pill</button>')}
{demo("With icons", icons, '<button type="button" class="btn btn-primary"><i class="bi bi-download"></i>Download</button>')}
{demo("States", states, '<button type="button" class="btn btn-primary is-loading">Save changes</button>',
      note="Press Save to see the loading state — the label stays in place so the button never resizes")}
""", title="Button system")}'''


def cards_page(head):
    basic = card("<p class='mb-0'>A plain surface with a border and nothing else. The default container.</p>")
    with_head = card("<p class='mb-0'>Content sits below a titled header.</p>", title="With a header",
                     actions=icon_btn("bi-three-dots", "More"))
    with_foot = card("<p class='mb-0'>A footer holds the actions for this card.</p>", title="With a footer",
                     footer=f"{btn('Cancel', variant='outline-secondary', size='sm')} {btn('Save', size='sm')}")
    stat = f'''<article class="metric card">
  <div class="metric-head"><span class="metric-label">Revenue</span>
    <span class="metric-icon"><i class="bi bi-currency-dollar" aria-hidden="true"></i></span></div>
  <div class="metric-body"><span class="metric-value">$284.1k</span>
    <span class="delta up"><i class="bi bi-arrow-up-right" aria-hidden="true"></i>12.4%</span></div>
  <div class="metric-foot"><span class="metric-note">vs previous 30 days</span></div>
</article>'''
    profile = card(f'''<div class="text-center">
  {avatar("FA", cls="avatar-2xl avatar-primary mb-3")}
  <h3 class="h6 mb-1">Farah Adler</h3>
  <p class="u-muted mb-3">Platform lead</p>
  <div class="d-flex justify-content-center gap-2">{btn("Message", variant="outline-secondary", size="sm")}{btn("Follow", size="sm")}</div>
</div>''')
    accent = card("<p class='mb-0'>An accent card marks the one thing on the page that matters most. "
                  "Used more than once, it stops meaning anything.</p>", title="Accent", cls="card-accent")
    hoverable = card("<p class='mb-0'>Lifts on hover and on keyboard focus.</p>", title="Hoverable", cls="card-hover")
    pricing = f'''<section class="card card-hover">
  <div class="card-body text-center">
    <p class="metric-label mb-2">Team</p>
    <p class="metric-value mb-1">$29<small class="u-muted" style="font-size:var(--fs-md)">/user/mo</small></p>
    <p class="u-muted mb-3">Billed annually</p>
    <ul class="stack-list text-start mb-3" style="font-size:var(--fs-sm)">
      <li class="media-row"><i class="bi bi-check2 text-success" aria-hidden="true"></i> Unlimited projects</li>
      <li class="media-row"><i class="bi bi-check2 text-success" aria-hidden="true"></i> Role-based access</li>
      <li class="media-row"><i class="bi bi-check2 text-success" aria-hidden="true"></i> Priority support</li>
    </ul>
    {btn("Choose Team", cls="w-100")}
  </div>
</section>'''
    collapsible = f'''<section class="card">
  <div class="card-header">
    <h2 class="h6 mb-0">Collapsible</h2>
    <button class="btn btn-ghost btn-icon" data-bs-toggle="collapse" data-bs-target="#coll-demo"
            aria-expanded="true" aria-controls="coll-demo" aria-label="Toggle section">
      <i class="bi bi-chevron-up" aria-hidden="true"></i></button>
  </div>
  <div class="collapse show" id="coll-demo"><div class="card-body">
    <p class="mb-0">The body collapses; the header stays put so the control never moves.</p>
  </div></div>
</section>'''

    return f'''{head("Cards", "Containers, from a plain surface to a full statistic widget.")}
{row([basic, with_head, with_foot], ["col-12 col-md-6 col-xl-4"] * 3)}
<div class="mt-3">{row([stat, profile, accent], ["col-12 col-md-6 col-xl-4"] * 3)}</div>
<div class="mt-3">{row([hoverable, pricing, collapsible], ["col-12 col-md-6 col-xl-4"] * 3)}</div>'''


def alerts_badges(head):
    alerts = "".join(f'''<div class="alert alert-{t}" role="alert">
  <i class="bi {i}" aria-hidden="true"></i>
  <div><p class="alert-heading mb-1">{h}</p><p class="mb-0">{m}</p></div>
</div>''' for t, i, h, m in [
        ("success", "bi-check-circle-fill", "Deploy finished", "Release 4.2 is live for all traffic."),
        ("info", "bi-info-circle-fill", "Scheduled maintenance", "Search will be read-only on Sunday from 02:00 UTC."),
        ("warning", "bi-exclamation-triangle-fill", "Card expiring", "The card ending 4242 expires next month."),
        ("danger", "bi-x-circle-fill", "Payment failed", "We could not charge the card on file for INV-2211."),
    ])

    soft = " ".join(badge(n.capitalize(), n) for n in ["primary", "success", "warning", "danger", "info"])
    solid = " ".join(f'<span class="badge badge-{n} badge-solid">{n.capitalize()}</span>'
                     for n in ["primary", "success", "warning", "danger", "info"])
    outline = " ".join(f'<span class="badge badge-{n} badge-outline">{n.capitalize()}</span>'
                       for n in ["primary", "success", "warning", "danger"])
    dots = " ".join(f'<span class="badge badge-{n} badge-dot">{l}</span>'
                    for n, l in [("success", "Operational"), ("warning", "Degraded"), ("danger", "Down")])
    statuses = " ".join(status(l, t) for t, l in
                        [("success", "Paid"), ("info", "Shipped"), ("warning", "Pending"),
                         ("danger", "Refunded"), ("", "Draft")])
    chips = ('<span class="chip">billing</span> <span class="chip chip-active">design</span> '
             '<span class="chip">infra</span> <span class="chip">a11y</span>')

    return f'''{head("Alerts & badges", "Status carried by shape and words, not by colour alone.")}
{row([
        card(alerts, title="Alerts"),
        card(f"""
{demo("Soft", soft, '<span class="badge badge-success badge-soft">Success</span>')}
{demo("Solid", solid)}
{demo("Outline", outline)}
{demo("With a dot", dots, note="The dot is a second signal beside the word")}
{demo("Status pills", statuses)}
{demo("Chips", chips)}
""", title="Badges & status"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}'''


def navigation(head):
    crumbs = '''<nav aria-label="Breadcrumb"><ol class="breadcrumb mb-0">
  <li class="breadcrumb-item"><a href="#">Home</a></li>
  <li class="breadcrumb-item"><a href="#">Commerce</a></li>
  <li class="breadcrumb-item active" aria-current="page">Orders</li>
</ol></nav>'''
    pager = '''<nav aria-label="Pagination"><ul class="pagination mb-0">
  <li class="page-item disabled"><span class="page-link"><i class="bi bi-chevron-left"></i></span></li>
  <li class="page-item active" aria-current="page"><a class="page-link" href="#">1</a></li>
  <li class="page-item"><a class="page-link" href="#">2</a></li>
  <li class="page-item"><a class="page-link" href="#">3</a></li>
  <li class="page-item disabled"><span class="page-link">…</span></li>
  <li class="page-item"><a class="page-link" href="#">18</a></li>
  <li class="page-item"><a class="page-link" href="#"><i class="bi bi-chevron-right"></i></a></li>
</ul></nav>'''
    tabs_demo = tabs("demo-tabs", [
        ("a", "Overview", "<p class='mb-0'>Tab panels are focusable and announce their label.</p>", True),
        ("b", "Activity", "<p class='mb-0'>Second panel.</p>", False),
        ("c", "Settings", "<p class='mb-0'>Third panel.</p>", False),
    ])
    pills = tabs("demo-pills", [
        ("a", "Day", "<p class='mb-0'>Day view.</p>", True),
        ("b", "Week", "<p class='mb-0'>Week view.</p>", False),
        ("c", "Month", "<p class='mb-0'>Month view.</p>", False),
    ], pills=True)
    accordion = '''<div class="accordion" id="acc-demo">
  <div class="accordion-item"><h3 class="accordion-header">
    <button class="accordion-button" data-bs-toggle="collapse" data-bs-target="#acc-1"
            aria-expanded="true" aria-controls="acc-1">How does theme switching work?</button></h3>
    <div class="accordion-collapse collapse show" id="acc-1" data-bs-parent="#acc-demo">
      <div class="accordion-body">Every colour is a CSS custom property. Switching a theme rewrites a
        handful of variables on the root element; no stylesheet is swapped and no component re-renders.</div></div></div>
  <div class="accordion-item"><h3 class="accordion-header">
    <button class="accordion-button collapsed" data-bs-toggle="collapse" data-bs-target="#acc-2"
            aria-expanded="false" aria-controls="acc-2">Is the layout mirrored in RTL?</button></h3>
    <div class="accordion-collapse collapse" id="acc-2" data-bs-parent="#acc-demo">
      <div class="accordion-body">Yes. The stylesheet is written with logical properties throughout, so
        padding, borders and icon direction all flip with the document.</div></div></div>
</div>'''
    seg = '''<div class="seg" role="group" aria-label="Density">
  <button type="button" class="seg-btn active" aria-pressed="true">Comfortable</button>
  <button type="button" class="seg-btn" aria-pressed="false">Compact</button>
  <button type="button" class="seg-btn" aria-pressed="false">Spacious</button>
</div>'''
    steps = '''<ol class="steps">
  <li class="step is-done"><span class="step-label">Account</span></li>
  <li class="step is-active"><span class="step-label">Workspace</span></li>
  <li class="step"><span class="step-label">Team</span></li>
  <li class="step"><span class="step-label">Done</span></li>
</ol>'''

    return f'''{head("Navigation", "Breadcrumbs, tabs, pagination and steps.")}
{row([
        card(f'{demo("Breadcrumbs", crumbs)}{demo("Pagination", pager)}{demo("Segmented control", seg)}{demo("Steps", steps)}',
             title="Wayfinding"),
        card(f'{demo("Tabs", tabs_demo)}{demo("Pills", pills)}{demo("Accordion", accordion)}', title="Panels"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}'''


def overlays(head):
    modal_btns = (btn("Small", variant="outline-secondary", attrs='data-bs-toggle="modal" data-bs-target="#m-sm"') + " "
                  + btn("Default", variant="outline-secondary",
                        attrs='data-bs-toggle="modal" data-bs-target="#m-md"') + " "
                  + btn("Large & scrollable", variant="outline-secondary",
                        attrs='data-bs-toggle="modal" data-bs-target="#m-lg"'))
    oc_btns = " ".join(btn(l, variant="outline-secondary", attrs=f'data-bs-toggle="offcanvas" data-bs-target="#{i}"')
                       for l, i in [("From the end", "oc-end"), ("From the bottom", "oc-bottom")])
    dropdown = '''<div class="dropdown">
  <button class="btn btn-outline-secondary" data-bs-toggle="dropdown" aria-expanded="false">
    Actions <i class="bi bi-chevron-down"></i></button>
  <ul class="dropdown-menu">
    <li><button class="dropdown-item"><i class="bi bi-pencil"></i> Edit</button></li>
    <li><button class="dropdown-item"><i class="bi bi-files"></i> Duplicate</button></li>
    <li><hr class="dropdown-divider"></li>
    <li><button class="dropdown-item text-danger"><i class="bi bi-trash"></i> Delete</button></li>
  </ul></div>'''
    tips = ('<button type="button" class="btn btn-outline-secondary" data-bs-toggle="tooltip" '
            'title="Tooltips appear on hover and on keyboard focus">Tooltip</button> '
            '<button type="button" class="btn btn-outline-secondary" data-bs-toggle="popover" '
            'data-bs-title="Popover" data-bs-content="Popovers hold a little more than a tooltip can." '
            'data-bs-trigger="focus">Popover</button>')
    toasts = " ".join(
        f'<button type="button" class="btn btn-outline-secondary btn-sm" data-demo-toast="{t}" '
        f'data-toast-title="{ti}" data-toast-text="{tx}">{t.capitalize()}</button>'
        for t, ti, tx in [
            ("success", "Saved", "Your changes are live."),
            ("error", "Could not save", "The connection dropped. Try again."),
            ("warning", "Card expiring", "Update the card ending 4242."),
            ("info", "New release", "Version 4.2 is available."),
            ("loading", "Working…", "This toast stays until it is dismissed."),
        ])
    positions = " ".join(
        f'<button type="button" class="btn btn-ghost btn-sm" data-demo-toast="info" data-toast-pos="{p}" '
        f'data-toast-title="{p}" data-toast-text="Stacked in this corner.">{p}</button>'
        for p in ["top-right", "top-left", "bottom-right", "bottom-left"])

    modals = '''
<div class="modal fade" id="m-sm" tabindex="-1" aria-labelledby="m-sm-t" aria-hidden="true">
  <div class="modal-dialog modal-sm"><div class="modal-content">
    <div class="modal-header"><h2 class="modal-title h5" id="m-sm-t">Delete this order?</h2>
      <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button></div>
    <div class="modal-body"><p class="mb-0">Order #48210 will be removed. This cannot be undone.</p></div>
    <div class="modal-footer"><button class="btn btn-outline-secondary" data-bs-dismiss="modal">Keep it</button>
      <button class="btn btn-danger" data-bs-dismiss="modal">Delete order</button></div>
  </div></div></div>

<div class="modal fade" id="m-md" tabindex="-1" aria-labelledby="m-md-t" aria-hidden="true">
  <div class="modal-dialog"><div class="modal-content">
    <div class="modal-header"><h2 class="modal-title h5" id="m-md-t">Invite a teammate</h2>
      <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button></div>
    <div class="modal-body">
      <label class="form-label" for="inv-email">Email address</label>
      <input class="form-control" id="inv-email" type="email" placeholder="name@company.com">
      <p class="form-hint">They will get an invitation valid for seven days.</p></div>
    <div class="modal-footer"><button class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
      <button class="btn btn-primary" data-bs-dismiss="modal">Send invitation</button></div>
  </div></div></div>

<div class="modal fade" id="m-lg" tabindex="-1" aria-labelledby="m-lg-t" aria-hidden="true">
  <div class="modal-dialog modal-lg modal-dialog-scrollable"><div class="modal-content">
    <div class="modal-header"><h2 class="modal-title h5" id="m-lg-t">Terms of service</h2>
      <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button></div>
    <div class="modal-body">''' + "".join(
        f'<h3 class="h6 mt-3">Section {i}</h3><p>Long content scrolls inside the modal body, so the header '
        f'and the actions in the footer stay reachable at every screen size.</p>' for i in range(1, 9)) + '''</div>
    <div class="modal-footer"><button class="btn btn-outline-secondary" data-bs-dismiss="modal">Decline</button>
      <button class="btn btn-primary" data-bs-dismiss="modal">Accept</button></div>
  </div></div></div>

<div class="offcanvas offcanvas-end" tabindex="-1" id="oc-end" aria-labelledby="oc-end-t">
  <div class="offcanvas-header"><h2 class="offcanvas-title h5" id="oc-end-t">Filters</h2>
    <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button></div>
  <div class="offcanvas-body"><p>An offcanvas is the right home for filters and secondary settings.</p></div></div>

<div class="offcanvas offcanvas-bottom" tabindex="-1" id="oc-bottom" aria-labelledby="oc-bottom-t" style="height:auto">
  <div class="offcanvas-header"><h2 class="offcanvas-title h5" id="oc-bottom-t">Quick actions</h2>
    <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button></div>
  <div class="offcanvas-body"><p class="mb-0">A bottom sheet is the natural mobile equivalent of a dropdown.</p></div></div>'''

    return f'''{head("Modals & overlays", "Dialogs, sheets, dropdowns and notifications.")}
{row([
        card(f'{demo("Modals", modal_btns, note="Large modals scroll internally")}{demo("Offcanvas", oc_btns)}{demo("Dropdown", dropdown)}{demo("Tooltip & popover", tips)}',
             title="Overlays"),
        card(f'{demo("Toast types", toasts)}{demo("Stack position", positions, note="Toasts stack and pause on hover")}',
             title="Notifications"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}
{modals}'''


def feedback(head):
    spinners = ('<span class="spinner spinner-sm"></span> <span class="spinner"></span> '
                '<span class="spinner spinner-lg"></span> <span class="dots"><span></span><span></span><span></span></span> '
                '<span class="pulse-loader"></span>')
    bars = (progress(24) + progress(58, tone="success") + progress(82, tone="warning")
            + progress(96, tone="danger") + '<div class="linear-loader mt-3"></div>')
    skeleton = '''<div class="skeleton">
  <div class="d-flex gap-3 align-items-center mb-3">
    <div class="sk-circle"></div>
    <div class="flex-fill"><div class="sk-title"></div><div class="sk-text" style="width:60%"></div></div>
  </div>
  <div class="sk-text"></div><div class="sk-text"></div><div class="sk-text" style="width:75%"></div>
  <div class="sk-block mt-3"></div>
</div>'''
    gauges = f'<div class="d-flex gap-4 flex-wrap">{gauge(38, "Storage", "Storage")}{gauge(74, "GPU", "GPU")}{gauge(96, "Uptime", "Uptime")}</div>'
    btn_states = (btn("Click to load", variant="primary", attrs="data-demo-loading") + " "
                  + btn("Reload the panel", variant="outline-secondary", attrs='data-demo-skeleton="#skel-target"'))

    return f'''{head("Feedback & loading", "Every way the system says “working on it”.")}
{row([
        card(f'{demo("Spinners", spinners)}{demo("Progress", bars)}{demo("Gauges", gauges)}', title="Indicators"),
        card(demo("Skeleton", '<div id="skel-target">' + skeleton + '</div>',
                  note="Shapes match the content they stand in for")
             + demo("Button & panel states", btn_states),
             title="Placeholders"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}'''


def data_display(head):
    avatars = (avatar("FA", cls="avatar-xs") + " " + avatar("FA", cls="avatar-sm") + " " + avatar("FA")
               + " " + avatar("FA", cls="avatar-lg avatar-primary") + " " + avatar("FA", cls="avatar-xl")
               + " " + avatar("FA", cls="avatar-2xl avatar-ring"))
    statuses = " ".join(avatar(i, status=s) for i, s in
                        [("ON", "online"), ("AW", "away"), ("OF", "offline")])
    stack = ('<div class="avatar-stack">' + "".join(avatar(i) for i in ["DR", "MB", "IC", "TV"])
             + '<span class="avatar avatar-more">+6</span></div>')
    lists = media_rows([
        (avatar("DR", cls="avatar-primary", status="online"), "Dana Reyes", "Platform lead", badge("Owner", "primary")),
        (avatar("MB", status="online"), "Marcus Bell", "Account executive", badge("Admin", "info")),
        (avatar("IC", status="away"), "Ines Costa", "Billing engineer", badge("Member", "")),
    ])
    tl = timeline([
        ("bi-box-arrow-in-right", "info", "Signed in", "From Dublin, Ireland · Chrome on macOS", "09:02"),
        ("bi-bag-check", "success", "Order #48210 paid", "$284.00 by card ending 4242", "09:24"),
        ("bi-upload", "primary", "Uploaded product-walkthrough.mp4", "184 MB to Shared / Brand assets", "10:11"),
        ("bi-exclamation-triangle", "warning", "Search latency alert", "Cleared automatically after 6 minutes",
         "11:40"),
    ])
    ranks = ranked([("Organic", 42, "42%"), ("Direct", 24, "24%"), ("Referral", 15, "15%"),
                    ("Social", 12, "12%"), ("Email", 7, "7%")])

    return f'''{head("Data display", "Avatars, lists, timelines and ranked bars.")}
{row([
        card(f'{demo("Sizes", avatars)}{demo("Presence", statuses, note="Presence is a shape on the avatar, plus a title")}{demo("Stacked", stack)}',
             title="Avatars"),
        card(f'{demo("Media list", lists)}{demo("Ranked bars", ranks, note="Used instead of a pie for every top-N block")}',
             title="Lists"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}
<div class="mt-3">{row([card(tl, title="Activity timeline")], ["col-12 col-xl-8"])}</div>'''


def data_display(head):
    avatars = (avatar("FA", cls="avatar-xs") + " " + avatar("FA", cls="avatar-sm") + " " + avatar("FA")
               + " " + avatar("FA", cls="avatar-lg avatar-primary") + " " + avatar("FA", cls="avatar-xl")
               + " " + avatar("FA", cls="avatar-2xl avatar-ring"))
    statuses = " ".join(avatar(i, status=s) for i, s in
                        [("ON", "online"), ("AW", "away"), ("OF", "offline")])
    stack = ('<div class="avatar-stack">' + "".join(avatar(i) for i in ["DR", "MB", "IC", "TV"])
             + '<span class="avatar avatar-more">+6</span></div>')
    lists = media_rows([
        (avatar("DR", cls="avatar-primary", status="online"), "Dana Reyes", "Platform lead", badge("Owner", "primary")),
        (avatar("MB", status="online"), "Marcus Bell", "Account executive", badge("Admin", "info")),
        (avatar("IC", status="away"), "Ines Costa", "Billing engineer", badge("Member", "")),
    ])
    tl = timeline([
        ("bi-box-arrow-in-right", "info", "Signed in", "From Dublin, Ireland · Chrome on macOS", "09:02"),
        ("bi-bag-check", "success", "Order #48210 paid", "$284.00 by card ending 4242", "09:24"),
        ("bi-upload", "primary", "Uploaded product-walkthrough.mp4", "184 MB to Shared / Brand assets", "10:11"),
        ("bi-exclamation-triangle", "warning", "Search latency alert", "Cleared automatically after 6 minutes",
         "11:40"),
    ])
    ranks = ranked([("Organic", 42, "42%"), ("Direct", 24, "24%"), ("Referral", 15, "15%"),
                    ("Social", 12, "12%"), ("Email", 7, "7%")])

    return f'''{head("Data display", "Avatars, lists, timelines and ranked bars.")}
{row([
        card(f'{demo("Sizes", avatars)}{demo("Presence", statuses, note="Presence is a shape on the avatar, plus a title")}{demo("Stacked", stack)}',
             title="Avatars"),
        card(f'{demo("Media list", lists)}{demo("Ranked bars", ranks, note="Used instead of a pie for every top-N block")}',
             title="Lists"),
    ], ["col-12 col-xl-6", "col-12 col-xl-6"])}
<div class="mt-3">{row([card(tl, title="Activity timeline")], ["col-12 col-xl-8"])}</div>'''


def empty_states(head):
    items = [
        ("bi-bell-slash", "No notifications", "You are all caught up. New activity will appear here.",
         btn("Notification settings", variant="outline-secondary", size="sm")),
        ("bi-inbox", "Inbox zero", "Nothing left to read. Anything new will land at the top.",
         btn("Compose", size="sm", icon="bi-pencil-square")),
        ("bi-search", "No results", "Nothing matches “atlas keyboard pro”. Try fewer words.",
         btn("Clear search", variant="outline-secondary", size="sm")),
        ("bi-bag", "No orders yet", "Once a customer checks out, their order shows up here.",
         btn("Add a product", size="sm", icon="bi-plus-lg")),
        ("bi-folder2-open", "This folder is empty", "Drop files here, or upload them from your computer.",
         btn("Upload files", size="sm", icon="bi-upload")),
        ("bi-check2-circle", "No tasks assigned", "When someone assigns you work it will appear in this list.",
         btn("Browse the board", variant="outline-secondary", size="sm")),
    ]
    cards_ = [card(empty(i, t, d, a)) for i, t, d, a in items]

    errors = f'''<div class="row g-3">
  <div class="col-12 col-md-6">{card(empty("bi-wifi-off", "Cannot reach the server",
                                           "The request timed out after 30 seconds. Your work is saved locally.",
                                           btn("Try again", size="sm", icon="bi-arrow-clockwise")))}</div>
  <div class="col-12 col-md-6">{card(empty("bi-shield-lock", "You do not have access",
                                           "Ask a workspace owner to grant you the Billing role.",
                                           btn("Request access", size="sm")))}</div>
</div>'''

    return f'''{head("Empty & error states", "An empty screen is an invitation to act, not an apology.")}
{section("Empty states")}
{row(cards_, ["col-12 col-md-6 col-xl-4"] * 6)}
<div class="mt-4">{section("Error states")}{errors}</div>'''
