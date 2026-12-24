from __future__ import annotations

import html as _html
import re


def esc(s) -> str:
    return _html.escape(str(s), quote=True)


def card(body: str, *, title: str = "", sub: str = "", actions: str = "",
         cls: str = "", body_cls: str = "", footer: str = "", flush: bool = False) -> str:
    head = ""
    if title or actions:
        head = f'''<div class="card-header">
  <div>
    <h2 class="h6 mb-0">{title}</h2>
    {f'<p class="card-title-sub mb-0">{sub}</p>' if sub else ''}
  </div>
  {f'<div class="card-actions">{actions}</div>' if actions else ''}
</div>'''
    inner = body if flush else f'<div class="card-body {body_cls}">{body}</div>'
    foot = f'<div class="card-footer">{footer}</div>' if footer else ""
    return f'<section class="card {cls}">{head}{inner}{foot}</section>'


def metric(label: str, value: str, *, delta: str = "", dir_: str = "up", note: str = "",
           icon: str = "bi-graph-up", spark: str = "", count_to: str = "",
           prefix: str = "", suffix: str = "", compact: bool = False) -> str:
    arrow = "bi-arrow-up-right" if dir_ == "up" else ("bi-arrow-down-right" if dir_ == "down" else "bi-dash")
    tone = "up" if dir_ == "up" else ("down" if dir_ == "down" else "flat")

    if count_to:
        val = (f'<span class="metric-value" data-count-to="{count_to}"'
               f'{f" data-count-prefix={chr(34)}{prefix}{chr(34)}" if prefix else ""}'
               f'{f" data-count-suffix={chr(34)}{suffix}{chr(34)}" if suffix else ""}'
               f'{" data-count-compact=" + chr(34) + "true" + chr(34) if compact else ""}>{value}</span>')
    else:
        val = f'<span class="metric-value">{value}</span>'

    return f'''<article class="metric card card-hover">
  <div class="metric-head">
    <span class="metric-label">{label}</span>
    <span class="metric-icon"><i class="bi {icon}" aria-hidden="true"></i></span>
  </div>
  <div class="metric-body">
    {val}
    {f'<span class="delta {tone}"><i class="bi {arrow}" aria-hidden="true"></i>{delta}</span>' if delta else ''}
  </div>
  <div class="metric-foot">
    {f'<span class="metric-note">{note}</span>' if note else ''}
    {f'<canvas class="metric-spark" data-spark="{spark}" height="28" aria-hidden="true"></canvas>' if spark else ''}
  </div>
</article>'''


def chart(canvas_id: str, *, title: str = "", sub: str = "", height: str = "",
          actions: str = "", legend: str = "") -> str:
    h = f" {height}" if height else ""
    body = f'<div class="chart-box{h}"><canvas id="{canvas_id}"></canvas></div>{legend}'
    return card(body, title=title, sub=sub, actions=actions)


def ranked(rows) -> str:
    out = []
    top = max((r[1] for r in rows), default=1) or 1
    for name, value, label in rows:
        pct = round(value / top * 100)
        out.append(f'''<li class="rank-row">
  <span class="rank-name u-truncate">{name}</span>
  <span class="rank-track"><span class="rank-fill" style="width:{pct}%"></span></span>
  <span class="rank-val u-num">{label}</span>
</li>''')
    return f'<ul class="rank-list">{"".join(out)}</ul>'


def timeline(items) -> str:
    out = []
    for icon, tone, title, text, when in items:
        out.append(f'''<li class="timeline-item">
  <span class="timeline-marker is-{tone}"><i class="bi {icon}" aria-hidden="true"></i></span>
  <div class="timeline-text">
    <p class="timeline-title mb-0">{title}</p>
    <p class="mb-0 u-muted">{text}</p>
    <time class="timeline-time">{when}</time>
  </div>
</li>''')
    return f'<ul class="timeline">{"".join(out)}</ul>'


def media_rows(items) -> str:
    out = []
    for avatar, title, sub, end in items:
        out.append(f'''<li class="media-row">
  {avatar}
  <div class="media-row-main">
    <div class="media-row-title u-truncate">{title}</div>
    <div class="media-row-sub u-truncate">{sub}</div>
  </div>
  <div class="media-row-end">{end}</div>
</li>''')
    return f'<ul class="stack-list">{"".join(out)}</ul>'


def avatar(initials: str, *, cls: str = "", status: str = "") -> str:
    dot = f'<span class="avatar-status is-{status}"></span>' if status else ""
    return f'<span class="avatar {cls}">{initials}{dot}</span>'


def badge(text: str, tone: str = "", *, soft: bool = True, dot: bool = False) -> str:
    cls = "badge"
    if tone:
        cls += f" badge-{tone}"
    if soft:
        cls += " badge-soft"
    if dot:
        cls += " badge-dot"
    return f'<span class="{cls}">{text}</span>'


def status(text: str, tone: str = "") -> str:
    key = {
        "success": "ok", "ok": "ok",
        "warning": "warn", "warn": "warn",
        "danger": "down", "down": "down", "error": "down",
        "info": "info", "live": "live",
    }.get(tone, "idle")
    return f'<span class="status {key}">{text}</span>'


def empty(icon: str, title: str, text: str, action: str = "") -> str:
    return f'''<div class="empty">
  <div class="empty-art"><i class="bi {icon}" aria-hidden="true"></i></div>
  <p class="fw-semibold mb-1">{title}</p>
  <p class="u-muted mb-3">{text}</p>
  {action}
</div>'''


def section(title: str, sub: str = "") -> str:
    return f'''<div class="section-head">
  <h2 class="h5 mb-0">{title}</h2>
  {f'<p class="u-muted mb-0">{sub}</p>' if sub else ''}
</div>'''


def demo(label: str, preview: str, code: str = "", note: str = "") -> str:
    code_block = ""
    if code:
        code_block = (
            f'<details class="demo-code"><summary>Markup</summary>'
            f'<pre><code>{esc(code)}</code></pre></details>'
        )
    return f'''<div class="demo">
  <div class="demo-head">
    <span class="demo-label">{label}</span>
    {f'<span class="u-subtle" style="font-size:var(--fs-xs)">{note}</span>' if note else ''}
  </div>
  <div class="demo-preview">{preview}</div>
  {code_block}
</div>'''


def grid(items, cols: int = 4, gap: str = "") -> str:
    return f'<div class="grid-cards grid-{cols} {gap}">{"".join(items)}</div>'


def row(items, sizes=None) -> str:
    out = []
    for i, item in enumerate(items):
        cls = sizes[i] if sizes and i < len(sizes) else "col-12"
        out.append(f'<div class="{cls}">{item}</div>')
    return f'<div class="row g-3 g-xl-4">{"".join(out)}</div>'


def table(headers, rows, *, cls: str = "table-hover", wrap: bool = True,
          caption: str = "") -> str:
    ths = "".join(f'<th scope="col"{h[1] if len(h) > 1 else ""}>{h[0]}</th>' if isinstance(h, tuple)
                  else f'<th scope="col">{h}</th>' for h in headers)
    trs = "".join(f'<tr>{"".join(f"<td>{c}</td>" for c in r)}</tr>' for r in rows)
    cap = f'<caption class="sr-only">{caption}</caption>' if caption else ""
    t = f'<table class="table {cls}">{cap}<thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
    return f'<div class="table-wrap">{t}</div>' if wrap else t


def progress(pct: int, *, tone: str = "", label: str = "", lg: bool = False) -> str:
    cls = "progress" + (" progress-lg" if lg else "")
    bar = f'<div class="progress-bar{f" bg-{tone}" if tone else ""}" style="width:{pct}%"></div>'
    body = (f'<div class="{cls}" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" '
            f'aria-valuemax="100" aria-label="{label or "Progress"}">{bar}</div>')
    if label:
        return (f'<div class="progress-labeled"><div class="d-flex justify-content-between mb-1">'
                f'<span class="u-muted">{label}</span><span class="u-num">{pct}%</span></div>{body}</div>')
    return body


def gauge(pct: int, label: str, caption: str = "") -> str:
    r = 52
    circ = round(2 * 3.14159265 * r, 2)
    dash = round(circ * pct / 100, 2)
    return f'''<div class="gauge" role="img" aria-label="{label}: {pct} percent">
  <svg viewBox="0 0 120 120" aria-hidden="true">
    <circle class="gauge-track" cx="60" cy="60" r="{r}" fill="none" stroke-width="10"></circle>
    <circle class="gauge-fill" cx="60" cy="60" r="{r}" fill="none" stroke-width="10"
            stroke-linecap="round" stroke-dasharray="{dash} {circ}"
            transform="rotate(-90 60 60)"></circle>
  </svg>
  <div class="gauge-label">
    <span class="gauge-num u-num">{pct}<small>%</small></span>
    {f'<span class="gauge-cap">{caption}</span>' if caption else ''}
  </div>
</div>'''


def btn(label: str, *, variant: str = "primary", size: str = "", icon: str = "",
        href: str = "", attrs: str = "", cls: str = "", icon_end: str = "") -> str:
    classes = f"btn btn-{variant}"
    if size:
        classes += f" btn-{size}"
    if cls:
        classes += f" {cls}"
    inner = ""
    if icon:
        inner += f'<i class="bi {icon}" aria-hidden="true"></i>'
    inner += label
    if icon_end:
        inner += f'<i class="bi {icon_end}" aria-hidden="true"></i>'
    if href:
        return f'<a class="{classes}" href="{href}" {attrs}>{inner}</a>'
    return f'<button type="button" class="{classes}" {attrs}>{inner}</button>'


def icon_btn(icon: str, label: str, *, attrs: str = "") -> str:
    return (f'<button type="button" class="btn btn-ghost btn-icon" aria-label="{label}" '
            f'title="{label}" {attrs}><i class="bi {icon}" aria-hidden="true"></i></button>')


def toolbar(left: str = "", right: str = "") -> str:
    return (f'<div class="d-flex flex-wrap align-items-center gap-2 mb-3">'
            f'{left}<div class="ms-auto d-flex flex-wrap align-items-center gap-2">{right}</div></div>')


_field_seq = [0]


def field(label: str, control: str, *, hint: str = "", col: str = "col-12",
          required: bool = False, feedback: str = "", fid: str = "") -> str:
    star = ' <span class="text-danger" aria-hidden="true">*</span>' if required else ""

    m = re.search(r'<(input|select|textarea)\b', control)
    if m:
        if 'id="' in control[m.start():m.start() + 400]:
            found = re.search(r'<(?:input|select|textarea)\b[^>]*\bid="([^"]+)"', control)
            fid = fid or (found.group(1) if found else "")
        if not fid:
            _field_seq[0] += 1
            fid = f"fld-{_field_seq[0]}"
            control = control[:m.end()] + f' id="{fid}"' + control[m.end():]

    lbl = (f'<label class="form-label" for="{fid}">{label}{star}</label>' if fid
           else f'<label class="form-label">{label}{star}</label>')

    return f'''<div class="{col}">
  {lbl}
  {control}
  {f'<p class="form-hint">{hint}</p>' if hint else ''}
  {f'<div class="invalid-feedback">{feedback}</div>' if feedback else ''}
</div>'''


def tabs(tab_id: str, items, *, pills: bool = False) -> str:
    nav, panes = [], []
    for key, label, content, active in items:
        nav.append(
            f'<li class="nav-item" role="presentation">'
            f'<button class="nav-link{" active" if active else ""}" id="{tab_id}-{key}-tab" '
            f'data-bs-toggle="tab" data-bs-target="#{tab_id}-{key}" type="button" role="tab" '
            f'aria-controls="{tab_id}-{key}" aria-selected="{"true" if active else "false"}">{label}</button></li>'
        )
        panes.append(
            f'<div class="tab-pane fade{" show active" if active else ""}" id="{tab_id}-{key}" '
            f'role="tabpanel" aria-labelledby="{tab_id}-{key}-tab" tabindex="0">{content}</div>'
        )
    cls = "nav-pills" if pills else "nav-tabs"
    return (f'<ul class="nav {cls} mb-3" role="tablist">{"".join(nav)}</ul>'
            f'<div class="tab-content">{"".join(panes)}</div>')


def datatable(*, tid, headers, body, page_size=8, search=True, filters=None,
              bulk=None, columns=None, empty_html="", caption="", scroll=True,
              extra_actions="", table_cls="table-hover"):
    ths = "".join(
        f'<th scope="col" class="{("th-sort " if s else "") + (c or "")}">{l}</th>'
        for l, s, c in headers)

    check_all = ('<th scope="col" style="width:36px">'
                 '<input class="form-check-input" type="checkbox" data-dt="check-all" '
                 'aria-label="Select all rows on this page"></th>') if bulk else ""

    search_html = (
        '<div class="field-affix"><i class="bi bi-search" aria-hidden="true"></i>'
        f'<input class="form-control form-control-sm" type="search" data-dt="search" '
        f'placeholder="Search…" aria-label="Search this table" style="max-width:220px"></div>'
    ) if search else ""

    filter_html = ""
    for key, label, options in (filters or []):
        opts = "".join(f'<option value="{v}">{t}</option>' for v, t in options)
        filter_html += (f'<select class="form-select form-select-sm" data-dt-filter="{key}" '
                        f'aria-label="{label}" style="max-width:160px">'
                        f'<option value="">{label}</option>{opts}</select>')

    cols_html = ""
    if columns:
        boxes = "".join(
            f'<div class="form-check"><input class="form-check-input" type="checkbox" '
            f'data-col-toggle="{i}" id="{tid}-col-{i}" checked>'
            f'<label class="form-check-label" for="{tid}-col-{i}">{l}</label></div>'
            for i, l in columns)
        cols_html = (
            '<div class="dropdown"><button class="btn btn-outline-secondary btn-sm" '
            'data-bs-toggle="dropdown" aria-expanded="false">'
            '<i class="bi bi-layout-three-columns" aria-hidden="true"></i> Columns</button>'
            f'<div class="dropdown-menu dropdown-menu-end p-2">{boxes}</div></div>')

    bulk_html = ""
    if bulk:
        actions = "".join(
            f'<button type="button" class="btn btn-{v} btn-sm" data-bulk="{k}">{t}</button>'
            for k, t, v in bulk)
        bulk_html = (
            '<div class="bulk-bar" hidden>'
            '<span><strong data-dt="bulk-count">0</strong> selected</span>'
            f'<div class="ms-auto d-flex flex-wrap gap-2">{actions}</div></div>')

    cap = f'<caption class="sr-only">{caption}</caption>' if caption else ""
    wrap_cls = "table-wrap table-scroll" if scroll else "table-wrap"

    return f'''<section class="card" data-datatable>
  <div class="card-header flex-wrap gap-2">
    <div class="d-flex flex-wrap gap-2 align-items-center">{search_html}{filter_html}</div>
    <div class="card-actions">{cols_html}{extra_actions}</div>
  </div>
  {bulk_html}
  <div class="{wrap_cls}">
    <table class="table {table_cls}">{cap}
      <thead><tr>{check_all}{ths}</tr></thead>
      <tbody>{body}</tbody>
    </table>
    <div data-dt="empty" hidden>{empty_html}</div>
  </div>
  <div class="card-footer">
    <span class="u-muted" data-dt="info" style="font-size:var(--fs-sm)"></span>
    <div class="ms-auto d-flex align-items-center gap-3">
      <label class="d-none d-sm-flex align-items-center gap-2 u-muted mb-0" style="font-size:var(--fs-sm)">
        Rows
        <select class="form-select form-select-sm" data-dt="page-size" style="width:auto"
                aria-label="Rows per page">
          <option{' selected' if page_size == 8 else ''}>8</option>
          <option{' selected' if page_size == 10 else ''}>10</option>
          <option{' selected' if page_size == 25 else ''}>25</option>
          <option{' selected' if page_size == 50 else ''}>50</option>
        </select>
      </label>
      <nav aria-label="Table pages"><ul class="pagination mb-0" data-dt="pager"></ul></nav>
    </div>
  </div>
</section>'''


def row_check(label):
    return ('<td><input class="form-check-input" type="checkbox" data-row-check '
            f'aria-label="Select {label}"></td>')


THEME_LIST = [
    ("crimson", "Crimson", "#E53935"), ("purple", "Purple", "#7C3AED"),
    ("cyan", "Cyan", "#06B6D4"), ("navy", "Navy", "#2563EB"),
    ("emerald", "Emerald", "#10B981"), ("amber", "Amber", "#F59E0B"),
    ("rose", "Rose", "#E11D48"), ("indigo", "Indigo", "#6366F1"),
    ("teal", "Teal", "#14B8A6"), ("slate", "Slate", "#64748B"),
]


def theme_swatches():
    return "".join(
        f'<button type="button" class="swatch" role="radio" aria-checked="false" '
        f'data-set="theme" data-value="{i}" style="--sw:{h}" title="{n}">'
        f'<span class="visually-hidden">{n}</span></button>'
        for i, n, h in THEME_LIST)
