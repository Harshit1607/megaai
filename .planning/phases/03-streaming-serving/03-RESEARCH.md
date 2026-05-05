# Phase 3: Streaming & Serving - Research

## 1. MJPEG Streaming in FastAPI

### Implementation Pattern
```python
async def frame_generator():
    while True:
        frame = await get_latest_frame()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        await asyncio.sleep(0.03) # ~30 FPS

@router.get("/stream")
async def video_stream():
    return StreamingResponse(frame_generator(), media_type="multipart/x-mixed-replace; boundary=frame")
```

## 2. Ingestion Handling

### Raw Bytes Ingestion
- Using `UploadFile` is standard, but for high-frequency ingestion, reading the `request.body()` might be faster if the client sends raw binary data.
- **Constraint Check**: Ensure the ingestion endpoint calls the Phase 2 services (Detector + Drawing) sequentially.

## 3. Database Retrieval (ROI History)

### Async SQLAlchemy Pagination
```python
query = select(Detection).order_by(Detection.timestamp.desc()).limit(100)
result = await db.execute(query)
history = result.scalars().all()
```

## 4. Potential Pitfalls

- **Memory Leaks**: Ensure global frame buffers don't grow indefinitely.
- **CPU Bottleneck**: Running Mediapipe on every frame in the same process as the API might hit the GIL limit or CPU saturation. 
    - *Optimization*: If latency is high, consider moving the detector to a background thread using `run_in_executor`.
- **Client Disconnection**: The generator must handle `asyncio.CancelledError` gracefully when a client stops watching the stream.

---
*Phase: 03-streaming-serving*
*Research complete: 2026-05-06*
