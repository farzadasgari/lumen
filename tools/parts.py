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
