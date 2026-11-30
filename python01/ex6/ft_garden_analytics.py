#!/usr/bin/env python3

class Plant:
    _name: str
    _plant_age: int
    _plant_height: float

    class _Stats:
        def __init__(self) -> None:
            self.grow_count: int = 0
            self.age_count: int = 0
            self.show_count: int = 0

        def display(self) -> None:
            print(
                f"Stats: {self.grow_count} grow, {self.age_count} age, "
                f"{self.show_count} show"
            )

    def __init__(self, in_name: str, in_height: float, in_age: int) -> None:
        self._name = in_name
        self._plant_height = in_height
        self._plant_age = in_age
        self._stats = Plant._Stats()

    @staticmethod
    def check_year_old(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show(self) -> None:
        print(
            f"{self._name}: {self._plant_height:.1f}cm, "
            f"{self._plant_age} days old")
        self._stats.show_count += 1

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

    def grow(self) -> None:
        self.set_height(round(self._plant_height + 8, 1))
        self._stats.grow_count += 1

    def age(self) -> None:
        self.set_age(self._plant_age + 1)
        self._stats.age_count += 1


class Seed(Flower):
    _seeds: int

    def __init__(
        self,
        in_name: str,
        in_height: float,
        in_age: int,
        in_color: str
    ) -> None:
        super().__init__(in_name, in_height, in_age, in_color)
        self._seeds: int = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def bloom(self) -> None:
        super().bloom()
        self._seeds += 1

    def grow(self) -> None:
        self.set_height(round(self._plant_height + 30, 1))
        self._stats.grow_count += 1

    def age(self) -> None:
        self.set_age(self._plant_age + 20)
        self._stats.age_count += 1


class Tree(Plant):
    _trunk_diameter: float
    _stats: "Tree._TreeStats"

    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count: int = 0

        def display(self) -> None:
            print(
                f"Stats: {self.grow_count} grow, {self.age_count} age, "
                f"{self.show_count} show")
            print(f"{self.shade_count} shade")

    def __init__(
        self,
        in_name: str,
        in_height: float,
        in_age: int,
        in_trunk_diameter: float
    ) -> None:
        super().__init__(in_name, in_height, in_age)
        self._stats = Tree._TreeStats()
        self._trunk_diameter = in_trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._plant_height:.1f}cm long and {self._trunk_diameter:.1f}"
            f"cm wide.")
        self._stats.shade_count += 1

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
        self.set_height(round(self._plant_height + 0.8, 1))
        self._nutritional_value += 1

    def age(self) -> None:
        self.set_age(self._plant_age + 1)
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


def statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_year_old(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_year_old(400)}")
    print()
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    statistics(rose)

    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    statistics(oak)

    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    for _ in range(42):
        sunflower.bloom()
    sunflower.show()
    statistics(sunflower)

    print()
    print("=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    statistics(unknown)
