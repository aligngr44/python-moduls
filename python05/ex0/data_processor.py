from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[str] = []
        self._count: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        value = self._storage.pop(0)
        count = self._count
        self._count += 1
        return (count, value)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(isinstance(x, (int, float)) for x in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            self._storage.extend(str(x) for x in data)
        else:
            self._storage.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            self._storage.extend(data)
        else:
            self._storage.append(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        def is_valid_log(d: Any) -> bool:
            return isinstance(d, dict) and all(
                isinstance(k, str) and isinstance(v, str) for k, v in d.items()
            )

        if is_valid_log(data):
            return True
        if isinstance(data, list):
            return all(is_valid_log(x) for x in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for d in data:
                self._storage.append(f"{d['log_level']}: {d['log_message']}")
        else:
            self._storage.append(f"{data['log_level']}: {data['log_message']}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")

    print("Testing Numeric Processor...")
    n = NumericProcessor()
    print(f" Trying to validate input '42': {n.validate(42)}")
    print(f" Trying to validate input 'Hello': {n.validate('Hello')}")

    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        n.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")

    numeric_data: list[int | float] = [1, 2, 3, 4, 5]
    n.ingest(numeric_data)
    print(f"Processing data: {numeric_data}")
    print("Extracting 3 values...")
    for i in range(3):
        index, value = n.output()
        print(f"Numeric value {index}: {value}")

    print()

    print("Testing Text Processor...")
    t = TextProcessor()
    print(f"Trying to validate input '42': {t.validate(42)}")
    text_data = ["Hello", "Nexus", "World"]
    t.ingest(text_data)
    print(f"Processing data: {text_data}")
    print("Extracting 1 value...")
    index, value = t.output()
    print(f"Text value {index}: {value}")

    print()

    print("Testing Log Processor...")
    log_p = LogProcessor()
    print(f"Trying to validate input 'Hello': {log_p.validate('Hello')}")
    log_data: list[dict[str, str]] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    log_p.ingest(log_data)
    print(f"Processing data: {log_data}")
    print("Extracting 2 values...")
    for i in range(2):
        key, value = log_p.output()
        print(f"Log entry {key}: {value}")
