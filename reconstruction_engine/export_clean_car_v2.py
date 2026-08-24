from pathlib import Path

from geometry.export import export_mesh_to_glb


MESH = Path("outputs/clean_car_mesh.ply")
GLB = Path("outputs/clean_car_v2.glb")


def main():

    print("=" * 60)
    print("OMNI3D CLEAN CAR V2 GLB EXPORT")
    print("=" * 60)

    if not MESH.exists():
        raise FileNotFoundError(
            f"Mesh not found: {MESH.resolve()}"
        )

    print("Exporting clean reconstruction...")

    output = export_mesh_to_glb(
        MESH,
        GLB
    )

    print()
    print("CLEAN CAR V2 EXPORT SUCCESS")
    print(f"Output: {output.resolve()}")
    print(f"Size: {output.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()