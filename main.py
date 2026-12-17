"""Write one short late-for-work excuse text to entry.txt.

Deterministic and offline: the same fixed message is written on every run.
The output directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise
/output, and is created if it does not exist yet.
"""

import os

# 24 words: a false-awakening dream shift, then the real panic.
MESSAGE = (
    "Boss, sorry, I got up, dressed, and worked two hours, then woke up. "
    "Dream-me crushed it; real me's two hours late and running now."
)


def main() -> None:
    # Stay inside both caps: 25 words for the brief, 180 chars for the gate.
    assert len(MESSAGE.split()) <= 25
    assert 1 <= len(MESSAGE) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
