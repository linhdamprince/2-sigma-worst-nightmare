"""
Test DNSE WebSocket Connection for VN30F Tick Data
"""
import asyncio
import json
import sys
import os

# Add SDK to path
sys.path.insert(0, "C:/Users/HAI VU/Downloads/New folder (3)/openapi-sdk/python")

from dnse import TradingClient
from dnse.websocket.models import Trade, SecurityDefinition, TradeExtra

# DNSE Credentials
# Try using original base64 as API key
API_KEY = "eyJvcmciOiJkbnNlIiwiaWQiOiI3YzcwNjUzMzQyMDI0OWI1OWUxNzhmZDkxNWYzYTAxZSIsImgiOiJtdXJtdXIxMjgifQ=="
API_SECRET = "RRRPLO52-4Mijgru_g6xvcqubgfucBNB0MorRH_ScC1AJ2tzn3QUBMTEufpYQal9PQXLXxyUNS0Uuw0kKkHEiuw0kKkHEiA"

print(f"API Key (base64): {API_KEY[:50]}...")

# VN30F symbols (common codes)
VN30F_SYMBOLS = ["41I1G2000", "41I1G1000"]  # VN30F1M, VN30F2M
ENCODING = "json"  # or "msgpack"

async def handle_trade(trade: Trade):
    """Handle incoming trade data"""
    print("=" * 80)
    print("TRADE DATA:")
    print("=" * 80)
    print(f"Symbol: {trade.symbol}")
    print(f"Price: {trade.price}")
    print(f"Volume: {trade.volume}")
    print(f"ReceivedAt: {trade.receivedAt}")
    print("\nAll fields:")
    for attr in dir(trade):
        if not attr.startswith('_'):
            try:
                value = getattr(trade, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def handle_trade_extra(trade_extra: TradeExtra):
    """Handle incoming trade extra data (aggressive buy/sell)"""
    print("=" * 80)
    print("TRADE EXTRA DATA (ORDER FLOW):")
    print("=" * 80)
    print(f"Symbol: {trade_extra.symbol}")
    print(f"Price: {trade_extra.price}")
    print(f"Volume: {trade_extra.volume}")
    print(f"BuyVolume: {trade_extra.buyVolume}")
    print(f"SellVolume: {trade_extra.sellVolume}")
    print(f"AveragePrice: {trade_extra.averagePrice}")
    print(f"ReceivedAt: {trade_extra.receivedAt}")
    print("\nAll fields:")
    for attr in dir(trade_extra):
        if not attr.startswith('_'):
            try:
                value = getattr(trade_extra, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def handle_sec_def(sec_def: SecurityDefinition):
    """Handle security definition"""
    print("=" * 80)
    print("SECURITY DEFINITION:")
    print("=" * 80)
    print(f"Symbol: {sec_def.symbol}")
    print(f"ReferencePrice: {sec_def.referencePrice}")
    print(f"CeilingPrice: {sec_def.ceilingPrice}")
    print(f"FloorPrice: {sec_def.floorPrice}")
    print(f"TradingStatus: {sec_def.tradingStatus}")
    print("\nAll fields:")
    for attr in dir(sec_def):
        if not attr.startswith('_'):
            try:
                value = getattr(sec_def, attr)
                if not callable(value):
                    print(f"  {attr}: {value}")
            except:
                pass
    print("=" * 80)

async def main():
    print("Starting DNSE WebSocket connection...")
    print(f"API Key: {API_KEY[:20]}...")
    print(f"API Secret: {API_SECRET[:20]}...")
    print(f"Encoding: {ENCODING}")
    print(f"Symbols: {VN30F_SYMBOLS}")
    print()

    client = TradingClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        base_url="wss://ws-openapi.dnse.com.vn",
        encoding=ENCODING,
    )

    try:
        print("Connecting to DNSE WebSocket...")
        await client.connect()
        print("[OK] Connected successfully!")
        print()

        # Subscribe to security definition
        print("Subscribing to security definition...")
        await client.subscribe_sec_def(
            symbols=VN30F_SYMBOLS,
            on_sec_def=handle_sec_def,
            encoding=ENCODING,
            board_id="G1"
        )
        print("[OK] Security definition subscribed")
        print()

        # Subscribe to trades
        print("Subscribing to trades...")
        await client.subscribe_trades(
            symbols=VN30F_SYMBOLS,
            on_trade=handle_trade,
            encoding=ENCODING,
            board_id="G1"
        )
        print("[OK] Trades subscribed")
        print()

        # Subscribe to trade extra (ORDER FLOW DATA)
        print("Subscribing to trade extra (ORDER FLOW)...")
        await client.subscribe_trade_extra(
            symbols=VN30F_SYMBOLS,
            on_trade_extra=handle_trade_extra,
            encoding=ENCODING,
            board_id="G1"
        )
        print("[OK] Trade extra subscribed")
        print()

        # Keep connection alive for 30 seconds to receive data
        print("Waiting for data (30 seconds)...")
        print("Press Ctrl+C to stop")
        await asyncio.sleep(30)

    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("Closing connection...")
        await client.disconnect()
        print("[OK] Connection closed")

if __name__ == "__main__":
    asyncio.run(main())
