
import requests

BASE_URL = "https://api.kraken.com/0/public/OHLC"

COINS = {
    "Bitcoin": "XBTUSD",
    "Ethereum": "ETHUSD",
    "Solana": "SOLUSD",
    "Starknet": "STRKUSD"
}


def calculate_rsi(prices, period=14):
    if len(prices) < period + 1:
        return None

    changes = [
        prices[i] - prices[i - 1]
        for i in range(1, len(prices))
    ]

    gains = [max(change, 0) for change in changes]
    losses = [max(-change, 0) for change in changes]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(changes)):
        avg_gain = (
            avg_gain * (period - 1) + gains[i]
        ) / period

        avg_loss = (
            avg_loss * (period - 1) + losses[i]
        ) / period

    if avg_loss == 0:
        return 100.0 if avg_gain > 0 else 50.0

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def calculate_ema(prices, period):
    if len(prices) < period:
        return []

    multiplier = 2 / (period + 1)

    ema = sum(prices[:period]) / period
    values = [ema]

    for price in prices[period:]:
        ema = (price - ema) * multiplier + ema
        values.append(ema)

    return values


def calculate_macd(prices):
    ema_12 = calculate_ema(prices, 12)
    ema_26 = calculate_ema(prices, 26)

    if not ema_12 or not ema_26:
        return None

    offset = 26 - 12

    macd_values = [
        ema_12[i + offset] - ema_26[i]
        for i in range(len(ema_26))
    ]

    signal_values = calculate_ema(macd_values, 9)

    if not signal_values:
        return None

    macd_line = macd_values[-1]
    signal_line = signal_values[-1]
    histogram = macd_line - signal_line

    return macd_line, signal_line, histogram


def analyze_coin(name, pair):
    try:
        response = requests.get(
            BASE_URL,
            params={
                "pair": pair,
                "interval": 60
            },
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if data["error"]:
            print(f"{name}: {data['error']}")
            return

        result = data["result"]

        # Ignore the API's final-candle timestamp field.
        pair_key = next(key for key in result if key != "last")

        candles = result[pair_key]
        prices = [float(candle[4]) for candle in candles]

        rsi = calculate_rsi(prices)
        macd = calculate_macd(prices)

        print(f"\n{name}")
        print("-" * 40)
        print(f"Latest hourly close: ${prices[-1]:,.6f}")

        if rsi is not None:
            print(f"RSI (14): {rsi:.2f}")

            if rsi >= 70:
                print("RSI signal: Potentially overbought")
            elif rsi <= 30:
                print("RSI signal: Potentially oversold")
            else:
                print("RSI signal: Neutral range")

        if macd:
            macd_line, signal_line, histogram = macd

            print(f"MACD: {macd_line:.6f}")
            print(f"Signal: {signal_line:.6f}")
            print(f"Histogram: {histogram:.6f}")

            if macd_line > signal_line:
                print("MACD signal: Bullish momentum")
            else:
                print("MACD signal: Bearish momentum")

    except requests.RequestException as error:
        print(f"{name}: Connection error - {error}")

    except (KeyError, ValueError, IndexError, StopIteration):
        print(f"{name}: Could not retrieve market data.")


def main():
    print("=" * 45)
    print("       CRYPTO MARKET INTELLIGENCE")
    print("       RSI AND MACD ANALYSIS")
    print("=" * 45)

    for name, pair in COINS.items():
        analyze_coin(name, pair)

    print("\n" + "=" * 45)
    print("       ANALYSIS COMPLETE")
    print("=" * 45)


if __name__ == "__main__":
    main()
