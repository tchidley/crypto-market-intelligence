
import requests

BASE_URL = "https://api.kraken.com/0/public/Ticker"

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

        ticker = next(iter(data["result"].values()))

        current_price = float(ticker["c"][0])
        opening_price = float(ticker["o"])
        volume = float(ticker["v"][1])

        change = (
            (current_price - opening_price) / opening_price
        ) * 100 if opening_price else 0

        print(f"\n{name}")
        print("-" * 35)
        print(f"Price:          ${current_price:,.6f} USD")
        print(f"24h Change:     {change:+.2f}%")
        print(f"24h Volume:     {volume:,.2f} units")

    except requests.RequestException as error:
        print(f"{name}: Connection error - {error}")

    except (KeyError, ValueError, StopIteration):
        print(f"{name}: Could not retrieve market data.")


def main():
    print("=" * 40)
    print("       KRAKEN MARKET MONITOR")
    print("=" * 40)

    for name, pair in COINS.items():
        get_crypto_price(name, pair)

    print("\n" + "=" * 40)
    print("       MARKET DATA COMPLETE")
    print("=" * 40)


if __name__ == "__main__":
    main()
