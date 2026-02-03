import time
import random

class KotakAPI:
    def __init__(self):
        pass

    def get_ltp(self, symbol):
        """
        Returns latest price of the symbol.
        This is mocked using random values for testing logic.
        """
        return round(2500 + random.uniform(-5, 5), 2)

    def place_market_order(self, symbol, side, quantity):
        """
        Places a market order.
        """
        print(f"\n[ORDER] Market {side} order placed for {quantity} {symbol}")
        return {
            "order_id": f"ORD{int(time.time())}",
            "price": self.get_ltp(symbol)
        }

    def place_sl_order(self, symbol, side, quantity, sl_price):
        print(f"[ORDER] Stop Loss order placed at {sl_price}")
        return f"SL{int(time.time())}"

    def place_target_order(self, symbol, side, quantity, target_price):
        print(f"[ORDER] Target order placed at {target_price}")
        return f"TGT{int(time.time())}"

    def cancel_order(self, order_id):
        print(f"[CANCEL] Order {order_id} cancelled")
