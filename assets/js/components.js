window.LUMEN = window.LUMEN || {};

(function (FA) {
    'use strict';

    function debounce(fn, wait) {
        let t;
        return function () {
            const args = arguments, ctx = this;
            clearTimeout(t);
            t = setTimeout(() => fn.apply(ctx, args), wait || 150);
        };
    }

    function throttle(fn, wait) {
        let last = 0, timer = null;
        return function () {
            const now = Date.now(), args = arguments, ctx = this;
            const remaining = wait - (now - last);
            if (remaining <= 0) {
                last = now;
                fn.apply(ctx, args);
            } else if (!timer) {
                timer = setTimeout(() => {
                    last = Date.now();
                    timer = null;
                    fn.apply(ctx, args);
                }, remaining);
            }
        };
    }

    function copy(text) {
        if (navigator.clipboard && window.isSecureContext) {
            return navigator.clipboard.writeText(text).then(() => true).catch(() => fallbackCopy(text));
        }
        return Promise.resolve(fallbackCopy(text));
    }

    function fallbackCopy(text) {
        try {
            const ta = document.createElement('textarea');
            ta.value = text;
            ta.setAttribute('readonly', '');
            ta.style.cssText = 'position:fixed;top:-1000px;opacity:0';
            document.body.appendChild(ta);
            ta.select();
            const ok = document.execCommand('copy');
            ta.remove();
            return ok;
        } catch (e) {
            return false;
        }
    }

    function fmt(n, opts) {
        return new Intl.NumberFormat(undefined, opts || {}).format(n);
    }

    function money(n, currency) {
        return new Intl.NumberFormat(undefined, {
            style: 'currency', currency: currency || 'USD',
            maximumFractionDigits: Math.abs(n) >= 1000 ? 0 : 2
        }).format(n);
    }

    function escapeHtml(s) {
        return String(s).replace(/[&<>"']/g, (c) => (
            {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]
        ));
    }

    FA.util = {debounce, throttle, copy, fmt, money, escapeHtml};
})(window.LUMEN)

(function (FA) {
    'use strict';

    const ICONS = {
        success: 'bi-check-circle-fill',
        error: 'bi-x-octagon-fill',
        warning: 'bi-exclamation-triangle-fill',
        info: 'bi-info-circle-fill',
        neutral: 'bi-bell-fill',
        loading: ''
    };

    function stack(pos) {
        const p = pos || 'top-right';
        let el = document.querySelector('.toast-stack[data-pos="' + p + '"]');
        if (!el) {
            el = document.createElement('div');
            el.className = 'toast-stack';
            el.setAttribute('data-pos', p);
            el.setAttribute('role', 'region');
            el.setAttribute('aria-label', 'Notifications');
            document.body.appendChild(el);
        }
        return el;
    }

    function show(opts) {
        const o = Object.assign({
            type: 'neutral',
            title: '',
            text: '',
            duration: 4200,
            position: 'top-right'
        }, opts || {});
        const el = document.createElement('div');
        el.className = 'fa-toast is-' + o.type;
        el.setAttribute('role', o.type === 'error' ? 'alert' : 'status');
        el.setAttribute('aria-live', o.type === 'error' ? 'assertive' : 'polite');

        const icon = o.type === 'loading'
            ? '<span class="spinner spinner-sm" aria-hidden="true"></span>'
            : '<i class="bi ' + (ICONS[o.type] || ICONS.neutral) + '" aria-hidden="true"></i>';

        el.innerHTML =
            icon +
            '<div class="fa-toast-main">' +
            (o.title ? '<div class="fa-toast-title">' + FA.util.escapeHtml(o.title) + '</div>' : '') +
            (o.text ? '<div class="fa-toast-text">' + FA.util.escapeHtml(o.text) + '</div>' : '') +
            '</div>' +
            '<button type="button" class="fa-toast-x" aria-label="Dismiss"><i class="bi bi-x-lg" aria-hidden="true"></i></button>';

        const host = stack(o.position);
        host.appendChild(el);

        let timer = null;
        const dismiss = () => {
            if (!el.isConnected) return;
            el.classList.add('is-leaving');
            setTimeout(() => el.remove(), 200);
        };
        el.querySelector('.fa-toast-x').addEventListener('click', dismiss);

        if (o.duration > 0 && o.type !== 'loading') {
            timer = setTimeout(dismiss, o.duration);
            el.addEventListener('mouseenter', () => clearTimeout(timer));
            el.addEventListener('focusin', () => clearTimeout(timer));
            el.addEventListener('mouseleave', () => {
                timer = setTimeout(dismiss, 1800);
            });
        }
        return {el, dismiss};
    }

    FA.toast = {show, stack};
})(window.LUMEN);
;