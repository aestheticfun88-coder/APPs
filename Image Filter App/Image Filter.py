from PIL import Image, ImageFilter, ImageEnhance
import os

def apply_filters(image_path):
    # Check if file exists
    if not os.path.exists(image_path):
        print("❌ File not found! Please check the path.")
        return

    # Open image
    img = Image.open(image_path)
    print(f"✅ Loaded image: {image_path}")

    # Menu
    print("""
    🎨 Choose a filter to apply:
    1. Grayscale
    2. Blur
    3. Sharpen
    4. Edge Enhance
    5. Brightness Boost
    6. Contrast Boost
    7. Sepia
    8. Exit
    """)

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        img = img.convert("L")
    elif choice == "2":
        img = img.filter(ImageFilter.BLUR)
    elif choice == "3":
        img = img.filter(ImageFilter.SHARPEN)
    elif choice == "4":
        img = img.filter(ImageFilter.EDGE_ENHANCE)
    elif choice == "5":
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(1.5)
    elif choice == "6":
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.8)
    elif choice == "7":
        # Apply sepia tone
        sepia = []
        for r in range(256):
            for g in range(256):
                for b in range(256):
                    tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                    tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                    tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                    sepia.append((min(255, tr), min(255, tg), min(255, tb)))
        img = img.convert("RGB")
        width, height = img.size
        pixels = img.load()
        for x in range(width):
            for y in range(height):
                r, g, b = img.getpixel((x, y))
                tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                pixels[x, y] = (min(255, tr), min(255, tg), min(255, tb))
    elif choice == "8":
        print("👋 Exiting...")
        return
    else:
        print("❌ Invalid choice!")
        return

    # Save result
    new_path = "filtered_image.jpg"
    img.save(new_path)
    print(f"✅ Filter applied! Saved as {new_path}")
    img.show()


# Run
if __name__ == "__main__":
    path = input("Enter image path: ")
    apply_filters(path)
