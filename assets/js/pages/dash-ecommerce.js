window.pageCharts = function (charts) {
    const days = Array.from({length: 14}, (_, i) => (i + 18) + ' Aug');
    charts.create('chart-sales', ({colors, axes}) => {
        const c = colors(3);
        const mk = (label, data, color) => ({
            label,
            data,
            backgroundColor: color,
            borderRadius: 4,
            borderSkipped: false
        });
        return {
            type: 'bar',
            data: {
                labels: days, datasets: [
                    mk('Storefront', [3.1, 3.4, 3.2, 3.8, 4.1, 3.9, 4.4, 4.2, 4.7, 4.9, 4.6, 5.2, 5.4, 5.8], c[0]),
                    mk('Marketplace', [1.8, 1.9, 2.1, 2.0, 2.2, 2.4, 2.3, 2.6, 2.5, 2.8, 2.7, 3.0, 3.1, 3.3], c[1]),
                    mk('Wholesale', [0.9, 1.0, 0.8, 1.1, 1.2, 1.0, 1.3, 1.2, 1.4, 1.3, 1.5, 1.4, 1.6, 1.7], c[2])
                ]
            },
            options: {
                scales: (() => {
                    const a = axes();
                    a.x.stacked = true;
                    a.y.stacked = true;
                    return a;
                })(),
                plugins: {legend: {display: true, position: 'bottom'}}
            }
        };
    });
};
