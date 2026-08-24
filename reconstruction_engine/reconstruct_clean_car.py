from pathlib import Path

import numpy as np
from PIL import Image

from depth.engine import DepthAnythingEngine
from geometry.pointcloud import depth_to_point_cloud
from geometry.mesh import point_cloud_to_mesh


IMAGE = Path("test_image.jpg")

OUTPUT_DIR = Path("outputs")

DEPTH_OUTPUT = OUTPUT_DIR / "clean_car_depth.png"
MASK = OUTPUT_DIR / "object_mask_clean.png"
POINT_CLOUD = OUTPUT_DIR / "clean_car_point_cloud.ply"
MESH = OUTPUT_DIR / "clean_car_mesh.ply"


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 60)
    print("OMNI3D CLEAN CAR RECONSTRUCTION")
    print("=" * 60)

    # ---------------------------------------------------------
    # 1. Load depth model
    # ---------------------------------------------------------

    print("\nLoading depth engine...")

    engine = DepthAnythingEngine()

    # ---------------------------------------------------------
    # 2. Generate depth
    # ---------------------------------------------------------

    print("Running depth inference...")

    depth = engine.predict(IMAGE)

    print(
        f"Depth generated: {depth.shape}"
    )

    print(
        f"Depth range: "
        f"{depth.min():.4f} -> {depth.max():.4f}"
    )

    # ---------------------------------------------------------
    # 3. Load CLEAN object mask
    # ---------------------------------------------------------

    print("\nLoading cleaned object mask...")

    if not MASK.exists():
        raise FileNotFoundError(
            f"Clean mask not found: {MASK.resolve()}"
        )

    mask_image = Image.open(
        MASK
    ).convert("L")

    mask = np.asarray(
        mask_image
    ).astype(np.float32) / 255.0

    print(
        f"Mask shape: {mask.shape}"
    )

    # ---------------------------------------------------------
    # 4. Match mask dimensions with depth
    # ---------------------------------------------------------

    if mask.shape != depth.shape:

        print(
            f"Resizing mask "
            f"{mask.shape} -> {depth.shape}"
        )

        mask_image = mask_image.resize(
            (depth.shape[1], depth.shape[0]),
            Image.Resampling.NEAREST
        )

        mask = np.asarray(
            mask_image
        ).astype(np.float32) / 255.0

    # ---------------------------------------------------------
    # 5. Convert mask to binary
    # ---------------------------------------------------------

    print("\nApplying cleaned object mask...")

    threshold = 0.20

    binary_mask = (
        mask >= threshold
    )

    object_pixels = int(
        binary_mask.sum()
    )

    total_pixels = binary_mask.size

    print(
        "Object pixels:",
        object_pixels
    )

    print(
        "Total pixels:",
        total_pixels
    )

    if object_pixels == 0:
        raise RuntimeError(
            "Clean object mask contains no foreground pixels."
        )

    # ---------------------------------------------------------
    # 6. Apply mask to depth
    # ---------------------------------------------------------

    print("\nCreating object-only depth...")

    masked_depth = depth.copy()

    masked_depth[
        ~binary_mask
    ] = 0.0

    # Save visualization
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
        f"Clean depth saved: "
        f"{DEPTH_OUTPUT.resolve()}"
    )

    # ---------------------------------------------------------
    # 7. Generate object-only point cloud
    # ---------------------------------------------------------

    print("\nGenerating object-only point cloud...")

    point_cloud = depth_to_point_cloud(
        IMAGE,
        masked_depth,
        POINT_CLOUD,
        depth_scale=1.0
    )

    print(
        "Point cloud points:",
        len(point_cloud.points)
    )

    print(
        f"Point cloud saved: "
        f"{POINT_CLOUD.resolve()}"
    )

    if len(point_cloud.points) == 0:
        raise RuntimeError(
            "Point cloud contains zero points."
        )

    # ---------------------------------------------------------
    # 8. Reconstruct mesh
    # ---------------------------------------------------------

    print("\nReconstructing clean car mesh...")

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

    print(
        f"Mesh saved: "
        f"{MESH.resolve()}"
    )

    # ---------------------------------------------------------
    # 9. Final result
    # ---------------------------------------------------------

    print()
    print("=" * 60)
    print("OMNI3D CLEAN CAR RECONSTRUCTION SUCCESS")
    print("=" * 60)

    print()
    print("Generated files:")

    print(
        f"Depth:       {DEPTH_OUTPUT.resolve()}"
    )

    print(
        f"Point cloud: {POINT_CLOUD.resolve()}"
    )

    print(
        f"Mesh:        {MESH.resolve()}"
    )


if __name__ == "__main__":
    main()