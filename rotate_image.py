import argparse
from PIL import Image
import sys

def rotate_image(in_path: str, out_path: str, angle: float, expand: bool):
    try:
        img = Image.open(in_path)
    except Exception as e:
        print(f"Error opening '{in_path}': {e}", file=sys.stderr)
        raise

    rotated = img.rotate(angle, resample=Image.BICUBIC, expand=expand)

    try:
        rotated.save(out_path)
        print(f"Saved rotated image to: {out_path}")
    except Exception as e:
        print(f"Error saving '{out_path}': {e}", file=sys.stderr)
        raise

def main():
    parser = argparse.ArgumentParser(description="Rotate image using Pillow")
    parser.add_argument("input", help="Path to input image")
    parser.add_argument("--angle", type=float, default=0.0, help="Rotation angle in degrees (CCW). e.g. 90 or -45")
    parser.add_argument("--output", "-o", default="rotated.png", help="Path to save rotated image")
    parser.add_argument("--expand", action="store_true", help="Expand output image to hold entire rotated image")

    args = parser.parse_args()
    rotate_image(args.input, args.output, args.angle, args.expand)

if __name__ == "__main__":
    main()
