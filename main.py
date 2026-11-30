# Entry program for a make.fun one-line contest.
LINE = "Dipping hot fries in a cold milkshake is not chaos: salt sharpens the sweet, the heat melts the shake into a sauce, and crisp-meets-creamy is the whole point. It is a duet, not an accident."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
