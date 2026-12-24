from nav import NAV

BRAND = 'LUMEN'
BRAND_SUB = 'control'
USER = {'name': 'Farzad Asgari', 'role': 'Platform administrator', 'initials': 'FA'}
WORKSPACE = {'name': 'Northwind Labs', 'plan': 'Enterprise plan', 'initials': 'NL'}


def rel(depth):
    return '../' * depth


def head(page, depth):
    r = rel(depth)
    title = page['title']
    desc = page.get('desc', 'LUMEN - a Bootstrap 5 admin dashboard and UI design system with 40 theme combinations.')
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr" data-theme="purple" data-mode="light" data-style="standard"
      data-sidebar="fixed" data-navbar="fixed" data-layout="fluid" data-density="comfortable"
      data-bs-theme="light" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · {BRAND}</title>
<meta name="description" content="{desc}">
<meta name="color-scheme" content="light dark">
<meta property="og:type" content="website">
<meta property="og:title" content="{title} · {BRAND}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{r}assets/images/og-cover.svg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/images/favicon.svg" type="image/svg+xml">

<!-- Applied before first paint so a saved dark or neon theme never flashes light. -->
<script>
(function () {{
  try {{
    var s = JSON.parse(localStorage.getItem('lumen.settings.v1') || '{{}}');
    var d = document.documentElement;
    var mode = s.mode === 'system' || !s.mode
      ? (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
      : s.mode;
    d.setAttribute('data-theme', s.theme || 'purple');
    d.setAttribute('data-mode', mode);
    d.setAttribute('data-bs-theme', mode);
    d.setAttribute('data-style', s.style || 'standard');
    d.setAttribute('data-sidebar', s.sidebar || 'fixed');
    d.setAttribute('data-navbar', s.navbar || 'fixed');
    d.setAttribute('data-layout', s.layout || 'fluid');
    d.setAttribute('data-density', s.density || 'comfortable');
    d.setAttribute('dir', s.dir || 'ltr');
    if (s.dir === 'rtl') {{
      document.write('<link id="bs-css" rel="stylesheet" href="{r}assets/css/bootstrap.rtl.min.css" data-ltr="{r}assets/css/bootstrap.min.css" data-rtl="{r}assets/css/bootstrap.rtl.min.css">');
    }}
  }} catch (e) {{}}
}})();
</script>
<script>
if (!document.getElementById('bs-css')) {{
  document.write('<link id="bs-css" rel="stylesheet" href="{r}assets/css/bootstrap.min.css" data-ltr="{r}assets/css/bootstrap.min.css" data-rtl="{r}assets/css/bootstrap.rtl.min.css">');
}}
</script>
<noscript><link rel="stylesheet" href="{r}assets/css/bootstrap.min.css"></noscript>

<link rel="stylesheet" href="{r}assets/css/bootstrap-icons.min.css">
<link rel="stylesheet" href="{r}assets/css/variables.css">
<link rel="stylesheet" href="{r}assets/css/themes.css">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="stylesheet" href="{r}assets/css/neon.css">
<link rel="stylesheet" href="{r}assets/css/responsive.css">
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
'''


def _nav_item(item, active_key, r, group_idx, item_idx):
    icon = item.get('icon', 'bi-dot')
    if 'children' in item:
        kids = item['children']
        is_open = active_key.startswith(item['key'] + '.')
        sub_id = f'sub-{group_idx}-{item_idx}'
        badge = f'<span class="nav-badge{" is-accent" if item.get("accent") else ""}">{item["badge"]}</span>' if item.get(
            'badge') else ''
        kids_html = ''.join(
            f'<li><a class="nav-sub-link{" active" if k["key"] == active_key else ""}" '
            f'href="{r}{k["url"]}">{k["label"]}</a></li>'
            for k in kids
        )
        return (
            f'<li>'
            f'<a class="nav-item-link{"" if is_open else " collapsed"}" data-bs-toggle="collapse" '
            f'href="#{sub_id}" role="button" aria-expanded="{"true" if is_open else "false"}" '
            f'aria-controls="{sub_id}">'
            f'<i class="bi {icon}" aria-hidden="true"></i>'
            f'<span class="nav-label">{item["label"]}</span>'
            f'{badge}'
            f'<i class="bi bi-chevron-right nav-caret" aria-hidden="true"></i>'
            f'</a>'
            f'<ul class="nav-sub collapse{" show" if is_open else ""}" id="{sub_id}">{kids_html}</ul>'
            f'</li>'
        )

    active = ' active' if item['key'] == active_key else ''
    aria = ' aria-current="page"' if active else ''
    badge = ''
    if item.get('badge'):
        cls = ' is-accent' if item.get('accent') else ''
        badge = f'<span class="nav-badge{cls}">{item["badge"]}</span>'
    return (
        f'<li><a class="nav-item-link{active}" href="{r}{item["url"]}"{aria}>'
        f'<i class="bi {icon}" aria-hidden="true"></i>'
        f'<span class="nav-label">{item["label"]}</span>{badge}</a></li>'
    )


def sidebar(active_key, depth):
    r = rel(depth)
    groups = []
    for gi, group in enumerate(NAV):
        items = ''.join(_nav_item(it, active_key, r, gi, ii) for ii, it in enumerate(group['items']))
        groups.append(
            f'<div class="nav-section">'
            f'<div class="nav-section-title">{group["title"]}</div>'
            f'<ul class="nav-list">{items}</ul></div>'
        )
    nav_html = ''.join(groups)

    return f'''
<aside class="sidebar" id="sidebar" aria-label="Main navigation">
  <a class="sidebar-brand" href="{r}index.html">
    <span class="brand-mark" aria-hidden="true">LU</span>
    <span class="brand-text">
      <span class="brand-name">{BRAND}</span>
      <span class="brand-sub">{BRAND_SUB}</span>
    </span>
  </a>

  <div class="workspace dropdown">
    <button class="workspace-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false">
      <span class="workspace-avatar" aria-hidden="true">{WORKSPACE['initials']}</span>
      <span class="workspace-meta">
        <span class="workspace-name u-truncate">{WORKSPACE['name']}</span>
        <span class="workspace-plan">{WORKSPACE['plan']}</span>
      </span>
      <i class="bi bi-chevron-expand nav-caret" aria-hidden="true"></i>
    </button>
    <ul class="dropdown-menu" style="width:100%">
      <li><h6 class="dropdown-header">Switch workspace</h6></li>
      <li><a class="dropdown-item active" href="#"><i class="bi bi-check2 me-2"></i>Northwind Labs</a></li>
      <li><a class="dropdown-item" href="#"><span class="me-2" style="width:16px;display:inline-block"></span>Harbour Analytics</a></li>
      <li><a class="dropdown-item" href="#"><span class="me-2" style="width:16px;display:inline-block"></span>Meridian Retail</a></li>
      <li><hr class="dropdown-divider"></li>
      <li><a class="dropdown-item" href="{r}pages/settings/general.html"><i class="bi bi-plus-lg me-2"></i>New workspace</a></li>
    </ul>
  </div>

  <nav class="sidebar-nav">{nav_html}</nav>

  <div class="sidebar-footer">
    <ul class="nav-list mb-2">
      <li><a class="nav-item-link" href="{r}pages/utilities/status.html"><i class="bi bi-life-preserver" aria-hidden="true"></i><span class="nav-label">Help &amp; support</span></a></li>
    </ul>
    <div class="dropdown">
      <button class="sidebar-user" type="button" data-bs-toggle="dropdown" aria-expanded="false">
        <span class="avatar avatar-sm avatar-primary" aria-hidden="true">{USER['initials']}</span>
        <span class="sidebar-user-meta">
          <span class="sidebar-user-name">{USER['name']}</span>
          <span class="sidebar-user-role">{USER['role']}</span>
        </span>
        <i class="bi bi-three-dots" aria-hidden="true"></i>
      </button>
      <ul class="dropdown-menu w-100">
        <li><a class="dropdown-item" href="{r}pages/users/profile.html"><i class="bi bi-person me-2"></i>My profile</a></li>
        <li><a class="dropdown-item" href="{r}pages/settings/general.html"><i class="bi bi-sliders me-2"></i>Settings</a></li>
        <li><a class="dropdown-item" href="{r}pages/settings/api-keys.html"><i class="bi bi-key me-2"></i>API keys</a></li>
        <li><hr class="dropdown-divider"></li>
        <li><a class="dropdown-item" href="{r}pages/authentication/lock-screen.html"><i class="bi bi-lock me-2"></i>Lock screen</a></li>
        <li><a class="dropdown-item text-danger" href="{r}pages/authentication/login.html"><i class="bi bi-box-arrow-right me-2"></i>Sign out</a></li>
      </ul>
    </div>
  </div>
</aside>
'''


def _crumbs(crumbs, r):
    out = []
    for i, c in enumerate(crumbs):
        last = i == len(crumbs) - 1
        mid = ' crumb-mid' if 0 < i < len(crumbs) - 1 else ''
        if last:
            out.append(f'<span class="current">{c["label"]}</span>')
        else:
            url = r + c['url'] if c.get('url') else '#'
            out.append(f'<a href="{url}" class="crumb{mid}">{c["label"]}</a>')
            out.append(f'<i class="bi bi-chevron-right sep{mid}" aria-hidden="true"></i>')
    return ''.join(out)


def navbar(page, depth):
    r = rel(depth)
    crumbs = _crumbs(page.get('crumbs', [{'label': page['title']}]), r)
    return f'''
<header class="navbar-top">
  <button class="nav-icon-btn" type="button" data-action="toggle-sidebar" aria-label="Toggle navigation">
    <i class="bi bi-list" aria-hidden="true"></i>
  </button>

  <nav class="app-breadcrumb nav-hide-sm" aria-label="Breadcrumb">{crumbs}</nav>

  <div class="ms-auto d-flex align-items-center gap-1">
    <button class="search-trigger" type="button" data-bs-toggle="modal" data-bs-target="#command-palette">
      <i class="bi bi-search" aria-hidden="true"></i>
      <span>Search or jump to…</span>
      <span class="kbd">Ctrl K</span>
    </button>
    <button class="nav-icon-btn d-md-none" type="button" data-bs-toggle="modal" data-bs-target="#command-palette" aria-label="Search">
      <i class="bi bi-search" aria-hidden="true"></i>
    </button>

    <div class="dropdown nav-hide-sm">
      <button class="nav-icon-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false" aria-label="Messages, 3 unread">
        <i class="bi bi-chat-dots" aria-hidden="true"></i><span class="nav-count">3</span>
      </button>
      <div class="dropdown-menu dropdown-menu-end panel-menu" data-mobile-sheet>
        <div class="panel-head">
          <h6>Messages</h6>
          <a href="{r}pages/applications/chat.html" class="btn btn-link btn-sm">Open chat</a>
        </div>
        <div class="panel-body">
          <a class="panel-item is-unread" href="{r}pages/applications/chat.html">
            <span class="avatar avatar-sm avatar-primary" aria-hidden="true">RK</span>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">Rita Kowalski</span>
              <span class="panel-item-text d-block u-truncate">The revised pricing table is ready for review.</span>
            </span>
            <span class="panel-item-time">4m</span>
          </a>
          <a class="panel-item is-unread" href="{r}pages/applications/chat.html">
            <span class="avatar avatar-sm" aria-hidden="true">DM</span>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">Dana Mbeki</span>
              <span class="panel-item-text d-block u-truncate">Can you approve the Q3 budget line?</span>
            </span>
            <span class="panel-item-time">1h</span>
          </a>
          <a class="panel-item" href="{r}pages/applications/chat.html">
            <span class="avatar avatar-sm" aria-hidden="true">TS</span>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">Tomás Silva</span>
              <span class="panel-item-text d-block u-truncate">Deploy finished. All checks green.</span>
            </span>
            <span class="panel-item-time">3h</span>
          </a>
        </div>
        <div class="panel-foot"><a href="{r}pages/applications/chat.html" class="btn btn-link btn-sm">See all messages</a></div>
      </div>
    </div>

    <div class="dropdown">
      <button class="nav-icon-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false" aria-label="Notifications, 5 unread">
        <i class="bi bi-bell" aria-hidden="true"></i><span class="nav-count">5</span>
      </button>
      <div class="dropdown-menu dropdown-menu-end panel-menu" data-mobile-sheet>
        <div class="panel-head">
          <h6>Notifications</h6>
          <button class="btn btn-link btn-sm" type="button" data-demo-toast="success">Mark all read</button>
        </div>
        <div class="panel-body">
          <a class="panel-item is-unread" href="{r}pages/utilities/notifications.html">
            <i class="bi bi-exclamation-triangle-fill text-warning mt-1" aria-hidden="true"></i>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">Storage at 92%</span>
              <span class="panel-item-text d-block">Archive old exports or add capacity.</span>
            </span>
            <span class="panel-item-time">9m</span>
          </a>
          <a class="panel-item is-unread" href="{r}pages/e-commerce/orders.html">
            <i class="bi bi-bag-check-fill text-success mt-1" aria-hidden="true"></i>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">142 orders today</span>
              <span class="panel-item-text d-block">Your best Tuesday this quarter.</span>
            </span>
            <span class="panel-item-time">1h</span>
          </a>
          <a class="panel-item" href="{r}pages/settings/security.html">
            <i class="bi bi-shield-check mt-1" aria-hidden="true"></i>
            <span class="flex-grow-1 min-w-0">
              <span class="panel-item-title d-block">New sign-in from Lisbon</span>
              <span class="panel-item-text d-block">Chrome on macOS · 84.12.9.201</span>
            </span>
            <span class="panel-item-time">5h</span>
          </a>
        </div>
        <div class="panel-foot"><a href="{r}pages/utilities/notifications.html" class="btn btn-link btn-sm">See all notifications</a></div>
      </div>
    </div>

    <button class="nav-icon-btn" type="button" data-action="toggle-mode" aria-label="Switch between light and dark">
      <i class="bi bi-circle-half" aria-hidden="true"></i>
    </button>
    <button class="nav-icon-btn nav-hide-sm" type="button" data-action="fullscreen" aria-label="Enter fullscreen">
      <i class="bi bi-arrows-fullscreen" aria-hidden="true"></i>
    </button>

    <div class="dropdown nav-hide-sm">
      <button class="nav-icon-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false" aria-label="Language">
        <i class="bi bi-translate" aria-hidden="true"></i>
      </button>
      <ul class="dropdown-menu dropdown-menu-end" data-mobile-sheet>
        <li><h6 class="dropdown-header">Language</h6></li>
        <li><button class="dropdown-item active" type="button">English</button></li>
        <li><button class="dropdown-item" type="button">Deutsch</button></li>
        <li><button class="dropdown-item" type="button">Español</button></li>
        <li><button class="dropdown-item" type="button">فارسی</button></li>
        <li><hr class="dropdown-divider"></li>
        <li><h6 class="dropdown-header">Text direction</h6></li>
        <li><button class="dropdown-item" type="button" data-set="dir" data-value="ltr">Left to right</button></li>
        <li><button class="dropdown-item" type="button" data-set="dir" data-value="rtl">Right to left</button></li>
      </ul>
    </div>

    <div class="dropdown">
      <button class="nav-icon-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false" aria-label="Account menu">
        <span class="avatar avatar-sm avatar-primary" aria-hidden="true">{USER['initials']}</span>
      </button>
      <ul class="dropdown-menu dropdown-menu-end" style="min-width:230px" data-mobile-sheet>
        <li class="px-3 py-2">
          <div class="fw-semibold">{USER['name']}</div>
          <div class="u-subtle" style="font-size:var(--fs-sm)">farzad@northwind.example</div>
        </li>
        <li><hr class="dropdown-divider"></li>
        <li><a class="dropdown-item" href="{r}pages/users/profile.html"><i class="bi bi-person me-2"></i>My profile</a></li>
        <li><a class="dropdown-item" href="{r}pages/settings/general.html"><i class="bi bi-sliders me-2"></i>Settings</a></li>
        <li><a class="dropdown-item" href="{r}pages/settings/billing.html"><i class="bi bi-credit-card me-2"></i>Billing</a></li>
        <li><button class="dropdown-item d-md-none" type="button" data-action="toggle-style"><i class="bi bi-lightning-charge me-2"></i>Toggle neon</button></li>
        <li><hr class="dropdown-divider"></li>
        <li><a class="dropdown-item text-danger" href="{r}pages/authentication/login.html"><i class="bi bi-box-arrow-right me-2"></i>Sign out</a></li>
      </ul>
    </div>
  </div>
</header>
'''
