from pathlib import Path
import open3d as o3d
import numpy as np


INPUT = Path("outputs/car_mesh.ply")
OUTPUT = Path("outputs/car_clean.ply")


def clean_mesh():

    print("=" * 60)
    print("OMNI3D MESH CLEANUP")
    print("=" * 60)

    if not INPUT.exists():
        raise FileNotFoundError(
            f"Input mesh not found: {INPUT.resolve()}"
        )

    print(f"Loading mesh: {INPUT}")

    mesh = o3d.io.read_triangle_mesh(str(INPUT))

    if mesh.is_empty():
        raise RuntimeError("Input mesh is empty.")

    print(f"Original vertices: {len(mesh.vertices)}")
    print(f"Original triangles: {len(mesh.triangles)}")

    # ---------------------------------------------------------
    # 1. Remove invalid geometry
    # ---------------------------------------------------------

    print("\nRemoving degenerate triangles...")

    mesh.remove_degenerate_triangles()
    mesh.remove_duplicated_triangles()
    mesh.remove_duplicated_vertices()
    mesh.remove_non_manifold_edges()

    print(f"After validation:")
    print(f"Vertices: {len(mesh.vertices)}")
    print(f"Triangles: {len(mesh.triangles)}")

    # ---------------------------------------------------------
    # 2. Remove disconnected components
    # ---------------------------------------------------------

    print("\nAnalyzing connected components...")

    triangle_clusters, cluster_n_triangles, cluster_area = (
        mesh.cluster_connected_triangles()
    )

    triangle_clusters = np.asarray(triangle_clusters)
    cluster_n_triangles = np.asarray(cluster_n_triangles)
    cluster_area = np.asarray(cluster_area)

    if len(cluster_n_triangles) > 1:

        print(
            f"Found {len(cluster_n_triangles)} connected components."
        )

        # Keep the largest component by triangle count
        largest_cluster = int(
            np.argmax(cluster_n_triangles)
        )

        print(
            f"Keeping component {largest_cluster}"
        )

        triangles_to_remove = (
            triangle_clusters != largest_cluster
        )

        mesh.remove_triangles_by_mask(
            triangles_to_remove
        )

        mesh.remove_unreferenced_vertices()

    else:
        print("Only one connected component found.")

    # ---------------------------------------------------------
    # 3. Remove very small isolated geometry
    # ---------------------------------------------------------

    print("\nCleaning isolated geometry...")

    mesh.remove_degenerate_triangles()
    mesh.remove_duplicated_triangles()
    mesh.remove_duplicated_vertices()

    # ---------------------------------------------------------
    # 4. Recalculate normals
    # ---------------------------------------------------------

    print("\nRecomputing normals...")

    mesh.compute_vertex_normals()
    mesh.compute_triangle_normals()

    # ---------------------------------------------------------
    # 5. Save cleaned mesh
    # ---------------------------------------------------------

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    success = o3d.io.write_triangle_mesh(
        str(OUTPUT),
        mesh,
        write_ascii=False,
        compressed=True
    )

    if not success:
        raise RuntimeError(
            "Failed to save cleaned mesh."
        )

    print("\n" + "=" * 60)
    print("MESH CLEANUP SUCCESS")
    print("=" * 60)

    print(f"Clean vertices: {len(mesh.vertices)}")
    print(f"Clean triangles: {len(mesh.triangles)}")
    print(f"Output: {OUTPUT.resolve()}")


if __name__ == "__main__":
    clean_mesh()