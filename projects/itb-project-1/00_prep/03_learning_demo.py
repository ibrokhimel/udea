"""
LEARNING DEMO, not for submission.
Topic: a café checks its kitchen TABLETS (not phones) to decide which need replacing.
Shows the techniques you need: reading a CSV, a list of dicts, functions, if/elif/else,
loops, try/except, input validation, sorting, totals.
Run it:  python 03_learning_demo.py
Then change things and see what breaks; that's how you learn it.
"""
import csv

# A tiny made-up dataset, written to a file so the demo can read it back.
SAMPLE = """name,battery_health,screen_cracked,os_version,price_new
Counter tablet,82,no,13,250
Kitchen tablet 1,41,no,11,250
Kitchen tablet 2,67,yes,12,250
Manager tablet,abc,no,14,300
"""

def make_sample_file(path):
    with open(path, "w", newline="") as f:
        f.write(SAMPLE)

def load_tablets(path):
    """Read the CSV into a list of dictionaries, skipping bad rows."""
    tablets = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)          # each row becomes a dict: {"name": ..., ...}
        for row in reader:
            try:
                row["battery_health"] = int(row["battery_health"])
                row["os_version"] = int(row["os_version"])
                row["price_new"] = float(row["price_new"])
            except ValueError:              # e.g. "abc" can't become an int
                print(f"Skipping '{row['name']}': bad number in the file")
                continue
            tablets.append(row)
    return tablets

def check_tablet(t, min_battery, min_os):
    """Return a list of problems for one tablet (empty list = fine)."""
    problems = []
    if t["battery_health"] < min_battery:
        problems.append(f"battery {t['battery_health']}% < {min_battery}%")
    if t["screen_cracked"] == "yes":
        problems.append("cracked screen")
    if t["os_version"] < min_os:
        problems.append(f"Android {t['os_version']} is too old")
    return problems

def ask_number(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("  Please type something.")
            continue
        try:
            value = int(text)
        except ValueError:
            print("  That's not a whole number.")
            continue
        if value < low or value > high:
            print(f"  Must be between {low} and {high}.")
            continue
        return value

def main():
    make_sample_file("tablets_demo.csv")
    tablets = load_tablets("tablets_demo.csv")
    min_battery = ask_number("Minimum battery health % (0-100): ", 0, 100)
    min_os = ask_number("Minimum Android version (8-17): ", 8, 17)

    to_replace = []
    total_cost = 0
    for t in tablets:                       # iteration
        problems = check_tablet(t, min_battery, min_os)
        if problems:                        # selection
            to_replace.append((len(problems), t["name"], problems, t["price_new"]))
            total_cost += t["price_new"]    # accumulator
        else:
            print(f"KEEP     {t['name']}")

    to_replace.sort(reverse=True)           # most problems first
    for count, name, problems, price in to_replace:
        print(f"REPLACE  {name}: {', '.join(problems)}")
    print(f"Tablets to replace: {len(to_replace)}, total cost: {total_cost:.2f} EUR")

if __name__ == "__main__":
    main()
