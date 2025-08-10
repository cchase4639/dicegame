import unittest
from DIce import roll_dice

class TestDiceGame(unittest.TestCase):
    def test_roll_dice_length(self):
        self.assertEqual(len(roll_dice(1)), 1)
        self.assertEqual(len(roll_dice(5)), 5)

    def test_roll_dice_range(self):
        rolls = roll_dice(100)
        for roll in rolls:
            self.assertGreaterEqual(roll, 1)
            self.assertLessEqual(roll, 6)

    def test_roll_dice_zero(self):
        self.assertEqual(roll_dice(0), [])

if __name__ == '__main__':
    unittest.main()