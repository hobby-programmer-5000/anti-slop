"""Check-digit routines for identifiers: Luhn card numbers, ISBN-10, ISBN-13 / EAN-13, and
the mod-97 scheme used for IBAN-style account numbers.

Input strings may contain spaces and hyphens as group separators where noted; those are
dropped before any arithmetic. Functions that compute a check digit raise ValueError when
they cannot produce one; the ISBN and IBAN validators return False for malformed text.
"""

_DIGITS = "0123456789"
_ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def _strip_separators(text):
    return text.replace(" ", "").replace("-", "")


def _digit_list(text):
    body = _strip_separators(text)
    if any(c not in _DIGITS for c in body):
        raise ValueError("non-digit character in %r" % (text,))
    return [int(c) for c in body]


def luhn_valid(text):
    """Return True when the digits in text pass the Luhn check.

    Spaces and hyphens are ignored. Any other non-digit character raises ValueError. Fewer
    than two digits (including empty input) returns False. Counting from the rightmost digit,
    every second digit (the 2nd, 4th, ...) is doubled and, when the double exceeds 9, reduced
    by 9; the number is valid when the digit sum is a multiple of 10.
    """
    digits = _digit_list(text)
    if len(digits) < 2:
        return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


def luhn_check_digit(payload):
    """Return the Luhn check digit (an int 0..9) to append to a payload of digits.

    Spaces and hyphens in payload are ignored. The payload's rightmost digit is the one that
    gets doubled, because the check digit itself will sit to its right. Raises ValueError for
    an empty payload (no digits) or any other non-digit character.
    """
    digits = _digit_list(payload)
    if not digits:
        raise ValueError("payload has no digits")
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 0:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return (10 - total % 10) % 10


def isbn10_check_char(first9):
    """Return the ISBN-10 check character for nine digits: "0".."9" or "X".

    Spaces and hyphens are ignored. The nine digits are weighted 10, 9, ..., 2 from the left;
    the check value is the number that brings the weighted sum to a multiple of 11, and the
    value 10 is written as upper-case "X". Raises ValueError unless exactly nine digits remain.
    """
    digits = _digit_list(first9)
    if len(digits) != 9:
        raise ValueError("need exactly 9 digits")
    total = sum(w * d for w, d in zip(range(10, 1, -1), digits))
    value = (11 - total % 11) % 11
    return "X" if value == 10 else str(value)


def isbn10_valid(text):
    """Return True when text is a valid ISBN-10, else False (never raises).

    Spaces and hyphens are ignored. After that the text must be ten characters: nine digits
    followed by a digit, "X" or "x" (X means 10 and is only allowed in the last place). The
    ten values weighted 10, 9, ..., 1 from the left must sum to a multiple of 11.
    """
    body = _strip_separators(text)
    if len(body) != 10:
        return False
    if any(c not in _DIGITS for c in body[:9]) or body[9] not in _DIGITS + "Xx":
        return False
    vals = [int(c) for c in body[:9]] + [10 if body[9] in "Xx" else int(body[9])]
    return sum(w * v for w, v in zip(range(10, 0, -1), vals)) % 11 == 0


def ean13_check_digit(first12):
    """Return the EAN-13 / ISBN-13 check digit (an int 0..9) for twelve digits.

    Spaces and hyphens are ignored. Digits are weighted 1, 3, 1, 3, ... from the left (the
    first digit has weight 1); the check digit completes the weighted sum to a multiple of 10.
    Raises ValueError unless exactly twelve digits remain.
    """
    digits = _digit_list(first12)
    if len(digits) != 12:
        raise ValueError("need exactly 12 digits")
    total = sum(d * (3 if i % 2 else 1) for i, d in enumerate(digits))
    return (10 - total % 10) % 10


def isbn13_valid(text):
    """Return True when text is a valid ISBN-13, else False (never raises).

    Spaces and hyphens are ignored. The remaining text must be thirteen digits starting with
    978 or 979 whose last digit equals ean13_check_digit of the first twelve.
    """
    body = _strip_separators(text)
    if len(body) != 13 or any(c not in _DIGITS for c in body):
        return False
    if body[:3] not in ("978", "979"):
        return False
    return int(body[12]) == ean13_check_digit(body[:12])


def isbn10_to_isbn13(text):
    """Convert a valid ISBN-10 to its ISBN-13 form as a 13-digit string without separators.

    The result is "978" + the first nine digits + a newly computed ean13_check_digit.
    Raises ValueError when text is not a valid ISBN-10 according to isbn10_valid.
    """
    if not isbn10_valid(text):
        raise ValueError("not a valid ISBN-10: %r" % (text,))
    core = "978" + _strip_separators(text)[:9]
    return core + str(ean13_check_digit(core))


def mod97(text):
    """Return the remainder modulo 97 of an alphanumeric string read as one big number.

    Digits stand for themselves and letters (either case) expand to two digits, A=10 through
    Z=35, so "A1" is the number 101. The string must be non-empty and contain only ASCII
    letters and digits, otherwise ValueError is raised. Returns an int in 0..96.
    """
    if not text or any(c not in _ALNUM for c in text):
        raise ValueError("expected a non-empty alphanumeric string")
    r = 0
    for c in text:
        for d in str(int(c, 36)):
            r = (r * 10 + int(d)) % 97
    return r


def iban_check_digits(country, bban):
    """Return the two IBAN check digits as a zero-padded string such as "82".

    country is a two-letter code (either case) and bban the basic account number (letters and
    digits only, spaces not allowed). The result is 98 minus mod97(bban + country + "00"),
    always between "02" and "98". Raises ValueError for a country that is not two ASCII
    letters or a bban that is empty or not alphanumeric.
    """
    if len(country) != 2 or not country.isalpha() or not country.isascii():
        raise ValueError("country must be two ASCII letters")
    if not bban:
        raise ValueError("bban must not be empty")
    return "%02d" % (98 - mod97(bban + country + "00"))


def iban_valid(iban):
    """Return True when iban looks like a well-formed IBAN with correct check digits.

    Spaces are ignored and letters may be in either case. After that the text must be 15 to
    34 characters long, begin with two letters then two digits, and continue with letters or
    digits. The first four characters are moved to the end and the result must satisfy
    mod97 == 1. Never raises.
    """
    body = iban.replace(" ", "").upper()
    if not 15 <= len(body) <= 34:
        return False
    if not (body[:2].isalpha() and body[:2].isascii() and body[2:4].isdigit() and body[2:4].isascii()):
        return False
    if any(c not in _ALNUM for c in body):
        return False
    return mod97(body[4:] + body[:4]) == 1
