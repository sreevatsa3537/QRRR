import argparse
from pathlib import Path
from urllib.parse import urlparse

import qrcode


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a QR code for the deployed index.html page."
    )
    parser.add_argument("url", help="Public HTTP(S) URL of the deployed page")
    parser.add_argument(
        "--output",
        default="qr.png",
        help="Output PNG path (default: qr.png)",
    )
    parser.add_argument(
        "--version",
        type=int,
        default=13,
        help="Minimum QR version from 1 to 40; higher values look denser (default: 13)",
    )
    args = parser.parse_args()

    parsed_url = urlparse(args.url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        parser.error("url must be a complete public HTTP(S) URL")
    if not 1 <= args.version <= 40:
        parser.error("--version must be between 1 and 40")

    output_path = Path(args.output)
    qr = qrcode.QRCode(version=args.version, box_size=10, border=4)
    qr.add_data(args.url)
    qr.make(fit=True)
    qr.make_image().save(output_path)
    print(f"QR code saved to {output_path}")


if __name__ == "__main__":
    main()
