import sqlite3
from tkinter import messagebox


def allocate_seat(qr_code):

    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id,name,role,seat FROM passengers WHERE qr_code=?",
        (qr_code,)
    )

    passenger = cursor.fetchone()

    if passenger is None:
        conn.close()
        return {
            "status": "invalid",
            "message": "Invalid QR Code!"
        }

    passenger_id, name, role, current_seat = passenger

    # Already has seat
    if current_seat != 0:
        conn.close()
        return {
            "status": "already",
            "name": name,
            "seat": current_seat,
            "message": f"{name} already has Seat {current_seat}"
        }

    # Find next available seat (2-30)
    for seat in range(2, 31):

        cursor.execute(
            "SELECT * FROM passengers WHERE seat=?",
            (seat,)
        )

        if cursor.fetchone() is None:

            cursor.execute(
                "UPDATE passengers SET seat=? WHERE qr_code=?",
                (seat, qr_code)
            )

            conn.commit()
            conn.close()

            return {
                "status": "success",
                "name": name,
                "seat": seat,
                "message": f"{name} allocated Seat {seat}"
            }

    conn.close()

    return {
        "status": "full",
        "message": "Bus Full!"
    }


if __name__ == "__main__":

    print(allocate_seat("QR101"))