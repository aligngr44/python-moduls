from ex0 import FlameFactory, AquaFactory


def test() -> None:
    print("Testing factory")
    flame = FlameFactory()
    f = flame.create_base()
    print(f.describe())
    print(f.attack())
    f1 = flame.create_evolved()
    print(f1.describe())
    print(f1.attack(), "\n")

    aqua = AquaFactory()
    a = aqua.create_base()
    print(a.describe())
    print(a.attack())
    a1 = aqua.create_evolved()
    print(a1.describe())
    print(a1.attack(), "\n")


def battle() -> None:
    flame = FlameFactory()
    f = flame.create_base()
    aqua = AquaFactory()
    a = aqua.create_base()
    print("Testing battle")
    print(f.describe())
    print(" vs.")
    print(a.describe())
    print(" fight")
    print(f.attack())
    print(a.attack())


if __name__ == "__main__":
    test()
    battle()
