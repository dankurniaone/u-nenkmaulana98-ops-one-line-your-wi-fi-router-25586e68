import os
from pathlib import Path

LINE = (
    "I don't die at 11:47 p.m.; I kill every connection except Mom's tablet, "
    "because she pays the bill and Kevin was starting episode nine in 4K, "
    "calling it 'the last one' again."
)


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path("./output"))

    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
