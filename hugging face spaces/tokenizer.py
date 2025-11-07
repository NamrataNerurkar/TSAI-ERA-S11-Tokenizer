"""
Main tokenizer module that combines text cleaning, regex tokenization, and BPE encoding.
"""
import os
from text_cleaning import clean_marathi_text
from regex_tokenizer import tokenize
from bpe import load_merges, encode_text, decode_ids


class MarathiTokenizer:
    """Main tokenizer class for Marathi text."""
    
    def __init__(self, encoder_path="encoder_5mn.json"):
        """
        Initialize the tokenizer.
        
        Args:
            encoder_path: Path to encoder_5mn.json file with BPE merges
        """
        self.encoder_path = encoder_path
        self.merges = load_merges(encoder_path)
        # Build reverse merge map once for efficiency
        self.reverse_merges = {256 + i: pair for i, pair in enumerate(self.merges)}
    
    def encode(self, text, clean=True):
        """
        Encode text to token IDs.
        
        Args:
            text: Input text string
            clean: Whether to clean the text first (default: True)
            
        Returns:
            List of token IDs
        """
        if clean:
            text = clean_marathi_text(text)
        
        # Tokenize using regex
        tokens = tokenize(text)
        
        # Encode each token using BPE
        all_ids = []
        for token in tokens:
            token_ids = encode_text(token, self.merges)
            all_ids.extend(token_ids)
        
        return all_ids, tokens
    
    def decode(self, ids):
        """
        Decode token IDs back to text.
        
        Args:
            ids: List of token IDs
            
        Returns:
            Decoded text string
        """
        return decode_ids(ids, self.merges)
    
    def tokenize_with_info(self, text, clean=True):
        """
        Tokenize text and return tokens with their IDs.
        
        Args:
            text: Input text string
            clean: Whether to clean the text first (default: True)
            
        Returns:
            List of tuples (token_string, token_ids)
        """
        if clean:
            text = clean_marathi_text(text)
        
        tokens = tokenize(text)
        result = []
        
        for token in tokens:
            token_ids = encode_text(token, self.merges)
            result.append((token, token_ids))
        
        return result
    
    def get_bpe_tokens(self, text, clean=True):
        """
        Get individual BPE tokens with their string representations.
        
        Args:
            text: Input text string
            clean: Whether to clean the text first (default: True)
            
        Returns:
            List of tuples (bpe_token_string, bpe_token_id)
        """
        if clean:
            text = clean_marathi_text(text)
        
        tokens = tokenize(text)
        bpe_tokens = []
        
        for token in tokens:
            token_ids = encode_text(token, self.merges)
            # Decode each BPE token ID individually to get its string representation
            for token_id in token_ids:
                token_str = self._decode_single_token(token_id)
                bpe_tokens.append((token_str, token_id))
        
        return bpe_tokens
    
    def _decode_single_token(self, token_id):
        """
        Decode a single BPE token ID to its string representation.
        
        Args:
            token_id: Single BPE token ID
            
        Returns:
            String representation of the token
        """
        # Recursive expand helper
        def expand_token(i):
            if i < 256:
                return [i]
            elif i in self.reverse_merges:
                a, b = self.reverse_merges[i]
                return expand_token(a) + expand_token(b)
            else:
                return []
        
        # Expand this single token
        expanded = expand_token(token_id)
        
        # Filter to valid bytes and decode
        expanded = [b for b in expanded if 0 <= b < 256]
        return bytes(expanded).decode("utf-8", errors="ignore")

