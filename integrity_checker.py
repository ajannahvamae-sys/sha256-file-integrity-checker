#!/usr/bin/env python3
"""Create and verify a trusted SHA-256 baseline for a local file."""
import argparse
import hashlib
import re
import sys
from pathlib import Path


def calculate_sha256(path):
    """Hash raw file bytes in chunks, using little memory."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("hash", "baseline", "verify"))
    parser.add_argument("file", type=Path, help="Path to the file being checked")
    args = parser.parse_args(argv)
    target = args.file
    baseline = target.with_name(target.name + ".sha256")

    try:
        if args.action == "hash":
            print(f"SHA-256: {calculate_sha256(target)}")
            return 0

        if args.action == "baseline":
            current = calculate_sha256(target)
            # Exclusive creation prevents accidentally replacing a trusted baseline.
            with baseline.open("x", encoding="ascii") as file:
                file.write(current + "\n")
            print(f"File: {target}")
            print(f"SHA-256: {current}")
            print(f"Baseline saved: {baseline}")
            return 0

        expected = baseline.read_text(encoding="ascii").strip().lower()
        if not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise ValueError("Baseline must contain exactly one SHA-256 digest.")
        current = calculate_sha256(target)
        print(f"File: {target}")
        print(f"Expected SHA-256: {expected}")
        print(f"Current  SHA-256: {current}")

        if current == expected:
            print("PASS: File integrity verified. No change detected.")
            return 0

        print("FAIL: File modification detected!")
        return 1

    except FileExistsError:
        print(f"ERROR: Baseline already exists: {baseline}. Keep the trusted baseline.", file=sys.stderr)
        return 2
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
