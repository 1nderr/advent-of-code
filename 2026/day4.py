from itertools import product

barcodes_raw = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
barcodes = barcodes_raw.strip().split("\n")
total = 0


def match(s, b, indices):
    for i in indices:
        if s[i] != b[i]:
            return False
    return True


for barcode in barcodes:
    if barcode.count("?") == len(barcode):
        total += 1
        continue

    n = 0
    indices = []

    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        indices.append(i)

    for i in range(1, len(barcode) + 1):
        perms = product(set(barcode) - {"?"}, repeat=i)

        for perm in perms:
            barcode_new = "".join((perm * len(barcode))[: len(barcode)])
            if match(barcode_new, barcode, indices):
                n = len(perm)
                break

        if n > 0:
            total += n
            break

print(total)
