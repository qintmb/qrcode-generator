<p align="center">
  <img src="preview.png" alt="QR Code Generator Preview" width="500">
</p>

<h1 align="center">QR Code Generator</h1>

<p align="center">
  <strong>Generate QR codes from URLs or text — right from your terminal.</strong>
  <br>
  Built with Python &middot; <code>qrcode[pil]</code> &middot; <code>uv</code>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-≥3.11-blue" alt="Python ≥3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
</p>

---

## ✨ Features

- **Any data** — URL or free text
- **Logo overlay** — center a logo/image (PNG, JPG, SVG)
- **Color pick** — custom QR & background colors
- **High error correction** — stays scannable with overlay
- **Auto-open** — opens result file after generation
- **Interactive & CLI** — run with or without arguments

## 📦 Requirements

- Python ≥ 3.11
- [uv](https://docs.astral.sh/uv/) package manager

## ⚙️ Installation

```bash
uv sync
```

Installs all dependencies — `qrcode[pil]`, `cairosvg` (SVG support), etc.

## 🚀 Usage

### Interactive Mode

```bash
uv run generate.py
```

### CLI Mode

```bash
uv run generate.py "https://example.com"
```

### Options

| Argument | Description |
|---|---|
| `URL` | URL or text for QR |
| `--logo PATH` | Center overlay logo/image |
| `--fill COLOR` | QR color (default: black) |
| `--bg COLOR` | Background color (default: white) |
| `--no-open` | Disable auto-open on completion |

### Examples

```bash
# Basic QR
uv run generate.py "https://github.com"

# Custom colors + logo
uv run generate.py "https://github.com" --fill red --bg yellow --logo logo.png

# Just logo, skip auto-open
uv run generate.py "https://example.com" --logo logo.svg --no-open
```

Results saved to `output/` as PNG.

## 📁 Structure

```
qrcode-generator/
├── generate.py       # Main entry point
├── main.py           # Placeholder
├── preview.png       # Preview image
├── output/           # Generated QR files
├── pyproject.toml    # Project config & deps
├── uv.lock           # uv lock file
└── README.md
```

## 📄 License

MIT
