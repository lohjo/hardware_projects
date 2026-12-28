# Contributing

Thanks for taking an interest. Issues and pull requests are both welcome.

## Before you open a pull request

Run the checks:

```bash
./scripts/check.sh
```

You need OpenSCAD 2021.01 or newer and Python 3.9 or newer. If OpenSCAD is
not on your `PATH`, which is normal on Windows, set `OPENSCAD` to the
executable.

## Changing the CAD

`lifeline/src/cad/quickly_draw_004.scad` is the authoritative source. The STL
files in `lifeline/src/stl/` are exported from it, and a check compares them
against a fresh export, so if you change the geometry you must re-export the
affected parts and commit them in the same pull request:

```bash
.claude/skills/export-stl/scripts/export-stl.sh \
  lifeline/src/cad/quickly_draw_004.scad \
  -D 'print_part="<part>"' --ascii \
  --output lifeline/src/stl/quickly_draw_<part>.stl
```

Always pass `-D 'print_part="<part>"'`. Without it the file's default of
`all` renders the whole assembly, including the spring coils, and the export
does not finish. The earlier versions v001 to v003 are kept as a design record and
are not expected to change.

Keep the parameters at the top of the file. Readers adapt this design to
different printers and body sites by editing them, so a dimension that is
hard-coded further down the file is a regression.

## Claims and measurements

The performance figures in the documentation are design targets taken from
the cited literature. If you add a number, say where it comes from. If you
measured it, say what you measured it with and under what conditions. Do not
present a target as a result.

## Style

Plain sentences. No emoji in headings. Comments explain why something is the
way it is, not what the line below already says.

## Licence

By contributing you agree that your contribution is licensed under the
Creative Commons Attribution 4.0 International licence, the same as the rest
of the repository. If you contribute third-party material, say where it came
from and under what licence.
