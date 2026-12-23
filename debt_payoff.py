# Debt payoff script
def sum_balances():
  total_balance = 0
  for account in accounts:
    total_balance += account[1]
  return total_balance

num_accounts = int(input("How many accounts do you have: "))
accounts = []
for i in range(num_accounts):
  apr = float(input(f"What is the apr for account {i + 1}? ")) / 100
  balance = float(input(f"What is the balance for account {i + 1}? "))
  accounts.append([apr, balance])

payments = float(input("How much are you going to pay? "))

# highest APR first, so extra money saves the most interest
accounts.sort(key=lambda a: a[0], reverse=True)

# the payment has to cover every minimum (1% of balance + interest)
total_minimum = 0
for account in accounts:
  total_minimum += account[1] * 0.01 + account[1] * account[0] / 12

months = 0
total_interest = 0
if payments < total_minimum:
  print(f"Payment is too low. You need at least ${total_minimum:,.2f} a month.")
else:
  while sum_balances() > 0:
    start_balance = sum_balances()
    month_interest = 0
    payment = payments

    # add interest and pay the minimum on every account
    for account in accounts:
      interest = account[1] * account[0] / 12
      minimum_payment = account[1] * 0.01 + interest
      account[1] += interest - minimum_payment
      payment -= minimum_payment
      month_interest += interest

    # pay off as many accounts as the leftover money can finish
    while len(accounts) > 0 and accounts[0][1] <= payment:
      payment -= accounts[0][1]
      accounts.pop(0)

    # put whatever is left on the next account
    if len(accounts) > 0:
      accounts[0][1] -= payment

    months += 1
    total_interest += month_interest
    end_balance = sum_balances()
    print("-----------")
    print(f"Month {months}")
    print(f"Interest: ${month_interest:,.2f}")
    print(f"Balance went down: ${start_balance - end_balance:,.2f}")
    print(f"Balance left: ${end_balance:,.2f}")

  print("-----------")
  print(f"Paid off in {months} months")
  print(f"Total interest: ${total_interest:,.2f}")