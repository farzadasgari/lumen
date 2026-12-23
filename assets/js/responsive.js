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

    function panes() {
        document.querySelectorAll('.app-frame').forEach((frame) => {
            frame.addEventListener('click', (e) => {
                const item = e.target.closest('[data-open-detail]');
                if (item) {
                    frame.querySelectorAll('[data-open-detail].is-active').forEach((el) => el.classList.remove('is-active'));
                    item.classList.add('is-active');
                    if (isPhone()) {
                        frame.classList.add('show-detail');
                        const head = frame.querySelector('.app-pane-detail .app-pane-head');
                        if (head) head.scrollIntoView({block: 'nearest'});
                    }
                    return;
                }
                if (e.target.closest('.pane-back')) frame.classList.remove('show-detail');
            });
        });

        window.matchMedia(PHONE).addEventListener('change', (ev) => {
            if (!ev.matches) document.querySelectorAll('.app-frame.show-detail').forEach((f) => f.classList.remove('show-detail'));
        });
    }

    function viewportBadge() {
        const badge = document.getElementById('viewport-badge');
        if (!badge) return;
        const name = (w) => w < 576 ? 'xs' : w < 768 ? 'sm' : w < 992 ? 'md' : w < 1200 ? 'lg' : w < 1400 ? 'xl' : 'xxl';
        const paint = () => {
            const w = window.innerWidth;
            badge.textContent = w + '×' + window.innerHeight + '  ' + name(w);
        };
        window.addEventListener('resize', FA.util.throttle(paint, 120));
        paint();
    }

    function scrollHints() {
        const check = (el) => {
            const over = el.scrollWidth > el.clientWidth + 2;
            el.classList.toggle('has-overflow', over);
            const hint = el.parentElement && el.parentElement.querySelector('[data-scroll-hint]');
            if (hint) hint.hidden = !over;
        };
        const nodes = document.querySelectorAll('.t-scroll, .table-scroll, .scroll-x');
        nodes.forEach(check);
        if (nodes.length) {
            window.addEventListener('resize', FA.util.debounce(() => nodes.forEach(check), 160));
        }
    }

    function previewLab() {
        const frame = document.getElementById('vp-frame');
        if (!frame) return;
        const label = document.getElementById('vp-label');
        document.querySelectorAll('[data-vp]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const w = btn.getAttribute('data-vp');
                document.querySelectorAll('[data-vp]').forEach((b) => b.setAttribute('aria-checked', 'false'));
                btn.setAttribute('aria-checked', 'true');
                frame.style.width = w === 'full' ? '100%' : w + 'px';
                if (label) label.textContent = w === 'full' ? 'Full width' : w + 'px';
            });
        });
        const src = document.getElementById('vp-source');
        if (src) src.addEventListener('change', () => {
            frame.querySelector('iframe').src = src.value;
        });
    }

    function init() {
        labelStackedTables();
        mobileSheets();
        panes();
        viewportBadge();
        scrollHints();
        previewLab();
    }

    FA.responsive = {init, isPhone};

})(window.LUMEN);