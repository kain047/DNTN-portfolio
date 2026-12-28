"""Assemble index.html from the pieces.
Edit the files in partials/ and pages/, then run:   python3 build.py
index.html is the only file the browser needs (plus css/, js/, assets/, cv/)."""
from pathlib import Path
ROOT = Path(__file__).parent
PAGES = ["home", "projects", "rb2026", "publication", "experience", "skills", "certificates"]  # order = order in the file
read = lambda p: (ROOT / p).read_text(encoding="utf8").rstrip() + "\n"

html = read("partials/head.html") + read("partials/header.html") + "\n<main>\n\n"
for n in PAGES:
    html += read(f"pages/{n}.html") + "\n"
html += "</main>\n\n" + read("partials/footer.html") + "\n"
for js in ("lang", "router", "contact"):
    html += f'<script src="js/{js}.js"></script>\n'
html += "</body>\n</html>\n"
(ROOT / "index.html").write_text(html, encoding="utf8")
print("wrote index.html", len(html), "bytes")
