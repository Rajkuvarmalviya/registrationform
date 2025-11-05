# generate_qr.py
import qrcode

url = "https://registration2025.streamlit.app/"
qr = qrcode.make(url)
qr.save("registration_form_qr.png")
print("✅ QR code saved as registration_form_qr.png")
