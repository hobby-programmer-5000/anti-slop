"""Helpers for working with single CSV records and small CSV texts.

The dialect is plain: fields are quoted with double quotes, a quote inside a quoted field is written
as two quotes, and records end at a line break. Everything works on in-memory strings and lists.
"""

import re

_NUMBER = re.compile(r"[+-]?\d+(\.\d+)?\Z")
_FORMULA_LEADS = "=+-@\t\r"


def _check_delimiter(delimiter):
    if not isinstance(delimiter, str) or len(delimiter) != 1 or delimiter in '"\r\n':
        raise ValueError("delimiter must be one character other than a quote or line break")


def split_line(line, delimiter=","):
    """Split one record into a list of field strings.

    A field starting with a double quote is quoted: it ends at the next single quote, and two quotes
    in a row stand for one literal quote. After a closing quote only a delimiter or the end of the
    line may follow, otherwise ValueError is raised. A missing closing quote raises ValueError.
    Quotes in the middle of an unquoted field are literal. The empty string gives [""] (one empty
    field) and a trailing delimiter gives a final empty field. delimiter must be one character that
    is not a quote or line break, else ValueError.
    """
    _check_delimiter(delimiter)
    fields = []
    i = 0
    n = len(line)
    while True:
        if i < n and line[i] == '"':
            i += 1
            buf = []
            while True:
                if i >= n:
                    raise ValueError("unterminated quoted field")
                ch = line[i]
                if ch == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        buf.append('"')
                        i += 2
                        continue
                    i += 1
                    break
                buf.append(ch)
                i += 1
            fields.append("".join(buf))
            if i >= n:
                break
            if line[i] != delimiter:
                raise ValueError("text after closing quote")
            i += 1
        else:
            j = line.find(delimiter, i)
            if j < 0:
                fields.append(line[i:])
                break
            fields.append(line[i:j])
            i = j + 1
    return fields


def join_fields(fields, delimiter=","):
    """Join strings into one record, quoting only the fields that need it.

    A field is quoted when it contains the delimiter, a double quote, CR or LF, or when it starts or
    ends with a space. Quotes inside a quoted field are doubled. An empty string is written as ""
    only when it is the sole field of the record, so that [""] and [] differ. An empty list gives "".
    A non-string field raises TypeError. delimiter is validated as in split_line.
    """
    _check_delimiter(delimiter)
    out = []
    for f in fields:
        if not isinstance(f, str):
            raise TypeError("fields must be strings")
        needs = (delimiter in f or '"' in f or "\n" in f or "\r" in f
                 or f.startswith(" ") or f.endswith(" ")
                 or (f == "" and len(fields) == 1))
        out.append('"' + f.replace('"', '""') + '"' if needs else f)
    return delimiter.join(out)


def count_fields(line, delimiter=","):
    """Return how many fields split_line would return, without building them.

    The empty line counts as 1 field. Only a quote at the very start of a field opens a quoted
    section. Text after a closing quote is not validated. An unterminated quoted field or a bad
    delimiter raises ValueError.
    """
    _check_delimiter(delimiter)
    count = 1
    in_quotes = False
    at_start = True
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if in_quotes:
            if ch == '"':
                if i + 1 < n and line[i + 1] == '"':
                    i += 1
                else:
                    in_quotes = False
        elif at_start and ch == '"':
            in_quotes = True
            at_start = False
        elif ch == delimiter:
            count += 1
            at_start = True
        else:
            at_start = False
        i += 1
    if in_quotes:
        raise ValueError("unterminated quoted field")
    return count


def column_index(header_line, name, delimiter=","):
    """Return the 0-based position of the column called name in a header record.

    Header cells and name are compared after stripping surrounding whitespace and case folding.
    When several columns match, the leftmost wins. Raises KeyError(name) when nothing matches.
    """
    wanted = name.strip().casefold()
    for idx, cell in enumerate(split_line(header_line, delimiter)):
        if cell.strip().casefold() == wanted:
            return idx
    raise KeyError(name)


def unquote_field(raw):
    """Return the value of one raw field as it appears in a record.

    If raw has at least two characters and both starts and ends with a double quote, the outer
    quotes are removed and each doubled quote inside becomes one quote; a lone quote inside raises
    ValueError. Any other text, including a single quote character, is returned unchanged.
    """
    if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
        inner = raw[1:-1]
        if '"' in inner.replace('""', ""):
            raise ValueError("unescaped quote inside quoted field")
        return inner.replace('""', '"')
    return raw


def escape_formula(field):
    """Neutralise a field that a spreadsheet could read as a formula.

    If the first character is one of = + - @ tab or CR, a single quote is put in front, except that
    text made only of an optional sign, digits and an optional decimal part (such as "-5" or
    "+2.50") is returned unchanged. The empty string and all other text are unchanged.
    """
    if field and field[0] in _FORMULA_LEADS and not _NUMBER.match(field):
        return "'" + field
    return field


def split_records(text):
    """Split CSV text into raw record strings, keeping line breaks that sit inside quotes.

    Records end at LF, CRLF or a lone CR outside quotes. Every double quote character toggles the
    quoted state, so literal quotes in unquoted fields are not supported. Blank records are dropped,
    the text need not end with a line break, and records keep their quotes. Raises ValueError if the
    text ends inside quotes.
    """
    records = []
    buf = []
    in_quotes = False
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == '"':
            in_quotes = not in_quotes
            buf.append(ch)
        elif ch in "\r\n" and not in_quotes:
            if ch == "\r" and i + 1 < n and text[i + 1] == "\n":
                i += 1
            if buf:
                records.append("".join(buf))
                buf = []
        else:
            buf.append(ch)
        i += 1
    if in_quotes:
        raise ValueError("text ends inside a quoted field")
    if buf:
        records.append("".join(buf))
    return records


def rows_to_text(rows, delimiter=",", newline="\n"):
    """Render rows (lists of strings) as CSV text.

    Each row is written with join_fields and followed by newline, including the last one, so the
    text of n rows ends with exactly one newline; no rows gives "". An empty row becomes an empty
    line. Errors from join_fields propagate.
    """
    return "".join(join_fields(row, delimiter) + newline for row in rows)
