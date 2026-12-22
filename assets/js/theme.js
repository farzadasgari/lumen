window.LUMEN = window.LUMEN || {};

(function (FA) {
    'use strict';

    const KEY = 'lumen.settings.v1';

    const THEMES = [
        {id: 'crimson', name: 'Crimson', hex: '#E53935'},
        {id: 'purple', name: 'Purple', hex: '#7C3AED'},
        {id: 'cyan', name: 'Cyan', hex: '#06B6D4'},
        {id: 'navy', name: 'Navy', hex: '#2563EB'},
        {id: 'emerald', name: 'Emerald', hex: '#10B981'},
        {id: 'amber', name: 'Amber', hex: '#F59E0B'},
        {id: 'rose', name: 'Rose', hex: '#E11D48'},
        {id: 'indigo', name: 'Indigo', hex: '#6366F1'},
        {id: 'teal', name: 'Teal', hex: '#14B8A6'},
        {id: 'slate', name: 'Slate', hex: '#64748B'}
    ];

    const DEFAULTS = {
        theme: 'purple',
        mode: 'system',       // light | dark | system
        style: 'standard',    // standard | neon
        sidebar: 'fixed',     // fixed | collapsed | mini | hover
        navbar: 'fixed',      // fixed | static | floating
        layout: 'fluid',      // fluid | boxed | compact
        dir: 'ltr',           // ltr | rtl
        density: 'comfortable'
    };

    const root = document.documentElement;
    let settings = Object.assign({}, DEFAULTS);
    const listeners = [];


    function read() {
        try {
            const raw = localStorage.getItem(KEY);
            if (!raw) return {};
            const parsed = JSON.parse(raw);
            return parsed && typeof parsed === 'object' ? parsed : {};
        } catch (e) {
            return {};
        }
    }

    function write() {
        try {
            localStorage.setItem(KEY, JSON.stringify(settings));
        } catch (e) {
        }
    }

    function resolvedMode() {
        if (settings.mode !== 'system') return settings.mode;
        return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }

    function apply(animate) {
        const mode = resolvedMode();

        if (animate) {
            root.classList.add('theme-transition');
            window.setTimeout(() => root.classList.remove('theme-transition'), 340);
        }

        root.setAttribute('data-theme', settings.theme);
        root.setAttribute('data-mode', mode);
        root.setAttribute('data-style', settings.style);
        root.setAttribute('data-sidebar', settings.sidebar);
        root.setAttribute('data-navbar', settings.navbar);
        root.setAttribute('data-layout', settings.layout);
        root.setAttribute('data-density', settings.density);
        root.setAttribute('dir', settings.dir);
        root.setAttribute('lang', root.getAttribute('lang') || 'en');

        root.setAttribute('data-bs-theme', mode);

        swapStylesheetForDirection();
        updateMeta(mode);
        syncControls();
        FA.neon && FA.neon.sync();

        listeners.forEach((fn) => {
            try {
                fn(settings, mode);
            } catch (e) {
                console.error(e);
            }
        });
        document.dispatchEvent(new CustomEvent('lumen:themechange', {detail: {settings, mode}}));
    }

    function swapStylesheetForDirection() {
        const link = document.getElementById('bs-css');
        if (!link) return;
        const want = settings.dir === 'rtl'
            ? link.dataset.rtl
            : link.dataset.ltr;
        if (want && link.getAttribute('href') !== want) link.setAttribute('href', want);
    }

    function updateMeta(mode) {
        let meta = document.querySelector('meta[name="theme-color"]');
        if (!meta) {
            meta = document.createElement('meta');
            meta.name = 'theme-color';
            document.head.appendChild(meta);
        }
        const bg = getComputedStyle(root).getPropertyValue('--bg').trim();
        if (bg) meta.setAttribute('content', bg);
    }

    function set(key, value, opts) {
        if (!(key in DEFAULTS)) return;
        if (settings[key] === value) return;
        settings[key] = value;
        write();
        apply(!(opts && opts.silent));

        if (key === 'style' && value === 'neon' && !prefersReducedMotion()) ignite();
    }

    function get(key) {
        return key ? settings[key] : Object.assign({}, settings);
    }

    function reset() {
        settings = Object.assign({}, DEFAULTS);
        write();
        apply(true);
        FA.toast && FA.toast.show({type: 'success', title: 'Settings reset', text: 'Back to the default appearance.'});
    }

    function onChange(fn) {
        listeners.push(fn);
    }

    function prefersReducedMotion() {
        return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    }

    function ignite() {
        const el = document.createElement('div');
        el.className = 'neon-ignition';
        document.body.appendChild(el);
        window.setTimeout(() => el.remove(), 700);
    }


    function token(name, fallback) {
        const v = getComputedStyle(root).getPropertyValue(name);
        return (v && v.trim()) || fallback || '';
    }

    function rgba(varName, alpha) {
        const rgb = token(varName || '--primary-rgb', '124, 58, 237');
        return 'rgba(' + rgb.split(',').map(s => s.trim()).join(', ') + ', ' + alpha + ')';
    }
})(window.LUMEN);