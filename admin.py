import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


# ---------------- DATABASE ---------------- #

def get_statistics():
    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM passengers")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM passengers WHERE seat>0")
    occupied = cursor.fetchone()[0]

    available = 29 - occupied

    conn.close()

    return total, occupied, available


def load_data(tree, keyword=""):

    for item in tree.get_children():
        tree.delete(item)

    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    if keyword == "":
        cursor.execute("""
        SELECT id,name,role,seat
        FROM passengers
        ORDER BY id
        """)
    else:
        cursor.execute("""
        SELECT id,name,role,seat
        FROM passengers
        WHERE name LIKE ? OR id LIKE ?
        ORDER BY id
        """, (f"%{keyword}%", f"%{keyword}%"))

    rows = cursor.fetchall()

    for row in rows:

        seat = row[3] if row[3] != 0 else "Not Allocated"

        tree.insert("", "end",
                    values=(row[0], row[1], row[2], seat))

    conn.close()


def reset_bus(tree):

    if not messagebox.askyesno("Confirm",
                               "Reset all allocated seats?"):
        return

    conn = sqlite3.connect("smart_bus.db")
    cursor = conn.cursor()

    cursor.execute("UPDATE passengers SET seat=0")

    conn.commit()
    conn.close()

    refresh(tree)

    messagebox.showinfo("Success",
                        "Bus Reset Successfully!")


def refresh(tree):

    total, occupied, available = get_statistics()

    total_lbl.config(text=f"Total : {total}")
    occupied_lbl.config(text=f"Occupied : {occupied}")
    available_lbl.config(text=f"Available : {available}")

    load_data(tree, search_entry.get())


# ---------------- DASHBOARD ---------------- #

def dashboard():

    login.destroy()

    global total_lbl
    global occupied_lbl
    global available_lbl
    global search_entry

    root = tk.Tk()
    root.title("Smart Bus Admin")
    root.geometry("1000x650")
    root.configure(bg="white")

    tk.Label(root,
             text="SMART BUS ADMIN DASHBOARD",
             font=("Arial",20,"bold"),
             bg="white",
             fg="#0B3C5D").pack(pady=15)

    stat = tk.Frame(root,bg="white")
    stat.pack()

    total_lbl=tk.Label(stat,font=("Arial",12,"bold"),bg="white")
    occupied_lbl=tk.Label(stat,font=("Arial",12,"bold"),bg="white")
    available_lbl=tk.Label(stat,font=("Arial",12,"bold"),bg="white")

    total_lbl.grid(row=0,column=0,padx=20)
    occupied_lbl.grid(row=0,column=1,padx=20)
    available_lbl.grid(row=0,column=2,padx=20)

    search_frame=tk.Frame(root,bg="white")
    search_frame.pack(pady=15)

    tk.Label(search_frame,
             text="Search",
             bg="white",
             font=("Arial",11)).pack(side="left")

    search_entry=tk.Entry(search_frame,width=30)
    search_entry.pack(side="left",padx=10)

    columns=("ID","Name","Role","Seat")

    tree=ttk.Treeview(root,
                      columns=columns,
                      show="headings",
                      height=18)

    for c in columns:
        tree.heading(c,text=c)
        tree.column(c,width=220,anchor="center")

    tree.pack()

    btn=tk.Frame(root,bg="white")
    btn.pack(pady=15)

    tk.Button(btn,
              text="Search",
              width=12,
              bg="#1E88E5",
              fg="white",
              command=lambda:load_data(tree,search_entry.get())
              ).grid(row=0,column=0,padx=8)

    tk.Button(btn,
              text="Refresh",
              width=12,
              bg="green",
              fg="white",
              command=lambda:refresh(tree)
              ).grid(row=0,column=1,padx=8)

    tk.Button(btn,
              text="Reset Bus",
              width=12,
              bg="red",
              fg="white",
              command=lambda:reset_bus(tree)
              ).grid(row=0,column=2,padx=8)

    tk.Button(btn,
              text="Logout",
              width=12,
              bg="#0B3C5D",
              fg="white",
              command=root.destroy
              ).grid(row=0,column=3,padx=8)

    refresh(tree)

    root.mainloop()


# ---------------- LOGIN ---------------- #

def login_check():

    if user.get()=="admin" and password.get()=="admin123":
        dashboard()
    else:
        messagebox.showerror("Error",
                             "Invalid Username or Password")


login=tk.Tk()
login.title("Admin Login")
login.geometry("400x320")
login.configure(bg="white")

tk.Label(login,
         text="SMART BUS ADMIN",
         font=("Arial",20,"bold"),
         bg="white",
         fg="#0B3C5D").pack(pady=20)

tk.Label(login,text="Username",bg="white").pack()

user=tk.Entry(login,width=30)
user.pack(pady=5)

tk.Label(login,text="Password",bg="white").pack()

password=tk.Entry(login,width=30,show="*")
password.pack(pady=5)

tk.Button(login,
          text="LOGIN",
          bg="#0B3C5D",
          fg="white",
          font=("Arial",12,"bold"),
          width=18,
          command=login_check).pack(pady=20)

login.mainloop()