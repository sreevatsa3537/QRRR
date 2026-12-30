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
    args = parser.parse_args()

    parsed_url = urlparse(args.url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        parser.error("url must be a complete public HTTP(S) URL")

    output_path = Path(args.output)
    qrcode.make(args.url).save(output_path)
    print(f"QR code saved to {output_path}")


if __name__ == "__main__":
    main()
