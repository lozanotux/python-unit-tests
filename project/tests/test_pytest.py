import os
import pytest
from project.src.bank_account import BankAccount


@pytest.fixture()  # equivalent to setup() in unittest
def account():
    account = BankAccount(balance=1000, log_file="transactions.txt")
    
    yield account  # yield is used to return the account variable to each test

    # --- Similar to tearDown ---
    if os.path.exists(account.log_file):
        os.remove(account.log_file)


def test_sum():
    assert 1 + 1 == 2

@pytest.mark.parametrize("amount, expected", [
    (100, 1100),
    (200, 1200),
    (300, 1300)
])
def test_deposit_multiple_amounts(account, amount, expected):
    new_balance = account.deposit(amount)
    assert new_balance == expected

def test_deposit_negative_amount(account):
    with pytest.raises(ValueError):
        account.deposit(-100)

@pytest.mark.parametrize("balance, amount, expected, raises", [
    (1000, -100, 1000, ValueError),
    (1000, 500, 1500, None),
    (1000, 0, 1000, None)
])
def test_deposit(account, balance, amount, expected, raises):
    account = BankAccount(balance=balance, log_file="transactions.txt")
    if raises:
        with pytest.raises(raises):
            account.deposit(amount)
    else:
        new_balance = account.deposit(amount)
        assert new_balance == expected
