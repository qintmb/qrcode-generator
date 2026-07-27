import qrcode
import argparse
import os
import sys
import re
import platform
import webbrowser


OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def sanitize_filename(text):
    clean = re.sub(r"https?://", "", text)
    clean = re.sub(r"[^a-zA-Z0-9._-]", "_", clean)
    clean = clean.strip("._-")[:100]
    return clean or "qrcode"


def generate_qr(data, fill_color, back_color):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = os.path.join(OUTPUT_DIR, f"qr_{sanitize_filename(data)}.png")

    qr = qrcode.QRCode(
        version=None,
        box_size=20,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)

    return filename


def auto_open(filepath):
    system = platform.system()

    try:
        if system == "Darwin":  # macOS
            os.system(f"open '{filepath}'")
        elif system == "Windows":
            os.startfile(filepath)
        else:  # Linux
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
    parser.add_argument("--fill", help="QR color(default: black)", default=None)
    parser.add_argument("--bg", help="background color (default: white)", default=None)
    parser.add_argument("--no-open", action="store_true", help="no auto-open file")

    args = parser.parse_args()

    # URL input
    data = args.url
    if not data:
        data = input("input URL / text for QR: ").strip()
        if not data:
            print("❌ URL / no empty text fill.")
            sys.exit(1)

    # Warna
    fill_color = args.fill if args.fill else _input("QR color (default: black): ", "black")
    back_color = args.bg if args.bg else _input("Background color (default: white): ", "white")

    try:
        filename = generate_qr(data, fill_color, back_color)
        abs_path = os.path.abspath(filename)

        print("\n====================================")
        print("✅ QR Code success!")
        print(f"📁 File      : {filename}")
        print(f"📍 Path Location    : {abs_path}")
        print(f"🎨 Color     : {fill_color} on {back_color}")
        print(f"🔗 Data      : {data}")
        print("====================================\n")

        if not args.no_open:
            auto_open(abs_path)

    except Exception as e:
        print("❌ Failed generate QR Code")
        print("Error:", e)


if __name__ == "__main__":
    main()
