window.pageCharts = function (charts) {
    charts.create('chart-training', ({colors, axes, areaFill}) => {
        const c = colors(2);
        const epochs = Array.from({length: 40}, (_, i) => i + 1);

        const loss = epochs.map((e) => +(2.9 * Math.exp(-e / 9) + 0.18 + Math.sin(e / 2.4) * 0.022).toFixed(3));
        const acc = epochs.map((e) => +(96.4 - 44 * Math.exp(-e / 7.5) + Math.sin(e / 3.1) * 0.5).toFixed(2));

        return {
            type: 'line',
            data: {
                labels: epochs,
                datasets: [
                    {
                        label: 'Training loss', data: loss, borderColor: c[0], borderWidth: 2,
                        tension: 0.3, pointRadius: 0, pointHoverRadius: 4, fill: true, yAxisID: 'y',
                        backgroundColor: (ctx) => areaFill(ctx.chart.ctx, ctx.chart.chartArea, c[0], 0.24)
                    },
                    {
                        label: 'Validation accuracy', data: acc, borderColor: c[1], borderWidth: 2,
                        tension: 0.3, pointRadius: 0, pointHoverRadius: 4, fill: false, yAxisID: 'y1'
                    }
                ]
            },
            options: {
                interaction: {mode: 'index', intersect: false},
                scales: Object.assign(axes({beginAtZero: true}), {
                    y1: {
                        position: 'right', min: 40, max: 100,
                        grid: {display: false}, border: {display: false},
                        ticks: {maxTicksLimit: 5, padding: 8, callback: (v) => v + '%'}
                    }
                }),
                plugins: {
                    tooltip: {callbacks: {title: (items) => 'Epoch ' + items[0].label}}
                }
            }
        };
    });

    const canvas = document.getElementById('neural-net');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

    const LAYERS = [
        [{y: 0.5, label: 'ingress'}],
        [{y: 0.22}, {y: 0.5}, {y: 0.78}],
        [{y: 0.16}, {y: 0.38}, {y: 0.62}, {y: 0.84}],
        [{y: 0.34}, {y: 0.66}]
    ];

    let nodes = [], edges = [], pulses = [];
    let w = 0, h = 0, dpr = 1, raf = null, last = 0, visible = true;
    let colors = readColors();

    function readColors() {
        const t = LUMEN.theme.token;
        return {
            primary: t('--primary', '#7C3AED'),
            rgb: t('--primary-rgb', '124, 58, 237'),
            line: t('--border', '#E2E5EB'),
            ink: t('--chart-ink', '#5C6675'),
            surface: t('--surface', '#fff'),
            neon: document.documentElement.getAttribute('data-style') === 'neon'
        };
    }

    function layout() {
        const rect = canvas.getBoundingClientRect();
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = rect.width;
        h = rect.height;
        canvas.width = Math.round(w * dpr);
        canvas.height = Math.round(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        const padX = Math.max(28, w * 0.07);
        nodes = [];
        LAYERS.forEach((layer, li) => {
            const x = padX + (w - padX * 2) * (li / (LAYERS.length - 1));
            layer.forEach((n, ni) => {
                nodes.push({
                    x, y: h * n.y, layer: li, index: ni,
                    r: li === 0 ? 9 : li === LAYERS.length - 1 ? 8 : 6.5,
                    label: n.label,
                    phase: (li * 3 + ni) * 0.9
                });
            });
        });

        edges = [];
        for (let li = 0; li < LAYERS.length - 1; li++) {
            const from = nodes.filter((n) => n.layer === li);
            const to = nodes.filter((n) => n.layer === li + 1);
            from.forEach((a) => to.forEach((b) => edges.push({a, b})));
        }
    }

    function spawn() {
        if (pulses.length > 26) return;
        const edge = edges[Math.floor(Math.random() * edges.length)];
        if (!edge || edge.a.layer !== 0) {
            const first = edges.filter((e) => e.a.layer === 0);
            pulses.push({
                edge: first[Math.floor(Math.random() * first.length)],
                t: 0,
                speed: 0.006 + Math.random() * 0.008
            });
            return;
        }
        pulses.push({edge, t: 0, speed: 0.006 + Math.random() * 0.008});
    }

    function draw(animate) {
        ctx.clearRect(0, 0, w, h);
        const rgb = colors.rgb;

        ctx.lineWidth = 1;
        edges.forEach((e) => {
            ctx.strokeStyle = 'rgba(' + rgb + ', ' + (colors.neon ? 0.16 : 0.12) + ')';
            ctx.beginPath();
            ctx.moveTo(e.a.x, e.a.y);
            ctx.bezierCurveTo((e.a.x + e.b.x) / 2, e.a.y, (e.a.x + e.b.x) / 2, e.b.y, e.b.x, e.b.y);
            ctx.stroke();
        });

        if (animate) {
            pulses.forEach((p) => {
                const {a, b} = p.edge;
                const t = p.t;
                const mx = (a.x + b.x) / 2;
                const it = 1 - t;
                const x = it * it * it * a.x + 3 * it * it * t * mx + 3 * it * t * t * mx + t * t * t * b.x;
                const y = it * it * it * a.y + 3 * it * it * t * a.y + 3 * it * t * t * b.y + t * t * t * b.y;

                const grad = ctx.createRadialGradient(x, y, 0, x, y, 7);
                grad.addColorStop(0, 'rgba(' + rgb + ', 0.95)');
                grad.addColorStop(1, 'rgba(' + rgb + ', 0)');
                ctx.fillStyle = grad;
                ctx.beginPath();
                ctx.arc(x, y, 7, 0, Math.PI * 2);
                ctx.fill();
            });
        }

        nodes.forEach((n, i) => {
            const pulse = animate ? 1 + Math.sin(performance.now() / 900 + n.phase) * 0.10 : 1;
            const r = n.r * pulse;

            if (colors.neon) {
                ctx.shadowColor = 'rgba(' + rgb + ', 0.85)';
                ctx.shadowBlur = 14;
            }

            ctx.fillStyle = colors.surface;
            ctx.beginPath();
            ctx.arc(n.x, n.y, r + 3, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = 'rgba(' + rgb + ', ' + (n.layer === 0 || n.layer === LAYERS.length - 1 ? 0.95 : 0.6) + ')';
            ctx.beginPath();
            ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
            ctx.fill();

            ctx.shadowBlur = 0;

            ctx.strokeStyle = 'rgba(' + rgb + ', 0.35)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.arc(n.x, n.y, r + 5, 0, Math.PI * 2);
            ctx.stroke();
        });

        const caps = ['Ingress', 'Router', 'Serving', 'Response'];
        ctx.fillStyle = colors.ink;
        ctx.font = '500 10px ' + LUMEN.theme.token('--font-mono', 'monospace').replace(/['"]/g, '');
        ctx.textAlign = 'center';
        LAYERS.forEach((layer, li) => {
            const x = nodes.find((n) => n.layer === li).x;
            ctx.fillText(caps[li].toUpperCase(), x, h - 4);
        });
    }

    function frame(now) {
        raf = requestAnimationFrame(frame);
        if (now - last < 33) return;
        last = now;

        if (Math.random() < 0.28) spawn();

        pulses.forEach((p) => {
            p.t += p.speed;
        });
        const next = [];
        pulses.forEach((p) => {
            if (p.t < 1) {
                next.push(p);
                return;
            }
            const onward = edges.filter((e) => e.a === p.edge.b);
            if (onward.length && Math.random() < 0.85) {
                next.push({edge: onward[Math.floor(Math.random() * onward.length)], t: 0, speed: p.speed});
            }
        });
        pulses = next;

        draw(true);
    }

    function start() {
        if (raf || reduced.matches || !visible) return;
        raf = requestAnimationFrame(frame);
    }

    function stop() {
        if (raf) {
            cancelAnimationFrame(raf);
            raf = null;
        }
    }

    function reset() {
        layout();
        colors = readColors();
        if (reduced.matches) {
            pulses = [];
            draw(false);
        } else draw(true);
    }

    reset();
    start();

    if ('IntersectionObserver' in window) {
        new IntersectionObserver((entries) => {
            visible = entries[0].isIntersecting;
            visible ? start() : stop();
        }, {threshold: 0.05}).observe(canvas);
    }

    document.addEventListener('visibilitychange', () => {
        document.hidden ? stop() : start();
    });

    if ('ResizeObserver' in window) {
        let first = true;
        new ResizeObserver(LUMEN.util.debounce(() => {
            if (first) {
                first = false;
                return;
            }
            reset();
        }, 120)).observe(canvas);
    }

    window.addEventListener('resize', LUMEN.util.debounce(reset, 180));
    document.addEventListener('lumen:themechange', reset);
    reduced.addEventListener('change', () => {
        stop();
        reset();
        start();
    });
};
