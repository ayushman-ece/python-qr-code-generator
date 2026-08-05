import qrcode
data = "Code with Toushif"
qr = qrcode.make(data)
qr.save("qrcode.png")

print("qr code created successfully")