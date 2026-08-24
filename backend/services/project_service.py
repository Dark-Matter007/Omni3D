from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone
import json


BASE_DIR = Path(__file__).resolve().parents[2]
PROJECTS_DIR = BASE_DIR / "projects"

PROJECTS_DIR.mkdir(parents=True, exist_ok=True)


def create_project(name: str):
    project_id = str(uuid4())

    project_dir = PROJECTS_DIR / project_id
    uploads_dir = project_dir / "uploads"
    outputs_dir = project_dir / "outputs"

    uploads_dir.mkdir(parents=True, exist_ok=True)
    outputs_dir.mkdir(parents=True, exist_ok=True)

    project = {
        "id": project_id,
        "name": name,
        "status": "created",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "files": [],
        "reconstruction": {
            "mode": None,
            "status": "not_started"
        }
    }

    save_project(project)

    return project


def save_project(project: dict):
    project_dir = PROJECTS_DIR / project["id"]
    project_file = project_dir / "project.json"

    project_file.write_text(
        json.dumps(project, indent=2),
        encoding="utf-8"
    )


def get_project(project_id: str):
    project_file = PROJECTS_DIR / project_id / "project.json"

    if not project_file.exists():
        return None

    return json.loads(
        project_file.read_text(encoding="utf-8")
    )


def add_file(project_id: str, file_metadata: dict):
    project = get_project(project_id)

    if project is None:
        return None

    project["files"].append(file_metadata)
    project["status"] = "input_uploaded"

    save_project(project)

    return project