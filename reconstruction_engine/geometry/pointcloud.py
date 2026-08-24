from pathlib import Path

import numpy as np
import open3d as o3d


def depth_to_point_cloud(
    image_path: Path,
    depth_map: np.ndarray,
    output_path: Path | None = None,
    depth_scale: float = 1.0
) -> o3d.geometry.PointCloud:

    image = o3d.io.read_image(
        str(image_path)
    )

    color = np.asarray(image)

    if color.ndim != 3:
        raise ValueError(
            "Input image must be RGB/RGBA."
        )

    height, width = depth_map.shape

    if color.shape[0] != height or color.shape[1] != width:
        raise ValueError(
            "Depth map and image dimensions do not match."
        )

    depth = depth_map.astype(np.float32)

    depth = np.nan_to_num(
        depth,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )

    depth -= depth.min()

    max_value = depth.max()

    if max_value > 0:
        depth /= max_value

    depth *= depth_scale

    depth_image = o3d.geometry.Image(
        depth.astype(np.float32)
    )

    color_image = o3d.geometry.Image(
        color[:, :, :3].astype(np.uint8)
    )

    rgbd = o3d.geometry.RGBDImage.create_from_color_and_depth(
        color_image,
        depth_image,
        depth_scale=1.0,
        depth_trunc=depth_scale,
        convert_rgb_to_intensity=False
    )

    camera = o3d.camera.PinholeCameraIntrinsic(
        width,
        height,
        width,
        height,
        width / 2.0,
        height / 2.0
    )

    point_cloud = (
        o3d.geometry.PointCloud
        .create_from_rgbd_image(
            rgbd,
            camera
        )
    )

    if output_path:
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        o3d.io.write_point_cloud(
            str(output_path),
            point_cloud
        )

    return point_cloud