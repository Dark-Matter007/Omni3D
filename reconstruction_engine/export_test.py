from pathlib import Path

from geometry.export import export_mesh_to_glb


MESH = Path("outputs/mesh.ply")
GLB = Path("outputs/model.glb")


def main():

    if not MESH.exists():
        raise FileNotFoundError(
            f"Mesh not found: {MESH.resolve()}"
        )

    print("Exporting mesh to GLB...")

    output = export_mesh_to_glb(
        MESH,
        GLB
    )

    print()
    print("GLB EXPORT SUCCESS")
    print(f"Output: {output.resolve()}")
    print(f"Size: {output.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()