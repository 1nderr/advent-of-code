def calc_min(s, b, indices, n):
    if n < len(s) and n != 0:
        return n

    for c in "".join(set(b)):
        s2 = s + c
        if not match(s2, b, indices):
            continue

        a = (s2 * len(b))[: len(b)]
        if match(a, b, indices):
            return len(s2)

        m = calc_min(s2, b, indices, n)
        n = min(n, m) if n != 0 else m
        if n <= len(s2):
            return n

    return n


def match(s, b, indices):
    for i in indices:
        if i < len(s) and s[i] != b[i]:
            return False
    return True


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

for b in barcodes:
    cleaned_b = b.replace("?", "")
    if cleaned_b == "" or cleaned_b == len(cleaned_b) * cleaned_b[0]:
        total += 1
        continue

    indices = []
    for i in range(len(b)):
        if b[i] == "?":
            continue
        indices.append(i)

    n = calc_min("", b, indices, 0)
    total += n


print(total)
