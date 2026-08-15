
import numpy as np
import pandas as pd
import yfinance as yf

def download_data(ticker="GC=F", period="1mo", interval="5m"):
    try:
        df = yf.download(
            tickers=ticker,
            period=period,
            interval=interval,
            progress=False,
            auto_adjust=True
        )
    except Exception as e:
        raise RuntimeError(f"Download failed: {e}")

    if df.empty:
        raise ValueError("No market data returned.")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df

def add_indicators(df):
    df["MA20"] = df["Close"].rolling(20).mean()
    df["STD20"] = df["Close"].rolling(20).std()
    df["Z"] = (df["Close"] - df["MA20"]) / df["STD20"]

    df["EMA50"] = df["Close"].ewm(span=50).mean()
    df["EMA200"] = df["Close"].ewm(span=200).mean()

    hl = df["High"] - df["Low"]
    hc = (df["High"] - df["Close"].shift()).abs()
    lc = (df["Low"] - df["Close"].shift()).abs()

    tr = pd.concat([hl, hc, lc], axis=1).max(axis=1)
    df["ATR"] = tr.rolling(14).mean()
    df["ATR_Mean"] = df["ATR"].rolling(50).mean()

    delta = df["Close"].diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = (-delta.clip(upper=0)).rolling(14).mean()

    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))

    return df.dropna()

def backtest(df):
    position = 0
    entry = 0
    stop = 0
    target = 0

    trades = []

    for i in range(len(df)):
        price = df["Close"].iloc[i]
        atr = df["ATR"].iloc[i]

        if atr < df["ATR_Mean"].iloc[i]:
            continue

        if position == 0:

            if (
                df["Z"].iloc[i] < -2.2
                and df["RSI"].iloc[i] < 30
                and df["EMA50"].iloc[i] > df["EMA200"].iloc[i]
            ):
                position = 1
                entry = price
                stop = entry - 2 * atr
                target = entry + 3 * atr

            elif (
                df["Z"].iloc[i] > 2.2
                and df["RSI"].iloc[i] > 70
                and df["EMA50"].iloc[i] < df["EMA200"].iloc[i]
            ):
                position = -1
                entry = price
                stop = entry + 2 * atr
                target = entry - 3 * atr

        elif position == 1:
            if price <= stop or price >= target:
                trades.append((price-entry)/entry)
                position = 0

        elif position == -1:
            if price >= stop or price <= target:
                trades.append((entry-price)/entry)
                position = 0

    if len(trades)==0:
        print("No trades found.")
        return

    trades=np.array(trades)

    wins=trades[trades>0]
    losses=trades[trades<0]

    win_rate=len(wins)/len(trades)*100

    pf=wins.sum()/abs(losses.sum()) if len(losses)>0 else float("inf")

    print("="*40)
    print("Improved Gold Quant Strategy")
    print("="*40)
    print(f"Trades: {len(trades)}")
    print(f"Win Rate: {win_rate:.2f}%")
    print(f"Profit Factor: {pf:.2f}")
    print(f"Average Return/Trade: {trades.mean()*100:.3f}%")
    print("="*40)

def main():
    df=download_data()
    df=add_indicators(df)
    backtest(df)

if __name__=="__main__":
    main()
