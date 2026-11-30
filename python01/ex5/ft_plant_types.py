#!/usr/bin/env python3

class Plant:
    _name: str
    _plant_age: int
    _plant_height: float

    def __init__(self, in_name: str, in_height: float, in_age: int) -> None:
        self._name = in_name
        self._plant_height = in_height
        self._plant_age = in_age

    def show(self) -> None:
        print(
            f"{self._name}: {self._plant_height:.1f}cm, "
            f"{self._plant_age} days old")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._plant_age = new_age

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._plant_height = new_height

    def get_height(self) -> float:
        return self._plant_height

    def get_age(self) -> int:
        return self._plant_age

    def grow(self) -> None:
        self.set_height(round(self._plant_height + 0.5, 1))

    def age(self) -> None:
        self.set_age(self._plant_age + 1)


class Flower(Plant):
    _color: str

    def __init__(
        self,
        in_name: str,
        in_height: float,
        in_age: int,
        in_color: str
    ) -> None:
        super().__init__(in_name, in_height, in_age)
        self._color = in_color
        self._bloomed: bool = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    _trunk_diameter: float

    def __init__(
        self,
        in_name: str,
        in_height: float,
        in_age: int,
        in_trunk_diameter: float
    ) -> None:
        super().__init__(in_name, in_height, in_age)
        self._trunk_diameter = in_trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._plant_height:.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    _harvest_season: str
    _nutritional_value: int

    def __init__(
        self,
        in_name: str,
        in_height: float,
        in_age: int,
        in_harvest_season: str
    ) -> None:
        super().__init__(in_name, in_height, in_age)
        self._harvest_season = in_harvest_season
        self._nutritional_value = 0

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 1

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":

    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
