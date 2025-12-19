import pandas as pd
import yfinance as yf

def get_nifty50_data():
    # Fetching list dynamically to avoid hardcoding
    nifty50_url = "https://archives.nseindia.com/content/indices/ind_nifty50list.csv"
    
    try:
        df_list = pd.read_csv(nifty50_url)
        # Filter out common dummy or non-tradable entries if they exist
        df_list = df_list[~df_list['Symbol'].str.contains('DUMMY', na=False)]
        
        df_list['yfm_symbol'] = df_list['Symbol'] + ".NS"
        symbols = df_list['yfm_symbol'].tolist()
        
        # Fetch data with error handling for delisted/missing tickers
        data = yf.download(symbols, period="1d", interval="1m", progress=False)
        
        latest_prices = []
        for symbol in symbols:
            try:
                stock_data = data.xs(symbol, level=1, axis=1).dropna()
                if not stock_data.empty:
                    latest_prices.append({
                        'Symbol': symbol.replace(".NS", ""),
                        'Open': stock_data['Open'].iloc[0],
                        'Close': stock_data['Close'].iloc[-1]
                    })
            except Exception:
                continue
                
        price_df = pd.DataFrame(latest_prices)
        return pd.merge(price_df, df_list[['Symbol', 'Industry']], on='Symbol')
    except Exception as e:
        return None

def calculate_momentum(df):
    # Calculate % Change: ((Close - Open) / Open) * 100
    df['Pct_Change'] = ((df['Close'] - df['Open']) / df['Open']) * 100
    
    # Group and aggregate, then drop any rows that resulted in NaN
    sector_momentum = df.groupby('Industry')['Pct_Change'].mean().reset_index()
    sector_momentum = sector_momentum.dropna().sort_values(by='Pct_Change', ascending=False)
    
    return sector_momentum

if __name__ == "__main__":
    market_data = get_nifty50_data()
    if market_data is not None:
        results = calculate_momentum(market_data)
        # Format output to 4 decimal places for a professional look
        print("\n--- Sector-Wise Momentum (NIFTY 50) ---")
        print(results.to_string(index=False, float_format=lambda x: "{:,.4f}".format(x)))