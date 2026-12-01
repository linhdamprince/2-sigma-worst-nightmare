"""
Test DNSE WebSocket using dnse package from PyPI
"""
import asyncio
from dnse import DnseMarketStream

# DNSE Credentials
API_KEY = "eyJvcmciOiJkbnNlIiwiaWQiOiI3YzcwNjUzMzQyMDI0OWI1OWUxNzhmZDkxNWYzYTAxZSIsImgiOiJtdXJtdXIxMjgifQ=="
API_SECRET = "RRRPLO52-4Mijgru_g6xvcqubgfucBNB0MorRH_ScC1AJ2tzn3QUBMTEufpYQal9PQXLXxyUNS0Uuw0kKkHEiuw0kKkHEiA"

# VN30F symbols
VN30F_SYMBOLS = ["41I1G2000", "41I1G1000"]

async def on_trade(msg):
    """Handle trade data"""
    print("=" * 80)
    print("TRADE DATA:")
    print("=" * 80)
    print(f"Symbol: {msg.symbol}")
    print(f"Price: {msg.price}")
    print(f"Volume: {msg.volume}")
    print(f"Timestamp: {msg.timestamp}")
    print("\nAll fields:")
    for attr in dir(msg):
        if not attr.startswith('_'):
            try:
                value = getattr(msg, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def on_quote(msg):
    """Handle quote data (bid/ask)"""
    print("=" * 80)
    print("QUOTE DATA (ORDER BOOK):")
    print("=" * 80)
    print(f"Symbol: {msg.symbol}")
    print(f"Bid Price: {msg.bid_price}")
    print(f"Ask Price: {msg.ask_price}")
    print(f"Bid Volume: {msg.bid_volume}")
    print(f"Ask Volume: {msg.ask_volume}")
    print("\nAll fields:")
    for attr in dir(msg):
        if not attr.startswith('_'):
            try:
                value = getattr(msg, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def on_secdef(msg):
    """Handle security definition"""
    print("=" * 80)
    print("SECURITY DEFINITION:")
    print("=" * 80)
    print(f"Symbol: {msg.symbol}")
    print(f"Reference Price: {msg.ref_price}")
    print(f"Ceiling: {msg.ceiling}")
    print(f"Floor: {msg.floor}")
    print("\nAll fields:")
    for attr in dir(msg):
        if not attr.startswith('_'):
            try:
                value = getattr(msg, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def main():
    print("Starting DNSE Market Stream...")
    print(f"API Key: {API_KEY[:50]}...")
    print(f"API Secret: {API_SECRET[:50]}...")
    print(f"Symbols: {VN30F_SYMBOLS}")
    print()

    try:
        # Create stream
        stream = DnseMarketStream(api_key=API_KEY, api_secret=API_SECRET)

        # Subscribe to trades
        print("Subscribing to trades...")
        stream.subscribe_trades(VN30F_SYMBOLS, on_trade)
        print("[OK] Trades subscribed")

        # Subscribe to quotes (bid/ask)
        print("Subscribing to quotes...")
        stream.subscribe_quotes(VN30F_SYMBOLS, on_quote)
        print("[OK] Quotes subscribed")

        # Subscribe to security definition
        print("Subscribing to security definition...")
        stream.subscribe_security_def(VN30F_SYMBOLS, on_secdef)
        print("[OK] Security definition subscribed")

        print("\nWaiting for data (2 minutes)...")
        print("Note: If market is closed, no data will be received")
        print("Press Ctrl+C to stop")

        # Run for 2 minutes
        await asyncio.sleep(120)

    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
