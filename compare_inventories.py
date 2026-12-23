#!/usr/bin/env python3
"""Diff two drive inventories (path<TAB>size TSVs).

ONEFIVE is master, ONETB is the mirror. This tool only reads the two
inventory files and prints three lists: missing on the mirror, size
mismatches, and extras on the mirror. It never touches a drive and
never deletes or copies anything -- repair is a separate, deliberate
step (see METHOD.md).
"""

import argparse
import sys

EXCLUDED_PREFIXES = ("_TEMP/",)
EXCLUDED_NAMES = {".DS_Store", "Thumbs.db"}


def load_inventory(path):
    entries = {}
    with open(path, encoding="utf-8", errors="surrogateescape") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if not line or "\t" not in line:
                continue
            name, _, size = line.rpartition("\t")
            if name.startswith(EXCLUDED_PREFIXES):
                continue
            if name.rsplit("/", 1)[-1] in EXCLUDED_NAMES:
                continue
            try:
                entries[name] = int(size)
            except ValueError:
                continue
    return entries


def compare(master, mirror):
    missing = sorted(set(master) - set(mirror))
    extra = sorted(set(mirror) - set(master))
    mismatched = sorted(
        name for name in set(master) & set(mirror) if master[name] != mirror[name]
    )
    return missing, mismatched, extra


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", help="master inventory TSV (ONEFIVE)")
    parser.add_argument("mirror", help="mirror inventory TSV (ONETB)")
    args = parser.parse_args(argv)

    master = load_inventory(args.master)
    mirror = load_inventory(args.mirror)
    missing, mismatched, extra = compare(master, mirror)

    print(f"master files: {len(master)}  mirror files: {len(mirror)}")
    print(f"\nMISSING on mirror ({len(missing)}):")
    for name in missing:
        print(f"  {name}\t{master[name]}")
    print(f"\nSIZE MISMATCH ({len(mismatched)}):")
    for name in mismatched:
        print(f"  {name}\tmaster={master[name]}\tmirror={mirror[name]}")
    print(f"\nEXTRA on mirror ({len(extra)}):")
    for name in extra:
        print(f"  {name}\t{mirror[name]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
