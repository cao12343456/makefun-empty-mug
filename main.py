"""Write the make.fun entry text to entry.txt in the output directory."""

import os

ENTRY = "It's 3 p.m., I'm empty, and the coffee machine is flirting with everyone else. Come refill me before I start replying-all."


def output_dir():
    # Prefer the mounted /output directory, fall back to a local folder.
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
