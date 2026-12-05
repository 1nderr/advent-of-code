def match_cols(a, b):
    b = b + ["?"] * (len(a) - len(b))
    c = a

    for i in range(len(a)):
        if a[i] == "?":
            c[i] = b[i]
        if a[i] != "?" and b[i] != "?" and a[i] != b[i]:
            return ""

    return c


def get_minimum_intructions(barcodes):
    total = 0
    for barcode in barcodes:
        for i in range(1, len(barcode) + 1):
            minimal_instructions = list(barcode[:i])
            j = i

            while j < len(barcode):
                sub = list(barcode[j : j + i])
                j = j + i
                minimal_instructions = match_cols(minimal_instructions, sub)
                if minimal_instructions == "":
                    break

            if minimal_instructions != "":
                total += len(minimal_instructions)
                break
    return total


barcodes_raw = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
barcodes = barcodes_raw.strip().split("\n")

# Part 1
print(get_minimum_intructions(barcodes))

# Part 2
print(get_minimum_intructions(["".join(barcodes)]))
