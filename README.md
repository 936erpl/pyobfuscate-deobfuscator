# pyobfuscate-deobfuscate

A deobfuscator for stubs produced by `pyobfuscate.py` (Machine1337's "Python Obfuscator 3"). Reverses the byte-shuffling transform and recovers the original source code.

## Why this works

`pyobfuscate.py` obfuscates a payload with a fixed, keyless transform called `nullifysec`: it reverses the byte array and subtracts 3 from every byte, repeated 3 times in a row. The result is UTF-8 decoded and embedded as a raw triple-quoted string literal inside the generated `stub.py`, along with an inline decoder function that does the exact inverse (reverse + add 3, 3 times) before calling `eval(compile(...))` to run it.

Unlike a key-based crypter, there's no secret here at all — the transform is fixed by the obfuscator's source code, not randomized per run. Only the variable names are randomized. Anyone who knows the algorithm (or just reads the stub's own decoder, which is included in every stub) can reverse it instantly.

## How it works

1. Reads `stub.py` and extracts the raw string literal (`r"""..."""`) containing the obfuscated payload — matched by pattern, not by variable name, since names are randomized per run.
2. Encodes that string back to UTF-8 bytes.
3. Applies the inverse transform: reverse the byte array and add 3 to every byte, repeated 3 times — undoing the obfuscator's reverse-and-subtract-3 step exactly.
4. Decodes the result as UTF-8 and prints the original source.

No `eval()` involved — the payload is only ever parsed and printed, never executed.

## Usage

```bash
python deobfuscate.py stub.py
```

If no path is given, it defaults to `stub.py` in the current directory.

## Disclaimer

Built for educational purposes — to understand how simple obfuscation schemes work and why a fixed, keyless byte transform provides no real protection once the algorithm is known. Use only on files you own or have authorization to analyze.
