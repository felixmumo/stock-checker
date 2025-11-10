#i want to enter stock data and python creates a chart for the same. I need 
#quantity and no. of days from the user and then plot a chart accordingly.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.dates as mdates
quantity = int(input("Enter the quantity of stock: "))
days = int(input("Enter the number of days to track: "))  
#use the captured input to generate simple chart for stock versus days
#not that way complicated
dates = pd.date_range(end=pd.Timestamp.today(), periods=days).to_pydatetime().tolist()
stock_prices = np.random.randint(100, 500, size=days)  # Random stock prices for demonstration

plt.figure(figsize=(10, 5))
plt.plot(dates, stock_prices, marker='o', linestyle='-', color='b')
plt.title(f'Stock Price Over Time for {quantity} Shares')
plt.xlabel('Date')
plt.ylabel('Price ($)')
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=max(1, len(dates)//10)))
plt.gcf().autofmt_xdate()
plt.grid()
plt.show()  