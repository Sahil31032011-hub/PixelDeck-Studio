"""Local quality check for the PixelDeck Studio static website.

Run with: python build.py
GitHub Pages serves index.html as a static site; it does not execute Python.
This script checks the HTML/CSS/JS source before you publish changes.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "index.html"

def main():
    if not SITE.exists():
        print("ERROR: index.html was not found.")
        return 1

    html = SITE.read_text(encoding="utf-8")
    checks = {
        "HTML document": "<!doctype html>" in html.lower(),
        "Responsive viewport": 'name="viewport"' in html,
        "CSS animation styles": "@keyframes" in html,
        "JavaScript interaction": "<script>" in html and "</script>" in html,
        "Smooth scrolling": "scroll-behavior:smooth" in html,
        "Services section": 'id="services"' in html,
        "Examples section": 'id="work"' in html,
        "Pricing section": 'id="pricing"' in html,
        "Contact section": 'id="contact"' in html,
    }

    print("PixelDeck Studio — website quality check")
    print("-" * 42)
    for label, passed in checks.items():
        print(f"[{'OK' if passed else 'MISSING'}] {label}")

    if re.search(r'YOUR_SUPERVISED_EMAIL@example\.com', html):
        print("\nNOTE: Replace the contact email placeholder before enabling enquiries.")
    failed = [label for label, passed in checks.items() if not passed]
    print(f"\nResult: {len(checks) - len(failed)}/{len(checks)} checks passed.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
