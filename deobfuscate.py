import re
import sys


def deobfuscate(stub_path):
    with open(stub_path, "r", encoding="utf-8") as f:
        content = f.read()
    match = re.search(r'r"""(.*)"""', content, re.DOTALL)
    if not match:
        raise ValueError("Could not find obfuscated payload in stub")

    data = bytearray(match.group(1), "utf-8")
    for _ in range(3):
        flipped = bytearray(len(data))
        for i in range(len(data)):
            flipped[i] = data[len(data) - i - 1] + 3
        data = flipped

    return data.decode("utf-8")


if __name__ == "__main__":
    stub = sys.argv[1] if len(sys.argv) > 1 else "stub.py"
    print(deobfuscate(stub))
