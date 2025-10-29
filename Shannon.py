"""
TODO header
Author: Lindsey Turner
Date: 10/22/25
"""

import math
from typing import Dict, Tuple

################################################################################
# CLASSES
################################################################################

class Shannon:


    def __init__(self, char_probs: dict):
        '''
        takes in a dictionary with probabilties for each character
        '''
        # TODO
        self.char_probs = char_probs
        # call helper methods that create another dictionary mapping each character to its encoding
        # Step 1: sort by probability (descending), tie-breaker by char
        items = sorted(char_probs.items(), key=lambda kv: (-kv[1], str(kv[0])))

        # Step 2: cumulative probabilities q_i for each symbol (as exact Fractions)
        # We use Fraction for exact binary expansion (no float rounding headaches).
        running = Fraction(0, 1)
        q: Dict[str, Fraction] = {}
        for ch, p in items:
            q[ch] = running
            running += Fraction.from_float(p).limit_denominator(10_000_000)

        pass

    def encode(text: str, enc: Dict[str, str]) -> str:
        '''
        take in a string of characters and return a string of 0's and 1's
        Idea:  Use fewer bits to encode values that appear more often
        • Multiply the decimal point number with 2
        • Take note of the number before the decimal
        point in the result
        • Multiply the result's value after and including
        the decimal point with 2
        • Repeat until the result is 1
        • Place the numbers we noted down after the
        decimal point in the order we got them

       use two pointers. left pointer keeps track of the start of a new sequence and right pointer keeps moving forward 
       until you find a substring that is in the reverse dictionary you created earlier 
       ({'10': 'A', '110': 'B', '0': 'C', '111': 'D'}). Then you move the left pointer and right pointer to the start of 
       a new sequence (index 1 more than the end of the previous code).
        '''


        out_bits = []
        for ch in text:
            if ch not in enc:
                raise KeyError(f"Character {ch!r} not in codebook.")
            out_bits.append(enc[ch])
        return "".join(out_bits)

    def decode(bits: str, dec: Dict[str, str]) -> str:
        """
        Two-pointer scan over the bitstring:
        move right pointer until bits[left:right] is a code we know,
        then output its symbol and reset left=right.
        """
        n = len(bits)
        left = 0
        out = []
        while left < n:
            right = left + 1
            found = False
            while right <= n:
                chunk = bits[left:right]
                if chunk in dec:
                    out.append(dec[chunk])
                    left = right
                    found = True
                    break
                right += 1
            if not found:
                raise ValueError("Bitstring cannot be decoded with this codebook.")
        return "".join(out)




    def decimal_to_binary(prob: float) -> str:
        '''
        Convert a decimal probability to its binary representation. We don't need to do the encode, 
        '''
        integer_part = int(prob)
        fractional_part = prob - integer_part
        
        
        pass

    
    def code_length(p: float) -> int:
        '''
        Calculate the average code length based on the character probabilities and their encodings.
        ceil(−𝒍𝒐𝒈𝟐p)
        '''
        if p <= 0:
            raise ValueError("Probabilities must be > 0.")
        return max(0, math.ceil(-math.log2(p)))

        

    def frac_to_binary_prefix(x: float, L: int) -> str:
        """
        Column 4 → take first L bits (after '0.') of x's binary expansion.
        Implements the multiply-by-2 method from the slide.
        Example: x = 0.75 → steps: 0.75*2=1.5 -> '1', keep .5; .5*2=1.0 -> '1' → '11'
        """
        if L <= 0:
            return ""
        if not (0.0 <= x < 1.0):
            # cumulative probs should be in [0,1)
            raise ValueError("x must be in [0,1).")
        bits = []
        frac = x
        for _ in range(L):
            frac *= 2
            if frac >= 1:
                bits.append("1")
                frac -= 1     # keep only the fractional part
            else:
                bits.append("0")
        return "".join(bits)
    

    def char_encoding(char_probs: Dict[str, float]) -> Tuple[Dict[str, str], Dict[str, str]]:
        """
        Input  (column 2):  {'A': 0.25, 'B': 0.125, 'C': 0.5, 'D': 0.125}
        Output (column 6):  ({'A':'10','B':'110','C':'0','D':'111'}, reverse_map)

        Steps (matching the slide):
        - sort chars by probability descending (ties broken by char for stability)
        - build cumulative probability q_i (column 3)
        - l_i = ceil(-log2 p_i) (column 5)
        - code_i = first l_i bits of binary(q_i) after '0.' (column 6)
        """
        if not char_probs:
            raise ValueError("char_probs cannot be empty")

        # Sort by probability (high → low), tie-breaker by char
        items = sorted(char_probs.items(), key=lambda kv: (-kv[1], str(kv[0])))

        # Cumulative probabilities (column 3)
        cumulative = {}
        run = 0.0
        for ch, p in items:
            cumulative[ch] = run
            run += p

        # Build enc map (column 6)
        enc: Dict[str, str] = {}
        for ch, p in items:
            L = code_length(p)                  # column 5
            q = cumulative[ch]                  # column 3
            bits = frac_to_binary_prefix(q, L)  # column 4 → keep L digits → column 6
            enc[ch] = bits if bits else "0"     # handle p=1 case → L=0; give "0" for simplicity

        # Reverse map for decoding
        dec = {bits: ch for ch, bits in enc.items()}
        return enc, dec

    




################################################################################
# MAIN
################################################################################

def main():
    # TODO
    pass

if __name__ == "__main__":
    main()
