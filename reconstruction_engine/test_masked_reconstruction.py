from pathlib import Path

import numpy as np
from PIL import Image

from depth.engine import DepthAnythingEngine
from geometry.pointcloud import depth_to_point_cloud
from geometry.mesh import point_cloud_to_mesh


IMAGE = Path("test_image.jpg")

OUTPUT_DIR = Path("outputs")

DEPTH_OUTPUT = OUTPUT_DIR / "masked_depth.png"
MASK = OUTPUT_DIR / "object_mask.png"
POINT_CLOUD = OUTPUT_DIR / "car_point_cloud.ply"
MESH = OUTPUT_DIR / "car_mesh.ply"


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 60)
    print("OMNI3D MASKED RECONSTRUCTION")
    print("=" * 60)

    # ---------------------------------------------------------
    # 1. Load depth model
    # ---------------------------------------------------------

    print("Loading depth engine...")

    engine = DepthAnythingEngine()

    # ---------------------------------------------------------
    # 2. Generate depth
    # ---------------------------------------------------------

    print("Running depth inference...")

    depth = engine.predict(IMAGE)

    print(
        f"Depth generated: {depth.shape}"
    )

    # ---------------------------------------------------------
    # 3. Load segmentation mask
    # ---------------------------------------------------------

    print("Loading object mask...")

    mask_image = Image.open(
        MASK
    ).convert("L")

    mask = np.asarray(
        mask_image
    ).astype(np.float32) / 255.0

    # Make sure dimensions match.
    if mask.shape != depth.shape:

        print(
            f"Resizing mask "
            f"{mask.shape} → {depth.shape}"
        )

        mask_image = mask_image.resize(
            (depth.shape[1], depth.shape[0])
        )

        mask = np.asarray(
            mask_image
        ).astype(np.float32) / 255.0

    # ---------------------------------------------------------
    # 4. Clean mask
    # ---------------------------------------------------------

    print("Cleaning object mask...")

    threshold = 0.20

    binary_mask = (
        mask >= threshold
    )

    print(
        "Object pixels:",
        int(binary_mask.sum())
    )

    print(
        "Total pixels:",
        binary_mask.size
    )

    # ---------------------------------------------------------
    # 5. Apply mask to depth
    # ---------------------------------------------------------

    print("Applying mask to depth...")

    masked_depth = depth.copy()

    masked_depth[
        ~binary_mask
    ] = 0.0

    # Save normalized masked depth
    if masked_depth.max() > 0:

        normalized = (
            masked_depth /
            masked_depth.max()
        )

    else:

        normalized = masked_depth

    Image.fromarray(
        (normalized * 255).astype(np.uint8)
    ).save(
        DEPTH_OUTPUT
    )

    print(
        f"Masked depth saved: "
        f"{DEPTH_OUTPUT}"
    )

    # ---------------------------------------------------------
    # 6. Generate object-only point cloud
    # ---------------------------------------------------------

    print("Generating object-only point cloud...")

    point_cloud = depth_to_point_cloud(
        IMAGE,
        masked_depth,
        POINT_CLOUD,
        depth_scale=1.0
    )

    print(
        "Object point cloud points:",
        len(point_cloud.points)
    )

    # ---------------------------------------------------------
    # 7. Generate mesh
    # ---------------------------------------------------------

    print("Reconstructing object mesh...")

    mesh = point_cloud_to_mesh(
        point_cloud,
        MESH
    )

    print(
        "Mesh vertices:",
        len(mesh.vertices)
    )

    print(
        "Mesh triangles:",
        len(mesh.triangles)
    )

    print()
    print("=" * 60)
    print("MASKED RECONSTRUCTION SUCCESS")
    print("=" * 60)

    print(
        f"Point cloud: {POINT_CLOUD.resolve()}"
    )

    print(
        f"Mesh:        {MESH.resolve()}"
    )


if __name__ == "__main__":
    main()