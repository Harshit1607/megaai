# VisionTrack Face API

VisionTrack is a high-performance, containerized face tracking system designed for real-time ROI (Region of Interest) extraction. Built with a strict **"No OpenCV"** constraint, it leverages **Mediapipe** for detection and **Pillow** for image manipulation.

![VisionTrack Architecture](visiontrack_final_architecture_1778009092344.png)

## 🚀 Key Features

- **Real-time Face Tracking**: Automated ROI calculation (axis-aligned minimal bounding box).
- **MJPEG Streaming**: Native browser-supported video feed with processed overlays.
- **Glassmorphism Dashboard**: Premium React-based UI with real-time detection logs.
- **Async Backend**: FastAPI powered processing pipeline with PostgreSQL persistence.
- **OpenCV-Free**: 100% compliant with the constraint of avoiding OpenCV for detection and drawing.

## 🛠️ Tech Stack

- **Core**: Python 3.12, FastAPI
- **Detection**: Mediapipe (BlazeFace)
- **Image Processing**: Pillow (PIL), NumPy
- **Frontend**: React, Vite, Vanilla CSS (Glassmorphism)
- **Database**: PostgreSQL 16, SQLAlchemy (Async)
- **Orchestration**: Docker Compose

## 📦 Getting Started

### Prerequisites
- Docker & Docker Compose
- A sample image or video feed source

### Quick Start
1. **Clone the repository**:
   ```bash
   git clone <repo-url>
   cd megaai
   ```

2. **Start the services**:
   ```bash
   docker-compose up --build
   ```

3. **Access the Dashboard**:
   Open `http://localhost:5173` in your browser.

4. **Simulate a Feed**:
   Run the provided scratch script to test the pipeline:
   ```bash
   python scratch/simulate_feed.py path/to/your/image.jpg
   ```

## 🔌 API Endpoints

- `POST /api/v1/video/feed`: Ingest raw image frames.
- `GET /api/v1/video/stream`: View the live MJPEG processed feed.
- `GET /api/v1/roi/history`: Retrieve tracking metadata logs.
- `GET /health`: Service health check.

## ⚖️ Technical Constraints
This project was built to demonstrate complex image processing without the use of the `opencv-python` library. All coordinate mapping, ROI calculation, and rectangle drawing are performed using **Pillow**'s `ImageDraw` and **NumPy**.

---
*Created by Antigravity AI*
