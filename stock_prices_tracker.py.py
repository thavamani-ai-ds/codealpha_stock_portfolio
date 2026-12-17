# Stock Portfolio Tracker

# Define stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200,
    "MSFT": 400
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Get number of stocks
n = int(input("How many stocks do you want to enter? "))

if n <= 0:
    print("Please enter a valid number of stocks.")

else:
    for i in range(n):

        print("\nStock", i + 1)

        stock_name = input("Enter stock name: ").upper()

        if stock_name in stock_prices:

            quantity = int(input("Enter quantity: "))

            if quantity > 0:

                price = stock_prices[stock_name]

                investment = price * quantity

                total_investment += investment

                print("Stock Name:", stock_name)
                print("Stock Price:", price)
                print("Quantity:", quantity)
                print("Investment Value:", investment)

            else:
                print("Invalid quantity!")

        else:
            print("Stock not available!")

    print("\n--------------------------------")
    print("Total Investment:", total_investment)
    print("===== THANK YOU =====")
