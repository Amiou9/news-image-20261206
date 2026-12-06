"""Copy the pre-rendered front page to the output directory.

Only the Python standard library is used. The newspaper image is built
before submission and stored as entry.png next to this file; the program
checks it is a real PNG of sane size and copies it to /output/entry.png.
"""
import os
import shutil

OUT = "/output/entry.png"
LIMIT = 5 * 1024 * 1024


def check_png(path):
    """Reject anything that is not a well-formed PNG with real dimensions."""
    with open(path, "rb") as handle:
        magic = handle.read(24)
    if len(magic) < 24:
        raise ValueError("entry.png is too short to be a PNG")
    if magic[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png has a bad PNG signature")
    if magic[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width = int.from_bytes(magic[16:20], "big")
    height = int.from_bytes(magic[20:24], "big")
    if width < 1 or height < 1:
        raise ValueError("entry.png has zero width or height")
    with open(path, "rb") as handle:
        handle.seek(-12, os.SEEK_END)
        trailer = handle.read(12)
    if len(trailer) < 12 or trailer[4:8] != b"IEND":
        raise ValueError("entry.png is missing its IEND trailer")


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if os.path.getsize(src) > LIMIT:
        raise ValueError("entry.png is larger than 5 MiB")
    check_png(src)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, OUT)


if __name__ == "__main__":
    main()
