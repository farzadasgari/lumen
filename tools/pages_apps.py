from parts import (avatar, badge, btn, card, empty, icon_btn, progress, status)

OPEN_EVENT = 'data-bs-toggle="modal" data-bs-target="#event-modal"'
OPEN_UPLOAD = 'data-bs-toggle="modal" data-bs-target="#upload-modal"'


def mail(head):
    folders = [
        ("bi-inbox", "Inbox", "12", True), ("bi-star", "Starred", "", False),
        ("bi-send", "Sent", "", False), ("bi-file-earmark", "Drafts", "3", False),
        ("bi-exclamation-octagon", "Spam", "", False), ("bi-trash", "Trash", "", False),
    ]
    folder_html = "".join(
        f'<a class="mail-folder{" active" if active else ""}" href="#">'
        f'<i class="bi {icon}" aria-hidden="true"></i><span>{name}</span>'
        + (f'<span class="nav-count">{count}</span>' if count else "")
        + "</a>" for icon, name, count, active in folders
    )

    labels = "".join(
        f'<a class="mail-folder" href="#"><span class="badge-dot badge-{tone}"></span><span>{name}</span></a>'
        for name, tone in [("Customers", "success"), ("Billing", "warning"),
                           ("Engineering", "info"), ("Recruiting", "primary")]
    )

    messages = [
        ("DR", "Dana Reyes", "Deploy window for 4.2",
         "The canary looked clean for twenty minutes, so I opened it to everyone.", "09:24", True, True),
        ("NW", "Northwind Labs", "Re: Enterprise contract", "Legal came back with two changes to the DPA — both minor.",
         "08:51", True, False),
        ("MB", "Marcus Bell", "Helix pricing follow-up", "They want the annual figure before Thursday's call.",
         "Yesterday", False, True),
        ("IC", "Ines Costa", "Invoice INV-2214 tax rate", "Can we confirm the rate before this goes out to Northwind?",
         "Yesterday", False, False),
        ("AB", "Aoife Byrne", "Design review notes", "Three things on the empty states, one on the mobile table.",
         "Tue", False, False),
        ("TV", "Tomás Vidal", "Search latency postmortem", "Root cause was the replica reindex, not the query planner.",
         "Tue", False, False),
        ("SY", "Sync Bot", "Nightly backup complete", "1.8 TB written, verified, 0 errors.", "Mon", False, False),
    ]

    msg_html = ""
    for i, (init, who, subject, excerpt, when, unread, starred) in enumerate(messages):
        msg_html += f'''<li class="mail-item{" is-unread" if unread else ""}{" is-active" if i == 0 else ""}">
  <input class="form-check-input" type="checkbox" aria-label="Select message from {who}">
  <button type="button" class="mail-star{" is-on" if starred else ""}" aria-label="Star this message" aria-pressed="{"true" if starred else "false"}">
    <i class="bi bi-star{"-fill" if starred else ""}" aria-hidden="true"></i></button>
  <a class="mail-excerpt" href="#">
    <span class="mail-from">{who}</span>
    <span class="mail-subject u-truncate">{subject}</span>
    <span class="u-truncate u-muted d-none d-md-inline"> — {excerpt}</span>
    <span class="mail-time">{when}</span>
  </a>
</li>'''

    return f'''{head("Mail", "Shared team inbox.",
                     actions=btn("Compose", icon="bi-pencil-square", attrs='data-bs-toggle="modal" data-bs-target="#compose-modal"'))}

<div class="app-frame-3">
  <aside class="app-pane" aria-label="Folders">
    <div class="app-pane-head">
      <span class="fw-semibold">Folders</span>
    </div>
    <div class="app-pane-body p-2">
      {folder_html}
      <div class="nav-section mt-3"><span class="nav-section-title">Labels</span></div>
      {labels}
      <div class="mt-3 p-2">
        <div class="d-flex justify-content-between mb-1" style="font-size:var(--fs-xs)">
          <span class="u-muted">Storage</span><span class="u-num">6.4 / 15 GB</span>
        </div>
        {progress(43)}
      </div>
    </div>
  </aside>

  <section class="app-pane" aria-label="Message list">
    <div class="app-pane-head">
      <input class="form-control form-control-sm" type="search" placeholder="Search mail…" aria-label="Search mail">
      {icon_btn("bi-arrow-clockwise", "Refresh")}
    </div>
    <div class="app-pane-body">
      <ul class="stack-list mb-0">{msg_html}</ul>
    </div>
  </section>

  <article class="app-pane" aria-label="Message">
    <div class="app-pane-head">
      <button type="button" class="pane-back btn btn-ghost btn-icon d-xl-none" aria-label="Back to messages">
        <i class="bi bi-arrow-left" aria-hidden="true"></i></button>
      <span class="fw-semibold u-truncate">Deploy window for 4.2</span>
      <span class="ms-auto d-flex gap-1">
        {icon_btn("bi-archive", "Archive")}{icon_btn("bi-trash", "Delete")}{icon_btn("bi-three-dots", "More")}
      </span>
    </div>
    <div class="app-pane-body p-4">
      <div class="d-flex align-items-center gap-3 mb-4">
        {avatar("DR", cls="avatar-lg avatar-primary")}
        <div>
          <div class="fw-semibold">Dana Reyes</div>
          <div class="u-muted" style="font-size:var(--fs-sm)">to Platform team · 09:24</div>
        </div>
        <span class="ms-auto">{badge("Engineering", "info")}</span>
      </div>
      <p>Morning — the 4.2 canary held at 5% of traffic for twenty minutes with no change in error rate
         or p99, so I opened it to everyone at 09:10.</p>
      <p>Two things worth watching today:</p>
      <ul>
        <li>Search latency briefly touched 400ms during the replica reindex. It settled on its own,
            but I have left an alert in place until tomorrow.</li>
        <li>The billing migration is still behind a flag. Ines wants one more pass at the invoice
            totals before we turn it on.</li>
      </ul>
      <p>Rollback is one command if anything moves — the previous build is still warm.</p>
      <p class="u-muted mb-0">— Dana</p>

      <div class="mt-4 pt-4 border-top">
        <label class="form-label" for="mail-reply">Reply</label>
        <textarea class="form-control" id="mail-reply" rows="3" placeholder="Write a reply…"></textarea>
        <div class="d-flex gap-2 mt-2">
          {btn("Send reply", icon="bi-send")}
          {icon_btn("bi-paperclip", "Attach a file")}
        </div>
      </div>
    </div>
  </article>
</div>

<div class="modal fade" id="compose-modal" tabindex="-1" aria-labelledby="compose-title" aria-hidden="true">
  <div class="modal-dialog modal-lg modal-dialog-scrollable">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title h5" id="compose-title">New message</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <form data-validate data-success-title="Message sent">
        <div class="modal-body">
          <div class="mb-3"><label class="form-label" for="c-to">To</label>
            <input class="form-control" type="email" id="c-to" required placeholder="name@company.com">
            <div class="invalid-feedback"></div></div>
          <div class="mb-3"><label class="form-label" for="c-sub">Subject</label>
            <input class="form-control" type="text" id="c-sub" required>
            <div class="invalid-feedback"></div></div>
          <div><label class="form-label" for="c-body">Message</label>
            <textarea class="form-control" id="c-body" rows="8"></textarea></div>
        </div>
        <div class="modal-footer">
          {icon_btn("bi-paperclip", "Attach a file")}
          <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Save draft</button>
          <button type="submit" class="btn btn-primary"><i class="bi bi-send" aria-hidden="true"></i>Send</button>
        </div>
      </form>
    </div>
  </div>
</div>'''


def chat(head):
    convos = [
        ("DR", "Dana Reyes", "The canary looked clean — opening it up.", "09:24", "2", "online", True),
        ("MB", "Marcus Bell", "Sent you the Helix numbers.", "08:12", "", "online", False),
        ("PT", "Platform team", "Ines: rolling the reindex back now", "Yesterday", "5", "", False),
        ("IC", "Ines Costa", "Can you check the tax rate?", "Yesterday", "", "away", False),
        ("AB", "Aoife Byrne", "Design review moved to Thursday.", "Tue", "", "offline", False),
        ("TV", "Tomás Vidal", "Postmortem doc is ready for comments.", "Mon", "", "offline", False),
    ]
    conv_html = ""
    for init, name, preview, when, unread, st, active in convos:
        conv_html += f'''<li>
  <a class="conv-item{" is-active" if active else ""}" href="#">
    {avatar(init, cls="avatar-primary" if active else "", status=st)}
    <span class="conv-main">
      <span class="conv-name">
        <span class="u-truncate">{name}</span>
        <span class="conv-time">{when}</span>
      </span>
      <span class="conv-preview">{preview}</span>
    </span>
    {f'<span class="nav-count">{unread}</span>' if unread else ''}
  </a>
</li>'''

    return f'''{head("Chat", "Direct messages and team channels.")}

<div class="app-frame">
  <aside class="app-pane" aria-label="Conversations">
    <div class="app-pane-head">
      <input class="form-control form-control-sm" type="search" placeholder="Search conversations…"
             aria-label="Search conversations">
      {icon_btn("bi-pencil-square", "New conversation")}
    </div>
    <div class="app-pane-body">
      <ul class="stack-list mb-0">{conv_html}</ul>
    </div>
  </aside>

  <section class="app-pane" aria-label="Conversation">
    <div class="app-pane-head">
      <button type="button" class="pane-back btn btn-ghost btn-icon d-lg-none" aria-label="Back to conversations">
        <i class="bi bi-arrow-left" aria-hidden="true"></i></button>
      {avatar("DR", cls="avatar-sm avatar-primary", status="online")}
      <span>
        <span class="fw-semibold d-block" style="line-height:1.2">Dana Reyes</span>
        <span class="u-subtle" style="font-size:var(--fs-xs)">Online</span>
      </span>
      <span class="ms-auto d-flex gap-1">
        {icon_btn("bi-telephone", "Start a call")}
        {icon_btn("bi-info-circle", "Conversation details")}
      </span>
    </div>

    <div class="app-pane-body chat-thread" id="chat-thread">
      <div class="chat-day"><span>Today</span></div>

      <div class="chat-msg">
        {avatar("DR", cls="avatar-sm")}
        <div><div class="chat-bubble">Morning. Canary has been at 5% for fifteen minutes and error rate has not moved.</div>
        <div class="chat-meta">09:09</div></div>
      </div>

      <div class="chat-msg">
        {avatar("DR", cls="avatar-sm")}
        <div><div class="chat-bubble">p99 is 148ms, which is actually better than the current build.</div>
        <div class="chat-meta">09:10</div></div>
      </div>

      <div class="chat-msg is-mine">
        <div><div class="chat-bubble">Nice. Any movement on search latency after the reindex?</div>
        <div class="chat-meta">09:18 · Read</div></div>
      </div>

      <div class="chat-msg">
        {avatar("DR", cls="avatar-sm")}
        <div><div class="chat-bubble">Settled back to 120ms on its own. I left the alert up until tomorrow just in case.</div>
        <div class="chat-meta">09:24</div></div>
      </div>

      <div class="chat-msg">
        {avatar("DR", cls="avatar-sm")}
        <div><div class="typing" role="status" aria-label="Dana is typing"><span></span><span></span><span></span></div></div>
      </div>
    </div>

    <form class="chat-composer" id="chat-form">
      <label class="sr-only" for="chat-input">Write a message</label>
      {icon_btn("bi-paperclip", "Attach a file")}
      <input class="form-control" id="chat-input" type="text" placeholder="Write a message…" autocomplete="off">
      {icon_btn("bi-emoji-smile", "Insert an emoji")}
      <button type="submit" class="btn btn-primary btn-icon" aria-label="Send message">
        <i class="bi bi-send" aria-hidden="true"></i></button>
    </form>
  </section>
</div>'''


def calendar(head):
    return f'''{head("Calendar", "Team schedule for September 2026.",
                     actions=btn("Today", variant="outline-secondary") + " " + btn("New event", icon="bi-plus-lg", attrs=OPEN_EVENT))}

<section class="card">
  <div class="card-header">
    <div class="d-flex align-items-center gap-2">
      <button type="button" class="btn btn-ghost btn-icon" data-cal-nav="prev" aria-label="Previous month">
        <i class="bi bi-chevron-left" aria-hidden="true"></i></button>
      <h2 class="h6 mb-0" id="cal-title">September 2026</h2>
      <button type="button" class="btn btn-ghost btn-icon" data-cal-nav="next" aria-label="Next month">
        <i class="bi bi-chevron-right" aria-hidden="true"></i></button>
    </div>
    <div class="card-actions">
      <div class="seg" role="group" aria-label="Calendar view">
        <button type="button" class="seg-btn active" data-cal-view="month" aria-pressed="true">Month</button>
        <button type="button" class="seg-btn" data-cal-view="week">Week</button>
        <button type="button" class="seg-btn" data-cal-view="day">Day</button>
        <button type="button" class="seg-btn" data-cal-view="agenda">Agenda</button>
      </div>
    </div>
  </div>

  <div class="card-body p-0">
    <div class="cal-grid" id="cal-grid" role="grid" aria-labelledby="cal-title"></div>
  </div>
</section>

<section class="card mt-3 mt-xl-4">
  <div class="card-header">
    <h2 class="h6 mb-0" id="cal-day-title">Selected day</h2>
  </div>
  <div class="card-body" id="cal-day-events"></div>
</section>

<div class="modal fade" id="event-modal" tabindex="-1" aria-labelledby="event-title" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title h5" id="event-title">New event</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <form data-validate data-success-title="Event created">
        <div class="modal-body">
          <div class="mb-3"><label class="form-label" for="ev-title">Title</label>
            <input class="form-control" id="ev-title" type="text" required>
            <div class="invalid-feedback"></div></div>
          <div class="row g-3 mb-3">
            <div class="col-12 col-sm-6"><label class="form-label" for="ev-date">Date</label>
              <input class="form-control" id="ev-date" type="date" required>
              <div class="invalid-feedback"></div></div>
            <div class="col-12 col-sm-6"><label class="form-label" for="ev-time">Time</label>
              <input class="form-control" id="ev-time" type="time"></div>
          </div>
          <div class="mb-3"><label class="form-label" for="ev-cat">Category</label>
            <select class="form-select" id="ev-cat">
              <option>Meeting</option><option>Deadline</option><option>Release</option><option>Personal</option>
            </select></div>
          <div><label class="form-label" for="ev-notes">Notes</label>
            <textarea class="form-control" id="ev-notes" rows="3"></textarea></div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
          <button type="submit" class="btn btn-primary">Create event</button>
        </div>
      </form>
    </div>
  </div>
</div>'''


def kanban(head):
    def kcard(title, tags, who, meta, prio=""):
        tag_html = "".join(f'<span class="chip">{t}</span>' for t in tags)
        return f'''<article class="kanban-card" draggable="true" tabindex="0">
  <div class="kanban-card-title">{title}</div>
  <div class="kanban-tags">{tag_html}</div>
  <div class="kanban-card-foot">
    {avatar(who, cls="avatar-xs")}
    <span class="u-subtle" style="font-size:var(--fs-xs)">{meta}</span>
    {f'<span class="ms-auto">{prio}</span>' if prio else ''}
  </div>
</article>'''

    cols = [
        ("Backlog", [
            kcard("Rewrite the invoice totals calculation", ["billing"], "IC", "ATL-118"),
            kcard("Audit colour contrast in neon light mode", ["a11y", "design"], "AB", "DS-42"),
            kcard("Replace the legacy CSV export", ["infra"], "TV", "ATL-101"),
        ]),
        ("In progress", [
            kcard("Ship the 4.2 canary to 100%", ["release"], "DR", "ATL-120", badge("High", "danger")),
            kcard("Mobile table strategy for orders", ["mobile"], "AB", "DS-38"),
        ]),
        ("In review", [
            kcard("Search latency postmortem", ["ops"], "TV", "OPS-19"),
            kcard("Helix pricing proposal", ["sales"], "MB", "CRM-77", badge("Medium", "warning")),
        ]),
        ("Done", [
            kcard("Reconcile invoice totals", ["billing"], "IC", "ATL-114"),
            kcard("Nightly backup verification", ["infra"], "SY", "OPS-12"),
        ]),
    ]

    col_html = ""
    for name, cards in cols:
        col_html += f'''<section class="kanban-col" aria-label="{name}">
  <div class="kanban-col-head">
    <span class="kanban-col-title">{name}</span>
    <span class="kanban-col-count">{len(cards)}</span>
    {icon_btn("bi-plus-lg", "Add a card to " + name)}
  </div>
  <div class="kanban-cards">{"".join(cards)}
    <div class="empty" data-kanban-empty hidden>
      <p class="u-muted mb-0">Nothing here yet. Drag a card across.</p>
    </div>
  </div>
</section>'''

    return f'''{head("Tasks", "Drag cards between columns, or move them with the keyboard.",
                     actions=f'{btn("Filter", variant="outline-secondary", icon="bi-funnel")} {btn("New task", icon="bi-plus-lg")}')}
<p class="u-muted d-none d-lg-block" style="font-size:var(--fs-sm)">
  Cards are focusable: press <kbd class="kbd">←</kbd> or <kbd class="kbd">→</kbd> on a focused card to move it
  between columns without a mouse.</p>
<div class="kanban" data-kanban>{col_html}</div>'''


def file_manager(head):
    files = [
        ("folder", "Brand assets", "24 items", "ft-folder", "bi-folder-fill"),
        ("folder", "Contracts", "9 items", "ft-folder", "bi-folder-fill"),
        ("folder", "Q3 reports", "12 items", "ft-folder", "bi-folder-fill"),
        ("pdf", "Northwind-DPA-signed.pdf", "1.2 MB", "", "bi-file-earmark-pdf"),
        ("doc", "Postmortem — search latency.docx", "84 KB", "", "bi-file-earmark-word"),
        ("sheet", "Revenue model 2026.xlsx", "412 KB", "", "bi-file-earmark-spreadsheet"),
        ("img", "hero-dashboard@2x.png", "3.4 MB", "", "bi-file-earmark-image"),
        ("img", "logo-mark.svg", "12 KB", "", "bi-file-earmark-image"),
        ("video", "product-walkthrough.mp4", "184 MB", "ft-video", "bi-file-earmark-play"),
        ("zip", "design-tokens.zip", "2.8 MB", "", "bi-file-earmark-zip"),
        ("code", "deploy-pipeline.yml", "6 KB", "", "bi-file-earmark-code"),
        ("pdf", "Invoice-INV-2214.pdf", "220 KB", "", "bi-file-earmark-pdf"),
    ]
    tiles = "".join(f'''<div class="file-tile" data-fm-item data-name="{name.lower()}" tabindex="0" role="button"
     aria-pressed="false" aria-label="{name}, {size}">
  <span class="file-icon {cls}"><i class="bi {icon}" aria-hidden="true"></i></span>
  <span class="file-name u-truncate">{name}</span>
  <span class="file-meta">{size}</span>
</div>''' for kind, name, size, cls, icon in files)

    return f'''{head("Files", "Shared workspace storage.",
                     actions=btn("New folder", variant="outline-secondary", icon="bi-folder-plus") + " " + btn("Upload", icon="bi-upload", attrs=OPEN_UPLOAD))}

<section class="card" data-filemanager>
  <div class="card-header flex-wrap gap-2">
    <nav aria-label="Folder path">
      <ol class="breadcrumb mb-0">
        <li class="breadcrumb-item"><a href="#">Workspace</a></li>
        <li class="breadcrumb-item"><a href="#">Shared</a></li>
        <li class="breadcrumb-item active" aria-current="page">All files</li>
      </ol>
    </nav>
    <div class="card-actions">
      <input class="form-control form-control-sm" type="search" data-fm-search
             placeholder="Search files…" aria-label="Search files" style="max-width:190px">
      <div class="seg" role="group" aria-label="View">
        <button type="button" class="seg-btn active" data-fm-view data-view="grid" aria-pressed="true"
                aria-label="Grid view"><i class="bi bi-grid-3x3-gap" aria-hidden="true"></i></button>
        <button type="button" class="seg-btn" data-fm-view data-view="list" aria-pressed="false"
                aria-label="List view"><i class="bi bi-list-ul" aria-hidden="true"></i></button>
      </div>
    </div>
  </div>

  <div class="card-body">
    <div class="d-flex align-items-center gap-3 mb-3 flex-wrap">
      <span class="u-muted" style="font-size:var(--fs-sm)" data-fm-count>12 items</span>
      <span data-fm-selection class="u-subtle" style="font-size:var(--fs-sm)"></span>
      <div class="ms-auto" style="min-width:200px">
        <div class="d-flex justify-content-between mb-1" style="font-size:var(--fs-xs)">
          <span class="u-muted">Storage</span><span class="u-num">64.2 / 200 GB</span>
        </div>
        <div class="storage-meter"><span style="width:32%"></span></div>
      </div>
    </div>

    <div class="file-grid" data-fm-items>{tiles}</div>

    <div data-fm-empty hidden>
      {empty("bi-folder2-open", "No files match", "Nothing in this folder matches your search. Try a shorter term.")}
    </div>
  </div>
</section>

<div class="modal fade" id="upload-modal" tabindex="-1" aria-labelledby="upload-title" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title h5" id="upload-title">Upload files</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <label class="dropzone" for="fm-upload">
          <i class="bi bi-cloud-arrow-up" aria-hidden="true"></i>
          <span class="fw-semibold">Drop files here</span>
          <span class="u-muted" style="font-size:var(--fs-sm)">or choose them from your computer</span>
          <input class="sr-only" type="file" id="fm-upload" multiple>
        </label>
        <ul class="stack-list mt-3" data-file-list></ul>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
        <button type="button" class="btn btn-primary" data-demo-loading>Upload</button>
      </div>
    </div>
  </div>
</div>'''
