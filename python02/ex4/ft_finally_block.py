class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering: {plant_name} [OK]")

    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plant: list[str]) -> None:
    print("Testing valid plants...")
    try:
        print("Opening watering system")
        for test in plant:
            water_plant(test)
    except PlantError as e:
        print(f"Caught PlantError: Invalid plant name to water: {e}")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print()
    test_watering_system(["Tomato", "lettuce"])
    print()
    print("Cleanup always happens, even with errors")
