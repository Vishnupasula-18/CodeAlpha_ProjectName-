# Simple Stock Tracker Program

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

total_investment = 0

print("Welcome to Stock Tracker")

# Number of stocks user wants to enter
n = int(input("How many stocks do you want to add? "))

# File to save results
file = open("stock_report.txt", "w")
file.write("Stock Investment Report\n")
file.write("------------------------\n")

for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()

    # Check if stock exists
    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        # Calculate investment
        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Investment in", stock_name, "=", investment)

        # Save to file
        file.write(f"{stock_name} - Quantity: {quantity}, Investment: {investment}\n")

    else:
        print("Stock not available!")

# Display total investment
print("\nTotal Investment Value =", total_investment)

# Save total investment
file.write("\nTotal Investment Value = " + str(total_investment))

# Close file
file.close()

print("\nReport saved in 'stock_report.txt'")