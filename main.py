#!/usr/bin/env python3
"""Entry point for the news-image-20261125 numbers variant.

Stdlib only: copies the pre-rendered ``entry.png`` that ships in this
repository into the grader-controlled output directory.

The grader runs with a read-only repository and an empty output
directory, so this script must never write next to itself and must
never import anything beyond the standard library.
"""

import os
import shutil
import sys


ENTRY_NAME = "entry.png"


def _repo_dir():
    """Directory that holds this script (and entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _output_dir():
    """Grader output directory, defaulting to ./out for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def _source_path(repo_dir):
    return os.path.join(repo_dir, ENTRY_NAME)


def _dest_path(output_dir):
    return os.path.join(output_dir, ENTRY_NAME)


def _check_source(source):
    if not os.path.isfile(source):
        sys.stderr.write("missing source image: %s\n" % source)
        return False
    return True


def _check_size(source):
    size = os.path.getsize(source)
    if size <= 0:
        sys.stderr.write("source image is empty: %s\n" % source)
        return False
    if size > 1024 * 1024:
        sys.stderr.write("source image over 1 MiB: %d bytes\n" % size)
        return False
    return True


def _prepare_output(output_dir):
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        sys.stderr.write("cannot create output dir: %s\n" % exc)
        return False
    return True


def _copy(source, dest):
    try:
        shutil.copyfile(source, dest)
    except OSError as exc:
        sys.stderr.write("copy failed: %s\n" % exc)
        return False
    return True


def _verify(source, dest):
    try:
        src_size = os.path.getsize(source)
        dst_size = os.path.getsize(dest)
    except OSError as exc:
        sys.stderr.write("verify failed: %s\n" % exc)
        return False
    if src_size != dst_size:
        sys.stderr.write("size mismatch: %d != %d\n" % (src_size, dst_size))
        return False
    return True


def main():
    repo_dir = _repo_dir()
    output_dir = _output_dir()
    source = _source_path(repo_dir)
    dest = _dest_path(output_dir)

    if not _check_source(source):
        return 1
    if not _check_size(source):
        return 1
    if not _prepare_output(output_dir):
        return 1
    if not _copy(source, dest):
        return 1
    if not _verify(source, dest):
        return 1

    sys.stdout.write("wrote %s (%d bytes)\n" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
