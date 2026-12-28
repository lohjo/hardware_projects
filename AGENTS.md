# Agent notes

Run `./scripts/check.sh` before you commit. It is the whole bar.

## What this repository is

Open hardware. `lifeline/src/cad/quickly_draw_004.scad` is the authoritative
model; the STL files are exported from it; v001 to v003 are a frozen design
record. Mechanical design and the geometry itself are the author's, so change
dimensions only when asked to.

## Things a check cannot tell you

- The CAD is a visualisation model as much as a print model. Some dimensions
  were enlarged to make a feature visible in a render, and the comment beside
  them says so. `NEEDLE_H` is 1.6 mm in v004 while the specification calls for
  600 to 800 µm. Do not reconcile these silently; ask.
- Every performance number in the documentation is a design target drawn from
  a cited paper, not a measurement of this device. Nothing here has been built
  or tested on a person. Never write a figure as though it were measured.
- A full `-o out.stl` of the whole assembly does not finish in reasonable
  time. The spring coils are hundreds of unioned spheres and CGAL chokes on
  them. Export one part at a time with `print_part`, which skips the springs.
- OpenSCAD 2021.01 fails to parse a `.scad` file that starts with a UTF-8
  byte order mark, and reports it as a syntax error on line 1.
- `-D 'print_part="bellows"'` works from a POSIX shell. The equivalent
  quoting through PowerShell does not reach OpenSCAD; edit the file instead.
- Exporting a PNG needs a display even in batch mode. CI wraps the checks in
  `xvfb-run` for this reason.
- The STL comparison is sensitive to the OpenSCAD version. These files were
  exported with 2021.01, which is what CI installs.

## Rules

| rule | enforced by |
|---|---|
| Shell scripts parse | `scripts/check.sh` |
| Markdown links resolve | `scripts/check.sh` |
| STL parts are closed watertight solids | `scripts/check.sh` |
| `.scad` files compile with warnings as errors | `scripts/check.sh` |
| The design skills run end to end | `scripts/check.sh` |
| Committed STLs match `quickly_draw_004.scad` | `scripts/check.sh` |
| Shell scripts stay LF and executable | `.gitattributes`, git file mode |
| Local settings and caches stay untracked | `.gitignore` |
| Numbers are sourced, targets are labelled as targets | review |
| Dimensions stay as named parameters at the top of the file | review |
