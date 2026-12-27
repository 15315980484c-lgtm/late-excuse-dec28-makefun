"""Write the one-line late-reply excuse to the entry output."""

LINE = (
    "Sorry I'm late: I rehearsed this reply 6 times in the shower, "
    "took a bow for the shampoo bottles, then forgot I never actually sent it."
)


def main() -> None:
    """Write LINE to /output/entry.txt, falling back to a local copy."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
