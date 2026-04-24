// -------------------------------
// 🔹 API Base URL
// -------------------------------
const API_BASE = "http://localhost:5000";

// -------------------------------
// 🔹 Upload CSV & Predict
// -------------------------------
async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const statusMsg = document.getElementById("statusMessage");

    if (!fileInput.files.length) {
        statusMsg.innerText = "⚠️ Please select a CSV file";
        return;
    }

    const file = fileInput.files[0];

    let formData = new FormData();
    formData.append("file", file);

    statusMsg.innerText = "⏳ Processing...";

    try {
        const response = await fetch(`${API_BASE}/predict`, {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (result.status === "success") {
            const data = result.data;

            // 🔹 Update UI
            document.getElementById("prediction").innerText = data.prediction;
            document.getElementById("class").innerText = data.class;
            document.getElementById("confidence").innerText = data.confidence;

            statusMsg.innerText = "✅ Prediction successful";

            // 🔹 Update Gauge
            if (typeof updateGauge === "function") {
                updateGauge(data.confidence);
            }

            // 🔹 Update Chart
            if (typeof updateChart === "function") {
                updateChart(new Date().toLocaleTimeString(), data.confidence);
            }

        } else {
            statusMsg.innerText = "❌ Error: " + result.message;
        }

    } catch (error) {
        console.error(error);
        statusMsg.innerText = "❌ Server error";
    }
}

// -------------------------------
// 🔹 Load History
// -------------------------------
async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE}/history`);
        const result = await response.json();

        if (result.status === "success") {
            const data = result.data;

            const tableBody = document.querySelector("#historyTable tbody");
            tableBody.innerHTML = "";

            data.forEach(item => {
                const row = `
                    <tr>
                        <td>${item.id}</td>
                        <td>${item.prediction}</td>
                        <td>${item.class}</td>
                        <td>${item.confidence}</td>
                        <td>${item.timestamp}</td>
                    </tr>
                `;
                tableBody.innerHTML += row;
            });

            // 🔹 Load into Chart
            if (typeof loadChartFromHistory === "function") {
                loadChartFromHistory(data);
            }

        } else {
            alert("Failed to load history");
        }

    } catch (error) {
        console.error(error);
        alert("Error fetching history");
    }
}