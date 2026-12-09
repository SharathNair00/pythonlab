import csv

data = [
    {"Name": "Arun", "Age": 20, "Mark": 90},
    {"Name": "Amal", "Age": 21, "Mark": 85},
    {"Name": "Anu", "Age": 19, "Mark": 95}
]

with open("student.csv", "w", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=["Name", "Age", "Mark"]
    )

    writer.writeheader()
    writer.writerows(data)

print("CSV file created successfully")

with open("student.csv", "r") as f:
    reader = csv.reader(f)

    for row in reader:
        print(row)
