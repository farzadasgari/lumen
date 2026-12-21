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
})(window.LUMEN);