stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total_value = 0
portfolio = {}

print("📈 Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        value = stock_prices[stock] * quantity
        portfolio[stock] = value
        total_value += value
    else:
        print("Stock not found!")

print("\nYour Portfolio:")
for stock, value in portfolio.items():
    print(f"{stock}: ${value}")

print("Total Investment Value: $", total_value)

# Save to file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    for stock, value in portfolio.items():
        file.write(f"{stock}: ${value}\n")
    file.write(f"Total Value: ${total_value}")

print("📄 Portfolio saved to portfolio.txt")
