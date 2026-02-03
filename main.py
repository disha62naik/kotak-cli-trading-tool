# main.py
# This is the main CLI controller.
# It accepts user input and starts trades
# without waiting for previous trades to finish.

from kotak_api import KotakAPI
from ltp_stream import LTPStreamer
from trade_manager import TradeManager
import time

def safe_int_input(prompt):
    # Ensures user enters a valid number
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a valid number")

def main():
    api = KotakAPI()

    while True:
        print("\n--- New Trade ---")
        symbol = input("Which symbol to enter?: ").strip().upper()

        # Start showing live LTP
        ltp_stream = LTPStreamer(api, symbol)
        ltp_stream.start()

        # Allow user to observe LTP briefly
        time.sleep(2)

        # Stop LTP before taking input
        ltp_stream.stop()

        side = input("B/S? (B/S): ").strip().upper()
        quantity = safe_int_input("Quantity?: ")
        sl_points = safe_int_input("SL points?: ")
        target_points = safe_int_input("Target points?: ")

        # Start trade in background thread
        trade = TradeManager(
            api, symbol, side, quantity, sl_points, target_points
        )
        trade.start()

        print("[INFO] Trade running in background")
        print("[INFO] Ready for next trade")

if __name__ == "__main__":
    main()
