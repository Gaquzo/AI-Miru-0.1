import ccxt

class BinanceBroker:
    def __init__(self, api_key, secret_key):
        self.client = ccxt.binance({
            'apiKey': api_key,
            'secret': secret_key,
            'options': {'defaultType': 'future'},
            'enableRateLimit': True
        })

    def get_balance(self):
        balance = self.client.fetch_balance()
        return float(balance['total']['USDT'])

    def place_order(self, side, amount, sl, tp):
        # «десь будет код отправки ордера на биржу
        print(f"»сполн€ю {side} на объем {amount}. SL: {sl}, TP: {tp}")
        # self.client.create_market_order('BTC/USDT', side, amount)