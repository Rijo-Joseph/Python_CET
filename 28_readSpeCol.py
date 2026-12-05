import csv

file_name = input("Enter the CSV file: ")

with open(file_name, "r", newline="", encoding="utf-8") as file:
    reader=csv.DictReader(file)
    print("Aviable columns:", ",".join(reader.fieldnames))

    columns = [
        col.strip()
        for col in input("Enter column names (comma-seperated):").split(",")
    ]
    for row in reader:
        print([row[col]for col in columns])