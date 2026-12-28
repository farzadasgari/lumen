window.pageCharts = function (charts) {
    charts.create('chart-product', ({colors, axes}) => ({
        type: 'bar',
        data: {
            labels: Array.from({length: 12}, (_, i) => 'W' + (i + 1)),
            datasets: [{
                data: [42, 38, 51, 47, 60, 55, 68, 64, 72, 81, 76, 88],
                backgroundColor: colors(1)[0], borderRadius: 4, borderSkipped: false
            }]
        },
        options: {scales: axes()}
    }));
};
