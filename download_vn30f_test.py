"""Test quantvn import"""
try:
    import quantvn
    print("quantvn imported successfully")
    print(f"quantvn version: {quantvn.__version__}")
except ImportError as e:
    print(f"ImportError: {e}")

try:
    from quantvn import Market
    print("Market imported successfully")
except ImportError as e:
    print(f"Market ImportError: {e}")
