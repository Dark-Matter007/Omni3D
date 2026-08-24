from pathlib import Path

import numpy as np
from PIL import Image

from depth.engine import DepthAnythingEngine
from geometry.pointcloud import depth_to_point_cloud


IMAGE = Path("test_image.jpg")

OUTPUT_DIR = Path("outputs")
DEPTH_OUTPUT = OUTPUT_DIR / "depth.png"
POINT_CLOUD_OUTPUT = OUTPUT_DIR / "point_cloud.ply"


def save_depth_visualization(depth: np.ndarray, path: Path):

    depth_uint8 = (
        np.clip(depth, 0.0, 1.0) * 255
    ).astype(np.uint8)

    image = Image.fromarray(
        depth_uint8,
        mode="L"
    )

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    image.save(path)


def main():

    if not IMAGE.exists():
        raise FileNotFoundError(
            f"Image not found: {IMAGE.resolve()}"
        )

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

    save_depth_visualization(
        depth,
        DEPTH_OUTPUT
    )

    print(
        f"Depth map saved: {DEPTH_OUTPUT}"
    )

    print("Generating point cloud...")

    point_cloud = depth_to_point_cloud(
        IMAGE,
        depth,
        POINT_CLOUD_OUTPUT,
        depth_scale=1.0
    )

    print(
        f"Point cloud points: "
        f"{len(point_cloud.points)}"
    )

    print(
        f"Point cloud saved: "
        f"{POINT_CLOUD_OUTPUT}"
    )

    print()
    print("IMAGE → DEPTH → POINT CLOUD SUCCESS")


if __name__ == "__main__":
    main()