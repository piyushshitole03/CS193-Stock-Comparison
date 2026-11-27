import yfinance as yf
import matplotlib.pyplot as plt

# STEP 1: Ask for two stocks and get their data
while True:
    ticker1 = input("Enter the first stock: ").strip().upper()
    ticker2 = input("Enter the second stock: ").strip().upper()

    if ticker1 == "" or ticker2 == "" or ticker1 == ticker2:
        print("Please enter two different stock tickers.")
        continue

    try:
        stock1 = yf.Ticker(ticker1)
        stock2 = yf.Ticker(ticker2)
        info1 = stock1.info
        info2 = stock2.info
    except Exception:
        print("Could not get stock data. Please try again.")
        print("Try Connecting to WIFI!")
        continue

    t_pe1 = info1.get("trailingPE")
    t_pe2 = info2.get("trailingPE")
    f_pe1 = info1.get("forwardPE")
    f_pe2 = info2.get("forwardPE")
    rev1 = info1.get("revenueGrowth")
    rev2 = info2.get("revenueGrowth")

    if (t_pe1 is None or t_pe2 is None or
        f_pe1 is None or f_pe2 is None or
        rev1 is None or rev2 is None):
        print("Invalid ticker or missing financial data. Try again.")
        continue

    if t_pe1 <= 0 or t_pe2 <= 0 or f_pe1 <= 0 or f_pe2 <= 0:
        print("This version only compares stocks with positive P/E ratios.")
        continue

    break

print("Stock data loaded successfully!")


# STEP 2: Show ticker1 comparison table

div1 = info1.get("dividendYield")
div2 = info2.get("dividendYield")


# Yahoo Finance returned an unrealistic dividend yield
# for SONY during testing, so yields above 20% are
# excluded as a precaution in this version.

if div1 is not None and (div1 < 0 or div1 > 20):
    div1 = None

if div2 is not None and (div2 < 0 or div2 > 20):
    div2 = None

# Format dividend yields
if div1 is None:
    div_text1 = "N/A"
else:
    div_text1 = f"{div1:.2f}%"

if div2 is None:
    div_text2 = "N/A"
else:
    div_text2 = f"{div2:.2f}%"

print(f"\n{'Metric':<20}{ticker1:>12}{ticker2:>12}")
print("-" * 44)

print(f"{'Trailing P/E':<20}{t_pe1:>12.2f}{t_pe2:>12.2f}")
print(f"{'Forward P/E':<20}{f_pe1:>12.2f}{f_pe2:>12.2f}")
print(f"{'Revenue Growth':<20}{rev1 * 100:>11.2f}%{rev2 * 100:>11.2f}%")
print(f"{'Dividend Yield':<20}{div_text1:>12}{div_text2:>12}")


# STEP 3: Compare stocks and assign points

score1 = 0
score2 = 0

reasons1 = []
reasons2 = []

#  Compare Trailing P/E (lower is better)
if t_pe1 < t_pe2:
    score1 += 1
    reasons1.append("Lower Trailing P/E")
elif t_pe2 < t_pe1:
    score2 += 1
    reasons2.append("Lower Trailing P/E")

# Compare Forward P/E (lower is better)
if f_pe1 < f_pe2:
    score1 += 1
    reasons1.append("Lower Forward P/E")
elif f_pe2 < f_pe1:
    score2 += 1
    reasons2.append("Lower Forward P/E")

# Compare Revenue Growth (higher is better)
if rev1 > rev2:
    score1 += 1
    reasons1.append("Higher Revenue Growth")
elif rev2 > rev1:
    score2 += 1
    reasons2.append("Higher Revenue Growth")

# Ask if the user wants to prioritize dividends
choice = input("\nDo you prioritize dividends? (yes/no): ").lower()

if choice == "yes":
    if div1 is not None and div2 is not None:
        if div1 > div2:
            score1 += 1
            reasons1.append("Higher Dividend Yield")
        elif div2 > div1:
            score2 += 1
            reasons2.append("Higher Dividend Yield")
    else:
        print("Dividend data unavailable, skipping dividend comparison.")

print(f"\n{ticker1} Score: {score1}")
print(f"{ticker2} Score: {score2}")


# STEP 4: Generate final recommendation

print("\n----- FINAL RECOMMENDATION -----")

if score1 > score2:
    print(f"Recommended Stock: {ticker1}")
    print("Reasons:")
    for reason in reasons1:
        print("-", reason)

elif score2 > score1:
    print(f"Recommended Stock: {ticker2}")
    print("Reasons:")
    for reason in reasons2:
        print("-", reason)

else:
    print("Both stocks have the same score.")
    print("No clear winner based on these metrics.")

print("\nThis comparison is for educational purposes only.")

# STEP 5: Stock Performance Visualization

chart_choice = input("\nDo you want to view stock performance? (yes/no): ").strip().lower()

if chart_choice == "yes":
    try:
        hist1 = stock1.history(period="6mo")
        hist2 = stock2.history(period="6mo")

        if hist1.empty or hist2.empty:
            print("Historical stock data unavailable.")
        else:


            performance1 = hist1["Close"] / hist1["Close"].iloc[0] * 100
            performance2 = hist2["Close"] / hist2["Close"].iloc[0] * 100

            plt.plot(hist1.index, performance1, label=ticker1)
            plt.plot(hist2.index, performance2, label=ticker2)

            plt.title("6-Month Stock Performance Comparison")
            plt.xlabel("Date")
            plt.ylabel("Performance (Base = 100)")
            plt.legend()
            plt.grid()
            plt.margins(x=0)
            plt.show()

    except Exception:
        print("Could not display stock performance chart.")


