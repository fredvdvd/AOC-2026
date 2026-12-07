import sys

def distance(program: str) -> int:
    pos = total = 0
    for c in program.strip():
        step = (("roygbv".index(c) - pos) % 6) or 6  # same color = full lap
        total += step
        pos = (pos + step) % 6
    return total

if __name__ == "__main__":
    assert distance("obbvb") == 16
    assert distance("roygbv") == 11
    assert distance("vbgyor") == 30
    print(distance(sys.stdin.read()))
