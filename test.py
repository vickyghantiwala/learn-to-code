import yfinance as yf

x = yf.download("^NSEI", "2025-01-01", "2026-12-22")
print(x)
