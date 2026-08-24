from pathlib import Path

import open3d as o3d


def point_cloud_to_mesh(
    point_cloud: o3d.geometry.PointCloud,
    output_path: Path
) -> o3d.geometry.TriangleMesh:

    if len(point_cloud.points) < 100:
        raise ValueError(
            "Not enough points to reconstruct a mesh."
        )

    point_cloud = point_cloud.voxel_down_sample(
        voxel_size=0.005
    )

    point_cloud.estimate_normals()

    mesh, densities = (
        o3d.geometry.TriangleMesh
        .create_from_point_cloud_poisson(
            point_cloud,
            depth=8
        )
    )

    mesh.remove_degenerate_triangles()
    mesh.remove_duplicated_triangles()
    mesh.remove_duplicated_vertices()
    mesh.remove_non_manifold_edges()

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    o3d.io.write_triangle_mesh(
        str(output_path),
        mesh
    )

    return mesh