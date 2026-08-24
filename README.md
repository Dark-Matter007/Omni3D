# Omni3D AI

## Universal Image/Video-to-3D Reconstruction Platform

Omni3D is an AI-powered 3D reconstruction platform designed to transform images and, progressively, videos into usable 3D assets.

The platform combines an AI reconstruction pipeline, FastAPI backend services, a React frontend, and an interactive Three.js-based 3D viewer.

The current implementation uses **Tripo H3.1** as the primary cloud reconstruction model.

---

## 🚀 Current Status

**Project Status:** Active Development

**Current Major Checkpoint:**

`Major checkpoint - Tripo H3.1 reconstruction and 3D viewer`

Git commit:

`7f5cb61`

### Current working pipeline

```text
User Image
    ↓
React Frontend
    ↓
FastAPI Backend
    ↓
Project Creation
    ↓
Image Upload
    ↓
Tripo H3.1
    ↓
3D GLB Generation
    ↓
Preview Generation
    ↓
FastAPI Asset Endpoints
    ↓
React Three Fiber / Three.js
    ↓
Interactive 3D Viewer
