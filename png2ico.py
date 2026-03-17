from PIL import Image
import sys
import os


def png_to_ico(png_path, ico_path=None):
    if ico_path is None:
        ico_path = os.path.splitext(png_path)[0] + ".ico"

    img = Image.open(png_path)
    if img.mode != "RGBA":
        img = img.convert("RGBA")

    img = img.resize((256, 256), Image.LANCZOS)
    img.save(ico_path, format="ICO")
    print(f"已转换: {png_path} -> {ico_path}")
    return ico_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python png2ico.py <input.png> [output.ico]")
        sys.exit(1)

    png_path = sys.argv[1]
    ico_path = sys.argv[2] if len(sys.argv) > 2 else None
    png_to_ico(png_path, ico_path)
