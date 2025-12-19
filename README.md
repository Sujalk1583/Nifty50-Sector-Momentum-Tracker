# Nifty50-Sector-Momentum-Tracker
This project is a high-performance Python-based tool designed to perform real-time momentum analysis on the Indian Stock Market (NSE). It satisfies the requirements of the Machine Coding Challenge by dynamically identifying NIFTY 50 constituents and assessing their 
sectoral performance within the current trading session.

# Core Technical Logic
* Dynamic Data Ingestion: Instead of using static lists, the script fetches the live NIFTY 50 index composition directly from the National Stock Exchange (NSE) source files.
* Real-Time Data Scraping: It utilizes the yfinance API to pull intraday price metrics (Open, High, Low, Close) for each ticker.
* Data Integrity & Cleaning: The tool implements automated filtering to handle "Dummy" tickers or non-tradable entities that occasionally appear in official index lists, ensuring no NaN values corrupt the momentum averages.

### Task Overview
This tool dynamically fetches the NIFTY 50 stock list and calculates sector-wise momentum based on live intraday price changes.

### Features
- *Dynamic Acquisition:* Fetches the stock list and sectors directly from NSE archives (no hardcoding).
- *Live Data:* Uses yfinance to scrape current day Open and Close prices.
- *Momentum Logic:* Calculates momentum as the average percentage change across all stocks within a sector.
- *Data Cleaning:* Includes logic to filter out non-tradable dummy symbols and handle missing data points (NaNs).

### Formula Used
The momentum is calculated using the following formula:

Percentage Change = \frac{Close - Open}{Open} \times 100

### How to Run
1. Install dependencies: pip install -r requirements.txt
2. Run the script: python momentum_tracker.py
