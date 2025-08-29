import re
from typing import Iterable, List, Tuple

_num_re = re.compile(r'^\d+$')       # only digits (no sign, no decimals)
_alpha_re = re.compile(r'^[A-Za-z]+$')

def is_numeric_token(token: str) -> bool:
    return bool(_num_re.match(token))

def is_alpha_token(token: str) -> bool:
    return bool(_alpha_re.match(token))

def is_single_special(token: str) -> bool:
    return len(token) == 1 and not token.isalnum()

def split_even_odd(nums_as_str: Iterable[str]) -> Tuple[List[str], List[str], int]:
    even, odd = [], []
    total = 0
    for s in nums_as_str:
        try:
            n = int(s)
            total += n
            if n % 2 == 0:
                even.append(s)
            else:
                odd.append(s)
        except Exception:
            # numeric pattern should prevent exceptions
            pass
    return even, odd, total

def extract_alpha_chars_in_order(tokens: Iterable[str]) -> List[str]:
    # Extract every alphabetic character from tokens in order
    chars: List[str] = []
    for t in tokens:
        for ch in str(t):
            if ch.isalpha():
                chars.append(ch)
    return chars

def alternating_caps_from_reversed(chars: List[str]) -> str:
    # Reverse the list and apply alternating caps: index 0 => UPPER, 1 => lower, ...
    rev = list(reversed(chars))
    out_chars: List[str] = []
    for i, ch in enumerate(rev):
        out_chars.append(ch.upper() if i % 2 == 0 else ch.lower())
    return ''.join(out_chars)
