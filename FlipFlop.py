def flipflop(r):
    e = len(r) - 1
    s = 0
    while (s < e):
        if r[s] != r[e]:
            return False
        s += 1
        e -= 1
    return True
r = (1,2,3,6,3,1)
if (flipflop(r)):
    print("The Tuple Is Flip Flop")
else:
    print("The Tuple Is Not Flip Flop")

        