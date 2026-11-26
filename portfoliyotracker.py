def stock_portfolio_tracker():
    # Hardcoded stock prices dictionary
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 320,
        "AMZN": 135
    }
    
    portfolio = {}
    total_investment = 0
    
    print("=== Stock Portfolio Tracker ===")
    print("Available Stocks & Prices ($):")
    for stock, price in stock_prices.items():
        print(f"  - {stock}: ${price}")
    print("\nType 'done' when you finish adding stocks.\n")
    
    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL): ").upper().strip()
        
        if stock_name == "DONE":
            break
            
        if stock_name not in stock_prices:
            print("⚠️ Stock not found in the list. Please choose from available stocks.\n")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("⚠️ Quantity must be greater than 0.\n")
                continue
        except ValueError:
            print("⚠️ Invalid input! Please enter a valid number.\n")
            continue
            
        # Portfolio mein stock add ya update karein
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        print(f"✅ Added {quantity} shares of {stock_name}.\n")
        
    # Summary aur Total Investment calculate karein
    print("\n--- Portfolio Summary ---")
    summary_lines = ["Stock Portfolio Summary\n", "-" * 25 + "\n"]
    
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_investment += value
        line = f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}"
        print(line)
        summary_lines.append(line + "\n")
        
    total_line = f"\nTotal Investment Value: ${total_investment}"
    print(total_line)
    summary_lines.append(total_line + "\n")
    
    # Optional file saving (.txt)
    if portfolio:
        save_choice = input("\nDo you want to save this summary to a file? (yes/no): ").lower().strip()
        if save_choice == "yes":
            with open("portfolio_summary.txt", "w") as file:
                file.writelines(summary_lines)
            print("📁 Saved successfully to 'portfolio_summary.txt'!")

if __name__ == "__main__":
    stock_portfolio_tracker()