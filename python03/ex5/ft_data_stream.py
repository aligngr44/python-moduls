import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    actions: list[str] = ["run", "eat", "sleep", "grab", "move",
                          "climb", "swim", "release", "use"]
    players: list[str] = ["alice", "bob", "charlie", "dylan"]
    while True:
        name = random.choice(players)
        act = random.choice(actions)
        yield (name, act)


def consume_event(
    dlt: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while len(dlt) > 0:
        i = random.randint(0, len(dlt) - 1)
        x = dlt[i]
        del dlt[i]
        yield x


def main() -> None:
    gen = gen_event()
    for i in range(1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    ten_event: list[tuple[str, str]] = []
    for i in range(10):
        ten_event += [next(gen)]
    print(f"Built list of {i + 1} events: {ten_event}")

    for event in consume_event(ten_event):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {ten_event}")


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    main()
