from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"

OBJ = OUTPUTS / "car_ai_model.obj"
MTL = OUTPUTS / "material.mtl"
TEXTURE = OUTPUTS / "texture_20250901.png"
GLB = OUTPUTS / "car_ai_final.glb"


def run_blender():
    print("=" * 60)
    print("OMNI3D FAL AI OBJ -> GLB CONVERSION")
    print("=" * 60)

    # Check files
    for path in [OBJ, MTL, TEXTURE]:
        if not path.exists():
            raise FileNotFoundError(
                f"Required file missing: {path}"
            )

        print(
            f"Found: {path.name} "
            f"({path.stat().st_size:,} bytes)"
        )

    # Find Blender
    blender_candidates = [
        r"C:\Program Files\Blender Foundation\Blender 4.3\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 4.1\blender.exe",
    ]

    blender = None

    for candidate in blender_candidates:
        if Path(candidate).exists():
            blender = candidate
            break

    if blender is None:
        raise FileNotFoundError(
            "Blender 4.x executable was not found."
        )

    print()
    print("Blender:")
    print(blender)

    # Create a small Blender-side script.
    blender_script = OUTPUTS / "_fal_obj_to_glb_blender.py"

    blender_code = f"""
import bpy
from pathlib import Path

OBJ = r"{OBJ}"
GLB = r"{GLB}"

print("=" * 60)
print("OMNI3D BLENDER AI MODEL IMPORT")
print("=" * 60)

# ---------------------------------------------------------
# Clear default scene
# ---------------------------------------------------------

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

print("Scene cleared.")

# ---------------------------------------------------------
# Import FAL OBJ
# ---------------------------------------------------------

print()
print("Importing FAL OBJ...")
print(OBJ)

bpy.ops.wm.obj_import(
    filepath=OBJ
)

# ---------------------------------------------------------
# Find imported meshes
# ---------------------------------------------------------

mesh_objects = [
    obj
    for obj in bpy.context.scene.objects
    if obj.type == "MESH"
]

print()
print("Imported mesh objects:", len(mesh_objects))

if not mesh_objects:
    raise RuntimeError(
        "No mesh objects were imported from the FAL OBJ."
    )

# ---------------------------------------------------------
# Select imported meshes
# ---------------------------------------------------------

bpy.ops.object.select_all(action="DESELECT")

for obj in mesh_objects:
    obj.select_set(True)

bpy.context.view_layer.objects.active = mesh_objects[0]

# ---------------------------------------------------------
# Recalculate normals
# ---------------------------------------------------------

print("Recalculating normals...")

for obj in mesh_objects:

    bpy.context.view_layer.objects.active = obj

    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")

# ---------------------------------------------------------
# Export GLB
# ---------------------------------------------------------

print()
print("Exporting binary GLB...")
print(GLB)

bpy.ops.export_scene.gltf(
    filepath=GLB,
    export_format="GLB",
    use_selection=True,
    export_apply=True,
    export_texcoords=True,
    export_normals=True,
    export_materials="EXPORT",
    export_image_format="AUTO",
    export_cameras=False,
    export_lights=False
)

print()
print("=" * 60)
print("BLENDER GLB EXPORT SUCCESS")
print("=" * 60)
print("Output:", GLB)

"""

    blender_script.write_text(
        blender_code,
        encoding="utf-8"
    )

    print()
    print("Starting Blender...")
    print()

    result = subprocess.run(
        [
            blender,
            "--background",
            "--python",
            str(blender_script)
        ]
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"Blender failed with exit code "
            f"{result.returncode}"
        )

    # Verify GLB
    if not GLB.exists():
        raise RuntimeError(
            "Blender finished, but car_ai_final.glb "
            "was not created."
        )

    data = GLB.read_bytes()
    header = data[:4]

    print()
    print("=" * 60)
    print("OMNI3D AI 3D CONVERSION COMPLETE")
    print("=" * 60)

    print()
    print("GLB:")
    print(GLB)

    print()
    print("Size:", f"{len(data):,}", "bytes")

    print()
    print("Header:", header)

    if header != b"glTF":
        raise RuntimeError(
            "Invalid GLB header. Expected b'glTF'."
        )

    print()
    print("VALID BINARY GLB CONFIRMED")
    print()
    print("File ready for Blender:")
    print(GLB)


def run_inside_blender():
    import bpy

    print("Running inside Blender.")


if __name__ == "__main__":

    # Normal Python execution
    if "bpy" not in sys.modules:
        run_blender()

    # This branch is not normally used because Blender
    # executes the generated internal script.
    else:
        run_inside_blender()