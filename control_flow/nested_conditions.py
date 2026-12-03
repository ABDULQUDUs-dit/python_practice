
def withdraw_money(account_active, balance, amount):
    """Process a withdrawal after checking account conditions."""

    if account_active:

        if balance >= amount:

            if amount > 0:
                balance -= amount
                return f"Withdrawal successful. Remaining balance: ₦{balance:,}"

            return "Invalid withdrawal amount."

        return "Insufficient balance."

    return "Account is inactive."


def main():
    # Test 1: Successful withdrawal
    result = withdraw_money(True, 50000, 10000)
    print("Test 1:", result)

    # Test 2: Inactive account
    result = withdraw_money(False, 50000, 10000)
    print("Test 2:", result)

    # Test 3: Insufficient balance
    result = withdraw_money(True, 5000, 10000)
    print("Test 3:", result)

    # Test 4: Zero withdrawal amount
    result = withdraw_money(True, 50000, 0)
    print("Test 4:", result)

    # Test 5: Negative withdrawal amount
    result = withdraw_money(True, 50000, -2000)
    print("Test 5:", result)


if __name__ == "__main__":
    main()
