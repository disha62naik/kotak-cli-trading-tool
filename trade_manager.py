# trade_manager.py
# This file manages one complete trade.
# Each trade runs in its own thread so that
# the main program remains non-blocking.

import threading
import time

class TradeManager(threading.Thread):
    def __init__(self, api, symbol, side, quantity, sl_points, target_points):
        super().__init__(daemon=True)
        self.api = api
        self.symbol = symbol
        self.side = side
        self.quantity = quantity
        self.sl_points = sl_points
        self.target_points = target_points

    def run(self):
        # Step 1: Place market order
        entry = self.api.place_market_order(
            self.symbol, self.side, self.quantity
        )

        entry_price = entry["price"]

        # Step 2: Calculate SL and Target prices
        if self.side == "B":
            sl_price = entry_price - self.sl_points
            target_price = entry_price + self.target_points
            exit_side = "S"
        else:
            sl_price = entry_price + self.sl_points
            target_price = entry_price - self.target_points
            exit_side = "B"

        # Step 3: Place SL and Target orders
        sl_order_id = self.api.place_sl_order(
            self.symbol, exit_side, self.quantity, sl_price
        )
        target_order_id = self.api.place_target_order(
            self.symbol, exit_side, self.quantity, target_price
        )

        # Step 4: Monitor LTP and apply OCO logic
        # If SL hits, target is cancelled
        # If target hits, SL is cancelled
        while True:
            ltp = self.api.get_ltp(self.symbol)

            if self.side == "B":
                if ltp <= sl_price:
                    print("\nStop Loss hit")
                    self.api.cancel_order(target_order_id)
                    break
                elif ltp >= target_price:
                    print("\nTarget hit")
                    self.api.cancel_order(sl_order_id)
                    break
            else:
                if ltp >= sl_price:
                    print("\nStop Loss hit")
                    self.api.cancel_order(target_order_id)
                    break
                elif ltp <= target_price:
                    print("\nTarget hit")
                    self.api.cancel_order(sl_order_id)
                    break

            time.sleep(1)

        print(f"[DONE] Trade completed for {self.symbol}")
