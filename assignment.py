import json
from math import ceil
def parse_line(line):
    line = line.strip()
    parts = line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    honey = parts[0].strip().lower()
    jars = parts[1].strip()
    if not jars.isdigit():
        raise ValueError("jars must be a whole number")
    jars = int(jars)
    if jars < 1 or jars > 60:
        raise ValueError("jars must be from 1 to 60")

    return honey, jars
assert parse_line("flower,12\n") == ("flower", 12)
assert parse_line(" Cotton , 20 ") == ("cotton", 20)

def boxes_needed(jars):
    return ceil(jars / 6)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file:
        file.readline()

        for line in file:
            lines.append(line)

except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_jars = 0
    errors = []
    for line_number, line in enumerate(lines, start=2):
        if not line.strip():
            continue
        try:
            honey, jars = parse_line(line)
            totals[honey] = totals.get(honey, 0) + jars
            today_jars += jars
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
    with open("errors.txt", "w") as file:
        for error in errors:
            file.write(error + "\n")
    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)


    with open("history.txt", "a") as file:
        file.write(
            f"{accepted} accepted, {rejected} rejected, "
            f"{today_jars} jars\n"
        )


    print(f"Accepted sales: {accepted}")
    print(f"Rejected sales: {rejected}")
    print(f"Jars today: {today_jars}")
    print(f"Boxes needed: {boxes_needed(today_jars)}")

    if totals:
        print("Totals:")
        for honey, jars in totals.items():
            print(f"  {honey}: {jars}")
        top_honey = max(totals, key=totals.get)
        print(
            f"Top honey: {top_honey} "
            f"({totals[top_honey]} jars)"
        )

    else:
        print("Totals: none")
