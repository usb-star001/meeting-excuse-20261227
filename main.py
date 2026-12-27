"""Write the one-line meeting excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, Dana, I dreamed we'd finished at 3:40 and I was on my way "
    "home. I woke up putting my coat on. It isn't my coat."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
