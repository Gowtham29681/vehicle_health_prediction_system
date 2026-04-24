// -------------------------------
// 🔹 Global Chart Variable
// -------------------------------
let confidenceChart = null;

// -------------------------------
// 🔹 Initialize Chart
// -------------------------------
function initChart() {
    const ctx = document.getElementById("chartCanvas").getContext("2d");

    confidenceChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: [],
            datasets: [{
                label: "Confidence",
                data: [],
                borderWidth: 2,
                tension: 0.3,
                fill: false
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 1
                }
            }
        }
    });
}

// -------------------------------
// 🔹 Update Chart (Add New Data)
// -------------------------------
function updateChart(label, value) {
    if (!confidenceChart) return;

    confidenceChart.data.labels.push(label);
    confidenceChart.data.datasets[0].data.push(value);

    // Keep last 10 points only
    if (confidenceChart.data.labels.length > 10) {
        confidenceChart.data.labels.shift();
        confidenceChart.data.datasets[0].data.shift();
    }

    confidenceChart.update();
}

// -------------------------------
// 🔹 Load History Data into Chart
// -------------------------------
function loadChartFromHistory(historyData) {
    if (!confidenceChart) return;

    // Clear old data
    confidenceChart.data.labels = [];
    confidenceChart.data.datasets[0].data = [];

    historyData.forEach(item => {
        confidenceChart.data.labels.push(item.timestamp);
        confidenceChart.data.datasets[0].data.push(item.confidence);
    });

    confidenceChart.update();
}

// -------------------------------
// 🔹 Auto Initialize on Load
// -------------------------------
window.onload = function () {
    initChart();
};