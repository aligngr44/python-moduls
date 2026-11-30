import random


def main() -> None:
    names: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    temp = [i for i in names if i == i.capitalize()]
    player = [i.capitalize() for i in names]

    print(f"Initial list of players: {names}")
    print(f"New list with all names capitalized: {player}")
    print(f"New list of capitalized names only: {temp}")

    scores = {name: random.randint(0, 1000) for name in player}
    print(f"Score dict: {scores}")
    value = [scores[name] for name in scores]
    average = sum(value) / len(value)
    print(f"Score average is {round(average, 2)}")

    high = {name: scores[name] for name in scores if scores[name] > average}
    print(f"High scores: {high}")


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    main()
