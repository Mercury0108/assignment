import json
from math import ceil


def parse_line(line):
    line = line.strip()
    l = line.split(",")
    if len(l) != 2:
        raise ValueError("expected 2 values")
    customer = l[0].strip()

    pages_str = l[1].strip()

    if not pages_str.isdigit():
        raise ValueError("pages must be a whole number")
    pages = int(pages_str)


    if pages > 300 or pages < 1:
        raise ValueError("pages must be from 1 to 300")

    return (customer, pages)

assert parse_line("Aziza,25\n") == ("Aziza", 25)
assert parse_line(" Bekzod , 120 ") == ("Bekzod", 120)


def packs_needed(pages):
    return ceil(pages / 100)

assert packs_needed(250) == 3
assert packs_needed(100) == 1
assert packs_needed(1) == 1



def load_totals(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")

lines = []
found = True


try:
    with open("today.csv", 'r') as td:
        td.readline()
        for line in td:
            lines.append(line.strip())

except FileNotFoundError:
    print("File today.csv not found")
    found = False


if found:
    accepted = 0
    rejected = 0
    today_pages = 0

    errors = []

    for i in range(len(lines)):
        if lines[i]:
            try:
                customer, pages = parse_line(lines[i])
                totals[customer] = totals.get(customer, 0) + pages
                today_pages += pages
                accepted += 1

            except ValueError as error:
                rejected += 1
                errors.append(f"line {i + 2}: {error}")

    with open("errors.txt", 'w') as fr:
        for error in errors:

            fr.write(error + "\n")

    with open("totals.json", 'w') as ft:
        json.dump(totals, ft, indent=2)

    with open("history.txt", 'a') as h:
        h.write(f"{accepted} accepted, {rejected} rejected, {today_pages} pages\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Pages today: {today_pages}")
    print(f"Paper packs needed: {packs_needed(today_pages)}")

    if totals:
        print("Totals:")
        top_customer = ""

        top_pages = 0
        for customer, pages in totals.items():
            print(f"  {customer}: {pages}")
            if pages > top_pages:
                top_pages = pages
                top_customer = customer
        print(f"Top customer: {top_customer} ({top_pages} pages)")
    else:
        print("Totals: none")
