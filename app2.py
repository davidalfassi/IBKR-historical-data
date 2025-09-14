from ibapi.client import EClient
from ibapi.wrapper import EWrapper
from ibapi.contract import Contract

class TradingApp(EWrapper, EClient):
    def __init__(self):
        EClient.__init__(self, self)

    # FIXED error method
    def error(self, reqId, errorCode, errorString, advancedOrderRejectJson=""):
        print(f"❌ Error. reqId={reqId}, code={errorCode}, msg={errorString}, details={advancedOrderRejectJson}")

    def nextValidId(self, orderId: int):
        print("✅ Connected. Next order ID:", orderId)

    # Example historical data request
    def historicalData(self, reqId, bar):
        print("📊 Historical data:", reqId, bar)


def create_contract(symbol: str) -> Contract:
    contract = Contract()
    contract.symbol = symbol
    contract.secType = "STK"
    contract.exchange = "SMART"
    contract.currency = "USD"
    return contract


if __name__ == "__main__":
    app = TradingApp()
    app.connect("127.0.0.1", 7497, clientId=5)

    nvda = create_contract("NVDA")

    # Request historical data after connection is live
    import threading, time
    def run_request():
        time.sleep(2)  # wait for connection
        app.reqHistoricalData(
            reqId=1,
            contract=nvda,
            endDateTime="",
            durationStr="1 D",
            barSizeSetting="5 mins",
            whatToShow="TRADES",
            useRTH=1,
            formatDate=1,
            keepUpToDate=False,
            chartOptions=[]
        )
    threading.Thread(target=run_request).start()

    app.run()
