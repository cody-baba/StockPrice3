from fastapi import FastAPI
import yfinance as yf

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/stock/{symbol}")
def stock_info(symbol: str, interval: str = "1d"):
    """
    Get stock symbol, current price, and last 3 months of historical open/close prices.
    - symbol: ticker (e.g. "AAPL", "0700.HK")
    - interval: granularity (default "1d" = daily)
    """
    ticker = yf.Ticker(symbol)

    # Current price
    info = ticker.info or {}
    current_price = info.get("currentPrice")

    # Historical prices for last 3 months
    hist = ticker.history(period="3mo", interval=interval)

    # Simplify: date + open + close
    history = []
    for date, row in hist.iterrows():
        history.append({
            "date": date.strftime("%Y-%m-%d"),
            "open": float(row["Open"]),
            "close": float(row["Close"]),
            "symbol": symbol
        })

    return {
        "symbol": symbol,
        "current_price": current_price,
        "period": "3mo",
        "interval": interval,
        "history": history
    }
