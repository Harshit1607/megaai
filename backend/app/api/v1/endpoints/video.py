from fastapi import APIRouter, File, UploadFile, Depends, Request
from fastapi.responses import StreamingResponse
from app.services.detector import detector_service
from app.services.drawing import drawing_service
from app.services.streaming import stream_manager
from app.core.database import get_db
from app.models.detection import Detection
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

router = APIRouter()

@router.post("/feed")
async def ingest_frame(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    """
    Ingests a raw frame, processes it, and updates the live stream buffer.
    """
    image_bytes = await file.read()
    
    # 1. Detect (Async if needed, but currently synchronous logic in service)
    # Note: Running in a thread pool would be better for high FPS
    roi, _ = detector_service.detect(image_bytes)
    
    processed_bytes = image_bytes
    if roi:
        # 2. Store ROI metadata
        new_detection = Detection(
            x=roi.x,
            y=roi.y,
            w=roi.w,
            h=roi.h
        )
        db.add(new_detection)
        await db.commit()
        
        # 3. Draw ROI (Constraint: Pillow only)
        processed_bytes = drawing_service.draw_roi(image_bytes, roi)
    
    # 4. Update Stream Manager
    await stream_manager.update_frame(processed_bytes)
    
    return {"status": "processed", "face_detected": roi is not None}

@router.get("/stream")
async def get_video_stream():
    """
    Serves the processed MJPEG video stream.
    """
    return StreamingResponse(
        stream_manager.get_frame_generator(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )
