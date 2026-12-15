#!/usr/bin/env python3
"""Estimate staging space and compare local archive copies. No network or writes."""
import argparse
import hashlib
import hmac
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

GIB = 1024 ** 3


def gib(value):
    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("Use a number in GiB") from exc
    if not number.is_finite() or number < 0 or number > 10**9:
        raise argparse.ArgumentTypeError("Expected 0 to 1000000000 GiB")
    return number


def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Local backup archive")
    parser.add_argument("--expect", help="Trusted SHA-256 from the source copy")
    parser.add_argument("--free", type=gib, help="Destination GiB free BEFORE upload")
    parser.add_argument("--expanded", type=gib, help="Estimated GiB after unpacking")
    parser.add_argument("--reserve", type=gib, help="Extra GiB for temporary files and growth")
    args = parser.parse_args(argv)
    sizes = (args.free, args.expanded, args.reserve)
    budget = any(v is not None for v in sizes)
    if budget and None in sizes:
        parser.error("Supply --free, --expanded and --reserve together")
    if args.expect is not None and not re.fullmatch(r"[a-fA-F0-9]{64}", args.expect):
        parser.error("--expect requires exactly 64 hexadecimal characters")
    path = args.archive
    try:
        if not path.is_file():
            parser.error("Choose a regular file")
        before = path.stat()
        if not before.st_size:
            parser.error("The archive is empty")
        actual = checksum(path)
        after = path.stat()
        if (before.st_ino, before.st_size, before.st_mtime_ns) != (
            after.st_ino, after.st_size, after.st_mtime_ns
        ):
            parser.error("File changed during reading. Retry after the backup finishes.")
    except OSError as exc:
        parser.error(str(exc))
    print("SHA-256", actual)
    failed = False
    if args.expect:
        failed = not hmac.compare_digest(actual, args.expect.lower())
        print("Checksum mismatch" if failed else "Checksum matches")
    if budget:
        required = Decimal(before.st_size) / GIB + args.expanded + args.reserve
        delta = args.free - required
        print(f"Estimated peak including reserve {required:.4f} GiB")
        print("Estimated headroom" if delta >= 0 else "Space shortfall",
              f"{abs(delta):.4f} GiB (rounded)")
        failed |= delta < 0
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
