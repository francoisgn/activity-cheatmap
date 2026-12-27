# Troubleshooting

This guide covers common problems when using activity-cheatmap to draw pixel art, gradients, and text on a GitHub contribution graph with backdated commits.

## The command does not start

Confirm that Python is installed and that you are running the command from the repository root or from an environment where the package is installed. Check `pyproject.toml` for the supported Python version and entry points. If an interactive menu does not appear, run it in a real terminal rather than a non-interactive shell.

## The preview looks wrong

Compare the before and after preview carefully before pushing. Check the selected date range, the starting weekday, and whether existing contributions already occupy cells you plan to use. Reduce the design to a small pattern and preview again to separate layout problems from rendering problems.

## Commits do not appear on the contribution graph

Confirm that the commits were pushed to the intended repository and branch, and that the commit author email is associated with your GitHub account. Check that the commit dates fall inside the graph period you are viewing. GitHub can take time to update contribution data after a push.

## Pushing is slow or stops partway

Incremental and throttled pushes are intended to avoid overwhelming GitHub. Check your network connection, confirm that your Git credentials still work, and rerun only after checking which commits already reached the remote. Avoid creating duplicate commit ranges by inspecting the repository history first.

## Git rejects the push

Confirm that you have write access to the target repository and that the branch has not diverged. Pull or inspect the remote branch before retrying. Do not force push unless you understand exactly which history will be replaced.

## Tests fail locally

Install the project in a clean environment, confirm your Python version, and run the failing test on its own. Check `CONTRIBUTING.md` for the expected checks. If the failure also happens on an unchanged checkout, report the command and full output.

## Reporting a problem

Search existing issues before opening a new one. Include your operating system, Python version, the exact command, the design or date range you selected, the preview result, the error output, and the result you expected. Remove tokens and private repository details before sharing logs.
