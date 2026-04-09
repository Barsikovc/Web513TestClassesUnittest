import unittest
from appSushi.ClassSushi.ClassSushi import make_sushi, SushiErrorException, TooMuchRiceSushiError, TooFewRiceSushiError


class TestMakeSushi(unittest.TestCase):
    def setUp(self):
        self.menu = ['california', 'philadelphia', 'yamato']
        self.orders = [
            [self.menu, 'bismark', 70],
            [self.menu, 'california', 40],
            [self.menu, 'philadelphia', 110],
            [self.menu, 'yamato', 70]
        ]

    def test_09_make_sushi(self):
        self.assertEqual(make_sushi(*self.orders[3]), 'Ваш заказ: yamato готов.')
        with self.assertRaises(SushiErrorException):
            make_sushi(*self.orders[0])
        with self.assertRaises(TooFewRiceSushiError):
            make_sushi(*self.orders[1])
        with self.assertRaises(TooMuchRiceSushiError):
            make_sushi(*self.orders[2])
