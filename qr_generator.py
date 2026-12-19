import qrcode
import os

# Input from the user
data = input("Enter text or URL: ")

# Generate QR code
qr = qrcode.make(data)

# Display the QR code
qr.show()

# Ask whether the user wants to save
choice = input("Do you want to save this QR code? (yes/no): ")

if choice.lower() == "yes":
    filename = input("Enter file name: ")
    file_format = input("Choose format (png/jpg): ").lower()

    if file_format == "png":
        filename = filename + ".png"
        qr.save(filename, format="PNG")

    elif file_format == "jpg":
        filename = filename + ".jpg"
        qr.convert("RGB").save(filename, format="JPEG")

    else:
        print("Invalid file format!")

    if file_format in ["png", "jpg"]:
        print("QR code saved successfully!")
        print("Location:", os.path.abspath(filename))

else:
    print("QR code was not saved.")
