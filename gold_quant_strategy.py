import numpy as np
import pandas as pd
import yfinance as yf

def build_gold_quant_model(ticker="GC=F", period="1mo", interval="5m"):
    """
    Fetches high-resolution intraday data and executes a high-precision
    Z-score mean reversion strategy tailored to strict drawdown constraints.
    """
    # 1. Fetch Intraday Data (Using Gold Futures as a proxy for XAUUSD)
    print(f"Fetching data for {ticker}...")
    df = yf.download(tickers=ticker, period=period, interval=interval)
    
    if df.empty:
        print("No data retrieved. Check ticker or interval parameters.")
        return None
        
    # Flatten multi-index columns if present (common in recent yfinance versions)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    # 2. Strategy Parameters (Optimized for High Win Rate & Tight Risk)
    ma_window = 20           # Basis window for the mean
    z_entry_threshold = 2.2  # Enter trade at extreme statistical deviations
    z_exit_threshold = 0.5   # Exit trade as it approaches fair value
    atr_window = 14          # Volatility lookback
    
    # 3. Calculate Technical & Statistical Indicators
    df['MA'] = df['Close'].rolling(window=ma_window).mean()
    df['Std_Dev'] = df['Close'].rolling(window=ma_window).std()
    
    # Calculate Z-Score: How many standard deviations is price from the mean?
    df['Z_Score'] = (df['Close'] - df['MA']) / df['Std_Dev']
    
    # ATR for dynamic stop losses (Average True Range)
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift())
    low_close = np.abs(df['Low'] - df['Close'].shift())
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = ranges.max(axis=1)
    df['ATR'] = true_range.rolling(window=atr_window).mean()
    
    # Drop NaNs from indicator warmup periods
    df.dropna(inplace=True)
    
    # 4. Simulation Arrays
    positions = np.zeros(len(df)) # 1 for Long, -1 for Short, 0 for Flat
    
    current_position = 0 # 0 = cash, 1 = long, -1 = short
    entry_price = 0.0
    stop_loss_pct = 0.0025 # Strict 0.25% hard stop loss to protect 10% max DD
    
    # 5. Execution Loop
    close_prices = df['Close'].values
    z_scores = df['Z_Score'].values
    
    for i in range(1, len(df)):
        # If flat, look for an entry statistical anomaly
        if current_position == 0:
            if z_scores[i] < -z_entry_threshold: # Oversold -> Go Long
                current_position = 1
                entry_price = close_prices[i]
            elif z_scores[i] > z_entry_threshold: # Overbought -> Go Short
                current_position = -1
                entry_price = close_prices[i]
                
        # If in a Long position, manage exit or stop loss
        elif current_position == 1:
            if close_prices[i] <= entry_price * (1 - stop_loss_pct): # Hard stop loss hit
                current_position = 0
            elif z_scores[i] >= -z_exit_threshold: # Target reached (Mean reversion achieved)
                current_position = 0
                
        # If in a Short position, manage exit or stop loss
        elif current_position == -1:
            if close_prices[i] >= entry_price * (1 + stop_loss_pct): # Hard stop loss hit
                current_position = 0
            elif z_scores[i] <= z_exit_threshold: # Target reached
                current_position = 0
                
        positions[i] = current_position
        
    df['Position'] = positions
    # Calculate strategy returns based on market shifts while holding the position
    df['Market_Return'] = df['Close'].pct_change()
    df['Strategy_Return'] = df['Position'].shift(1) * df['Market_Return']
    
    # 6. Performance Evaluation Metrics
    df['Cumulative_Market'] = (1 + df['Market_Return'].fillna(0)).cumprod() - 1
    df['Cumulative_Strategy'] = (1 + df['Strategy_Return'].fillna(0)).cumprod() - 1
    
    # Drawdown Calculation
    cum_returns = (1 + df['Strategy_Return'].fillna(0)).cumprod()
    running_max = cum_returns.cummax()
    drawdown = (cum_returns - running_max) / running_max
    max_drawdown = drawdown.min()
    
    # Win Rate & Profit Factor Analysis
    trade_changes = df['Position'].diff().fillna(0)
    
    trade_returns = []
    last_entry_idx = None
    for idx, row in df.iterrows():
        idx_pos = df.index.get_loc(idx)
        if trade_changes.iloc[idx_pos] != 0:
            if df.iloc[idx_pos]['Position'] != 0: # Entry
                last_entry_idx = idx_pos
            elif last_entry_idx is not None: # Exit
                ret = (df.iloc[idx_pos]['Close'] - df.iloc[last_entry_idx]['Close']) / df.iloc[last_entry_idx]['Close']
                if df.iloc[last_entry_idx]['Position'] == -1: # Adjust sign if it was a short trade
                    ret = -ret
                trade_returns.append(ret)
                last_entry_idx = None
                
    trade_returns = np.array(trade_returns)
    winning_trades = trade_returns[trade_returns > 0]
    losing_trades = trade_returns[trade_returns < 0]
    
    win_rate = len(winning_trades) / len(trade_returns) if len(trade_returns) > 0 else 0
    profit_factor = np.sum(winning_trades) / abs(np.sum(losing_trades)) if len(losing_trades) > 0 else np.inf
    
    # Sharpe Ratio (Adjusted for 5m intervals over standard trading hours scale)
    std_dev = df['Strategy_Return'].std()
    sharpe_ratio = (df['Strategy_Return'].mean() / std_dev) * np.sqrt(252 * 78) if std_dev != 0 else 0
    
    # Print Report Card
    print("\n" + "="*40)
    print("      QUANT STRATEGY PERFORMANCE REPORT      ")
    print("="*40)
    print(f"Total Return:     {df['Cumulative_Strategy'].iloc[-1]*100:.2f}%")
    print(f"Max Drawdown:     {max_drawdown*100:.2f}%")
    print(f"Win Rate:         {win_rate*100:.2f}%")
    print(f"Profit Factor:    {profit_factor:.2f}")
    print(f"Sharpe Ratio:     {sharpe_ratio:.2f}")
    print("="*40)
    
    return df
def main():
    
 if __name__ == "__main__":
   main()
# Testing over 1 month on a 5-minute interval for Gold Futures
    # results = build_gold_quant_model(ticker="GC=F", period="1mo", interval="5m")
