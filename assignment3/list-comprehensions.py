import csv

with open("../csv/employees.csv", newline="") as f:
    rows = list(csv.reader(f))
    names = [f"{row[1]} {row[2]}" for row in rows[1:]]
    print("All Names:", names)

    names_with_e = [name for name in names if "e" in name]
    print("\nNames with 'e':", names_with_e)
