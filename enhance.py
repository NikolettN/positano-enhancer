import argparse
from PIL import Image, ImageEnhance, ImageFilter

def enhance_pro_image(input_path):
    image = Image.open(input_path)

    image = ImageEnhance.Contrast(image).enhance(1.6)
    image = ImageEnhance.Sharpness(image).enhance(1.5)

    image = ImageEnhance.Color(image).enhance(1.5)

    image = image.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))

    image = image.point(lambda p: min(255, int(p * 1.05)))

    return image

def main():
    parser = argparse.ArgumentParser(description="Pro Positano enhancer")
    parser.add_argument('--input', required=True, help="Bemeneti kép fájl")
    parser.add_argument('--output', required=True, help="Kimeneti kép fájl")
    args = parser.parse_args()

    enhanced_image = enhance_pro_image(args.input)

    enhanced_image.save(args.output)
    print(f"Kész: {args.output}")

if __name__ == "__main__":
    main()