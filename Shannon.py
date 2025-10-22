"""
TODO header
Author: Lindsey Turner
Date: 10/22/25
"""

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
        '''

        # find probability of each character in the string

        prob = 0.1

        result = 0
        while result != 1:
            prob = prob * 2
        pass

def char_encoding() -> dict:
    '''
    Create a dictionary mapping each character to its encoding.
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
