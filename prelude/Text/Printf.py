#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4f9addb

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import ErrorCall  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import stdout  #16 (line in Coconut source)
from prelude.base.io import _write  #16 (line in Coconut source)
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
        return _coconut_tail_call_of(body.upper)()  #43 (line in Coconut source)
    return body  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_body)  #37 (line in Coconut source)


def _pad(sign: str, prefix: str, body: str, width: _coconut.typing.Optional[int], left: bool, zero: bool) -> str:  #46 (line in Coconut source)
    """Pad to width: with spaces on the right if left, with zeros after the sign and prefix if zero, and with spaces on the left otherwise."""  #47 (line in Coconut source)
    _coconut_where_fill_0 = max(0, (width or 0) - len(sign + prefix + body))  #53 (line in Coconut source)


    return (sign + prefix + body + " " * _coconut_where_fill_0 if left else sign + prefix + "0" * _coconut_where_fill_0 + body if zero else " " * _coconut_where_fill_0 + sign + prefix + body)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pad)  #46 (line in Coconut source)


def _sign_flag(flags: str) -> str:  #56 (line in Coconut source)
    """The sign to show for a non-negative number: "+" for the + flag, " " for the space flag."""  #57 (line in Coconut source)
    return "+" if "+" in flags else " " if " " in flags else ""  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign_flag)  #56 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def _default_conv(arg: T.Any) -> str:  #61 (line in Coconut source)
        """The conversion that %v uses for arg."""  #61 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'str'})  #61 (line in Coconut source)
    def _default_conv(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """The conversion that %v uses for arg."""  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #61 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #61 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #61 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                arg = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #64 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #64 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_0  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #64 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #64 (line in Coconut source)
            if _coconut_match_check_0 and not (len(arg) == 1):  #64 (line in Coconut source)
                _coconut_match_check_0 = False  #64 (line in Coconut source)

            if _coconut_match_check_0:  #64 (line in Coconut source)

                    if TYPE_CHECKING:  #64 (line in Coconut source)
                        assert len(arg) == 1  #64 (line in Coconut source)
                    return "c"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                arg = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #65 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #65 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_1  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #65 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    return "s"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                arg = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #66 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, int):  #66 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_2  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #66 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    return "d"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)

            if _coconut_match_check_0:  #67 (line in Coconut source)

                    return "g"  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_conv:', _coconut_match_args)  #61 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[int]) -> Maybe[int]:  #70 (line in Coconut source)
    if x is None:  #70 (line in Coconut source)
        return nothing  #70 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #70 (line in Coconut source)


class FieldFormat(_coconut.typing.NamedTuple("FieldFormat", [("fmtWidth", 'Maybe[int]'), ("fmtPrecision", 'Maybe[int]'), ("fmtFlags", 'str'), ("fmtChar", 'str')])):  #73 (line in Coconut source)
    """
    data FieldFormat
    -- what a format specifier asks for: a width, a precision, any of the
    --  flags -+ 0#, and the formatting character
    """  #83 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        fmtWidth: Maybe[int]  #73 (line in Coconut source)
        fmtPrecision: Maybe[int]  #73 (line in Coconut source)
        fmtFlags: str  #73 (line in Coconut source)
        fmtChar: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmtWidth, fmtPrecision, fmtFlags, fmtChar,) = _coconut.data_field_getters(4)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls, fmtWidth: Maybe[int]=nothing, fmtPrecision: Maybe[int]=nothing, fmtFlags: str="", fmtChar: str="v"):  #73 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fmtWidth, fmtPrecision, fmtFlags, fmtChar))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #73 (line in Coconut source)
        _field_defaults = {"fmtWidth": __new__.__defaults__[0], "fmtPrecision": __new__.__defaults__[1], "fmtFlags": __new__.__defaults__[2], "fmtChar": __new__.__defaults__[3]}  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar'))  #73 (line in Coconut source)

class PrintfArg(T.Protocol):  #86 (line in Coconut source)
    """
    class PrintfArg a where
        formatArg :: a -> FieldFormatter
    -- how printf formats a type: __formatArg__ gets the FieldFormat and
    --  returns the string (usually by passing it on to formatArg with
    --  something printf can format already)
    """  #93 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat, /) -> str:  #94 (line in Coconut source)
        ...  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 flags, width, prec, conv, arg', {"flags": 'str', "width": '_coconut.typing.Optional[int]', "prec": '_coconut.typing.Optional[int]', "conv": 'str', "arg": 'T.Any', "return": 'str'})  #98 (line in Coconut source)
    def _format_one(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #97 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #97 (line in Coconut source)
        while True:  #97 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #97 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #97 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
            if not _coconut_match_check_1:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    flags = _coconut_sentinel  #99 (line in Coconut source)
                    width = _coconut_sentinel  #99 (line in Coconut source)
                    prec = _coconut_sentinel  #99 (line in Coconut source)
                    conv = _coconut_sentinel  #99 (line in Coconut source)
                    arg = _coconut_sentinel  #99 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #99 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #99 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #99 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #99 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_3  #99 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_4  #99 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_5  #99 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_6  #99 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #99 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #99 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #99 (line in Coconut source)
                        width = _coconut_match_set_name_width  #99 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #99 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #99 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #99 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #99 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #99 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #99 (line in Coconut source)
                if _coconut_match_check_1 and not ((defines)(arg, "__formatArg__")):  #99 (line in Coconut source)
                    _coconut_match_check_1 = False  #99 (line in Coconut source)

                if _coconut_match_check_1:  #99 (line in Coconut source)

                        if TYPE_CHECKING:  #99 (line in Coconut source)
                            assert (defines)(arg, "__formatArg__")  #99 (line in Coconut source)
                        return _coconut_tail_call_of(method(arg, "__formatArg__"))(FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #100 (line in Coconut source)

            if not _coconut_match_check_1:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    flags = _coconut_sentinel  #101 (line in Coconut source)
                    width = _coconut_sentinel  #101 (line in Coconut source)
                    prec = _coconut_sentinel  #101 (line in Coconut source)
                    arg = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #101 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #101 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #101 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #101 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_8  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #101 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #101 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #101 (line in Coconut source)
                        width = _coconut_match_set_name_width  #101 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #101 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #101 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #101 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #101 (line in Coconut source)

                if _coconut_match_check_1:  #101 (line in Coconut source)

                        try:  #101 (line in Coconut source)
                            _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #101 (line in Coconut source)
                        except _coconut.NameError:  #101 (line in Coconut source)
                            _coconut_tre_check_0 = False  #101 (line in Coconut source)
                        if _coconut_tre_check_0:  #101 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(flags, width, prec, _default_conv(arg), arg)  #101 (line in Coconut source)
                            continue  #101 (line in Coconut source)
                        else:  #101 (line in Coconut source)
                            return _coconut_tail_call_of(_format_one)(flags, width, prec, _default_conv(arg), arg)  #101 (line in Coconut source)


            if not _coconut_match_check_1:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                    flags = _coconut_sentinel  #102 (line in Coconut source)
                    width = _coconut_sentinel  #102 (line in Coconut source)
                    arg = _coconut_sentinel  #102 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #102 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #102 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #102 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #102 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #102 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #102 (line in Coconut source)
                        width = _coconut_match_set_name_width  #102 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #102 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #102 (line in Coconut source)

                if _coconut_match_check_1:  #102 (line in Coconut source)

                        return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    flags = _coconut_sentinel  #103 (line in Coconut source)
                    width = _coconut_sentinel  #103 (line in Coconut source)
                    prec = _coconut_sentinel  #103 (line in Coconut source)
                    arg = _coconut_sentinel  #103 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #103 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #103 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #103 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #103 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #103 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #103 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #103 (line in Coconut source)
                        width = _coconut_match_set_name_width  #103 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #103 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #103 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #103 (line in Coconut source)

                if _coconut_match_check_1:  #103 (line in Coconut source)

                        text = arg if (isinstance)(arg, str) else show(arg)  #104 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)("", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #105 (line in Coconut source)

            if not _coconut_match_check_1:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    flags = _coconut_sentinel  #106 (line in Coconut source)
                    width = _coconut_sentinel  #106 (line in Coconut source)
                    prec = _coconut_sentinel  #106 (line in Coconut source)
                    conv = _coconut_sentinel  #106 (line in Coconut source)
                    arg = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #106 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #106 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #106 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #106 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, int):  #106 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_11  #106 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_12  #106 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_13  #106 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_14  #106 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #106 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #106 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #106 (line in Coconut source)
                        width = _coconut_match_set_name_width  #106 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #106 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #106 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #106 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #106 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #106 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #106 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "diuxXob"):  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #106 (line in Coconut source)

                if _coconut_match_check_1:  #106 (line in Coconut source)

                        if TYPE_CHECKING:  #106 (line in Coconut source)
                            assert conv in "diuxXob"  #106 (line in Coconut source)
                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #107 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #108 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #109 (line in Coconut source)

            if not _coconut_match_check_1:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    flags = _coconut_sentinel  #110 (line in Coconut source)
                    width = _coconut_sentinel  #110 (line in Coconut source)
                    prec = _coconut_sentinel  #110 (line in Coconut source)
                    conv = _coconut_sentinel  #110 (line in Coconut source)
                    arg = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #110 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #110 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #110 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #110 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #110 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_20, (int, float)):  #110 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_16  #110 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_17  #110 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_18  #110 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_19  #110 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_20  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
                if _coconut_match_check_1:  #110 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #110 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #110 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #110 (line in Coconut source)
                        width = _coconut_match_set_name_width  #110 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #110 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #110 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #110 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #110 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #110 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #110 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "eEfFgG"):  #110 (line in Coconut source)
                    _coconut_match_check_1 = False  #110 (line in Coconut source)

                if _coconut_match_check_1:  #110 (line in Coconut source)

                        if TYPE_CHECKING:  #110 (line in Coconut source)
                            assert conv in "eEfFgG"  #110 (line in Coconut source)
                        x = float(arg)  #111 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #112 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(float_sign, "", _float_body(conv, "#" in flags, x, prec), width, "-" in flags, "0" in flags and x == x)  #113 (line in Coconut source)

            if not _coconut_match_check_1:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                    conv = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_1 = True  #114 (line in Coconut source)
                if _coconut_match_check_1:  #114 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #114 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #114 (line in Coconut source)

                if _coconut_match_check_1:  #114 (line in Coconut source)

                        raise ErrorCall("printf: bad formatting char " + repr(conv))  #115 (line in Coconut source)


#: the flags, width, precision, and conversion of a format specifier

            if _coconut_match_check_1 is False:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one:', _coconut_match_args)  #97 (line in Coconut source)
            return None  #97 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #97 (line in Coconut source)



if TYPE_CHECKING:  #119 (line in Coconut source)
    _Spec: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])'  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #119 (line in Coconut source)



if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> None:  #122 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #122 (line in Coconut source)
            pass  #122 (line in Coconut source)
        else:  #122 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(spec, spec if not _coconut.isinstance(spec, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #122 (line in Coconut source)

else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('1 spec, next_arg', {"spec": '_Spec', "next_arg": '_coconut.typing.Callable[[], T.Any]', "return": 'str'})  #123 (line in Coconut source)
    def _format_spec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #122 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #122 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                _coconut_match_temp_21 = False  #124 (line in Coconut source)
                if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 4) and (_coconut_match_temp_22[3] == "%"):  #124 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_2 = True  #124 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_21):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

            if _coconut_match_check_2:  #124 (line in Coconut source)

                    return "%"  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
                _coconut_match_temp_23 = False  #125 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_width_s = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_prec_s = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_next_arg = _coconut_sentinel  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                    flags = _coconut_sentinel  #125 (line in Coconut source)
                    width_s = _coconut_sentinel  #125 (line in Coconut source)
                    prec_s = _coconut_sentinel  #125 (line in Coconut source)
                    conv = _coconut_sentinel  #125 (line in Coconut source)
                    next_arg = _coconut_sentinel  #125 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #125 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #125 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 4):  #125 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #125 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_24[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_width_s = _coconut_match_temp_24[1]  #125 (line in Coconut source)
                        _coconut_match_set_name_prec_s = _coconut_match_temp_24[2]  #125 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_24[3]  #125 (line in Coconut source)
                        _coconut_match_set_name_next_arg = _coconut_match_temp_25  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_2 = True  #125 (line in Coconut source)
                if _coconut_match_check_2:  #125 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #125 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #125 (line in Coconut source)
                    if _coconut_match_set_name_width_s is not _coconut_sentinel:  #125 (line in Coconut source)
                        width_s = _coconut_match_set_name_width_s  #125 (line in Coconut source)
                    if _coconut_match_set_name_prec_s is not _coconut_sentinel:  #125 (line in Coconut source)
                        prec_s = _coconut_match_set_name_prec_s  #125 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #125 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #125 (line in Coconut source)
                    if _coconut_match_set_name_next_arg is not _coconut_sentinel:  #125 (line in Coconut source)
                        next_arg = _coconut_match_set_name_next_arg  #125 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_23):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

            if _coconut_match_check_2:  #125 (line in Coconut source)

                    width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #126 (line in Coconut source)
                    prec_arg = next_arg() if prec_s == "*" else (int(prec_s) if prec_s else (0 if prec_s == "" else None))  #127 (line in Coconut source)
                    neg_width = width_arg is not None and width_arg < 0  #128 (line in Coconut source)
                    return _coconut_tail_call_of(_format_one)(flags + ("-" if neg_width else ""), abs(width_arg) if width_arg is not None else None, prec_arg, conv, next_arg())  #129 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec:', _coconut_match_args)  #122 (line in Coconut source)




_missing = sentinel("_missing")  #138 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #141 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #146 (line in Coconut source)
    arg_iter = iter(args)  #147 (line in Coconut source)

    def next_arg() -> T.Any:  #149 (line in Coconut source)
        arg = next(arg_iter, _missing)  #150 (line in Coconut source)
        if arg is _missing:  #151 (line in Coconut source)
            raise ErrorCall("printf: argument list ended prematurely")  #152 (line in Coconut source)
        return arg  #153 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, {"T": lambda: T})  #149 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #155 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #156 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #157 (line in Coconut source)
    tail = fmt[starts[-1]:]  #158 (line in Coconut source)
    if "%" in tail:  #159 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #160 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #161 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #162 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #163 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #141 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #167 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(stdout, printfString(fmt, *args), "printf"))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #175 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, printfString(fmt, *args), "hPrintf"))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def formatArg(x: T.Any, fmt: FieldFormat) -> str:  #182 (line in Coconut source)
    """
    formatArg :: PrintfArg a => a -> FieldFormatter
    -- x formatted as printf would with that specifier
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(_format_one)(fmt.fmtFlags, _from_maybe(fmt.fmtWidth), _from_maybe(fmt.fmtPrecision), fmt.fmtChar, x)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatArg)  #182 (line in Coconut source)


def _from_maybe(x: Maybe[int]) -> _coconut.typing.Optional[int]:  #190 (line in Coconut source)
    return x.x if (isinstance)(x, Just) else None  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #190 (line in Coconut source)


formatString = formatArg  #193 (line in Coconut source)
formatChar = formatArg  #194 (line in Coconut source)
formatInt = formatArg  #195 (line in Coconut source)
formatInteger = formatArg  #196 (line in Coconut source)
formatRealFloat = formatArg  #197 (line in Coconut source)


def vFmt(char: str, fmt: FieldFormat) -> FieldFormat:  #200 (line in Coconut source)
    """
    vFmt :: Char -> FieldFormat -> FieldFormat
    -- fmt, with %v standing for %char
    """  #204 (line in Coconut source)
    return FieldFormat(fmt.fmtWidth, fmt.fmtPrecision, fmt.fmtFlags, char) if fmt.fmtChar == "v" else fmt  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vFmt)  #200 (line in Coconut source)


__all__ = ["printf", "printfString", "hPrintf", "PrintfArg", "FieldFormat", "formatArg", "formatString", "formatChar", "formatInt", "formatInteger", "formatRealFloat", "vFmt"]  #208 (line in Coconut source)
