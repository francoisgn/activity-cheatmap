# Visual sources

## Header and social preview (`docs/assets/`)

`header.svg` is the source of `header.png` (README banner, 2560×720, 2x) and `social-preview.html` the source of
`social-preview.png` (1280×640, uploaded by hand in Settings → General → Social preview). Both sources are
generated: do not edit them, change `gen-visuals.py`.

- `gen-visuals.py` (standard library only) writes the two sources. They share one drawing, a year of contribution
  graph that says `HELLO ♥`: the lit cells come from the package's own `text` pattern on the grid of a real year
  (what `python3 -m cheatmap -p 2025 -P text -o "text=HELLO ♥" --dry-run` previews), and the faint cells stand
  for the activity already on a profile (a fixed pseudo-random scatter, the same at every run). A change to the
  font or to the `text` pattern changes the images at the next run.
- `JetBrainsMono-latin.woff2`: latin subset of JetBrains Mono, embedded in both sources as a `data:` URI, so the
  render needs no installed font and no network. The font is **not** under this repository's licence: it is
  Copyright 2020 The JetBrains Mono Project Authors, under the SIL Open Font License 1.1, whose text is in
  [`OFL.txt`](OFL.txt) next to it. The same holds for the copies embedded in `header.svg` and
  `social-preview.html`.
- `render-visuals.sh` runs the generator, then exports the two PNGs with headless Chrome.

```sh
docs/assets/src/render-visuals.sh        # CHROME=/path/to/chrome to override
```

Rules for a change: same graph and same name in both images; English; no count, version or feature list (a link
preview already shared keeps the old image); no logo or brand mark; the social preview stays readable shrunk to
400×200.
