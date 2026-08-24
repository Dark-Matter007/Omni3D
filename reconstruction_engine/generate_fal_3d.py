import os
from pathlib import Path
import fal_client
import requests


INPUT_IMAGE = Path("outputs/car_ai_input.png")
OUTPUT_MODEL = Path("outputs/car_ai_model.glb")

MODEL = "fal-ai/hunyuan-3d/v3.1/rapid/image-to-3d"


def main():

    print("=" * 60)
    print("OMNI3D AI 3D GENERATION")
    print("=" * 60)

    # ---------------------------------------------------------
    # 1. Check API key
    # ---------------------------------------------------------

    if not os.getenv("FAL_KEY"):
        raise RuntimeError(
            "FAL_KEY is not configured."
        )

    print("FAL API key: OK")

    # ---------------------------------------------------------
    # 2. Check input
    # ---------------------------------------------------------

    if not INPUT_IMAGE.exists():
        raise FileNotFoundError(
            f"Input image not found: {INPUT_IMAGE.resolve()}"
        )

    print()
    print("Input image:")
    print(INPUT_IMAGE.resolve())

    print(
        f"Input size: {INPUT_IMAGE.stat().st_size:,} bytes"
    )

    # ---------------------------------------------------------
    # 3. Upload image to FAL storage
    # ---------------------------------------------------------

    print()
    print("Uploading image to FAL...")

    image_url = fal_client.upload_file(
        str(INPUT_IMAGE)
    )

    print("Upload successful")
    print("Remote image URL:")
    print(image_url)

    # ---------------------------------------------------------
    # 4. Submit Hunyuan 3D request
    # ---------------------------------------------------------

    print()
    print("Submitting Hunyuan 3D request...")
    print(f"Model: {MODEL}")
    print()

    result = fal_client.subscribe(
        MODEL,
        arguments={
            "input_image_url": image_url
        },
        with_logs=True,
    )

    print()
    print("AI GENERATION COMPLETED")
    print("=" * 60)

    print("Request ID:")
    print(result.get("request_id"))

    print()
    print("Result:")
    print(result)

    # ---------------------------------------------------------
    # 5. Find generated model URL
    # ---------------------------------------------------------

    data = result

    model_url = None

    def find_url(obj):

        if isinstance(obj, dict):

            for key, value in obj.items():

                if isinstance(value, str):

                    lower = value.lower()

                    if (
                        ".glb" in lower
                        or ".obj" in lower
                        or ".fbx" in lower
                    ):
                        return value

                found = find_url(value)

                if found:
                    return found

        elif isinstance(obj, list):

            for item in obj:

                found = find_url(item)

                if found:
                    return found

        return None

    model_url = find_url(data)

    if not model_url:
        raise RuntimeError(
            "Could not find generated 3D model URL in FAL response."
        )

    print()
    print("Generated model URL:")
    print(model_url)

    # ---------------------------------------------------------
    # 6. Download GLB
    # ---------------------------------------------------------

    print()
    print("Downloading generated GLB...")

    response = requests.get(
        model_url,
        timeout=300
    )

    response.raise_for_status()

    OUTPUT_MODEL.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_MODEL.write_bytes(
        response.content
    )

    print()
    print("=" * 60)
    print("OMNI3D AI 3D GENERATION SUCCESS")
    print("=" * 60)

    print()
    print("Generated model:")
    print(OUTPUT_MODEL.resolve())

    print(
        f"Size: {OUTPUT_MODEL.stat().st_size:,} bytes"
    )


if __name__ == "__main__":
    main()