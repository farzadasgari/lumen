window.pageCharts = function (charts) {
    const months = ['Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'];
    charts.create('chart-cashflow', ({colors, axes, areaFill}) => {
        const c = colors(2);
        return {
            type: 'line',
            data: {
                labels: months, datasets: [
                    {
                        label: 'Income', data: [312, 328, 341, 356, 362, 388, 401, 418, 436, 451, 468, 482],
                        borderColor: c[0], borderWidth: 2, tension: 0.35, pointRadius: 0, pointHoverRadius: 4,
                        fill: true, backgroundColor: (ctx) => areaFill(ctx.chart.ctx, ctx.chart.chartArea, c[0], 0.26)
                    },
                    {
                        label: 'Expenses',
                        data: [246, 252, 261, 268, 272, 281, 289, 296, 302, 308, 314, 318],
                        borderColor: c[1],
                        borderWidth: 2,
                        tension: 0.35,
                        pointRadius: 0,
                        pointHoverRadius: 4,
                        fill: false
                    }
                ]
            },
            options: {
                interaction: {mode: 'index', intersect: false},
                scales: axes(), plugins: {legend: {display: true, position: 'bottom'}}
            }
        };
    });

    charts.create('chart-expenses', ({colors}) => ({
        type: 'polarArea',
        data: {
            labels: ['People', 'Infrastructure', 'Marketing', 'Facilities', 'Other'],
            datasets: [{data: [164, 89, 42, 22, 18], backgroundColor: colors(5), borderWidth: 0}]
        },
        options: {
            plugins: {legend: {display: true, position: 'bottom'}},
            scales: {r: {ticks: {display: false}, grid: {color: LUMEN.theme.token('--chart-grid')}}}
        }
    }));
};
