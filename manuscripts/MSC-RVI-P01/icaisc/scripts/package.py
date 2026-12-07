#!/usr/bin/env python3
"""Create the non-anonymized ICAISC LaTeX source archive, not a repo dump."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FILES = ("main.tex", "llncs.cls", "LNCS-LICENSE.md", "figures/planning-effort.pdf")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Output source ZIP")
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.out, "w", compression=ZIP_DEFLATED) as z:
        for name in FILES:
            path = ROOT / name
            if not path.is_file() or not path.stat().st_size:
                raise ValueError(f"Missing or empty source: {name}")
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            z.writestr(info, path.read_bytes())
    with ZipFile(args.out) as z:
        if tuple(z.namelist()) != FILES or z.testzip() is not None:
            raise ValueError("Invalid source ZIP")
    print(f"PASS: source archive {args.out}")


if __name__ == "__main__":
    main()
