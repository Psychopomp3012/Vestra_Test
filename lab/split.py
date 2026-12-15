"""Split a bill between people, with tip, in whole paise so nothing is lost to rounding."""


def split_bill(total_rupees: float, people: int, tip_percent: float = 0) -> list[float]:
    if people < 1:
        raise ValueError("people must be at least 1")
    if total_rupees < 0 or tip_percent < 0:
        raise ValueError("amounts cannot be negative")
    paise = round(total_rupees * 100 * (1 + tip_percent / 100))
    base, extra = divmod(paise, people)
    # The first `extra` people pay one paisa more, so the shares add up exactly.
    return [(base + (1 if i < extra else 0)) / 100 for i in range(people)]


def split_by_weights(total_rupees: float, weights: list[float]) -> list[float]:
    """Split a bill by shares (2 pays twice what 1 pays), exact to the paisa."""
    if not weights or any(w < 0 for w in weights) or sum(weights) == 0:
        raise ValueError("weights must be non-negative and not all zero")
    paise = round(total_rupees * 100)
    raw = [paise * w / sum(weights) for w in weights]
    shares = [int(r) for r in raw]
    # The leftover paise go to the largest remainders, so the shares add up exactly.
    by_remainder = sorted(range(len(raw)), key=lambda i: raw[i] - shares[i], reverse=True)
    for i in by_remainder[: paise - sum(shares)]:
        shares[i] += 1
    return [s / 100 for s in shares]
