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
