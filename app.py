from flask import Flask, render_template, jsonify
import yfinance as yf
import random
import webbrowser
import threading

app = Flask(__name__)

last_price = None

#  Browser auto open
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

#  Live price function
def get_stock_data():
    global last_price

    stock = yf.Ticker("TSLA")
    data = stock.history(period="1d", interval="1m")

    real_price = round(data['Close'].iloc[-1], 2)

    # First time
    if last_price is None:
        last_price = real_price

    #  Fake smooth movement
    fake_change = round(random.uniform(-1.5, 1.5), 2)
    new_price = round(last_price + fake_change, 2)

    change = round(new_price - last_price, 2)
    percent = round((change / last_price) * 100, 2)

    last_price = new_price

    return {
        "price": new_price,
        "change": change,
        "percent": percent
    }

#  Graph data function
def get_graph_data():
    stock = yf.Ticker("TSLA")
    data = stock.history(period="1d", interval="1m")

    prices = list(data['Close'][-20:])  # last 20 points
    labels = [str(i) for i in range(len(prices))]

    return {
        "prices": prices,
        "labels": labels
    }

#  Main page
@app.route('/')
def index():
    return render_template('index.html')

#  API: price
@app.route('/data')
def data():
    return jsonify(get_stock_data())

#  API: graph
@app.route('/graph-data')
def graph_data():
    return jsonify(get_graph_data())

#  Run app
if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True)