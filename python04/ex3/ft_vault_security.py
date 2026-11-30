def secure_archive(file: str, mode: str = "r", content: str | None = None
                   ) -> tuple[bool, str]:
    if mode not in ("r", "w"):
        return (False, "Invalid mode")
    if mode == "r":
        try:
            with open(file, mode) as f:
                text = f.read()
            return (True, text)
        except OSError as e:
            return (False, str(e))
    else:
        try:
            with open(file, mode) as f:
                f.write(content)
            return (True, 'Content successfully written to file')
        except OSError as e:
            return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("Using 'secure_archive' to read from a nonexistent file:")
    test = secure_archive("/not/existing/file", "r", None)
    print(f"{test}\n")
    print("Using 'secure_archive' to read from an inaccessible file:")
    test = secure_archive("/etc/master.passwd", "r", None)
    print(f"{test}\n")
    print("Using 'secure_archive' to read from a regular file:")
    test = secure_archive("test.txt", "r", None)
    print(f"{test}\n")
    print("Using 'secure_archive' to write previous content to a new file:")
    test = secure_archive("asd", "w", test[1])
    print(f"{test}\n")


if __name__ == "__main__":
    main()
