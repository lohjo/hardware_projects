# Per-part STL export

## Sub-features

- A `print_part` dispatcher in `quickly_draw_004.scad` selecting one of
  eight printable parts, or `all` for the assembly.
- `export-stl.sh`, which runs the export and reports size, triangle count
  and a geometry verdict.
- Eight committed STL files in `lifeline/src/stl/`, one per part.
- A check that every committed STL still reproduces from the CAD.

## How to get to it (user POV)

A builder downloads `lifeline/src/stl/` and slices the eight files. They
never touch OpenSCAD.

A contributor who changed the geometry re-exports the affected part and
commits the new STL alongside the `.scad` change, because CI compares the
two and fails the pull request otherwise.

## Driving it

```bash
for part in bellows manifold housing needle_disc check_valve button plunger skin_skirt; do
  .claude/skills/export-stl/scripts/export-stl.sh \
    lifeline/src/cad/quickly_draw_004.scad \
    -D "print_part=\"$part\"" --ascii \
    --output ".verify-out/$part.stl"
done
```

Expect `RESULT: Export successful` and `STATUS: PASSED` eight times. Then
compare against the committed files:

```bash
./scripts/check.sh    # the "STL exports match the CAD source" check
```

Triangle counts at the current head: bellows 5376, button 3468,
check_valve 352, housing 804, manifold 2828, needle_disc 1692, plunger 1020,
skin_skirt 512.

## Gotchas

- Never export `print_part="all"` to STL. The actuation and retraction
  springs are coils built from hundreds of unioned spheres, and the CGAL
  union does not finish. A run left going for thirty minutes was still
  growing past 700 MB of memory. The eight individual parts skip the springs
  and all finish inside thirty seconds each.
- The committed files are ASCII STL despite the script defaulting to
  `binstl`. Pass `--ascii` when reproducing them.
- CGAL does not emit facets in a stable order, so two exports of the same
  part are the same size but not byte identical. Compare the sorted set of
  triangles, which is what the check does.
- The comparison is sensitive to the OpenSCAD version. These files came from
  2021.01, which is what CI installs. A version bump may need a re-export,
  and the check's `fix:` line says so.
- The springs, the vacutube and the elbow are render-only. They have no
  `print_part` value and no STL, because they are bought parts or were never
  resolved as printable geometry.
