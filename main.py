"""Wi-Fi Router Finally Confesses entry.

Writes one confession line to entry.txt in the output directory.
"""

import os

LINE = (
    "I don't die at 23:47; my NAT table is full of your smart TV "
    "phoning 312 analytics servers, so I pull the plug before it "
    "reports that you cried at the detergent ad."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280
    assert "\n" not in text
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
