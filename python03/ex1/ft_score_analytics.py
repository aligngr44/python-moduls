import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    scores: list[int] = []
    i = 1
    while i < len(sys.argv):
        try:
            scores += [int(sys.argv[i])]
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
        i += 1
    if len(scores) == 0:
        print(f"No scores provided. Usage: python3 "
              f"{sys.argv[0]} <score1> <score2> ...")
    else:
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores) / len(scores):.1f}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    main()
