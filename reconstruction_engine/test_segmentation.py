from pathlib import Path

from segmentation import ObjectSegmenter


INPUT = Path("test_image.jpg")

OUTPUT_DIR = Path("outputs")

SEGMENTED = OUTPUT_DIR / "segmented.png"
MASK = OUTPUT_DIR / "object_mask.png"


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 60)
    print("OMNI3D OBJECT SEGMENTATION TEST")
    print("=" * 60)

    segmenter = ObjectSegmenter(
        model_name="u2net"
    )

    segmenter.segment(
        INPUT,
        SEGMENTED,
        MASK
    )

    print()
    print("=" * 60)
    print("SEGMENTATION SUCCESS")
    print("=" * 60)

    print(f"Segmented image: {SEGMENTED.resolve()}")
    print(f"Mask:            {MASK.resolve()}")


if __name__ == "__main__":
    main()