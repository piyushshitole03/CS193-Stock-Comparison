# Stock Comparison and Recommendation Tool

A Python-based stock comparison tool designed to help investors evaluate two publicly traded companies using financial metrics and make more informed investment decisions.

## The Problem

Whenever I research stocks to invest in, I often end up choosing between two promising companies with similar financial metrics but different valuations. This creates a dilemma when deciding which stock offers better investment value.

This project aims to simplify that decision by providing a structured comparison of important financial indicators.

## How It Works

The Stock Comparison and Recommendation Tool retrieves financial data for two user-selected stocks using Yahoo Finance through the Python `yfinance` library.

My Minimum Viable Product (MVP) includes:

1. **Stock Input:** Allow users to enter two stock ticker symbols through a Python command-line interface.
2. **Financial Data Retrieval:** Use `yfinance` to retrieve trailing P/E ratios, forward P/E ratios, revenue growth, and dividend yields.
3. **Stock Comparison:** Display the financial metrics of both companies side by side to evaluate their relative valuations and growth.
4. **Dividend Preference:** Allow users to choose whether dividend yield should influence the recommendation.
5. **Stock Recommendation:** Implement a rules-based scoring system to recommend a stock based on financial metrics and explain the reasoning behind the result.
6. **Error Handling:** Handle invalid ticker symbols and missing financial information.

### Additional Feature

- **Stock Performance Visualization:** Users can optionally view a six-month historical stock performance comparison using Matplotlib. Both stocks are normalized to a starting value of 100 to compare their relative performance.

### System Architecture

![Stock Comparison System Diagram](docs/System-Diagram-Final.jpg)

The system accepts two stock ticker symbols, retrieves their financial information from Yahoo Finance, compares the available metrics, and provides an investment recommendation based on predefined criteria. Users can also optionally view a six-month historical stock performance comparison.

## Tech Stack

1. **Programming Language:** Python 3.12
2. **Python Libraries:** `yfinance`, `matplotlib`
3. **External Data Source:** Yahoo Finance, accessed through `yfinance`
4. **User Interface:** Command-Line Interface (CLI)
5. **Development Environment:** VS Code / PyCharm
6. **Data Storage:** No persistent storage required for Version 1.0.
7. **Version Control:** Git and GitHub

## Setup

### Prerequisites

- Python 3.12
- Git
- pip (Python package manager)
- Active internet connection

### Clone the Repository

```bash
git clone https://github.com/piyushshitole03/CS193-Stock-Comparison.git
cd CS193-Stock-Comparison
```

### Windows

Install the required libraries:

```powershell
py -3.12 -m pip install yfinance matplotlib
```

Run the application:

```powershell
py -3.12 Main.py
```

### macOS and Linux

Install the required libraries:

```bash
python3 -m pip install yfinance matplotlib
```

Run the application:

```bash
python3 Main.py
```

**Note:** An active internet connection is required to retrieve financial data from Yahoo Finance.

## Usage

Users are able to:

1. Start the application through the terminal.
2. Enter two different stock ticker symbols.
3. View the financial comparison table.
4. Choose whether to prioritize dividends.
5. Review the stock scores, recommendation, and reasons.
6. Choose whether to view a six-month stock performance comparison graph.

## Example Output

The following example compares Sony (SONY) and Microsoft (MSFT).

```text
Enter the first stock: SONY
Enter the second stock: MSFT
Stock data loaded successfully!

Metric                      SONY        MSFT
--------------------------------------------
Trailing P/E               21.26       25.57
Forward P/E                23.94       20.24
Revenue Growth            10.30%      18.80%
Dividend Yield             0.66%       0.80%

Do you prioritize dividends? (yes/no): yes

SONY Score: 1
MSFT Score: 3

----- FINAL RECOMMENDATION -----
Recommended Stock: MSFT
Reasons:
- Lower Forward P/E
- Higher Revenue Growth
- Higher Dividend Yield

Do you want to view stock performance? (yes/no): yes

This comparison is for educational purposes only.
```
### Stock Performance Chart
<img width="476" height="406" alt="image" src="https://github.com/user-attachments/assets/e22fd31e-1395-4f9e-a9ce-3fec6fd29936" />

**Note:** Financial metrics may change as Yahoo Finance
updates its data.

## Roadmap

### Version 1.0 — MVP

- [x] Set up the GitHub repository and initial project documentation.
- [x] Test financial data retrieval using `yfinance`.
- [x] Implement financial data retrieval in the application.
- [x] Accept and validate two stock ticker symbols.
- [x] Display financial metrics in a readable comparison.
- [x] Handle invalid ticker symbols and missing financial data.
- [x] Implement a rules-based stock recommendation system.
- [x] Include an optional dividend preference.
- [x] Test the complete application and update documentation.
- [x] Finalize project documentation.
- [x] Record project demonstration video.

### Additional Schedule Feature

- [x] Add financial charts and stock performance visualizations.

### Version 2.0 — Future Improvements

- [ ] Develop an interactive website using Streamlit.
- [ ] Implement Monte Carlo simulations for portfolio risk analysis.

## Project Documentation

The `docs/` directory contains the planning documents for this project, including:

- Eisenhower Matrix
- System Flowchart
- Editable draw.io System Diagram

## Current Development Status

Version 1.0 (MVP) has been implemented and tested.
The application successfully retrieves financial data,
validates stock inputs, displays financial comparisons,
and generates recommendations using a rules-based
scoring system. Optional six-month stock performance visualization 
has been implemented using Matplotlib and merged into the main branch.


Future improvements are listed in the Version 2.0 roadmap.

## Limitations


- Financial information depends on the availability and accuracy of Yahoo Finance data.
- Certain companies may not have all financial indicators available.
- Recommendations will be based on predefined rules rather than predictions of future stock performance.
- Financial metrics alone cannot guarantee investment returns.
- All selected metrics receive equal weight.
- Comparing companies from different industries may produce misleading recommendations.
- The application requires positive trailing and forward P/E ratios.
- Dividend yields above 20% are excluded as a precaution against potentially inaccurate financial data.
- Historical stock performance is used for visualization only and does not influence the recommendation score.

## Demo

[Watch the CS193 Final Project Video Walkthrough](https://www.youtube.com/watch?v=LsbVGa2TZy4)

## Disclaimer

This application was developed for educational purposes as part of CS 193 at Purdue University. Its recommendations are informational and should not be considered professional financial advice.

## Author

**Piyush Dhananjay Shitole**

GitHub: [https://github.com/piyushshitole03](https://github.com/piyushshitole03)
