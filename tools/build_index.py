#!/usr/bin/env python3
"""Build index.json from the profiles in this repository.

    python tools/build_index.py           # write index.json
    python tools/build_index.py --check   # only check folder names and JSON, write nothing

CI writes the index on main; nobody edits it by hand. An entry is
``profiles/<manufacturer>/<device>/profile.json``; its id is
``<manufacturer>/<device>``. The SHA-256 is that of the file's bytes, which
open bridge server checks before it takes a profile over.

Only the standard library: the profile itself is checked by open bridge
server (``python -m obs.adapters.http_api.check``), not here.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.json"
INDEX_SCHEMA = 1
SEGMENT = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")


def entries(root: Path) -> tuple[list[dict], list[str]]:
    found, problems = [], []
    for path in sorted((root / "profiles").glob("*/*/profile.json")):
        manufacturer, device = path.parent.parent.name, path.parent.name
        where = path.relative_to(root).as_posix()
        if not (SEGMENT.match(manufacturer) and SEGMENT.match(device)):
            problems.append(f"{where}: folder names are lower case letters, digits, '.', '_' or '-'")
            continue
        data = path.read_bytes()
        try:
            profile = json.loads(data)
        except ValueError as exc:
            problems.append(f"{where}: no JSON: {exc}")
            continue
        if not isinstance(profile, dict):
            problems.append(f"{where}: a profile is a JSON object")
            continue
        found.append(
            {
                "id": f"{manufacturer}/{device}",
                "name": profile.get("name", ""),
                "version": profile.get("version", ""),
                "author": profile.get("author", ""),
                "description": profile.get("description", ""),
                "profile_schema": profile.get("schema"),
                "path": where,
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        )
    return found, problems


def render(found: list[dict]) -> str:
    return json.dumps({"schema": INDEX_SCHEMA, "profiles": found}, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build index.json from profiles/*/*/profile.json")
    parser.add_argument("--check", action="store_true", help="only check folder names and JSON, write nothing")
    args = parser.parse_args(argv)
    found, problems = entries(ROOT)
    for problem in problems:
        print(f"FAIL {problem}")
    if problems:
        return 1
    if args.check:
        print(f"OK   {len(found)} profile(s) fit into the index")
        return 0
    INDEX.write_text(render(found), encoding="utf-8")
    print(f"OK   wrote index.json with {len(found)} profile(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
