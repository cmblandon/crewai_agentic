class Account:
    def __init__(self, initial_deposit: float):
        self.balance = initial_deposit
        self.portfolio = {}
        self.transactions = []

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            self.transactions.append(f'Deposited: ${amount}')

    def withdraw(self, amount: float) -> bool:
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f'Withdrew: ${amount}')
            return True
        return False

    def buy_shares(self, symbol: str, quantity: int) -> bool:
        price = get_share_price(symbol)
        total_cost = price * quantity
        if 0 < quantity and total_cost <= self.balance:
            self.balance -= total_cost
            self.portfolio[symbol] = self.portfolio.get(symbol, 0) + quantity
            self.transactions.append(f'Bought {quantity} shares of {symbol} at ${price} each')
            return True
        return False

    def sell_shares(self, symbol: str, quantity: int) -> bool:
        if symbol in self.portfolio and 0 < quantity <= self.portfolio[symbol]:
            price = get_share_price(symbol)
            total_revenue = price * quantity
            self.balance += total_revenue
            self.portfolio[symbol] -= quantity
            if self.portfolio[symbol] == 0:
                del self.portfolio[symbol]
            self.transactions.append(f'Sold {quantity} shares of {symbol} at ${price} each')
            return True
        return False

    def calculate_portfolio_value(self) -> float:
        total_value = self.balance
        for symbol, quantity in self.portfolio.items():
            total_value += get_share_price(symbol) * quantity
        return total_value

    def calculate_profit_loss(self) -> float:
        initial_investment = self.transactions[0].split(': $')[1] if self.transactions else 0
        total_value = self.calculate_portfolio_value()
        return total_value - float(initial_investment)

    def report_holdings(self) -> dict:
        holdings = {'Cash': self.balance}
        holdings.update(self.portfolio)
        return holdings

    def list_transactions(self) -> list:
        return self.transactions


def get_share_price(symbol: str) -> float:
    prices = {'AAPL': 150.0, 'TSLA': 700.0, 'GOOGL': 2800.0}
    return prices.get(symbol, 0.0)