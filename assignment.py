import json
from math import floor


def parse_line(line):
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    member = parts[0].strip()
    minutes_str = parts[1].strip()

    if not minutes_str.isdigit():
        raise ValueError("minutes must be a whole number")

    minutes = int(minutes_str)
    if minutes < 1 or minutes > 180:
        raise ValueError("minutes must be from 1 to 180")

    return (member, minutes)


def bonus_points(minutes):
    return floor(minutes / 30)


def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


# 1. Load existing totals
totals = load_totals("totals.json")

# 2. Read today.csv
lines = []
found = True
try:
    with open("today.csv", "r") as f:
        f.readline()  # Skip header
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

# Steps 3–8 run only if today.csv was found
if found:
    # 3. Initialize counters and error list
    accepted = 0
    rejected = 0
    today_minutes = 0
    errors = []

    # 4. Process each line (header is line 1, so data starts at line 2)
    for line_num, line in enumerate(lines, start=2):
        if not line.strip():
            continue
        try:
            member, minutes = parse_line(line)
            totals[member] = totals.get(member, 0) + minutes
            today_minutes += minutes
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

    # 5. Write errors to errors.txt (overwrite mode)
    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")

    # 6. Save updated totals to totals.json
    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    # 7. Append summary line to history.txt
    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_minutes} minutes\n")

    # 8. Print summary
    print(f"Accepted visits: {accepted}")
    print(f"Rejected visits: {rejected}")
    print(f"Minutes today: {today_minutes}")
    print(f"Bonus points earned: {bonus_points(today_minutes)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_member = None
        top_minutes = -1
        for member, total in totals.items():
            print(f"  {member}: {total}")
            if total > top_minutes:
                top_minutes = total
                top_member = member
        print(f"Top member: {top_member} ({top_minutes} minutes)")
