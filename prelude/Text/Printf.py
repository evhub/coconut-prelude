#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x348b6c06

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


def perror(msg: str) -> T.NoReturn:  #25 (line in Coconut source)
    """
    perror :: String -> a
    -- raises an error about a printf format
    """  #29 (line in Coconut source)
    raise ErrorCall("printf: " + msg)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perror)  #25 (line in Coconut source)


def errorBadFormat(char: str) -> T.NoReturn:  #33 (line in Coconut source)
    """
    errorBadFormat :: Char -> a
    -- a type's formatter calls this for a character that it doesn't know
    """  #37 (line in Coconut source)
    perror("bad formatting char " + repr(char))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBadFormat)  #33 (line in Coconut source)


def errorShortFormat() -> T.NoReturn:  #41 (line in Coconut source)
    """
    errorShortFormat :: a
    """  #44 (line in Coconut source)
    perror("formatting string ended prematurely")  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorShortFormat)  #41 (line in Coconut source)


def errorMissingArgument() -> T.NoReturn:  #48 (line in Coconut source)
    """
    errorMissingArgument :: a
    """  #51 (line in Coconut source)
    perror("argument list ended prematurely")  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMissingArgument)  #48 (line in Coconut source)


def errorBadArgument() -> T.NoReturn:  #55 (line in Coconut source)
    """
    errorBadArgument :: a
    """  #58 (line in Coconut source)
    perror("bad argument")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBadArgument)  #55 (line in Coconut source)


def _int_body(conv: str, alt: bool, n: int, prec: _coconut.typing.Optional[int]) -> (_coconut.typing.Tuple[str, str]):  #62 (line in Coconut source)
    """The (prefix, digits) of an integer conversion, without the sign."""  #63 (line in Coconut source)
    base, prefix = {"d": (10, ""), "i": (10, ""), "u": (10, ""), "x": (16, "0x"), "X": (16, "0X"), "o": (8, "0"), "b": (2, "0b")}[conv]  #64 (line in Coconut source)
    digits = showIntAtBase(base, intToDigit, abs(n))("")  #68 (line in Coconut source)
    digits_cased = digits.upper() if conv == "X" else digits  #69 (line in Coconut source)
    padded = digits_cased.rjust(prec, "0") if prec is not None else digits_cased  #70 (line in Coconut source)
    return (prefix if alt and n != 0 else "", padded)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_body)  #62 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _float_body(conv: str, alt: bool, x: float, prec: _coconut.typing.Optional[int]) -> str:  #74 (line in Coconut source)
    decs = nothing if prec is None else Just(prec)  #75 (line in Coconut source)
    shower = {"e": showEFloat, "f": showFFloatAlt if alt else showFFloat, "g": showGFloatAlt if alt else showGFloat}[conv.lower()]  #76 (line in Coconut source)
    body = shower(decs, abs(x))("")  #79 (line in Coconut source)
    if conv.isupper():  #80 (line in Coconut source)
        return _coconut_tail_call_of(body.upper)()  #80 (line in Coconut source)
    return body  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_body)  #74 (line in Coconut source)


def _pad(sign: str, prefix: str, body: str, width: _coconut.typing.Optional[int], left: bool, zero: bool) -> str:  #83 (line in Coconut source)
    """Pad to width: with spaces on the right if left, with zeros after the sign and prefix if zero, and with spaces on the left otherwise."""  #84 (line in Coconut source)
    _coconut_where_fill_0 = max(0, (width or 0) - len(sign + prefix + body))  #90 (line in Coconut source)


    return (sign + prefix + body + " " * _coconut_where_fill_0 if left else sign + prefix + "0" * _coconut_where_fill_0 + body if zero else " " * _coconut_where_fill_0 + sign + prefix + body)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pad)  #83 (line in Coconut source)


def _sign_flag(flags: str) -> str:  #93 (line in Coconut source)
    """The sign to show for a non-negative number: "+" for the + flag, " " for the space flag."""  #94 (line in Coconut source)
    return "+" if "+" in flags else " " if " " in flags else ""  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign_flag)  #93 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    def _default_conv(arg: T.Any) -> str:  #98 (line in Coconut source)
        """The conversion that %v uses for arg."""  #98 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'str'})  #98 (line in Coconut source)
    def _default_conv(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """The conversion that %v uses for arg."""  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #98 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #98 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #98 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                arg = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #101 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_0  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #101 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #101 (line in Coconut source)
            if _coconut_match_check_0 and not (len(arg) == 1):  #101 (line in Coconut source)
                _coconut_match_check_0 = False  #101 (line in Coconut source)

            if _coconut_match_check_0:  #101 (line in Coconut source)

                    if TYPE_CHECKING:  #101 (line in Coconut source)
                        assert len(arg) == 1  #101 (line in Coconut source)
                    return "c"  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                arg = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #102 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #102 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_1  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #102 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #102 (line in Coconut source)

            if _coconut_match_check_0:  #102 (line in Coconut source)

                    return "s"  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                arg = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #103 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, int):  #103 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_2  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #103 (line in Coconut source)

            if _coconut_match_check_0:  #103 (line in Coconut source)

                    return "d"  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)

            if _coconut_match_check_0:  #104 (line in Coconut source)

                    return "g"  #104 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_conv:', _coconut_match_args)  #98 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[int]) -> Maybe[int]:  #107 (line in Coconut source)
    if x is None:  #107 (line in Coconut source)
        return nothing  #107 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #107 (line in Coconut source)


class _coconut_union_FormatAdjustment(_coconut.union_base):  #110 (line in Coconut source)
    """
    data FormatAdjustment = LeftAdjust | ZeroPad
    """  #113 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftAdjust], _coconut.typing.Type[ZeroPad]], ...]]'  #110 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatAdjustment]]'  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        _coconut_union_variants = ('LeftAdjust', 'ZeroPad')  #110 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FormatAdjustment'))(_coconut_union_FormatAdjustment)  #110 (line in Coconut source)
class LeftAdjust(_coconut_union_FormatAdjustment, _coconut.collections.namedtuple("LeftAdjust", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class ZeroPad(_coconut_union_FormatAdjustment, _coconut.collections.namedtuple("ZeroPad", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)



if TYPE_CHECKING:  #110 (line in Coconut source)
    FormatAdjustment = LeftAdjust | ZeroPad  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _coconut_union_FormatAdjustment.__union_variants__ = (LeftAdjust, ZeroPad)  #110 (line in Coconut source)
    _coconut_union_FormatAdjustment.__union__ = _coconut_union_FormatAdjustment  #110 (line in Coconut source)
    FormatAdjustment = _coconut_union_FormatAdjustment  #110 (line in Coconut source)

class _coconut_union_FormatSign(_coconut.union_base):  #118 (line in Coconut source)
    """
    data FormatSign = SignPlus | SignSpace
    """  #121 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SignPlus], _coconut.typing.Type[SignSpace]], ...]]'  #118 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatSign]]'  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        _coconut_union_variants = ('SignPlus', 'SignSpace')  #118 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FormatSign'))(_coconut_union_FormatSign)  #118 (line in Coconut source)
class SignPlus(_coconut_union_FormatSign, _coconut.collections.namedtuple("SignPlus", ()), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class SignSpace(_coconut_union_FormatSign, _coconut.collections.namedtuple("SignSpace", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)



if TYPE_CHECKING:  #118 (line in Coconut source)
    FormatSign = SignPlus | SignSpace  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_FormatSign.__union_variants__ = (SignPlus, SignSpace)  #118 (line in Coconut source)
    _coconut_union_FormatSign.__union__ = _coconut_union_FormatSign  #118 (line in Coconut source)
    FormatSign = _coconut_union_FormatSign  #118 (line in Coconut source)

class FieldFormat(_coconut.typing.NamedTuple("FieldFormat", [("fmtWidth", 'Maybe[int]'), ("fmtPrecision", 'Maybe[int]'), ("fmtFlags", 'str'), ("fmtChar", 'str')])):  #126 (line in Coconut source)
    """
    data FieldFormat
    -- what a format specifier asks for: a width, a precision, any of the
    --  flags -+ 0#, and the formatting character; the flags are also given
    --  as Haskell's fields, fmtAdjust, fmtSign, and fmtAlternate
    """  #137 (line in Coconut source)

    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        fmtWidth: Maybe[int]  #126 (line in Coconut source)
        fmtPrecision: Maybe[int]  #126 (line in Coconut source)
        fmtFlags: str  #126 (line in Coconut source)
        fmtChar: str  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmtWidth, fmtPrecision, fmtFlags, fmtChar,) = _coconut.data_field_getters(4)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    def __new__(cls, fmtWidth: Maybe[int]=nothing, fmtPrecision: Maybe[int]=nothing, fmtFlags: str="", fmtChar: str="v"):  #126 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fmtWidth, fmtPrecision, fmtFlags, fmtChar))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #126 (line in Coconut source)
        _field_defaults = {"fmtWidth": __new__.__defaults__[0], "fmtPrecision": __new__.__defaults__[1], "fmtFlags": __new__.__defaults__[2], "fmtChar": __new__.__defaults__[3]}  #126 (line in Coconut source)

    @property  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def fmtAdjust(self) -> Maybe[FormatAdjustment]:  #140 (line in Coconut source)
        if "-" in self.fmtFlags:  #141 (line in Coconut source)
            return _coconut_tail_call_of(Just)(LeftAdjust())  #141 (line in Coconut source)
        if "0" in self.fmtFlags:  #141 (line in Coconut source)
            return _coconut_tail_call_of(Just)(ZeroPad())  #141 (line in Coconut source)
        return nothing  #141 (line in Coconut source)


    @property  #143 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def fmtSign(self) -> Maybe[FormatSign]:  #144 (line in Coconut source)
        if "+" in self.fmtFlags:  #145 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignPlus())  #145 (line in Coconut source)
        if " " in self.fmtFlags:  #145 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignSpace())  #145 (line in Coconut source)
        return nothing  #145 (line in Coconut source)


    @property  #147 (line in Coconut source)
    def fmtAlternate(self) -> bool:  #148 (line in Coconut source)
        return "#" in self.fmtFlags  #148 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar'))  #148 (line in Coconut source)

class PrintfArg(T.Protocol):  #151 (line in Coconut source)
    """
    class PrintfArg a where
        formatArg :: a -> FieldFormatter
    -- how printf formats a type: __formatArg__ gets the FieldFormat and
    --  returns the string (usually by passing it on to formatArg with
    --  something printf can format already)
    """  #158 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat, /) -> str:  #159 (line in Coconut source)
        ...  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)

if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 flags, width, prec, conv, arg', {"flags": 'str', "width": '_coconut.typing.Optional[int]', "prec": '_coconut.typing.Optional[int]', "conv": 'str', "arg": 'T.Any', "return": 'str'})  #163 (line in Coconut source)
    def _format_one(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #162 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #162 (line in Coconut source)
        while True:  #162 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #162 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #162 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #162 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
            if not _coconut_match_check_1:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    flags = _coconut_sentinel  #164 (line in Coconut source)
                    width = _coconut_sentinel  #164 (line in Coconut source)
                    prec = _coconut_sentinel  #164 (line in Coconut source)
                    conv = _coconut_sentinel  #164 (line in Coconut source)
                    arg = _coconut_sentinel  #164 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #164 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #164 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #164 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #164 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #164 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_3  #164 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_4  #164 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_5  #164 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_6  #164 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
                if _coconut_match_check_1:  #164 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #164 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #164 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #164 (line in Coconut source)
                        width = _coconut_match_set_name_width  #164 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #164 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #164 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #164 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #164 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #164 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #164 (line in Coconut source)
                if _coconut_match_check_1 and not ((defines)(arg, "__formatArg__")):  #164 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)

                if _coconut_match_check_1:  #164 (line in Coconut source)

                        if TYPE_CHECKING:  #164 (line in Coconut source)
                            assert (defines)(arg, "__formatArg__")  #164 (line in Coconut source)
                        return _coconut_tail_call_of(method(arg, "__formatArg__"))(FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #165 (line in Coconut source)

            if not _coconut_match_check_1:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    flags = _coconut_sentinel  #166 (line in Coconut source)
                    width = _coconut_sentinel  #166 (line in Coconut source)
                    prec = _coconut_sentinel  #166 (line in Coconut source)
                    arg = _coconut_sentinel  #166 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #166 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #166 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #166 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #166 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_8  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #166 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #166 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #166 (line in Coconut source)
                        width = _coconut_match_set_name_width  #166 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #166 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #166 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #166 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #166 (line in Coconut source)

                if _coconut_match_check_1:  #166 (line in Coconut source)

                        try:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #166 (line in Coconut source)
                        except _coconut.NameError:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = False  #166 (line in Coconut source)
                        if _coconut_tre_check_0:  #166 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(flags, width, prec, _default_conv(arg), arg)  #166 (line in Coconut source)
                            continue  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            return _coconut_tail_call_of(_format_one)(flags, width, prec, _default_conv(arg), arg)  #166 (line in Coconut source)


            if not _coconut_match_check_1:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                    flags = _coconut_sentinel  #167 (line in Coconut source)
                    width = _coconut_sentinel  #167 (line in Coconut source)
                    arg = _coconut_sentinel  #167 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #167 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #167 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #167 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #167 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
                if _coconut_match_check_1:  #167 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #167 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #167 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #167 (line in Coconut source)
                        width = _coconut_match_set_name_width  #167 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #167 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #167 (line in Coconut source)

                if _coconut_match_check_1:  #167 (line in Coconut source)

                        return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #167 (line in Coconut source)

            if not _coconut_match_check_1:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                    flags = _coconut_sentinel  #168 (line in Coconut source)
                    width = _coconut_sentinel  #168 (line in Coconut source)
                    prec = _coconut_sentinel  #168 (line in Coconut source)
                    arg = _coconut_sentinel  #168 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #168 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #168 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #168 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #168 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_match_check_1:  #168 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #168 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #168 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #168 (line in Coconut source)
                        width = _coconut_match_set_name_width  #168 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #168 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #168 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #168 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #168 (line in Coconut source)

                if _coconut_match_check_1:  #168 (line in Coconut source)

                        text = arg if (isinstance)(arg, str) else show(arg)  #169 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)("", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #170 (line in Coconut source)

            if not _coconut_match_check_1:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    flags = _coconut_sentinel  #171 (line in Coconut source)
                    width = _coconut_sentinel  #171 (line in Coconut source)
                    prec = _coconut_sentinel  #171 (line in Coconut source)
                    conv = _coconut_sentinel  #171 (line in Coconut source)
                    arg = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #171 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #171 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #171 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #171 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #171 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, int):  #171 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_11  #171 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_12  #171 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_13  #171 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_14  #171 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_1 = True  #171 (line in Coconut source)
                if _coconut_match_check_1:  #171 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #171 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #171 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #171 (line in Coconut source)
                        width = _coconut_match_set_name_width  #171 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #171 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #171 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #171 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #171 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #171 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #171 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "diuxXob"):  #171 (line in Coconut source)
                    _coconut_match_check_1 = False  #171 (line in Coconut source)

                if _coconut_match_check_1:  #171 (line in Coconut source)

                        if TYPE_CHECKING:  #171 (line in Coconut source)
                            assert conv in "diuxXob"  #171 (line in Coconut source)
                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #172 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #173 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #174 (line in Coconut source)

            if not _coconut_match_check_1:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                    flags = _coconut_sentinel  #175 (line in Coconut source)
                    width = _coconut_sentinel  #175 (line in Coconut source)
                    prec = _coconut_sentinel  #175 (line in Coconut source)
                    conv = _coconut_sentinel  #175 (line in Coconut source)
                    arg = _coconut_sentinel  #175 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #175 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #175 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #175 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #175 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #175 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_20, (int, float)):  #175 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_16  #175 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_17  #175 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_temp_18  #175 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_19  #175 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_20  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
                if _coconut_match_check_1:  #175 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #175 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #175 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #175 (line in Coconut source)
                        width = _coconut_match_set_name_width  #175 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #175 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #175 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #175 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #175 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #175 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #175 (line in Coconut source)
                if _coconut_match_check_1 and not (conv in "eEfFgG"):  #175 (line in Coconut source)
                    _coconut_match_check_1 = False  #175 (line in Coconut source)

                if _coconut_match_check_1:  #175 (line in Coconut source)

                        if TYPE_CHECKING:  #175 (line in Coconut source)
                            assert conv in "eEfFgG"  #175 (line in Coconut source)
                        x = float(arg)  #176 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #177 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(float_sign, "", _float_body(conv, "#" in flags, x, prec), width, "-" in flags, "0" in flags and x == x)  #178 (line in Coconut source)

            if not _coconut_match_check_1:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    conv = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
                if _coconut_match_check_1:  #179 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #179 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #179 (line in Coconut source)

                if _coconut_match_check_1:  #179 (line in Coconut source)

                        errorBadFormat(conv)  #180 (line in Coconut source)


#: the flags, width, precision, and conversion of a format specifier

            if _coconut_match_check_1 is False:  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one:', _coconut_match_args)  #162 (line in Coconut source)
            return None  #162 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #162 (line in Coconut source)



if TYPE_CHECKING:  #184 (line in Coconut source)
    _Spec: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])'  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #184 (line in Coconut source)



if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #187 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> None:  #187 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #187 (line in Coconut source)
            pass  #187 (line in Coconut source)
        else:  #187 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(spec, spec if not _coconut.isinstance(spec, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #187 (line in Coconut source)

else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('1 spec, next_arg', {"spec": '_Spec', "next_arg": '_coconut.typing.Callable[[], T.Any]', "return": 'str'})  #188 (line in Coconut source)
    def _format_spec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #187 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #187 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #187 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #187 (line in Coconut source)
        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #189 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
                _coconut_match_temp_21 = False  #189 (line in Coconut source)
                if _coconut_match_args_len == 2:  #189 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #189 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 4) and (_coconut_match_temp_22[3] == "%"):  #189 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_2 = True  #189 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_21):  #189 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)

            if _coconut_match_check_2:  #189 (line in Coconut source)

                    return "%"  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 4):  #190 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
                _coconut_match_temp_23 = False  #190 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_width_s = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_prec_s = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_conv = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_next_arg = _coconut_sentinel  #190 (line in Coconut source)
                if TYPE_CHECKING:  #190 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                    flags = _coconut_sentinel  #190 (line in Coconut source)
                    width_s = _coconut_sentinel  #190 (line in Coconut source)
                    prec_s = _coconut_sentinel  #190 (line in Coconut source)
                    conv = _coconut_sentinel  #190 (line in Coconut source)
                    next_arg = _coconut_sentinel  #190 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #190 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #190 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 4):  #190 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #190 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_24[0]  #190 (line in Coconut source)
                        _coconut_match_set_name_width_s = _coconut_match_temp_24[1]  #190 (line in Coconut source)
                        _coconut_match_set_name_prec_s = _coconut_match_temp_24[2]  #190 (line in Coconut source)
                        _coconut_match_set_name_conv = _coconut_match_temp_24[3]  #190 (line in Coconut source)
                        _coconut_match_set_name_next_arg = _coconut_match_temp_25  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
                if _coconut_match_check_2:  #190 (line in Coconut source)
                    if _coconut_match_set_name_flags is not _coconut_sentinel:  #190 (line in Coconut source)
                        flags = _coconut_match_set_name_flags  #190 (line in Coconut source)
                    if _coconut_match_set_name_width_s is not _coconut_sentinel:  #190 (line in Coconut source)
                        width_s = _coconut_match_set_name_width_s  #190 (line in Coconut source)
                    if _coconut_match_set_name_prec_s is not _coconut_sentinel:  #190 (line in Coconut source)
                        prec_s = _coconut_match_set_name_prec_s  #190 (line in Coconut source)
                    if _coconut_match_set_name_conv is not _coconut_sentinel:  #190 (line in Coconut source)
                        conv = _coconut_match_set_name_conv  #190 (line in Coconut source)
                    if _coconut_match_set_name_next_arg is not _coconut_sentinel:  #190 (line in Coconut source)
                        next_arg = _coconut_match_set_name_next_arg  #190 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_23):  #190 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_spec:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

            if _coconut_match_check_2:  #190 (line in Coconut source)

                    width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #191 (line in Coconut source)
                    prec_arg = next_arg() if prec_s == "*" else (int(prec_s) if prec_s else (0 if prec_s == "" else None))  #192 (line in Coconut source)
                    neg_width = width_arg is not None and width_arg < 0  #193 (line in Coconut source)
                    return _coconut_tail_call_of(_format_one)(flags + ("-" if neg_width else ""), abs(width_arg) if width_arg is not None else None, prec_arg, conv, next_arg())  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec:', _coconut_match_args)  #187 (line in Coconut source)




_missing = sentinel("_missing")  #203 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #206 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #211 (line in Coconut source)
    arg_iter = iter(args)  #212 (line in Coconut source)

    def next_arg() -> T.Any:  #214 (line in Coconut source)
        arg = next(arg_iter, _missing)  #215 (line in Coconut source)
        if arg is _missing:  #216 (line in Coconut source)
            errorMissingArgument()  #217 (line in Coconut source)
        return arg  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, {"T": lambda: T})  #214 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #220 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #221 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #222 (line in Coconut source)
    tail = fmt[starts[-1]:]  #223 (line in Coconut source)
    if "%" in tail:  #224 (line in Coconut source)
        errorShortFormat()  #225 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #226 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #227 (line in Coconut source)
        errorShortFormat()  #228 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #206 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #232 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(stdout, printfString(fmt, *args), "printf"))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #240 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, printfString(fmt, *args), "hPrintf"))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def formatArg(x: T.Any, fmt: FieldFormat) -> str:  #247 (line in Coconut source)
    """
    formatArg :: PrintfArg a => a -> FieldFormatter
    -- x formatted as printf would with that specifier
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_format_one)(fmt.fmtFlags, _from_maybe(fmt.fmtWidth), _from_maybe(fmt.fmtPrecision), fmt.fmtChar, x)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatArg)  #247 (line in Coconut source)


def _from_maybe(x: Maybe[int]) -> _coconut.typing.Optional[int]:  #255 (line in Coconut source)
    return x.x if (isinstance)(x, Just) else None  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #255 (line in Coconut source)


formatString = formatArg  #258 (line in Coconut source)
formatChar = formatArg  #259 (line in Coconut source)
formatInt = formatArg  #260 (line in Coconut source)
formatInteger = formatArg  #261 (line in Coconut source)
formatRealFloat = formatArg  #262 (line in Coconut source)


def vFmt(char: str, fmt: FieldFormat) -> FieldFormat:  #265 (line in Coconut source)
    """
    vFmt :: Char -> FieldFormat -> FieldFormat
    -- fmt, with %v standing for %char
    """  #269 (line in Coconut source)
    return FieldFormat(fmt.fmtWidth, fmt.fmtPrecision, fmt.fmtFlags, char) if fmt.fmtChar == "v" else fmt  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vFmt)  #265 (line in Coconut source)


__all__ = ["printf", "printfString", "hPrintf", "PrintfArg", "FieldFormat", "formatArg", "formatString", "formatChar", "formatInt", "formatInteger", "formatRealFloat", "vFmt", "FormatAdjustment", "LeftAdjust", "ZeroPad", "FormatSign", "SignPlus", "SignSpace", "perror", "errorBadFormat", "errorShortFormat", "errorMissingArgument", "errorBadArgument"]  #273 (line in Coconut source)
