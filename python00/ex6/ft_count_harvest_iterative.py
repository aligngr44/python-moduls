def ft_count_harvest_iterative() -> None:
    day = int(input("Days until harvest: "))
    for days in range(1, day + 1):
        print(f"Day {days}")
    print("Harvest time!")

