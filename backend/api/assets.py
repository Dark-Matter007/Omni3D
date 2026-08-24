from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from backend.services.project_service import get_project


router = APIRouter(
    prefix="/projects",
    tags=["Assets"]
)


def get_output_file(project_id: str, filename: str) -> Path:
    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    project_root = (
        Path(__file__).resolve().parents[2]
        / "projects"
        / project_id
    )

    output_file = project_root / "outputs" / filename

    if not output_file.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Asset not found: {filename}"
        )

    return output_file


@router.get("/{project_id}/model")
def get_model(project_id: str):
    model_file = get_output_file(project_id, "model.glb")

    return FileResponse(
        path=model_file,
        media_type="model/gltf-binary",
        filename="model.glb"
    )


@router.get("/{project_id}/preview")
def get_preview(project_id: str):
    preview_file = get_output_file(project_id, "preview.png")

    return FileResponse(
        path=preview_file,
        media_type="image/png",
        filename="preview.png"
    )