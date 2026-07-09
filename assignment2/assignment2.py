import csv
import traceback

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
