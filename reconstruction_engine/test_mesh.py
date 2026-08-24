from pathlib import Path

import numpy as np

from depth.engine import DepthAnythingEngine
from geometry.pointcloud import depth_to_point_cloud
from geometry.mesh import point_cloud_to_mesh


IMAGE = Path("test_image.jpg")

OUTPUT_DIR = Path("outputs")

POINT_CLOUD = OUTPUT_DIR / "point_cloud.ply"
MESH = OUTPUT_DIR / "mesh.ply"


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("Loading depth engine...")

    engine = DepthAnythingEngine()

    print("Running depth inference...")

    depth = engine.predict(IMAGE)

    print(
        f"Depth generated: {depth.shape}"
    )

    print("Generating point cloud...")

    point_cloud = depth_to_point_cloud(
        IMAGE,
        depth,
        POINT_CLOUD,
        depth_scale=1.0
    )

    print(
        f"Point cloud points: "
        f"{len(point_cloud.points)}"
    )

    print("Reconstructing mesh...")

    mesh = point_cloud_to_mesh(
        point_cloud,
        MESH
    )

    print(
        f"Mesh vertices: "
        f"{len(mesh.vertices)}"
    )

    print(
        f"Mesh triangles: "
        f"{len(mesh.triangles)}"
    )

    print()
    print("IMAGE → DEPTH → POINT CLOUD → MESH SUCCESS")
    print()
    print(f"Mesh saved to: {MESH.resolve()}")


if __name__ == "__main__":
    main()