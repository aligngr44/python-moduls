import typing
import sys


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    file_name: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")

    f: typing.IO[str]
    try:
        f = open(file_name, "r")
        x = f.read()
        print("---\n")
        print(f"{x}\n")
        print("---")
        f.close()
        print(f"File '{file_name}' closed.")
    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")


if __name__ == "__main__":
    main()
