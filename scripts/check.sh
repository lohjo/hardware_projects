#!/usr/bin/env bash
# Every check this repository has. Runs on Linux, macOS and Windows Git Bash.
set -euo pipefail

cd "$(dirname "$0")/.."

# Probe by running it: on Windows, python3 is often a Store stub that only
# prints an advert and exits non-zero.
PYTHON="${PYTHON:-}"
if [[ -z "$PYTHON" ]]; then
    for candidate in python3 python py; do
        if "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' \
            &> /dev/null; then PYTHON="$candidate"; break; fi
    done
fi

if [[ -z "$PYTHON" ]]; then
    echo "Error: no Python 3 found. Install Python 3.9 or newer, or set PYTHON."
    exit 1
fi

# Set OPENSCAD to override. Otherwise try PATH, then the per-OS install paths.
if [[ -z "${OPENSCAD:-}" ]]; then
    for candidate in \
        openscad \
        "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD" \
        "/c/Program Files/OpenSCAD/openscad.exe" \
        "/mnt/c/Program Files/OpenSCAD/openscad.exe"
    do
        if command -v "$candidate" &> /dev/null; then export OPENSCAD="$candidate"; break; fi
    done
fi

# Hand Python this shell's own path. On Windows, a bare "bash" resolves to
# the WSL launcher, which is not the shell these scripts are written for.
BASH_BIN="${BASH:-bash}"
if command -v cygpath &> /dev/null; then
    BASH_BIN="$(cygpath -w "$BASH_BIN")"
fi
export BASH_BIN

exec "$PYTHON" scripts/check.py
