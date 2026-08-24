from pathlib import Path

from ai3d.provider import AI3DProvider


INPUT_IMAGE = Path(
    "outputs/car_ai_input.png"
)

OUTPUT_MODEL = Path(
    "outputs/car_ai_model.glb"
)


class DemoProvider(AI3DProvider):

    def generate(
        self,
        image_path: Path,
        output_path: Path
    ) -> Path:

        raise NotImplementedError(
            "AI 3D provider is not connected yet."
        )


def main():

    print("=" * 60)
    print("OMNI3D AI 3D ENGINE TEST")
    print("=" * 60)

    if not INPUT_IMAGE.exists():

        raise FileNotFoundError(
            f"Input image not found: "
            f"{INPUT_IMAGE.resolve()}"
        )

    print()
    print("AI input:")
    print(INPUT_IMAGE.resolve())

    print()
    print("Output:")
    print(OUTPUT_MODEL.resolve())

    print()
    print("Input verified successfully.")

    print()
    print(
        "Next stage: connect remote AI 3D provider."
    )


if __name__ == "__main__":
    main()