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
pointer = 0


for barcode in barcodes:
    if "?" not in barcode:
        for i in range(1, len(barcode) + 1):
            if (barcode[:i] * len(barcode))[: len(barcode)] == barcode:
                total += i
                break
        continue

    minimal_instructions = barcode.replace("?", "")

    if minimal_instructions == "":
        total += 1
        continue

    if not "?" in barcode.strip("?"):
        total += len(barcode.strip("?"))
        continue

    n = 0
    while len(minimal_instructions) != len(barcode):
        pointer = 0
        candidate = barcode

        for i in range(len(barcode)):
            if barcode[i] == minimal_instructions[pointer]:
                pointer += 1
            if barcode[i] == "?":
                candidate = candidate.replace("?", minimal_instructions[pointer], 1)
                pointer += 1
            if pointer >= len(minimal_instructions):
                pointer = 0

        if (minimal_instructions * len(candidate))[: len(candidate)] == candidate:
            m = len(minimal_instructions)
            n = min(n, m) if n > 0 else m

        minimal_instructions += candidate.replace(minimal_instructions, "", 1)[0]

    total += n

print(total)
