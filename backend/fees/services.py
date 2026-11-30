from decimal import Decimal


def calculate_fee_balance(original_balance):
    calculated_balance = original_balance * Decimal("2")

    return calculated_balance