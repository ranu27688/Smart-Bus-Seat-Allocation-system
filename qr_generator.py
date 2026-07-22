import sqlite3
import qrcode
import os

# Create folder if it doesn't exist
if not os.path.exists("qrcodes"):
    os.makedirs("qrcodes")

# Connect to database
conn = sqlite3.connect("smart_bus.db")
cursor = conn.cursor()

# Get all passengers
cursor.execute("SELECT id, name, role, qr_code FROM passengers")
passengers = cursor.fetchall()

# Generate QR Codes
for passenger in passengers:
    passenger_id, name, role, qr = passenger

    data = f"""
ID:{passenger_id}
NAME:{name}
ROLE:{role}
QR:{qr}
"""

    img = qrcode.make(data)

    img.save(f"qrcodes/{qr}.png")

    print(f"✅ {qr}.png Created")

conn.close()

print("\n🎉 All QR Codes Generated Successfully!")