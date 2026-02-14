import argparse
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

def load_image(path):
    # Use binary read + imdecode to handle Unicode paths on Windows
    try:
        with open(path, 'rb') as f:
            data = f.read()
        arr = np.frombuffer(data, dtype=np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_UNCHANGED)
    except Exception:
        img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if img is None:
        raise FileNotFoundError(f"Image not found: {path}")
    return img


def ensure_same_size(a, b):
    if a.shape == b.shape:
        return a, b
    # Resize b to a's size
    h, w = a.shape[:2]
    b_resized = cv2.resize(b, (w, h), interpolation=cv2.INTER_AREA)
    return a, b_resized


def to_display(img):
    # Convert BGR to RGB for matplotlib if image has 3 channels
    if img.ndim == 3 and img.shape[2] == 3:
        return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img


def compute_operations(img1, img2):
    img1, img2 = ensure_same_size(img1, img2)
    diff = cv2.absdiff(img1, img2)
    inter = cv2.bitwise_and(img1, img2)
    sub = cv2.subtract(img1, img2)
    return diff, inter, sub


def save_images(out_dir, base_name, diff, inter, sub):
    os.makedirs(out_dir, exist_ok=True)
    diff_path = os.path.join(out_dir, f"{base_name}_difference.png")
    inter_path = os.path.join(out_dir, f"{base_name}_intersection.png")
    sub_path = os.path.join(out_dir, f"{base_name}_subtraction.png")
    cv2.imwrite(diff_path, diff)
    cv2.imwrite(inter_path, inter)
    cv2.imwrite(sub_path, sub)
    return diff_path, inter_path, sub_path


def show_images(diff, inter, sub):
    imgs = [diff, inter, sub]
    titles = ["Difference (absdiff)", "Intersection (bitwise_and)", "Subtraction (img1 - img2)"]
    plt.figure(figsize=(12, 4))
    for i, im in enumerate(imgs, 1):
        plt.subplot(1, 3, i)
        disp = to_display(im)
        if disp.ndim == 2:
            plt.imshow(disp, cmap="gray")
        else:
            plt.imshow(disp)
        plt.title(titles[i-1])
        plt.axis('off')
    plt.tight_layout()
    plt.show()


def find_image_file(basename):
    # Try various common extensions and plain name
    exts = ["", ".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"]
    cwd = os.getcwd()
    for e in exts:
        candidate = os.path.join(cwd, basename + e)
        if os.path.isfile(candidate):
            return candidate
    return None


def main():
    parser = argparse.ArgumentParser(description="Compute difference, intersection and subtraction between two images")
    parser.add_argument("--img1", required=False, help="Path to first image (defaults to ./image1.png or similar)")
    parser.add_argument("--img2", required=False, help="Path to second image (defaults to ./image2.png or similar)")
    parser.add_argument("--out-dir", default="outputs", help="Directory to save results")
    parser.add_argument("--base-name", default="result", help="Base name for saved files")
    parser.add_argument("--show", action="store_true", help="Show results interactively")
    args = parser.parse_args()

    img1_path = args.img1
    img2_path = args.img2

    if not img1_path:
        found = find_image_file("image1")
        if found:
            img1_path = found
        else:
            raise FileNotFoundError("--img1 not provided and no 'image1' file found in current directory")

    if not img2_path:
        found = find_image_file("image2")
        if found:
            img2_path = found
        else:
            raise FileNotFoundError("--img2 not provided and no 'image2' file found in current directory")

    img1 = load_image(img1_path)
    img2 = load_image(img2_path)

    diff, inter, sub = compute_operations(img1, img2)

    saved = save_images(args.out_dir, args.base_name, diff, inter, sub)
    print("Saved:")
    for p in saved:
        print(" -", p)

    if args.show:
        show_images(diff, inter, sub)


if __name__ == "__main__":
    main()
