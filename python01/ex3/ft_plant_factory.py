#!/usr/bin/env python3

class Plant:
    name: str
    plant_age: int
    plant_height: float

    def show(self) -> None:
        print(
            f"{self.name}: {self.plant_height:.1f}cm, {self.plant_age} "
            f"days old")

    def age(self) -> None:
        self.plant_age += 1

    def grow(self) -> None:
        self.plant_height = round(self.plant_height + 0.8, 1)

    def __init__(self, in_name: str, in_height: float, in_age: int) -> None:
        self.name = in_name
        self.plant_height = in_height
        self.plant_age = in_age


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25, 30)
    print("Created: ", end="")
    rose.show()
    oak = Plant("Oak", 200, 365)
    print("Created: ", end="")
    oak.show()
    cactus = Plant("Cactus", 5, 90)
    print("Created: ", end="")
    cactus.show()
    snf = Plant("Sunflower", 80, 45)
    print("Created: ", end="")
    snf.show()
    fern = Plant("Fern", 15, 120)
    print("Created: ", end="")
    fern.show()
