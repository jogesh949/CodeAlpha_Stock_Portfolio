import csv

# Hardcoded stock prices (you can add/update as needed)
PRICES = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "GOOGL": 140.25,
    "AMZN": 120.00,
    "MSFT": 300.00,
    "META": 480.00,
    "NVDA": 120.00
}

def main():
    print("=== Simple Stock Portfolio Tracker ===\n")
    portfolio = {}

    # Step 1: User inputs stocks and quantities
    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").strip().upper()
        if stock == "DONE":
            break
        
        if stock not in PRICES:
            print(f"❌ Stock '{stock}' not found in the price list.")
            continue
        
        try:
            qty = int(input(f"Enter quantity for {stock}: "))
            if qty <= 0:
                print("Quantity must be a positive number.")
                continue
            portfolio[stock] = qty
            print(f"✅ Added {qty} shares of {stock}")
        except ValueError:
            print("❌ Please enter a valid number.")

    if not portfolio:
        print("\nNo stocks added. Goodbye!")
        return

    # Step 2: Calculate and display total investment
    print("\n" + "="*50)
    print("YOUR PORTFOLIO")
    print("="*50)
    total_value = 0.0

    for stock, qty in portfolio.items():
        price = PRICES[stock]
        value = price * qty
        total_value += value
        print(f"{stock:6} → {qty:4} shares @ ${price:7.2f} = ${value:8.2f}")

    print("-" * 50)
    print(f"TOTAL INVESTMENT VALUE: ${total_value:,.2f}")
    print("="*50)

    # Step 3: Optional save to file
    save = input("\nSave portfolio to file? (y/n): ").strip().lower()
    if save == "y":
        file_type = input("Save as TXT or CSV? (txt/csv, default=txt): ").strip().lower()
        filename = input("Enter filename (without extension): ").strip()
        
        if not filename:
            filename = "portfolio"

        if file_type == "csv":
            filename = f"{filename}.csv"
            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                for stock, qty in portfolio.items():
                    value = PRICES[stock] * qty
                    writer.writerow([stock, qty, f"${PRICES[stock]:.2f}", f"${value:.2f}"])
                writer.writerow(["TOTAL", "", "", f"${total_value:,.2f}"])
            print(f"✅ Portfolio saved to {filename}")
        else:
            # Default: TXT
            filename = f"{filename}.txt"
            with open(filename, "w") as f:
                f.write("=== STOCK PORTFOLIO TRACKER ===\n\n")
                f.write(f"{'Stock':6} {'Qty':4} {'Price':8} {'Value':10}\n")
                f.write("-" * 40 + "\n")
                for stock, qty in portfolio.items():
                    value = PRICES[stock] * qty
                    f.write(f"{stock:6} {qty:4} ${PRICES[stock]:7.2f} ${value:8.2f}\n")
                f.write("-" * 40 + "\n")
                f.write(f"TOTAL INVESTMENT: ${total_value:,.2f}\n")
            print(f"✅ Portfolio saved to {filename}")

    print("\nThank you for using the Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()