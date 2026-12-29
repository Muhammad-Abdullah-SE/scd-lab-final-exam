from typing import Dict

RATE_MAP: Dict[str, int] = {
    "standard": 100,
    "priority": 150,
    "express": 200,
}

def calculate_fee(kind: str, quantity: int) -> int:
    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")

    if kind not in RATE_MAP:
        raise ValueError(
            f"Unknown delivery type '{kind}'. "
            f"Valid options are: {', '.join(RATE_MAP.keys())}."
        )

    return quantity * RATE_MAP[kind]
