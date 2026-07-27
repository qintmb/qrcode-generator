import qrcode
from qrcode.constants import ERROR_CORRECT_H
import argparse
import os
import sys
import re
import platform
import webbrowser
from PIL import Image
import io

_HAS_CAIRO = None  # lazy check


def _can_use_svg():
    global _HAS_CAIRO
    if _HAS_CAIRO is None:
        try:
            import cairosvg  # noqa: F401
            _HAS_CAIRO = True
        except (ImportError, OSError):
            _HAS_CAIRO = False
    return _HAS_CAIRO


OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def sanitize_filename(text):
    clean = re.sub(r"https?://", "", text)
    clean = re.sub(r"[^a-zA-Z0-9._-]", "_", clean)
    clean = clean.strip("._-")[:100]
    return clean or "qrcode"


def _open_logo(path):
    """Load PNG/JPG/SVG as RGBA. Returns None on failure."""
    try:
        if path.lower().endswith(".svg"):
            if not _can_use_svg():
                print("\u26a0\ufe0f SVG: install cairosvg (uv sync)")
                return None
            import cairosvg
            data = cairosvg.svg2png(url=path, output_width=512)
            return Image.open(io.BytesIO(data)).convert("RGBA")
        return Image.open(path).convert("RGBA")
    except Exception as e:
        print(f"\u26a0\ufe0f Logo fail: {e}")
        return None


def _combine_center(qr_img, logo_path):
    """Overlay logo centered on QR. Returns modified copy."""
    if not logo_path:
        return qr_img
    try:
        if not isinstance(qr_img, Image.Image):
            qr_img = qr_img.get_image().convert("RGBA")
        else:
            qr_img = qr_img.convert("RGBA")
        qr_w, qr_h = qr_img.size
        cap = int(min(qr_w, qr_h) * 0.25)

        logo = _open_logo(logo_path)
        if not logo:
            return qr_img
        logo.thumbnail((cap, cap), Image.Resampling.LANCZOS)

        pix = Image.new("RGB", qr_img.size, (255, 255, 255))
        pix.paste(qr_img)
        cx, cy = qr_w // 2, qr_h // 2
        pix.paste(logo, (cx - logo.size[0] // 2, cy - logo.size[1] // 2), logo)
        return pix
    except Exception as e:
        print(f"\u26a0\ufe0f Overlay skip: {e}")
        return qr_img


def generate_qr(data, fill_color, back_color, logo_path=None):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = os.path.join(OUTPUT_DIR, f"qr_{sanitize_filename(data)}.png")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=20,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    if logo_path:
        img = _combine_center(img, logo_path)
    img.save(filename)

    return filename


def auto_open(filepath):
    system = platform.system()

    try:
        if system == "Darwin":
            os.system(f"open '{filepath}'")
        elif system == "Windows":
            os.startfile(filepath)
        else:
            os.system(f"xdg-open '{filepath}'")
    except Exception:
        pass


def _input(prompt, default):
    try:
        if not sys.stdin.isatty():
            return default
        val = input(prompt).strip()
        return val or default
    except (EOFError, OSError):
        return default


def main():
    parser = argparse.ArgumentParser(description="QR Code Generator CLI Tool")

    parser.add_argument("url", nargs="?", help="input URL link for QR")
    parser.add_argument("--logo", help="path to logo/image overlay")
    parser.add_argument("--fill", help="QR color(default: black)", default=None)
    parser.add_argument("--bg", help="background color (default: white)", default=None)
    parser.add_argument("--no-open", action="store_true", help="no auto-open file")

    args = parser.parse_args()

    data = args.url
    if not data:
        data = input("input URL / text for QR: ").strip()
        if not data:
            print("❌ URL / no empty text fill.")
            sys.exit(1)

    fill_color = args.fill if args.fill else _input("QR color (default: black): ", "black")
    back_color = args.bg if args.bg else _input("Background color (default: white): ", "white")

    logo_path = args.logo if args.logo else _input("Logo path (optional, Enter to skip): ", "")

    try:
        filename = generate_qr(data, fill_color, back_color, logo_path or None)
        abs_path = os.path.abspath(filename)

        print("\n====================================")
        print("✅ QR Code success!")
        print(f"📁 File      : {filename}")
        print(f"🎨 Color     : {fill_color} on {back_color}")
        print(f"🔗 Data      : {data}")
        if logo_path:
            print(f"🖼 Logo      : {logo_path}")
        print("====================================\n")

        if not args.no_open:
            auto_open(abs_path)

    except Exception as e:
        print("❌ Failed generate QR Code")
        print("Error:", e)


if __name__ == "__main__":
    main()
