import os
import unittest
from unittest.mock import patch
from example3.src.bank_account import BankAccount, is_api_available


class BankAccountTests(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(balance=1000, log_file="transaction_log.txt")
    
    def tearDown(self):
        if os.path.exists(self.account.log_file):
            os.remove(self.account.log_file)

    def _count_lines(self, file):
        with open(file, "r") as f:
            return len(f.readlines())

    def test_deposit(self):
        new_balance = self.account.deposit(500)
        self.assertEqual(new_balance, 1500, 'The balance is not equal')
    
    def test_withdraw(self):
        new_balance = self.account.withdraw(200)
        self.assertEqual(new_balance, 800, 'The balance is not equal')
    
    def test_get_balance(self):
        self.assertEqual(self.account.get_balance(), 1000)

    def test_transaction_log(self):
        self.account.deposit(500)
        self.assertTrue(os.path.exists(self.account.log_file))
    
    def test_count_transactions(self):
        assert self._count_lines(self.account.log_file) == 1
        self.account.deposit(500)
        assert self._count_lines(self.account.log_file) == 2

    @unittest.skipUnless(is_api_available(), 'API not available')
    @patch('example3.src.bank_account.get_exchange_rate')
    def test_convert_to_ars(self, mock_get_exchange_rate):
        mock_get_exchange_rate.return_value = 1127
        ars_balance = self.account.convert_to_ars(100)
        self.assertEqual(ars_balance, 112700)
