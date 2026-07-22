import tkinter as tk
from tkinter import filedialog, messagebox
import cv2

from seat import allocate_seat
from voice import speak


def scan_image():

    file_path = filedialog.askopenfilename(
        title="Select QR Image",
        filetypes=[
            ("PNG Files", "*.png"),
            ("JPEG Files", "*.jpg"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    image = cv2.imread(file_path)

    detector = cv2.QRCodeDetector()

    data, points, _ = detector.detectAndDecode(image)

    if not data:
        messagebox.showerror("Error", "No QR Code Found!")
        return

    print("QR Data:")
    print(data)

    # -------- Extract QR:QR102 from multiline text --------
    qr_code = None

    lines = data.splitlines()

    for line in lines:
        if line.startswith("QR:"):
            qr_code = line.replace("QR:", "").strip()
            break

    if qr_code is None:
        messagebox.showerror("Error", "QR Code format is invalid!")
        return

    print("Extracted QR:", qr_code)

    result = allocate_seat(qr_code)

    if result["status"] == "success":

        speak(result["name"], result["seat"])

        messagebox.showinfo(
            "Seat Allocated",
            f"Passenger : {result['name']}\nSeat Number : {result['seat']}"
        )

    elif result["status"] == "already":

        messagebox.showinfo(
            "Already Allocated",
            f"{result['name']} already has Seat {result['seat']}"
        )

    elif result["status"] == "full":

        messagebox.showerror(
            "Bus Full",
            "Bus is Full!"
        )

    else:

        messagebox.showerror(
            "Error",
            result["message"])


root = tk.Tk()
root.title("Smart Bus QR Scanner")
root.geometry("450x300")
root.configure(bg="white")

title = tk.Label(
    root,
    text="SMART BUS QR SCANNER",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#0B3C5D"
)
title.pack(pady=20)

scan_btn = tk.Button(
    root,
    text="Scan QR Image",
    font=("Arial", 14, "bold"),
    bg="#0B3C5D",
    fg="white",
    width=20,
    command=scan_image
)
scan_btn.pack(pady=30)

exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=15,
    command=root.destroy
)
exit_btn.pack(pady=10)

root.mainloop()