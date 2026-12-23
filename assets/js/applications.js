window.LUMEN = window.LUMEN || {};

(function (FA) {
    'use strict';

    function init() {
        const board = document.querySelector('[data-kanban]');
        if (!board) return;

        let dragged = null;

        board.querySelectorAll('.kanban-card').forEach(prepare);

        function prepare(card) {
            card.setAttribute('draggable', 'true');
            card.setAttribute('tabindex', '0');
            card.setAttribute('role', 'button');

            card.addEventListener('dragstart', (e) => {
                dragged = card;
                card.classList.add('is-dragging');
                e.dataTransfer.effectAllowed = 'move';
                try {
                    e.dataTransfer.setData('text/plain', card.dataset.id || '');
                } catch (err) {
                }
            });
            card.addEventListener('dragend', () => {
                card.classList.remove('is-dragging');
                dragged = null;
                board.querySelectorAll('.kanban-cards').forEach((c) => c.classList.remove('is-over'));
                counts();
            });

            card.addEventListener('keydown', (e) => {
                if (!e.ctrlKey && !e.metaKey) return;
                if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
                e.preventDefault();
                const cols = Array.from(board.querySelectorAll('.kanban-cards'));
                const here = cols.indexOf(card.closest('.kanban-cards'));
                const next = cols[here + (e.key === 'ArrowRight' ? 1 : -1)];
                if (!next) return;
                next.appendChild(card);
                card.focus();
                counts();
                const colName = next.closest('.kanban-col').querySelector('.kanban-col-title').textContent.trim();
                FA.toast.show({type: 'success', title: 'Card moved', text: 'Now in ' + colName + '.', duration: 2200});
            });
        }

        board.querySelectorAll('.kanban-cards').forEach((zone) => {
            zone.addEventListener('dragover', (e) => {
                e.preventDefault();
                e.dataTransfer.dropEffect = 'move';
                zone.classList.add('is-over');
                const after = below(zone, e.clientY);
                if (!dragged) return;
                if (after) zone.insertBefore(dragged, after);
                else zone.appendChild(dragged);
            });
            zone.addEventListener('dragleave', (e) => {
                if (!zone.contains(e.relatedTarget)) zone.classList.remove('is-over');
            });
            zone.addEventListener('drop', (e) => {
                e.preventDefault();
                zone.classList.remove('is-over');
                counts();
            });
        });

        function below(zone, y) {
            const cards = Array.from(zone.querySelectorAll('.kanban-card:not(.is-dragging)'));
            return cards.reduce((closest, child) => {
                const box = child.getBoundingClientRect();
                const offset = y - box.top - box.height / 2;
                return (offset < 0 && offset > closest.offset) ? {offset, element: child} : closest;
            }, {offset: Number.NEGATIVE_INFINITY}).element;
        }

        function counts() {
            board.querySelectorAll('.kanban-col').forEach((col) => {
                const n = col.querySelectorAll('.kanban-card').length;
                const badge = col.querySelector('.kanban-col-count');
                if (badge) badge.textContent = n;
                const empty = col.querySelector('[data-kanban-empty]');
                if (empty) empty.hidden = n > 0;
            });
        }

        counts();
    }

    FA.kanban = {init};
})(window.LUMEN);

(function (FA) {
    'use strict';

    function init() {
        const thread = document.getElementById('chat-thread');
        if (!thread) return;
        const form = document.getElementById('chat-form');
        const input = document.getElementById('chat-input');

        const toBottom = () => {
            thread.scrollTop = thread.scrollHeight;
        };
        toBottom();

        if (input) {
            const grow = () => {
                input.style.height = 'auto';
                input.style.height = Math.min(input.scrollHeight, 120) + 'px';
            };
            input.addEventListener('input', grow);
            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    form.requestSubmit();
                }
            });
        }

        if (form) {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                const text = input.value.trim();
                if (!text) return;
                append(text, true);
                input.value = '';
                input.style.height = 'auto';
                reply();
            });
        }

        function append(text, mine) {
            const now = new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
            const el = document.createElement('div');
            el.className = 'chat-msg' + (mine ? ' is-mine' : '');
            el.innerHTML =
                (mine ? '' : '<div class="avatar avatar-sm avatar-primary">RK</div>') +
                '<div><div class="chat-bubble">' + FA.util.escapeHtml(text) + '</div>' +
                '<div class="chat-meta">' + now + (mine ? ' · Sent' : '') + '</div></div>';
            thread.appendChild(el);
            toBottom();
            return el;
        }

        function reply() {
            const typing = document.createElement('div');
            typing.className = 'chat-msg';
            typing.innerHTML =
                '<div class="avatar avatar-sm avatar-primary">RK</div>' +
                '<div class="chat-bubble typing" aria-label="Rita is typing"><span></span><span></span><span></span></div>';
            thread.appendChild(typing);
            toBottom();

            const lines = [
                'Got it — I will pick that up this afternoon.',
                'Makes sense. Can you drop the file in the shared folder?',
                'Agreed. Let us review it at standup tomorrow.',
                'Thanks for flagging it. I will loop in the design team.'
            ];
            setTimeout(() => {
                typing.remove();
                append(lines[Math.floor(Math.random() * lines.length)], false);
            }, 1100 + Math.random() * 700);
        }
    }

    FA.chat = {init};
})(window.LUMEN);
(function (FA) {
    'use strict';

    function init() {
        const fm = document.querySelector('[data-filemanager]');
        if (!fm) return;
        const grid = fm.querySelector('[data-fm-items]');

        fm.querySelectorAll('[data-fm-view]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const view = btn.getAttribute('data-fm-view');
                fm.querySelectorAll('[data-fm-view]').forEach((b) => b.setAttribute('aria-checked', 'false'));
                btn.setAttribute('aria-checked', 'true');
                fm.setAttribute('data-view', view);
                grid.classList.toggle('file-grid', view === 'grid');
                grid.classList.toggle('stack-list', view === 'list');
                grid.querySelectorAll('[data-fm-item]').forEach((item) => {
                    item.classList.toggle('file-tile', view === 'grid');
                    item.classList.toggle('media-row', view === 'list');
                });
            });
        });

        grid.addEventListener('click', (e) => {
            const item = e.target.closest('[data-fm-item]');
            if (!item || e.target.closest('.dropdown')) return;
            if (!e.ctrlKey && !e.metaKey) {
                grid.querySelectorAll('.is-selected').forEach((el) => {
                    if (el !== item) el.classList.remove('is-selected');
                });
            }
            item.classList.toggle('is-selected');
            const n = grid.querySelectorAll('.is-selected').length;
            const bar = fm.querySelector('[data-fm-selection]');
            if (bar) {
                bar.hidden = n === 0;
                const count = bar.querySelector('[data-fm-count]');
                if (count) count.textContent = n;
            }
        });

        const search = fm.querySelector('[data-fm-search]');
        if (search) {
            search.addEventListener('input', FA.util.debounce(() => {
                const q = search.value.trim().toLowerCase();
                let shown = 0;
                grid.querySelectorAll('[data-fm-item]').forEach((item) => {
                    const hit = item.textContent.toLowerCase().includes(q);
                    item.hidden = !hit;
                    if (hit) shown++;
                });
                const empty = fm.querySelector('[data-fm-empty]');
                if (empty) empty.hidden = shown > 0;
            }, 160));
        }
    }

    FA.files = {init};
})(window.LUMEN);

(function (FA) {
    'use strict';

    const EVENTS = {
        3: [{t: 'Design review', c: ''}],
        7: [{t: 'Sprint planning', c: ''}, {t: 'Vendor call', c: 'ev-info'}],
        11: [{t: 'Payroll run', c: 'ev-success'}],
        12: [{t: 'Quarterly close', c: 'ev-warning'}, {t: 'Board pack due', c: 'ev-danger'}, {
            t: '1:1 with Dana',
            c: ''
        }],
        15: [{t: 'Release 4.2', c: 'ev-success'}],
        18: [{t: 'Security audit', c: 'ev-danger'}],
        21: [{t: 'Team offsite', c: 'ev-info'}],
        24: [{t: 'Customer workshop', c: ''}],
        27: [{t: 'Invoice batch', c: 'ev-success'}],
        29: [{t: 'Retro', c: ''}, {t: 'Roadmap sync', c: 'ev-info'}]
    };

    let view = new Date();

    function init() {
        const grid = document.getElementById('cal-grid');
        if (!grid) return;
        render();

        document.querySelectorAll('[data-cal-nav]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const dir = btn.getAttribute('data-cal-nav');
                if (dir === 'today') view = new Date();
                else view.setMonth(view.getMonth() + (dir === 'next' ? 1 : -1));
                render();
            });
        });

        grid.addEventListener('click', (e) => {
            const cell = e.target.closest('.cal-cell');
            if (!cell || cell.classList.contains('is-out')) return;
            grid.querySelectorAll('.cal-cell.is-picked').forEach((c) => c.classList.remove('is-picked'));
            cell.classList.add('is-picked');
            showDay(parseInt(cell.getAttribute('data-day'), 10));
        });
    }

    function render() {
        const grid = document.getElementById('cal-grid');
        const title = document.getElementById('cal-title');
        const y = view.getFullYear(), m = view.getMonth();
        const today = new Date();

        if (title) {
            title.textContent = view.toLocaleDateString(undefined, {month: 'long', year: 'numeric'});
        }

        const first = new Date(y, m, 1).getDay();
        const daysIn = new Date(y, m + 1, 0).getDate();
        const daysPrev = new Date(y, m, 0).getDate();
        const cells = [];

        for (let i = first - 1; i >= 0; i--) cells.push({d: daysPrev - i, out: true});
        for (let d = 1; d <= daysIn; d++) cells.push({d, out: false});
        while (cells.length % 7 !== 0) cells.push({d: cells.length - daysIn - first + 1, out: true});

        grid.innerHTML = cells.map((c) => {
            const isToday = !c.out && d0(y, m, c.d) === d0(today.getFullYear(), today.getMonth(), today.getDate());
            const evs = c.out ? [] : (EVENTS[c.d] || []);
            const shown = evs.slice(0, 2).map((e) =>
                '<span class="cal-event ' + e.c + '" title="' + FA.util.escapeHtml(e.t) + '">' + FA.util.escapeHtml(e.t) + '</span>'
            ).join('');
            const more = evs.length > 2 ? '<span class="cal-more">+' + (evs.length - 2) + ' more</span>' : '';
            return '<div class="cal-cell' + (c.out ? ' is-out' : '') + (isToday ? ' is-today' : '') +
                (evs.length ? ' has-events' : '') + '" data-day="' + c.d + '"' + (c.out ? '' : ' tabindex="0" role="button"') + '>' +
                '<span class="cal-date">' + c.d + '</span>' + shown + more + '</div>';
        }).join('');

        showDay(today.getMonth() === m && today.getFullYear() === y ? today.getDate() : 1);
    }

    function d0(y, m, d) {
        return y * 10000 + m * 100 + d;
    }

    function showDay(day) {
        const host = document.getElementById('cal-day-events');
        if (!host) return;
        const evs = EVENTS[day] || [];
        const label = new Date(view.getFullYear(), view.getMonth(), day)
            .toLocaleDateString(undefined, {weekday: 'long', month: 'long', day: 'numeric'});

        const heading = document.getElementById('cal-day-title');
        if (heading) heading.textContent = label;

        if (!evs.length) {
            host.innerHTML =
                '<div class="empty" style="padding:28px 12px">' +
                '<div class="empty-art" style="width:52px;height:52px;font-size:1.375rem"><i class="bi bi-calendar-check"></i></div>' +
                '<h3>Nothing scheduled</h3><p>This day is clear. A good one to protect for focused work.</p>' +
                '<button class="btn btn-outline-primary btn-sm" data-bs-toggle="modal" data-bs-target="#event-modal">' +
                '<i class="bi bi-plus-lg"></i> Add an event</button></div>';
            return;
        }
        const times = ['09:00', '11:30', '14:00', '16:30'];
        host.innerHTML = '<ul class="stack-list">' + evs.map((e, i) =>
            '<li><div class="media-row">' +
            '<span class="cal-event ' + e.c + '" style="width:4px;padding:0;height:34px"></span>' +
            '<div class="media-row-main"><div class="media-row-title">' + FA.util.escapeHtml(e.t) + '</div>' +
            '<div class="media-row-sub">' + times[i % times.length] + ' · 45 min · Meeting room 2</div></div>' +
            '<div class="media-row-end"><button class="btn btn-ghost btn-icon btn-sm" aria-label="Edit event">' +
            '<i class="bi bi-pencil"></i></button></div>' +
            '</div></li>'
        ).join('') + '</ul>';
    }

    FA.calendar = {init};
})(window.LUMEN);
