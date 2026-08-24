from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.ai_runtime.device import device_manager

from backend.api.projects import router as projects_router
from backend.api.reconstruction import router as reconstruction_router


app = FastAPI(
    title="Omni3D AI",
    description="Universal Image/Video to Functional 3D Reconstruction Platform",
    version="0.1.0"
)


# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# API ROUTERS
# ---------------------------------------------------------

app.include_router(projects_router)
app.include_router(reconstruction_router)


# ---------------------------------------------------------
# ROOT
# ---------------------------------------------------------

@app.get("/")
def root():
    return {
        "project": "Omni3D AI",
        "status": "online",
        "version": "0.1.0"
    }


# ---------------------------------------------------------
# DEVICE
# ---------------------------------------------------------

@app.get("/system/device")
def system_device():
    return device_manager.info()


# ---------------------------------------------------------
# HEALTH
# ---------------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }