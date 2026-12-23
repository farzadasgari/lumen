window.LUMEN = window.LUMEN || {};

(function (FA) {
    'use strict';

    const PHONE = '(max-width: 767.98px)';
    const isPhone = () => window.matchMedia(PHONE).matches;

    function labelStackedTables() {
        document.querySelectorAll('.t-stack table').forEach((table) => {
            const heads = Array.from(table.querySelectorAll('thead th')).map((th) => {
                const label = th.getAttribute('data-label') || th.textContent.trim();
                return label;
            });
            table.querySelectorAll('tbody tr').forEach((tr) => {
                Array.from(tr.children).forEach((td, i) => {
                    if (td.hasAttribute('data-label')) return;
                    const h = heads[i];
                    if (h) td.setAttribute('data-label', h);
                });
            });
        });
    }
})(window.LUMEN);