SEPARATOR = ";"


def readValues(filename: str) -> str:
    """Read integer values from a text file and return them joined by SEPARATOR."""
    values = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            stripped = line.strip()
            if stripped:
                values.append(stripped)
    return SEPARATOR.join(values)


def analyseValues(values: str) -> str:
    """Analyse separated integer values and return a CSV-formatted summary string."""
    numbers = [int(v) for v in values.split(SEPARATOR) if v]
    count = len(numbers)
    total = sum(numbers)
    greatest = max(numbers)
    average = total / count
    header = SEPARATOR.join(["Count", "Sum", "Greatest", "Average"])
    data = SEPARATOR.join([str(count), str(total), str(greatest), f"{average:.2f}"])
    return f"{header}\n{data}\n"


def displayResults(filename: str, results: str) -> None:
    """Display the formatted analysis results."""
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print(results)
    print("#### Number analysis - END ####")


def main() -> None:
    """Run the number analysis program."""
    print("Program starting.")
    filename = input("Insert filename: ").strip()
    values = readValues(filename)
    results = analyseValues(values)
    displayResults(filename, results)
    print("Program ending.")


if __name__ == "__main__":
    main()
