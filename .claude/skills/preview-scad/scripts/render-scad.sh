#!/bin/bash

# OpenSCAD Preview Renderer

set -e

SIZE="800x600"
COLORSCHEME="Cornfield"
RENDER_MODE="preview"
OUTPUT=""
CAMERA=""

# Set OPENSCAD to override. Otherwise try PATH, then the per-OS install paths.
if [[ -z "$OPENSCAD" ]]; then
    for candidate in \
        openscad \
        "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD" \
        "/c/Program Files/OpenSCAD/openscad.exe" \
        "/mnt/c/Program Files/OpenSCAD/openscad.exe"
    do
        if command -v "$candidate" &> /dev/null; then OPENSCAD="$candidate"; break; fi
    done
fi

if ! command -v "$OPENSCAD" &> /dev/null; then
    echo "Error: OpenSCAD not found. Install it from https://openscad.org/,"
    echo "put it on PATH, or set OPENSCAD to the executable."
    exit 1
fi

INPUT=""
DEFINES=()
while [[ $# -gt 0 ]]; do
    case $1 in
        -D)
            DEFINES+=("-D" "$2")
            shift 2
            ;;
        --output)
            OUTPUT="$2"
            shift 2
            ;;
        --size)
            SIZE="$2"
            shift 2
            ;;
        --camera)
            CAMERA="$2"
            shift 2
            ;;
        --colorscheme)
            COLORSCHEME="$2"
            shift 2
            ;;
        --render)
            RENDER_MODE="render"
            shift
            ;;
        --preview)
            RENDER_MODE="preview"
            shift
            ;;
        --help|-h)
            echo "Usage: render-scad.sh <input.scad> [options]"
            echo ""
            echo "Options:"
            echo "  --output <path>       Output PNG path (default: <input>_preview.png)"
            echo "  -D <var=value>        Override a variable in the .scad file."
            echo "                        Repeatable. Quote strings, e.g."
            echo "                        -D 'view_mode=\"explode\"'"
            echo "  --size <WxH>          Image size (default: 800x600)"
            echo "  --camera <params>     Camera position: x,y,z,tx,ty,tz,d"
            echo "  --colorscheme <name>  Color scheme (default: Cornfield)"
            echo "  --render              Full render mode (slower, accurate)"
            echo "  --preview             Preview mode (faster, default)"
            echo ""
            echo "Example:"
            echo "  render-scad.sh model.scad --size 1024x768"
            exit 0
            ;;
        -*)
            echo "Unknown option: $1"
            exit 1
            ;;
        *)
            if [[ -z "$INPUT" ]]; then
                INPUT="$1"
            else
                echo "Error: Multiple input files specified"
                exit 1
            fi
            shift
            ;;
    esac
done

if [[ -z "$INPUT" ]]; then
    echo "Error: No input file specified"
    echo "Usage: render-scad.sh <input.scad> [options]"
    exit 1
fi

if [[ ! -f "$INPUT" ]]; then
    echo "Error: Input file not found: $INPUT"
    exit 1
fi

if [[ -z "$OUTPUT" ]]; then
    BASENAME="${INPUT%.scad}"
    OUTPUT="${BASENAME}_preview.png"
fi

CMD=("$OPENSCAD")
CMD+=("--viewall" "--autocenter")
CMD+=("--imgsize" "${SIZE/x/,}")
CMD+=("--colorscheme" "$COLORSCHEME")
if [[ ${#DEFINES[@]} -gt 0 ]]; then CMD+=("${DEFINES[@]}"); fi

if [[ -n "$CAMERA" ]]; then
    CMD+=("--camera" "$CAMERA")
fi

if [[ "$RENDER_MODE" == "preview" ]]; then
    CMD+=("--preview")
fi

CMD+=("-o" "$OUTPUT")
CMD+=("$INPUT")

echo "Rendering: $INPUT -> $OUTPUT"
echo "Mode: $RENDER_MODE, Size: $SIZE"

if LOG=$("${CMD[@]}" 2>&1) && [[ -f "$OUTPUT" ]]; then
    echo "Success: Preview saved to $OUTPUT"
else
    echo "Error: no preview written to $OUTPUT"
    echo "OpenSCAD output:"
    echo "$LOG"
    exit 1
fi
