# Phase 4: Frontend Dashboard - Research

## 1. Glassmorphism CSS Techniques

### Core Pattern
```css
.glass-panel {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
}
```
- **Dark Mode**: Works best with dark, deep blue or charcoal backgrounds.

## 2. MJPEG Rendering in React

### Implementation
```jsx
<img 
  src="http://localhost:8000/api/v1/video/stream" 
  alt="Live Feed" 
  className="video-player"
/>
```
- Browsers natively support `multipart/x-mixed-replace`. No complex decoding logic required in JS.

## 3. Data Fetching (Polling)

### Pattern
- Use `useEffect` with `setInterval` to fetch ROI history.
- Ensure the interval is cleared on unmount.

## 4. Typography & Icons

- **Font**: Inter (Sans-serif) is recommended for modern dashboards.
- **Icons**: Lucide-React for clean, lightweight icons.

## 5. Potential Pitfalls

- **CORS**: Ensure the Backend allows requests from the Frontend origin (mapped in Phase 1).
- **Stream Stalling**: If the backend stops sending frames, the image might stay frozen. Implement a "Connection Check" that pings the health endpoint.
- **Performance**: High-frequency polling for ROI data can be chatty. Limit to 1Hz or 0.5Hz for the history list.

---
*Phase: 04-frontend-dashboard*
*Research complete: 2026-05-06*
