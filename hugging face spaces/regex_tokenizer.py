"""
Regex-based tokenizer module for Marathi text.
Handles Devanagari script, numbers, currency, hashtags, and punctuation.
"""
import regex as re

# Token regex pattern for Marathi text
TOKEN_RE = re.compile(
    r"""
    (?:
        # 1) Currency + number (no inner spaces) or plain number, optional percent.
        (?:(?:(?:₹|Rs\.?|INR)\s?\p{Nd}+(?:[.,]\p{Nd}+)*)|\p{Nd}+(?:[.,]\p{Nd}+)*)
        (?:%)?
        |
        # 2) Hashtags/mentions consisting of Unicode letters/marks/numbers/underscore.
        [@#][\p{L}\p{M}\p{N}_]+
        |
        # 3) Word (Latin or Devanagari) with optional hyphenated parts and optional
        #    ellipsis (".." or "…") plus trailing !/?; absorb all leading soft whitespace.
        [\p{Zs}\t]*
        (?:[\p{Devanagari}\p{Latin}\p{M}\p{Nd}]+(?:-[\p{Devanagari}\p{Latin}\p{M}\p{Nd}]+)*)
        (?:\.{2,}[!?]*|…+[!?]*)?
        |
        # 4) Pure Devanagari cluster(s) (keeps matras + virama + ZWJ/ZWNJ together).
        [\p{Devanagari}\p{M}\u200C\u200D]+(?:-[\p{Devanagari}\p{M}\u200C\u200D]+)*
        |
        # 5) Standalone hyphen token; absorb all leading soft whitespace with it.
        [\p{Zs}\t]*-
        |
        # 6) Punctuation/symbol runs except ., !, ?, …, and hyphen (handled separately).
        [^\p{L}\p{M}\p{N}\s.!?…-]+
        |
        # 7) Whitespace; use lazy quantifier so surplus spaces become standalone chunks.
        \s+?
    )
    """,
    re.VERBOSE | re.UNICODE
)


def tokenize(text):
    """
    Tokenize text using regex pattern.
    
    Args:
        text: Input text string
        
    Returns:
        List of token strings
    """
    return re.findall(TOKEN_RE, text)

