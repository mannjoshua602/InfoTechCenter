import tkinter as tk
from datetime import datetime

def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")
    root.geometry("800x480")
    root.configure(bg="#0a0a0a")
    root.resizable(False, False)

    # ---------- Time-based greeting ----------
    hour = datetime.now().hour
    if 5 <= hour < 12:
        time_greeting = "Good Morning"
    elif 12 <= hour < 18:
        time_greeting = "Good Afternoon"
    else:
        time_greeting = "Good Evening"

    # ---------- Top bar: Date & Time ----------
    datetime_label = tk.Label(
        root,
        text="",
        font=("Helvetica", 14),
        fg="#00aaff",
        bg="#0a0a0a"
    )
    datetime_label.pack(pady=(15, 5))

    def update_datetime():
        now = datetime.now()
        formatted = now.strftime("%A, %B %d  •  %I:%M %p")
        datetime_label.config(text=formatted)
        root.after(1000, update_datetime)

    update_datetime()

    # ---------- Title ----------
    title = tk.Label(
        root,
        text="Welcome Aboard",
        font=("Helvetica", 30),
        fg="#888888",
        bg="#0a0a0a"
    )
    title.pack(pady=(10, 8))

    # ---------- Name input section ----------
    input_frame = tk.Frame(root, bg="#0a0a0a")
    input_frame.pack(pady=8)

    name_label = tk.Label(
        input_frame,
        text="Driver name:",
        font=("Helvetica", 15),
        fg="#cccccc",
        bg="#0a0a0a"
    )
    name_label.pack()

    name_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 18),
        width=16,
        justify="center",
        bg="#1a1a1a",
        fg="white",
        insertbackground="white",
        relief="flat",
        highlightthickness=2,
        highlightbackground="#333333",
        highlightcolor="#00aaff"
    )
    name_entry.pack(pady=8)
    name_entry.focus()

    # ---------- Seatbelt Section ----------
    seatbelt_frame = tk.Frame(root, bg="#0a0a0a")
    seatbelt_frame.pack(pady=12)

    seatbelt_status = tk.BooleanVar(value=False)  # starts as OFF

    seatbelt_label = tk.Label(
        seatbelt_frame,
        text="Seatbelt: OFF",
        font=("Helvetica", 16, "bold"),
        fg="#ff4444",                # red when off
        bg="#0a0a0a"
    )
    seatbelt_label.pack(pady=(0, 8))

    def toggle_seatbelt():
        if seatbelt_status.get():
            # Turn OFF
            seatbelt_status.set(False)
            seatbelt_label.config(text="Seatbelt: OFF", fg="#ff4444")
            seatbelt_btn.config(text="Buckle Seatbelt")
        else:
            # Turn ON → Green
            seatbelt_status.set(True)
            seatbelt_label.config(text="Seatbelt: ON", fg="#00ff88")  # ← green
            seatbelt_btn.config(text="Unbuckle Seatbelt")

    seatbelt_btn = tk.Button(
        seatbelt_frame,
        text="Buckle Seatbelt",
        font=("Helvetica", 12),
        bg="#1a1a1a",
        fg="white",
        activebackground="#333333",
        activeforeground="white",
        relief="flat",
        padx=18,
        pady=6,
        command=toggle_seatbelt
    )
    seatbelt_btn.pack()

    # ---------- Welcome text (animated) ----------
    welcome_label = tk.Label(
        root,
        text="",
        font=("Helvetica", 32, "bold"),
        fg="#ffffff",
        bg="#0a0a0a",
        justify="center"
    )
    welcome_label.pack(expand=True)

    sub_label = tk.Label(
        root,
        text="",
        font=("Helvetica", 15),
        fg="#aaaaaa",
        bg="#0a0a0a"
    )
    sub_label.pack(pady=(0, 20))

    # ---------- Typing animation ----------
    def type_text(label, full_text, index=0, delay=60):
        if index <= len(full_text):
            label.config(text=full_text[:index])
            root.after(delay, type_text, label, full_text, index + 1, delay)

    def start_welcome(event=None):
        name = name_entry.get().strip()
        if not name:
            name = "Driver"

        # Check seatbelt
        if not seatbelt_status.get():
            sub_label.config(text="Please buckle your seatbelt first!", fg="#ff4444")
            return

        # Everything is good → hide inputs and show welcome
        input_frame.pack_forget()
        seatbelt_frame.pack_forget()

        main_message = f"{time_greeting},\n{name}!"
        secondary = "Seatbelt secured • Have a safe journey"

        type_text(welcome_label, main_message, delay=70)
        root.after(len(main_message) * 70 + 400, lambda: sub_label.config(text=secondary, fg="#aaaaaa"))

    # ---------- Continue button ----------
    continue_btn = tk.Button(
        input_frame,
        text="Continue",
        font=("Helvetica", 13, "bold"),
        bg="#00aaff",
        fg="#000000",
        activebackground="#0088cc",
        activeforeground="#000000",
        relief="flat",
        padx=26,
        pady=7,
        command=start_welcome
    )
    continue_btn.pack(pady=10)

    name_entry.bind("<Return>", start_welcome)

    root.mainloop()

if __name__ == "__main__":
    create_welcome_screen()