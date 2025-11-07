"""
Byte Pair Encoding (BPE) module for encoding and decoding tokens.
"""
import json
import os


def load_merges(encoder_path):
    """
    Load BPE merges from encoder_5mn.json file.
    
    Args:
        encoder_path: Path to encoder_5mn.json file
        
    Returns:
        List of merge tuples [(p0, p1), ...] in merge order
    """
    with open(encoder_path, 'r', encoding='utf-8') as f:
        encoder_json = json.load(f)
    
    # Convert encoder_5mn.json format {"p0,p1": idx} to list of tuples [(p0, p1), ...]
    # sorted by idx to maintain merge order
    merges = []
    for key, idx in sorted(encoder_json.items(), key=lambda x: x[1]):
        p0, p1 = map(int, key.split(','))
        merges.append((p0, p1))
    
    return merges


def merge(ids, pair, idx):
    """
    Merge a pair of tokens in the sequence.
    
    Args:
        ids: List of token IDs
        pair: Tuple of (p0, p1) to merge
        idx: New token ID to use for the merged pair
        
    Returns:
        New list of token IDs with merged pairs
    """
    newids = []
    i = 0
    while i < len(ids):
        if i < len(ids) - 1 and ids[i] == pair[0] and ids[i + 1] == pair[1]:
            newids.append(idx)
            i += 2
        else:
            newids.append(ids[i])
            i += 1
    return newids


def encode_text(text, merges):
    """
    Encode text using BPE merges.
    
    Args:
        text: Input text string
        merges: List of merge tuples [(p0, p1), ...]
        
    Returns:
        List of token IDs
    """
    # Start with UTF-8 bytes
    ids = list(text.encode("utf-8"))
    
    # Apply all merges in order
    for idx, pair in enumerate(merges, start=256):
        ids = merge(ids, pair, idx)
    
    return ids


def decode_ids(ids, merges):
    """
    Decode token IDs back to text.
    
    Args:
        ids: List of token IDs
        merges: List of merge tuples [(p0, p1), ...]
        
    Returns:
        Decoded text string
    """
    # Build reverse merge map
    reverse_merges = {256 + i: pair for i, pair in enumerate(merges)}
    
    # Recursive expand helper
    def expand_token(i):
        if i < 256:
            return [i]
        elif i in reverse_merges:
            a, b = reverse_merges[i]
            return expand_token(a) + expand_token(b)
        else:
            return []
    
    # Expand all tokens
    expanded = []
    for i in ids:
        expanded.extend(expand_token(i))
    
    # Filter to valid bytes and decode
    expanded = [b for b in expanded if 0 <= b < 256]
    return bytes(expanded).decode("utf-8", errors="ignore")

