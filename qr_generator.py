import argparse
import os
from urllib.parse import urlparse
import qrcode


def is_valid_url(url: str) -> bool:
    """Validates that the given string is a proper HTTP/HTTPS URL."""
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def generate_qr_code(path: str, url: str) -> str:
    """Generates a QR code image from a URL and saves it to the given path."""
    if not is_valid_url(url):
        raise ValueError(f"Invalid URL provided: '{url}'. Must start with http:// or https://")

    # Ensure parent directories exist if a nested path is provided (e.g., output/qr.png)
    parent_dir = os.path.dirname(path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)
    return os.path.abspath(path)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a QR code PNG from a URL and save it to a specified path."
    )
    parser.add_argument("path", type=str, help="Destination file path (e.g., output/my_qr.png)")
    parser.add_argument("url", type=str, help="The URL to encode into a QR code")

    args = parser.parse_args()
    try:
        saved_path = generate_qr_code(args.path, args.url)
        print(f"Success! QR code saved to: {saved_path}")
    except ValueError as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
