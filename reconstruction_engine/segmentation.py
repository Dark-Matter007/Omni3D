from pathlib import Path

from PIL import Image
from rembg import remove, new_session


class ObjectSegmenter:
    """
    Local AI object segmentation/background removal
    for Omni3D reconstruction.
    """

    def __init__(self, model_name="u2net"):
        print(f"Loading segmentation model: {model_name}")
        self.session = new_session(model_name)

    def segment(
        self,
        input_path: Path,
        output_path: Path,
        mask_path: Path,
    ):
        input_path = Path(input_path)
        output_path = Path(output_path)
        mask_path = Path(mask_path)

        if not input_path.exists():
            raise FileNotFoundError(
                f"Input image not found: {input_path}"
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        mask_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        print("Reading image...")

        image = Image.open(input_path).convert("RGBA")

        print(
            f"Image size: {image.width} x {image.height}"
        )

        print("Running object segmentation...")

        result = remove(
            image,
            session=self.session
        )

        result.save(output_path)

        print(
            f"Segmented image saved: "
            f"{output_path}"
        )

        print("Extracting object mask...")

        alpha = result.getchannel("A")

        alpha.save(mask_path)

        print(
            f"Object mask saved: "
            f"{mask_path}"
        )

        return result, alpha