import threading
import sys
import time

class LTPStreamer:
    def __init__(self, api, symbol):
        self.api = api
        self.symbol = symbol
        self.running = False
        self.thread = None

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._stream, daemon=True)
        self.thread.start()

    def _stream(self):
        while self.running:
            ltp = self.api.get_ltp(self.symbol)
            sys.stdout.write("\033[2K\r" + f"Current LTP [{self.symbol}]: {ltp}")
            sys.stdout.flush()

            time.sleep(1)

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join(timeout=1)
        print()  
