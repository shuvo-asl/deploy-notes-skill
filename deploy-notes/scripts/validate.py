#!/usr/bin/env python3
"""Validate generated .docx files: archive integrity + well-formed XML parts.

Usage: python3 validate.py outputs/Release_Notes_*.docx
Exits non-zero if any file fails.
"""
import sys
import zipfile
import xml.dom.minidom


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: validate.py <file.docx> [more.docx ...]")
    ok = True
    for path in sys.argv[1:]:
        try:
            with zipfile.ZipFile(path) as z:
                bad = z.testzip()
                if bad:
                    raise ValueError(f"corrupt archive member: {bad}")
                for part in z.namelist():
                    if part.endswith(".xml") or part.endswith(".rels"):
                        xml.dom.minidom.parseString(z.read(part))
            print(f"OK    {path}")
        except Exception as e:
            ok = False
            print(f"FAIL  {path}: {e}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
