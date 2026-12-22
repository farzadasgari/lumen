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


    function syncControls() {
        document.querySelectorAll('[data-set]').forEach((el) => {
            const key = el.getAttribute('data-set');
            const val = el.getAttribute('data-value');
            const on = settings[key] === val;
            el.setAttribute('aria-checked', on ? 'true' : 'false');
            if (el.tagName === 'INPUT') el.checked = on;
        });
        document.querySelectorAll('[data-shows]').forEach((el) => {
            el.textContent = String(settings[el.getAttribute('data-shows')] || '');
        });
    }

    function buildSwatches() {
        const host = document.getElementById('cz-swatches');
        if (!host) return;
        host.innerHTML = THEMES.map((t) => (
            '<button type="button" class="swatch" role="radio" aria-checked="false" ' +
            'data-set="theme" data-value="' + t.id + '" style="--sw:' + t.hex + '" ' +
            'title="' + t.name + '"><span class="visually-hidden">' + t.name + '</span></button>'
        )).join('');
    }

    function bindControls() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-set]');
            if (btn) {
                e.preventDefault();
                set(btn.getAttribute('data-set'), btn.getAttribute('data-value'));
                return;
            }
            if (e.target.closest('[data-action="reset-settings"]')) {
                e.preventDefault();
                reset();
                return;
            }
            if (e.target.closest('[data-action="copy-settings"]')) {
                e.preventDefault();
                copyConfig();
                return;
            }
            if (e.target.closest('[data-action="toggle-mode"]')) {
                e.preventDefault();
                set('mode', resolvedMode() === 'dark' ? 'light' : 'dark');
                return;
            }
            if (e.target.closest('[data-action="toggle-style"]')) {
                e.preventDefault();
                set('style', settings.style === 'neon' ? 'standard' : 'neon');
            }
        });

        document.addEventListener('keydown', (e) => {
            if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft' && e.key !== 'ArrowUp' && e.key !== 'ArrowDown') return;
            const el = document.activeElement;
            if (!el || !el.matches('[data-set]')) return;
            const group = Array.from(el.parentElement.querySelectorAll('[data-set="' + el.getAttribute('data-set') + '"]'));
            const i = group.indexOf(el);
            if (i < 0) return;
            e.preventDefault();
            const fwd = (e.key === 'ArrowRight' || e.key === 'ArrowDown');
            const next = group[(i + (fwd ? 1 : -1) + group.length) % group.length];
            next.focus();
            next.click();
        });
    }

    function copyConfig() {
        const text =
            '<!-- LUMEN configuration -->\n' +
            '<html lang="en" dir="' + settings.dir + '"\n' +
            '      data-theme="' + settings.theme + '"\n' +
            '      data-mode="' + resolvedMode() + '"\n' +
            '      data-style="' + settings.style + '"\n' +
            '      data-sidebar="' + settings.sidebar + '"\n' +
            '      data-navbar="' + settings.navbar + '"\n' +
            '      data-layout="' + settings.layout + '"\n' +
            '      data-density="' + settings.density + '">\n\n' +
            '// or set it at runtime:\n' +
            'LUMEN.theme.load(' + JSON.stringify(settings, null, 2) + ');';

        FA.util.copy(text).then((ok) => {
            FA.toast.show(ok
                ? {
                    type: 'success',
                    title: 'Configuration copied',
                    text: 'Paste it into your page to lock in this look.'
                }
                : {type: 'error', title: 'Copy failed', text: 'Your browser blocked clipboard access.'});
        });
    }

    function load(obj) {
        Object.keys(DEFAULTS).forEach((k) => {
            if (obj && k in obj) settings[k] = obj[k];
        });
        write();
        apply(true);
    }

    const neon = (function () {
        let canvas = null, ctx = null, raf = null, nodes = [], w = 0, h = 0, dpr = 1;

        function eligible() {
            if (settings.style !== 'neon') return false;
            if (prefersReducedMotion()) return false;
            if (window.innerWidth < 992) return false;
            if ((navigator.hardwareConcurrency || 4) < 4) return false;
            if (navigator.connection && navigator.connection.saveData) return false;
            return true;
        }

        function build() {
            if (!canvas) {
                canvas = document.createElement('canvas');
                canvas.className = 'neon-canvas';
                canvas.setAttribute('aria-hidden', 'true');
                document.body.appendChild(canvas);
                ctx = canvas.getContext('2d');
            }
            resize();
            const count = Math.min(46, Math.round(w * h / 42000));
            nodes = Array.from({length: count}, () => ({
                x: Math.random() * w, y: Math.random() * h,
                vx: (Math.random() - 0.5) * 0.16,
                vy: (Math.random() - 0.5) * 0.16,
                r: Math.random() * 1.5 + 0.7
            }));
        }

        function resize() {
            if (!canvas) return;
            dpr = Math.min(window.devicePixelRatio || 1, 2);
            w = window.innerWidth;
            h = window.innerHeight;
            canvas.width = w * dpr;
            canvas.height = h * dpr;
            canvas.style.width = w + 'px';
            canvas.style.height = h + 'px';
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }

        function frame() {
            if (!ctx) return;
            const rgb = token('--primary-rgb', '124, 58, 237').split(',').map(s => s.trim()).join(', ');
            ctx.clearRect(0, 0, w, h);

            for (let i = 0; i < nodes.length; i++) {
                const a = nodes[i];
                a.x += a.vx;
                a.y += a.vy;
                if (a.x < 0 || a.x > w) a.vx *= -1;
                if (a.y < 0 || a.y > h) a.vy *= -1;

                for (let j = i + 1; j < nodes.length; j++) {
                    const b = nodes[j];
                    const dx = a.x - b.x, dy = a.y - b.y;
                    const d2 = dx * dx + dy * dy;
                    if (d2 < 26000) {
                        const o = (1 - d2 / 26000) * 0.22;
                        ctx.strokeStyle = 'rgba(' + rgb + ', ' + o.toFixed(3) + ')';
                        ctx.lineWidth = 0.6;
                        ctx.beginPath();
                        ctx.moveTo(a.x, a.y);
                        ctx.lineTo(b.x, b.y);
                        ctx.stroke();
                    }
                }
                ctx.fillStyle = 'rgba(' + rgb + ', 0.5)';
                ctx.beginPath();
                ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2);
                ctx.fill();
            }
            raf = requestAnimationFrame(frame);
        }

        function start() {
            if (!raf) {
                build();
                raf = requestAnimationFrame(frame);
            }
        }

        function stop() {
            if (raf) {
                cancelAnimationFrame(raf);
                raf = null;
            }
            if (canvas) {
                canvas.remove();
                canvas = null;
                ctx = null;
                nodes = [];
            }
        }

        function sync() {
            eligible() ? start() : stop();
        }

        window.addEventListener('resize', FA.util ? FA.util.debounce(() => {
            if (raf) build();
        }, 200) : () => {
        });
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                if (raf) {
                    cancelAnimationFrame(raf);
                    raf = null;
                }
            } else sync();
        });

        return {sync: sync, stop: stop};
    })();

    function init() {
        settings = Object.assign({}, DEFAULTS, read());
        buildSwatches();
        bindControls();
        apply(false);

        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
            if (settings.mode === 'system') apply(true);
        });
        window.matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', () => neon.sync());
    }

    FA.theme = {init, set, get, reset, load, onChange, token, rgba, resolvedMode, THEMES, DEFAULTS};
    FA.neon = neon;
})(window.LUMEN);