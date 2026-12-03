import unittest
from example4.tests.bank_account_tests import BankAccountTests


def bank_account_suite():
    suite = unittest.TestSuite()
    suite.addTest(BankAccountTests("test_deposit"))
    suite.addTest(BankAccountTests("test_withdraw"))
    return suite


if __name__ == "__main__":
    """
    Verbosity Levels:
      0 (quiet): get the total numbers of tests executed and the global result
      1 (default): get the same plus a dot for every successful test or a F
                   for every failure
      2 (verbose): you get the help string of every test and the result
    """
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(bank_account_suite())
