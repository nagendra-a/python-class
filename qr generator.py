import QRcode

data="https://google.com"
img=QRcode.make(data)
img.save ("my_qrcode .png")
print("QR code generated successfully")
