#!/usr/bin/env python3

class Plant:
    name: str
    plant_age: int
    plant_height: float

    def show(self) -> None:
        print(f"{self.name}: {self.plant_height}cm, {self.plant_age} days old")

    def age(self) -> None:
        self.plant_age += 1

    def grow(self) -> None:
        self.plant_height = round(self.plant_height + 0.8, 1)


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant()
    rose.name = "Rose"
    rose.plant_age = 30
    rose.plant_height = 25.0

    rose.show()

    first_h = rose.plant_height

    for day in range(1, 8):
        rose.grow()
        rose.age()

        print(f"=== Day {day} ===")
        rose.show()

    total_h = round(rose.plant_height - first_h, 1)
    print(f"Growth this week: {total_h}cm")
