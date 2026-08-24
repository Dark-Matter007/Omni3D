from pathlib import Path

import cv2
import numpy as np
from PIL import Image


INPUT = Path("outputs/object_mask.png")
OUTPUT = Path("outputs/object_mask_clean.png")


def main():

    print("=" * 60)
    print("OMNI3D MASK REFINEMENT")
    print("=" * 60)

    if not INPUT.exists():
        raise FileNotFoundError(
            f"Mask not found: {INPUT.resolve()}"
        )

    mask = np.array(Image.open(INPUT))

    # Handle RGB/RGBA masks
    if mask.ndim == 3:
        mask = mask[:, :, 0]

    print("Original mask:")
    print("Shape:", mask.shape)
    print("Min:", mask.min())
    print("Max:", mask.max())

    # Normalize to binary
    binary = np.where(mask > 127, 255, 0).astype(np.uint8)

    original_pixels = int(np.count_nonzero(binary))

    print("Original foreground pixels:", original_pixels)

    # ---------------------------------------------------------
    # Morphological cleanup
    # ---------------------------------------------------------

    kernel = np.ones((5, 5), np.uint8)

    binary = cv2.morphologyEx(
        binary,
        cv2.MORPH_CLOSE,
        kernel,
        iterations=2
    )

    binary = cv2.morphologyEx(
        binary,
        cv2.MORPH_OPEN,
        kernel,
        iterations=1
    )

    # ---------------------------------------------------------
    # Connected components
    # ---------------------------------------------------------

    count, labels, stats, centroids = cv2.connectedComponentsWithStats(
        binary,
        connectivity=8
    )

    if count <= 1:
        raise RuntimeError(
            "No foreground component detected."
        )

    # Ignore background label 0
    components = []

    for label in range(1, count):

        area = stats[label, cv2.CC_STAT_AREA]

        x = stats[label, cv2.CC_STAT_LEFT]
        y = stats[label, cv2.CC_STAT_TOP]
        w = stats[label, cv2.CC_STAT_WIDTH]
        h = stats[label, cv2.CC_STAT_HEIGHT]

        components.append(
            (label, area, x, y, w, h)
        )

    components.sort(
        key=lambda x: x[1],
        reverse=True
    )

    print("\nDetected components:")

    for i, component in enumerate(components[:10]):

        label, area, x, y, w, h = component

        print(
            f"{i}: label={label}, "
            f"area={area}, "
            f"bbox=({x},{y},{w},{h})"
        )

    # ---------------------------------------------------------
    # Keep the largest meaningful foreground component
    # ---------------------------------------------------------

    selected_label = components[0][0]

    clean = np.where(
        labels == selected_label,
        255,
        0
    ).astype(np.uint8)

    # ---------------------------------------------------------
    # Slight erosion to remove uncertain boundary pixels
    # ---------------------------------------------------------

    erosion_kernel = np.ones((3, 3), np.uint8)

    clean = cv2.erode(
        clean,
        erosion_kernel,
        iterations=1
    )

    final_pixels = int(np.count_nonzero(clean))

    print("\nSelected component:", selected_label)
    print("Final foreground pixels:", final_pixels)

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    Image.fromarray(clean).save(OUTPUT)

    print("\n" + "=" * 60)
    print("MASK REFINEMENT SUCCESS")
    print("=" * 60)

    print("Output:", OUTPUT.resolve())


if __name__ == "__main__":
    main()