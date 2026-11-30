def garden_operations(operation_numbers: int) -> None:
    if operation_numbers == 0:
        int("abc")
    elif operation_numbers == 1:
        100 / 0
    elif operation_numbers == 2:
        open("/file0")
    elif operation_numbers == 3:
        "asd" + 1
    else:
        print("Operetion copmleted succesfully")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for number in range(5):
        print(f"Testing operation {number}...")

        try:
            garden_operations(number)
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
