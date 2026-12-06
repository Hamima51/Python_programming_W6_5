
SEPARATOR = ";"


def readValues(filename: str) -> str:
    """Read numbers from a file and return them as one string joined by SEPARATOR."""
    values: str = ""
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            if values != "":
                values += SEPARATOR
            values += line
    return values


def analyseNumbers(values: str) -> str:
    """Analyse the numbers in the string and return the result row as a string."""
    numbers: list = []
    for item in values.split(SEPARATOR):
        if item != "":
            numbers.append(int(item))

    count: int = len(numbers)
    total: int = sum(numbers)
    greatest: int = max(numbers)
    average: float = total / count

    return str(count) + SEPARATOR + str(total) + SEPARATOR + str(greatest) + SEPARATOR + f"{average:.2f}"


def displayResults(filename: str, results: str) -> None:
    """Print the results in CSV format."""
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print("Count" + SEPARATOR + "Sum" + SEPARATOR + "Greatest" + SEPARATOR + "Average")
    print(results)
    print()
    print("#### Number analysis - END ####")


def main() -> None:
    print("Program starting.")
    filename: str = input("Insert filename: ")
    values: str = readValues(filename)
    results: str = analyseNumbers(values)
    displayResults(filename, results)
    print("Program ending.")


main()