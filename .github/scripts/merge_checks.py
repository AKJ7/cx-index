"""Merges the build results of several machines into the index's checks.toml.

The machines ran upstream's build scripts, so what they send isn't trusted: only results of versions that are in
the index, on platforms with a plain name, are taken.
"""

import argparse
import pathlib
import re
import tomllib
from datetime import datetime, timezone

PLATFORM = re.compile(r"[a-z0-9][a-z0-9_.-]{0,63}")


def index_path(name):
    """Where the package's file is, as in cx."""
    lower = name.lower()
    if "/" in name:
        return f"scopes/{name}"
    if len(lower) < 3:
        return f"{len(lower)}/{name}"
    if len(lower) == 3:
        return f"3/{lower[0]}/{name}"
    return f"{lower[:2]}/{lower[2:4]}/{name}"


def versions(index, name):
    """The versions of a package, or none when the index doesn't have it."""
    if not re.fullmatch(r"([A-Za-z][A-Za-z0-9_-]*/)?[A-Za-z][A-Za-z0-9_-]*", name):
        return set()
    file = index / index_path(name)
    if not file.is_file():
        return set()
    return {v["version"] for v in tomllib.loads(file.read_text("utf-8")).get("version", [])}


def read(file):
    try:
        return tomllib.loads(file.read_text("utf-8")).get("check", [])
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as error:
        print(f"::warning::{file.name} was skipped: {error}")
        return []


def valid(check, index):
    return (
        isinstance(check, dict)
        and all(isinstance(check.get(key), str) for key in ("name", "version", "platform", "checked"))
        and isinstance(check.get("ok"), bool)
        and PLATFORM.fullmatch(check["platform"]) is not None
        and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", check["checked"]) is not None
        and check["version"] in versions(index, check["name"])
    )


def merge(index, old, new):
    """The last result per version and platform; versions that left the index are dropped."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    merged = {}
    for check in [*old, *new]:
        if valid(check, index):
            entry = {key: check[key] for key in ("name", "version", "platform", "ok", "checked")}
            entry["checked"] = min(entry["checked"], now)
            merged[(check["name"], check["version"], check["platform"])] = entry
    return [merged[key] for key in sorted(merged)]


def to_toml(checks):
    # Every text was matched against a pattern without quotes or backslashes, or is a version in the index.
    return "\n".join(
        f'[[check]]\nname = "{c["name"]}"\nversion = "{c["version"]}"\nplatform = "{c["platform"]}"\n'
        f'ok = {str(c["ok"]).lower()}\nchecked = "{c["checked"]}"\n'
        for c in checks
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=pathlib.Path, required=True)
    parser.add_argument("--results", type=pathlib.Path, required=True, help="the checks.toml to update")
    parser.add_argument("--failed", type=pathlib.Path, required=True, help="gets a line per new failure")
    parser.add_argument("parts", type=pathlib.Path, help="the directory with the machines' files")
    args = parser.parse_args()

    old = read(args.results) if args.results.is_file() else []
    new = [check for file in sorted(args.parts.rglob("checks.toml")) for check in read(file)]
    args.results.write_text(to_toml(merge(args.index, old, new)), "utf-8")
    failed = [c for c in merge(args.index, [], new) if not c["ok"]]
    args.failed.write_text("".join(f'{c["name"]} {c["version"]} {c["platform"]}\n' for c in failed), "utf-8")
    print(f"{len(new)} new results, {len(failed)} failures")


if __name__ == "__main__":
    main()
