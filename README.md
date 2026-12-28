# Hardware projects

Open hardware designs that can be made on a consumer 3D printer. Every
project here ships its parametric OpenSCAD source, the STL files exported
from it, and the design notes behind it.

One project is published so far.

## Lifeline: Quickly-Draw!

![Quickly-Draw assembled device](lifeline/src/renders/quickly_draw_003_assembled_iso.png)

A 3D-printable vacuum blood sampler intended for disaster response and
low-resource settings: a TPU bellows stores negative pressure, a spring-loaded
microneedle array punctures the skin, and a passive check valve routes blood
into a standard VacuTube. No electricity, no trained operator.

The design is at MVP stage. It has not been built or tested on a person, and
the performance figures in its documentation are design targets drawn from the
cited literature, not measurements of this device. See
[lifeline/README.md](lifeline/README.md) for the full writeup, the bill of
materials, the fabrication table and the known limitations.

## What is in the repository

```
lifeline/
  README.md                 project writeup, BOM, fabrication, limitations
  dimensions.md             dimensional analysis and the research behind it
  quickly-draw-report.md    technical report with references
  src/cad/                  parametric OpenSCAD sources, v001 to v004
  src/stl/                  the eight printable parts, exported from v004
  src/renders/              PNG previews of each CAD iteration
  src/prompts/              design reference figures and generation prompts
  sketches/                 reference sketches and schematics
  uploads/preview.mp4       preview video
.claude/skills/             design skills: openscad, preview-scad, export-stl
scripts/check.sh            every check this repository has
```

`quickly_draw_004.scad` is the authoritative source. The eight STL files are
exported from it and the checks verify that they still match it.

## Quickstart

You need [OpenSCAD](https://openscad.org/) 2021.01 or newer. To print, take
the STL files in `lifeline/src/stl/` straight to your slicer and follow the
fabrication table in the project README.

To change the design, edit the parameters at the top of
`lifeline/src/cad/quickly_draw_004.scad` and re-export the part you changed:

```bash
.claude/skills/export-stl/scripts/export-stl.sh \
  lifeline/src/cad/quickly_draw_004.scad \
  -D 'print_part="bellows"' --ascii \
  --output lifeline/src/stl/quickly_draw_bellows.stl
```

`-D 'print_part="<part>"'` selects the part. Valid values are `bellows`,
`manifold`, `housing`, `needle_disc`, `check_valve`, `button`, `plunger` and
`skin_skirt`. Always pass one: the file's default is `all`, and a CGAL render
of the whole assembly does not finish, because the spring coils are hundreds
of unioned spheres.

To render a preview:

```bash
.claude/skills/preview-scad/scripts/render-scad.sh \
  lifeline/src/cad/quickly_draw_004.scad \
  -D 'view_mode="explode"' --output preview.png
```

Preview rendering is fast for the whole assembly; only the STL export is not.
`view_mode` is `assembled`, `explode` or `section`.

## Configuration

| Variable | Where | Default | What it does |
|---|---|---|---|
| `OPENSCAD` | environment | found on `PATH`, then the per-OS install path | Path to the OpenSCAD executable. Set it when OpenSCAD is not on `PATH`, which is the normal case on Windows. |
| `PYTHON` | environment | first working `python3`, `python` or `py` | Python 3.9+ interpreter used by `scripts/check.sh`. |
| `view_mode` | `quickly_draw_004.scad` | `assembled` | `assembled`, `explode` or `section`. |
| `print_part` | `quickly_draw_004.scad` | `all` | Which single part to export, or `all` for the assembly. |
| `$fn` | `quickly_draw_004.scad` | `64` | Facets per circle. Lower it for a faster preview. |

## Running the checks

```bash
./scripts/check.sh
```

It needs OpenSCAD and Python 3.9 or newer, no other dependencies and no
secrets. It checks that the shell scripts parse, that every relative
markdown link resolves, that each STL is a closed watertight solid, that each
`.scad` compiles with warnings treated as errors, that the three design skills
run end to end, and that each committed STL still reproduces from
`quickly_draw_004.scad`. Every failure says what to do about it.

The same command runs in CI on every pull request. Exporting the parts takes
a couple of minutes because the CGAL render is slow on the bellows, the
manifold and the button.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). To report a security or safety issue,
see [SECURITY.md](SECURITY.md). Nothing here is deployed;
[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) records that and covers what CI
costs and how to publish a page if you want one.

## Licence

Creative Commons Attribution 4.0 International. See [LICENSE](LICENSE).

Some reference images in `lifeline/sketches/` were generated with AI tools and
the device was designed during a hackathon, so the chain of rights on parts of
the material has not been established. Confirm it before relying on the
licence commercially.

## Safety

Quickly-Draw! punctures skin and handles blood. Nothing here has been
clinically validated, the SLA resins named in the documentation are not
certified biocompatible, and no part of this repository is a medical device or
medical advice.
