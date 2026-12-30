"""Reproduce Archimedes' rational bounds for pi using exact fractions."""
from decimal import Decimal, localcontext
from fractions import Fraction


def decimal_display(value: Fraction, places: int = 12) -> str:
    """Return a rounded decimal display; the Fraction remains the exact value."""
    with localcontext() as context:
        context.prec = places + 8
        rounded = Decimal(value.numerator) / Decimal(value.denominator)
        return f"{rounded:.{places}f}"


def main() -> None:
    lower = Fraction(223, 71)  # 3 + 10/71
    upper = Fraction(22, 7)    # 3 + 1/7
    width = upper - lower

    assert lower == 3 + Fraction(10, 71)
    assert upper == 3 + Fraction(1, 7)
    assert lower < upper
    assert width == Fraction(1, 497)

    print("Archimedes' lower endpoint:", lower, "≈", decimal_display(lower))
    print("Archimedes' upper endpoint:", upper, "≈", decimal_display(upper))
    print("exact interval width:", width, "≈", decimal_display(width))
    print("The program checks the rational arithmetic, not the geometric proof that pi lies inside.")


if __name__ == "__main__":
    main()
