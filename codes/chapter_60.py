"""Chapter 60: Writing and Publishing Experimental Mathematics Research.

Run an automated self-check suite over this repository's companion scripts:
verify every chapter_01.tex..chapter_60.tex exists, every codes/chapter_NN.py
exists and parses cleanly with ast.parse, and print a reproducibility summary.

Usage:
    python3 codes/chapter_60.py
"""
from __future__ import annotations

import ast
import pathlib
import sys


def main() -> None:
    root = pathlib.Path(".")
    tex_ok = 0
    py_ok = 0
    syntax_errors = []

    for i in range(1, 61):
        nn = f"{i:02d}"
        if (root / "chapters" / f"chapter_{nn}.tex").exists():
            tex_ok += 1
        py_path = root / "codes" / f"chapter_{nn}.py"
        if py_path.exists():
            src = py_path.read_text(encoding="utf-8")
            try:
                ast.parse(src, filename=str(py_path))
                py_ok += 1
            except SyntaxError as exc:
                syntax_errors.append((str(py_path), str(exc)))

    print(f"Python {sys.version.split()[0]} | Repository Audit:")
    print(f"  Chapters present: {tex_ok}/60")
    print(f"  Scripts valid:    {py_ok}/60")
    if syntax_errors:
        print(f"  Syntax errors:    {syntax_errors}")
    else:
        print("  Syntax errors:    0")


if __name__ == "__main__":
    main()
