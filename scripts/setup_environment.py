"""Install selected project dependencies into an already active virtualenv."""

from __future__ import annotations

import argparse
import subprocess
import sys


GROUPS = {
    "core": None,
    "notebooks": "notebooks",
    "dev": "dev,notebooks",
    "deep-learning": "deep-learning",
    "data-formats": "data-formats",
    "all": "dev,notebooks,deep-learning,data-formats",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", choices=GROUPS, default="dev")
    args = parser.parse_args()
    if sys.prefix == sys.base_prefix:
        parser.error("activate a virtual environment before installing dependencies")
    extras = GROUPS[args.group]
    requirement = f".[{extras}]" if extras else "."
    command = [sys.executable, "-m", "pip", "install", "-e", requirement]
    print("Installing selected dependencies; no datasets will be downloaded.")
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())

