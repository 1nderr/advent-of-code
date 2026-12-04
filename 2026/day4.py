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


def perms(s, k):
    if k == 0:
        return [s]
    ret = []
    for c in "roygbv":
        s2 = s + c
        ret += perms(s2, k - 1)
    return ret


def scramble(s, b):
    for i in range(len(b)):
        if b[i] != "?":
            continue
        s = s[:i] + b[i] + s[i + 1 :]
    return s


for b in barcodes:
    qc = b.count("?")
    if qc >= len(b) - 1:
        total += 1
        continue

    x = -1
    y = len(b) - 1
    for i in range(len(b)):
        if b[i] != "?" and x == -1:
            x = i
        elif b[i] == "?" and x > -1:
            y = i - 1
            break

    if b[x:y+1] == b.replace("?", ""):
        print(b)
        total += len(b[x:y])
        continue

    n = 0
    s = b
    if qc == 0:
        while s != "":
            a = (s * len(b))[: len(b)]
            if scramble(a, b) == b:
                n = min(n, len(s)) if n != 0 else len(s)
            s = s[:-1]
        total += n
        continue

    for s in perms("", len(b)):
        if scramble(s, b) != b:
            continue

        while s != "":
            a = (s * len(b))[: len(b)]
            if scramble(a, b) == b:
                n = min(n, len(s)) if n != 0 else len(s)
            s = s[:-1]

        if n > 0 and n < len(s):
            break
    total += n

print(total)
