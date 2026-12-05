import csv

file_name = input("Enter the CSV file: ")

with open(file_name, "r", newline="",encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)