
/* =====================================================
   NetSentinel AI - API CONNECTION MANAGER
===================================================== */

const API_BASE_URL = "http://127.0.0.1:8000/api";


/* =====================================================
   COMMON REQUEST FUNCTION
===================================================== */

async function apiRequest(endpoint, options = {}) {

    const url = `${API_BASE_URL}${endpoint}`;

    try {

        const response = await fetch(url, options);

        let data;

        try {
            data = await response.json();
        } catch {
            data = {};
        }

        if (!response.ok) {

            throw new Error(
                data.detail || `Request failed (${response.status})`
            );

        }

        return data;

    } catch (error) {

        console.error("API Error:", error);

        throw error;

    }

}


/* =====================================================
   HEALTH CHECK
===================================================== */

async function getAPIHealth() {

    return apiRequest("/health");

}


/* =====================================================
   DATASET APIs
===================================================== */

async function uploadDataset(file) {

    const formData = new FormData();

    formData.append("file", file);

    return apiRequest("/datasets/upload", {
        method: "POST",
        body: formData
    });

}


async function getDatasets() {

    return apiRequest("/datasets/list");

}


async function analyzeDataset(datasetId) {

    return apiRequest(
        `/datasets/${encodeURIComponent(datasetId)}/analyze`,
        {
            method: "POST"
        }
    );

}


async function getDatasetInfo(datasetId) {

    return apiRequest(
        `/datasets/${encodeURIComponent(datasetId)}`
    );

}


async function deleteDataset(datasetId) {

    return apiRequest(
        `/datasets/${encodeURIComponent(datasetId)}`,
        {
            method: "DELETE"
        }
    );

}


/* =====================================================
   DETECTION APIs
===================================================== */

async function analyzeEvent(eventData) {

    return apiRequest("/detection/analyze-event", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            event: eventData
        })
    });

}


async function analyzeBatch(events) {

    return apiRequest("/detection/analyze-batch", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            events: events
        })
    });

}


async function analyzeUploadedDataset(datasetId) {

    return apiRequest("/detection/analyze-dataset", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            dataset_id: datasetId
        })
    });

}


async function getDetectionHistory(limit = 100) {

    return apiRequest(
        `/detection/history?limit=${limit}`
    );

}


/* =====================================================
   ALERT APIs
===================================================== */

async function getAlerts() {

    return apiRequest("/alerts");

}


/* =====================================================
   REPORT APIs
===================================================== */

async function getReports() {

    return apiRequest("/reports");

}
// ============================================================
// NETSENTINEL AI - BACKEND API CONNECTIONS
// ============================================================


// ---------------- HEALTH ----------------

async function getAPIHealth() {
    return apiRequest("/health");
}


// ---------------- DATASETS ----------------

async function getDatasets() {
    return apiRequest("/datasets/list");
}

async function uploadDataset(file) {
    const formData = new FormData();

    formData.append("file", file);

    return apiRequest("/datasets/upload", {
        method: "POST",
        body: formData
    });
}

async function analyzeDataset(datasetId) {
    return apiRequest(`/datasets/${datasetId}/analyze`, {
        method: "POST"
    });
}

async function getDatasetInfo(datasetId) {
    return apiRequest(`/datasets/${datasetId}`);
}

async function deleteDataset(datasetId) {
    return apiRequest(`/datasets/${datasetId}`, {
        method: "DELETE"
    });
}


// ---------------- ALERTS ----------------

async function getAlerts() {
    return apiRequest("/alerts/");
}

async function getAlertSummary() {
    return apiRequest("/alerts/summary");
}

async function updateAlertStatus(alertId, status) {
    return apiRequest(`/alerts/${alertId}/status`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ status: status })
    });
}


// ---------------- REPORTS ----------------

async function getReportSummary() {
    return apiRequest("/reports/summary");
}


// ---------------- DETECTION HISTORY ----------------

async function getDetectionHistory(limit = 100) {
    return apiRequest(`/detection/history?limit=${limit}`);
}
// ==========================================
// NETSENTINEL AI - DASHBOARD API
// ==========================================

async function getDashboardSummary() {
    return apiRequest("/reports/summary");
}

async function getAlerts() {
    return apiRequest("/alerts/");
}

async function getAlertSummary() {
    return apiRequest("/alerts/summary");
}

async function getDatasets() {
    return apiRequest("/datasets/list");
}

async function getDetectionHistory(limit = 100) {
    return apiRequest(`/detection/history?limit=${limit}`);
}