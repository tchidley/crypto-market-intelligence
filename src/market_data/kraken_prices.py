

import requests

BASE_URL = "https://api.kraken.com/0/public/Ticker"

# Kraken uses XBT as its Bitcoin ticker symbol.
COINS = {
    "Bitcoin": "XBTUSD",
    "Ethereum": "ETHUSD",
    "Solana": "SOLUSD",
    "Starknet": "STRKUSD"
}


def get_crypto_price(name, pair):
    try:
        response = requests.get(
            BASE_URL,
            params={"pair": pair},
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if data["error"]:
            print(f"{name}: {data['error']}")
            return

        result = data["result"]
        ticker = next(iter(result.values()))

        price = float(ticker["c"][0])

        print(f"{name}: ${price:,.6f} USD")

    except requests.RequestException as error:
        print(f"{name}: Connection error - {error}")

    except (KeyError, ValueError, StopIteration):
        print(f"{name}: Could not retrieve price.")


def main():
    print("=" * 40)
    print("       KRAKEN MARKET MONITOR")
    print("=" * 40)

    for name, pair in COINS.items():
        get_crypto_price(name, pair)

    print("=" * 40)


if __name__ == "__main__":
    main()
