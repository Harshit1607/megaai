from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.endpoints.detect import router as detect_router
from app.api.v1.endpoints.video import router as video_router
from app.api.v1.endpoints.roi import router as roi_router

app = FastAPI(
    title="VisionTrack Face API",
    description="Containerized face tracking API using Mediapipe and Pillow",
    version="1.0.0",
)

# Set all CORS enabled origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(detect_router, prefix="/api/v1/detect", tags=["detection"])
app.include_router(video_router, prefix="/api/v1/video", tags=["video"])
app.include_router(roi_router, prefix="/api/v1/roi", tags=["roi"])

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "visiontrack-backend"}

@app.get("/")
async def root():
    return {"message": "Welcome to VisionTrack Face API"}
