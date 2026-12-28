# Parametric model and view modes

## Sub-features

- About fifty named dimensions at the top of `quickly_draw_004.scad` that
  drive every piece of geometry below them.
- A `view_mode` dispatcher with three modes: `assembled`, `explode`,
  `section`.
- An `ez(base, idx)` helper that spreads parts along the axis in explode
  mode and collapses to the assembled stack otherwise.
- Four frozen versions, v001 to v004, each with a header saying what it
  fixed in the one before it.

## How to get to it (user POV)

Someone adapting the device to a different printer, a different body site or
a different grip strength opens
`lifeline/src/cad/quickly_draw_004.scad`, changes a number near the top, and
re-renders. That is the whole intended workflow and the project README says
so. They never need to read the module bodies.

Someone reviewing the design opens the three view modes side by side to see
how the stack fits together.

## Driving it

```bash
"$OPENSCAD" --hardwarnings --check-parameters true \
  -o /tmp/check.echo lifeline/src/cad/quickly_draw_004.scad

for mode in assembled explode section; do
  "$OPENSCAD" --preview --viewall --autocenter --imgsize 800,600 \
    -D "view_mode=\"$mode\"" -o ".verify-out/view_$mode.png" \
    lifeline/src/cad/quickly_draw_004.scad
done
```

Change a parameter and confirm the render changes in the direction you
expect. `SKIN_SKIRT_H` is the cheapest one to perturb: it is used by two
parts and renders in about two seconds.

## Gotchas

- The model is a visualisation model as well as a print model. `NEEDLE_H`
  is 1.6 mm because 0.75 mm needles were invisible in a render, while the
  written specification says 600 to 800 µm. `BELLOWS_ID` was widened for the
  same reason. The comment beside each says so. Do not treat a rendered
  dimension as the spec.
- `vacu_dx` on line 288 is computed and never used. The vacutube's explode
  offset is applied on the z axis a few lines later instead. Harmless, but
  do not assume it does something.
- `-D 'view_mode="explode"'` works from a POSIX shell. The same thing
  through PowerShell does not reach OpenSCAD; edit the file instead.
- A UTF-8 byte order mark at the start of the file is a parser error on
  line 1 in OpenSCAD 2021.01. PowerShell's `Set-Content -Encoding utf8`
  writes one.
- `--viewall` fights the section view: the cut geometry moves the bounding
  box, so the frame can clip. Known, not fixed.
