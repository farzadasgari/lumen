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
