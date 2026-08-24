from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException, Response
from pydantic import BaseModel

from backend.services.project_service import (
    create_project,
    get_project,
    add_file
)


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


class ProjectCreate(BaseModel):
    name: str


ALLOWED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".mp4",
    ".mov",
    ".avi",
    ".mkv"
}


@router.post("")
def create_new_project(data: ProjectCreate):

    if not data.name.strip():
        raise HTTPException(
            status_code=400,
            detail="Project name cannot be empty"
        )

    return create_project(data.name.strip())


@router.get("/{project_id}")
def read_project(project_id: str):

    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return project


@router.post("/{project_id}/upload")
async def upload_file(
    project_id: str,
    file: UploadFile = File(...)
):

    project = get_project(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    extension = Path(
        file.filename or ""
    ).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {extension}"
        )

    file_id = str(uuid4())

    safe_name = Path(
        file.filename or ""
    ).name

    stored_name = f"{file_id}{extension}"

    project_dir = (
        Path(__file__).resolve().parents[2]
        / "projects"
        / project_id
        / "uploads"
    )

    project_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    destination = project_dir / stored_name

    with destination.open("wb") as buffer:

        while True:

            chunk = await file.read(
                1024 * 1024
            )

            if not chunk:
                break

            buffer.write(chunk)

    metadata = {
        "id": file_id,
        "original_name": safe_name,
        "stored_name": stored_name,
        "extension": extension,
        "size_bytes": destination.stat().st_size
    }

    add_file(
        project_id,
        metadata
    )

    return {
        "success": True,
        "project_id": project_id,
        "file": metadata
    }


# ============================================================
# GENERATED FILE VERIFICATION
# ============================================================

@router.head("/{project_id}/model")
def check_model(project_id: str):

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

    model_file = (
        project_root
        / "outputs"
        / "model.glb"
    )

    if not model_file.exists():
        raise HTTPException(
            status_code=404,
            detail="Generated model not found"
        )

    return Response(
        status_code=200
    )


@router.head("/{project_id}/preview")
def check_preview(project_id: str):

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

    preview_file = (
        project_root
        / "outputs"
        / "preview.png"
    )

    if not preview_file.exists():
        raise HTTPException(
            status_code=404,
            detail="Generated preview not found"
        )

    return Response(
        status_code=200
    )