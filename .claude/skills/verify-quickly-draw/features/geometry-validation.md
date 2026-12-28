# Geometry validation

## Sub-features

- `export-stl.sh` scans the OpenSCAD run's output for non-manifold,
  self-intersection and degenerate-face warnings and prints a verdict.
- `scripts/check.sh` parses each committed STL directly and proves it is a
  closed solid: no zero-area triangles, every edge shared by exactly two
  faces.
- `scripts/check.sh` compiles every `.scad` with `--hardwarnings`, so a
  warning fails the build.

## How to get to it (user POV)

A builder wants to know the STL will slice without holes before wasting
filament. A contributor wants CI to catch a `difference()` that opened the
mesh. Neither runs a mesh tool; they read the verdict.

## Driving it

```bash
./scripts/check.sh
```

Expect `PASS STL meshes are watertight` and `PASS OpenSCAD sources compile`.

To prove the check can fail, perturb a dimension that two parts share and
run it again:

```bash
sed -i 's/^SKIN_SKIRT_H     = 2.5;/SKIN_SKIRT_H     = 2.6;/' \
  lifeline/src/cad/quickly_draw_004.scad
./scripts/check.sh    # fails: housing and skin_skirt differ from the CAD
git checkout lifeline/src/cad/quickly_draw_004.scad
```

That run was done and it did fail on exactly those two parts.

## Gotchas

- The two layers check different things. `export-stl.sh` reads OpenSCAD's
  own warnings, which only appear for problems CGAL noticed.
  `scripts/check.sh` reads the mesh itself and does not depend on OpenSCAD
  having complained. Trust the second one.
- `export-stl.sh` reports `STATUS: PASSED` even when the geometry is wrong
  in a way CGAL is happy with. A watertight solid can still be unprintable:
  a 0.1 mm wall, a 70-degree overhang, a 0.2 mm clearance that fuses. No
  check here looks for those. The printability rules in the project README
  are enforced by a human reading them.
- Non-manifold geometry is not the same as unprintable geometry, and
  neither is the same as a design that works. Nothing in this repository
  validates that the device draws blood.
- The watertight check rounds vertices to six decimal places before pairing
  edges. Two vertices closer than that read as one.
