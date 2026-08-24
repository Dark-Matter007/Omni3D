from pathlib import Path

import open3d as o3d
import trimesh


def export_mesh_to_glb(
    mesh_path: Path,
    output_path: Path
):
    mesh = o3d.io.read_triangle_mesh(
        str(mesh_path)
    )

    if mesh.is_empty():
        raise ValueError(
            "Cannot export an empty mesh."
        )

    vertices = __import__("numpy").asarray(
        mesh.vertices
    )

    faces = __import__("numpy").asarray(
        mesh.triangles
    )

    if len(vertices) == 0 or len(faces) == 0:
        raise ValueError(
            "Mesh contains no usable geometry."
        )

    visual = trimesh.visual.TextureVisuals()

    triangle_mesh = trimesh.Trimesh(
        vertices=vertices,
        faces=faces,
        visual=visual,
        process=False
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    triangle_mesh.export(
        str(output_path),
        file_type="glb"
    )

    return output_path