from pathlib import Path
from typing import Any
import os
import urllib.request

import fal_client

from .base import ReconstructionEngine


TRIPO_MODEL = "tripo3d/h3.1/image-to-3d"


class CloudReconstructionEngine(ReconstructionEngine):

    def reconstruct(
        self,
        input_path: Path,
        output_dir: Path,
        options: dict[str, Any]
    ) -> dict[str, Any]:

        input_path = Path(input_path)
        output_dir = Path(output_dir)

        if not input_path.exists():
            raise ValueError(
                f"Input file does not exist: {input_path}"
            )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        if not os.getenv("FAL_KEY"):
            raise ValueError(
                "FAL_KEY environment variable is not configured."
            )

        print("=" * 60)
        print("OMNI3D CLOUD RECONSTRUCTION")
        print("=" * 60)

        print(f"Input: {input_path}")
        print(f"Provider: Tripo H3.1")
        print(f"Model: {TRIPO_MODEL}")

        # --------------------------------------------------
        # 1. Upload input image to fal CDN
        # --------------------------------------------------

        print()
        print("Uploading input image to FAL...")

        image_url = fal_client.upload_file(
            str(input_path)
        )

        print(f"Uploaded: {image_url}")

        # --------------------------------------------------
        # 2. Generate 3D model
        # --------------------------------------------------

        print()
        print("Generating 3D model with Tripo H3.1...")

        texture_enabled = options.get(
            "generate_texture",
            True
        )

        arguments = {
            "image_url": image_url,
            "texture": texture_enabled,
            "pbr": texture_enabled
        }

        result = fal_client.subscribe(
            TRIPO_MODEL,
            arguments=arguments,
            with_logs=True
        )

        print()
        print("Tripo generation completed.")

        # --------------------------------------------------
        # 3. Extract GLB URL
        # --------------------------------------------------

        model_url = None

        if isinstance(result, dict):

            model_mesh = result.get("model_mesh")

            if isinstance(model_mesh, dict):
                model_url = model_mesh.get("url")

            if not model_url:

                model_urls = result.get(
                    "model_urls",
                    {}
                )

                if isinstance(model_urls, dict):

                    glb = model_urls.get("glb")

                    if isinstance(glb, dict):
                        model_url = glb.get("url")

        if not model_url:
            raise ValueError(
                "Tripo completed but no GLB model URL was returned."
            )

        print(f"Generated model URL: {model_url}")

        # --------------------------------------------------
        # 4. Download GLB into project output directory
        # --------------------------------------------------

        output_file = output_dir / "model.glb"

        print()
        print("Downloading GLB...")
        print(f"Output: {output_file}")

        urllib.request.urlretrieve(
            model_url,
            output_file
        )

        if not output_file.exists():
            raise ValueError(
                "GLB download failed."
            )

        file_size = output_file.stat().st_size

        if file_size == 0:
            raise ValueError(
                "Downloaded GLB is empty."
            )

        # --------------------------------------------------
        # 5. Verify GLB header
        # --------------------------------------------------

        with output_file.open("rb") as file:
            header = file.read(4)

        if header != b"glTF":
            raise ValueError(
                f"Invalid GLB file. Header: {header!r}"
            )

        # --------------------------------------------------
        # 6. Download preview if available
        # --------------------------------------------------

        preview_file = None

        if isinstance(result, dict):

            rendered_image = result.get(
                "rendered_image"
            )

            if isinstance(rendered_image, dict):

                preview_url = rendered_image.get("url")

                if preview_url:

                    preview_file = (
                        output_dir / "preview.png"
                    )

                    try:
                        urllib.request.urlretrieve(
                            preview_url,
                            preview_file
                        )
                    except Exception as error:
                        print(
                            f"Preview download failed: {error}"
                        )
                        preview_file = None

        print()
        print("=" * 60)
        print("OMNI3D TRIPO RECONSTRUCTION SUCCESS")
        print("=" * 60)

        return {
            "status": "completed",
            "provider": "tripo",
            "model": TRIPO_MODEL,
            "format": "glb",
            "file": str(output_file),
            "size_bytes": file_size,
            "preview": (
                str(preview_file)
                if preview_file
                else None
            )
        }