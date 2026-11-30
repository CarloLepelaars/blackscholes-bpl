"""Black-Scholes-Merton, Black-76, binary options, and option structures in native BasedPL (BPL)."""

from pathlib import Path

__version__ = "0.1.0"
PATH = (Path(__file__).resolve().parent / "blackscholes_bpl.bpl").as_posix()

_PUBLIC_NAMES = (
    "BlackScholesCall",
    "Black_76Call",
    "BinaryCall",
    "BlackScholesPut",
    "Black_76Put",
    "BinaryPut",
    "BlackScholesStraddleLong",
    "BlackScholesStraddleShort",
    "BlackScholesStrangleLong",
    "BlackScholesStrangleShort",
    "BlackScholesButterflyLong",
    "BlackScholesButterflyShort",
    "BlackScholesIronCondorLong",
    "BlackScholesIronCondorShort",
    "BlackScholesBullSpread",
    "BlackScholesBearSpread",
    "BlackScholesCalendarCallSpread",
    "BlackScholesCalendarPutSpread",
    "BlackScholesIronButterflyLong",
    "BlackScholesIronButterflyShort",
)


def load():
    "Load `blackscholes_bpl` into the `basedpl.bpl` workspace via `•load`."
    from basedpl import bpl
    names = " ".join(f"{n}:" for n in _PUBLIC_NAMES)
    return bpl(f'[{names}] ← •load "{PATH}"')


def load_ipython_extension(ipython=None):
    "Register `%%bpl` magics and load `blackscholes_bpl` into `basedpl.bpl`."
    if ipython is not None:
        from basedpl.notebooks import create_magic
        create_magic(ipython)
    load()
