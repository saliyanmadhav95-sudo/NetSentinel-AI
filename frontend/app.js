
const API_BASE = "http://127.0.0.1:8000/api";


// ========================================================
// NAVIGATION
// ========================================================

const navItems = document.querySelectorAll(".nav-item[data-page]");
const pages = document.querySelectorAll(".page");

function navigateTo(pageId) {

    pages.forEach(page => {
        page.classList.remove("active");
    });

    const targetPage = document.getElementById(pageId);

    if (targetPage) {
        targetPage.classList.add("active");
    }

    navItems.forEach(item => {
        item.classList.remove("active");

        if (item.dataset.page === pageId) {
            item.classList.add("active");
        }
    });

    const pageName = pageId
        .replace(/([A-Z])/g, " $1")
        .replace(/^./, char => char.toUpperCase());

    document.getElementById("currentPageName").textContent = pageName;
}

navItems.forEach(item => {

    item.addEventListener("click", function (event) {

        event.preventDefault();

        navigateTo(this.dataset.page);

    });

});

document.querySelectorAll("[data-page-link]").forEach(button => {

    button.addEventListener("click", () => {

        navigateTo(button.dataset.pageLink);

    });

});


// ========================================================
// API CONNECTION STATUS
// ========================================================

 async function checkAPIConnection() {
    const connectionText =
        document.getElementById("connectionText");

    try {
        const data = await getAPIHealth();

        if (data && data.status) {
            connectionText.textContent = "API Connected";
            return true;
        }

        connectionText.textContent = "API Connected";
        return true;

    } catch (error) {
        connectionText.textContent = "API Offline";
        console.error("Backend connection failed:", error);
        return false;
    }
}
// ========================================================
// MODAL
// ========================================================

const modal = document.getElementById("analysisModal");

document.getElementById("analyzeBtn").addEventListener(
    "click",
    () => {

        modal.classList.add("open");

        document.getElementById("analysisResult")
            .classList.remove("visible");

    }
);

document.getElementById("closeModal").addEventListener(
    "click",
    () => modal.classList.remove("open")
);

document.getElementById("cancelModal").addEventListener(
    "click",
    () => modal.classList.remove("open")
);

modal.addEventListener("click", event => {

    if (event.target === modal) {
        modal.classList.remove("open");
    }

});


// ========================================================
// EVENT ANALYSIS
// ========================================================

document.getElementById("analysisForm").addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        const input = document.getElementById("eventInput");

        const resultBox =
            document.getElementById("analysisResult");

        const submitButton =
            this.querySelector('button[type="submit"]');

        let eventData;

        try {

            eventData = JSON.parse(input.value);

        } catch (error) {

            resultBox.innerHTML = `
                <strong class="result-high">Invalid JSON</strong>
                <br>
                Please enter a valid JSON network event.
            `;

            resultBox.classList.add("visible");

            return;

        }

        submitButton.disabled = true;

        submitButton.textContent = "Analyzing...";

        resultBox.innerHTML = `
            <span>Submitting event to detection engine...</span>
        `;

        resultBox.classList.add("visible");

        try {

            const response = await fetch(
                `${API_BASE}/detection/analyze-event`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        event: eventData
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {

                throw new Error(
                    data.detail || "Analysis request failed"
                );

            }

            displayAnalysisResult(data);

        } catch (error) {

            resultBox.innerHTML = `
                <strong class="result-high">
                    Analysis unavailable
                </strong>
                <br>
                ${escapeHTML(error.message)}
                <br><br>
                Make sure your FastAPI backend is running.
            `;

            resultBox.classList.add("visible");

        } finally {

            submitButton.disabled = false;

            submitButton.innerHTML = "Analyze Event →";

        }

    }
);


// ========================================================
// DISPLAY ANALYSIS RESULT
// ========================================================

function displayAnalysisResult(data) {

    const resultBox =
        document.getElementById("analysisResult");

    const score =
        data.risk_score ??
        data.risk_assessment?.risk_score ??
        data.risk_assessment?.score ??
        0;

    const risk =
        String(
            data.risk_level ??
            data.risk_assessment?.risk_level ??
            data.risk_assessment?.level ??
            "UNKNOWN"
        ).toUpperCase();

    const anomaly =
        data.is_anomaly ??
        data.anomaly_detected ??
        false;

    const indicators =
        data.indicators ??
        data.explanation?.indicators ??
        data.explanation?.reasons ??
        [];

    let riskClass = "result-normal";

    if (risk === "HIGH" || risk === "CRITICAL") {
        riskClass = "result-high";
    }

    else if (risk === "MEDIUM") {
        riskClass = "result-medium";
    }

    else if (risk === "LOW") {
        riskClass = "result-low";
    }

    const indicatorHTML = Array.isArray(indicators)
        ? indicators.map(item =>
            `<li>${escapeHTML(String(item))}</li>`
        ).join("")
        : "";

    resultBox.innerHTML = `
        <strong class="${riskClass}">
            Analysis Complete — ${escapeHTML(risk)}
        </strong>

        <br>

        Anomaly indicator:
        <strong>${anomaly ? "Detected" : "Not detected"}</strong>

        <br>

        Risk score:
        <strong>${escapeHTML(String(score))}</strong>

        <br><br>

        <strong>Indicators</strong>

        <ul style="margin: 8px 0 0 18px">
            ${indicatorHTML || "<li>No explanation provided</li>"}
        </ul>
    `;

    resultBox.classList.add("visible");

}


// ========================================================
// SAFE HTML
// ========================================================

function escapeHTML(value) {

    return value
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");

}


// ========================================================
// ACTIVITY CHART
// ========================================================

const canvas = document.getElementById("activityChart");

const ctx = canvas.getContext("2d");

const chartData = {
    labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],

    events: [720, 850, 680, 1050, 920, 760, 1150],

    anomalies: [24, 38, 19, 56, 42, 28, 61]
};


function drawChart() {

    const rect = canvas.getBoundingClientRect();

    const dpr = window.devicePixelRatio || 1;

    canvas.width = rect.width * dpr;

    canvas.height = rect.height * dpr;

    ctx.scale(dpr, dpr);

    const width = rect.width;

    const height = rect.height;

    ctx.clearRect(0, 0, width, height);

    const padding = {
        top: 12,
        right: 12,
        bottom: 28,
        left: 35
    };

    const chartWidth =
        width - padding.left - padding.right;

    const chartHeight =
        height - padding.top - padding.bottom;

    const maxValue = 1200;

    // GRID

    ctx.strokeStyle = "#203143";

    ctx.lineWidth = 1;

    for (let i = 0; i <= 4; i++) {

        const y =
            padding.top +
            (chartHeight / 4) * i;

        ctx.beginPath();

        ctx.moveTo(padding.left, y);

        ctx.lineTo(width - padding.right, y);

        ctx.stroke();

        ctx.fillStyle = "#60758a";

        ctx.font = "9px DM Sans";

        ctx.textAlign = "right";

        ctx.fillText(
            String(1200 - i * 300),
            padding.left - 8,
            y + 3
        );

    }

    const xPosition = index =>
        padding.left +
        (chartWidth / (chartData.labels.length - 1)) *
        index;

    const yPosition = value =>
        padding.top +
        chartHeight -
        (value / maxValue) * chartHeight;

    // LABELS

    chartData.labels.forEach((label, index) => {

        ctx.fillStyle = "#71869a";

        ctx.font = "9px DM Sans";

        ctx.textAlign = "center";

        ctx.fillText(
            label,
            xPosition(index),
            height - 7
        );

    });


    // EVENTS LINE

    ctx.beginPath();

    chartData.events.forEach((value, index) => {

        const x = xPosition(index);

        const y = yPosition(value);

        if (index === 0) {
            ctx.moveTo(x, y);
        } else {
            ctx.lineTo(x, y);
        }

    });

    ctx.strokeStyle = "#50e3c2";

    ctx.lineWidth = 2.5;

    ctx.stroke();


    // EVENTS AREA

    ctx.lineTo(
        xPosition(chartData.events.length - 1),
        padding.top + chartHeight
    );

    ctx.lineTo(
        xPosition(0),
        padding.top + chartHeight
    );

    ctx.closePath();

    const gradient =
        ctx.createLinearGradient(0, padding.top, 0, height);

    gradient.addColorStop(0, "rgba(80,227,194,0.15)");

    gradient.addColorStop(1, "rgba(80,227,194,0.00)");

    ctx.fillStyle = gradient;

    ctx.fill();


    // ANOMALIES LINE

    ctx.beginPath();

    chartData.anomalies.forEach((value, index) => {

        const scaledValue = value * 15;

        const x = xPosition(index);

        const y = yPosition(scaledValue);

        if (index === 0) {
            ctx.moveTo(x, y);
        } else {
            ctx.lineTo(x, y);
        }

    });

    ctx.strokeStyle = "#ff6b7c";

    ctx.lineWidth = 2;

    ctx.stroke();


    // POINTS

    chartData.events.forEach((value, index) => {

        ctx.beginPath();

        ctx.arc(
            xPosition(index),
            yPosition(value),
            3,
            0,
            Math.PI * 2
        );

        ctx.fillStyle = "#50e3c2";

        ctx.fill();

    });

}


// ========================================================
// REFRESH
// ========================================================

document.getElementById("refreshBtn").addEventListener(
    "click",
    async () => {

        await checkAPIConnection();

        drawChart();

        document.getElementById("lastUpdated").textContent =
            "Updated " + new Date().toLocaleTimeString();

    }
);


// ========================================================
// EXPORT DASHBOARD
// ========================================================

document.getElementById("exportBtn").addEventListener(
    "click",
    () => {

        const dashboardData = {

            project: "NetSentinel AI",

            exported_at: new Date().toISOString(),

            dashboard_metrics: {

                events_analyzed:
                    document.getElementById("eventsMetric")
                    .textContent,

                anomalies_detected:
                    document.getElementById("anomalyMetric")
                    .textContent,

                high_risk_signals:
                    document.getElementById("highRiskMetric")
                    .textContent,

                model_confidence:
                    document.getElementById("confidenceMetric")
                    .textContent

            }

        };

        const blob = new Blob(
            [JSON.stringify(dashboardData, null, 2)],
            { type: "application/json" }
        );

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;

        link.download = "netsentinel-dashboard-report.json";

        link.click();

        URL.revokeObjectURL(url);

    }
);


// ========================================================
// INITIALIZE
// ========================================================

window.addEventListener("load", async () => {

    drawChart();

    await checkAPIConnection();

    document.getElementById("lastUpdated").textContent =
        "Initialized " + new Date().toLocaleTimeString();

});


window.addEventListener("resize", drawChart);
// ==========================================
// BACKEND DASHBOARD CONNECTION
// ==========================================

async function loadBackendDashboardData() {

    console.log("Loading dashboard data from backend...");

    try {

        const dashboardData = await getDashboardSummary();

        console.log("Dashboard data received:", dashboardData);

        // Store backend data for dashboard usage
        window.backendDashboardData = dashboardData;

        // Update API connection indicator
        const connectionText = document.getElementById("connectionText");

        if (connectionText) {
            connectionText.textContent = "API Connected";
        }

        return dashboardData;

    } catch (error) {

        console.error("Failed to load dashboard data:", error);

        const connectionText = document.getElementById("connectionText");

        if (connectionText) {
            connectionText.textContent = "API Disconnected";
        }

        return null;

    }

}


// ==========================================
// INITIALIZE BACKEND CONNECTION
// ==========================================

loadBackendDashboardData();
