(function () {
    'use strict';

    function init() {
        const frame = document.getElementById('vp-frame');
        const iframe = document.getElementById('vp-iframe');
        const label = document.getElementById('vp-label');
        const picker = document.getElementById('vp-page');
        const widths = document.getElementById('vp-widths');
        if (!frame || !iframe) return;

        const HEIGHTS = {320: 568, 375: 812, 430: 932, 768: 1024, 1024: 768, 1440: 900};
        const NAMES = {
            320: 'Smallest supported width', 375: 'iPhone-class width',
            430: 'Large phone', 768: 'Tablet portrait',
            1024: 'Tablet landscape', 1440: 'Laptop'
        };

        function set(w) {
            const h = HEIGHTS[w] || 800;
            frame.style.width = w + 'px';
            iframe.style.height = Math.min(h, 720) + "px";
            if (label) label.textContent = w + ' × ' + h;
            const cap = frame.parentElement.querySelector('.viewport-bar .u-subtle');
            if (cap) cap.textContent = NAMES[w] || '';
        }

        if (widths) {
            widths.addEventListener('click', (e) => {
                const b = e.target.closest('[data-viewport]');
                if (!b) return;
                widths.querySelectorAll('.seg-btn').forEach((x) => {
                    x.classList.remove('active');
                    x.setAttribute('aria-pressed', 'false');
                });
                b.classList.add('active');
                b.setAttribute('aria-pressed', 'true');
                set(parseInt(b.dataset.viewport, 10));
            });
        }

        if (picker) {
            picker.addEventListener('change', () => {
                iframe.src = picker.value;
            });
        }

        set(375);
    }

    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
    else init();
})();
