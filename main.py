#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Rintik — Separuh Pelangi.

Entry for make.fun bounty "Cerita Pendek Terbaik untuk Animasi AI"
(slug: u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6).

The program writes one short story to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR, falling back to /output, then ./output).
The sealed gate accepts UTF-8 text of 1..1000 characters that is not
only whitespace; the story below is validated against that gate before
it is written, and the program exits non-zero instead of emitting an
invalid entry.
"""

import os
import sys

STORY = """Semua awan punya hujan yang deras, kecuali Rintik. Hujannya hanya gerimis: cukup membasahi debu, tidak pernah cukup untuk siapa pun. Awan-awan besar melewatinya sambil tertawa.

Sore itu, di atas ladang yang tanahnya retak-retak, Rintik melihat setangkai bunga berdiri sendirian. Kelopaknya tertunduk dan warnanya pudar — tapi ia belum menyerah.

Rintik mengumpulkan seluruh air yang ia miliki, setetes demi setetes, sampai tubuhnya menipis dan nyaris hilang. Lalu ia menangis tepat di atas bunga itu.

Tiga hari kemudian, bunga itu mekar merah terang — warna pertama di ladang itu. Dan saat matahari sore menyentuh sisa-sisa Rintik yang melayang, langit menulis tujuh warna di atas ladang.

Rintik tidak pernah kecil. Ia hanya separuh pelangi — dan pelangi selalu lahir dari hujan yang berani habis."""

MAX_CHARS = 1000


def output_dir() -> str:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        os.makedirs(named, exist_ok=True)
        return named
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(fallback, exist_ok=True)
        return fallback
    except OSError:
        import tempfile

        return tempfile.mkdtemp(prefix="rintik-output-")


def main() -> int:
    text = STORY.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"story invalid: {len(text)} chars", file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {target} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
