window.pageCharts = function (charts) {
    const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'];
    const d1 = [12, 19, 15, 22, 26, 24, 31, 35, 38];
    const d2 = [8, 11, 14, 12, 17, 21, 19, 24, 27];

    charts.create('chart-line', ({colors, axes}) => ({
        type: 'line',
        data: {
            labels: months, datasets: [{
                data: d1, borderColor: colors(1)[0], borderWidth: 2,
                tension: 0.35, pointRadius: 0, pointHoverRadius: 4, fill: false
            }]
        },
        options: {scales: axes()}
    }));

    charts.create('chart-area', ({colors, axes, areaFill}) => {
        const c = colors(1)[0];
        return {
            type: 'line',
            data: {
                labels: months, datasets: [{
                    data: d1, borderColor: c, borderWidth: 2, tension: 0.35,
                    pointRadius: 0, fill: true,
                    backgroundColor: (ctx) => areaFill(ctx.chart.ctx, ctx.chart.chartArea, c, 0.3)
                }]
            },
            options: {scales: axes()}
        };
    });

    charts.create('chart-bar', ({colors, axes}) => ({
        type: 'bar',
        data: {
            labels: months, datasets: [{
                data: d1, backgroundColor: colors(1)[0],
                borderRadius: 4, borderSkipped: false
            }]
        },
        options: {scales: axes()}
    }));

    charts.create('chart-hbar', ({colors, axes}) => ({
        type: 'bar',
        data: {
            labels: ['Organic', 'Direct', 'Referral', 'Social', 'Email'],
            datasets: [{data: [42, 24, 15, 12, 7], backgroundColor: colors(5), borderRadius: 4, borderSkipped: false}]
        },
        options: {indexAxis: 'y', scales: axes({xGrid: true, yGrid: false})}
    }));

    charts.create('chart-pie', ({colors}) => ({
        type: 'pie',
        data: {
            labels: ['Desktop', 'Mobile', 'Tablet'],
            datasets: [{data: [68, 26, 6], backgroundColor: colors(3), borderWidth: 0}]
        },
        options: {plugins: {legend: {display: true, position: 'bottom'}}}
    }));

    charts.create('chart-doughnut', ({colors}) => ({
        type: 'doughnut',
        data: {
            labels: ['Paid', 'Pending', 'Refunded'],
            datasets: [{data: [72, 21, 7], backgroundColor: colors(3), borderWidth: 0}]
        },
        options: {cutout: '64%', plugins: {legend: {display: true, position: 'bottom'}}}
    }));

    charts.create('chart-radar', ({colors, hexToRgba}) => {
        const c = colors(2);
        return {
            type: 'radar',
            data: {
                labels: ['Speed', 'Reliability', 'Cost', 'Support', 'Features', 'Security'],
                datasets: [
                    {
                        label: 'Us', data: [88, 94, 62, 80, 86, 92], borderColor: c[0],
                        backgroundColor: hexToRgba(c[0], 0.18), borderWidth: 2, pointRadius: 3
                    },
                    {
                        label: 'Industry', data: [70, 74, 78, 62, 68, 71], borderColor: c[1],
                        backgroundColor: hexToRgba(c[1], 0.12), borderWidth: 2, pointRadius: 3
                    }
                ]
            },
            options: {
                plugins: {legend: {display: true, position: 'bottom'}},
                scales: {
                    r: {
                        grid: {color: LUMEN.theme.token('--chart-grid')},
                        angleLines: {color: LUMEN.theme.token('--chart-grid')},
                        pointLabels: {color: LUMEN.theme.token('--chart-ink')},
                        ticks: {display: false}
                    }
                }
            }
        };
    });

    charts.create('chart-polar', ({colors}) => ({
        type: 'polarArea',
        data: {
            labels: ['People', 'Infra', 'Marketing', 'Facilities', 'Other'],
            datasets: [{data: [164, 89, 42, 22, 18], backgroundColor: colors(5), borderWidth: 0}]
        },
        options: {
            plugins: {legend: {display: true, position: 'bottom'}},
            scales: {r: {ticks: {display: false}, grid: {color: LUMEN.theme.token('--chart-grid')}}}
        }
    }));

    charts.create('chart-scatter', ({colors, axes}) => ({
        type: 'scatter',
        data: {
            datasets: [{
                label: 'Sessions vs revenue',
                data: Array.from({length: 40}, (_, i) => ({
                    x: 10 + i * 2 + (i % 5) * 3,
                    y: 14 + i * 1.7 + ((i * 37) % 19) - 9
                })),
                backgroundColor: colors(1)[0], pointRadius: 4
            }]
        },
        options: {scales: axes({xGrid: true})}
    }));

    charts.create('chart-bubble', ({colors, hexToRgba}) => {
        const c = colors(3);
        return {
            type: 'bubble',
            data: {
                datasets: [
                    {
                        label: 'EU', data: [{x: 20, y: 30, r: 14}, {x: 34, y: 46, r: 20}],
                        backgroundColor: hexToRgba(c[0], 0.6)
                    },
                    {
                        label: 'US', data: [{x: 48, y: 22, r: 24}, {x: 62, y: 54, r: 12}],
                        backgroundColor: hexToRgba(c[1], 0.6)
                    },
                    {
                        label: 'APAC', data: [{x: 70, y: 38, r: 18}, {x: 82, y: 62, r: 9}],
                        backgroundColor: hexToRgba(c[2], 0.6)
                    }
                ]
            },
            options: {plugins: {legend: {display: true, position: 'bottom'}}}
        };
    });

    charts.create('chart-mixed', ({colors, axes}) => {
        const c = colors(2);
        return {
            type: 'bar',
            data: {
                labels: months, datasets: [
                    {
                        type: 'bar',
                        label: 'Orders',
                        data: d1,
                        backgroundColor: c[0],
                        borderRadius: 4,
                        borderSkipped: false
                    },
                    {
                        type: 'line', label: 'Revenue', data: d2, borderColor: c[1], borderWidth: 2,
                        tension: 0.35, pointRadius: 0, fill: false
                    }
                ]
            },
            options: {scales: axes(), plugins: {legend: {display: true, position: 'bottom'}}}
        };
    });
};
