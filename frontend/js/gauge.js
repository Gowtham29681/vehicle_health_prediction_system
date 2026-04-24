// -------------------------------
// 🔹 Draw Gauge Function
// -------------------------------
function drawGauge(percentage) {
    const canvas = document.getElementById("gaugeCanvas");
    if (!canvas) return;

    const ctx = canvas.getContext("2d");

    const width = canvas.width;
    const height = canvas.height;

    const centerX = width / 2;
    const centerY = height;
    const radius = Math.min(width, height) / 1.5;

    // Clear canvas
    ctx.clearRect(0, 0, width, height);

    // -------------------------------
    // 🔹 Background Arc
    // -------------------------------
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, Math.PI, 0);
    ctx.lineWidth = 20;
    ctx.strokeStyle = "#e5e7eb";
    ctx.stroke();

    // -------------------------------
    // 🔹 Determine Color
    // -------------------------------
    let color = "#22c55e"; // green

    if (percentage < 50) {
        color = "#ef4444"; // red
    } else if (percentage < 75) {
        color = "#f59e0b"; // yellow
    }

    // -------------------------------
    // 🔹 Foreground Arc
    // -------------------------------
    const endAngle = Math.PI + (percentage / 100) * Math.PI;

    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, Math.PI, endAngle);
    ctx.lineWidth = 20;
    ctx.strokeStyle = color;
    ctx.stroke();

    // -------------------------------
    // 🔹 Text (Percentage)
    // -------------------------------
    ctx.font = "20px Arial";
    ctx.fillStyle = "#111827";
    ctx.textAlign = "center";
    ctx.fillText(percentage + "%", centerX, centerY - 20);

    // -------------------------------
    // 🔹 Status Text
    // -------------------------------
    let status = "Healthy";

    if (percentage < 50) {
        status = "Breakdown";
    } else if (percentage < 75) {
        status = "Warning";
    }

    ctx.font = "16px Arial";
    ctx.fillText(status, centerX, centerY + 10);
}


// -------------------------------
// 🔹 Convert Confidence → Percentage
// -------------------------------
function updateGauge(confidence) {
    // confidence (0–1) → percentage (0–100)
    const percentage = Math.round(confidence * 100);
    drawGauge(percentage);
}