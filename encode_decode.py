"""
TODO header
Author: Lindsey Turner
Date: 10/22/25
"""

################################################################################
# MAIN
################################################################################

def main():
    # TODO
    pass

################################################################################
# HELPER FUNCTIONS
################################################################################

def read_file(filename, encode="utf-8"):
    """
    This function reads in the contents of the file at the filename (string).
    The contents are returned as a string.
    """
    to_ret = ""
    file = open(filename, 'r', encoding=encode, newline="")
    for line in file:
        to_ret = to_ret + line
    file.close()
    return to_ret

def write_file(filename, output, encode="utf-8"):
    """
    This function writes output (string) to the file at the filename (string).
    """
    file = open(filename, 'w', newline="", encoding=encode)
    file.write(output)
    file.close()

if __name__ == "__main__":
    main()
