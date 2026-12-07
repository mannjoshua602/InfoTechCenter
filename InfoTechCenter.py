
import tkinter as tk
import math

def create_fuel_screen():
    root = tk.Tk()
    root.title("Car Fuel Screen")
    root.geometry("800x480")
    root.configure(bg="#0a0a0a")
    root.resizable(False, False)

    # Title
    tk.Label(
        root,
        text="FUEL STATUS",
        font=("Helvetica", 24, "bold"),
        fg="#00aaff",
        bg="#0a0a0a"
    ).pack(pady=15)

    fuel_level = 75
    miles_remaining = 285

    # Gauge canvas
    gauge = tk.Canvas(
        root,
        width=500,
        height=280,
        bg="#0a0a0a",
        highlightthickness=0
    )
    gauge.pack()

    center_x = 250
    center_y = 245
    radius = 175

    # Background semicircle
    gauge.create_arc(
        center_x - radius,
        center_y - radius,
        center_x + radius,
        center_y + radius,
        start=0,
        extent=180,
        style="arc",
        outline="#333333",
        width=22
    )

    # Fuel level arc
    gauge.create_arc(
        center_x - radius,
        center_y - radius,
        center_x + radius,
        center_y + radius,
        start=180,
        extent=180 * fuel_level / 100,
        style="arc",
        outline="#00aaff",
        width=22
    )

    # Gauge markings
    for i in range(0, 11):
        angle = math.radians(180 - (i * 18))

        x1 = center_x + 155 * math.cos(angle)
        y1 = center_y - 155 * math.sin(angle)

        x2 = center_x + 170 * math.cos(angle)
        y2 = center_y - 170 * math.sin(angle)

        gauge.create_line(
            x1, y1, x2, y2,
            fill="white",
            width=2
        )

    # E and F labels
    gauge.create_text(
        65, 245,
        text="E",
        fill="white",
        font=("Helvetica", 17, "bold")
    )

    gauge.create_text(
        435, 245,
        text="F",
        fill="white",
        font=("Helvetica", 17, "bold")
    )

    # Fuel percentage
    gauge.create_text(
        center_x, 185,
        text=f"{fuel_level}%",
        fill="white",
        font=("Helvetica", 36, "bold")
    )

    gauge.create_text(
        center_x, 220,
        text="FUEL LEVEL",
        fill="#888888",
        font=("Helvetica", 11)
    )

    # Needle
    needle_angle = math.radians(180 - (fuel_level * 1.8))

    needle_length = 135

    needle_x = center_x + needle_length * math.cos(needle_angle)
    needle_y = center_y - needle_length * math.sin(needle_angle)

    gauge.create_line(
        center_x, center_y,
        needle_x, needle_y,
        fill="#ffffff",
        width=4,
        arrow=tk.LAST
    )

    # Needle center
    gauge.create_oval(
        center_x - 8,
        center_y - 8,
        center_x + 8,
        center_y + 8,
        fill="#00aaff",
        outline=""
    )

    # Miles remaining
    tk.Label(
        root,
        text=f"{miles_remaining} Miles Remaining",
        font=("Helvetica", 20, "bold"),
        fg="white",
        bg="#0a0a0a"
    ).pack(pady=5)

    # Fuel warning
    if fuel_level <= 20:
        warning = "LOW FUEL - PLEASE REFUEL"
        warning_color = "#ff3333"
    else:
        warning = "FUEL LEVEL NORMAL"
        warning_color = "#00cc66"

    tk.Label(
        root,
        text=warning,
        font=("Helvetica", 13, "bold"),
        fg=warning_color,
        bg="#0a0a0a"
    ).pack(pady=5)

    root.mainloop()


create_fuel_screen()
