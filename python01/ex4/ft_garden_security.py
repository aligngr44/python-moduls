#!/usr/bin/env python3

class Plant:
    _name: str
    _plant_age: int
    _plant_height: float

    def show(self) -> None:
        print(
            f"{self._name}: {self._plant_height:.1f}cm, "
            f"{self._plant_age} days old"
        )

    def __init__(self, in_name: str, in_height: float, in_age: int) -> None:
        self._name = in_name
        self._plant_height = in_height
        self._plant_age = in_age

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._plant_age = new_age
            print(f"Age updated: {self._plant_age} days")

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._plant_height = new_height
            print(f"Height updated: {self._plant_height}cm")

    def get_height(self) -> float:
        return (self._plant_height)

    def get_age(self) -> int:
        return (self._plant_age)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    print("Current state: ", end="")
    rose.show()
