---
name: verify-quickly-draw
description: Verify the Quickly-Draw! design pipeline end to end by driving the real OpenSCAD model, exporting parts, rendering views and validating the meshes. Use before merging any change to lifeline/src/cad, lifeline/src/stl or the design skills.
---

# Verify Quickly-Draw!

There is no server and no UI here. The product is a parametric CAD model and
the eight printable parts exported from it, so verification means driving
OpenSCAD against the real model and inspecting what comes out.

What this verifies: the model compiles, each view mode produces a picture,
each part exports, each exported mesh is a closed solid, and each committed
STL still matches the CAD.

What this cannot verify: anything physical. Vacuum pressure, check valve
cracking pressure, needle penetration, pain, blood flow and cycle life are
all unverified here. They need a printed unit, a manometer and a bench.
Never report them as checked.

## Launch

```bash
cd <repo root>
export OPENSCAD="/path/to/openscad"   # only if it is not on PATH
mkdir -p .verify-out
```

Windows Git Bash example:

```bash
export OPENSCAD="/c/Program Files/OpenSCAD/openscad.exe"
```

There is nothing to start and nothing to tear down between steps. Every
command below writes into `.verify-out/`, which is gitignored.

## Doctor

Confirm the environment before blaming the model.

```bash
"$OPENSCAD" --version                        # expect 2021.01 or newer
"${PYTHON:-python}" -c 'import sys; print(sys.version)'  # expect 3.9 or newer
git -C . status --short                      # expect a clean tree
./scripts/check.sh                           # expect: all checks passed
```

If `check.sh` fails, read its `fix:` line and stop. Everything below assumes
a green baseline.

Common environment faults:

- `openscad: command not found` on Windows. The installer does not touch
  `PATH`. Set `OPENSCAD`.
- `Python was not found` from `python3` on Windows. `python3` is a Microsoft
  Store stub there that prints an advert and exits non-zero. Use `python` or
  `py`, or set `PYTHON` to the interpreter. `check.sh` already probes for a
  working one, so this only affects the version line above.
- `Parser error in line 1`. The `.scad` file has a UTF-8 byte order mark.
  2021.01 cannot read one.
- A PNG export fails with an X server error on Linux. Wrap the command in
  `xvfb-run -a`.

## Drive

### 1. The three view modes render

```bash
for mode in assembled explode section; do
  "$OPENSCAD" --preview --viewall --autocenter --imgsize 800,600 \
    -D "view_mode=\"$mode\"" \
    -o ".verify-out/view_$mode.png" lifeline/src/cad/quickly_draw_004.scad
done
```

Open each PNG. Assembled shows one closed body with the vacutube on an
elbow. Explode shows the nine parts separated along the axis. Section shows
the assembled body with the +x half cut away so the bellows cavity and the
valve seat are visible.

### 2. Each part exports and is a closed solid

```bash
for part in bellows manifold housing needle_disc check_valve button plunger skin_skirt; do
  .claude/skills/export-stl/scripts/export-stl.sh \
    lifeline/src/cad/quickly_draw_004.scad \
    -D "print_part=\"$part\"" --ascii \
    --output ".verify-out/$part.stl"
done
```

Each run must end in `RESULT: Export successful` and
`STATUS: PASSED`. The `-D` is not optional. The manifold, the needle disc and the button each take
20 to 30 seconds; this is CGAL, not a hang. Do not try to export
`print_part="all"` to STL. The spring coils are hundreds of unioned spheres
and the render does not finish.

### 3. The committed STLs still match the CAD

```bash
./scripts/check.sh
```

The `STL exports match the CAD source` check does this comparison. It is the
one that catches a CAD edit that was never re-exported.

### 4. The design skills work on a fresh model

```bash
cd .verify-out
printf 'cube([10,10,10]);\n' > widget_001.scad
../.claude/skills/openscad/scripts/version-scad.sh widget
../.claude/skills/preview-scad/scripts/render-scad.sh widget_001.scad --output widget_001.png
../.claude/skills/export-stl/scripts/export-stl.sh widget_001.scad --output widget_001.stl
cd ..
```

Expect `Next version: widget_002`, `Success: Preview saved to widget_001.png`
and `Triangles: 12`.

## Evidence

Keep, for every run:

- `view_assembled.png`, `view_explode.png`, `view_section.png`
- the eight exported STL files, or just their sizes and triangle counts
- the full stdout of `./scripts/check.sh`
- the OpenSCAD version string

A triangle count per part is the cheapest regression signal. For the current
head: bellows 5376, button 3468, check_valve 352, housing 804, manifold 2828,
needle_disc 1692, plunger 1020, skin_skirt 512.

Write the evidence somewhere outside the repository. `.verify-out/` is
scratch and is not meant to be committed.

## Cleanup

```bash
rm -rf .verify-out
git status --short   # expect no changes
```

If `git status` is not clean, something wrote into the tree. Find it before
you merge.

## Helpers

| Script | Does |
|---|---|
| `scripts/check.sh` | Every automated check. The bar for a pull request. |
| `.claude/skills/preview-scad/scripts/render-scad.sh` | `.scad` to PNG. |
| `.claude/skills/export-stl/scripts/export-stl.sh` | `.scad` to STL with geometry validation. |
| `.claude/skills/openscad/scripts/version-scad.sh` | Next version number for a model name. |

All three skill scripts honour `OPENSCAD` and fall back to `PATH` and the
per-OS install paths.

## Features

See [features/README.md](features/README.md).
