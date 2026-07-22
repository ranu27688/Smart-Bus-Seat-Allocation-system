import sqlite3

def create_database():
    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    # Create Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS passengers(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        role TEXT NOT NULL,
        qr_code TEXT UNIQUE,
        seat INTEGER DEFAULT 0
    )
    """)

    # Check if data already exists
    cursor.execute("SELECT COUNT(*) FROM passengers")
    count = cursor.fetchone()[0]

    if count == 0:

        # ---------------- Students ----------------
        students = [
            (101, "Rahul Sharma", "Student", "QR101"),
            (102, "Priya Verma", "Student", "QR102"),
            (103, "Aman Patel", "Student", "QR103"),
            (104, "Sneha Singh", "Student", "QR104"),
            (105, "Rohit Gupta", "Student", "QR105"),
            (106, "Neha Jain", "Student", "QR106"),
            (107, "Aditya Yadav", "Student", "QR107"),
            (108, "Pooja Mishra", "Student", "QR108"),
            (109, "Karan Joshi", "Student", "QR109"),
            (110, "Anjali Verma", "Student", "QR110"),
            (111, "Vikas Sharma", "Student", "QR111"),
            (112, "Simran Kaur", "Student", "QR112"),
            (113, "Harsh Dubey", "Student", "QR113"),
            (114, "Komal Patel", "Student", "QR114"),
            (115, "Nikhil Jain", "Student", "QR115"),
            (116, "Sakshi Gupta", "Student", "QR116"),
            (117, "Ayush Singh", "Student", "QR117"),
            (118, "Riya Sharma", "Student", "QR118"),
            (119, "Mohit Yadav", "Student", "QR119"),
            (120, "Muskan Patel", "Student", "QR120"),
            (121, "Deepak Verma", "Student", "QR121"),
            (122, "Nisha Gupta", "Student", "QR122"),
            (123, "Raj Patel", "Student", "QR123"),
            (124, "Khushi Sharma", "Student", "QR124"),
            (125, "Arjun Singh", "Student", "QR125")
        ]

        # ---------------- Faculty ----------------
        faculty = [
            (201, "Dr. Mehta", "Faculty", "QR201"),
            (202, "Prof. Sharma", "Faculty", "QR202"),
            (203, "Dr. Verma", "Faculty", "QR203"),
            (204, "Prof. Patel", "Faculty", "QR204")
        ]

        cursor.executemany(
            "INSERT INTO passengers(id,name,role,qr_code) VALUES(?,?,?,?)",
            students
        )

        cursor.executemany(
            "INSERT INTO passengers(id,name,role,qr_code) VALUES(?,?,?,?)",
            faculty
        )

        print("✅ Database Created Successfully!")

    conn.commit()
    conn.close()


# Run once
if __name__ == "__main__":
    create_database()