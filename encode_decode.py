"""
TODO header
Author: Lindsey Turner
Date: 10/22/25
"""

from Shannon import Shannon
import os

################################################################################
# MAIN
################################################################################

def main():
    # TODO
    BIG = "data/vaccine_tweets_codes_source.csv"
    SMALL = "data/vaccine_tweets_to_encode.csv"       # to encode
    OUT_PATH = "output/vaccine_tweets_encoded.txt"

    # 1) Build probabilities from the BIG tweets file (ISO-8859-1)
    big_text = read_file(BIG, encode="ISO-8859-1")
    print("chars in big_text:", len(big_text))
    print("first 150 chars:", big_text[:150])
    probs = char_probabilities(big_text)

    # testing to make sure top 10 probs look right
    top10 = sorted(probs.items(), key=lambda kv: kv[1], reverse=True)[:10]
    print("top chars:", top10)
    # Expect something like: [(' ', 0.18), ('e', 0.095), ('a', ...), ...]

    # 2) Create the Shannon encoder from those probabilities
    sh = Shannon(probs)
    print("codebook size:", len(sh.enc))

     # 3) Read the SMALL tweets file (same encoding)
    small_text = read_file(SMALL, encode="ISO-8859-1")

    # 4) Encode it to a long 0/1 string
    encoded_bits = sh.encode(small_text)

    # 5) Write the encoded bits to OUT_PATH
    os.makedirs("output", exist_ok=True)
    write_file(OUT_PATH, encoded_bits)


    SECRET_BITS = "data/secrete_message_to_decode.txt"
    SECRET_OUT  = "output/secret_message_decoded.txt"

    # 1) read the secret bitstring
    secret_bits = read_file(SECRET_BITS)

    # 2) decode using the SAME Shannon instance built from the big_text char probs
    print(secret_bits[:150])
    secret_text = sh.decode(secret_bits)
    print("secret text first 150 chars:", secret_text[:150])

    # 3) write the decoded test to SECRET_OUT
    os.makedirs("output", exist_ok=True)
    write_file(SECRET_OUT, secret_text)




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

def char_probabilities(text: str) -> dict[str, float]:
    '''
    Given a text string, return a dictionary mapping each character to its probability.
    '''
    counts = {}
    for ch in text:
        if ch not in counts:
            counts[ch] = 0
        counts[ch] += 1

    total_chars = len(text)
    probs = {}
    for ch, c in counts.items():
        probs[ch] = c / total_chars
    return probs

if __name__ == "__main__":
    main()
