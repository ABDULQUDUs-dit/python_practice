
import unittest

from control_flow.nested_conditions import withdraw_money


class TestWithdrawMoney(unittest.TestCase):

    def test_successful_withdrawal(self):
        result = withdraw_money(True, 50000, 10000)

        self.assertEqual(
            result,
            "Withdrawal successful. Remaining balance: ₦40,000"
        )

    def test_inactive_account(self):
        result = withdraw_money(False, 50000, 10000)

        self.assertEqual(result, "Account is inactive.")

    def test_insufficient_balance(self):
        result = withdraw_money(True, 5000, 10000)

        self.assertEqual(result, "Insufficient balance.")

    def test_zero_withdrawal_amount(self):
        result = withdraw_money(True, 50000, 0)

        self.assertEqual(result, "Invalid withdrawal amount.")

    def test_negative_withdrawal_amount(self):
        result = withdraw_money(True, 50000, -2000)

        self.assertEqual(result, "Invalid withdrawal amount.")


if __name__ == "__main__":
    unittest.main()
