import csv

stock_prices = {"AAPL": 180, "TSLA": 250, "GOOG": 135, "MSFT": 330}
Portfolio = {}

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in price list. Try again.")
        continue

    try:
        qty = int(input(f"Enter quantity for {stock}: "))
        if qty <= 0:
            print("Quantity must be positive.")
            continue
    except ValueError:
        print("Invalid number, try again.")
        continue

    Portfolio[stock] = Portfolio.get(stock, 0) + qty

# Show portfolio summary
total_value = 0
print("\nPortfolio Summary:")
for stock, qty in Portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value: ${total_value}")

# Ask user to save the portfolio
save = input("\nDo you want to save the result? (Y/n): ").lower()
if save == "y":
    filename = input("Enter filename (e.g., Portfolio.txt or Portfolio.csv): ")

    if filename.endswith(".csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in Portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock], qty * stock_prices[stock]])
            writer.writerow(["Total", "", "", total_value])
    else:
        with open(filename, "w") as f:
            f.write("Portfolio Summary:\n")
            for stock, qty in Portfolio.items():
                f.write(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
            f.write(f"\nTotal Investment Value: ${total_value}")

    print(f"Portfolio saved to {filename}")
