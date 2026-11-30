import sys


def pars(args: list[str]) -> dict[str, int]:
    inv: dict[str, int] = {}
    for i in args:
        if ":" not in i:
            print(f"Error - invalid parameter '{i}'")
            continue
        arg: list[str] = i.split(":")
        if len(arg) != 2:
            print(f"Error - invalid parameter '{i}'")
            continue
        try:
            item = arg[0]
            quantity = int(arg[1])
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
            continue
        if item in inv:
            print(f"Redundant item '{item}' - discarding")
            continue
        inv[item] = quantity
    return inv


def main() -> None:
    inv = pars(sys.argv[1:])
    if not inv:
        print("Empty inventory!")
        return
    item: list[str] = list(inv.keys())
    value: list[int] = list(inv.values())
    total = sum(value)
    print(f"Got inventory: {inv}")
    print(f"Item list: {item}")
    print(f"Total quantity of the {len(value)} items: {total}")
    for i in item:
        percentage = round(inv[i] / total * 100, 1)
        print(f"Item {i} represents {percentage}%")

    big = item[0]
    small = item[0]

    for i in inv:
        if inv[i] > inv[big]:
            big = i
        if inv[i] < inv[small]:
            small = i
    print(
        f"Item most abundant: {big} "
        f"with quantity {inv[big]}"
    )
    print(
        f"Item least abundant: {small} "
        f"with quantity {inv[small]}"
    )
    inv.update({"magic_item": 1})
    print(f"Updated inventory: {inv}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    main()
