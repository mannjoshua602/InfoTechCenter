class FuelTank:
    def __init__(self, capacity_liters=50.0, current_liters=None):
        """
        capacity_liters : size of the tank
        current_liters  : how much fuel is currently in the tank
        """
        self.capacity = capacity_liters
        self.current = current_liters if current_liters is not None else capacity_liters
        self.consumption_rate = 0.08   # liters per kilometer (example value)

    def add_fuel(self, liters):
        """Refuel the tank. Returns how much was actually added."""
        space_left = self.capacity - self.current
        added = min(liters, space_left)
        self.current += added
        return added

    def consume(self, distance_km):
        """
        Consume fuel for a given distance.
        Returns True if the trip was possible, False if you ran out of fuel.
        """
        needed = distance_km * self.consumption_rate
        if needed > self.current:
            self.current = 0
            return False
        self.current -= needed
        return True

    def level_percent(self):
        """Return fuel level as a percentage (0–100)."""
        return (self.current / self.capacity) * 100

    def range_remaining(self):
        """Estimated remaining range in kilometers."""
        if self.consumption_rate == 0:
            return float('inf')
        return self.current / self.consumption_rate

    def status(self):
        """Nice printable status for a dashboard."""
        percent = self.level_percent()
        remaining = self.range_remaining()
        return (
            f"Fuel: {self.current:.1f} L / {self.capacity:.0f} L "
            f"({percent:.0f}%)  |  Est. range: {remaining:.0f} km"
        )


# ---------- Example usage ----------
if __name__ == "__main__":
    tank = FuelTank(capacity_liters=55, current_liters=40)

    print(tank.status())
    print()

    # Drive 120 km
    success = tank.consume(120)
    print("Drove 120 km →", "OK" if success else "Ran out of fuel!")
    print(tank.status())
    print()

    # Refuel 20 liters
    added = tank.add_fuel(20)
    print(f"Added {added:.1f} liters")
    print(tank.status())