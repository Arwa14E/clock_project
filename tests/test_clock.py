import unittest
from clock.logic import get_current_time

class TestClock(unittest.TestCase):
    def test_time_format(self):
        t = get_current_time()
        self.assertRegex(t, r'\d{2}:\d{2}:\d{2}')

if __name__ == '__main__':
    unittest.main()