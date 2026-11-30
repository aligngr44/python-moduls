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
        print(f"File '{file_name}' closed.\n")
        print("Transform data:")
        line: list[str] = x.splitlines()
        x_add = [i + "#" for i in line]
        result = "\n".join(x_add)
        print("---\n")
        print(f"{result}\n")
        print("---")
        f.close()
        print("Enter new file name (or empty): ", end="", flush=True)
        add = sys.stdin.readline().strip()
        if add == "":
            print("Not saving data.")
        else:
            try:
                f_new = open(add, "w")
                f_new.write(result + "\n")
                f_new.close()
                print(f"Saving data to '{add}'")
                print(f"Data saved in file '{add}'.")
            except OSError as e:
                sys.stderr.write(f"[STDERR] Error opening file '{add}': {e}\n")
                print("Data not saved.")

    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_name}': {e}\n")


if __name__ == "__main__":
    main()
