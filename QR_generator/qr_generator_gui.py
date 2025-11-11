import qrcode
from datetime import datetime

def generate_qr():
    print("🔲 Welcome to the QR Code Generator!")
    data = input("Enter text or URL to generate QR: ").strip()

    if not data:
        print("❌ No input provided!")
        return

    # File name includes timestamp to avoid overwriting
    file_name = f"QR_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    # Create and save the image
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_name)

    print(f"✅ QR code generated successfully and saved as: {file_name}")
    img.show()

# Run
if __name__ == "__main__":
    generate_qr()
