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