import json
from math import floor


def parse_line(line):
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    material = parts[0].strip().lower()

    kg_text = parts[1].strip()
    if not kg_text.isdigit():
        raise ValueError("kg must be a whole number")
    kg = int(kg_text)
    if kg < 1 or kg > 100:
        raise ValueError("kg must be from 1 to 100")

    return (material, kg)


def coupons_earned(kg):
    return floor(kg / 10)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            totals = json.load(file)
    except FileNotFoundError:
        totals = {}
    return totals


assert parse_line("plastic,24\n") == ("plastic", 24)
assert parse_line(" Paper , 41 ") == ("paper", 41)
assert coupons_earned(25) == 2
assert coupons_earned(20) == 2
assert coupons_earned(9) == 0
assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv", "r") as file:
        header = file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_kg = 0
    errors = []

    line_number = 1
    for line in lines:
        line_number += 1
        if line.strip() == "":
            continue
        try:
            material, kg = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        else:
            totals[material] = totals.get(material, 0) + kg
            today_kg += kg
            accepted += 1

    with open("errors.txt", "w") as file:
        for error in errors:
            file.write(f"{error}\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")

    print(f"Accepted deliveries: {accepted}")
    print(f"Rejected deliveries: {rejected}")
    print(f"Kilograms today: {today_kg}")
    coupons = coupons_earned(today_kg)
    print(f"Coupons earned: {coupons}")

    if len(totals) == 0:
        print("Totals: none")
    else:
        print("Totals:")
        for material, kg in totals.items():
            print(f"  {material}: {kg}")

        top = None
        top_kg = 0
        for material, kg in totals.items():
            if kg > top_kg:
                top = material
                top_kg = kg
        print(f"Top material: {top} ({top_kg} kg)")
