
import tkinter as tk

def create_fuel_screen():
    root = tk.Tk()
    root.title("Car Fuel Screen")
    root.geometry("800x480")
    root.configure(bg="#0a0a0a")
    root.resizable(False, False)

    # Title
    title = tk.Label(
        root,
        text="FUEL STATUS",
        font=("Helvetica", 24, "bold"),
        fg="#00aaff",
        bg="#0a0a0a"
    )
    title.pack(pady=20)

    # Fuel level
    fuel_level = 75
    miles_remaining = 285

    fuel_label = tk.Label(
        root,
        text=f"{fuel_level}%",
        font=("Helvetica", 48, "bold"),
        fg="white",
        bg="#0a0a0a"
    )
    fuel_label.pack(pady=5)

    tk.Label(
        root,
        text="CURRENT FUEL LEVEL",
        font=("Helvetica", 12),
        fg="#888888",
        bg="#0a0a0a"
    ).pack()

    # Fuel gauge
    gauge = tk.Canvas(
        root,
        width=500,
        height=35,
        bg="#0a0a0a",
        highlightthickness=0
    )
    gauge.pack(pady=20)

    gauge.create_rectangle(
        0, 0, 500, 30,
        fill="#333333",
        outline=""
    )

    gauge.create_rectangle(
        0, 0, fuel_level * 5, 30,
        fill="#00aaff",
        outline=""
    )

    # Empty and full labels
    tk.Label(
        root,
        text="E",
        font=("Helvetica", 14, "bold"),
        fg="white",
        bg="#0a0a0a"
    ).place(x=145, y=245)

    tk.Label(
        root,
        text="F",
        font=("Helvetica", 14, "bold"),
        fg="white",
        bg="#0a0a0a"
    ).place(x=640, y=245)

    # Estimated range
    tk.Label(
        root,
        text=f"{miles_remaining} Miles Remaining",
        font=("Helvetica", 22, "bold"),
        fg="white",
        bg="#0a0a0a"
    ).pack(pady=25)

    # Fuel warning
    if fuel_level <= 20:
        warning_text = "LOW FUEL - PLEASE REFUEL"
        warning_color = "#ff3333"
    else:
        warning_text = "FUEL LEVEL NORMAL"
        warning_color = "#00cc66"

    tk.Label(
        root,
        text=warning_text,
        font=("Helvetica", 14, "bold"),
        fg=warning_color,
        bg="#0a0a0a"
    ).pack(pady=10)

    root.mainloop()


create_fuel_screen()
