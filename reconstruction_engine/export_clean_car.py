from pathlib import Path
from geometry.export import export_mesh_to_glb


MESH = Path("outputs/car_clean.ply")
GLB = Path("outputs/car_clean.glb")


def main():

    print("=" * 60)
    print("OMNI3D CLEAN CAR GLB EXPORT")
    print("=" * 60)

    if not MESH.exists():
        raise FileNotFoundError(
            f"Missing mesh: {MESH.resolve()}"
        )

    print("Exporting cleaned mesh...")

    output = export_mesh_to_glb(
        MESH,
        GLB
    )

    print()
    print("CLEAN CAR GLB EXPORT SUCCESS")
    print(f"Output: {output.resolve()}")
    print(f"Size: {output.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()