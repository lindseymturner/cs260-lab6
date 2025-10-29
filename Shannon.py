"""
TODO header
Author: Lindsey Turner
Date: 10/22/25
"""

from __future__ import annotations
from math import ceil, log2
from fractions import Fraction
from typing import Dict, Iterable, List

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

    def encode(orig_string: str) -> str:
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

        # find probability of each character in the string

        prob = 0.1

        
        pass

def decimal_to_binary(prob: float) -> str:
    '''
    Convert a decimal probability to its binary representation. We don't need to do the encode, 
    '''
    integer_part = int(prob)
    fractional_part = prob - integer_part
    
    
    pass



def char_encoding() -> dict:
    '''
    Create a dictionary mapping each character to its encoding and a reverse mapping (for decoding) .
    '''

    pass




################################################################################
# MAIN
################################################################################

def main():
    # TODO
    pass

if __name__ == "__main__":
    main()
