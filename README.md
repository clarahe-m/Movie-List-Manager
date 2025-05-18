# Movie List Manager

A small, solo-friendly CLI to track movies you want to watch and those you've watched. Stores data in a simple JSON file under `data/movies.json`.

Goals for v0:
- Add/remove movies (title, year, tags, notes)
- Mark watched / rate after watching
- List and search

Roadmap (rough):
- Import/export (CSV/JSON)
- Fuzzy search and tag filters
- Simple TUI mode
- Sync via git repo (manual)

This is a learning/solo project; no runtime guarantees.

## Quick usage
- `mlm add "Inception" --year 2010 --tag scifi --note "Nolan rewatch"`
- `mlm list --pending`
- `mlm watch "Inception" --rating 9`
- `mlm search nolan --tag scifi`

## Dev notes
- Python 3.10+
- No external deps for core; stdlib only
- Tests use `unittest`

Run locally:
- `python -m mlm.cli -h`
- or `scripts/mlm -h`

Directory layout:
- `mlm/` core code
- `scripts/` helper scripts
- `tests/` unit tests (lightweight)
- `data/` local JSON store (gitignored)

## Disclaimer
Personal project for experimentation. Not optimized; expect changes.
