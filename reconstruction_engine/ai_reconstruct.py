from pathlib import Path
import subprocess
import sys
import shutil


ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"

CLEAN_INPUT = OUTPUTS / "car_ai_input.png"
FINAL_GLB = OUTPUTS / "omni3d_model.glb"


def run_step(title, command):
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)

    result = subprocess.run(command)

    if result.returncode != 0:
        raise RuntimeError(
            f"Step failed: {title}"
        )


def main():

    if len(sys.argv) < 2:
        print()
        print("Usage:")
        print("python ai_reconstruct.py <image>")
        print()
        print("Example:")
        print("python ai_reconstruct.py test_image.jpg")
        sys.exit(1)

    image = Path(sys.argv[1])

    if not image.exists():
        raise FileNotFoundError(
            f"Input image not found: {image.resolve()}"
        )

    OUTPUTS.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 60)
    print("OMNI3D AI 3D RECONSTRUCTION")
    print("=" * 60)

    print()
    print("Input:")
    print(image.resolve())

    # ---------------------------------------------------------
    # STEP 1
    # ---------------------------------------------------------

    # clean_object_image.py currently expects
    # test_image.jpg, so create/update that working input.

    working_image = ROOT / "test_image.jpg"

    if image.resolve() != working_image.resolve():
        shutil.copy2(
            image,
            working_image
        )

    run_step(
        "STEP 1 — PREPARE AI INPUT",
        [
            sys.executable,
            "clean_object_image.py"
        ]
    )

    if not CLEAN_INPUT.exists():
        raise RuntimeError(
            "AI input was not generated."
        )

    # ---------------------------------------------------------
    # STEP 2
    # ---------------------------------------------------------

    run_step(
        "STEP 2 — GENERATE AI 3D MODEL",
        [
            sys.executable,
            "generate_fal_3d.py"
        ]
    )

    # ---------------------------------------------------------
    # STEP 3
    # ---------------------------------------------------------

    run_step(
        "STEP 3 — DOWNLOAD AI ASSETS",
        [
            sys.executable,
            "download_fal_assets.py"
        ]
    )

    # ---------------------------------------------------------
    # STEP 4
    # ---------------------------------------------------------

    run_step(
        "STEP 4 — CONVERT AI MODEL TO GLB",
        [
            sys.executable,
            "convert_fal_obj_to_glb.py"
        ]
    )

    generated_glb = OUTPUTS / "car_ai_final.glb"

    if not generated_glb.exists():
        raise RuntimeError(
            "AI GLB was not generated."
        )

    # ---------------------------------------------------------
    # STEP 5
    # ---------------------------------------------------------

    shutil.copy2(
        generated_glb,
        FINAL_GLB
    )

    # ---------------------------------------------------------
    # VALIDATE GLB
    # ---------------------------------------------------------

    data = FINAL_GLB.read_bytes()

    if data[:4] != b"glTF":
        raise RuntimeError(
            "Generated file is not a valid binary GLB."
        )

    print()
    print("=" * 60)
    print("OMNI3D AI 3D RECONSTRUCTION SUCCESS")
    print("=" * 60)

    print()
    print("Input:")
    print(image.resolve())

    print()
    print("AI Input:")
    print(CLEAN_INPUT.resolve())

    print()
    print("Final 3D Model:")
    print(FINAL_GLB.resolve())

    print()
    print(
        "GLB Size:",
        f"{len(data):,}",
        "bytes"
    )

    print()
    print("GLB Header:", data[:4])

    print()
    print("READY FOR OMNI3D VIEWER")


if __name__ == "__main__":
    main()