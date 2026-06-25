import csv

data = [
    ["Name", "Role"],
    ["Skandha", "Engineer"],
    ["John", "Admin"]
]

with open("users.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

with open("users.csv", "r") as file:
    cont = csv.reader(file)
    
    for row in cont:
        print(row)