# Frequently Asked Questions

## What does activity-cheatmap do?

It draws pixel art, gradients and text on a GitHub contribution graph by creating backdated commits in a repository you control. It provides an interactive CLI menu and a live terminal preview.

## What do I need to run it?

The project is pure Python with no dependencies. Check pyproject.toml and the README for the supported Python version and the current install and run commands.

## Will it change my existing repositories?

Use a dedicated repository for generated commits unless the README says otherwise. Review the preview carefully before pushing, and check which remote and branch the tool will update.

## Why might the graph look different after pushing?

GitHub may take time to refresh contribution data. Also check that the commit author email matches an email associated with your GitHub account and that the commits are on the default branch of the target repository.

## Where are examples and tests?

Look in the examples folder for sample patterns and in the tests folder for automated checks. The cheatmap package contains the main implementation.

## How do I report a problem?

Search existing GitHub issues first. If you open a new issue, include your Python version, operating system, the command you ran, the full error message and a small example that reproduces the problem. Remove tokens and private repository details before posting.
