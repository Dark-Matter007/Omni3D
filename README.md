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

✨ Features
Implemented
AI 3D Reconstruction
Image-to-3D reconstruction
Tripo H3.1 integration
Cloud reconstruction architecture
GLB output generation
Reconstruction quality configuration
Texture generation option
Generated preview image
Reconstruction result metadata
Backend
FastAPI application
Project creation API
Project retrieval API
File upload API
Reconstruction API
3D model endpoint
Preview image endpoint
Health endpoint
System/device endpoint
Project persistence using JSON
Per-project upload directories
Per-project output directories
Frontend
React + Vite application
Image upload workflow
Project/reconstruction workflow
Reconstruction status handling
Generated model loading
Generated preview loading
Interactive 3D viewer
Three.js integration
React Three Fiber integration
GLB model rendering
Orbit-style 3D inspection
Reconstruction Engine

The project includes a modular reconstruction architecture.

ReconstructionEngine
        ↓
ReconstructionRouter
        ↓
CloudReconstructionEngine
        ↓
Tripo H3.1

This allows additional reconstruction providers/models to be integrated later without redesigning the entire backend.

🧠 AI Model
Tripo H3.1

Current reconstruction provider:

tripo3d/h3.1/image-to-3d

Tripo H3.1 was selected after comparing its generated result against the previously tested Hunyuan-based reconstruction.

The current Omni3D implementation locks Tripo H3.1 as the primary reconstruction model for this development stage.

🏗️ Architecture
Omni3D
│
├── backend/
│   │
│   ├── ai_runtime/
│   │   └── device.py
│   │
│   ├── api/
│   │   ├── assets.py
│   │   ├── projects.py
│   │   └── reconstruction.py
│   │
│   ├── reconstruction/
│   │   ├── base.py
│   │   ├── cloud.py
│   │   └── router.py
│   │
│   ├── services/
│   │   └── project_service.py
│   │
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── reconstruction_engine/
│   ├── ai3d/
│   ├── depth/
│   ├── geometry/
│   ├── pipeline/
│   ├── ai_reconstruct.py
│   ├── segmentation.py
│   ├── cleanup_mesh.py
│   └── test_tripo.py
│
├── projects/
│
├── models/
│
├── blender/
│
├── docs/
│
├── tests/
│
└── README.md
🔌 Backend API

Base URL:

http://127.0.0.1:8000
Health
GET /health

Example:

{
  "status": "healthy"
}
Create Project
POST /projects

Example:

{
  "name": "AI Car Reconstruction"
}
Get Project
GET /projects/{project_id}
Upload Input
POST /projects/{project_id}/upload

Supported input formats:

.jpg
.jpeg
.png
.webp
.mp4
.mov
.avi
.mkv
Start Reconstruction
POST /projects/{project_id}/reconstruct

Example:

{
  "mode": "cloud",
  "quality": "high",
  "generate_texture": true
}
Get Generated Model
GET /projects/{project_id}/model

Returns the generated GLB asset.

Get Generated Preview
GET /projects/{project_id}/preview

Returns the generated preview image.

🧪 Verified Reconstruction Flow

The backend has been successfully tested through the complete reconstruction pipeline.

Example:

Create Project
      ↓
Upload Image
      ↓
Start Reconstruction
      ↓
Tripo H3.1
      ↓
model.glb
      ↓
preview.png
      ↓
GET /model
      ↓
GET /preview
      ↓
3D Viewer

A generated GLB asset was successfully downloaded and verified as a valid binary GLB.

🖥️ Frontend Technology

The frontend currently uses:

React
Vite
Three.js
React Three Fiber
React Three Drei
JavaScript
CSS

Install the 3D dependencies with:

npm install three @react-three/fiber @react-three/drei

Run the frontend:

cd frontend
npm run dev

Frontend:

http://localhost:5173
⚙️ Backend Technology

The backend currently uses:

Python
FastAPI
Uvicorn
Pydantic
FAL API integration
Tripo H3.1
JSON-based project persistence

Run the backend from the Omni3D root:

uvicorn backend.main:app --reload

Backend:

http://127.0.0.1:8000
🔐 Configuration

API credentials must not be committed to Git.

Use environment variables for secrets.

Example:

FAL_KEY=your_api_key

Do not commit:

.env
API keys
tokens
credentials
private configuration
📦 Project Data

Each project receives a unique ID.

Example:

projects/
└── <project-id>/
    ├── project.json
    ├── uploads/
    └── outputs/

The project metadata is stored in:

project.json

Generated assets are stored locally during development.

Large generated assets and uploaded files are excluded from Git using .gitignore.

🧩 Reconstruction Architecture

Omni3D uses an abstraction layer so reconstruction providers can be replaced or expanded.

class ReconstructionEngine:
    def reconstruct(
        self,
        input_path,
        output_dir,
        options
    ):
        ...

The router determines which reconstruction engine should be used.

Current mode:

cloud

Current provider:

Tripo H3.1

Future providers can be added through the same interface.

🚧 Not Yet Implemented

The following capabilities are part of the longer-term Omni3D roadmap but are not fully implemented yet.

Input & Reconstruction
Multi-image reconstruction
Full video-to-3D reconstruction
Multi-view camera extraction
Automatic frame selection
Advanced depth estimation pipeline
Fully local reconstruction model
Automatic model/provider selection
Multiple AI reconstruction providers
Reconstruction comparison mode
3D Processing
Advanced mesh cleanup
Automatic hole filling
Mesh simplification
Automatic topology optimization
UV optimization
Advanced texture baking
Material extraction
PBR material generation
Automatic scale estimation
Automatic orientation correction
3D Viewer
Advanced material controls
Wireframe mode
X-ray mode
Measurement tools
Bounding-box tools
Scene hierarchy
Lighting controls
Environment/HDRI controls
Camera presets
Animation playback
Advanced model inspection
AI Understanding
Object detection
Semantic segmentation
Object classification
Scene understanding
Object part recognition
Functional object analysis
AI-generated object descriptions
AI-generated metadata
Natural-language model editing
Editing
Interactive mesh editing
AI mesh editing
Object removal
Object replacement
Texture editing
Material editing
Part separation
Mesh repair
Export

Future export formats:

GLB
GLTF
OBJ
FBX
STL
PLY
USD
USDZ

Additional export functionality is planned.

🛣️ Roadmap
Phase 1 — Foundation
 Project architecture
 FastAPI backend
 React frontend
 Project management
 File upload
 Reconstruction API
 Asset serving
Phase 2 — AI Reconstruction
 Cloud reconstruction architecture
 FAL integration
 Tripo H3.1 integration
 Image-to-3D generation
 GLB output
 Preview generation
Phase 3 — 3D Viewer
 Three.js
 React Three Fiber
 GLB loading
 Interactive model inspection
 Preview display
Phase 4 — Advanced Reconstruction
 Multi-image reconstruction
 Video reconstruction
 Depth pipeline
 Segmentation
 Mesh cleanup
 Texture optimization
 Multi-provider reconstruction
Phase 5 — AI 3D Intelligence
 Semantic understanding
 Object part detection
 Functional object analysis
 Natural-language editing
 AI-assisted mesh operations
Phase 6 — Production Platform
 Authentication
 User accounts
 Cloud storage
 Job queue
 Background processing
 GPU workers
 Production deployment
 Monitoring
 Usage tracking
 Scalable infrastructure
🛠️ Local Development
Backend

From the project root:

cd C:\Users\surig\Omni3D

Activate the virtual environment:

.venv\Scripts\activate

Run:

uvicorn backend.main:app --reload
Frontend

Open another terminal:

cd C:\Users\surig\Omni3D\frontend

Run:

npm run dev

Open:

http://localhost:5173
🔬 Current Development Checkpoint

The current major checkpoint proves that Omni3D can perform:

Image
  ↓
Upload
  ↓
Project
  ↓
FastAPI
  ↓
Tripo H3.1
  ↓
GLB
  ↓
Preview
  ↓
3D Viewer

This represents the first end-to-end working AI reconstruction workflow of the Omni3D platform.

📌 Current Limitations

Omni3D is currently an active development project.

The current implementation relies on a cloud reconstruction provider and is not yet a complete production-grade 3D reconstruction platform.

The frontend, backend, reconstruction pipeline, mesh processing, AI intelligence, storage, authentication, scalability, and deployment layers will continue to evolve.

📄 License

License will be defined before the first production release.

👨‍💻 Project

Omni3D AI

Universal Image/Video-to-Functional-3D Reconstruction Platform.

Current reconstruction model:

Tripo H3.1

Current rendering stack:

Three.js + React Three Fiber

Current backend:

FastAPI

Current frontend:

React + Vite
