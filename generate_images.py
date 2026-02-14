from PIL import Image, ImageDraw


def make_scene(shift=0):
    W, H = 512, 512
    img = Image.new("RGB", (W, H), (180, 220, 255))
    d = ImageDraw.Draw(img)

    # ground
    d.rectangle([0, 350, W, H], fill=(200, 230, 180))

    # tree trunk
    d.rectangle([80+shift, 120, 140+shift, 360], fill=(120, 70, 30))
    d.ellipse([40+shift, 40, 180+shift, 160], fill=(30, 130, 50))

    # rocks
    d.ellipse([300, 320, 380, 380], fill=(120, 120, 130))

    # fox body (orange)
    d.ellipse([200-shift, 250, 340-shift, 400], fill=(245, 150, 50))
    d.ellipse([230-shift, 200, 300-shift, 300], fill=(245, 150, 50))

    # belly
    d.ellipse([240-shift, 290, 290-shift, 360], fill=(255, 255, 255))

    # eyes
    d.ellipse([255-shift, 235, 265-shift, 245], fill=(0, 0, 0))
    d.ellipse([285-shift, 235, 295-shift, 245], fill=(0, 0, 0))

    return img


def main():
    img1 = make_scene(shift=0)
    img2 = make_scene(shift=8)
    img1.save("image1.png")
    img2.save("image2.png")
    print("Wrote image1.png and image2.png")


if __name__ == "__main__":
    main()
