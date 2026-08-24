from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from backend.reconstruction.router import ReconstructionRouter
from backend.services.project_service import get_project


router = APIRouter(
    prefix="/projects",
    tags=["Reconstruction"]
)


class ReconstructionRequest(BaseModel):
    mode: str = "cloud"
    quality: str = "balanced"
    generate_texture: bool = True


@router.post("/{project_id}/reconstruct")
def reconstruct_project(
    project_id: str,
    request: ReconstructionRequest
):
    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    if not project["files"]:
        raise HTTPException(
            status_code=400,
            detail="Project has no uploaded input"
        )

    project_root = (
        Path(__file__).resolve().parents[2]
        / "projects"
        / project_id
    )

    uploads_dir = project_root / "uploads"
    outputs_dir = project_root / "outputs"

    uploads_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    outputs_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    input_file = next(
        (
            file
            for file in uploads_dir.iterdir()
            if file.is_file()
        ),
        None
    )

    if input_file is None:
        raise HTTPException(
            status_code=400,
            detail="Uploaded input file not found"
        )

    reconstruction_router = ReconstructionRouter()

    try:
        engine = reconstruction_router.get_engine(
            request.mode
        )

        result = engine.reconstruct(
            input_file,
            outputs_dir,
            {
                "quality": request.quality,
                "generate_texture": request.generate_texture
            }
        )

        return {
            "project_id": project_id,
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Reconstruction failed: {str(error)}"
        )


# ============================================================
# SERVE GENERATED 3D MODEL
# ============================================================

@router.get("/{project_id}/model")
def get_model(project_id: str):

    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    model_path = (
        Path(__file__).resolve().parents[2]
        / "projects"
        / project_id
        / "outputs"
        / "model.glb"
    )

    if not model_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Generated 3D model not found"
        )

    return FileResponse(
        path=model_path,
        media_type="model/gltf-binary",
        filename="model.glb"
    )


# ============================================================
# SERVE GENERATED PREVIEW
# ============================================================

@router.get("/{project_id}/preview")
def get_preview(project_id: str):

    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    preview_path = (
        Path(__file__).resolve().parents[2]
        / "projects"
        / project_id
        / "outputs"
        / "preview.png"
    )

    if not preview_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Generated preview not found"
        )

    return FileResponse(
        path=preview_path,
        media_type="image/png",
        filename="preview.png"
    )