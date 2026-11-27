"""Display formatting for prices, percentages and volumes."""


def fmt_price(value: float | None) -> str:
    return "—" if value is None else f"₹{value:,.2f}"


def fmt_change(value: float | None, pct: float | None) -> str:
    if value is None or pct is None:
        return "—"
    sign = "+" if value >= 0 else ""
    return f"{sign}{value:,.2f} ({sign}{pct:.2f}%)"


def fmt_volume(value: float | None) -> str:
    if value is None:
        return "—"
    for unit, div in (("Cr", 1e7), ("L", 1e5), ("K", 1e3)):
        if value >= div:
            return f"{value / div:,.2f} {unit}"
    return f"{value:,.0f}"
