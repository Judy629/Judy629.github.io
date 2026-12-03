"""Generate print-ready QR codes for the business card.

Usage:  python make_qr.py https://your-site-url
Needs:  pip install segno
Outputs qr-card.svg (vector, best for printing) and qr-card.png (1200 px).
"""
import sys
import segno

url = sys.argv[1] if len(sys.argv) > 1 else input("Website URL: ").strip()
qr = segno.make(url, error="m")
qr.save("qr-card.svg", scale=10, border=2, dark="#1c1b19")
qr.save("qr-card.png", scale=40, border=2, dark="#1c1b19")
print(f"Saved qr-card.svg and qr-card.png -> {url}")
