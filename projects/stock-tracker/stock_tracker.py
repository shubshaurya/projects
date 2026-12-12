import json
import os
import sys
import tkinter as tk
import urllib.error
import urllib.parse
import urllib.request

# API endpoint for stock data. The key is read from the environment so it never lands in source control.
API_URL = "https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={}&interval=5min&apikey={}"
API_KEY = os.environ.get("ALPHAVANTAGE_API_KEY")
SERIES_KEY = "Time Series (5min)"


# Function to fetch stock data from the API
def fetch_stock_data(symbol):
    try:
        url = API_URL.format(urllib.parse.quote(symbol), API_KEY)
        with urllib.request.urlopen(url) as response:
            stock_data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as e:
        details_label.configure(text=f"Error fetching stock data: {e}")
        return None
    if SERIES_KEY not in stock_data:
        # Alpha Vantage reports bad symbols and rate limits as a JSON message, not an HTTP error
        message = stock_data.get("Error Message") or stock_data.get("Note") or stock_data.get("Information")
        details_label.configure(text=message or "No data returned")
        return None
    return stock_data


# Function to add a stock to the tracked list
def add_stock():
    symbol = entry.get().strip().upper()
    if not symbol:
        return
    data = fetch_stock_data(symbol)
    if data:
        tracked_stocks.append(data)
        update_stock_list()


# Function to remove the selected stock from the tracked list
def remove_stock():
    selection = stock_list.curselection()
    if selection:
        del tracked_stocks[selection[0]]
        update_stock_list()
        details_label.configure(text="Stock Details")


# Function to update the stock list UI
def update_stock_list():
    stock_list.delete(0, tk.END)
    for stock in tracked_stocks:
        stock_list.insert(tk.END, stock["Meta Data"]["2. Symbol"])


# Function to display detailed information of a selected stock
def show_stock_details(event):
    selection = stock_list.curselection()
    if selection:
        stock = tracked_stocks[selection[0]]
        symbol = stock["Meta Data"]["2. Symbol"]
        series = stock[SERIES_KEY]
        latest_time = max(series)  # timestamps are "YYYY-MM-DD HH:MM:SS", so they sort as strings
        price = series[latest_time]["4. close"]
        details_label.configure(text=f"Symbol: {symbol}\nPrice: {price}\nAs of: {latest_time}")


if not API_KEY:
    sys.exit("Set the ALPHAVANTAGE_API_KEY environment variable first (free key: https://www.alphavantage.co/support/#api-key)")

# Create the main application window
window = tk.Tk()
window.title("Stock Tracker")

# Create UI elements
search_label = tk.Label(window, text="Stock Symbol:")
search_label.pack()

entry = tk.Entry(window)
entry.pack()
entry.bind("<Return>", lambda event: add_stock())

search_button = tk.Button(window, text="Search", command=add_stock)
search_button.pack()

stock_list = tk.Listbox(window)
stock_list.pack()
stock_list.bind("<<ListboxSelect>>", show_stock_details)

remove_button = tk.Button(window, text="Remove", command=remove_stock)
remove_button.pack()

details_label = tk.Label(window, text="Stock Details")
details_label.pack()

tracked_stocks = []

# Start the application
window.mainloop()
