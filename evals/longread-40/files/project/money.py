"""Integer-cent money helpers for a billing system: percentage fees expressed in
basis points, parsing and formatting of decimal amount strings, fair division of
a total across parts, nickel rounding for cash payments, currency conversion
and a running ledger balance. Every amount is a whole number of cents held in
an int; no function here accepts or returns a float."""

import re
from fractions import Fraction

_AMOUNT_RE = re.compile(r"(-)?\$?([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.([0-9]{1,2}))?")


def fee_cents(amount_cents: int, rate_bp: int) -> int:
    """Return the fee, in cents, for an amount given in cents at a rate in basis points.

    The amount is in cents (not whole currency units) and 100 basis points
    equal 1%. The fee is rounded half up to a whole cent: 50 cents at 100 bp is
    0.5 cents and yields 1; 49 cents at 100 bp yields 0. A zero amount or a zero
    rate yields 0. Raises ValueError if the amount or the rate is negative.
    """
    if amount_cents < 0 or rate_bp < 0:
        raise ValueError("amount and rate must not be negative")
    return (amount_cents * rate_bp + 5000) // 10000


def parse_amount(text: str) -> int:
    """Parse a decimal amount string into cents.

    Accepts surrounding whitespace, an optional leading "-", an optional "$"
    (after the sign), thousands separators written as commas in groups of exactly
    three digits, and zero, one or two fractional digits after a ".". A single
    fractional digit counts as tenths: "3.5" is 350 cents. "-0.00" yields 0.
    Raises ValueError for anything else, including three or more fractional
    digits, a missing integer part (".50"), or a trailing ".".
    """
    m = _AMOUNT_RE.fullmatch(text.strip())
    if m is None:
        raise ValueError("not a valid amount: %r" % (text,))
    sign, whole, frac = m.groups()
    cents = int(whole.replace(",", "")) * 100 + int((frac or "").ljust(2, "0"))
    return -cents if sign else cents


def format_cents(cents: int) -> str:
    """Format cents as a dollar string with thousands separators and two decimals.

    The sign goes before the dollar sign: 123456 -> "$1,234.56", 5 -> "$0.05",
    -5 -> "-$0.05", 0 -> "$0.00".
    """
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return "%s$%s.%02d" % (sign, format(whole, ","), frac)


def split_evenly(total_cents: int, parts: int) -> list:
    """Split a non-negative total into `parts` shares that differ by at most one cent.

    The shares sum exactly to the total. When the total does not divide evenly,
    the first (total mod parts) shares receive the extra cent, so the list is
    non-increasing. Raises ValueError if the total is negative or parts is less
    than 1.
    """
    if total_cents < 0 or parts < 1:
        raise ValueError("need a non-negative total and at least one part")
    base, extra = divmod(total_cents, parts)
    return [base] * (parts - extra) + [base + 1] * extra


def allocate_by_weights(total_cents: int, weights: list) -> list:
    """Allocate a non-negative total across integer weights by the largest-remainder method.

    Each index first receives floor(total * weight / sum(weights)) cents. The
    cents still unassigned go one each to the indexes with the largest
    fractional remainders; equal remainders are served in ascending index order.
    A weight of 0 always receives 0. The result has the same length and order as
    `weights` and sums to the total. Raises ValueError if the total is negative,
    the weights are empty or contain a negative value, or the weights sum to 0.
    """
    if total_cents < 0 or not weights or min(weights) < 0:
        raise ValueError("invalid total or weights")
    weight_sum = sum(weights)
    if weight_sum == 0:
        raise ValueError("weights sum to zero")
    shares = [total_cents * w // weight_sum for w in weights]
    remainders = [total_cents * w % weight_sum for w in weights]
    leftover = total_cents - sum(shares)
    order = sorted(range(len(weights)), key=lambda i: (-remainders[i], i))
    for i in order[:leftover]:
        shares[i] += 1
    return shares


def round_to_nickel(cents: int) -> int:
    """Round cents to the nearest multiple of 5 cents, as cash rounding does.

    Remainders of 1 or 2 cents round down toward the lower multiple and
    remainders of 3 or 4 round up, so no exact tie can occur. "Down" means
    toward negative infinity: -2 yields 0, -3 yields -5, 12 yields 10, 13 yields
    15. Multiples of 5 are returned unchanged.
    """
    return (cents + 2) // 5 * 5


def convert_cents(cents: int, rate_micro: int) -> int:
    """Convert an amount in source cents to target cents.

    `rate_micro` is the number of target currency units per one source unit,
    scaled by 1,000,000 (an exchange rate of 0.9215 is 921500). The exact result
    cents * rate_micro / 1,000,000 is rounded half to even (banker's rounding):
    2.5 becomes 2, 3.5 becomes 4, -2.5 becomes -2. The sign of `cents` is kept.
    Raises ValueError if rate_micro is not positive.
    """
    if rate_micro <= 0:
        raise ValueError("rate must be positive")
    return round(Fraction(cents * rate_micro, 1000000))


def running_balance(opening_cents: int, entries: list, floor_cents: int = 0) -> list:
    """Return the balance after each ledger entry, starting from an opening balance.

    Entries are signed cents (credits positive, debits negative) applied in
    order; the opening balance itself is not included in the result, so the
    result has one item per entry and is empty for no entries. A balance exactly
    equal to `floor_cents` is allowed. Raises ValueError as soon as a balance
    would fall below `floor_cents`.
    """
    balances = []
    current = opening_cents
    for entry in entries:
        current += entry
        if current < floor_cents:
            raise ValueError("balance fell below the floor")
        balances.append(current)
    return balances
