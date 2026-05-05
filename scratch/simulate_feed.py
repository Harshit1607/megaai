import requests
import time
import os
import sys

def simulate_feed(image_path, url, fps=10):
    if not os.path.exists(image_path):
        print(f"Error: {image_path} not found.")
        return

    print(f"Starting simulation. Target: {url} at {fps} FPS.")
    
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    interval = 1.0 / fps
    
    try:
        while True:
            start_time = time.time()
            
            # Use a slightly different filename/content to simulate motion if desired
            # For now, just send the same bytes
            files = {'file': ('frame.jpg', image_bytes, 'image/jpeg')}
            try:
                response = requests.post(url, files=files, timeout=1.0)
                if response.status_code == 200:
                    status = response.json()
                    face_log = "FACE" if status.get("face_detected") else "none"
                    print(f"Sent frame. Result: {face_log}")
                else:
                    print(f"Failed to send frame: {response.status_code}")
            except Exception as e:
                print(f"Connection error: {e}")

            elapsed = time.time() - start_time
            sleep_time = max(0, interval - elapsed)
            time.sleep(sleep_time)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scratch/simulate_feed.py <image_path> [api_url]")
        sys.exit(1)
        
    img_path = sys.argv[1]
    api_url = sys.argv[2] if len(sys.argv) > 2 else "http://localhost:8000/api/v1/video/feed"
    
    simulate_feed(img_path, api_url)
