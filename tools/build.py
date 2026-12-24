def page_head(title: str, sub: str = "", actions: str = "") -> str:
    return f'''<div class="page-head">
  <div class="page-head-main">
    <h1 class="page-title">{title}</h1>
    {f'<p class="page-sub">{sub}</p>' if sub else ''}
  </div>
  {f'<div class="page-head-actions">{actions}</div>' if actions else ''}
</div>'''


def _crumbs(trail, title):
    if not trail:
        return [{"label": title}]
    return [{"label": label, "url": url} for label, url in trail]
