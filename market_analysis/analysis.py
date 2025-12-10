import pandas as pd

class MarketAnalyzer:
    def __init__(self, data=None):
        """
        Initialize the MarketAnalyzer with data.
        :param data: pandas DataFrame with market data (must have 'Close' column)
        """
        self.data = data

    def calculate_moving_average(self, window_size):
        """
        Calculate the simple moving average of the 'Close' price.
        :param window_size: integer, the window size for moving average
        :return: pandas Series containing the moving average
        """
        if self.data is None:
            raise ValueError("No data provided to analyzer")

        if 'Close' not in self.data.columns:
            raise ValueError("Data must contain a 'Close' column")

        return self.data['Close'].rolling(window=window_size).mean()
