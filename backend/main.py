from backend.api.routes import router as api_router
from fastapi import FastAPI
from backend.models.network_event import NetworkEvent

app = FastAPI(
    title="NetSentinel AI",
    description="AI-Based Network Anomaly Detection System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NetSentinel AI",
        "project": "Network Anomaly Detection System",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "NetSentinel backend is working properly"
    }


@app.post("/events")
def receive_event(event: NetworkEvent):
    return {
        "message": "Network event received successfully",
        "event": event
    }
# Connect API routers
app.include_router(api_router, prefix="/api")