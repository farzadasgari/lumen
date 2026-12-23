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

    function mobileSheets() {
        document.addEventListener('show.bs.dropdown', (e) => {
            const menu = e.target.parentElement && e.target.parentElement.querySelector('.dropdown-menu');
            if (!menu || !menu.hasAttribute('data-mobile-sheet')) return;
            menu.classList.toggle('dropdown-menu-mobile-sheet', isPhone());
        });

        document.addEventListener('shown.bs.dropdown', (e) => {
            const menu = e.target.parentElement && e.target.parentElement.querySelector('.dropdown-menu.show');
            if (!menu || menu.classList.contains('dropdown-menu-mobile-sheet')) return;
            const rect = menu.getBoundingClientRect();
            const pad = 8;
            if (rect.right > window.innerWidth - pad) {
                menu.style.transform = 'translateX(' + (window.innerWidth - pad - rect.right) + 'px)';
            } else if (rect.left < pad) {
                menu.style.transform = 'translateX(' + (pad - rect.left) + 'px)';
            }
        });
        document.addEventListener('hidden.bs.dropdown', (e) => {
            const menu = e.target.parentElement && e.target.parentElement.querySelector('.dropdown-menu');
            if (menu) {
                menu.style.transform = '';
                menu.classList.remove('dropdown-menu-mobile-sheet');
            }
        });
    }
})(window.LUMEN);