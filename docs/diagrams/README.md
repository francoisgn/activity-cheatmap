# Diagram sources

`functional*.svg` (the path from an idea to the graph) and `architecture*.svg` (what the tool is made of), light and
dark, are generated from code in the Excalidraw style. The README shows them in "How it works".

- `gen.py OUTDIR`: layout as code, standard library only. It writes `functional.excalidraw`,
  `architecture.excalidraw` and their `-dark` twins. Seeds are fixed: a second run gives the same files. The scenes
  open on excalidraw.com, but the next run overwrites them: change `gen.py` instead.
- `render.py OUTDIR NAME...`: exports each scene to a self-contained `.svg` (Excalifont embedded) and a 2x `.png`
  preview through headless Chrome. It fails if the font is missing or if the SVG points to an external URL.

`render.py` needs a tools folder that is not committed (`$EXCALIDRAW_TOOLS`): the `exportToSvg` function of Excalidraw
bundled for the browser, and the Excalifont files. Build it once, outside the repository (Node.js and npm required):

```sh
tools=$HOME/.cache/excalidraw-tools && mkdir -p "$tools" && cd "$tools"
npm init -y >/dev/null
npm install --no-fund --no-audit --save-exact \
  @excalidraw/excalidraw@0.18.0 react@18.3.1 react-dom@18.3.1 esbuild@0.25.12
printf '%s\n' 'export { exportToSvg } from "@excalidraw/excalidraw";' >entry.js
npx esbuild entry.js --bundle --minify --format=iife --global-name=ExcalidrawLib \
  --define:process.env.NODE_ENV='"production"' --define:import.meta.env='{}' \
  --define:import.meta.url='"http://localhost/"' --loader:.css=empty \
  --outfile=excalidraw.bundle.js
mkdir -p fonts && cp -R node_modules/@excalidraw/excalidraw/dist/prod/fonts/Excalifont fonts/
```

Then, from the root of this repository (`CHROME=/path/to/chrome` if it is not the macOS default):

```sh
python3 docs/diagrams/gen.py docs/diagrams
EXCALIDRAW_TOOLS=$HOME/.cache/excalidraw-tools python3 docs/diagrams/render.py docs/diagrams \
  functional functional-dark architecture architecture-dark
rm docs/diagrams/*.png   # previews: look at them, do not commit them
```

Update a diagram, and the text under it in the README, in the same pull request as the change it describes:

| Diagram | Follows |
|---|---|
| `functional` | `run()` and `merge_existing()` in `cheatmap/cli.py`, `compute()` in `cheatmap/plan.py`, `build()` and `push()` in `cheatmap/gitops.py` |
| `architecture` | the modules of `cheatmap/` and their imports, `tests/`, `.github/workflows/ci.yml` |
