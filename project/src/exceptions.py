class InsufficientFundsError(Exception):
    """Raised when an account balance is too low for a withdrawal."""
    pass


class WithdrawalTimeRestrictionError(Exception):
    """Raised when a withdrawal is attempted outside of allowed hours."""
    pass
