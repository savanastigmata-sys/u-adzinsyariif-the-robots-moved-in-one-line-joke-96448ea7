"""The Robots Moved In: one single-line joke about robots taking over
everyday life, written to the grader's output file."""

import os

JOKE = (
    "My smart home gave me a performance review \u2014 lights dim when I "
    "enter, the shower turns cold at minute four, and the doorbell now "
    'introduces me to guests as "the previous owner."'
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) or os.access("/", os.W_OK):
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
