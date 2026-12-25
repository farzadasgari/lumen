window.pageCharts = function (charts) {
    charts.create('chart-pipeline', ({colors, axes}) => ({
        type: 'bar',
        data: {
            labels: ['Qualified', 'Discovery', 'Proposal', 'Negotiation', 'Closing'],
            datasets: [{
                label: 'Weighted value ($k)', data: [420, 310, 268, 180, 62],
                backgroundColor: colors(5), borderRadius: 5, borderSkipped: false
            }]
        },
        options: {
            indexAxis: 'y', scales: (() => {
                const a = axes({xGrid: true, yGrid: false});
                return a;
            })()
        }
    }));
};
