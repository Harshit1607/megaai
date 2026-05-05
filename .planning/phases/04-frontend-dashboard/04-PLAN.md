# Phase 4: Frontend Dashboard - Plan

Design and implement a premium, glassmorphism-styled dashboard to display the live tracking feed and ROI data history.

## 1. Design System & Layout

- [ ] **Task 1.1: Setup Design System**
    - Create `frontend/src/index.css` with core tokens (colors, blur values, typography).
    - Import Google Fonts (Inter).
- [ ] **Task 1.2: Implement Main Layout**
    - Create a responsive grid: Video Player (Main) + Stats/History Sidebar.

## 2. Components & Logic

- [ ] **Task 2.1: Video Player Component**
    - Implement a styled container for the MJPEG stream.
    - Add overlay elements (Live badge, frame counter placeholder).
- [ ] **Task 2.2: ROI History Sidebar**
    - Implement a scrollable list of recent detections.
    - Add a "Auto-scroll" feature to keep the latest detection visible.
- [ ] **Task 2.3: Data Integration Logic**
    - Use `fetch` to retrieve `/roi/history`.
    - Implement polling (1Hz) to update the sidebar.

## 3. Polish & Aesthetics

- [ ] **Task 3.1: Apply Glassmorphism**
    - Style all panels with backdrop blurs and semi-transparent borders.
- [ ] **Task 3.2: Animations**
    - Add subtle entrance animations for history list items.
    - Implement smooth transitions for the UI layout.

## 4. Verification

- [ ] **Task 4.1: Visual Audit**
    - Verify responsiveness on desktop and tablet.
- [ ] **Task 4.2: End-to-End Test**
    - Start Backend + Simulator + Frontend.
    - Verify the live feed shows the red ROI box and the sidebar updates in real-time.

---
*Phase: 04-frontend-dashboard*
*Plan created: 2026-05-06*
