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
        fg="#00ff88",
        bg="#0a0a0a"
    )
    datetime_label.pack(pady=(20, 5))

    def update_datetime():
        now = datetime.now()
        # Example format: Thursday, December 03  •  01:57 PM
        formatted = now.strftime("%A, %B %d  •  %I:%M %p")
        datetime_label.config(text=formatted)
        root.after(1000, update_datetime)  # update every second

    update_datetime()  # start the clock

    # ---------- Title ----------
    title = tk.Label(
        root,
        text="Welcome to the vehicle",
        font=("Helvetica", 18),
        fg="#888888",
        bg="#0a0a0a"
    )
    title.pack(pady=(15, 10))

    # ---------- Name input section ----------
    input_frame = tk.Frame(root, bg="#0a0a0a")
    input_frame.pack(pady=15)

    name_label = tk.Label(
        input_frame,
        text="Passenger name:",
        font=("Helvetica", 16),
        fg="#cccccc",
        bg="#0a0a0a"
    )
    name_label.pack()

    name_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 20),
        width=18,
        justify="center",
        bg="#1a1a1a",
        fg="white",
        insertbackground="white",
        relief="flat",
        highlightthickness=2,
        highlightbackground="#333333",
        highlightcolor="#00ff88"
    )
    name_entry.pack(pady=12)
    name_entry.focus()

    # ---------- Welcome text (animated) ----------
    welcome_label = tk.Label(
        root,
        text="",
        font=("Helvetica", 36, "bold"),
        fg="#ffffff",
        bg="#0a0a0a",
        justify="center"
    )
    welcome_label.pack(expand=True)

    sub_label = tk.Label(
        root,
        text="",
        font=("Helvetica", 16),
        fg="#aaaaaa",
        bg="#0a0a0a"
    )
    sub_label.pack(pady=(0, 30))

    # ---------- Typing animation ----------
    def type_text(label, full_text, index=0, delay=60):
        if index <= len(full_text):
            label.config(text=full_text[:index])
            root.after(delay, type_text, label, full_text, index + 1, delay)

    def start_welcome(event=None):
        name = name_entry.get().strip()
        if not name:
            name = "Passenger"

        input_frame.pack_forget()

        main_message = f"{time_greeting},\n{name}!"
        secondary = "Have a safe and pleasant journey"

        type_text(welcome_label, main_message, delay=70)
        root.after(len(main_message) * 70 + 400, lambda: sub_label.config(text=secondary))

    # ---------- Continue button ----------
    continue_btn = tk.Button(
        input_frame,
        text="Continue",
        font=("Helvetica", 14, "bold"),
        bg="#00ff88",
        fg="#000000",
        activebackground="#00cc6a",
        activeforeground="#000000",
        relief="flat",
        padx=30,
        pady=8,
        command=start_welcome
    )
    continue_btn.pack(pady=15)

    name_entry.bind("<Return>", start_welcome)

    root.mainloop()

if __name__ == "__main__":
    create_welcome_screen()