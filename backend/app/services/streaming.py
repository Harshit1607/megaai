import asyncio
from typing import Optional, AsyncGenerator

class StreamManager:
    def __init__(self):
        self._latest_frame: Optional[bytes] = None
        self._frame_ready = asyncio.Condition()

    async def update_frame(self, frame_bytes: bytes):
        """Updates the latest frame and notifies all waiting consumers."""
        async with self._frame_ready:
            self._latest_frame = frame_bytes
            self._frame_ready.notify_all()

    async def get_frame_generator(self) -> AsyncGenerator[bytes, None]:
        """Generator that yields MJPEG chunks whenever a new frame is ready."""
        while True:
            async with self._frame_ready:
                await self._frame_ready.wait()
                if self._latest_frame:
                    yield (
                        b'--frame\r\n'
                        b'Content-Type: image/jpeg\r\n\r\n' + self._latest_frame + b'\r\n'
                    )
            # Small sleep to prevent tight loop if multiple updates happen instantly
            await asyncio.sleep(0.01)

# Singleton instance
stream_manager = StreamManager()
