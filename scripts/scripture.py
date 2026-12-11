"""Local, reference-keyed scripture lookup; never invent missing verses."""
from functools import lru_cache
from collections import defaultdict
import re
from pathlib import Path
from common import ROOT, CANONICAL_ORDER, CANONICAL_COUNTS

CODES = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SOL ISA JER LAM EZE DAN HOS JOE AMO OBA JON MIC NAH HAB ZEP HAG ZEC MAL MAT MAR LUK JOH ACT ROM 1CO 2CO GAL EPH PHI COL 1TH 2TH 1TI 2TI TIT PHM HEB JAM 1PE 2PE 1JO 2JO 3JO JUD REV'.split()
BOOK_CODES = dict(zip(CANONICAL_ORDER, CODES))
TRANSLATIONS = ('KJV', 'WEB')

@lru_cache(maxsize=None)
def load(translation):
    if translation not in TRANSLATIONS:
        raise ValueError(translation)
    books = defaultdict(dict)
    for line in (ROOT / 'data/scripture' / f'{translation.lower()}.txt').read_text(encoding='utf-8-sig').splitlines():
        m = re.fullmatch(r'(\w+) (\d+):(\d+) (.*)', line)
        if not m:
            raise ValueError(f'Invalid {translation} source line: {line!r}')
        code, ch, v, text = m.groups()
        key = (int(ch), int(v))
        if code not in CODES or key in books[code]:
            raise ValueError(f'Unexpected or duplicate {translation} reference: {code} {key}')
        books[code][key] = text
    if set(books) != set(CODES):
        raise ValueError(f'{translation}: canonical books incomplete')
    for book, code in BOOK_CODES.items():
        if {ch for ch, v in books[code]} != set(range(1, CANONICAL_COUNTS[book]+1)):
            raise ValueError(f'{translation}: chapter coverage mismatch for {book}')
    return books

def reference(row):
    book = row['book']
    prefix = 'Psalm' if book == 'Psalms' else book
    m = re.fullmatch(re.escape(prefix) + r' (\d+):(\d+)(?:-(\d+))?', row['verse'])
    if not m or int(m[1]) != row['chapter']:
        raise ValueError(f"Reference does not match row: {row['verse']}")
    chapter, first, last = int(m[1]), int(m[2]), int(m[3] or m[2])
    if last < first:
        raise ValueError(f"Invalid verse range: {row['verse']}")
    return BOOK_CODES[book], chapter, first, last

def passage(row, translation):
    code, ch, first, last = reference(row)
    verses = load(translation)[code]
    selected = [(ch, v) for v in range(first, last+1)]
    keys = sorted(verses)
    def entry(key):
        c, v = key
        return {'reference': f"{'Psalm' if row['book']=='Psalms' else row['book']} {c}:{v}",
                'text': verses.get(key, '')}
    # Context uses the immediate numbered neighbors, including chapter boundaries
    # within the same book; no cross-book context.
    before = [k for k in keys if k < selected[0]]
    after = [k for k in keys if k > selected[-1]]
    return {'key': [entry(k) for k in selected],
            'before': entry(before[-1]) if before else None,
            'after': entry(after[0]) if after else None}
