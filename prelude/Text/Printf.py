#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b480192

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Text/Printf.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Printf: Haskell-style printf.

printf(fmt, *args) is an IO action (as in Haskell's printf :: String ->
... -> IO ()), and printfString(fmt, *args) returns the formatted String
(Haskell's printf :: String -> ... -> String). Formats follow Haskell's
printf: %d %i %u %c %s %v %x %X %o %b %e %E %f %F %g %G %%, with the flags
- + space 0 #, and widths and precisions (which may be *).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
_coconut_other_header = None
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
    #  use the header that was already loaded for this package if there is one, since running it again would give
    #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
    _coconut_other_header = _coconut_cached__coconut__
    if _coconut_other_header is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
    _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
    _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
    if _coconut_loaded_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
    else:
        _coconut_sys.modules.pop('__coconut__', None)
        _coconut_sys.path.insert(0, _coconut_file_dir)
        _coconut_pop_path = True
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
            _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
            import __coconut__ as _coconut__coconut__
            _coconut__coconut__.__name__ = _coconut_full_module_name
            for _coconut_v in vars(_coconut__coconut__).values():
                if getattr(_coconut_v, "__module__", None) == '__coconut__':
                    try:
                        _coconut_v.__module__ = _coconut_full_module_name
                    except AttributeError:
                        _coconut_v_type = type(_coconut_v)
                        if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                            _coconut_v_type.__module__ = _coconut_full_module_name
            _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
try:
    __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
except NameError:
    pass
else:
    if __file__ and '__coconut_cache__' in __file__:
        _coconut_file_comps = []
        while __file__:
            __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
            if not _coconut_file_comp:
                _coconut_file_comps.append(__file__)
                break
            if _coconut_file_comp != '__coconut_cache__':
                _coconut_file_comps.append(_coconut_file_comp)
        __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
import re as _re  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)

from prelude.base.types import ErrorCall  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.show import show  #17 (line in Coconut source)
from prelude.Numeric import showEFloat  #18 (line in Coconut source)
from prelude.Numeric import showFFloat  #18 (line in Coconut source)
from prelude.Numeric import showGFloat  #18 (line in Coconut source)
from prelude.Numeric import showFFloatAlt  #18 (line in Coconut source)
from prelude.Numeric import showGFloatAlt  #18 (line in Coconut source)
from prelude.Numeric import showIntAtBase  #18 (line in Coconut source)
from prelude.Data.Char import intToDigit  #19 (line in Coconut source)


_spec_re = _re.compile(r"%([-+ 0#]*)(\*|\d+)?(?:\.(\*|\d*))?([a-zA-Z%])")  #22 (line in Coconut source)


def _int_body(conv: str, alt: bool, n: int, prec: _coconut.typing.Optional[int]) -> (_coconut.typing.Tuple[str, str]):  #25 (line in Coconut source)
    """The (prefix, digits) of an integer conversion, without the sign."""  #26 (line in Coconut source)
    base, prefix = {"d": (10, ""), "i": (10, ""), "u": (10, ""), "x": (16, "0x"), "X": (16, "0X"), "o": (8, "0"), "b": (2, "0b")}[conv]  #27 (line in Coconut source)
    digits = showIntAtBase(base, intToDigit, abs(n))("")  #31 (line in Coconut source)
    digits_cased = digits.upper() if conv == "X" else digits  #32 (line in Coconut source)
    padded = digits_cased.rjust(prec, "0") if prec is not None else digits_cased  #33 (line in Coconut source)
    return (prefix if alt and n != 0 else "", padded)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_body)  #25 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _float_body(conv: str, alt: bool, x: float, prec: _coconut.typing.Optional[int]) -> str:  #37 (line in Coconut source)
    decs = nothing if prec is None else Just(prec)  #38 (line in Coconut source)
    shower = {"e": showEFloat, "f": showFFloatAlt if alt else showFFloat, "g": showGFloatAlt if alt else showGFloat}[conv.lower()]  #39 (line in Coconut source)
    body = shower(decs, abs(x))("")  #42 (line in Coconut source)
    if conv.isupper():  #43 (line in Coconut source)
        return _coconut_tail_call(body.upper)  #43 (line in Coconut source)
    return body  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_body)  #37 (line in Coconut source)


def _pad(sign: str, prefix: str, body: str, width: _coconut.typing.Optional[int], left: bool, zero: bool) -> str:  #46 (line in Coconut source)
    content_len = len(sign) + len(prefix) + len(body)  #47 (line in Coconut source)
    if width is None or content_len >= width:  #48 (line in Coconut source)
        return sign + prefix + body  #49 (line in Coconut source)
    fill = width - content_len  #50 (line in Coconut source)
    if left:  #51 (line in Coconut source)
        return sign + prefix + body + " " * fill  #52 (line in Coconut source)
    if zero:  #53 (line in Coconut source)
        return sign + prefix + "0" * fill + body  #54 (line in Coconut source)
    return " " * fill + sign + prefix + body  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pad)  #46 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #58 (line in Coconut source)
    left = "-" in flags  #59 (line in Coconut source)
    zero = "0" in flags  #60 (line in Coconut source)
    alt = "#" in flags  #61 (line in Coconut source)
    plus_sign = "+" if "+" in flags else " " if " " in flags else ""  #62 (line in Coconut source)
    real_conv = (conv if conv != "v" else "c" if (isinstance)(arg, str) and len(arg) == 1 else "s" if (isinstance)(arg, str) else "d" if (isinstance)(arg, int) else "g")  #63 (line in Coconut source)
    if real_conv == "c":  #70 (line in Coconut source)
        return _coconut_tail_call(_pad, "", "", str(arg), width, left, False)  #71 (line in Coconut source)
    if real_conv == "s":  #72 (line in Coconut source)
        s = arg if (isinstance)(arg, str) else show(arg)  #73 (line in Coconut source)
        return _coconut_tail_call(_pad, "", "", s[:prec] if prec is not None else s, width, left, False)  #74 (line in Coconut source)
    if real_conv in "diuxXob":  #75 (line in Coconut source)
        if not (isinstance)(arg, int):  #76 (line in Coconut source)
            raise ErrorCall("printf: bad formatting char " + repr(conv))  #77 (line in Coconut source)
        prefix, digits = _int_body(real_conv, alt, arg, prec)  #78 (line in Coconut source)
        sign = "-" if arg < 0 else plus_sign if real_conv in "di" else ""  #79 (line in Coconut source)
        return _coconut_tail_call(_pad, sign, prefix, digits, width, left, zero and prec is None)  #80 (line in Coconut source)
    if real_conv in "eEfFgG":  #81 (line in Coconut source)
        if not (isinstance)(arg, (int, float)):  #82 (line in Coconut source)
            raise ErrorCall("printf: bad formatting char " + repr(conv))  #83 (line in Coconut source)
        x = float(arg)  #84 (line in Coconut source)
        float_sign = "-" if x < 0 or str(x).startswith("-") else plus_sign  #85 (line in Coconut source)
        return _coconut_tail_call(_pad, float_sign, "", _float_body(real_conv, alt, x, prec), width, left, zero and x == x)  #86 (line in Coconut source)
    raise ErrorCall("printf: bad formatting char " + repr(conv))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_one)  #58 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _format_spec(groups: T.Tuple[str, ...], next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #90 (line in Coconut source)
    flags, width_s, prec_s, conv = groups  #91 (line in Coconut source)
    if conv == "%":  #92 (line in Coconut source)
        return "%"  #93 (line in Coconut source)
    width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #94 (line in Coconut source)
    prec_arg = next_arg() if prec_s == "*" else (int(prec_s) if prec_s else (0 if prec_s == "" else None))  #95 (line in Coconut source)
    neg_width = width_arg is not None and width_arg < 0  #96 (line in Coconut source)
    return _coconut_tail_call(_format_one, flags + ("-" if neg_width else ""), abs(width_arg) if width_arg is not None else None, prec_arg, conv, next_arg())  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_spec)  #90 (line in Coconut source)


_missing = object()  #106 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #109 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #114 (line in Coconut source)
    arg_iter = iter(args)  #115 (line in Coconut source)

    def next_arg() -> T.Any:  #117 (line in Coconut source)
        arg = next(arg_iter, _missing)  #118 (line in Coconut source)
        if arg is _missing:  #119 (line in Coconut source)
            raise ErrorCall("printf: argument list ended prematurely")  #120 (line in Coconut source)
        return arg  #121 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, {"T": lambda: T})  #117 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #123 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #124 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #125 (line in Coconut source)
    tail = fmt[starts[-1]:]  #126 (line in Coconut source)
    if "%" in tail:  #127 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #128 (line in Coconut source)
    formatted = [_format_spec(m.groups(), next_arg) for m in matches]  #129 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #130 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #131 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #109 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO:  #135 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #139 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _sys.stdout.write(printfString(fmt, *args)) and ())  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO:  #143 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #146 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: handle.write(printfString(fmt, *args)) and ())  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #143 (line in Coconut source)


__all__ = ["printf", "printfString", "hPrintf"]  #150 (line in Coconut source)
