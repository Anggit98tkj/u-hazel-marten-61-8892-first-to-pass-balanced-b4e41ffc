"""Balanced brackets checker.

Reads the sole /input/<id>.in file and writes /output/<id>.out with one
line per input line: "true" when the line's brackets ()[]{} are balanced
and properly nested, otherwise "false". Every other character is ignored.
Lines end only at LF; empty lines are preserved.
"""

import os

# Bytes kept after filtering: the six brackets and LF. Working on raw bytes
# is safe for UTF-8 input because no multi-byte UTF-8 sequence contains a
# byte below 0x80, so bracket and LF bytes only ever mean themselves.
_KEEP = b"()[]{}" + bytes([10])
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# Expected closer for each opener byte, 0 for the three closers.
_CLOSER_FOR = [0] * 128
_CLOSER_FOR[40] = 41   # ( -> )
_CLOSER_FOR[91] = 93   # [ -> ]
_CLOSER_FOR[123] = 125  # { -> }


def solve(data):
    """Return the output bytes for the given input bytes."""
    if not data:
        return b""
    filtered = data.translate(None, _DELETE)
    lines = filtered.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not another line.
        lines.pop()

    out = []
    append = out.append
    closer_for = _CLOSER_FOR
    for line in lines:
        if not line:
            append(b"true\n")
            continue
        stack = bytearray()
        push = stack.append
        pop = stack.pop
        ok = True
        for c in line:
            closer = closer_for[c]
            if closer:
                push(closer)
            elif stack and stack[-1] == c:
                pop()
            else:
                ok = False
                break
        append(b"true\n" if ok and not stack else b"false\n")
    return b"".join(out)


def main():
    names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
