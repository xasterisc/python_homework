import csv
import traceback
import os
import custom_module
from datetime import datetime

# Task 2: Read a CSV File


def read_employees():
    data_dict = {}
    rows = []
    try:
        with open("../csv/employees.csv", newline="") as f:
            reader = csv.reader(f)
            data_dict["fields"] = next(reader)
            for row in reader:
                rows.append(row)
            data_dict["rows"] = rows
        return data_dict

    except FileNotFoundError:
        print("Error: employees.csv not found")
    except csv.Error as e:
        print(f"Error parsing CSV: {e}")
    except Exception:
        traceback.print_exc()


employees = read_employees()
print(employees)

# Task 3: Find the Column Index


def column_index(column_header):
    return employees["fields"].index(column_header)


employee_id_column = column_index("employee_id")

# Task 4: Find the Employee First Name


def first_name(row_number):
    idx = column_index("first_name")
    row = employees["rows"][row_number]
    return row[idx]


# Task 5: Find the Employee: a Function in a Function


def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    return list(filter(employee_match, employees["rows"]))


# Task 6: Find the Employee with a Lambda


def employee_find_2(employee_id):
    return list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id, employees["rows"]
        )
    )


# employee_find: the list comprehension
def employee_find_3(employee_id):
    return [
        row for row in employees["rows"] if int(row[employee_id_column]) == employee_id
    ]


# Task 7: Sort the Rows by last_name Using a Lambda


def sort_by_last_name():
    last_name_index = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_index])
    return employees["rows"]


sort_by_last_name()
print("After sort by last name:", employees)

# Task 8: Create a dict for an Employee


def employee_dict(row):
    return {
        header: value
        for header, value in zip(employees["fields"], row)
        if header != "employee_id"
    }


print("employee_dict:", employee_dict(employees["rows"][0]))

# Task 9: A dict of dicts, for All Employees


def all_employees_dict():
    return {row[employee_id_column]: employee_dict(row) for row in employees["rows"]}


print("\nall_employees_dict:", all_employees_dict())

# Task 10: Use the os Module


def get_this_value():
    os.environ["THISVALUE"] = "ABC"
    return os.getenv("THISVALUE")


# Task 11: Creating Your Own Module


def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)


set_that_secret("open, sesame!")
print("\nmodule secret now:", custom_module.secret)

# Task 12: Read minutes1.csv and minutes2.csv


def _read_csv_to_tuple(file_path):
    try:
        with open(file_path, newline="") as f:
            reader = csv.reader(f)
            return {"fields": next(reader), "rows": [tuple(row) for row in reader]}
    except (FileNotFoundError, csv.Error) as e:
        print(f"Error reading {file_path}: {e}")
        return None
    except Exception:
        traceback.print_exc()


def read_minutes():
    minutes1 = _read_csv_to_tuple("../csv/minutes1.csv")
    minutes2 = _read_csv_to_tuple("../csv/minutes2.csv")
    return minutes1, minutes2


minutes1, minutes2 = read_minutes()
print("\nminutes1:", minutes1)
print("\nminutes2:", minutes2)

# Task 13: Create minutes_set


def create_minutes_set():
    return {*minutes1["rows"], *minutes2["rows"]}


minutes_set = create_minutes_set()

# Task 14: Convert to datetime


def create_minutes_list():
    return list(
        map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), minutes_set)
    )


def create_minutes_list_1():
    return [
        (name, datetime.strptime(date_str, "%B %d, %Y"))
        for name, date_str in minutes_set
    ]


minutes_list = create_minutes_list_1()
print("\nminutes_list:", minutes_list)

# Task 15: Write Out Sorted List


def write_sorted_list():
    sorted_data = sorted(minutes_list, key=lambda x: x[1])
    converted_list = [(name, dt.strftime("%B %d, %Y")) for name, dt in sorted_data]
    with open("./minutes.csv", mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(minutes1["fields"])
        writer.writerows(converted_list)
    return converted_list

write_sorted_list()
