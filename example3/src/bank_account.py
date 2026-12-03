import requests


def get_exchange_rate():
    """
    The dolarapi API is used to obtain the exchange rate to convert from
    dollar mep to argentine peso.

    Return:
        float: Argentine Peso/Dolar MEP exchange rate.
    """
    API_URL = "https://dolarapi.com/v1/dolares"
    MEP_OPERATION_URI = "/bolsa"

    try:
        response = requests.get(API_URL + MEP_OPERATION_URI)
        if response.status_code == 200:
            return float(response.json()['venta'])
        else:
            print(f'Error getting exchange rate - HTTP {response.status_code}')
            return None
    except Exception as ex:
        print(f"Error getting exchange rate: {ex}")
        return None


def is_api_available():
    """
    This function is used to test if the api is available and has
    good connectivity

    Return:
        boolean: If the API works OK or not.
    """
    API_URL = "https://dolarapi.com/v1/dolares"
    try:
        response = requests.get(API_URL)
        return response.status_code == 200
    except Exception:
        return False


class BankAccount:
    def __init__(self, balance=0, log_file=None):
        self.balance = balance
        self.log_file = log_file
        self._log_transaction("Account created")

    def _log_transaction(self, message):
        if self.log_file:
            with open(self.log_file, "a") as f:
                f.write(f"{message}\n")
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self._log_transaction(f"Deposited {amount}. New balance: {self.balance}")
        return self.balance

    def withdraw(self, amount):
        if amount > 0:
            self.balance -= amount
            self._log_transaction(f"Withdrew {amount}. New balance: {self.balance}")
        return self.balance
    
    def get_balance(self):
        self._log_transaction(f"Checked balance. Current balance: {self.balance}")
        return self.balance

    def transfer(self, amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            self._log_transaction(f"Transfered {amount}. New balance: {self.balance}.")
        else:
            self._log_transaction(f"Not transfered {amount}. Insufficient funds: {self.balance}")
            print("Insufficient funds.")
        return self.balance

    def convert_to_ars(self, amount):
        exchange_rate = get_exchange_rate()
        if exchange_rate:
            self.balance -= amount
            return amount * exchange_rate
        else:
            return None
