"""
Author: Lindsey Turner
Date: 10/22/25
Implements the Shannon encoding algorithm to create variable-length binary codes for characters based on their probabilities. 
Includes methods for encoding and decoding text using the Shannon code.
"""

import math
from typing import Dict

################################################################################
# CLASSES
################################################################################

class Shannon:

    

    def __init__(self, char_probs: dict):
        '''
        Initialize Shannon encoder using a dictionary of character probabilities.

        Parameters
        ----------
        char_probs : dict
            Dictionary mapping each character to its probability.

        Builds:
        --------
        self.enc : dict
            Maps each character to its Shannon code.
        self.enc_rev : dict
            Reverse mapping (code -> character) for decoding.
        '''
        
        self.char_probs = char_probs # do I need this line?

         # 1) sort by char_probs dict by probability (desc)
        pairs = list(char_probs.items())             # [('A',0.25), ('B',0.125), ...]
        pairs.sort(key=lambda kv: kv[1], reverse=True)  # sort prob descending

        print(pairs)

         # 2) cumulative probability q_i for each character
        self.cumulative = {}
        run = 0.0
        for ch, p in pairs:
            self.cumulative[ch] = run
            run += p
        print(self.cumulative)

        # 3) build enc map
        self.enc, self.enc_rev = self.get_encoding()
        print(self.enc)
        print(self.enc_rev)

    def decimal_to_binary(self, prob: float) -> str:
        '''
        Convert a decimal probability to its binary representation.
        • Multiply the decimal point number with 2
        • Take note of the number before the decimal
        point in the result
        • Multiply the result's value after and including
        the decimal point with 2
        • Repeat until the result is 1
        • Place the numbers we noted down after the
        decimal point in the order we got them
        '''
        
        if prob == 0:
            return "0"
        result = prob * 2
        result_str = ''
        result_str += str(math.floor(result))
        fractional_part = result - math.floor(result)
        while fractional_part != 0:
            result = fractional_part * 2
            result_str += str(math.floor(result))
            fractional_part = result - math.floor(result)
        return result_str
    
    def get_encoding(self) -> tuple[Dict[str, str], Dict[str, str]]:
        '''
        Construct both encoding and reverse-encoding dictionaries.

        For each character:
            - compute code length L = ceil(-log2(p))
            - convert cumulative probability to binary
            - take the first L bits of that binary string as its Shannon code
        Returns
        -------
        (encoding_dict, reverse_encoding_dict)
        '''
        encoding_dict = {}
        reverse_encoding_dict = {}
        for ch, p in self.char_probs.items():
            # number of bits to keep
            L = max(0, math.ceil(-math.log2(p)))
            # binary version of cumulative prob
            binary = self.decimal_to_binary(self.cumulative[ch])
            # pad or trim to L bits
            code = binary + '0' * (L - len(binary))
            encoding_dict[ch] = code
            reverse_encoding_dict[code] = ch
        return encoding_dict, reverse_encoding_dict

    def encode(self, text: str) -> str:
        '''
        take in a string of characters and return a string of 0's and 1's
        Idea:  Use fewer bits to encode values that appear more often
        '''
        bits = ""
        for ch in text:
            bits += self.enc[ch]
        return bits
    
    def decode(self, bits: str) -> str:
        '''
        Decode a binary string back into text using the reverse map.

        Uses two-pointer technique:
            - left marks start of codeword
            - right expands until bits[left:right] is in the reverse dict
        '''
        left = 0
        right = 1
        decoded = ""
        while right <= len(bits):
            code = bits[left:right]
            if code in self.enc_rev:
                decoded += self.enc_rev[code]
                left = right
            right += 1
        return decoded


################################################################################
# MAIN
################################################################################

def main():
    # TODO
    char_probs = {"A": 0.25, "B": 0.125, "C": 0.5, "D": 0.125}
    shannon = Shannon(char_probs)
    for num in [0.0, 0.5, 0.75, 0.875]:
        binary_repr = shannon.decimal_to_binary(num)
        print(f"{num} -> {binary_repr}")

    orig = "ABAACDDBACCDAAABDBBABCDDCBA"
    encoded = shannon.encode(orig)
    print(f"Original: {orig}")
    print(f"Encoded:  {encoded}")
    decoded = shannon.decode(encoded)
    print(f"Decoded:  {decoded}")
    assert decoded == orig


if __name__ == "__main__":
    main()
