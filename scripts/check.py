"""Repository checks for hardware_projects. Run via scripts/check.sh.

Every check prints PASS or FAIL and says what to do about a failure.
Exits 0 only when all of them pass.
"""

import collections
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAD = os.path.join(ROOT, "lifeline", "src", "cad")
STL_DIR = os.path.join(ROOT, "lifeline", "src", "stl")
MASTER = os.path.join(CAD, "quickly_draw_004.scad")
OPENSCAD = os.environ.get("OPENSCAD") or "openscad"
BASH = os.environ.get("BASH_BIN") or "bash"

failures = []


def report(name, problems, hint):
    if problems:
        failures.append(name)
        print(f"FAIL {name}")
        for p in problems[:20]:
            print(f"       {p}")
        if len(problems) > 20:
            print(f"       ... and {len(problems) - 20} more")
        print(f"       fix: {hint}")
    else:
        print(f"PASS {name}")


def tracked(pattern):
    out = subprocess.run(["git", "-C", ROOT, "ls-files", pattern],
                         capture_output=True, text=True, check=True).stdout
    return [os.path.join(ROOT, p) for p in out.split("\n") if p]


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def triangles(path, places=3):
    """Sorted list of triangles in an ASCII or binary STL, rounded for compare."""
    with open(path, "rb") as fh:
        blob = fh.read()
    tris = []
    if blob[:5] == b"solid" and b"facet normal" in blob[:2048]:
        text = blob.decode("utf-8", "replace")
        for loop in re.findall(r"outer loop(.*?)endloop", text, re.S):
            verts = re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", loop)
            tris.append(tuple(tuple(round(float(c), places) for c in v) for v in verts))
    else:
        import struct
        count = struct.unpack("<I", blob[80:84])[0]
        for i in range(count):
            off = 84 + i * 50 + 12
            vals = struct.unpack("<9f", blob[off:off + 36])
            tris.append(tuple(tuple(round(float(c), places) for c in vals[j:j + 3])
                              for j in (0, 3, 6)))
    return sorted(tris)


# --- checks ------------------------------------------------------------

def check_shell_syntax():
    bad = []
    for path in tracked("*.sh"):
        res = run([BASH, "-n", path])
        if res.returncode:
            why = (res.stderr.strip() or res.stdout.strip() or
                   f"{BASH} exited {res.returncode} with no message")
            bad.append(f"{os.path.relpath(path, ROOT)}: {why.splitlines()[0]}")
    report("shell scripts parse", bad, "run bash -n on the script and fix the syntax error")


def check_markdown_links():
    pattern = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)")
    bad = []
    for path in tracked("*.md"):
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        for match in pattern.finditer(text):
            target = match.group(1)
            if re.match(r"^(https?:|mailto:|data:|#)", target):
                continue
            rel = urllib.parse.unquote(target.split("#")[0])
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), rel))
            if not os.path.exists(resolved):
                bad.append(f"{os.path.relpath(path, ROOT)} -> {target}")
    report("markdown links resolve", bad,
           "point the link at a file that exists, or delete the link")


def check_stl_geometry():
    bad = []
    for path in sorted(tracked("lifeline/src/stl/*.stl")):
        name = os.path.basename(path)
        tris = triangles(path, places=6)
        if not tris:
            bad.append(f"{name}: no triangles found")
            continue
        degenerate = sum(1 for t in tris if len(set(t)) < 3)
        edges = collections.Counter()
        for tri in tris:
            if len(set(tri)) < 3:
                continue
            for i in range(3):
                a, b = tri[i], tri[(i + 1) % 3]
                edges[(a, b) if a < b else (b, a)] += 1
        open_edges = sum(1 for n in edges.values() if n != 2)
        if degenerate:
            bad.append(f"{name}: {degenerate} zero-area triangles")
        if open_edges:
            bad.append(f"{name}: {open_edges} edges not shared by exactly two faces")
    report("STL meshes are watertight", bad,
           "the part is not a closed solid; union() overlapping shapes in the .scad "
           "and re-export with .claude/skills/export-stl/scripts/export-stl.sh")


def check_scad_compiles():
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        for path in sorted(tracked("lifeline/src/cad/*.scad")):
            out = os.path.join(tmp, "check.echo")
            res = run([OPENSCAD, "--hardwarnings", "--check-parameters", "true",
                       "-o", out, path])
            if res.returncode:
                tail = (res.stderr or res.stdout).strip().splitlines()[-3:]
                bad.append(f"{os.path.basename(path)}: {' / '.join(tail)}")
    report("OpenSCAD sources compile", bad,
           "open the file in OpenSCAD and fix the reported line")


def check_stl_matches_cad():
    """Every committed STL must still be what quickly_draw_004.scad produces."""
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        for path in sorted(tracked("lifeline/src/stl/*.stl")):
            part = os.path.basename(path)[len("quickly_draw_"):-len(".stl")]
            fresh = os.path.join(tmp, f"{part}.stl")
            res = run([OPENSCAD, "-D", f'print_part="{part}"', "-o", fresh, MASTER])
            if not os.path.exists(fresh):
                bad.append(f"{part}: export failed: {(res.stderr or '').strip()[-200:]}")
                continue
            if triangles(fresh) != triangles(path):
                bad.append(f"{part}: committed STL differs from quickly_draw_004.scad")
    report("STL exports match the CAD source", bad,
           "re-export the part with "
           '.claude/skills/export-stl/scripts/export-stl.sh and commit the STL, '
           "or revert the .scad change. A mismatch can also mean a different "
           "OpenSCAD version; this repo's STLs were exported with 2021.01")


def check_skill_scripts():
    """The render and export skills must work on a fixture and report honestly."""
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "fixture_001.scad")
        # newline="\n": OpenSCAD 2021.01 miscounts CRLF and rejects an
        # if/else that spans lines.
        with open(src, "w", encoding="utf-8", newline="\n") as fh:
            fh.write('part = "cube";\n'
                     'if (part == "cube") cube([10,10,10]);\n'
                     'else cylinder(d=10, h=10, $fn=8);\n')

        # Run these the way a person does, as one shell command line. Passing
        # an argument such as 'part="cylinder"' through a Windows argv into
        # Git Bash mangles the quotes before the script ever sees them.
        root = ROOT.replace("\\", "/")
        unix_src = src.replace("\\", "/")
        unix_tmp = tmp.replace("\\", "/")
        render = f"'{root}/.claude/skills/preview-scad/scripts/render-scad.sh'"
        export = f"'{root}/.claude/skills/export-stl/scripts/export-stl.sh'"

        def sh(command, cwd=None):
            return run([BASH, "-c", command], cwd=cwd)

        png = f"{unix_tmp}/named.png"
        res = sh(f"{render} '{unix_src}' --output '{png}'")
        if not os.path.exists(png):
            bad.append(f"render-scad.sh wrote no PNG: {res.stdout.strip()[-200:]}")
        elif png not in res.stdout:
            bad.append("render-scad.sh did not report the --output path it wrote")

        stl = f"{unix_tmp}/named.stl"
        res = sh(f"{export} '{unix_src}' --output '{stl}'")
        if not os.path.exists(stl):
            bad.append(f"export-stl.sh wrote no STL: {res.stdout.strip()[-200:]}")
        elif "Triangles: 12" not in res.stdout:
            bad.append("export-stl.sh did not report 12 triangles for a cube")

        # -D must reach OpenSCAD, or the documented per-part export renders
        # the whole assembly instead, which never finishes.
        picked = f"{unix_tmp}/picked.stl"
        res = sh(f"""{export} '{unix_src}' -D 'part="cylinder"' --output '{picked}'""")
        if not os.path.exists(picked):
            bad.append(f"export-stl.sh -D wrote no STL: {res.stdout.strip()[-200:]}")
        elif "Triangles: 12" in res.stdout:
            bad.append("export-stl.sh ignored -D and exported the default part")

        picked_png = f"{unix_tmp}/picked.png"
        res = sh(f"""{render} '{unix_src}' -D 'part="cylinder"' --output '{picked_png}'""")
        if not os.path.exists(picked_png):
            bad.append(f"render-scad.sh -D wrote no PNG: {res.stdout.strip()[-200:]}")

        version = f"'{root}/.claude/skills/openscad/scripts/version-scad.sh'"
        res = sh(f"{version} fixture", cwd=tmp)
        if "fixture_002" not in res.stdout:
            bad.append(f"version-scad.sh did not advance to fixture_002: {res.stdout.strip()}")
    report("design skills run end to end", bad,
           "run the named script by hand to see the error")


def main():
    print("hardware_projects checks")
    print("-" * 60)
    check_shell_syntax()
    check_markdown_links()
    check_stl_geometry()

    if shutil.which(OPENSCAD) is None:
        print("FAIL OpenSCAD available")
        print(f"       {OPENSCAD} is not executable")
        print("       fix: install OpenSCAD from https://openscad.org/ and put it on "
              "PATH, or set OPENSCAD to the executable")
        failures.append("OpenSCAD available")
    else:
        print(f"PASS OpenSCAD available ({OPENSCAD})")
        check_scad_compiles()
        check_skill_scripts()
        check_stl_matches_cad()

    print("-" * 60)
    if failures:
        print(f"{len(failures)} check(s) failed: {', '.join(failures)}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
