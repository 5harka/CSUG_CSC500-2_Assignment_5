
print("Welcome to CSU Global Bookstore")
number_of_books = int(input("Please enter the number of books you have purchased with us this month: "))


if number_of_books >= 8:
    points = 60
elif number_of_books >= 6:
    points = 30
elif number_of_books >= 4:
    points = 15
elif number_of_books >= 2:
    points = 5
else:
    points = 0

print(f"You earned {points} points this month.")