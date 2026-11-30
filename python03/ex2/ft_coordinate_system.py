import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        msg = input("Enter new coordinates as floats in format 'x,y,z': ")
        data = msg.split(",")
        if len(data) != 3:
            print("Invalid syntax")
            continue
        try:
            for test in data:
                float(test)
        except ValueError as e:
            print(f"Error on parameter '{test}': {e}")
            continue
        x = float(data[0])
        y = float(data[1])
        z = float(data[2])
        return (x, y, z)


def calculate_distance(p1: tuple[float, float, float],
                       p2: tuple[float, float, float]) -> float:
    return (math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2 + (p2[2]-p1[2])**2))


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    result = calculate_distance(pos1, (0.0, 0.0, 0.0))
    print(f"Distance to center: {result:.4f}")
    print()
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    result2 = calculate_distance(pos1, pos2)
    print(f"Distance between the 2 sets of coordinates: {result2:.4f}")


if __name__ == "__main__":
    main()
