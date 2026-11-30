# Project

- This project is a native BPL port of [blackscholes](https://github.com/carlolepelaars/blackscholes). We reproduce the Black-Scholes-Merton model, Black-76 model, cash-or-nothing binary options, and all option structures (plus `base` internals) in this repo.
- Keep the code as simple as possible using native BPL (`%%bpl` magic cells exported to `.bpl` modules via `nbdev-export`).
- Do not add extra functionality beyond `blackscholes`.
- Run `nbdev-prepare` before pushing anything.

# BPL conventions

- Write native BPL in `%%bpl` cells (with `#| export_bpl` for exported cells).
- Use `•load "./..."` relative paths between modules and private `_` names for module internals.
- Follow BasedPL style: readable spaces for top-level structure, tacit compositions where clear, and `•signal` / `::` for errors.
- BPL identifiers require `_` before digits, so `Black76Base`, `Black76Call`, and `Black76Put` are named `Black_76Base`, `Black_76Call`, and `Black_76Put`. Record keys (`K1`, `K2`, `_d1`, `_d2`, `call1`, `put1`, etc.) keep their exact names.
