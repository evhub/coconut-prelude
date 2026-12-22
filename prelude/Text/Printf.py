#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c5127a1

# Compiled with Coconut version 3.4.0-post_dev8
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
_coconut_header_info = ('3.4.0-post_dev8', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.types import Unit  #15 (line in Coconut source)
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
    @_coconut_mark_as_match  #61 (line in Coconut source)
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




if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_mark_as_match  #71 (line in Coconut source)
    def _format_one(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #70 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #70 (line in Coconut source)
        while True:  #70 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #70 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #70 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    flags = _coconut_sentinel  #72 (line in Coconut source)
                    width = _coconut_sentinel  #72 (line in Coconut source)
                    prec = _coconut_sentinel  #72 (line in Coconut source)
                    arg = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #72 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #72 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #72 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #72 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_3  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #72 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #72 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #72 (line in Coconut source)
                        width = _coconut_match_set_name_width  #72 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #72 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #72 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #72 (line in Coconut source)

                if _coconut_match_check_1:  #72 (line in Coconut source)

                        try:  #72 (line in Coconut source)
                            _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #72 (line in Coconut source)
                        except _coconut.NameError:  #72 (line in Coconut source)
                            _coconut_tre_check_0 = False  #72 (line in Coconut source)
                        if _coconut_tre_check_0:  #72 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(flags, width, prec, _default_conv(arg), arg)  #72 (line in Coconut source)
                            continue  #72 (line in Coconut source)
                        else:  #72 (line in Coconut source)
                            return _coconut_tail_call_of(_format_one)(flags, width, prec, _default_conv(arg), arg)  #72 (line in Coconut source)


            if not _coconut_match_check_1:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #73 (line in Coconut source)
                if TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                    flags = _coconut_sentinel  #73 (line in Coconut source)
                    width = _coconut_sentinel  #73 (line in Coconut source)
                    arg = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #73 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #73 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #73 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #73 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #73 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #73 (line in Coconut source)
                        width = _coconut_match_set_name_width  #73 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #73 (line in Coconut source)

                if _coconut_match_check_1:  #73 (line in Coconut source)

                        return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #73 (line in Coconut source)

            if not _coconut_match_check_1:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                    flags = _coconut_sentinel  #74 (line in Coconut source)
                    width = _coconut_sentinel  #74 (line in Coconut source)
                    prec = _coconut_sentinel  #74 (line in Coconut source)
                    arg = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #74 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #74 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #74 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #74 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
                if _coconut_match_check_1:  #74 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #74 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #74 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #74 (line in Coconut source)
                        width = _coconut_match_set_name_width  #74 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #74 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #74 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #74 (line in Coconut source)

                if _coconut_match_check_1:  #74 (line in Coconut source)

                        text = arg if (isinstance)(arg, str) else show(arg)  #75 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)("", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #76 (line in Coconut source)

            if not _coconut_match_check_1:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #77 (line in Coconut source)
                if TYPE_CHECKING:  #77 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                    flags = _coconut_sentinel  #77 (line in Coconut source)
                    width = _coconut_sentinel  #77 (line in Coconut source)
                    prec = _coconut_sentinel  #77 (line in Coconut source)
                    conv = _coconut_sentinel  #77 (line in Coconut source)
                    arg = _coconut_sentinel  #77 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #77 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #77 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #77 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #77 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #77 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, int):  #77 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_6  #77 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_7  #77 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_8  #77 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_9  #77 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #77 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #77 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #77 (line in Coconut source)
                        width = _coconut_match_set_name_width  #77 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #77 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #77 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #77 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #77 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #77 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #77 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "diuxXob"):  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #77 (line in Coconut source)

                if _coconut_match_check_1:  #77 (line in Coconut source)

                        if TYPE_CHECKING:  #77 (line in Coconut source)
                            assert conv in "diuxXob"  #77 (line in Coconut source)
                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #78 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #79 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #80 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #81 (line in Coconut source)
                if TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                    flags = _coconut_sentinel  #81 (line in Coconut source)
                    width = _coconut_sentinel  #81 (line in Coconut source)
                    prec = _coconut_sentinel  #81 (line in Coconut source)
                    conv = _coconut_sentinel  #81 (line in Coconut source)
                    arg = _coconut_sentinel  #81 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #81 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #81 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #81 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #81 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #81 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, (int, float)):  #81 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_11  #81 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_12  #81 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_13  #81 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_14  #81 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #81 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #81 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #81 (line in Coconut source)
                        width = _coconut_match_set_name_width  #81 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #81 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #81 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #81 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #81 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #81 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #81 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "eEfFgG"):  #81 (line in Coconut source)
                    _coconut_match_check_1 = False  #81 (line in Coconut source)

                if _coconut_match_check_1:  #81 (line in Coconut source)

                        if TYPE_CHECKING:  #81 (line in Coconut source)
                            assert conv in "eEfFgG"  #81 (line in Coconut source)
                        x = float(arg)  #82 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #83 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(float_sign, "", _float_body(conv, "#" in flags, x, prec), width, "-" in flags, "0" in flags and x == x)  #84 (line in Coconut source)

            if not _coconut_match_check_1:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                    conv = _coconut_sentinel  #85 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  #85 (line in Coconut source)
                if _coconut_match_check_1:  #85 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #85 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #85 (line in Coconut source)

                if _coconut_match_check_1:  #85 (line in Coconut source)

                        raise ErrorCall("printf: bad formatting char " + repr(conv))  #86 (line in Coconut source)


#: the flags, width, precision, and conversion of a format specifier

            if _coconut_match_check_1 is False:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one:', _coconut_match_args)  #70 (line in Coconut source)
            return None  #70 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #70 (line in Coconut source)



if TYPE_CHECKING:  #90 (line in Coconut source)
    _Spec: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])'  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #90 (line in Coconut source)



if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> None:  #93 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #93 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = spec[0]  #93 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = spec[1]  #93 (line in Coconut source)
            _coconut_exhaustiveness_field_2 = spec[2]  #93 (line in Coconut source)
            _coconut_exhaustiveness_field_3 = spec[3]  #93 (line in Coconut source)
            if _coconut_exhaustiveness_field_3 == "%":  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
        else:  #93 (line in Coconut source)
            _coconut.match_must_be_total(spec)  #93 (line in Coconut source)

else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_mark_as_match  #94 (line in Coconut source)
    def _format_spec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #93 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #93 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                _coconut_match_temp_16 = False  #95 (line in Coconut source)
                if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 4) and (_coconut_match_temp_17[3] == "%"):  #95 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_16):  #95 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

            if _coconut_match_check_2:  #95 (line in Coconut source)

                    return "%"  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                _coconut_match_temp_18 = False  #96 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_width_s = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_prec_s = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_next_arg = _coconut_sentinel  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                    flags = _coconut_sentinel  #96 (line in Coconut source)
                    width_s = _coconut_sentinel  #96 (line in Coconut source)
                    prec_s = _coconut_sentinel  #96 (line in Coconut source)
                    conv = _coconut_sentinel  #96 (line in Coconut source)
                    next_arg = _coconut_sentinel  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 4):  #96 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #96 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_19[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_width_s = _coconut_match_temp_19[1]  #96 (line in Coconut source)
                        _coconut_match_set_name_prec_s = _coconut_match_temp_19[2]  #96 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_19[3]  #96 (line in Coconut source)
                        _coconut_match_set_name_next_arg = _coconut_match_temp_20  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_2 = True  #96 (line in Coconut source)
                if _coconut_match_check_2:  #96 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #96 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #96 (line in Coconut source)
                    if _coconut_match_set_name_width_s is not _coconut_sentinel:  #96 (line in Coconut source)
                        width_s = _coconut_match_set_name_width_s  #96 (line in Coconut source)
                    if _coconut_match_set_name_prec_s is not _coconut_sentinel:  #96 (line in Coconut source)
                        prec_s = _coconut_match_set_name_prec_s  #96 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #96 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #96 (line in Coconut source)
                    if _coconut_match_set_name_next_arg is not _coconut_sentinel:  #96 (line in Coconut source)
                        next_arg = _coconut_match_set_name_next_arg  #96 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_18):  #96 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

            if _coconut_match_check_2:  #96 (line in Coconut source)

                    width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #97 (line in Coconut source)
                    prec_arg = next_arg() if prec_s == "*" else (int(prec_s) if prec_s else (0 if prec_s == "" else None))  #98 (line in Coconut source)
                    neg_width = width_arg is not None and width_arg < 0  #99 (line in Coconut source)
                    return _coconut_tail_call_of(_format_one)(flags + ("-" if neg_width else ""), abs(width_arg) if width_arg is not None else None, prec_arg, conv, next_arg())  #100 (line in Coconut source)



        if _coconut_match_check_2 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec:', _coconut_match_args)  #93 (line in Coconut source)




_missing = sentinel("_missing")  #109 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #112 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #117 (line in Coconut source)
    arg_iter = iter(args)  #118 (line in Coconut source)

    def next_arg() -> T.Any:  #120 (line in Coconut source)
        arg = next(arg_iter, _missing)  #121 (line in Coconut source)
        if arg is _missing:  #122 (line in Coconut source)
            raise ErrorCall("printf: argument list ended prematurely")  #123 (line in Coconut source)
        return arg  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, {"T": lambda: T})  #120 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #126 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #127 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #128 (line in Coconut source)
    tail = fmt[starts[-1]:]  #129 (line in Coconut source)
    if "%" in tail:  #130 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #131 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #132 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #133 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #134 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #112 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #138 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _sys.stdout.write(printfString(fmt, *args))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #146 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: handle.write(printfString(fmt, *args))))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #146 (line in Coconut source)


__all__ = ["printf", "printfString", "hPrintf"]  #153 (line in Coconut source)
