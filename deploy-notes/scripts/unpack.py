#!/usr/bin/env python3
"""Unpack a .docx (zip) archive so embedded media is accessible.

Usage: python3 unpack.py input.docx unpacked/
Images land in unpacked/word/media/
"""
import sys
import zipfile


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: unpack.py <input.docx> <output-dir>")
    src, dst = sys.argv[1], sys.argv[2]
    with zipfile.ZipFile(src) as z:
        z.extractall(dst)
    print(f"unpacked {src} -> {dst}")


if __name__ == "__main__":
    main()
