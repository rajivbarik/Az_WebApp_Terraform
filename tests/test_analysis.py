import unittest
import pandas as pd
from market_analysis.analysis import MarketAnalyzer

class TestMarketAnalyzer(unittest.TestCase):
    def setUp(self):
        data = {
            'Date': pd.date_range(start='2023-01-01', periods=5),
            'Close': [10.0, 12.0, 14.0, 16.0, 18.0]
        }
        self.df = pd.DataFrame(data)
        self.analyzer = MarketAnalyzer(self.df)

    def test_moving_average(self):
        ma = self.analyzer.calculate_moving_average(window_size=3)
        # For [10, 12, 14, 16, 18]
        # MA(3) at index 2 (14) is (10+12+14)/3 = 12
        # MA(3) at index 3 (16) is (12+14+16)/3 = 14
        # MA(3) at index 4 (18) is (14+16+18)/3 = 16

        self.assertTrue(pd.isna(ma[0]))
        self.assertTrue(pd.isna(ma[1]))
        self.assertEqual(ma[2], 12.0)
        self.assertEqual(ma[3], 14.0)
        self.assertEqual(ma[4], 16.0)

    def test_no_data(self):
        analyzer = MarketAnalyzer()
        with self.assertRaises(ValueError):
            analyzer.calculate_moving_average(3)

    def test_missing_column(self):
        df = pd.DataFrame({'Open': [1, 2, 3]})
        analyzer = MarketAnalyzer(df)
        with self.assertRaises(ValueError):
            analyzer.calculate_moving_average(3)

if __name__ == '__main__':
    unittest.main()
