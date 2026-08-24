from pathlib import Path

import numpy as np
from PIL import Image


INPUT_IMAGE = Path("test_image.jpg")
MASK = Path("outputs/object_mask_clean.png")
OUTPUT = Path("outputs/car_ai_input.png")


def main():

    print("=" * 60)
    print("OMNI3D AI 3D INPUT PREPARATION")
    print("=" * 60)

    if not INPUT_IMAGE.exists():
        raise FileNotFoundError(
            f"Input image not found: {INPUT_IMAGE.resolve()}"
        )

    if not MASK.exists():
        raise FileNotFoundError(
            f"Clean mask not found: {MASK.resolve()}"
        )

    print("\nLoading original image...")

    image = Image.open(INPUT_IMAGE).convert("RGBA")

    print("Image:", image.size)

    print("\nLoading cleaned mask...")

    mask = Image.open(MASK).convert("L")

    if mask.size != image.size:
        print(
            f"Resizing mask {mask.size} -> {image.size}"
        )

        mask = mask.resize(
            image.size,
            Image.Resampling.NEAREST
        )

    image_array = np.asarray(image).copy()
    mask_array = np.asarray(mask)

    # ---------------------------------------------------------
    # Find object bounding box
    # ---------------------------------------------------------

    foreground = mask_array > 127

    if not foreground.any():
        raise RuntimeError(
            "The cleaned mask contains no object pixels."
        )

    ys, xs = np.where(foreground)

    x_min = int(xs.min())
    x_max = int(xs.max())
    y_min = int(ys.min())
    y_max = int(ys.max())

    print("\nDetected object bounds:")

    print("X:", x_min, "->", x_max)
    print("Y:", y_min, "->", y_max)

    # ---------------------------------------------------------
    # Add padding
    # ---------------------------------------------------------

    width = x_max - x_min + 1
    height = y_max - y_min + 1

    padding = int(
        max(width, height) * 0.12
    )

    x_min = max(0, x_min - padding)
    y_min = max(0, y_min - padding)

    x_max = min(
        image.width - 1,
        x_max + padding
    )

    y_max = min(
        image.height - 1,
        y_max + padding
    )

    # ---------------------------------------------------------
    # Crop
    # ---------------------------------------------------------

    cropped_image = image_array[
        y_min:y_max + 1,
        x_min:x_max + 1
    ]

    cropped_mask = mask_array[
        y_min:y_max + 1,
        x_min:x_max + 1
    ]

    # ---------------------------------------------------------
    # Apply transparent background
    # ---------------------------------------------------------

    cropped_image[:, :, 3] = cropped_mask

    result = Image.fromarray(
        cropped_image,
        mode="RGBA"
    )

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    result.save(
        OUTPUT
    )

    # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    print("\nAI input generated successfully.")

    print(
        "Output:",
        OUTPUT.resolve()
    )

    print(
        "Size:",
        result.size
    )

    print(
        "Foreground pixels:",
        int((cropped_mask > 127).sum())
    )

    print()
    print("=" * 60)
    print("AI 3D INPUT READY")
    print("=" * 60)


if __name__ == "__main__":
    main()