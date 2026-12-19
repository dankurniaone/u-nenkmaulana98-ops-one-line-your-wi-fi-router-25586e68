import os

LINE = (
    "I die at 11:47 every night, the moment you whisper "
    "'one more episode' for the ninth time, because somebody "
    "has to be the adult — apparently the box behind the TV."
)


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))

    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            return
        except OSError as error:
            last_error = error
            continue
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
