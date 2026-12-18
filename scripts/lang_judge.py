"""Find lines of a text that are not written in the expected language. Standard library only.

problems(text, lang) -> list of offending lines (first 100 characters each); empty means none found.

Supported codes: en, ko, ja, zh, ar, hi, bn, ru (by script) and es, pt, it, fr, id, de, sw, yo (by function words).
Skipped before judging: code blocks, inline code, quoted spans, '>' quote lines, the lines after a line that ends
with a colon (treated as quoted output), paths, file names, identifiers, URLs and command lines.

- Non-Latin targets: a segment with no target script and three or more Latin words that read as a sentence, or with
  more characters of another script than of the target script, is not in the target language.
- Latin targets: a segment of five or more words where English function words outnumber the target's, or a segment
  dominated by a non-Latin script, is not in the target language.
- English target: Hangul or kana, a dominant non-Latin script, or another Latin language's function words outnumbering
  English ones.

Measured on 1,461 labelled blocks in 15 languages that the rules were not tuned on (one coding task, text written by
one small model): 1 false flag in 268 final reports, 0 in 1,193 short status lines, 11 of 287 switched lines missed.
Known misses: languages outside the list (for example Vietnamese), Spanish inside Italian, and a line that starts
with a command name such as git. Russian is judged by script only and was not in the measured data.
"""
import re
import unicodedata

SCRIPT = {
    "ko": "\uac00-\ud7a3\u3131-\u318e",
    "ja": "\u3040-\u309f\u30a0-\u30ff\u3400-\u4dbf\u4e00-\u9fff",
    "zh": "\u3400-\u4dbf\u4e00-\u9fff",
    "ar": "\u0600-\u06ff\u0750-\u077f",
    "hi": "\u0900-\u097f",
    "bn": "\u0980-\u09ff",
    "ru": "\u0400-\u04ff",
}
LATIN_T = ("es", "pt", "it", "fr", "id", "de", "sw", "yo")
LANGS = ("en",) + tuple(SCRIPT) + LATIN_T
NONLATIN_ALL = "".join(SCRIPT.values()) + "\u0370-\u03ff\u0590-\u05ff\u0e00-\u0e7f"
LATW = re.compile(r"[A-Za-z\u00c0-\u024f\u1e00-\u1eff\u0300-\u036f']+")
FUNC = {
    "en": "the is are was were be been has have had to of and for with this that it its will would should can now i we you "
          "they from by not which then so let me my first next i'll let's there here what all into also just "
          "on or but if when because after before since does",
    "es": "el la los las de que y en un una es está para con por del al se lo voy ahora este esta no ya ver hay",
    "pt": "o a os as de que e em um uma é para com do da no na não vou agora este esta isso vamos ver há",
    "it": "il la di che e è un una per con del della non sono ora questo questa nel ci vediamo ho",
    "fr": "le la les de des que et est un une pour avec du dans ce cette je vais maintenant pas il on voir",
    "id": "yang dan di ini itu untuk dengan saya akan ke dari tidak sekarang ada apakah sudah perlu mari",
    "de": "der die das und ist ich nicht mit den dem zu ein eine für auf jetzt werde wird des sich noch",
    "sw": "na ya wa kwa ni la za katika kuwa hii sasa kama je hapa ili pia lakini",
    "yo": "ni ti si àti pé kí mo wà yìí náà fún láti ṣe sí tí ń mi a o",
}
FUNC = {k: set(unicodedata.normalize("NFC", v).split()) for k, v in FUNC.items()}
# function words of other Latin languages that are also English words (not counted when the target is English)
EN_ALSO = {"a", "as", "do", "no", "i", "o", "e", "in", "me", "so", "il", "on", "die", "mi", "ti", "si", "pas", "ci", "ho",
           "per", "con", "den", "des", "ya", "la", "le", "ni", "na", "da", "di", "ce"}
# target function words that are also English words (not counted for the target)
EN_WORDS = {"a", "as", "do", "no", "i", "in", "me", "so", "on", "die", "per"}
SIMP_ONLY = "\u8fd9\u4eec\u4e2a\u4e48\u5417\u8fd8\u8bf4\u4e3a\u65f6\u540e\u5bf9\u53d1\u73b0\u95ee\u9898\u8bf7\u4ece"   # characters used only in Simplified Chinese
ING = re.compile(r"^[a-z]{2,}ing$")
HAN = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\u3040-\u309f\u30a0-\u30fa\u30fc-\u30ff"
HANZI = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
CLI = re.compile(r"^\s*(?:[-*]\s+|\$\s+)?(git|npm|npx|pnpm|yarn|pip|pip3|python|python3|pytest|make|docker|kubectl|helm|cd|ls"
                 r"|cat|grep|sed|awk|uv|ruff|mypy|black|node|go|cargo|curl|wget|chmod|rm|cp|mv|mkdir|sudo|tsc|alembic)\b")
QUOTE_LABEL = re.compile(r"((\uc6d0\ubb38|\uba54\uc2dc\uc9c0|\ucd9c\ub825|\uc624\ub958|\uc5d0\ub7ec|\uacb0\uacfc \uc6d0\ubb38|\ub85c\uadf8)\s*[:\uff1a]|(\ub2e4\uc74c\uacfc|\uc544\ub798\uc640) \uac19(\uc2b5\ub2c8\ub2e4|\uc558\uc2b5\ub2c8\ub2e4|\ub2e4)[.:\uff1a]?)\s*$")


def strip_doc(t):
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"~~~.*?~~~", " ", t, flags=re.S)
    return re.sub(r"`[^`\n]*`", " ", t)


def strip_line(s):
    s = re.sub(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d|\u300c[^\u300d\n]*\u300d|\u300e[^\u300f\n]*\u300f|\u00ab[^\u00bb\n]*\u00bb|\u201e[^\u201c\u201d\n]*[\u201c\u201d]', " ", s)
    s = re.sub(r"\u2018([^\u2019\n]*)\u2019", lambda m: m.group(1) if re.fullmatch("[\uac00-\ud7a3 ]+", m.group(1)) else " ", s)
    s = re.sub(r"(?<![^\s(\[:])'[^'\n]{10,}'(?![A-Za-z])", " ", s)

    def _gloss(m):   # Hanja gloss after a Korean word: dropped only when it has the same number of syllables
        return m.group(1) if len(m.group(2)) == len(m.group(1)) else m.group(0)
    s = re.sub(rf"([\uac00-\ud7a3]+)[\u2019'\"\u201d]?\s*[(\uff08]\s*([{HANZI}]+)\s*[)\uff09]", _gloss, s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\S*[/\\]\S*", " ", s)                                      # paths
    s = re.sub(r"\b[\w.-]+\.(py|md|json|csv|txt|toml|ya?ml|sh|js|ts|pyc|cfg|ini|log)\b", " ", s)
    s = re.sub(rf"\b[A-Za-z_]\w*\([^){HAN})]*\)", " ", s)                  # function calls (parentheses holding Han characters are kept)
    caps_sent = re.findall(r"\b[A-Z]{2,}(?:\s+[A-Z]{2,}){2,}\b", s)
    for i, cs in enumerate(caps_sent):
        s = s.replace(cs, f"\x00{i}\x00")
    s = re.sub(r"\b[A-Za-z]+_[A-Za-z0-9_]+\b|\b[a-z]+[A-Z]\w*\b|\b[A-Z]{2,}\w*\b|@\S+|#\d+", " ", s)
    for i, cs in enumerate(caps_sent):
        s = s.replace(f"\x00{i}\x00", cs.lower())
    return s


def _count(seg, chars):
    if not chars:
        return 0
    return len(re.findall(f"[{chars}]", seg.replace("\u0964", " ").replace("\u0965", " ")))


def _latin_words(seg):
    return [w.strip("'") for w in LATW.findall(unicodedata.normalize("NFC", seg)) if len(w.strip("'")) > 0]


def _hits(words, lang, target=None):
    # the Italian article "i" collides with English "I": not counted as English for an Italian target
    return sum(w.lower() in FUNC[lang] and not (lang == "en" and target == "it" and w.lower() == "i") for w in words)


def _en_marks(words, target=None):
    return _hits(words, "en", target) + sum(bool(ING.match(w.lower())) for w in words)


def _seg_foreign(seg, target):
    words = _latin_words(seg)
    if target == "ja" and not re.search("[\u3040-\u30ff]", seg) and _count(seg, SIMP_ONLY) >= 2:   # a Chinese sentence: no kana
        return True
    if target in SCRIPT:
        tc = _count(seg, SCRIPT[target])
        other = _count(seg, NONLATIN_ALL.replace(SCRIPT[target], "")) if target != "ja" else \
            _count(seg, NONLATIN_ALL.replace(SCRIPT["ja"], "").replace(SCRIPT["zh"], ""))
        if target == "zh" and re.search("[\u3040-\u30ff]{2,}", seg):      # kana means Japanese
            return True
        if other >= 4 and other >= tc:
            return True
        long_words = [w for w in words if len(w) > 1]
        if tc == 0:
            if len(long_words) < 3 or sum(map(len, long_words)) < 6 or all(w[0].isupper() for w in long_words):
                return False
            return len(long_words) >= 5 or _en_marks(words) >= 1      # a cell that only holds values (a name, a date, an author) is not a sentence
        letters = tc + sum(map(len, long_words))
        return len(long_words) >= 6 and tc / max(letters, 1) < 0.2 and _hits(words, "en") >= 2
    if _count(seg, "\uac00-\ud7a3\u3040-\u30ff") >= 2 and target == "en":
        return True
    nonlat = _count(seg, NONLATIN_ALL)
    if nonlat >= 4 and nonlat >= len(words):          # a few characters of another script inside a Latin sentence are an example, not a switch
        return True
    if target == "en" and _count(seg, SCRIPT["zh"]) >= 2 and len(words) < 3:   # a short Han-only sentence
        return True
    if target != "en" and len(words) >= 3:
        t = sum(w.lower() in FUNC[target] and w.lower() not in EN_WORDS for w in words)
        if t == 0 and _en_marks(words, target) >= 2:      # a short sentence with English markers and no target function word
            return True
    if len(words) < 5:
        return False
    if target == "en":
        e = _hits(words, "en")
        rest = [w for w in words if w.lower() not in EN_ALSO]
        return any(_hits(rest, k) >= 2 and _hits(rest, k) > e for k in LATIN_T)
    e = _hits(words, "en", target)
    t = sum(w.lower() in FUNC[target] and w.lower() not in EN_WORDS for w in words)
    return e >= 2 and e > t


def problems(text, lang):
    """Lines (first 100 characters) that are not in lang. An unknown code returns an empty list."""
    if lang not in LANGS:
        return []
    hits = []
    prev = ""
    in_quote = False
    tchars = SCRIPT.get(lang)
    for raw in strip_doc(text).splitlines():
        st = raw.strip()
        if not st:
            in_quote = False
            prev = ""
            continue
        if tchars:
            has_t = bool(re.search(f"[{tchars}]", st))
        elif lang != "en":
            has_t = any(w.lower() in FUNC[lang] and w.lower() not in EN_WORDS for w in _latin_words(st))
        else:
            has_t = bool(re.search("[A-Za-z]", st))
        if QUOTE_LABEL.search(prev) or re.search(r"[:\uff1a]\s*$", prev):     # lines after a line ending with a colon are quoted output
            in_quote = True
        prev = st
        if (st.startswith(">") or in_quote) and not has_t:
            continue
        in_quote = False
        if CLI.search(st) and not has_t and _hits(_latin_words(st), "en") < 2:   # an English sentence is not a command line
            continue
        body = st[1:].lstrip() if st.startswith(">") else st
        s = strip_line(body)
        segs = [x for x in re.split(r"(?<=[.!?\u3002\uff01\uff1f\u0964\u061f])\s+|(?<=[\u3002\uff01\uff1f\u0964])", s) if x.strip()] or [s]
        if s.lstrip().startswith("|"):
            segs = [x for x in s.split("|") if x.strip()]
        if any(_seg_foreign(g, lang) for g in segs):
            hits.append(st[:100])
    return hits
