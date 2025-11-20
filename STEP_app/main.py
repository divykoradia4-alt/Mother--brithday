import qrcode

# 🔗 Replace this with your actual local IP + port
url = "http://192.168.1.8:5500"

img = qrcode.make(url)
img.save("step_app_qr.png")

print("✅ QR Code saved as step_app_qr.png")
print(f"Scan this URL on your phone: {url}")
