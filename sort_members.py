import csv

filename = input("Enter CSV filename (e.g., members.csv): ")

members = []
with open(filename, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row.get('Name')
        batch = row.get('BatchYear')
        # Only accept valid rows
        if name and batch and batch.isdigit():
            members.append((name, int(batch)))

sorted_members = sorted(members, key=lambda x: x[1])

for name, batch in sorted_members:
    print(f"{name}, {batch}")
