from pathlib import Path

from geometry.export import export_mesh_to_glb


MESH = Path("outputs/car_mesh.ply")
GLB = Path("outputs/car_model.glb")


def main():

    if not MESH.exists():
        raise FileNotFoundError(
            f"Car mesh not found: {MESH.resolve()}"
        )

    print("=" * 60)
    print("OMNI3D CAR GLB EXPORT")
    print("=" * 60)

    print("Exporting car mesh...")

    output = export_mesh_to_glb(
        MESH,
        GLB
    )

    print()
    print("CAR GLB EXPORT SUCCESS")
    print(f"Output: {output.resolve()}")
    print(
        f"Size: {output.stat().st_size:,} bytes"
    )


if __name__ == "__main__":
    main()