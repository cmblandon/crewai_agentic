import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = Account(1000.0)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 1000.0)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.balance, 1500.0)
        self.assertIn('Deposited: $500', self.account.transactions)

    def test_withdraw(self):
        result = self.account.withdraw(300)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 700.0)
        self.assertIn('Withdrew: $300', self.account.transactions)

    def test_withdraw_insufficient_funds(self):
        result = self.account.withdraw(1500)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)

    def test_buy_shares(self):
        result = self.account.buy_shares('AAPL', 2)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 700.0)
        self.assertEqual(self.account.portfolio['AAPL'], 2)
        self.assertIn('Bought 2 shares of AAPL at $150.0 each', self.account.transactions)

    def test_buy_shares_insufficient_balance(self):
        result = self.account.buy_shares('AAPL', 10)
        self.assertFalse(result)
        self.assertNotIn('AAPL', self.account.portfolio)

    def test_sell_shares(self):
        self.account.buy_shares('AAPL', 2)
        result = self.account.sell_shares('AAPL', 1)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 850.0)
        self.assertEqual(self.account.portfolio['AAPL'], 1)
        self.assertIn('Sold 1 shares of AAPL at $150.0 each', self.account.transactions)

    def test_sell_shares_insufficient_quantity(self):
        self.account.buy_shares('AAPL', 1)
        result = self.account.sell_shares('AAPL', 2)
        self.assertFalse(result)

    def test_calculate_portfolio_value(self):
        self.account.buy_shares('AAPL', 1)
        self.account.buy_shares('TSLA', 1)
        self.assertEqual(self.account.calculate_portfolio_value(), 1000.0 + 150.0 + 700.0)

    def test_calculate_profit_loss(self):
        self.account.deposit(100)
        self.account.buy_shares('AAPL', 1)
        self.assertEqual(self.account.calculate_profit_loss(), (150.0 + 1100.0) - 1000.0)

    def test_report_holdings(self):
        self.account.deposit(500)
        self.account.buy_shares('AAPL', 2)
        holdings = self.account.report_holdings()
        self.assertEqual(holdings, {'Cash': 800.0, 'AAPL': 2})

    def test_list_transactions(self):
        self.account.deposit(500)
        self.account.withdraw(200)
        transactions = self.account.list_transactions()
        self.assertEqual(len(transactions), 2)

if __name__ == '__main__':
    unittest.main()