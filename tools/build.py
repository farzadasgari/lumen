#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import shell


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


def render(path: str, title: str, description: str, content: str,
           active: str = "", trail=None, bare: bool = False, script: str = "") -> str:
    depth = len(Path(path).parts) - 1

    page = {
        "title": title,
        "desc": description,
        "key": active,
        "crumbs": _crumbs(trail, title),
    }

    extra = ""
    if script:
        extra = f'<script src="{shell.rel(depth)}assets/js/pages/{script}.js"></script>'

    html = (shell.bare_page if bare else shell.app_page)(page, content, depth, extra)

    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return path


def main() -> None:
    import registry
    written = registry.build(render, page_head)
    print(f"LUMEN: wrote {len(written)} pages")
    for p in written:
        print("   ", p)


if __name__ == "__main__":
    main()
