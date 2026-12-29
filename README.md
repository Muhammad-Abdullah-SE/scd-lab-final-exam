# Delivery Service Fee Calculator

This project provides `fee.py` with `calculate_fee(kind: str, quantity: int) -> int` for calculating parcel delivery charges:
- `standard`: Rs. 100
- `priority`: Rs. 150
- `express`: Rs. 200

Raises `ValueError` if `kind` is invalid or `quantity < 1`.
