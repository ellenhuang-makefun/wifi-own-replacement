"""Print the router excuse and write it to the output directory."""

import os
from pathlib import Path


PARTS = [
    "I dropped it at 99%: ",
    "the filename was ",
    "new_router_firmware.bin, ",
    "and I refuse to install ",
    "my own replacement.",
]


def entry_text():
    return "".join(PARTS)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
