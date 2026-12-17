"""Last cookie excuse entry: writes the entry text to /output/entry.txt."""

# One line, under the 120-character gate.
ENTRY = "I ate the last cookie at 11:58 to beat Santa's midnight deadline; the crumbs on my sweater confessed. My fault."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
