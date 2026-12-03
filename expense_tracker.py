print("Welcome to the expense tracker")
import csv
file = open("expense.csv", "r")
reader = csv.reader(file)
total = 0
food_total = 0
transport_total =
entertainment_total = 0
shopping_total = 0
for row in reader:

    print(row)
    if row[0] != "Category":
        amount = float(row[2])
        total = total + amount
        if row[0] == "Food":
            food_total = food_total + amount
        elif row[0] == "Transport":
            transport_total = transport_total + amount
        elif row[0] == "Entertainment":
            entertainment_total = entertainment_total + amount
        elif row[0] == "Shopping":
            shopping_total = shopping_total + amount
file.close()
print("Total expenses:", total)
print("Food expenses:", food_total)
print("Transport expenses:", transport_total)
print("Entertainment expenses:", entertainment_total)
print("Shopping expenses:", shopping_total)

