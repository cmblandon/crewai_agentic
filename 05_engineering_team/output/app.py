from accounts import Account
import gradio as gr

account = Account(initial_deposit=1000.0)

def deposit(amount):
    account.deposit(amount)
    return f"Deposited: ${amount}, New Balance: ${account.balance}"

def withdraw(amount):
    if account.withdraw(amount):
        return f"Withdrew: ${amount}, New Balance: ${account.balance}"
    return "Withdrawal failed: Insufficient balance."

def buy_shares(symbol, quantity):
    if account.buy_shares(symbol, quantity):
        return f"Bought {quantity} shares of {symbol}, New Balance: ${account.balance}"
    return "Buy failed: Insufficient funds or invalid quantity."

def sell_shares(symbol, quantity):
    if account.sell_shares(symbol, quantity):
        return f"Sold {quantity} shares of {symbol}, New Balance: ${account.balance}"
    return "Sell failed: Invalid transaction or insufficient shares."

def report_holdings():
    return account.report_holdings()

def report_profit_loss():
    return account.calculate_profit_loss()

def list_transactions():
    return account.list_transactions()

with gr.Blocks() as demo:
    gr.Markdown("## Trading Simulator")
    
    with gr.Tab("Account Management"):
        gr.Textbox(label="Deposit Amount", type="number").submit(deposit, inputs=1, outputs=1)
        gr.Textbox(label="Withdraw Amount", type="number").submit(withdraw, inputs=1, outputs=1)
    
    with gr.Tab("Share Transactions"):
        gr.Row([
            gr.Textbox(label="Share Symbol", type="text", value="AAPL"),
            gr.Textbox(label="Buy Quantity", type="number")
        ]).submit(buy_shares, inputs=[0, 1], outputs=1)
        
        gr.Row([
            gr.Textbox(label="Share Symbol", type="text", value="AAPL"),
            gr.Textbox(label="Sell Quantity", type="number")
        ]).submit(sell_shares, inputs=[0, 1], outputs=1)
    
    with gr.Tab("Reports"):
        gr.Button("Report Holdings").click(report_holdings, outputs="text")
        gr.Button("Report Profit/Loss").click(report_profit_loss, outputs="text")
        gr.Button("List Transactions").click(list_transactions, outputs="text")

demo.launch()