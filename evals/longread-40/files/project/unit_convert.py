"""Unit conversion tables for length, mass and temperature, plus a few display helpers.

Lengths convert through metres and masses through kilograms using the exact international
definitions (1 in = 0.0254 m, 1 lb = 0.45359237 kg). Unit names are short symbols
("km", "ft", "lb", "C"); length and mass names are matched case-insensitively and
temperature scales are matched case-insensitively too. All results are plain floats
unless a function says otherwise. Unknown unit names raise ValueError.
"""
from math import floor

_LENGTH_M = {
    "mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
    "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344, "nmi": 1852.0,
}
_MASS_KG = {
    "mg": 1e-6, "g": 0.001, "kg": 1.0, "t": 1000.0,
    "oz": 0.028349523125, "lb": 0.45359237, "st": 6.35029318,
}
_TEMPS = ("C", "F", "K", "R")
_SYSTEMS = {
    ("length", "metric"): ["mm", "m", "km"],
    ("length", "imperial"): ["in", "ft", "mi"],
    ("mass", "metric"): ["mg", "g", "kg", "t"],
    ("mass", "imperial"): ["oz", "lb"],
}


def _table(kind):
    if kind == "length":
        return _LENGTH_M
    if kind == "mass":
        return _MASS_KG
    raise ValueError("kind must be 'length' or 'mass': %r" % (kind,))


def _factor(table, unit):
    try:
        return table[unit.lower()]
    except KeyError:
        raise ValueError("unknown unit: %r" % (unit,)) from None


def supported_units(kind):
    """Return the unit symbols known for kind as a new list.

    kind is "length", "mass" or "temperature". Length and mass units are ordered from the
    smallest to the largest size, with equal sizes ordered by name. Temperature scales are
    returned as ["C", "F", "K", "R"] (Celsius, Fahrenheit, Kelvin, Rankine). Any other kind
    raises ValueError.
    """
    if kind == "temperature":
        return list(_TEMPS)
    table = _table(kind)
    return sorted(table, key=lambda u: (table[u], u))


def convert_length(value, from_unit, to_unit):
    """Convert a length between mm, cm, m, km, in, ft, yd, mi and nmi.

    Computed as value * factor(from) / factor(to) with factors in metres, so the result is
    a float and the sign is preserved. Unit names are case-insensitive; an unknown unit
    raises ValueError. 1 mi is exactly 1609.344 m and 1 nmi is exactly 1852 m.
    """
    return value * _factor(_LENGTH_M, from_unit) / _factor(_LENGTH_M, to_unit)


def convert_mass(value, from_unit, to_unit):
    """Convert a mass between mg, g, kg, t, oz, lb and st.

    Computed as value * factor(from) / factor(to) with factors in kilograms. "t" is the
    metric tonne (1000 kg) and "st" is the British stone (14 lb). Unit names are
    case-insensitive; an unknown unit raises ValueError.
    """
    return value * _factor(_MASS_KG, from_unit) / _factor(_MASS_KG, to_unit)


def _to_kelvin(value, unit):
    if unit == "C":
        return value + 273.15
    if unit == "F":
        return (value - 32.0) * 5.0 / 9.0 + 273.15
    if unit == "R":
        return value * 5.0 / 9.0
    return float(value)


def convert_temperature(value, from_unit, to_unit):
    """Convert a temperature between C, F, K and R (Rankine); names are case-insensitive.

    The value is first expressed in kelvin. A temperature below absolute zero raises
    ValueError; the kelvin figure is rounded to 9 decimal places before it is compared with
    0, so -273.15 C and -459.67 F are accepted. This check also runs when both units are the
    same, in which case the value is returned unchanged as a float. An unknown scale raises
    ValueError.
    """
    src, dst = from_unit.upper(), to_unit.upper()
    for u in (src, dst):
        if u not in _TEMPS:
            raise ValueError("unknown temperature scale: %r" % (u,))
    kelvin = _to_kelvin(value, src)
    if round(kelvin, 9) < 0:
        raise ValueError("below absolute zero")
    if src == dst:
        return float(value)
    if dst == "C":
        return kelvin - 273.15
    if dst == "F":
        return (kelvin - 273.15) * 9.0 / 5.0 + 32.0
    if dst == "R":
        return kelvin * 9.0 / 5.0
    return kelvin


def convert_temperature_delta(delta, from_unit, to_unit):
    """Convert a temperature difference (not a temperature) between C, F, K and R.

    Differences ignore the zero-point offsets: a change of 10 C is a change of 10 K and of
    18 F or 18 R. No absolute-zero check applies and the sign is preserved. Scale names are
    case-insensitive; an unknown scale raises ValueError.
    """
    size = {"C": 1.0, "K": 1.0, "F": 5.0 / 9.0, "R": 5.0 / 9.0}
    try:
        return delta * size[from_unit.upper()] / size[to_unit.upper()]
    except KeyError:
        raise ValueError("unknown temperature scale") from None


def best_unit(value, unit, kind, system="metric"):
    """Pick the most readable unit for a quantity and return (number, unit_symbol).

    kind is "length" or "mass"; system is "metric" (length mm, m, km; mass mg, g, kg, t) or
    "imperial" (length in, ft, mi; mass oz, lb). The quantity is expressed in the largest unit
    of that system in which its absolute value is at least 1, where a value within 1e-9 of 1
    counts as 1; so 1000 m is "km" and 12 in is "ft". Zero and values smaller than one of the
    smallest unit use the smallest unit. The returned number is the signed value in that
    unit, unrounded. Unknown kind, system or unit raises ValueError.
    """
    table = _table(kind)
    if (kind, system) not in _SYSTEMS:
        raise ValueError("unknown system: %r" % (system,))
    base = abs(value) * _factor(table, unit)
    names = _SYSTEMS[(kind, system)]
    chosen = names[0]
    for name in names:
        if round(base / table[name], 9) >= 1:
            chosen = name
    return (value * _factor(table, unit) / table[chosen], chosen)


def feet_inches(total_inches):
    """Split a length in inches into (feet, inches, eighths) integers.

    The length is first rounded to the nearest 1/8 inch, with exact halves of an eighth
    rounded up. Then 1 ft = 12 in and 1 in = 8 eighths, with inches in 0..11 and eighths in
    0..7; rounding can carry into the next inch or foot, so 11.99 gives (1, 0, 0). A
    negative input raises ValueError.
    """
    if total_inches < 0:
        raise ValueError("length must be non-negative")
    eighths_total = floor(total_inches * 8 + 0.5)
    feet, rest = divmod(eighths_total, 96)
    inches, eighths = divmod(rest, 8)
    return (feet, inches, eighths)


def pounds_to_stone(pounds):
    """Express a weight in pounds as whole (stone, pounds), where 1 st = 14 lb.

    The weight is rounded to a whole number of pounds with Python's round(), so an exact half
    goes to the even neighbour (2.5 gives 2, 3.5 gives 4, 13.5 gives 14 lb which is 1 st
    0 lb). The pounds part is in 0..13. A negative input raises ValueError.
    """
    if pounds < 0:
        raise ValueError("weight must be non-negative")
    return divmod(int(round(pounds)), 14)


def round_to_step(value, step):
    """Round value to the nearest multiple of step, with ties going away from zero.

    For example 2.25 with step 0.5 gives 2.5 and -2.25 gives -2.5, while 2.2 gives 2.0.
    step must be greater than 0, otherwise ValueError is raised. Zero returns 0.0.
    """
    if step <= 0:
        raise ValueError("step must be positive")
    q = floor(abs(value) / step + 0.5)
    return q * step if value >= 0 else -(q * step)
