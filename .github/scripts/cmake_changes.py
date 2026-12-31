"""Prints how CMakeLists.txt changed between two releases of a package, for the pull request of an update.

New options and dependencies show up there; the entry has the old release's.
"""

import difflib
import io
import sys
import tarfile
import urllib.request
import zipfile

MAX_ARCHIVE = 200 << 20
MAX_LINES = 150


def top_cmake(data):
    """The text of the top directory's CMakeLists.txt. Nothing is unpacked."""
    if data[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            names = [n for n in archive.namelist() if n.endswith("CMakeLists.txt")]
            name = min(names, key=lambda n: n.count("/"), default=None)
            return archive.read(name).decode("utf-8", "replace") if name else ""
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        files = [m for m in archive if m.isfile() and m.name.endswith("CMakeLists.txt")]
        member = min(files, key=lambda m: m.name.count("/"), default=None)
        return archive.extractfile(member).read().decode("utf-8", "replace") if member else ""


def changes(old, new):
    lines = list(difflib.unified_diff(old.splitlines(), new.splitlines(), "old", "new", lineterm="", n=2))
    if len(lines) > MAX_LINES:
        lines = [*lines[:MAX_LINES], f"... {len(lines) - MAX_LINES} more lines"]
    # The text is upstream's: it must not end the code block that it is shown in.
    return "\n".join(line.replace("`", "'") for line in lines)


def download(url):
    if not url.startswith(("https://", "http://")):
        raise ValueError(f"not a web address: {url}")
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read(MAX_ARCHIVE + 1)
    if len(data) > MAX_ARCHIVE:
        raise ValueError(f"too large: {url}")
    return data


def main():
    try:
        print(changes(top_cmake(download(sys.argv[1])), top_cmake(download(sys.argv[2]))) or "No changes.")
    except (OSError, ValueError, tarfile.TarError, zipfile.BadZipFile) as error:
        print(f"Could not compare them: {str(error).replace('`', chr(39))}")


if __name__ == "__main__":
    main()
