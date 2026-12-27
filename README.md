<p align="center">
  <img src="docs/assets/banner.png" width="100%" alt="activity-cheatmap banner: a year of GitHub contribution graph on which the green days spell HELLO and a heart in pixel letters">
</p>

<h1 align="center">activity-cheatmap</h1>

<p align="center">
  <strong>Draw patterns on your GitHub contribution graph with backdated commits: gradients, weekly rhythms, shapes, text and pixel art.</strong><br>
  <sub>interactive menu · live before/after preview · local <code>git fast-import</code> · throttled incremental pushes · pure Python</sub>
</p>

<p align="center">
  <a href="https://buymeacoffee.com/francoisgn"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy%20me%20a%20coffee-%E2%98%95-FFDD00?logo=buymeacoffee&amp;logoColor=black"></a>
</p>

<p align="center"><sub>English &nbsp;|&nbsp; license <a href="LICENSE">PolyForm Strict 1.0.0</a></sub></p>

<p align="center">
  <a href=".github/workflows/ci.yml"><img alt="CI" src="https://github.com/francoisgn/activity-cheatmap/actions/workflows/ci.yml/badge.svg"></a>
  <a href="pyproject.toml"><img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&amp;logoColor=white"></a>
  <a href="LICENSE"><img alt="license PolyForm Strict 1.0.0" src="https://img.shields.io/badge/license-PolyForm%20Strict%201.0.0-lightgrey"></a>
  <a href="https://coderabbit.ai"><img alt="CodeRabbit reviews" src="https://img.shields.io/coderabbit/prs/github/francoisgn/activity-cheatmap?label=CodeRabbit%20reviews&amp;labelColor=171717&amp;color=FF570A"></a>
</p>

## TL;DR

- 🟢 Every day's shade is decided by the pattern: gradients, weekly rhythms, geometric shapes, text and pixel art, unlike random fillers.
- 🟢 Commits are built locally in a separate repository with `git fast-import` (thousands in seconds, no network), then pushed in throttled batches to **your own empty repository**.
- 🟠 GitHub only: GitLab counts pushes at push time, not commits at their date, so backdating cannot work there.
- 🔴 Never creates the output repository, and never touches other branches on the remote.

```
        .-~~~-.
       (  ~ ~  )                ) ) )
        '-----'                ( ( (
         |___|                  ) ) )
        ▐▛███▜▌
       ▝▜█████▛▘━━━━━━━━━━━━(__________)
         ▘▘ ▝▝                ^^^^^^
```

Draw patterns on your GitHub contribution graph with backdated commits:
gradients, weekly rhythms, geometric shapes, text and pixel art.
Unlike random fillers, every day's shade is decided by the pattern.

**GitHub only**: GitLab counts pushes at push time, not commits at their date, so backdating can't work there.

Inspired by [dacappo/github-heatmap](https://github.com/dacappo/github-heatmap), rewritten from scratch.

```
2025  after  (1920 commits, existing activity ignored)          ← the "Clawd parade" example
    Jan     Feb     Mar       Apr     May       Jun     Jul     Aug       Sep     Oct     Nov       Dec
      · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·
Mon   █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ ·
      █ · █ █ █ · █ · · · · █ · █ █ █ · █ · · · · █ · █ █ █ · █ · · · · █ · █ █ █ · █ · · · · █ · █ █ █ · █ ·
Wed █ █ █ █ █ █ █ █ █ · · █ █ █ █ █ █ █ █ █ · · █ █ █ █ █ █ █ █ █ · · █ █ █ █ █ █ █ █ █ · · █ █ █ █ █ █ █ █ █
    · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █ · · · · █ █ █ █ █ █ █
Fri · █ · █ · █ · █ · · · · █ · █ · █ · █ · · · · █ · █ · █ · █ · · · · █ · █ · █ · █ · · · · █ · █ · █ · █
    · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·
```

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/functional-dark.svg">
    <img src="docs/diagrams/functional.svg" width="100%" alt="Path of a pattern: you describe it in the menu, on the command line or in YAML; the plan is checked against the account creation date, or refused; it is previewed in the terminal, next to your current graph on request; the output repository is checked, and the run stops on no access, foreign commits or an unconfirmed rewrite; commits are built locally, pushed in batches to your output repository, and your contribution graph shows the pattern">
  </picture>
</p>

1. You describe a **plan**: periods + pattern, from the menu, CLI options or a YAML file.
2. The plan is checked and turned into one level (0 to 4) per day. An invalid pattern or option, or periods that
   overlap, are refused with the reason. The creation date of your account, read from GitHub's public API when your
   login is known, removes the days that would never show.
3. The result is previewed in the terminal, optionally next to your current
   graph (before / after). A dry run ends here.
4. The output repository is checked. An existing drawing is kept, except the periods you draw again (or all of it with
   `--force`). The run stops with nothing pushed if the repository is not accessible, if it holds commits that the
   tool did not make (unless `--force`), or if you do not confirm a rewrite.
5. The commits are created **locally** in a separate repository (`out/<repo>`)
   with `git fast-import`: a few seconds for thousands of commits, no network.
6. The history is pushed to **your own empty repository**, oldest first, in throttled batches. Your contribution
   graph then shows the pattern.

The tool (this repo) and the fake commits (your output repo) stay separate.
**The output repository must already exist**: the tool never creates it.
Create it empty (no README), private is fine, at <https://github.com/new> or with
`gh repo create cheatmap-output --private`.

### What it is made of

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/architecture-dark.svg">
    <img src="docs/diagrams/architecture.svg" width="100%" alt="The cheatmap package: menu.py runs the same command line as cli.py, which calls plan, periods and config, render and ui, github.py and gitops.py; the plan asks patterns, font and sprites for a level per day; github.py reads GitHub's profile page and public API; gitops.py builds a local repository in out, which fetches from and pushes to your output repository; the CI workflow runs the tests, which check the package">
  </picture>
</p>

| Part | Role | Works with |
|---|---|---|
| `cheatmap/menu.py` | interactive menu, opened when the tool is run without options | runs the same command line through `cli.py` |
| `cheatmap/cli.py` | reads the command line and runs the steps in order | every module below |
| `plan.py`, `periods.py`, `config.py` | the plan, its dates, YAML files | ask the patterns for a level for each day |
| `patterns.py`, `font.py`, `sprites.py` | gradients, shapes, text and pixel art | called by `plan.py` |
| `render.py`, `ui.py` | preview and status lines in the terminal | called by `cli.py` |
| `github.py` | reads public data without a token | GitHub's public profile page and API |
| `gitops.py` | calls the `git` installed on your machine: build, fetch, throttled push | `out/<repo>` on your machine, then your output repository on GitHub |
| `tests/` | unit tests, no network | check the package |
| `.github/workflows/ci.yml` | pre-commit hooks, and the tests on Linux, macOS and Windows | runs `tests/`, except on documentation-only pull requests |

Diagram sources: [docs/diagrams/](docs/diagrams/README.md).

## Requirements

- Python 3.9+ (the macOS system `python3` works) and git 2.28+, no dependency for the core.
- Optional: `pip install pyyaml` to read YAML plans, `pip install pillow` for image files.
  Or `pip install ".[all]"`, which also installs a `cheatmap` command.
- macOS, Linux and Windows (PowerShell): see [Windows](#windows) below.

### Windows

- Install Python from <https://www.python.org/downloads/> (or `winget install Python.Python.3.13`)
  and [Git for Windows](https://git-scm.com/download/win).
- Run `python -m cheatmap` instead of `python3 -m cheatmap` (`python3` is only a
  Microsoft Store alias). The menu prints commands in PowerShell syntax.
- Multi-line examples below use `\`: in PowerShell, continue lines with a backtick `` ` ``,
  or write the command on one line.
- Windows Terminal (default on Windows 11) shows the colours and the spinner; the
  legacy console gets them too when it supports ANSI, plain text otherwise.

## Quick start: the menu

```sh
git clone git@github.com:francoisgn/activity-cheatmap.git && cd activity-cheatmap
python3 -m cheatmap
```

Without arguments, an interactive menu starts:

```
Main menu
├── 1  Pattern examples
│   ├── 1.1  Examples         curated gallery, previewed on last year → "use this pattern"
│   └── 1.2  Random           roll random patterns until one fits    → "use this pattern"
├── 2  Generate
│   ├── 2.1  Pattern type     + its options (text, direction, levels…)
│   ├── 2.2  Time coverage    by year, by semester, or start (01/01, 01/07) → end (30/06, 31/12),
│   │                         from 2008 or your account creation year
│   ├── 2.3  Days to skip     none, weekends, weekdays, custom days
│   ├── 2.4  Preview          before (your current graph) / after, then:
│   │                         push · save as YAML · change any step · show the command
│   └── 2.5  Push             remote URL (repo created beforehand); an existing drawing
│                             is kept (periods added or redrawn) unless you wipe it;
│                             throttled push with progress
├── 3  2020 lockdown special  predefined Clawd / COVID scenes for 2020, straight to the preview
└── 4  List patterns
```

Navigation: type the number, `b` to go back, `q` to quit. In text prompts,
Enter keeps the value in brackets and `<` goes back. Every preview and push
prints the equivalent command line, and *Show the command* gives it ready to
copy into a script.

## Command line (scripts, power users)

Everything the menu does is a plain command:

```sh
# 1. preview
python3 -m cheatmap --period 2025 --pattern gradient-diag -o direction=up-right -o cycles=4 --dry-run

# 2. compare with your current graph (reads your public profile page)
python3 -m cheatmap --period 2025 --pattern gradient-diag -o direction=up-right -o cycles=4 --dry-run --compare <user>

# 3. create an EMPTY repository on GitHub, then generate and push
python3 -m cheatmap --period 2025 --pattern gradient-diag -o direction=up-right -o cycles=4 \
  --remote git@github.com:<user>/cheatmap-output.git
```

| Option | Use |
|---|---|
| `-p, --period` | `YYYY`, `YYYY-H1`, `YYYY-H2`, repeatable |
| `-P, --pattern` / `-o key=value` | pattern and its options |
| `--skip` | days without commits |
| `--scale` | commits per level (1-10, default 3) |
| `-c, --config` / `--save-config` | read / write a YAML plan |
| `-n, --dry-run` | preview only |
| `--compare USER` | show the current graph of USER before the plan |
| `--user LOGIN` | GitHub login used to check the account creation date (default: `--compare`, or the login in a noreply email) |
| `--no-preview` | no graph in the output (scripts) |
| `-r, --remote` | output repository to push to |
| `--force` / `-y, --yes` | replace the whole existing drawing / no confirmation |
| `--batch-size`, `--delay` | push throttling (default 1000 commits, 2s) |
| `--name`, `--email`, `--branch`, `--workdir`, `--message` | commit identity and output details |
| `-m, --menu` | start the menu explicitly |

`python3 -m cheatmap --help` has the full list.

## Periods

Full years or half years only, to keep things simple:

| Period | Dates |
|---|---|
| `2025` | Jan 1 – Dec 31 |
| `2025-H1` (or `S1`) | Jan 1 – Jun 30 |
| `2025-H2` (or `S2`) | Jul 1 – Dec 31 |

- Any year from **2008** (GitHub's opening) to today, as many as you want.
- **Your account's creation date** is the real limit: contributions dated
  before it never show. The tool reads it from the public API (one call, no
  token) using `--user`, `--compare` or the login in your noreply email:
  periods ending before it are refused, and the days before it in a period
  are skipped. If the login is unknown, you get a warning: check it yourself.
- Periods cannot overlap. The current period is clipped to today; future periods are refused.
- Each period is its own canvas: patterns are computed on the period's grid
  (one column per week starting on Sunday, one row per weekday), like the yearly
  views of your GitHub profile.

## Levels and commits

GitHub shows **5 shades**: empty + 4 greens. Patterns work with **levels 0 to 4**,
and each day gets `level × scale` commits (`--scale`, default 3, max 10).

GitHub computes the shades relatively to your own activity, not from fixed
counts. Keeping the 1:2:3:4 ratio and using every level in a period gives the
expected shades. Your real contributions are **ignored** by the plan and add up
on top of it: a higher `--scale` makes them less visible.

## Patterns

`python3 -m cheatmap --list-patterns` lists everything with defaults.
Options are passed with `-o key=value`.

| Pattern | Description | Main options |
|---|---|---|
| `gradient-h` | horizontal fade | `direction=right\|left`, `cycles`, `mirror`, `min`, `max` |
| `gradient-v` | vertical fade | `direction=down\|up`, `cycles`, `mirror`, `min`, `max` |
| `gradient-diag` | diagonal fade | `direction=down-right\|down-left\|up-right\|up-left`, `cycles`, `mirror`, `min`, `max` |
| `weekly` | one level per weekday | `levels=1,2,3,4,4,4,0` (Monday first) |
| `solid` | same level everywhere | `level` |
| `checker` | checkerboard | `size`, `fg`, `bg` |
| `stripes` | stripes | `orientation=vertical\|horizontal\|diagonal\|anti-diagonal`, `width`, `gap`, `fg`, `bg` |
| `diamonds` | row of diamonds | `gap`, `invert` |
| `wave` | sine wave | `period`, `amplitude` |
| `text` | 7-pixel font (A–Z, 0–9, `! ? . , : ' - + / < > = # ♥`) | `text`, `fg`, `bg`, `spacing`, `align` |
| `image` | pixel art from a file | `file`, `tile`, `gap`, `fit`, `invert`, `align` |
| `sprite` | built-in pixel art: `clawd`, `invader`, `ghost`, `heart`, and the 2020 scenes below | `name`, `tile`, `gap`, `align` |

`direction` is the side that gets darker. `cycles` repeats the gradient,
`mirror=true` makes it go light → dark → light.

A year holds about 8 characters of text, a half year about 4.

**Pixel art**: a `.txt` file of up to 7 lines, with digits `0`–`4` or density
characters (space = empty, `.` light, `:` medium, `+` dark, `#` darkest), see
[examples/invader.txt](examples/invader.txt). Any other image format (PNG, JPEG…)
needs Pillow and is shrunk to 7 pixels high, dark pixels = dark cells: simple,
high-contrast images work best.

## 2020 lockdown special

Many people could not work in 2020. The menu has a dedicated entry with four
predefined scenes for that year (also usable as `sprite` names):

| Scene | Content |
|---|---|
| `covid-mask` | Clawd wearing a mask, a virus and COVID |
| `covid-sleep` | Clawd sleeping through it: z Z z, COVID in the corner |
| `covid-2020` | two masked Clawds around 2020 |
| `stay-home` | STAY HOME |

```
2020  after  (1044 commits, existing activity ignored)
    Jan     Feb       Mar     Apr     May       Jun     Jul     Aug       Sep     Oct       Nov     Dec
      · · · · · · · · · · · · · · · · ▓ ▓ ▓ ▓ ▓ · · ▒ ▒ ▒ · · · · · · · · ▓ ▓ ▓ · ▓ ▓ ▓ · ▓ · ▓ · ▓ · ▓ ▓ · ·
Mon   · █ █ █ █ █ █ █ · · · · · · · · · · · · ▓ · · · · ▒ · · · · · · · · ▓ · · · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ ·
      · █ ▒ █ █ █ ▒ █ · · · ▒ ▒ ▒ · · · · · ▓ · · · · ▒ · · · · · · · · · ▓ · · · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ ·
Wed · █ █ █ █ █ █ █ █ █ · · · · ▒ · · · · ▓ · · · · ▒ · · · · · · · · · · ▓ · · · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ · ▓ ·
    · · █ █ █ █ █ █ █ · · · · ▒ · · · · ▓ · · · · · ▒ ▒ ▒ · · · · · · · · ▓ ▓ ▓ · ▓ ▓ ▓ · · ▓ · · ▓ · ▓ ▓ · ·
Fri · · █ · █ · █ · █ · · · ▒ · · · · ▓ · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·
    · · · · · · · · · · · · ▒ ▒ ▒ · · ▓ ▓ ▓ ▓ ▓ · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·
```

```sh
python3 -m cheatmap -p 2020 -P sprite -o name=covid-sleep --dry-run
```

The scenes are sized for a full year (51 of its 53 weeks). The creation date
of your account still applies: before it, nothing shows.

## Days without commits

`--skip` empties days whatever the pattern says: `mon` … `sun`, `weekdays`,
`weekends`, comma-separated or repeated (`--skip mon,wed --skip weekends`).

## YAML plans

Several patterns in one run, one per segment. Generate a file from the CLI
with `--save-config`, edit it, run it with `--config`:

```sh
python3 -m cheatmap -p 2025 -P text -o "text=HI THERE" --save-config plan.yaml --dry-run
python3 -m cheatmap --config plan.yaml --dry-run
```

```yaml
scale: 3
message: "Update activity"
segments:
  - periods: ["2024"]
    pattern: gradient-diag
    options:
      direction: "up-right"
      cycles: 4
      mirror: true
  - periods: ["2025"]
    pattern: text
    options:
      text: "HI THERE"
  - periods: ["2026-H1"]
    pattern: weekly
    options:
      levels: [1, 2, 3, 4, 4, 0, 0]
    skip: ["weekends"]
```

Image paths are relative to the YAML file. See [examples/](examples/).

## Being gentle with GitHub

- Commits are built locally; GitHub only sees one `git ls-remote`, one `git fetch`
  when a drawing is already there, and the pushes.
- History is pushed oldest first in batches of `--batch-size` commits (default 1000),
  with `--delay` seconds between pushes (default 2s). About 15 seconds per year of drawing.
- A failed push is retried up to 3 times with a doubling delay (max 60s), and the
  slower pace is kept for the rest of the run. Authentication and rejection errors stop immediately.
- `--compare` reads your public profile page (one request per year, 1.5s apart), no API.
- The account creation date costs one unauthenticated API call, cached for the run.
- Hard limit of 100,000 commits per run.

## Errors

Git errors are translated into plain hints, the raw git message stays below:

| Case | Hint |
|---|---|
| Repository not found / no access | create it on GitHub first, check the URL |
| SSH key refused | check `ssh -T git@github.com` |
| HTTPS authentication | use the SSH URL or `gh auth login` |
| Network | check your connection |
| Push rejected | the remote changed during the run: run it again |

## Adding or redrawing periods (incremental)

Come back any time: the drawing already on the remote is **kept**. GitHub counts
a commit on its date, whatever its place in the history, so:

| You push… | What happens | Force-push |
|---|---|---|
| a period **not drawn yet** (2023 on the remote, now 2021) | the new commits are appended on top, 2023 untouched | no |
| a period **already drawn** (2023 again) | the history is rebuilt: the days of 2023 are replaced, every other day kept as is; you are asked to confirm (`--yes` skips it) | yes |
| with `--force` | the whole drawing is replaced by the new plan (confirmation) | yes |

The existing drawing is read with one `git fetch`. If the remote holds commits
that the tool did not create (a README…), it refuses to rebuild: use an empty
repository, or `--force`. Other branches on the remote are never touched.

The local output (`out/<repo>`, or `--workdir`) is rebuilt on each run; the tool
refuses to delete a directory it did not create.

## Making it show up

- The commit email must be a verified email of your GitHub account. The
  default is `git config user.email`; the `<id>+<user>@users.noreply.github.com`
  address works. Override it with `--email`.
- Commits count on the default branch only (`--branch`, default `main`).
- For a private output repository, enable *Private contributions* in your profile settings.
- GitHub can take a few minutes to refresh the graph.

## Source map

<!-- readme:begin sitemap -->
```text
cheatmap/        — the Python package: patterns, periods, plan, rendering, git operations, interactive menu, CLI
tests/           — unit tests (python3 -m unittest discover -s tests)
examples/        — pixel-art text file and YAML plans to start from
docs/            — README banner and social preview (docs/assets/), diagrams (docs/diagrams/), with their sources
.github/         — CI, Dependabot, funding
pyproject.toml   — package metadata, Python 3.9+, the cheatmap command
CONTRIBUTING.md  — how to contribute (permission to fork, checks, PR)
SECURITY.md      — private vulnerability reporting
LICENSE          — PolyForm Strict 1.0.0
README.md        — this page
```
<!-- readme:end sitemap -->

## Development

```sh
python3 -m unittest discover -s tests
pre-commit install      # ruff, YAML/TOML checks and unit tests on each commit
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Contributing

Contributions are welcome: bug reports, ideas, new patterns or sprites, fixes. Forking to prepare an issue or a pull
request is explicitly allowed by the licence; the rules are in [CONTRIBUTING.md](CONTRIBUTING.md). Report a
vulnerability privately: [SECURITY.md](SECURITY.md).

## License

[PolyForm Strict 1.0.0](LICENSE): source-available, **not** open source.

- You may **use** the tool for any noncommercial purpose, e.g. drawing on your own graph.
- You may **not** copy, redistribute, reuse the code elsewhere, modify it
  outside of contributions, use it commercially, or build a competing product.
- **Contributions are welcome**: forking and changing the code to submit an
  issue or a pull request is explicitly allowed, see [CONTRIBUTING.md](CONTRIBUTING.md).

Versions published before this license change were released under MIT.

## Support

If this made your graph smile, you can buy me a coffee:

<p align="center">
  <a href="https://buymeacoffee.com/francoisgn"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy%20me%20a%20coffee-%E2%98%95-FFDD00?logo=buymeacoffee&amp;logoColor=black"></a>
</p>

Before opening an issue about a pattern, try the same plan with `--dry-run` and include the command you ran, your Python version, and your operating system. Please remove any tokens or private repository names from the output first.

