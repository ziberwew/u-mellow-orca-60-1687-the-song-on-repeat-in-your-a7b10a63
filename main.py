# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty: The Song on Repeat in Your Headphones the Longest.

Writes the one-line entry to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR if set, else /output if it exists, else the current
working directory. Standard library only.
"""

import os
import sys
import tempfile
import unicodedata
from pathlib import Path

LINE = (
    '"Nights" by Frank Ocean — the beat switch at 3:30 still makes me sit up '
    "in bed, so I rewind to 3:20 and let the floor drop out from under me again."
)


def validate(line: str) -> str:
    """Return line if it is a valid entry, else raise ValueError.

    Valid means: a single line of 1-200 characters, encodable as UTF-8,
    with no control characters.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for ch in line:
        if unicodedata.category(ch) == "Cc":
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    line.encode("utf-8", errors="strict")
    return line


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def write_entry(path: Path, line: str) -> None:
    payload = (line + "\n").encode("utf-8")
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(payload)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    line = validate(LINE)
    path = output_path()
    # The harness may point MAKEFUN_OUTPUT_DIR at a not-yet-created folder.
    path.parent.mkdir(parents=True, exist_ok=True)
    write_entry(path, line)
    read_back = path.read_bytes().decode("utf-8", errors="strict")
    if read_back != line + "\n" or validate(read_back.rstrip("\n")) != line:
        raise RuntimeError(f"read-back verification failed for {path}")
    print(f"Wrote {len(line)}-character entry to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
