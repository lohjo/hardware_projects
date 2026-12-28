# Preview rendering

## Sub-features

- `render-scad.sh`: `.scad` to PNG, with `--size`, `--camera`,
  `--colorscheme`, `--render` and `--preview`.
- `version-scad.sh`: next free version number for a model name, so each
  iteration gets matching `.scad` and `.png` files.
- Thirteen committed renders in `lifeline/src/renders/` covering v001 to
  v004, used as figures in the project README.

## How to get to it (user POV)

Someone iterating on a design renders after every edit and looks at the
picture before trusting the geometry. The three design skills exist for
exactly this loop: `/openscad` to version, `/preview-scad` to look,
`/export-stl` to commit to a print.

Someone reading the project README sees the renders inline as the figures
for each subsystem.

## Driving it

```bash
.claude/skills/preview-scad/scripts/render-scad.sh \
  lifeline/src/cad/quickly_draw_004.scad --output .verify-out/iso.png
```

Expect `Success: Preview saved to .verify-out/iso.png` and a file on disk.
Then the version helper, from a directory holding `widget_001.scad`:

```bash
.claude/skills/openscad/scripts/version-scad.sh widget   # Next version: widget_002
```

## Gotchas

- Preview mode uses OpenCSG, so it renders in a second even where an STL
  export would take half a minute. Use `--render` only when you need the
  true CGAL result.
- A PNG export needs a display, even in batch mode. On a headless Linux box
  this fails with an X server error; wrap it in `xvfb-run -a`. CI does.
- Until recently `render-scad.sh` overwrote its own `$OUTPUT` variable with
  the OpenSCAD log, so a run with `--output` printed nothing and still
  exited 0. Fixed, and `scripts/check.sh` asserts the script now names the
  path it wrote.
- `render-scad.sh` writes `<input>_preview.png` next to the input when
  `--output` is omitted. Inside the repository that leaves an untracked file;
  `.gitignore` covers `*_preview.png`.
- The committed renders were made at several sizes and camera angles over
  four iterations. They are not reproducible from a single command and no
  check compares them.
