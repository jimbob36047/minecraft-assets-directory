from pathlib import Path
import sys

subfolders = [
    "atlases",
    "blockstates",
    "equipment",
    "font",
    "items",
    "lang",
    "models/block",
    "models/item",
    "particles",
    "post_effect",
    "resourcepacks",
    "shaders/core",
    "shaders/include",
    "shaders/post",
    "sounds",
    "texts",
    "textures/block",
    "textures/colormap",
    "textures/effect",
    "textures/entity",
    "textures/enviroment",
    "textures/font",
    "textures/gui",
    "textures/item",
    "textures/map",
    "textures/misc",
    "textures/mob_effect",
    "textures/painting",
    "textures/palettes",
    "textures/particle",
    "textures/trims",
    "waypoint_style",
]

if len(sys.argv) > 1:
    namespace = sys.argv[1]
    base_dir = Path(namespace)

    for folder in subfolders:
        (base_dir / folder).mkdir(parents=True, exist_ok=True)

else:
    print("Usage: python mc_asset_dir.py <namespace>")