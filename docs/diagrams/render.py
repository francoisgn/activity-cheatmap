#!/usr/bin/env python3
"""Export .excalidraw files to self-contained .svg (Excalifont embedded) and a 2x .png preview.

Usage: EXCALIDRAW_TOOLS=DIR python3 render.py OUTDIR name [name...]

DIR holds what is not committed (see README.md): excalidraw.bundle.js
(@excalidraw/excalidraw 0.18 `exportToSvg` bundled with esbuild) and
fonts/Excalifont/*.woff2. Headless Chrome ($CHROME) runs the export; the PNG
is a screenshot of the SVG loaded through <img>, as GitHub displays it.
"""

import functools
import html
import http.server
import json
import os
import re
import subprocess
import sys
import threading

# Headless Chrome/Chromium: $CHROME, else the macOS default location.
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
TOOLS = os.path.abspath(os.environ.get("EXCALIDRAW_TOOLS", "."))
OUT = ""

EXPORT_PAGE = """<!doctype html><meta charset="utf-8">
<script>window.EXCALIDRAW_ASSET_PATH = "/";</script>
<script src="/excalidraw.bundle.js"></script>
<textarea id="out"></textarea>
<script>
const scene = %(scene)s;
(async () => {
  const out = document.getElementById('out');
  try {
    const svg = await ExcalidrawLib.exportToSvg({
      elements: scene.elements,
      appState: {...scene.appState, exportBackground: true,
                 exportWithDarkMode: false, exportEmbedScene: false},
      files: {}, exportPadding: 24});
    out.textContent = svg.outerHTML;
  } catch (e) {
    out.textContent = 'ERROR ' + e + ' ' + e.stack;
  }
})();
</script>
"""

PREVIEW_PAGE = """<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:%(bg)s}img{display:block}</style>
<img src="/out/%(name)s.svg">
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    """/export/NAME and /preview/NAME pages, /out/* from OUTDIR, the rest from TOOLS."""

    def log_message(self, *a):
        pass

    def translate_path(self, path):
        if path.startswith("/out/"):
            return os.path.join(OUT, os.path.basename(path.split("?")[0]))
        return super().translate_path(path)

    def do_GET(self):
        kind, _, name = self.path.strip("/").partition("/")
        if kind not in ("export", "preview"):
            return super().do_GET()
        # Diagram names only: no path separators or dots reach the filesystem.
        if not re.fullmatch(r"[a-z0-9-]+", name):
            return self.send_error(404)
        bg = "#0d1117" if name.endswith("-dark") else "#ffffff"
        if kind == "export":
            src = os.path.normpath(os.path.join(OUT, name + ".excalidraw"))
            if not src.startswith(os.path.normpath(OUT) + os.sep):
                return self.send_error(404)
            with open(src) as f:
                page = EXPORT_PAGE % {"scene": json.dumps(json.load(f))}
        else:
            page = PREVIEW_PAGE % {"name": name, "bg": bg}
        body = page.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        return None


def chrome(*args):
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", *args]
    if hasattr(os, "geteuid") and os.geteuid() == 0:  # root in a container: Chrome refuses its sandbox
        cmd.insert(1, "--no-sandbox")
    return subprocess.run(cmd, capture_output=True, text=True, timeout=180).stdout


def export(port, name):
    svg = dom = ""
    for _ in range(3):  # the virtual clock sometimes runs out before the font subsetting ends
        dom = chrome("--virtual-time-budget=30000", "--dump-dom", f"http://127.0.0.1:{port}/export/{name}")
        m = re.search(r'<textarea id="out">(.*?)</textarea>', dom, re.S)
        svg = html.unescape(m.group(1)) if m else ""
        if svg:
            break
    if not svg.startswith("<svg"):
        sys.exit(f"{name}: export failed: {svg[:500] or dom[-500:]}")
    # GitHub shows the file through <img>: nothing may be fetched from outside.
    fonts = re.findall(r"@font-face\s*{[^}]*}", svg)
    if not any("Excalifont" in f and "data:font/woff2" in f for f in fonts):
        sys.exit(f"{name}: Excalifont is not embedded in the SVG")
    if "<!-- svg-source:excalidraw -->" not in svg:  # house style D3: the marker says it is an Excalidraw export
        sys.exit(f"{name}: the Excalidraw marker is missing")
    if re.search(r"url\(\s*[\"']?(https?:)?//", svg):
        sys.exit(f"{name}: the SVG references an external URL")
    families = set(re.findall(r'font-family="([^"]*)"', svg))
    if any(not f.startswith("Excalifont") for f in families):
        sys.exit(f"{name}: text not in Excalifont: {sorted(families)}")
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(svg + "\n")
    w = float(re.search(r'width="([\d.]+)"', svg).group(1))
    h = float(re.search(r'height="([\d.]+)"', svg).group(1))
    chrome(
        f"--window-size={int(w + 0.99)},{int(h + 0.99)}",
        "--force-device-scale-factor=2",
        "--virtual-time-budget=5000",
        "--screenshot=" + os.path.join(OUT, name + ".png"),
        f"http://127.0.0.1:{port}/preview/{name}",
    )
    print(f"{name}: {int(w)}x{int(h)}, svg {len(svg) // 1024} KiB")


def main():
    global OUT
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if not os.path.isfile(os.path.join(TOOLS, "excalidraw.bundle.js")):
        sys.exit(f"excalidraw.bundle.js not found in {TOOLS}: set EXCALIDRAW_TOOLS (see README.md)")
    OUT = os.path.abspath(sys.argv[1])
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=TOOLS))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    for name in sys.argv[2:]:
        export(srv.server_address[1], name)


if __name__ == "__main__":
    main()
