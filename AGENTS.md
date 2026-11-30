# Project

- This project is a native BPL port of [blackscholes](https://github.com/carlolepelaars/blackscholes). We only reproduce `BlackScholesCall` and `BlackScholesPut` (plus `base` internals) in this repo.
- Keep the code as simple as possible using native BPL (`%%bpl` magic cells exported to `.bpl` modules via `nbdev-export`).
- Do not add extra functionality beyond `BlackScholesCall` and `BlackScholesPut`.
- Run `nbdev-prepare` before pushing anything.

# BPL conventions

- Write native BPL in `%%bpl` cells (with `#| export_bpl` for exported cells).
- Use `•load "./..."` relative paths between modules and private `_` names for module internals.
- Follow BasedPL style: readable spaces for top-level structure, tacit compositions and record scopes `ω.(...)` where clear, and `•signal` / `::` for errors.
