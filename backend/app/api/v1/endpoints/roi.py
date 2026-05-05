from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.detection import Detection
from typing import List

router = APIRouter()

@router.get("/history")
async def get_roi_history(
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """
    Retrieves the recent detection history from the database.
    """
    query = select(Detection).order_by(Detection.timestamp.desc()).limit(limit)
    result = await db.execute(query)
    detections = result.scalars().all()
    
    return [
        {
            "id": d.id,
            "x": d.x,
            "y": d.y,
            "w": d.w,
            "h": d.h,
            "timestamp": d.timestamp.isoformat()
        }
        for d in detections
    ]
