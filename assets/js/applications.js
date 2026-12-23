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