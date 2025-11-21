import unittest
import re
from datetime import datetime

def valid_symbol(s): 
    return bool(re.fullmatch(r"[A-Z]{1,7}", s))
def valid_chart(c):
    return c in ("1", "2")
def valid_time_series(t):
    return t in ("1", "2", "3", "4")
def valid_date(d):
    try:
        datetime.strptime(d, "%Y-%m-%d"); return True
    except: return False


class TestInputs(unittest.TestCase):

    def test_symbol(self):
        self.assertTrue(valid_symbol("AAPL"))
        self.assertFalse(valid_symbol("aapl"))

    def test_chart(self):
        self.assertTrue(valid_chart("1"))
        self.assertFalse(valid_chart("5"))

    def test_time_series(self):
        self.assertTrue(valid_time_series("3"))
        self.assertFalse(valid_time_series("0"))

    def test_date(self):
        self.assertTrue(valid_date("2023-01-15"))
        self.assertFalse(valid_date("15-01-2023"))

if __name__ == "__main__":
    unittest.main()
    
