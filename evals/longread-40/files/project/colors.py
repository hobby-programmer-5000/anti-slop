"""Colour conversion and contrast helpers for sRGB colours.

Colours are 3-tuples of integer channels (r, g, b) in 0..255, or hex strings such as
"#1A2B3C". HSL values use hue in degrees, saturation and lightness as fractions in 0..1.
Contrast follows the WCAG 2.x relative luminance formula. Conversions between integer
channels and fractions are pure functions of their inputs and never touch gamma except in
relative_luminance.
"""
from math import floor

_HEX_DIGITS = "0123456789abcdefABCDEF"


def _check_channels(r, g, b):
    for v in (r, g, b):
        if not isinstance(v, int) or isinstance(v, bool) or not 0 <= v <= 255:
            raise ValueError("channel out of range 0..255: %r" % (v,))


def hex_to_rgb(text):
    """Parse a hex colour string into an (r, g, b) tuple of ints.

    Accepts "#rgb", "#rrggbb", "rgb" and "rrggbb" in any letter case; a three digit form
    doubles each digit, so "#fa0" is (255, 170, 0). Surrounding whitespace is not allowed.
    Raises ValueError for any other length, for non-hex characters, or for a '#' that is not
    the first character.
    """
    body = text[1:] if text.startswith("#") else text
    if len(body) not in (3, 6) or any(c not in _HEX_DIGITS for c in body):
        raise ValueError("not a hex colour: %r" % (text,))
    if len(body) == 3:
        body = "".join(c * 2 for c in body)
    return (int(body[0:2], 16), int(body[2:4], 16), int(body[4:6], 16))


def rgb_to_hex(r, g, b):
    """Format channels as an upper-case "#RRGGBB" string.

    Each channel must be an int in 0..255 inclusive (bools and floats are rejected);
    otherwise ValueError is raised. Always six digits, zero padded: (0, 5, 255) gives "#0005FF".
    """
    _check_channels(r, g, b)
    return "#%02X%02X%02X" % (r, g, b)


def shorthand_hex(r, g, b):
    """Return the shortest upper-case hex form of a colour.

    Returns "#RGB" when every channel has two identical hex digits (that is, the channel is
    divisible by 17, such as 0, 17, 34 or 255) and "#RRGGBB" otherwise. (255, 170, 0) gives
    "#FA0" and (255, 171, 0) gives "#FFAB00". Channels are validated like rgb_to_hex.
    """
    _check_channels(r, g, b)
    if r % 17 == 0 and g % 17 == 0 and b % 17 == 0:
        return "#%X%X%X" % (r // 17, g // 17, b // 17)
    return "#%02X%02X%02X" % (r, g, b)


def rgb_to_hsl(r, g, b):
    """Convert integer channels to (hue, saturation, lightness) floats.

    Hue is in [0, 360); saturation and lightness are in [0, 1]. Greys (all channels equal)
    return hue 0.0 and saturation 0.0. Pure red (255, 0, 0) is (0.0, 1.0, 0.5). Channels are
    validated like rgb_to_hex. Results are not rounded.
    """
    _check_channels(r, g, b)
    rf, gf, bf = r / 255.0, g / 255.0, b / 255.0
    hi = max(rf, gf, bf)
    lo = min(rf, gf, bf)
    light = (hi + lo) / 2.0
    d = hi - lo
    if d == 0:
        return (0.0, 0.0, light)
    sat = d / (1.0 - abs(2.0 * light - 1.0))
    if hi == rf:
        hue = 60.0 * (((gf - bf) / d) % 6.0)
    elif hi == gf:
        hue = 60.0 * ((bf - rf) / d + 2.0)
    else:
        hue = 60.0 * ((rf - gf) / d + 4.0)
    return (hue % 360.0, sat, light)


def hsl_to_rgb(h, s, l):
    """Convert hue (degrees), saturation and lightness (0..1) to integer channels.

    Hue is wrapped modulo 360, so -60 equals 300 and 360 equals 0. Saturation and lightness
    outside [0, 1] raise ValueError. Each channel is rounded half up (floor of value * 255 +
    0.5), so a mid grey with l = 0.5 is (128, 128, 128).
    """
    if not 0.0 <= s <= 1.0 or not 0.0 <= l <= 1.0:
        raise ValueError("saturation and lightness must be within 0..1")
    hp = (h % 360.0) / 60.0
    c = (1.0 - abs(2.0 * l - 1.0)) * s
    x = c * (1.0 - abs(hp % 2.0 - 1.0))
    base = [(c, x, 0.0), (x, c, 0.0), (0.0, c, x), (0.0, x, c), (x, 0.0, c), (c, 0.0, x)]
    r1, g1, b1 = base[min(int(hp), 5)]
    m = l - c / 2.0
    return tuple(floor((v + m) * 255.0 + 0.5) for v in (r1, g1, b1))


def relative_luminance(r, g, b):
    """Return the WCAG relative luminance of a colour as a float in [0, 1].

    Each channel is divided by 255 and linearised: values at or below 0.04045 use v / 12.92,
    larger ones use ((v + 0.055) / 1.055) ** 2.4. The weights are 0.2126, 0.7152 and 0.0722.
    Black gives 0.0 and white gives 1.0 (to floating point accuracy). Channels are validated
    like rgb_to_hex.
    """
    _check_channels(r, g, b)
    lin = []
    for v in (r, g, b):
        v = v / 255.0
        lin.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(c1, c2):
    """Return the WCAG contrast ratio between two (r, g, b) colours.

    The ratio is (L_light + 0.05) / (L_dark + 0.05) using relative_luminance, so it does not
    depend on argument order and lies between 1.0 and 21.0. The value is not rounded.
    """
    a = relative_luminance(*c1)
    b = relative_luminance(*c2)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def wcag_level(ratio, large_text=False):
    """Classify a contrast ratio as "AAA", "AA" or "fail".

    Normal text needs at least 7.0 for "AAA" and at least 4.5 for "AA". Large text needs at
    least 4.5 for "AAA" and at least 3.0 for "AA". Thresholds are inclusive and the ratio is
    compared as given, with no rounding, so 4.499 is "fail" for normal text.
    """
    aaa, aa = (4.5, 3.0) if large_text else (7.0, 4.5)
    if ratio >= aaa:
        return "AAA"
    if ratio >= aa:
        return "AA"
    return "fail"


def mix_colors(c1, c2, t):
    """Blend two (r, g, b) colours; t = 0 gives c1 and t = 1 gives c2.

    Each channel is c1 + (c2 - c1) * t rounded with Python's round(), which sends exact halves
    to the nearest even integer (so 2.5 becomes 2 and 3.5 becomes 4). t must be within [0, 1]
    inclusive, otherwise ValueError is raised. Channels are validated like rgb_to_hex.
    """
    _check_channels(*c1)
    _check_channels(*c2)
    if not 0.0 <= t <= 1.0:
        raise ValueError("t must be within 0..1")
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def hue_distance(h1, h2):
    """Return the smallest angle in degrees between two hues, in [0, 180].

    Hues are wrapped modulo 360 first, so 10 and 350 are 20 apart and 0 and 180 are 180
    apart. Fractions are kept (no rounding). Accepts any real numbers, including negatives.
    """
    return abs((h1 - h2 + 180.0) % 360.0 - 180.0)
