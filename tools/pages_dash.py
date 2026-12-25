from parts import (avatar, badge, btn, card, chart, empty, gauge, grid, icon_btn,
                   media_rows, metric, progress, ranked, row, section, status,
                   table, timeline, toolbar)


def _range_picker():
    return '''<div class="btn-group" role="group" aria-label="Date range">
  <button type="button" class="btn btn-outline-secondary btn-sm">7d</button>
  <button type="button" class="btn btn-outline-secondary btn-sm active" aria-pressed="true">30d</button>
  <button type="button" class="btn btn-outline-secondary btn-sm">90d</button>
</div>'''
