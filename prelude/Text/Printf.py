#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x255ba85a

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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

from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import ErrorCall  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import stdout  #15 (line in Coconut source)
from prelude.base.io import _write  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.Numeric import showEFloat  #17 (line in Coconut source)
from prelude.Numeric import showFFloat  #17 (line in Coconut source)
from prelude.Numeric import showGFloat  #17 (line in Coconut source)
from prelude.Numeric import showFFloatAlt  #17 (line in Coconut source)
from prelude.Numeric import showGFloatAlt  #17 (line in Coconut source)
from prelude.Numeric import showIntAtBase  #17 (line in Coconut source)
from prelude.Data.Char import intToDigit  #18 (line in Coconut source)


_spec_re = _re.compile(r"%([-+ 0#]*)(\*|\d+)?(?:\.(\*|\d*))?([a-zA-Z%])")  #21 (line in Coconut source)


def _int_body(conv: str, alt: bool, n: int, prec: _coconut.typing.Optional[int]) -> (_coconut.typing.Tuple[str, str]):  #24 (line in Coconut source)
    """The (prefix, digits) of an integer conversion, without the sign."""  #25 (line in Coconut source)
    base, prefix = {"d": (10, ""), "i": (10, ""), "u": (10, ""), "x": (16, "0x"), "X": (16, "0X"), "o": (8, "0"), "b": (2, "0b")}[conv]  #26 (line in Coconut source)
    digits = showIntAtBase(base, intToDigit, abs(n))("")  #30 (line in Coconut source)
    digits_cased = digits.upper() if conv == "X" else digits  #31 (line in Coconut source)
    padded = digits_cased.rjust(prec, "0") if prec is not None else digits_cased  #32 (line in Coconut source)
    return (prefix if alt and n != 0 else "", padded)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_body)  #24 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _float_body(conv: str, alt: bool, x: float, prec: _coconut.typing.Optional[int]) -> str:  #36 (line in Coconut source)
    decs = nothing if prec is None else Just(prec)  #37 (line in Coconut source)
    shower = {"e": showEFloat, "f": showFFloatAlt if alt else showFFloat, "g": showGFloatAlt if alt else showGFloat}[conv.lower()]  #38 (line in Coconut source)
    body = shower(decs, abs(x))("")  #41 (line in Coconut source)
    if conv.isupper():  #42 (line in Coconut source)
        return _coconut_tail_call_of(body.upper)()  #42 (line in Coconut source)
    return body  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_body)  #36 (line in Coconut source)


def _pad(sign: str, prefix: str, body: str, width: _coconut.typing.Optional[int], left: bool, zero: bool) -> str:  #45 (line in Coconut source)
    """Pad to width: with spaces on the right if left, with zeros after the sign and prefix if zero, and with spaces on the left otherwise."""  #46 (line in Coconut source)
    _coconut_where_fill_0 = max(0, (width or 0) - len(sign + prefix + body))  #52 (line in Coconut source)


    return (sign + prefix + body + " " * _coconut_where_fill_0 if left else sign + prefix + "0" * _coconut_where_fill_0 + body if zero else " " * _coconut_where_fill_0 + sign + prefix + body)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pad)  #45 (line in Coconut source)


def _sign_flag(flags: str) -> str:  #55 (line in Coconut source)
    """The sign to show for a non-negative number: "+" for the + flag, " " for the space flag."""  #56 (line in Coconut source)
    return "+" if "+" in flags else " " if " " in flags else ""  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign_flag)  #55 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _default_conv(arg: T.Any) -> str:  #60 (line in Coconut source)
        """The conversion that %v uses for arg."""  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_mark_as_match  #60 (line in Coconut source)
    def _default_conv(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """The conversion that %v uses for arg."""  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #60 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                arg = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #63 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #63 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_0  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #63 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #63 (line in Coconut source)
            if _coconut_match_check_0 and not (len(arg) == 1):  #63 (line in Coconut source)
                _coconut_match_check_0 = False  #63 (line in Coconut source)

            if _coconut_match_check_0:  #63 (line in Coconut source)

                    if TYPE_CHECKING:  #63 (line in Coconut source)
                        assert len(arg) == 1  #63 (line in Coconut source)
                    return "c"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                arg = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #64 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #64 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_1  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #64 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #64 (line in Coconut source)

            if _coconut_match_check_0:  #64 (line in Coconut source)

                    return "s"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                arg = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #65 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, int):  #65 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_2  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #65 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    return "d"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    return "g"  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_conv:', _coconut_match_args)  #60 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_mark_as_match  #70 (line in Coconut source)
    def _format_one(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #69 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #69 (line in Coconut source)
        while True:  #69 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #69 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
            if not _coconut_match_check_1:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    flags = _coconut_sentinel  #71 (line in Coconut source)
                    width = _coconut_sentinel  #71 (line in Coconut source)
                    prec = _coconut_sentinel  #71 (line in Coconut source)
                    arg = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #71 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #71 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #71 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #71 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_3  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
                if _coconut_match_check_1:  #71 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #71 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #71 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #71 (line in Coconut source)
                        width = _coconut_match_set_name_width  #71 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #71 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #71 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #71 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #71 (line in Coconut source)

                if _coconut_match_check_1:  #71 (line in Coconut source)

                        try:  #71 (line in Coconut source)
                            _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #71 (line in Coconut source)
                        except _coconut.NameError:  #71 (line in Coconut source)
                            _coconut_tre_check_0 = False  #71 (line in Coconut source)
                        if _coconut_tre_check_0:  #71 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(flags, width, prec, _default_conv(arg), arg)  #71 (line in Coconut source)
                            continue  #71 (line in Coconut source)
                        else:  #71 (line in Coconut source)
                            return _coconut_tail_call_of(_format_one)(flags, width, prec, _default_conv(arg), arg)  #71 (line in Coconut source)


            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                    flags = _coconut_sentinel  #72 (line in Coconut source)
                    width = _coconut_sentinel  #72 (line in Coconut source)
                    arg = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #72 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #72 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #72 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #72 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #72 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #72 (line in Coconut source)
                        width = _coconut_match_set_name_width  #72 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #72 (line in Coconut source)

                if _coconut_match_check_1:  #72 (line in Coconut source)

                        return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #72 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #73 (line in Coconut source)
                if TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                    flags = _coconut_sentinel  #73 (line in Coconut source)
                    width = _coconut_sentinel  #73 (line in Coconut source)
                    prec = _coconut_sentinel  #73 (line in Coconut source)
                    arg = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #73 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #73 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #73 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #73 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #73 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #73 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #73 (line in Coconut source)
                        width = _coconut_match_set_name_width  #73 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #73 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #73 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #73 (line in Coconut source)

                if _coconut_match_check_1:  #73 (line in Coconut source)

                        text = arg if (isinstance)(arg, str) else show(arg)  #74 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)("", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #75 (line in Coconut source)

            if not _coconut_match_check_1:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                    flags = _coconut_sentinel  #76 (line in Coconut source)
                    width = _coconut_sentinel  #76 (line in Coconut source)
                    prec = _coconut_sentinel  #76 (line in Coconut source)
                    conv = _coconut_sentinel  #76 (line in Coconut source)
                    arg = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #76 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #76 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #76 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #76 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, int):  #76 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_6  #76 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_7  #76 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_8  #76 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_9  #76 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
                if _coconut_match_check_1:  #76 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #76 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #76 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #76 (line in Coconut source)
                        width = _coconut_match_set_name_width  #76 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #76 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #76 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #76 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #76 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #76 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #76 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "diuxXob"):  #76 (line in Coconut source)
                    _coconut_match_check_1 = False  #76 (line in Coconut source)

                if _coconut_match_check_1:  #76 (line in Coconut source)

                        if TYPE_CHECKING:  #76 (line in Coconut source)
                            assert conv in "diuxXob"  #76 (line in Coconut source)
                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #77 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #78 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    flags = _coconut_sentinel  #80 (line in Coconut source)
                    width = _coconut_sentinel  #80 (line in Coconut source)
                    prec = _coconut_sentinel  #80 (line in Coconut source)
                    conv = _coconut_sentinel  #80 (line in Coconut source)
                    arg = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #80 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #80 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #80 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #80 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #80 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, (int, float)):  #80 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_11  #80 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_12  #80 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_13  #80 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_14  #80 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #80 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #80 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #80 (line in Coconut source)
                        width = _coconut_match_set_name_width  #80 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #80 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #80 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #80 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #80 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #80 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "eEfFgG"):  #80 (line in Coconut source)
                    _coconut_match_check_1 = False  #80 (line in Coconut source)

                if _coconut_match_check_1:  #80 (line in Coconut source)

                        if TYPE_CHECKING:  #80 (line in Coconut source)
                            assert conv in "eEfFgG"  #80 (line in Coconut source)
                        x = float(arg)  #81 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #82 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(float_sign, "", _float_body(conv, "#" in flags, x, prec), width, "-" in flags, "0" in flags and x == x)  #83 (line in Coconut source)

            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    conv = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #84 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #84 (line in Coconut source)

                if _coconut_match_check_1:  #84 (line in Coconut source)

                        raise ErrorCall("printf: bad formatting char " + repr(conv))  #85 (line in Coconut source)


#: the flags, width, precision, and conversion of a format specifier

            if _coconut_match_check_1 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one:', _coconut_match_args)  #69 (line in Coconut source)
            return None  #69 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #69 (line in Coconut source)



if TYPE_CHECKING:  #89 (line in Coconut source)
    _Spec: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])'  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #89 (line in Coconut source)



if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #92 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #92 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> None:  #92 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #92 (line in Coconut source)
            pass  #92 (line in Coconut source)
        else:  #92 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(spec, spec if not _coconut.isinstance(spec, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #92 (line in Coconut source)

else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_mark_as_match  #93 (line in Coconut source)
    def _format_spec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #92 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #92 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_2:  #94 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
                _coconut_match_temp_16 = False  #94 (line in Coconut source)
                if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 4) and (_coconut_match_temp_17[3] == "%"):  #94 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_16):  #94 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

            if _coconut_match_check_2:  #94 (line in Coconut source)

                    return "%"  #94 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                _coconut_match_temp_18 = False  #95 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_width_s = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_prec_s = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_next_arg = _coconut_sentinel  #95 (line in Coconut source)
                if TYPE_CHECKING:  #95 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                    flags = _coconut_sentinel  #95 (line in Coconut source)
                    width_s = _coconut_sentinel  #95 (line in Coconut source)
                    prec_s = _coconut_sentinel  #95 (line in Coconut source)
                    conv = _coconut_sentinel  #95 (line in Coconut source)
                    next_arg = _coconut_sentinel  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #95 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 4):  #95 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #95 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_19[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_width_s = _coconut_match_temp_19[1]  #95 (line in Coconut source)
                        _coconut_match_set_name_prec_s = _coconut_match_temp_19[2]  #95 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_19[3]  #95 (line in Coconut source)
                        _coconut_match_set_name_next_arg = _coconut_match_temp_20  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2:  #95 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #95 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #95 (line in Coconut source)
                    if _coconut_match_set_name_width_s is not _coconut_sentinel:  #95 (line in Coconut source)
                        width_s = _coconut_match_set_name_width_s  #95 (line in Coconut source)
                    if _coconut_match_set_name_prec_s is not _coconut_sentinel:  #95 (line in Coconut source)
                        prec_s = _coconut_match_set_name_prec_s  #95 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #95 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #95 (line in Coconut source)
                    if _coconut_match_set_name_next_arg is not _coconut_sentinel:  #95 (line in Coconut source)
                        next_arg = _coconut_match_set_name_next_arg  #95 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_18):  #95 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

            if _coconut_match_check_2:  #95 (line in Coconut source)

                    width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #96 (line in Coconut source)
                    prec_arg = next_arg() if prec_s == "*" else (int(prec_s) if prec_s else (0 if prec_s == "" else None))  #97 (line in Coconut source)
                    neg_width = width_arg is not None and width_arg < 0  #98 (line in Coconut source)
                    return _coconut_tail_call_of(_format_one)(flags + ("-" if neg_width else ""), abs(width_arg) if width_arg is not None else None, prec_arg, conv, next_arg())  #99 (line in Coconut source)



        if _coconut_match_check_2 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec:', _coconut_match_args)  #92 (line in Coconut source)




_missing = sentinel("_missing")  #108 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #111 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #116 (line in Coconut source)
    arg_iter = iter(args)  #117 (line in Coconut source)

    def next_arg() -> T.Any:  #119 (line in Coconut source)
        arg = next(arg_iter, _missing)  #120 (line in Coconut source)
        if arg is _missing:  #121 (line in Coconut source)
            raise ErrorCall("printf: argument list ended prematurely")  #122 (line in Coconut source)
        return arg  #123 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, {"T": lambda: T})  #119 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #125 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #126 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #127 (line in Coconut source)
    tail = fmt[starts[-1]:]  #128 (line in Coconut source)
    if "%" in tail:  #129 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #130 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #131 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #132 (line in Coconut source)
        raise ErrorCall("printf: formatting string ended prematurely")  #133 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #111 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #137 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(stdout, printfString(fmt, *args), "printf"))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #145 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, printfString(fmt, *args), "hPrintf"))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #145 (line in Coconut source)


__all__ = ["printf", "printfString", "hPrintf"]  #152 (line in Coconut source)
