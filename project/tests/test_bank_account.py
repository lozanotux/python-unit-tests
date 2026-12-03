import unittest
import os
from unittest.mock import patch
from project.src.bank_account import BankAccount
from project.src.exceptions import (
    InsufficientFundsError,
    WithdrawalTimeRestrictionError
)


class BankAccountTests(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(
            balance=1000,
            log_file="transaction_log.txt"
        )

    def tearDown(self):
        if os.path.exists(self.account.log_file):
            os.remove(self.account.log_file)

    def _count_lines(self, file):
        with open(file, "r") as f:
            return len(f.readlines())

    def test_deposit(self):
        new_balance = self.account.deposit(500)
        self.assertEqual(new_balance, 1500, 'The balance is not equal')

    @patch('project.src.bank_account.datetime')
    def test_withdraw(self, mock_datetime):
        mock_datetime.now.return_value.hour = 10
        new_balance = self.account.withdraw(200)
        self.assertEqual(new_balance, 800, 'The balance is not equal')

    @patch('project.src.bank_account.datetime')
    def test_withdraw_with_deposit(self, mock_datetime):
        mock_datetime.now.return_value.hour = 10
        account = BankAccount()
        account.deposit(200)
        account.withdraw(50)
        self.assertEqual(account.get_balance(), 150)

    def test_get_balance(self):
        self.assertEqual(self.account.get_balance(), 1000)

    def test_transaction_log(self):
        self.account.deposit(500)
        self.assertTrue(os.path.exists(self.account.log_file))

    @patch('project.src.bank_account.datetime')
    def test_withdraw_error_when_insufficient_funds(self, mock_datetime):
        mock_datetime.now.return_value.hour = 10
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(2000)

    @patch('project.src.bank_account.datetime')
    def test_withdraw_during_business_hours(self, mock_datetime):
        mock_datetime.now.return_value.hour = 10
        new_balance = self.account.withdraw(100)
        self.assertEqual(new_balance, 900)

    @patch('project.src.bank_account.datetime')
    def test_withdraw_disallowed_before_business_hours(self, mock_datetime):
        mock_datetime.now.return_value.hour = 7
        with self.assertRaises(WithdrawalTimeRestrictionError):
            self.account.withdraw(100)

    @patch('project.src.bank_account.datetime')
    def test_withdraw_disallowed_after_business_hours(self, mock_datetime):
        mock_datetime.now.return_value.hour = 18
        with self.assertRaises(WithdrawalTimeRestrictionError):
            self.account.withdraw(100)

    def test_deposit_several_amounts(self):
        test_cases = [
            {"amount": 100, "expected_balance": 1100},
            {"amount": 200, "expected_balance": 1300},
            {"amount": 300, "expected_balance": 1600}
        ]

        for case in test_cases:
            with self.subTest(case=case):
                new_balance = self.account.deposit(case["amount"])
                self.assertEqual(new_balance, case["expected_balance"])
