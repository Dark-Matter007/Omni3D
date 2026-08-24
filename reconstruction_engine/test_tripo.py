from pathlib import Path
import os
import urllib.request

import fal_client


INPUT = Path("outputs/car_ai_input.png")
OUTPUT = Path("outputs/tripo_car.glb")

MODEL = "tripo3d/h3.1/image-to-3d"


def main():

    print("=" * 60)
    print("OMNI3D TRIPO H3.1 TEST")
    print("=" * 60)

    # ---------------------------------------------------------
    # 1. Check API key
    # ---------------------------------------------------------

    if not os.getenv("FAL_KEY"):
        raise RuntimeError(
            "FAL_KEY is not set."
        )

    print()
    print("FAL API key: OK")

    # ---------------------------------------------------------
    # 2. Check input
    # ---------------------------------------------------------

    if not INPUT.exists():
        raise FileNotFoundError(
            f"Input image not found: {INPUT.resolve()}"
        )

    print()
    print("Input image:")
    print(INPUT.resolve())
    print(
        f"Input size: {INPUT.stat().st_size:,} bytes"
    )

    # ---------------------------------------------------------
    # 3. Upload image
    # ---------------------------------------------------------

    print()
    print("Uploading image to FAL...")

    image_url = fal_client.upload_file(
        str(INPUT)
    )

    print("Upload successful")
    print("Remote image URL:")
    print(image_url)

    # ---------------------------------------------------------
    # 4. Generate 3D
    # ---------------------------------------------------------

    print()
    print("Submitting Tripo H3.1 request...")
    print(f"Model: {MODEL}")

    result = fal_client.subscribe(
        MODEL,
        arguments={
            "image_url": image_url,

            # Textures
            "texture": True,

            # PBR materials
            "pbr": True,

            # Better geometry for the car
            "geometry_quality": "detailed",

            # Standard texture keeps cost lower
            "texture_quality": "standard",

            # Align model to source image
            "orientation": "align_image",

            # Automatically scale model
            "auto_size": True,

            # Align texture with original image
            "texture_alignment": "original_image",
        },
        with_logs=True,
    )

    print()
    print("=" * 60)
    print("TRIPO GENERATION COMPLETED")
    print("=" * 60)

    print()
    print("Result:")
    print(result)

    # ---------------------------------------------------------
    # 5. Find GLB
    # ---------------------------------------------------------

    model_url = None

    if isinstance(result, dict):

        model_urls = result.get(
            "model_urls",
            {}
        )

        if isinstance(model_urls, dict):

            glb = model_urls.get("glb")

            if isinstance(glb, dict):
                model_url = glb.get("url")

        if not model_url:

            model_mesh = result.get(
                "model_mesh"
            )

            if isinstance(model_mesh, dict):
                model_url = model_mesh.get("url")

    if not model_url:
        raise RuntimeError(
            "Tripo returned no GLB URL."
        )

    print()
    print("Generated model URL:")
    print(model_url)

    # ---------------------------------------------------------
    # 6. Download GLB
    # ---------------------------------------------------------

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    print()
    print("Downloading Tripo GLB...")

    urllib.request.urlretrieve(
        model_url,
        OUTPUT
    )

    # ---------------------------------------------------------
    # 7. Validate
    # ---------------------------------------------------------

    size = OUTPUT.stat().st_size
    header = OUTPUT.read_bytes()[:4]

    print()
    print("=" * 60)
    print("TRIPO H3.1 SUCCESS")
    print("=" * 60)

    print()
    print("Output:")
    print(OUTPUT.resolve())

    print()
    print(f"Size: {size:,} bytes")
    print(f"Header: {header}")

    if header == b"glTF":
        print()
        print("VALID BINARY GLB CONFIRMED")
    else:
        print()
        print("WARNING: Output is not a binary GLB")


if __name__ == "__main__":
    main()