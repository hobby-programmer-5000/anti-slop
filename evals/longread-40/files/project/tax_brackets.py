"""Progressive income tax over bracket tables. A table is a list of
(upper_cents, rate_bp) pairs in ascending order: the bracket covers income above
the previous upper bound up to and including its own upper bound, and the final
bracket has upper_cents None, meaning no limit. Rates are in basis points
(100 bp = 1%) and all money is whole cents. Tax is computed exactly across the
brackets and rounded half up to a cent once, at the end."""


def validate_brackets(brackets: list) -> None:
    """Check that a bracket table is well formed; return None when it is.

    A valid table is non-empty; every rate is an int from 0 to 10000 inclusive;
    every upper bound except the last is a positive int and strictly greater than
    the one before it; and the last upper bound is None. A table of just
    [(None, rate)] is valid (a flat tax). Raises ValueError describing the first
    problem found.
    """
    if not brackets:
        raise ValueError("empty bracket table")
    previous = 0
    for position, (upper, rate) in enumerate(brackets):
        if not 0 <= rate <= 10000:
            raise ValueError("rate out of range")
        last = position == len(brackets) - 1
        if last:
            if upper is not None:
                raise ValueError("last bracket must be unbounded")
        elif upper is None or upper <= previous:
            raise ValueError("upper bounds must be positive and strictly increasing")
        if upper is not None:
            previous = upper


def bracket_index(income_cents: int, brackets: list) -> int:
    """Return the 0-based index of the bracket that taxes the next cent of income.

    Upper bounds are inclusive: an income exactly equal to a bound belongs to the
    bracket that ends there, not the next one. An income of 0 is in bracket 0.
    Raises ValueError if the income is negative or the table is invalid.
    """
    validate_brackets(brackets)
    if income_cents < 0:
        raise ValueError("income must not be negative")
    for index, (upper, _rate) in enumerate(brackets):
        if upper is None or income_cents <= upper:
            return index
    raise ValueError("unreachable")


def split_income_by_bracket(income_cents: int, brackets: list) -> list:
    """Return how many cents of income fall into each bracket.

    The result has one entry per bracket, in table order, and sums to the income.
    Brackets above the income get 0. An income exactly at a bound puts everything
    up to that bound in the lower bracket and 0 in the next. Raises ValueError if
    the income is negative or the table is invalid.
    """
    validate_brackets(brackets)
    if income_cents < 0:
        raise ValueError("income must not be negative")
    slices = []
    floor = 0
    for upper, _rate in brackets:
        ceiling = income_cents if upper is None else min(income_cents, upper)
        slices.append(max(0, ceiling - floor))
        if upper is not None:
            floor = upper
    return slices


def tax_for_income(income_cents: int, brackets: list) -> int:
    """Return the total tax in cents for an annual income in cents.

    Each bracket taxes only the slice of income inside it at its own rate. The
    exact total is rounded half up to a whole cent once, after all brackets are
    added, not per bracket. Income 0 gives 0. Raises ValueError if the income is
    negative or the table is invalid.
    """
    slices = split_income_by_bracket(income_cents, brackets)
    scaled = sum(part * rate for part, (_upper, rate) in zip(slices, brackets))
    return (scaled + 5000) // 10000


def marginal_rate_bp(income_cents: int, brackets: list) -> int:
    """Return the rate in basis points that applies to the next cent earned.

    This is the rate of the bracket found by bracket_index, so an income exactly
    on a bound still reports the lower bracket's rate: with a 10% bracket up to
    1000000 cents, an income of 1000000 reports 1000, and 1000001 reports the
    rate of the following bracket. Raises ValueError if the income is negative or
    the table is invalid.
    """
    return brackets[bracket_index(income_cents, brackets)][1]


def effective_rate_bp(income_cents: int, brackets: list) -> int:
    """Return tax as a share of income in basis points, rounded half up.

    The value is tax_for_income / income * 10000 rounded to the nearest whole
    basis point with halves going up, using the rounded tax. An income of 0 gives
    0. Raises ValueError if the income is negative or the table is invalid.
    """
    tax = tax_for_income(income_cents, brackets)
    if income_cents == 0:
        return 0
    return (2 * tax * 10000 + income_cents) // (2 * income_cents)


def headroom_cents(income_cents: int, brackets: list):
    """Return how many more cents can be earned before the rate changes.

    This is the distance from the income up to the upper bound of its bracket,
    so an income exactly on a bound has 0 headroom: the very next cent is taxed
    at the next rate. In the unbounded last bracket the result is None. Raises
    ValueError if the income is negative or the table is invalid.
    """
    upper = brackets[bracket_index(income_cents, brackets)][0]
    return None if upper is None else upper - income_cents


def tax_after_credit(income_cents: int, brackets: list, credit_cents: int) -> int:
    """Return the tax in cents after subtracting a non-refundable credit.

    The credit is deducted from tax_for_income and the result never goes below
    0, so a credit larger than the tax gives 0 and the excess is lost. Raises
    ValueError if the credit is negative, the income is negative or the table is
    invalid.
    """
    if credit_cents < 0:
        raise ValueError("credit must not be negative")
    return max(0, tax_for_income(income_cents, brackets) - credit_cents)


def index_brackets(brackets: list, factor_ppm: int) -> list:
    """Return a new table with every finite upper bound scaled by an indexation factor.

    `factor_ppm` is the factor in parts per million (1.025 is 1025000). Each
    upper bound becomes bound * factor / 1,000,000 rounded half up to a whole
    cent; rates and the unbounded last bracket are unchanged. The input table is
    not modified. Raises ValueError if the table is invalid, if factor_ppm is not
    positive, or if scaling makes two bounds equal (the result would not be
    strictly increasing).
    """
    validate_brackets(brackets)
    if factor_ppm <= 0:
        raise ValueError("factor must be positive")
    scaled = []
    for upper, rate in brackets:
        if upper is not None:
            upper = (2 * upper * factor_ppm + 1000000) // 2000000
        scaled.append((upper, rate))
    validate_brackets(scaled)
    return scaled
