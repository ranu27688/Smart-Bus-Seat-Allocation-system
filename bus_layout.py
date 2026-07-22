import tkinter as tk
import sqlite3


# -------------------------
# Get occupied seats
# -------------------------
def get_occupied_seats():
    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    cursor.execute("SELECT seat FROM passengers WHERE seat > 0")
    seats = [row[0] for row in cursor.fetchall()]

    conn.close()
    return seats


# -------------------------
# Refresh Layout
# -------------------------
def refresh():

    occupied = get_occupied_seats()

    driver.config(bg="skyblue")

    seat_no = 2
    occupied_count = len(occupied)
    available_count = 29 - occupied_count

    occupied_label.config(text=f"Occupied Seats : {occupied_count}")
    available_label.config(text=f"Available Seats : {available_count}")

    for btn in seat_buttons:

        if seat_no in occupied:
            btn.config(bg="#E53935", fg="white")
        else:
            btn.config(bg="#4CAF50", fg="white")

        btn.config(text=f"{seat_no}")

        seat_no += 1

    root.after(2000, refresh)


# -------------------------
# Window
# -------------------------
root = tk.Tk()
root.title("Smart Bus Layout")
root.geometry("700x820")
root.configure(bg="white")
root.resizable(False, False)

title = tk.Label(
    root,
    text="SMART BUS LAYOUT",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#0d3b66"
)
title.pack(pady=15)


# -------------------------
# Statistics
# -------------------------
stats = tk.Frame(root, bg="white")
stats.pack()

occupied_label = tk.Label(
    stats,
    text="Occupied Seats : 0",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="red"
)
occupied_label.grid(row=0, column=0, padx=20)

available_label = tk.Label(
    stats,
    text="Available Seats : 29",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="green"
)
available_label.grid(row=0, column=1, padx=20)


# -------------------------
# Legend
# -------------------------
legend = tk.Frame(root, bg="white")
legend.pack(pady=10)

tk.Label(legend, text="🟩 Available", bg="white",
         font=("Arial", 11)).grid(row=0, column=0, padx=10)

tk.Label(legend, text="🟥 Occupied", bg="white",
         font=("Arial", 11)).grid(row=0, column=1, padx=10)

tk.Label(legend, text="🟦 Driver", bg="white",
         font=("Arial", 11)).grid(row=0, column=2, padx=10)


# -------------------------
# Driver
# -------------------------
driver = tk.Button(
    root,
    text="Driver\n1",
    width=14,
    height=3,
    bg="skyblue",
    font=("Arial", 11, "bold")
)

driver.pack(pady=15)


# -------------------------
# Bus Seats
# -------------------------
frame = tk.Frame(
    root,
    bg="#F5F5F5",
    bd=2,
    relief="ridge"
)
frame.pack(pady=10)

seat_buttons = []

seat = 2

for r in range(15):

    left = tk.Button(
        frame,
        width=10,
        height=3,
        font=("Arial", 10, "bold")
    )
    left.grid(row=r, column=0, padx=20, pady=8)
    seat_buttons.append(left)

    seat += 1

    if seat <= 30:

        right = tk.Button(
            frame,
            width=10,
            height=3,
            font=("Arial", 10, "bold")
        )
        right.grid(row=r, column=1, padx=20, pady=8)
        seat_buttons.append(right)

        seat += 1


# -------------------------
# Close Button
# -------------------------
close_btn = tk.Button(
    root,
    text="Close",
    command=root.destroy,
    bg="#0d3b66",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
)
close_btn.pack(pady=20)


refresh()

root.mainloop()