import requests

BASE_URL = "https://api.kraken.com/0/public/Ticker"

# Kraken uses XBT as its Bitcoin ticker symbol.
COINS = {
    "Bitcoin": "XBTUSD",
    "Ethereum": "ETHUSD",
    "Solana": "SOLUSD",
    "Starknet": "STRKUSD"
}