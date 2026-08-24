from pathlib import Path
import requests


OUTPUT = Path("outputs")

OBJ_URL = "https://v3b.fal.media/files/b/0aa79a6d/RVEwWq_FwJ3LbItXu8wm4_bbf3f2a49485142bf75f4943bda6089c.obj"

MTL_URL = "https://v3b.fal.media/files/b/0aa79a6d/zbPCESbeHYYqXkKTK-eUv_material.mtl"

TEXTURE_URL = "https://v3b.fal.media/files/b/0aa79a6d/0bPvQnXC6QKouHRZj1Wyv_texture_20250901.png"


def download(url, path):

    print(f"Downloading {path.name}...")

    response = requests.get(
        url,
        timeout=300
    )

    response.raise_for_status()

    path.write_bytes(response.content)

    print(
        f"Saved: {path} "
        f"({path.stat().st_size:,} bytes)"
    )


def main():

    print("=" * 60)
    print("OMNI3D FAL AI 3D ASSET DOWNLOAD")
    print("=" * 60)

    OUTPUT.mkdir(
        parents=True,
        exist_ok=True
    )

    obj = OUTPUT / "car_ai_model.obj"
    mtl = OUTPUT / "material.mtl"
    texture = OUTPUT / "texture_20250901.png"

    download(
        OBJ_URL,
        obj
    )

    download(
        MTL_URL,
        mtl
    )

    download(
        TEXTURE_URL,
        texture
    )

    print()
    print("=" * 60)
    print("FAL ASSETS DOWNLOADED")
    print("=" * 60)

    print()
    print("OBJ:")
    print(obj.resolve())

    print()
    print("MTL:")
    print(mtl.resolve())

    print()
    print("TEXTURE:")
    print(texture.resolve())


if __name__ == "__main__":
    main()