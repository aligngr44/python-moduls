import random


def gen_player_achievements() -> set[str]:
    achievements = [
        "First Steps",
        "Boss Slayer",
        "Treasure Hunter",
        "Speed Runner",
        "Master Explorer",
        "Collector Supreme",
        "Untouchable",
        "World Savior",
        "Crafting Genius",
        "Strategist",
        "Survivor",
        "Sharp Mind",
        "Hidden Path Finder",
        "Lucky Player"
    ]
    k = random.randint(2, 9)
    return set(random.sample(achievements, k))


def main() -> None:
    print("=== Achievement Tracker System ===")

    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}\n")
    all_ach = alice.union(bob).union(charlie).union(dylan)
    print(f"All distinct achievements: {all_ach}\n")
    players = [("Alice", alice), ("Bob", bob),
               ("Charlie", charlie), ("Dylan", dylan)]
    cmn = alice.intersection(bob).intersection(charlie).intersection(dylan)
    print(f"Common achievements: {cmn}\n")
    for name, player_set in players:
        others: set[str] = set()
        for other_name, other_set in players:
            if other_name != name:
                others = others.union(other_set)
        only_player = player_set.difference(others)
        print(f"Only {name} has: {only_player}")
    print()
    for name, player_set in players:
        missing = all_ach.difference(player_set)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
