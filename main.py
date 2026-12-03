"""make.fun one-liner entry: the funniest one-line excuse for being late to work.

Writes a single line (under 160 characters) to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

EXCUSE = "My satnav took me to work via a wedding, and I couldn't leave before the first dance."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
