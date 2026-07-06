# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 350,
    "AMZN": 130
}

print("===== Stock Portfolio Tracker =====")

total_investment = 0

while True:
    stock_name = input("\nEnter Stock Name (or 'exit' to finish): ").upper()

    if stock_name == "EXIT":
        break

    if stock_name in stocks:
        quantity = int(input("Enter Quantity: "))

        investment = stocks[stock_name] * quantity
        total_investment += investment

        print("Stock Price:", stocks[stock_name])
        print("Investment Value:", investment)

    else:
        print("Stock not found!")

print("\n===== Portfolio Summary =====")
print("Total Investment Value =", total_investment)
print("Thank You!")