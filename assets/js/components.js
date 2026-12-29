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

(function (FA) {
    'use strict';

    let modal = null, input = null, list = null, items = [], active = -1;

    const COMMANDS = [
        {g: 'Dashboards', i: 'bi-graph-up-arrow', t: 'Analytics', u: 'index.html'},
        {g: 'Dashboards', i: 'bi-bag', t: 'E-Commerce', u: 'pages/dashboards/ecommerce.html'},
        {g: 'Dashboards', i: 'bi-people', t: 'CRM', u: 'pages/dashboards/crm.html'},
        {g: 'Dashboards', i: 'bi-cash-stack', t: 'Finance', u: 'pages/dashboards/finance.html'},
        {g: 'Dashboards', i: 'bi-kanban', t: 'Project Management', u: 'pages/dashboards/projects.html'},
        {g: 'Dashboards', i: 'bi-cpu', t: 'AI / Machine Learning', u: 'pages/dashboards/ai.html'},

        {g: 'Products', i: 'bi-box-seam', t: 'Products', u: 'pages/e-commerce/products.html'},
        {g: 'Products', i: 'bi-plus-square', t: 'Add product', u: 'pages/e-commerce/product-edit.html'},
        {g: 'Products', i: 'bi-boxes', t: 'Inventory', u: 'pages/e-commerce/inventory.html'},
        {g: 'Products', i: 'bi-receipt', t: 'Orders', u: 'pages/e-commerce/orders.html'},

        {g: 'People', i: 'bi-person-lines-fill', t: 'Users', u: 'pages/users/list.html'},
        {g: 'People', i: 'bi-person-badge', t: 'Roles & permissions', u: 'pages/users/roles.html'},
        {g: 'People', i: 'bi-people-fill', t: 'Teams', u: 'pages/users/teams.html'},
        {g: 'People', i: 'bi-person-circle', t: 'My profile', u: 'pages/users/profile.html'},

        {g: 'Applications', i: 'bi-envelope', t: 'Mail', u: 'pages/applications/mail.html'},
        {g: 'Applications', i: 'bi-chat-dots', t: 'Chat', u: 'pages/applications/chat.html'},
        {g: 'Applications', i: 'bi-folder2-open', t: 'File manager', u: 'pages/applications/file-manager.html'},
        {g: 'Applications', i: 'bi-calendar3', t: 'Calendar', u: 'pages/applications/calendar.html'},
        {g: 'Applications', i: 'bi-kanban', t: 'Kanban board', u: 'pages/applications/kanban.html'},

        {g: 'Settings', i: 'bi-sliders', t: 'General settings', u: 'pages/settings/general.html'},
        {g: 'Settings', i: 'bi-shield-lock', t: 'Security', u: 'pages/settings/security.html'},
        {g: 'Settings', i: 'bi-credit-card', t: 'Billing', u: 'pages/settings/billing.html'},
        {g: 'Settings', i: 'bi-key', t: 'API keys', u: 'pages/settings/api-keys.html'},

        {g: 'Design system', i: 'bi-palette', t: 'Colour system', u: 'pages/utilities/colors.html'},
        {g: 'Design system', i: 'bi-type', t: 'Typography', u: 'pages/utilities/typography.html'},
        {g: 'Design system', i: 'bi-rulers', t: 'Spacing & radius', u: 'pages/utilities/spacing.html'},
        {g: 'Design system', i: 'bi-phone', t: 'Responsive lab', u: 'pages/utilities/responsive-lab.html'},
        {g: 'Design system', i: 'bi-emoji-smile', t: 'Icons', u: 'pages/components/icons.html'},

        {
            g: 'Actions',
            i: 'bi-moon-stars',
            t: 'Switch light / dark',
            a: () => FA.theme.set('mode', FA.theme.resolvedMode() === 'dark' ? 'light' : 'dark')
        },
        {
            g: 'Actions',
            i: 'bi-lightning-charge',
            t: 'Toggle neon style',
            a: () => FA.theme.set('style', FA.theme.get('style') === 'neon' ? 'standard' : 'neon')
        },
        {
            g: 'Actions',
            i: 'bi-translate',
            t: 'Switch LTR / RTL',
            a: () => FA.theme.set('dir', FA.theme.get('dir') === 'rtl' ? 'ltr' : 'rtl')
        },
        {
            g: 'Actions',
            i: 'bi-arrows-collapse',
            t: 'Toggle compact density',
            a: () => FA.theme.set('density', FA.theme.get('density') === 'compact' ? 'comfortable' : 'compact')
        },
        {
            g: 'Actions', i: 'bi-gear', t: 'Open the customizer', a: () => {
                const el = document.getElementById('customizer');
                if (el) bootstrap.Offcanvas.getOrCreateInstance(el).show();
            }
        }
    ];

    function base() {
        return document.documentElement.getAttribute('data-root') || '';
    }

    function render(query) {
        const q = (query || '').trim().toLowerCase();
        const matches = q
            ? COMMANDS.filter((c) => c.t.toLowerCase().includes(q) || c.g.toLowerCase().includes(q))
            : COMMANDS.slice(0, 8);

        if (!matches.length) {
            list.innerHTML =
                '<div class="empty" style="padding:32px 16px">' +
                '<div class="empty-art" style="width:56px;height:56px;font-size:1.5rem"><i class="bi bi-search"></i></div>' +
                '<h3>No matches</h3><p>Nothing here answers to “' + FA.util.escapeHtml(query) + '”. Try a shorter word.</p>' +
                '</div>';
            items = [];
            active = -1;
            return;
        }

        let html = '', group = null;
        matches.forEach((c) => {
            if (c.g !== group) {
                group = c.g;
                html += '<div class="palette-group-title">' + c.g + '</div>';
            }
            const isAction = !!c.a;
            html += (isAction ? '<button type="button" class="palette-item"' : '<a class="palette-item" href="' + base() + c.u + '"') +
                ' data-cmd="' + FA.util.escapeHtml(c.t) + '">' +
                '<i class="bi ' + c.i + '" aria-hidden="true"></i>' +
                '<span>' + FA.util.escapeHtml(c.t) + '</span>' +
                '<span class="palette-item-meta">' + (isAction ? 'Action' : 'Page') + '</span>' +
                (isAction ? '</button>' : '</a>');
        });
        list.innerHTML = html;

        items = Array.from(list.querySelectorAll('.palette-item'));
        items.forEach((el, i) => {
            const cmd = matches[i];
            el.addEventListener('mouseenter', () => setActive(i));
            if (cmd && cmd.a) {
                el.addEventListener('click', () => {
                    bootstrap.Modal.getInstance(modal).hide();
                    cmd.a();
                });
            }
        });
        setActive(0);
    }

    function setActive(i) {
        if (!items.length) return;
        active = Math.max(0, Math.min(i, items.length - 1));
        items.forEach((el, n) => el.classList.toggle('is-active', n === active));
        items[active].scrollIntoView({block: 'nearest'});
    }

    function onKey(e) {
        if (e.key === 'ArrowDown') {
            e.preventDefault();
            setActive(active + 1);
        } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            setActive(active - 1);
        } else if (e.key === 'Enter') {
            if (items[active]) {
                e.preventDefault();
                items[active].click();
            }
        }
    }

    function init() {
        modal = document.getElementById('command-palette');
        if (!modal) return;
        input = modal.querySelector('.palette-input');
        list = modal.querySelector('.palette-results');

        input.addEventListener('input', () => render(input.value));
        input.addEventListener('keydown', onKey);
        modal.addEventListener('shown.bs.modal', () => {
            input.value = '';
            render('');
            input.focus();
        });

        document.addEventListener('keydown', (e) => {
            const k = e.key.toLowerCase();
            if ((e.metaKey || e.ctrlKey) && k === 'k') {
                e.preventDefault();
                bootstrap.Modal.getOrCreateInstance(modal).show();
            }
            if (k === '/' && !e.metaKey && !e.ctrlKey && !/^(input|textarea|select)$/i.test(document.activeElement.tagName)
                && !document.activeElement.isContentEditable) {
                e.preventDefault();
                bootstrap.Modal.getOrCreateInstance(modal).show();
            }
        });
    }

    FA.palette = {init, COMMANDS};
})(window.LUMEN);

(function (FA) {
    'use strict';

    function init(rootEl) {
        const table = rootEl.querySelector('table');
        if (!table) return;

        const tbody = table.querySelector('tbody');
        const allRows = Array.from(tbody.querySelectorAll('tr')).filter(r => !r.classList.contains('row-detail'));
        const search = rootEl.querySelector('[data-dt="search"]');
        const pageSizeSel = rootEl.querySelector('[data-dt="page-size"]');
        const pager = rootEl.querySelector('[data-dt="pager"]');
        const info = rootEl.querySelector('[data-dt="info"]');
        const bulk = rootEl.querySelector('.bulk-bar');
        const bulkCount = rootEl.querySelector('[data-dt="bulk-count"]');
        const checkAll = rootEl.querySelector('[data-dt="check-all"]');
        const filters = Array.from(rootEl.querySelectorAll('[data-dt-filter]'));
        const emptyState = rootEl.querySelector('[data-dt="empty"]');

        let rows = allRows.slice();
        let page = 1;
        let pageSize = pageSizeSel ? parseInt(pageSizeSel.value, 10) : 10;
        let sortCol = -1, sortDir = 1;

        const cellText = (row, i) => {
            const td = row.children[i];
            if (!td) return '';
            return (td.getAttribute('data-sort') || td.textContent || '').trim();
        };

        function applyFilters() {
            const q = (search && search.value || '').trim().toLowerCase();
            rows = allRows.filter((row) => {
                if (q && !row.textContent.toLowerCase().includes(q)) return false;
                for (const f of filters) {
                    const val = f.value;
                    if (!val) continue;
                    const key = f.getAttribute('data-dt-filter');
                    const cell = row.querySelector('[data-filter-' + key + ']');
                    const rowVal = cell ? cell.getAttribute('data-filter-' + key) : row.getAttribute('data-' + key);
                    if (rowVal !== val) return false;
                }
                return true;
            });
            page = 1;
            draw();
        }

        function sortBy(i) {
            if (sortCol === i) sortDir *= -1; else {
                sortCol = i;
                sortDir = 1;
            }
            rows.sort((a, b) => {
                const x = cellText(a, i), y = cellText(b, i);
                const nx = parseFloat(x.replace(/[^0-9.\-]/g, '')), ny = parseFloat(y.replace(/[^0-9.\-]/g, ''));
                const bothNumeric = !isNaN(nx) && !isNaN(ny) && /[\d]/.test(x) && /[\d]/.test(y);
                return (bothNumeric ? nx - ny : x.localeCompare(y, undefined, {numeric: true})) * sortDir;
            });
            table.querySelectorAll('th').forEach((th, n) => {
                if (!th.classList.contains('th-sort')) return;
                th.setAttribute('aria-sort', n === i ? (sortDir === 1 ? 'ascending' : 'descending') : 'none');
            });
            draw();
        }

        function draw() {
            const total = rows.length;
            const pages = Math.max(1, Math.ceil(total / pageSize));
            page = Math.min(page, pages);
            const start = (page - 1) * pageSize;
            const slice = rows.slice(start, start + pageSize);

            allRows.forEach((r) => {
                r.hidden = true;
                const det = r.nextElementSibling;
                if (det && det.classList.contains('row-detail')) det.hidden = true;
            });
            slice.forEach((r) => {
                r.hidden = false;
                tbody.appendChild(r);
                const det = r.nextElementSibling;
                if (det && det.classList.contains('row-detail')) {
                    det.hidden = false;
                    tbody.appendChild(det);
                }
            });

            if (emptyState) emptyState.hidden = total !== 0;
            if (table.parentElement) table.parentElement.hidden = false;

            if (info) {
                info.textContent = total === 0
                    ? 'No matching rows'
                    : 'Showing ' + (start + 1) + '–' + Math.min(start + pageSize, total) + ' of ' + total;
            }
            if (pager) drawPager(pages);
            updateBulk();
        }

        function drawPager(pages) {
            let html = '<li class="page-item' + (page === 1 ? ' disabled' : '') + '">' +
                '<button class="page-link" data-go="' + (page - 1) + '" aria-label="Previous page"><i class="bi bi-chevron-left"></i></button></li>';

            const win = [];
            for (let p = 1; p <= pages; p++) {
                if (p === 1 || p === pages || Math.abs(p - page) <= 1) win.push(p);
                else if (win[win.length - 1] !== '…') win.push('…');
            }
            win.forEach((p) => {
                if (p === '…') {
                    html += '<li class="page-item disabled pg-num"><span class="page-link">…</span></li>';
                    return;
                }
                html += '<li class="page-item pg-num' + (p === page ? ' active pg-current' : '') + '">' +
                    '<button class="page-link" data-go="' + p + '"' + (p === page ? ' aria-current="page"' : '') + '>' + p + '</button></li>';
            });
            html += '<li class="page-item' + (page === pages ? ' disabled' : '') + '">' +
                '<button class="page-link" data-go="' + (page + 1) + '" aria-label="Next page"><i class="bi bi-chevron-right"></i></button></li>';
            pager.innerHTML = html;
        }

        function updateBulk() {
            if (!bulk) return;
            const checks = Array.from(tbody.querySelectorAll('tr:not([hidden]) input[type="checkbox"][data-row-check]'));
            const on = checks.filter((c) => c.checked);
            bulk.hidden = on.length === 0;
            if (bulkCount) bulkCount.textContent = on.length;
            checks.forEach((c) => c.closest('tr').classList.toggle('is-selected', c.checked));
            if (checkAll) {
                checkAll.checked = checks.length > 0 && on.length === checks.length;
                checkAll.indeterminate = on.length > 0 && on.length < checks.length;
            }
        }

        table.querySelectorAll('th.th-sort').forEach((th, _, arr) => {
            const i = Array.from(th.parentElement.children).indexOf(th);
            th.setAttribute('aria-sort', 'none');
            th.setAttribute('tabindex', '0');
            th.setAttribute('role', 'columnheader');
            const go = () => sortBy(i);
            th.addEventListener('click', go);
            th.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    go();
                }
            });
        });

        if (search) search.addEventListener('input', FA.util.debounce(applyFilters, 180));
        filters.forEach((f) => f.addEventListener('change', applyFilters));
        if (pageSizeSel) pageSizeSel.addEventListener('change', () => {
            pageSize = parseInt(pageSizeSel.value, 10);
            page = 1;
            draw();
        });
        if (pager) pager.addEventListener('click', (e) => {
            const b = e.target.closest('[data-go]');
            if (!b) return;
            const p = parseInt(b.getAttribute('data-go'), 10);
            if (p >= 1) {
                page = p;
                draw();
                rootEl.scrollIntoView({block: 'nearest', behavior: 'smooth'});
            }
        });

        tbody.addEventListener('change', (e) => {
            if (e.target.matches('[data-row-check]')) updateBulk();
        });
        if (checkAll) checkAll.addEventListener('change', () => {
            tbody.querySelectorAll('tr:not([hidden]) [data-row-check]').forEach((c) => {
                c.checked = checkAll.checked;
            });
            updateBulk();
        });

        rootEl.querySelectorAll('[data-col-toggle]').forEach((cb) => {
            cb.addEventListener('change', () => {
                const i = parseInt(cb.getAttribute('data-col-toggle'), 10);
                table.querySelectorAll('tr').forEach((tr) => {
                    const cell = tr.children[i];
                    if (cell) cell.hidden = !cb.checked;
                });
            });
        });

        tbody.addEventListener('click', (e) => {
            const t = e.target.closest('.row-toggle');
            if (!t) return;
            const tr = t.closest('tr');
            const det = tr.nextElementSibling;
            if (!det || !det.classList.contains('row-detail')) return;
            const open = t.getAttribute('aria-expanded') === 'true';
            t.setAttribute('aria-expanded', open ? 'false' : 'true');
            det.hidden = open;
        });

        const scroller = rootEl.querySelector('.table-scroll');
        if (scroller) {
            scroller.addEventListener('scroll', FA.util.throttle(() => {
                scroller.classList.toggle('is-scrolled', Math.abs(scroller.scrollLeft) > 4);
            }, 80), {passive: true});
        }

        draw();
    }

    function initAll() {
        document.querySelectorAll('[data-datatable]').forEach(init);
    }

    FA.table = {init, initAll};
})(window.LUMEN);

(function (FA) {
    'use strict';

    function validation() {
        document.querySelectorAll('form[data-validate]').forEach((form) => {
            const pw = form.querySelector('[data-pw]');
            const confirm = form.querySelector('[data-pw-confirm]');
            const check = () => {
                if (!pw || !confirm) return;
                confirm.setCustomValidity(confirm.value && confirm.value !== pw.value ? 'Passwords do not match' : '');
            };
            if (confirm) {
                confirm.addEventListener('input', check);
                pw.addEventListener('input', check);
            }

            form.addEventListener('submit', (e) => {
                check();
                if (!form.checkValidity()) {
                    e.preventDefault();
                    e.stopPropagation();
                    form.classList.add('was-validated');
                    const bad = form.querySelector(':invalid');
                    if (bad) {
                        bad.focus();
                        bad.scrollIntoView({block: 'center', behavior: 'smooth'});
                    }
                    return;
                }
                e.preventDefault();
                form.classList.add('was-validated');
                const btn = form.querySelector('[type="submit"]');
                if (btn) {
                    btn.classList.add('is-loading');
                    setTimeout(() => {
                        btn.classList.remove('is-loading');
                        FA.toast.show({type: 'success', title: 'Saved', text: 'Your changes are live.'});
                    }, 900);
                }
            });
        });

        document.querySelectorAll('[data-pw-strength]').forEach((input) => {
            const out = document.querySelector(input.getAttribute('data-pw-strength'));
            if (!out) return;
            const bar = out.querySelector('.progress-bar');
            const label = out.querySelector('[data-pw-label]');
            input.addEventListener('input', () => {
                const v = input.value;
                let score = 0;
                if (v.length >= 8) score++;
                if (v.length >= 12) score++;
                if (/[A-Z]/.test(v) && /[a-z]/.test(v)) score++;
                if (/\d/.test(v)) score++;
                if (/[^\w\s]/.test(v)) score++;
                const pct = (score / 5) * 100;
                const words = ['Too short', 'Weak', 'Fair', 'Good', 'Strong', 'Excellent'];
                if (bar) {
                    bar.style.width = pct + '%';
                    bar.style.background = score <= 1 ? 'var(--danger)' : score <= 3 ? 'var(--warning)' : 'var(--success)';
                }
                if (label) label.textContent = v ? words[score] : '';
            });
        });
    }

    function tags() {
        document.querySelectorAll('.tag-field').forEach((field) => {
            const input = field.querySelector('input');
            if (!input) return;
            const add = (text) => {
                const v = text.trim().replace(/,$/, '');
                if (!v) return;
                const pill = document.createElement('span');
                pill.className = 'tag-pill';
                pill.innerHTML = FA.util.escapeHtml(v) +
                    '<button type="button" aria-label="Remove ' + FA.util.escapeHtml(v) + '"><i class="bi bi-x"></i></button>';
                field.insertBefore(pill, input);
                input.value = '';
            };
            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ',') {
                    e.preventDefault();
                    add(input.value);
                } else if (e.key === 'Backspace' && !input.value) {
                    const last = field.querySelector('.tag-pill:last-of-type');
                    if (last) last.remove();
                }
            });
            field.addEventListener('click', (e) => {
                if (e.target.closest('.tag-pill button')) {
                    e.target.closest('.tag-pill').remove();
                    return;
                }
                if (e.target === field) input.focus();
            });
        });
    }

    function otp() {
        document.querySelectorAll('.otp-group').forEach((group) => {
            const inputs = Array.from(group.querySelectorAll('input'));
            inputs.forEach((inp, i) => {
                inp.setAttribute('inputmode', 'numeric');
                inp.setAttribute('maxlength', '1');
                inp.setAttribute('autocomplete', i === 0 ? 'one-time-code' : 'off');
                if (!inp.hasAttribute('aria-label')) {
                    inp.setAttribute('aria-label', 'Digit ' + (i + 1) + ' of ' + inputs.length);
                }
                inp.addEventListener('input', () => {
                    inp.value = inp.value.replace(/\D/g, '').slice(0, 1);
                    if (inp.value && inputs[i + 1]) inputs[i + 1].focus();
                });
                inp.addEventListener('keydown', (e) => {
                    if (e.key === 'Backspace' && !inp.value && inputs[i - 1]) inputs[i - 1].focus();
                    if (e.key === 'ArrowLeft' && inputs[i - 1]) inputs[i - 1].focus();
                    if (e.key === 'ArrowRight' && inputs[i + 1]) inputs[i + 1].focus();
                });
                inp.addEventListener('paste', (e) => {
                    e.preventDefault();
                    const digits = (e.clipboardData.getData('text') || '').replace(/\D/g, '').split('');
                    inputs.forEach((box, n) => {
                        if (digits[n] !== undefined) box.value = digits[n];
                    });
                    const next = inputs[Math.min(digits.length, inputs.length - 1)];
                    if (next) next.focus();
                });
            });
        });
    }

    function passwordToggles() {
        document.querySelectorAll('[data-toggle-password]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const input = document.querySelector(btn.getAttribute('data-toggle-password'));
                if (!input) return;
                const show = input.type === 'password';
                input.type = show ? 'text' : 'password';
                const icon = btn.querySelector('i');
                if (icon) icon.className = show ? 'bi bi-eye-slash' : 'bi bi-eye';
                btn.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
            });
        });
    }

    function ranges() {
        document.querySelectorAll('input[type="range"][data-output]').forEach((r) => {
            const out = document.querySelector(r.getAttribute('data-output'));
            const sync = () => {
                if (out) out.textContent = r.value;
            };
            r.addEventListener('input', sync);
            sync();
        });
    }

    function dropzones() {
        document.querySelectorAll('.dropzone').forEach((zone) => {
            const input = zone.querySelector('input[type="file"]');
            ['dragenter', 'dragover'].forEach(ev => zone.addEventListener(ev, (e) => {
                e.preventDefault();
                zone.classList.add('is-over');
            }));
            ['dragleave', 'drop'].forEach(ev => zone.addEventListener(ev, (e) => {
                e.preventDefault();
                zone.classList.remove('is-over');
            }));
            zone.addEventListener('drop', (e) => {
                const n = e.dataTransfer.files.length;
                FA.toast.show({
                    type: 'success',
                    title: n + (n === 1 ? ' file' : ' files') + ' ready',
                    text: 'Upload starts when you save.'
                });
            });
            if (!zone.matches('label')) {
                zone.addEventListener('click', () => input && input.click());
                zone.addEventListener('keydown', (e) => {
                    if ((e.key === 'Enter' || e.key === ' ') && input) {
                        e.preventDefault();
                        input.click();
                    }
                });
                zone.setAttribute('tabindex', '0');
                zone.setAttribute('role', 'button');
            }
        });
    }

    FA.forms = {
        init: () => {
            validation();
            tags();
            otp();
            passwordToggles();
            ranges();
            dropzones();
        }
    };
})(window.LUMEN);

(function (FA) {
    'use strict';

    function copyButtons() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-copy]');
            if (!btn) return;
            const sel = btn.getAttribute('data-copy');
            const src = sel.startsWith('#') || sel.startsWith('.') ? document.querySelector(sel) : null;
            const text = src ? (src.value !== undefined ? src.value : src.textContent) : sel;
            FA.util.copy(String(text).trim()).then((ok) => {
                FA.toast.show(ok
                    ? {type: 'success', title: 'Copied', duration: 1800}
                    : {type: 'error', title: 'Could not copy', text: 'Select the text and copy it manually.'});
            });
        });
    }

    function bootstrapComponents() {
        document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((el) => {
            new bootstrap.Tooltip(el, {container: 'body'});
        });
        document.querySelectorAll('[data-bs-toggle="popover"]').forEach((el) => {
            new bootstrap.Popover(el, {container: 'body'});
        });
    }

    function demoButtons() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-demo-toast]');
            if (btn) {
                const type = btn.getAttribute('data-demo-toast');
                const copy = {
                    success: ['Changes published', 'Your update is live for everyone on the team.'],
                    error: ['Upload failed', 'The file exceeds the 25 MB limit. Try compressing it.'],
                    warning: ['Storage almost full', 'You are using 92% of your plan allowance.'],
                    info: ['New version available', 'Reload to pick up the latest build.'],
                    neutral: ['Reminder', 'The weekly report is due on Friday.'],
                    loading: ['Syncing inventory', 'This usually takes about a minute.']
                }[type] || ['Notification', ''];
                FA.toast.show({
                    type, title: copy[0], text: copy[1],
                    position: btn.getAttribute('data-demo-pos') || 'top-right',
                    duration: type === 'loading' ? 3000 : 4200
                });
            }
            const load = e.target.closest('[data-demo-loading]');
            if (load && !load.classList.contains('is-loading')) {
                load.classList.add('is-loading');
                setTimeout(() => load.classList.remove('is-loading'), 1600);
            }
        });
    }

    function counters() {
        const els = document.querySelectorAll('[data-count-to]');
        if (!els.length) return;
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
            els.forEach((el) => {
                el.textContent = el.getAttribute('data-count-to');
            });
            return;
        }
        const io = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (!entry.isIntersecting) return;
                const el = entry.target;
                io.unobserve(el);
                const target = el.getAttribute('data-count-to');
                const prefix = el.getAttribute('data-count-prefix') || '';
                const suffix = el.getAttribute('data-count-suffix') || '';
                const num = parseFloat(String(target).replace(/[^0-9.\-]/g, ''));
                if (isNaN(num)) {
                    el.textContent = target;
                    return;
                }
                const decimals = (String(target).split('.')[1] || '').length;
                const t0 = performance.now(), dur = 900;
                (function step(now) {
                    const p = Math.min(1, (now - t0) / dur);
                    const eased = 1 - Math.pow(1 - p, 3);
                    el.textContent = prefix + FA.util.fmt(num * eased, {
                        minimumFractionDigits: decimals, maximumFractionDigits: decimals
                    }) + suffix;
                    if (p < 1) requestAnimationFrame(step);
                })(t0);
            });
        }, {threshold: 0.2});
        els.forEach((el) => io.observe(el));
    }

    function gauges() {
        document.querySelectorAll('.gauge[data-value]').forEach((g) => {
            const fill = g.querySelector('.gauge-fill');
            if (!fill) return;
            const r = fill.r.baseVal.value;
            const c = 2 * Math.PI * r;
            const pct = Math.max(0, Math.min(100, parseFloat(g.getAttribute('data-value')) || 0));
            fill.style.strokeDasharray = c;
            fill.style.strokeDashoffset = c;
            requestAnimationFrame(() => {
                fill.style.strokeDashoffset = c * (1 - pct / 100);
            });
        });
    }

    function printAction() {
        document.addEventListener('click', (e) => {
            if (e.target.closest('[data-action="print"]')) {
                e.preventDefault();
                window.print();
            }
        });
    }

    FA.ui = {
        init: () => {
            copyButtons();
            bootstrapComponents();
            demoButtons();
            counters();
            gauges();
            printAction();
        }
    };
})(window.LUMEN);