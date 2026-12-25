window.pageCharts = function (charts) {
    const days = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10'];
    charts.create('chart-burndown', ({colors, axes}) => {
        const c = colors(2);
        return {
            type: 'line',
            data: {
                labels: days, datasets: [
                    {
                        label: 'Remaining',
                        data: [180, 168, 159, 148, 132, 124, 110, 88, 64, 42],
                        borderColor: c[0],
                        borderWidth: 2.5,
                        tension: 0.3,
                        pointRadius: 3,
                        pointHoverRadius: 5,
                        fill: false
                    },
                    {
                        label: 'Ideal', data: [180, 160, 140, 120, 100, 80, 60, 40, 20, 0],
                        borderColor: c[1], borderWidth: 1.5, borderDash: [5, 5], tension: 0, pointRadius: 0, fill: false
                    }
                ]
            },
            options: {
                interaction: {mode: 'index', intersect: false}, scales: axes(),
                plugins: {legend: {display: true, position: 'bottom'}}
            }
        };
    });
};
