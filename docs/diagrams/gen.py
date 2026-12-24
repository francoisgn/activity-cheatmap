#!/usr/bin/env python3
"""Build the two README diagrams as .excalidraw files (light + dark).

Usage: python3 docs/diagrams/gen.py docs/diagrams
Writes functional (the path from an idea to the graph) and architecture (what
the tool is made of), each as NAME.excalidraw and NAME-dark.excalidraw. Layout
as code: fixed coordinates, fixed seeds, so a second run gives the same files.
"""

import json
import random
import sys

LIGHT = {"bg": "#ffffff", "ink": "#1e1e1e", "muted": "#6b737c", "claude": "#d97757", "stop": "#c92a2a"}
DARK = {"bg": "#0d1117", "ink": "#d0d7de", "muted": "#8b949e", "claude": "#d97757", "stop": "#ff8787"}
# light fill -> dark fill (same hue, low luminance)
FILLS = {
    "blue": ("#a5d8ff", "#1b3a57"),
    "green": ("#b2f2bb", "#1d4428"),
    "teal": ("#c3fae8", "#143f37"),
    "red": ("#ffc9c9", "#562525"),
    "violet": ("#d0bfff", "#35275c"),
    "yellow": ("#ffec99", "#4a3f12"),
    "claude": ("#f9d9cb", "#5c2f1f"),
    "gray": ("#e9ecef", "#262c33"),
    "none": ("transparent", "transparent"),
}
EXCALIFONT = 5
CHAR_W = 0.5  # average glyph width / font size, enough to size free text


class Scene:
    def __init__(self, dark):
        self.dark = dark
        self.pal = DARK if dark else LIGHT
        self.els = []
        self.n = 0
        self.rnd = random.Random(42)

    def _base(self, kind, x, y, w, h, **kw):
        self.n += 1
        el = {
            "id": f"{kind[:2]}{self.n}",
            "type": kind,
            "x": x,
            "y": y,
            "width": w,
            "height": h,
            "angle": 0,
            "strokeColor": self.pal["ink"],
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": None,
            "seed": self.rnd.randint(1, 2**31 - 1),
            "version": 1,
            "versionNonce": self.rnd.randint(1, 2**31 - 1),
            "isDeleted": False,
            "boundElements": [],
            "updated": 1,
            "link": None,
            "locked": False,
        }
        el.update(kw)
        self.els.append(el)
        return el

    def text(self, x, y, s, size=20, align="left", w=None, color=None, container=None, valign="top"):
        lines = s.split("\n")
        h = len(lines) * size * 1.25
        if w is None:
            w = max(len(line) for line in lines) * size * CHAR_W
        return self._base(
            "text",
            x,
            y,
            w,
            h,
            text=s,
            originalText=s,
            fontSize=size,
            fontFamily=EXCALIFONT,
            textAlign=align,
            verticalAlign=valign,
            containerId=container,
            lineHeight=1.25,
            autoResize=True,
            strokeColor=self.pal.get(color, color) or self.pal["ink"],
        )

    def note(self, x, y, s, size=18, color="muted"):
        return self.text(x, y, s, size=size, color=color)

    def box(self, x, y, w, h, label="", fill="gray", size=20, dashed=False, ellipse=False, stroke=None, width=2):
        el = self._base(
            "ellipse" if ellipse else "rectangle",
            x,
            y,
            w,
            h,
            backgroundColor=FILLS[fill][1 if self.dark else 0],
            strokeStyle="dashed" if dashed else "solid",
            strokeWidth=width,
            strokeColor=self.pal.get(stroke, stroke) or self.pal["ink"],
            roundness=None if ellipse else {"type": 3},
        )
        if label:
            th = (label.count("\n") + 1) * size * 1.25
            t = self.text(
                x + 6, y + (h - th) / 2, label, size=size, align="center", w=w - 12, container=el["id"], valign="middle"
            )
            el["boundElements"].append({"type": "text", "id": t["id"]})
        return el

    def frame(self, x, y, w, h, title, size=22, stroke="muted", width=2):
        el = self.box(x, y, w, h, fill="none", stroke=stroke, width=width)
        self.text(x + 14, y + 10, title, size=size, color=stroke)
        return el

    def arrow(self, pts, both=False, dashed=False, start=None, end=None, color=None):
        x0, y0 = pts[0]
        rel = [[px - x0, py - y0] for px, py in pts]
        xs = [p[0] for p in rel]
        ys = [p[1] for p in rel]
        el = self._base(
            "arrow",
            x0,
            y0,
            max(xs) - min(xs),
            max(ys) - min(ys),
            points=rel,
            lastCommittedPoint=None,
            startArrowhead="arrow" if both else None,
            endArrowhead="arrow",
            elbowed=False,
            strokeStyle="dashed" if dashed else "solid",
            strokeColor=self.pal.get(color, color) or self.pal["ink"],
            roundness={"type": 2} if len(pts) == 2 else None,
            startBinding=None,
            endBinding=None,
        )
        for key, tgt in (("startBinding", start), ("endBinding", end)):
            if tgt is not None:
                el[key] = {"elementId": tgt["id"], "focus": 0, "gap": 4}
                tgt["boundElements"].append({"type": "arrow", "id": el["id"]})
        return el

    def doc(self):
        return {
            "type": "excalidraw",
            "version": 2,
            "source": "https://excalidraw.com",
            "elements": self.els,
            "appState": {"viewBackgroundColor": self.pal["bg"], "gridSize": None},
            "files": {},
        }


def functional(dark):
    """From a pattern idea to the green days: cheatmap/cli.py, run()."""
    s = Scene(dark)
    s.text(40, 20, "activity-cheatmap: how a pattern reaches your graph", size=30)
    s.note(40, 66, "solid: the tool, on your machine · dashed: on GitHub · red: nothing is pushed", size=20)

    mid, right, w, rw = 250, 540, 420, 340

    you = s.box(80, 120, 340, 100, "You\nmenu, command line or YAML", fill="blue", ellipse=True)
    refused = s.box(
        right,
        120,
        rw,
        100,
        "Refused, with the reason\ninvalid pattern or option,\nperiods that overlap",
        fill="red",
        stroke="stop",
        width=3,
    )
    plan = s.box(
        40, 290, w, 100, "Plan checked\nperiods, pattern, days to skip:\none level per day, 0 to 4", fill="yellow"
    )
    preview = s.box(40, 460, w, 100, "Preview in the terminal\nbefore / after, number of commits", fill="green")
    public = s.box(
        right,
        290,
        rw,
        270,
        "Your public GitHub data\n\naccount creation date:\nnothing shows before it\n\ncurrent graph, on request",
        fill="violet",
        dashed=True,
    )
    check = s.box(
        40,
        650,
        w,
        100,
        "Output repository checked\nan existing drawing is kept,\nexcept what you draw again",
        fill="yellow",
    )
    stop = s.box(
        right,
        650,
        rw,
        100,
        "Stopped\nno access, foreign commits,\nor rewrite not confirmed",
        fill="red",
        stroke="stop",
        width=3,
    )
    build = s.box(
        40,
        820,
        w,
        100,
        "Commits built locally\ndated on each day of the drawing,\nin a separate repository",
        fill="green",
    )
    push = s.box(40, 990, w, 100, "Pushed in batches\noldest first, a pause between two", fill="green")
    out = s.box(
        40, 1160, w, 100, "Your output repository\nyou create it, empty, beforehand", fill="violet", dashed=True
    )
    graph = s.box(
        right, 1160, rw, 100, "Your contribution graph\nshows the pattern", fill="blue", dashed=True, ellipse=True
    )

    s.arrow([(mid, 220), (mid, 290)], start=you, end=plan)
    s.arrow([(442, 290), (442, 170), (right, 170)], start=plan, end=refused, color="stop")
    s.text(456, 236, "invalid", size=20, color="stop")
    s.arrow([(mid, 390), (mid, 460)], start=plan, end=preview)
    s.arrow([(right, 340), (460, 340)], start=public, end=plan)
    s.arrow([(right, 510), (460, 510)], start=public, end=preview)
    s.arrow([(mid, 560), (mid, 650)], start=preview, end=check)
    s.text(mid + 16, 580, "you give the remote\n(a dry run ends here)", size=20)
    s.arrow([(460, 700), (right, 700)], start=check, end=stop, color="stop")
    s.arrow([(mid, 750), (mid, 820)], start=check, end=build)
    s.arrow([(mid, 920), (mid, 990)], start=build, end=push)
    s.arrow([(mid, 1090), (mid, 1160)], start=push, end=out)
    s.text(mid + 16, 1112, "git push", size=20)
    s.arrow([(460, 1210), (right, 1210)], start=out, end=graph)
    return s.doc()


def architecture(dark):
    """The modules of cheatmap/, what checks them, and what they reach."""
    s = Scene(dark)
    s.text(40, 20, "activity-cheatmap: what it is made of", size=30)
    s.note(40, 66, "solid: in this repository · dashed: outside it", size=20)

    s.frame(40, 110, 840, 640, "cheatmap/  the Python package", stroke="claude", width=3)
    menu = s.box(60, 166, 400, 80, "menu.py\ninteractive menu, step by step", fill="blue")
    s.note(490, 180, "opens when the tool is\nrun without options", size=20)
    cli = s.box(60, 316, 800, 80, "cli.py\nreads the command line, runs the steps in order", fill="claude")
    cols = (60, 265, 470, 675)
    labels = (
        ("plan.py\nperiods.py\nconfig.py\n\nplan, dates,\nYAML files", "yellow"),
        ("render.py\nui.py\n\npreview and\nstatus lines\nin the terminal", "green"),
        ("github.py\n\nreads public\ndata, without\na token", "teal"),
        ("gitops.py\n\ncalls git:\nbuild, fetch,\nthrottled push", "teal"),
    )
    plan, render, github, gitops = (s.box(x, 456, 185, 170, label, fill=fill) for x, (label, fill) in zip(cols, labels))
    pats = s.box(60, 676, 390, 58, "patterns.py · font.py · sprites.py", fill="yellow")

    s.arrow([(260, 246), (260, 316)], start=menu, end=cli)
    s.text(276, 268, "runs the same command line", size=20)
    for x, box in zip(cols, (plan, render, github, gitops)):
        s.arrow([(x + 92, 396), (x + 92, 456)], start=cli, end=box)
    s.arrow([(152, 626), (152, 676)], start=plan, end=pats)
    s.text(168, 640, "a level for each day", size=20)

    tests = s.box(60, 830, 390, 80, "tests/\nunit tests, no network", fill="gray")
    ci = s.box(
        60,
        980,
        390,
        110,
        ".github/workflows/ci.yml\npre-commit hooks, and the tests\non Linux, macOS and Windows",
        fill="gray",
    )
    s.arrow([(255, 830), (255, 750)], start=tests)
    s.text(271, 778, "checks", size=20)
    s.arrow([(255, 980), (255, 910)], start=ci, end=tests)
    s.text(271, 932, "runs", size=20)

    data = s.box(470, 830, 185, 130, "GitHub\nprofile page,\npublic API", fill="violet", dashed=True)
    local = s.box(675, 830, 185, 130, "out/<repo>\nlocal git\nrepository", fill="green", dashed=True)
    remote = s.box(470, 1040, 390, 80, "Your output repository\non GitHub, created by you", fill="violet", dashed=True)
    s.arrow([(562, 626), (562, 830)], start=github, end=data)
    s.arrow([(767, 626), (767, 830)], start=gitops, end=local)
    s.arrow([(767, 960), (767, 1040)], both=True, start=local, end=remote)
    s.text(628, 988, "fetch, push", size=20)
    return s.doc()


def main():
    out = sys.argv[1]
    for name, fn in (("functional", functional), ("architecture", architecture)):
        for dark, suffix in ((False, ""), (True, "-dark")):
            with open(f"{out}/{name}{suffix}.excalidraw", "w", encoding="utf-8") as f:
                json.dump(fn(dark), f, indent=1)
                f.write("\n")


if __name__ == "__main__":
    main()
