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


def register_magic(shell=None):
    "Register `%bpl` and `%%bpl` magics with IPython or `execnb.minipy`."
    if shell is None:
        import builtins
        get_ip = getattr(builtins, "get_ipython", None)
        if get_ip is not None: shell = get_ip()
    if shell is None: return
    try:
        from basedpl.notebooks import create_magic
        return create_magic(shell)
    except Exception:
        import sys
        ip_stub = sys.modules.pop("IPython", None)
        try: from basedpl import bpl
        finally:
            if ip_stub is not None: sys.modules["IPython"] = ip_stub
        def _bpl(line, cell=None):
            code = line if cell is None else cell.rstrip()
            show = not (cell is not None and code.endswith(";"))
            if not show: code = code[:-1]
            res = bpl._eval(code, {}, None, echo=cell is not None)
            if cell is None: return res.value
        shell.register_magic_function(_bpl, "line_cell", "bpl")


def load():
    "Load `blackscholes_bpl` into the `basedpl.bpl` workspace via `•load`."
    from basedpl import bpl
    names = " ".join(f"{n}:" for n in _PUBLIC_NAMES)
    return bpl(f'[{names}] ← •load "{PATH}"')


def load_ipython_extension(ipython=None):
    "Register `%%bpl` magics and load `blackscholes_bpl` into `basedpl.bpl`."
    if ipython is not None: register_magic(ipython)
    load()
