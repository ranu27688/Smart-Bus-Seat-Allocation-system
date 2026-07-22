import tkinter as tk
from tkinter import PhotoImage
import subprocess
import sys
import time


# ---------------- FUNCTIONS ---------------- #

def open_scanner():
    subprocess.Popen([sys.executable, "scanner.py"])


def open_admin():
    subprocess.Popen([sys.executable, "admin.py"])


def open_bus_layout():
    subprocess.Popen([sys.executable, "bus_layout.py"])


def update_time():
    current_time = time.strftime("%d %B %Y   |   %I:%M:%S %p")
    time_label.config(text=current_time)
    root.after(1000, update_time)


# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()
root.title("Smart Bus Seat Allocation System")
root.geometry("1100x780")
root.configure(bg="#F4F6F8")
root.resizable(False, False)

# ---------------- HEADER ---------------- #

header = tk.Frame(root, bg="#0B3C5D", height=90)
header.pack(fill="x")

try:
    logo = PhotoImage(file="assets/buslogo-design.png")
    logo = logo.subsample(7, 7)

    logo_label = tk.Label(header, image=logo, bg="#0B3C5D")
    logo_label.place(x=20, y=10)

except:
    pass

title = tk.Label(
    header,
    text="SMART BUS SEAT ALLOCATION SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#0B3C5D",
    fg="white"
)
title.pack(pady=25)

# ---------------- LEFT PANEL ---------------- #

left = tk.Frame(root, bg="white", bd=2, relief="ridge")
left.place(x=30, y=120, width=470, height=500)

tk.Label(
    left,
    text="WELCOME",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#0B3C5D"
).pack(pady=20)

tk.Label(
    left,
    text="QR Based Smart Bus Management System",
    font=("Arial", 13),
    bg="white",
    fg="gray"
).pack()

features = [
    "✔ QR Code Based Seat Allocation",
    "✔ Voice Announcement",
    "✔ Live Bus Layout",
    "✔ Admin Dashboard",
    "✔ SQLite Database",
    "✔ Automatic Seat Management"
]

for item in features:
    tk.Label(
        left,
        text=item,
        anchor="w",
        font=("Arial", 12),
        bg="white"
    ).pack(fill="x", padx=30, pady=8)

# ---------------- RIGHT PANEL ---------------- #

right = tk.Frame(root, bg="white", bd=2, relief="ridge")
right.place(x=560, y=120, width=500, height=560)

tk.Label(
    right,
    text="MENU",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#0B3C5D"
).pack(pady=20)

scan_btn = tk.Button(
    right,
    text="📷 Scan Bus Pass",
    font=("Arial", 15, "bold"),
    bg="#212121",
    fg="white",
    width=22,
    height=2,
    command=open_scanner
)
scan_btn.pack(pady=10)

layout_btn = tk.Button(
    right,
    text="💺 Bus Layout",
    font=("Arial", 15, "bold"),
    bg="#1565C0",
    fg="white",
    width=22,
    height=2,
    command=open_bus_layout
)
layout_btn.pack(pady=10)

admin_btn = tk.Button(
    right,
    text="👨‍💼 Admin Login",
    font=("Arial", 15, "bold"),
    bg="#2E7D32",
    fg="white",
    width=22,
    height=2,
    command=open_admin
)
admin_btn.pack(pady=10)

exit_btn = tk.Button(
    right,
    text="🚪 Exit",
    font=("Arial", 15, "bold"),
    bg="#C62828",
    fg="white",
    width=22,
    height=2,
    command=root.destroy
)
exit_btn.pack(pady=10)

# ---------------- BUS INFO ---------------- #

info = tk.LabelFrame(
    right,
    text="Bus Information",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#0B3C5D"
)
info.pack(pady=20, fill="x", padx=20)

tk.Label(info, text="Bus Capacity : 30", bg="white",
         font=("Arial", 11)).pack(anchor="w", padx=10, pady=2)

tk.Label(info, text="Driver Seat : 1", bg="white",
         font=("Arial", 11)).pack(anchor="w", padx=10, pady=2)

tk.Label(info, text="Passenger Seats : 29", bg="white",
         font=("Arial", 11)).pack(anchor="w", padx=10, pady=2)

tk.Label(info, text="Students : 25", bg="white",
         font=("Arial", 11)).pack(anchor="w", padx=10, pady=2)

tk.Label(info, text="Faculty : 4", bg="white",
         font=("Arial", 11)).pack(anchor="w", padx=10, pady=2)

# ---------------- FOOTER ---------------- #

footer = tk.Frame(root, bg="#0B3C5D", height=40)
footer.pack(side="bottom", fill="x")

time_label = tk.Label(
    footer,
    text="",
    font=("Arial", 11),
    bg="#0B3C5D",
    fg="white"
)
time_label.pack(pady=8)

update_time()

root.mainloop()