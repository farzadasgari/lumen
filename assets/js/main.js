(function (FA) {
  'use strict';

  function boot() {
    FA.theme.init();
    FA.layout.init();
    FA.ui.init();
    FA.forms.init();
    FA.responsive.init();
    FA.palette.init();
    FA.table.initAll();
    FA.kanban.init();
    FA.chat.init();
    FA.files.init();
    FA.calendar.init();
    FA.charts.init();
    if (typeof window.pageCharts === 'function') {
      try { window.pageCharts(FA.charts); } catch (e) { console.error('page charts failed', e); }
    }

    document.documentElement.classList.add('is-ready');
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})(window.LUMEN);
