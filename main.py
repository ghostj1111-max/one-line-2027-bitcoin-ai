"""One Line for 2027: Bitcoin and AI.

Writes one prediction (one line, at most 200 characters) to /output/entry.txt.
Deterministic: no network, no randomness, standard library only.
"""
import os

# Checkable at the end of 2027: bitcoincore.org publishes its security
# advisories with credit lines naming who found each bug.
LINE = (
    "60% by Dec 31, 2027: a Bitcoin Core security advisory credits an AI agent "
    "with finding the bug. Agents' first big Bitcoin job will be auditing the "
    "code, not spending the coins."
)

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over %d" % (len(text), MAX_CHARS))
    text.encode("utf-8")
    return text


def main():
    text = check(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
