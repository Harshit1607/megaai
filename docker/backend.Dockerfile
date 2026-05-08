FROM python:3.11

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
ENV PYTHONPATH /app

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Pre-download the MediaPipe face detection model
RUN python -c "
import urllib.request, os
url = 'https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite'
os.makedirs('/tmp', exist_ok=True)
urllib.request.urlretrieve(url, '/tmp/blaze_face_short_range.tflite')
print('Model pre-downloaded OK')
"

# Copy project files
COPY backend/app ./app
COPY migrations ./migrations
COPY alembic.ini .

# Create a startup script
RUN echo '#!/bin/bash\nalembic upgrade head\nuvicorn app.main:app --host 0.0.0.0 --port 8000 --reload' > /start.sh && \
    chmod +x /start.sh

CMD ["/start.sh"]
