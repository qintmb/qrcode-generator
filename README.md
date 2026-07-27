# QR Code Generator

CLI tool to generate QR codes from URLs or text directly from your terminal. Built with Python + `qrcode[pil]`.

## Features

- Generate QR from any URL or free text
- Overlay logo/image at center (supports PNG, JPG, SVG)
- High error correction (H) for reliable scanning with overlay
- Customizable QR and background colors
- Auto-open generated QR after creation
- Interactive mode (run without arguments)
- CLI mode (pass arguments directly)

## Requirements

- Python >= 3.11
- [uv](https://docs.astral.sh/uv/) as package manager

## Installation

```bash
uv sync
```

This installs all dependencies (including `qrcode[pil]` and `cairosvg` for SVG support).

## Usage

### Interactive Mode

Run without arguments, enter data and colors manually:

```bash
uv run generate.py
```

### CLI Mode

```bash
uv run generate.py "https://example.com"
```

### Full Options

```bash
uv run generate.py [URL] [--logo PATH] [--fill COLOR] [--bg COLOR] [--no-open]
```

| Argument | Description |
|---|---|
| `URL` | URL or text for QR (optional, can be entered manually) |
| `--logo` | Path to logo/image to overlay at center |
| `--fill` | QR code color (default: black) |
| `--bg` | Background color (default: white) |
| `--no-open` | Don't auto-open the result file |

### Examples

```bash
# Black and white QR
uv run generate.py "https://github.com"

# Red QR on yellow background
uv run generate.py "https://github.com" --fill red --bg yellow

# QR with logo overlay
uv run generate.py "https://github.com" --logo logo.png

# QR without auto-open
uv run generate.py "https://github.com" --no-open
```

QR results are saved in the `output/` folder as PNG.

## Project Structure

```
qrcode-generator/
├── generate.py      # Main entry point
├── main.py          # Placeholder
├── output/          # Generated QR output folder
├── pyproject.toml   # Project config & dependencies
├── uv.lock          # uv lock file
└── README.md
```

## License

MIT
