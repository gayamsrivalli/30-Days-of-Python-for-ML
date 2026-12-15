import csv
try:
    with open("students.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row["Name"]
            marks = float(row["Marks"])
            print("Name:", name)
            print("Marks:", marks)
except FileNotFoundError:
    print("CSV file not found")
except KeyError:
    print("Required column is missing")
except ValueError:
    print("Invalid marks value in CSV file")
except OSError as e:
    print("File error:", e)