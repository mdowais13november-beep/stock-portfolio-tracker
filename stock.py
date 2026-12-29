stock_prices = {
    "AAPL": 180,   
    "TSLA": 250,   
    "MSFT": 400,
    "GOGL": 170,  
    "AMZN": 185,   
    "NVDA": 140,   
    "META": 500,   
    "NFLX": 650    
}

total_investment = 0
my_stocks = {}

print("===== STOCK PORTFOLIO TRACKER =====\n")
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} - ${price}")

print()

n = int(input("Enter the number of investments: "))

for i in range(n):
    stock_name = input("Enter the stock name: ").upper()

    pps = stock_prices.get(stock_name)

    if pps is None:
        print("Oops! There is no such stock. Try again.")
        continue

    quantity = int(input("Enter quantity: "))

    amount = pps * quantity
    total_investment += amount

    my_stocks[stock_name] = {
        "quantity": quantity,
        "amount": amount
    }

    print()

# Display portfolio in terminal
print("===== YOUR PORTFOLIO =====\n")

for stock, details in my_stocks.items():
    print(
        f"{stock}: {details['quantity']} shares = "
        f"${details['amount']}"
    )

print(f"\nTotal investment is: ${total_investment}")

# Save portfolio to text file
with open("portfolio.txt", "w") as file:
    file.write("===== YOUR PORTFOLIO =====\n\n")

    for stock, details in my_stocks.items():
        file.write(
            f"{stock}: {details['quantity']} shares = "
            f"${details['amount']}\n"
        )

    file.write(f"\nTotal investment: ${total_investment}\n")

print("\nPortfolio saved successfully!")