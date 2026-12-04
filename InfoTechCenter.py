
import tkinter as tk
from datetime import datetime
import random

def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")
    root.geometry("800x480")
    root.configure(bg="#0a0a0a")
    root.resizable(False, False)

    # ---------- Time Greeting ----------
    hour = datetime.now().hour
    if 5 <= hour < 12:
        time_greeting = "Good Morning"
    elif 12 <= hour < 18:
        time_greeting = "Good Afternoon"
    else:
        time_greeting = "Good Evening"

    # ---------- Main Frames ----------
    diagnostic_frame = tk.Frame(root, bg="#0a0a0a")
    name_frame = tk.Frame(root, bg="#0a0a0a")

    # ---------- Diagnostic Screen ----------
    diagnostic_frame.pack(fill="both", expand=True)

    tk.Label(
        diagnostic_frame,
        text="VEHICLE SYSTEM CHECK",
        font=("Helvetica", 26, "bold"),
        fg="#00aaff",
        bg="#0a0a0a"
    ).pack(pady=(20, 5))

    tk.Label(
        diagnostic_frame,
        text="Checking vehicle systems...",
        font=("Helvetica", 13),
        fg="#aaaaaa",
        bg="#0a0a0a"
    ).pack(pady=5)

    # Simulated sensor readings.
    # Replace these with real sensor readings when hardware
    # is connected. These values are NOT actual vehicle checks.
    sensors = {
        "Engine Temperature": "Normal",
        "Oil Pressure": "Normal",
        "Battery Voltage": "Normal",
        "Tire Pressure": "Normal",
        "Brake System": "Normal",
        "Coolant Level": "Normal",
        "Seatbelt Sensor": "Normal"
    }

    sensor_labels = {}

    sensor_container = tk.Frame(
        diagnostic_frame,
        bg="#0a0a0a"
    )
    sensor_container.pack(pady=10)

    for sensor in sensors:
        row = tk.Frame(sensor_container, bg="#0a0a0a")
        row.pack(fill="x", pady=3)

        tk.Label(
            row,
            text=sensor,
            font=("Helvetica", 13),
            fg="white",
            bg="#0a0a0a",
            width=25,
            anchor="w"
        ).pack(side="left")

        status = tk.Label(
            row,
            text="WAITING...",
            font=("Helvetica", 12, "bold"),
            fg="#ffaa00",
            bg="#0a0a0a",
            width=15
        )
        status.pack(side="right")

        sensor_labels[sensor] = status

    # ---------- Progress Bar ----------
    progress = tk.Canvas(
        diagnostic_frame,
        width=400,
        height=12,
        bg="#222222",
        highlightthickness=0
    )
    progress.pack(pady=12)

    progress_bar = progress.create_rectangle(
        0, 0, 0, 12,
        fill="#00aaff",
        outline=""
    )

    continue_btn = tk.Button(
        diagnostic_frame,
        text="Continue",
        font=("Helvetica", 13, "bold"),
        bg="#00aaff",
        fg="black",
        relief="flat",
        padx=30,
        pady=7,
        state="disabled",
        command=lambda: show_name_screen()
    )
    continue_btn.pack(pady=8)

    # ---------- Run Sensor Checks ----------
    sensor_names = list(sensors.keys())
    current_sensor = 0

    def check_sensor():
        nonlocal current_sensor

        if current_sensor < len(sensor_names):
            sensor = sensor_names[current_sensor]

            # Simulated sensor result
            # All checks pass in this demonstration.
            result = "PASS"

            sensor_labels[sensor].config(
                text=result,
                fg="#00ff88"
            )

            current_sensor += 1

            progress.coords(
                progress_bar,
                0, 0,
                400 * current_sensor / len(sensor_names),
                12
            )

            root.after(600, check_sensor)

        else:
            tk.Label(
                diagnostic_frame,
                text="ALL SYSTEMS CHECKED",
                font=("Helvetica", 13, "bold"),
                fg="#00ff88",
                bg="#0a0a0a"
            ).pack(pady=3)

            continue_btn.config(state="normal")

    # ---------- Driver Name Screen ----------
    def show_name_screen():
        diagnostic_frame.pack_forget()
        name_frame.pack(fill="both", expand=True)

    tk.Label(
        name_frame,
        text="Welcome Aboard",
        font=("Helvetica", 30),
        fg="#888888",
        bg="#0a0a0a"
    ).pack(pady=(35, 15))

    tk.Label(
        name_frame,
        text="Driver name:",
        font=("Helvetica", 15),
        fg="#cccccc",
        bg="#0a0a0a"
    ).pack()

    name_entry = tk.Entry(
        name_frame,
        font=("Helvetica", 18),
        width=16,
        justify="center",
        bg="#1a1a1a",
        fg="white",
        insertbackground="white",
        relief="flat"
    )
    name_entry.pack(pady=10)

    welcome_label = tk.Label(
        name_frame,
        text="",
        font=("Helvetica", 30, "bold"),
        fg="white",
        bg="#0a0a0a"
    )
    welcome_label.pack(expand=True)

    sub_label = tk.Label(
        name_frame,
        text="",
        font=("Helvetica", 14),
        fg="#aaaaaa",
        bg="#0a0a0a"
    )
    sub_label.pack(pady=10)

    # ---------- Date and Time ----------
    datetime_label = tk.Label(
        name_frame,
        text="",
        font=("Helvetica", 12),
        fg="#00aaff",
        bg="#0a0a0a"
    )
    datetime_label.pack(pady=10)

    def update_datetime():
        now = datetime.now()
        datetime_label.config(
            text=now.strftime("%A, %B %d  •  %I:%M %p")
        )
        root.after(1000, update_datetime)

    update_datetime()

    # ---------- Welcome Animation ----------
    def type_text(label, full_text, index=0):
        if index <= len(full_text):
            label.config(text=full_text[:index])
            root.after(
                60,
                type_text,
                label,
                full_text,
                index + 1
            )

    def start_welcome(event=None):
        name = name_entry.get().strip()

        if not name:
            name = "Driver"

        name_entry.pack_forget()
        name_frame.winfo_children()[1].pack_forget()

        main_message = f"{time_greeting},\n{name}!"

        type_text(welcome_label, main_message)

        sub_label.config(
            text="Vehicle systems checked • Have a safe journey"
        )

    tk.Button(
        name_frame,
        text="Start",
        font=("Helvetica", 13, "bold"),
        bg="#00aaff",
        fg="black",
        relief="flat",
        padx=30,
        pady=7,
        command=start_welcome
    ).pack(pady=10)

    name_entry.bind("<Return>", start_welcome)

    # Begin diagnostics
    root.after(1000, check_sensor)

    root.mainloop()


if __name__ == "__main__":
    create_welcome_screen()
