window.pageCharts = function (charts) {
    const days = Array.from({length: 30}, (_, i) => 'Sep ' + (i + 1));
    const rnd = LUMEN.util.debounce ? null : null;
    const revenue = [6.2, 6.8, 6.4, 7.1, 7.6, 7.2, 8.0, 8.4, 8.1, 8.8, 9.2, 8.9, 9.6, 10.1, 9.8, 10.4, 10.9, 10.5, 11.2, 11.8, 11.4, 12.1, 12.6, 12.2, 12.9, 13.4, 13.0, 13.8, 14.2, 14.7];
    const sessions = [1.9, 2.1, 2.0, 2.2, 2.4, 2.3, 2.5, 2.6, 2.5, 2.7, 2.8, 2.7, 2.9, 3.0, 2.9, 3.1, 3.2, 3.0, 3.2, 3.3, 3.1, 3.3, 3.4, 3.2, 3.4, 3.5, 3.3, 3.5, 3.6, 3.7];

    charts.create('chart-revenue', ({colors, axes, areaFill}) => {
        const c = colors(2);
        return {
            type: 'line',
            data: {
                labels: days,
                datasets: [
                    {
                        label: 'Revenue ($k)', data: revenue, borderColor: c[0], borderWidth: 2,
                        tension: 0.35, pointRadius: 0, pointHoverRadius: 4, fill: true,
                        backgroundColor: (ctx) => areaFill(ctx.chart.ctx, ctx.chart.chartArea, c[0], 0.28)
                    },
                    {
                        label: 'Sessions (k)', data: sessions, borderColor: c[1], borderWidth: 2,
                        borderDash: [4, 4], tension: 0.35, pointRadius: 0, pointHoverRadius: 4,
                        fill: false, yAxisID: 'y1'
                    }
                ]
            },
            options: {
                interaction: {mode: 'index', intersect: false},
                scales: Object.assign(axes(), {
                    y1: {
                        position: 'right', beginAtZero: true, grid: {display: false},
                        border: {display: false}, ticks: {maxTicksLimit: 5, padding: 8}
                    }
                })
            }
        };
    });

    charts.create('chart-traffic', ({colors}) => ({
        type: 'doughnut',
        data: {
            labels: ['Organic', 'Direct', 'Referral', 'Social', 'Email'],
            datasets: [{data: [42, 24, 15, 12, 7], backgroundColor: colors(5), borderWidth: 0, hoverOffset: 6}]
        },
        options: {cutout: '64%', plugins: {legend: {display: true, position: 'bottom'}}}
    }));
};
