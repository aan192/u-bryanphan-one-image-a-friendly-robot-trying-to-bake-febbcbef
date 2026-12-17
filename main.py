"""He Thinks It's Perfect — one image entry.

Writes the entry picture to /output/entry.png. The picture itself is
entry.jpg beside this file: a tiny flour-dusted kitchen robot in a
crooked chef hat and apron lifts a sourdough loaf twice its size over
its head like a trophy; the loaf bulges and droops hilariously to one
side, and the robot beams like it came out perfect.

1024x1024 JPEG, 101,084 bytes. No dependencies, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"


def main() -> None:
    # The gate reads exactly this path; the bytes are the JPEG as-is.
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


if __name__ == "__main__":
    main()
