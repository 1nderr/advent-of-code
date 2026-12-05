def plain(a):
    return lambda dv: int(f"{dv}{a}") if dv != 0 else a


def star(a):
    return lambda dv: dv * a


def slash(a):
    return lambda dv: dv // a


def arrow(a, b):
    return lambda dv: int(str(dv).replace(str(a), str(b)))


def octal():
    return lambda dv: int(oct(dv)[2:])


def bksp():
    return lambda dv: dv // 10


def bfs(dv, level, nums, buttons):
    if level > 3:
        return
    nums.add(dv)
    for button in buttons:
        bfs(button(dv), level + 1, nums, buttons)


buttons_raw = "[1->9] [*7] [oct] [0->9] [3] [bksp] [*9] [/2] [6]"
buttons = []
for b in buttons_raw.split():
    b = b.strip("[").strip("]")
    if "->" in b:
        nums = b.split("->")
        buttons.append(arrow(int(nums[0]), int(nums[1])))
    elif b[0] == "*":
        buttons.append(star(int(b[1])))
    elif b[0] == "/":
        buttons.append(slash(int(b[1])))
    elif b[0] == "o":
        buttons.append(octal())
    elif b[0] == "b":
        buttons.append(bksp())
    else:
        buttons.append(plain(int(b)))

nums = set()
bfs(0, 0, nums, buttons)
print(sum(nums))
