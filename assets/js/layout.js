window.LUMEN = window.LUMEN || {};

(function (FA) {
    'use strict';

    const MOBILE = '(max-width: 991.98px)';
    let sidebar = null, backdrop = null, lastFocus = null;

    const isMobile = () => window.matchMedia(MOBILE).matches;

    function openMobile() {
        if (!sidebar) return;
        lastFocus = document.activeElement;
        sidebar.classList.add('is-open');
        backdrop.classList.add('is-open');
        sidebar.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
        syncToggles(true);

        const first = sidebar.querySelector('a, button, input');
        if (first) first.focus({preventScroll: true});
        document.addEventListener('keydown', onKeydown);
    }

    function closeMobile() {
        if (!sidebar) return;
        sidebar.classList.remove('is-open');
        backdrop.classList.remove('is-open');
        sidebar.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
        syncToggles(false);
        document.removeEventListener('keydown', onKeydown);
        if (lastFocus && document.contains(lastFocus)) lastFocus.focus({preventScroll: true});
    }

    function onKeydown(e) {
        if (e.key === 'Escape') {
            closeMobile();
            return;
        }
        if (e.key !== 'Tab') return;

        const items = sidebar.querySelectorAll(
            'a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])'
        );
        if (!items.length) return;
        const first = items[0], last = items[items.length - 1];
        if (e.shiftKey && document.activeElement === first) {
            e.preventDefault();
            last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
            e.preventDefault();
            first.focus();
        }
    }

    function syncToggles(expanded) {
        document.querySelectorAll('[data-action="toggle-sidebar"]').forEach((b) => {
            b.setAttribute('aria-expanded', expanded ? 'true' : 'false');
        });
    }

    function cycleDesktop() {
        const current = FA.theme.get('sidebar');
        FA.theme.set('sidebar', current === 'collapsed' ? 'fixed' : 'collapsed');
    }

    function onToggle(e) {
        e.preventDefault();
        if (isMobile()) {
            sidebar.classList.contains('is-open') ? closeMobile() : openMobile();
        } else {
            cycleDesktop();
        }
    }


    function initSubmenus() {
        document.querySelectorAll('.nav-sub .nav-sub-link.active').forEach((link) => {
            const sub = link.closest('.nav-sub');
            const toggle = sub && document.querySelector('[data-bs-target="#' + sub.id + '"]');
            if (!sub) return;
            sub.classList.add('show');
            if (toggle) {
                toggle.setAttribute('aria-expanded', 'true');
                toggle.classList.remove('collapsed');
                toggle.classList.add('is-parent-active');
            }
        });
    }

    function initFullscreen() {
        const btn = document.querySelector('[data-action="fullscreen"]');
        if (!btn) return;
        if (!document.documentElement.requestFullscreen) {
            btn.hidden = true;
            return;
        }

        btn.addEventListener('click', () => {
            if (document.fullscreenElement) document.exitFullscreen();
            else document.documentElement.requestFullscreen().catch(() => {
                FA.toast.show({
                    type: 'warning',
                    title: 'Fullscreen unavailable',
                    text: 'Your browser turned down the request.'
                });
            });
        });
        document.addEventListener('fullscreenchange', () => {
            const on = !!document.fullscreenElement;
            const icon = btn.querySelector('i');
            if (icon) icon.className = on ? 'bi bi-fullscreen-exit' : 'bi bi-arrows-fullscreen';
            btn.setAttribute('aria-label', on ? 'Exit fullscreen' : 'Enter fullscreen');
        });
    }

    function hideLoader() {
        const el = document.getElementById('page-loader');
        if (el) window.setTimeout(() => el.classList.add('is-done'), 60);
    }

    function init() {
        sidebar = document.getElementById('sidebar');
        if (sidebar) {
            backdrop = document.createElement('div');
            backdrop.className = 'sidebar-backdrop';
            backdrop.setAttribute('aria-hidden', 'true');
            document.body.appendChild(backdrop);
            backdrop.addEventListener('click', closeMobile);

            sidebar.addEventListener('click', (e) => {
                const link = e.target.closest('a[href]:not([data-bs-toggle])');
                if (link && isMobile()) closeMobile();
            });
        }

        document.querySelectorAll('[data-action="toggle-sidebar"]').forEach((b) => {
            b.addEventListener('click', onToggle);
            b.setAttribute('aria-controls', 'sidebar');
            b.setAttribute('aria-expanded', 'false');
        });

        window.matchMedia(MOBILE).addEventListener('change', (e) => {
            if (!e.matches) {
                sidebar && sidebar.classList.remove('is-open');
                backdrop && backdrop.classList.remove('is-open');
                document.body.style.overflow = '';
                syncToggles(false);
                sidebar && sidebar.setAttribute('aria-hidden', 'false');
            }
        });

        initSubmenus();
        initFullscreen();
        hideLoader();
    }

    FA.layout = {init, openMobile, closeMobile, isMobile};
})(window.LUMEN);