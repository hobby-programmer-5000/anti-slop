"""Invoice numbering: building and parsing numbers of the form PREFIX-YYYY-NNNNN,
choosing the next number in a series, finding gaps in a sequence, ordering
numbers, assigning a fiscal year, and a Luhn check digit for numeric references.
The sequence part is 1-based and restarts for every prefix and year pair."""

import re
from datetime import date

_NUMBER_RE = re.compile(r"([A-Z]{1,6})-([0-9]{4})-([0-9]+)")


def format_number(prefix: str, year: int, seq: int, width: int = 5) -> str:
    """Build an invoice number such as "INV-2026-00042".

    The prefix is 1 to 6 uppercase ASCII letters, the year is written with four
    digits (1000..9999), and the sequence number is zero-padded on the left to
    `width` digits; a sequence with more digits than `width` is not truncated.
    Raises ValueError if the prefix is not 1 to 6 uppercase letters, the year is
    outside 1000..9999, seq is less than 1, or width is less than 1.
    """
    if not re.fullmatch(r"[A-Z]{1,6}", prefix) or not 1000 <= year <= 9999 or seq < 1 or width < 1:
        raise ValueError("invalid invoice number parts")
    return "%s-%04d-%0*d" % (prefix, year, width, seq)


def parse_number(number: str) -> tuple:
    """Split an invoice number into (prefix, year, seq) with year and seq as ints.

    The sequence part may have any number of digits; leading zeros are dropped,
    so "INV-2026-0042" gives ("INV", 2026, 42). Raises ValueError if the text
    does not match PREFIX-YYYY-digits with an uppercase 1-6 letter prefix, a
    four-digit year, or if the sequence is 0.
    """
    m = _NUMBER_RE.fullmatch(number)
    if m is None or int(m.group(3)) == 0:
        raise ValueError("malformed invoice number: %r" % (number,))
    return m.group(1), int(m.group(2)), int(m.group(3))


def next_number(existing: list, prefix: str, year: int) -> str:
    """Return the next invoice number for a prefix and year, at the default width of 5.

    The next sequence is one more than the highest sequence among `existing`
    numbers that have the same prefix and year; numbers of other prefixes or
    years, and strings that are not valid invoice numbers, are ignored. With
    nothing matching, the result is sequence 1. Gaps are not reused. Raises
    ValueError if prefix or year are invalid for format_number.
    """
    highest = 0
    for text in existing:
        try:
            p, y, s = parse_number(text)
        except ValueError:
            continue
        if p == prefix and y == year and s > highest:
            highest = s
    return format_number(prefix, year, highest + 1)


def find_gaps(seqs: list) -> list:
    """Return the sequence numbers missing between 1 and the highest one given.

    The result is the ascending list of integers in 1..max(seqs) that do not
    occur in `seqs`. Duplicates and input order do not matter. An empty list
    gives an empty result, and a list that starts above 1 reports the numbers
    below it as missing: [3, 5] gives [1, 2, 4]. Raises ValueError if any value
    is less than 1.
    """
    if not seqs:
        return []
    if min(seqs) < 1:
        raise ValueError("sequence numbers start at 1")
    present = set(seqs)
    return [n for n in range(1, max(seqs) + 1) if n not in present]


def check_digit(payload: str) -> int:
    """Return the Luhn check digit (0..9) for a string of decimal digits.

    The check digit is the one that, appended to the payload, makes the whole
    string pass the Luhn test. Counting from the rightmost payload digit, every
    second digit starting with that one is doubled (subtracting 9 when the
    result exceeds 9), then the digit is chosen to bring the sum to a multiple of
    10. "7992739871" gives 3. Raises ValueError if the payload is empty or has a
    non-digit character.
    """
    if not payload or not payload.isascii() or not payload.isdigit():
        raise ValueError("payload must be a non-empty string of digits")
    total = 0
    for i, ch in enumerate(reversed(payload)):
        digit = int(ch)
        if i % 2 == 0:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return (10 - total % 10) % 10


def verify_check(reference: str) -> bool:
    """Say whether the last digit of `reference` is the correct Luhn check digit.

    The reference is the payload followed by its check digit, so "79927398713"
    is valid and "79927398710" is not. A single digit is checked against an empty
    payload and so returns False. Raises ValueError if the text is not a string
    of at least one ASCII digit.
    """
    if not reference or not reference.isascii() or not reference.isdigit():
        raise ValueError("reference must be a non-empty string of digits")
    if len(reference) == 1:
        return False
    return check_digit(reference[:-1]) == int(reference[-1])


def fiscal_year(day: date, start_month: int) -> int:
    """Return the fiscal year a date falls in, named after the year the fiscal year ends.

    A fiscal year starts on the first day of `start_month` (1..12). With
    start_month 1 the fiscal year is the calendar year. With start_month 4, 31
    March 2026 is in fiscal year 2026 and 1 April 2026 starts fiscal year 2027.
    Raises ValueError if start_month is outside 1..12.
    """
    if not 1 <= start_month <= 12:
        raise ValueError("start month out of range")
    if start_month > 1 and day.month >= start_month:
        return day.year + 1
    return day.year


def sort_newest_first(numbers: list) -> list:
    """Return the invoice numbers ordered newest first, without changing the input.

    The order is descending by year, then descending by sequence value (compared
    as integers, so "INV-2026-0100" comes before "INV-2026-99"), then descending
    by prefix (Z before A). Strings with an equal key, such as "INV-2026-0042"
    and "INV-2026-00042", keep their original relative order. Raises ValueError
    if any entry is not a valid invoice number.
    """
    def key(text):
        prefix, year, seq = parse_number(text)
        return year, seq, prefix

    return sorted(numbers, key=key, reverse=True)


def block_last_seq(first_seq: int, count: int) -> int:
    """Return the last sequence number of a reserved block of `count` numbers.

    A block starting at `first_seq` with `count` numbers covers first_seq up to
    and including the returned value, so a block of 1 ends where it starts and
    first_seq 100 with count 50 ends at 149. Raises ValueError if first_seq is
    less than 1 or count is less than 1.
    """
    if first_seq < 1 or count < 1:
        raise ValueError("block must start at 1 or later and hold at least one number")
    return first_seq + count - 1
