
import json
import os

FILE_NAME = "portfolio.json"


def load_stocks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_stocks(stocks):
    with open(FILE_NAME, "w") as file:
        json.dump(stocks, file, indent=4)


def add_stock(stocks):
    name = input("Enter stock name: ").strip()

    if not name:
        print("Stock name cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per share: "))

        if quantity <= 0 or price < 0:
            print("Enter a positive quantity and a non-negative price.")
            return

        stock = {
            "name": name,
            "quantity": quantity,
            "price": price
        }

        stocks.append(stock)
        save_stocks(stocks)
        print("Stock added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


def view_stocks(stocks):
    if not stocks:
        print("Your portfolio is empty.")
        return

    print("\n--- STOCK PORTFOLIO ---")

    for stock in stocks:
        total = stock["quantity"] * stock["price"]

        print("\nName:", stock["name"])
        print("Quantity:", stock["quantity"])
        print("Price per share:", stock["price"])
        print("Total value:", total)


def portfolio_value(stocks):
    total = 0

    for stock in stocks:
        total += stock["quantity"] * stock["price"]

    print("Total portfolio value:", total)


def remove_stock(stocks):
    name = input("Enter stock name to remove: ").strip()

    for stock in stocks:
        if stock["name"].lower() == name.lower():
            stocks.remove(stock)
            save_stocks(stocks)
            print("Stock removed successfully!")
            return

    print("Stock not found.")


def main():
    stocks = load_stocks()

    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Add stock")
        print("2. View stocks")
        print("3. Calculate portfolio value")
        print("4. Remove stock")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_stock(stocks)

        elif choice == "2":
            view_stocks(stocks)

        elif choice == "3":
            portfolio_value(stocks)

        elif choice == "4":
            remove_stock(stocks)

        elif choice == "5":
            print("Thank you for using Stock Portfolio Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


main()
