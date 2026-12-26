#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1dd8099f

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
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
from prelude.Data.Char import intToDigit  #26 (line in Coconut source)


_spec_re = _re.compile(r"%([-+ 0#]*)(\*|\d+)?(?:\.(\*|\d*))?([a-zA-Z%])")  #29 (line in Coconut source)


def perror(msg: str) -> T.NoReturn:  #32 (line in Coconut source)
    """
    perror :: String -> a
    -- raises an error about a printf format
    """  #36 (line in Coconut source)
    raise ErrorCall("printf: " + msg)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perror)  #32 (line in Coconut source)


def errorBadFormat(char: str) -> T.NoReturn:  #40 (line in Coconut source)
    """
    errorBadFormat :: Char -> a
    -- a type's formatter calls this for a character that it doesn't know
    """  #44 (line in Coconut source)
    perror("bad formatting char " + repr(char))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBadFormat)  #40 (line in Coconut source)


def errorShortFormat() -> T.NoReturn:  #48 (line in Coconut source)
    """
    errorShortFormat :: a
    """  #51 (line in Coconut source)
    perror("formatting string ended prematurely")  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorShortFormat)  #48 (line in Coconut source)


def errorMissingArgument() -> T.NoReturn:  #55 (line in Coconut source)
    """
    errorMissingArgument :: a
    """  #58 (line in Coconut source)
    perror("argument list ended prematurely")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMissingArgument)  #55 (line in Coconut source)


def errorBadArgument() -> T.NoReturn:  #62 (line in Coconut source)
    """
    errorBadArgument :: a
    """  #65 (line in Coconut source)
    perror("bad argument")  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBadArgument)  #62 (line in Coconut source)


def _int_body(conv: str, alt: bool, n: int, prec: _coconut.typing.Optional[int]) -> (_coconut.typing.Tuple[str, str]):  #69 (line in Coconut source)
    """The (prefix, digits) of an integer conversion, without the sign."""  #70 (line in Coconut source)
    base, prefix = {  #71 (line in Coconut source)
        "d": (10, ""), "i": (10, ""), "u": (10, ""),  #72 (line in Coconut source)
        "x": (16, "0x"), "X": (16, "0X"), "o": (8, "0"), "b": (2, "0b")  #73 (line in Coconut source)
        }[conv]  #74 (line in Coconut source)
    digits = showIntAtBase(base, intToDigit, abs(n))("")  #75 (line in Coconut source)
    digits_cased = digits.upper() if conv == "X" else digits  #76 (line in Coconut source)
    padded = digits_cased.rjust(prec, "0") if prec is not None else digits_cased  #77 (line in Coconut source)
    return (prefix if alt and n != 0 else "", padded)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_body)  #69 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _float_body(conv: str, alt: bool, x: float, prec: _coconut.typing.Optional[int]) -> str:  #81 (line in Coconut source)
    decs = nothing if prec is None else Just(prec)  #82 (line in Coconut source)
    shower = {  #83 (line in Coconut source)
        "e": showEFloat,  #84 (line in Coconut source)
        "f": showFFloatAlt if alt else showFFloat,  #85 (line in Coconut source)
        "g": showGFloatAlt if alt else showGFloat  #86 (line in Coconut source)
        }[conv.lower()]  #87 (line in Coconut source)
    body = shower(decs, abs(x))("")  #88 (line in Coconut source)
    if conv.isupper():  #89 (line in Coconut source)
        return _coconut_tail_call_of(body.upper)()  #89 (line in Coconut source)
    return body  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_body)  #81 (line in Coconut source)


def _pad(sign: str, prefix: str, body: str, width: _coconut.typing.Optional[int], left: bool, zero: bool) -> str:  #92 (line in Coconut source)
    """Pad to width: with spaces on the right if left, with zeros after the sign and prefix if zero, and with spaces on the left otherwise."""  #93 (line in Coconut source)
    _coconut_where_fill_0 = max(0, (width or 0) - len(sign + prefix + body))  #99 (line in Coconut source)


    return (  #94 (line in Coconut source)
        sign + prefix + body + " " * _coconut_where_fill_0 if left  #95 (line in Coconut source)
        else sign + prefix + "0" * _coconut_where_fill_0 + body if zero  #96 (line in Coconut source)
        else " " * _coconut_where_fill_0 + sign + prefix + body)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pad)  #92 (line in Coconut source)


def _sign_flag(flags: str) -> str:  #102 (line in Coconut source)
    """The sign to show for a non-negative number: "+" for the + flag, " " for the space flag."""  #103 (line in Coconut source)
    return "+" if "+" in flags else " " if " " in flags else ""  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign_flag)  #102 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    def _default_conv(arg: T.Any) -> str:  #107 (line in Coconut source)
        """The conversion that %v uses for arg."""  #107 (line in Coconut source)

        _coconut_case_item_0 = arg  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #110 (line in Coconut source)
            _coconut_case_arg_0 = _coconut_case_item_0  #110 (line in Coconut source)
            if len(_coconut_case_arg_0) == 1:  #110 (line in Coconut source)
                return "c"  #110 (line in Coconut source)
        if _coconut.isinstance(arg, str):  #111 (line in Coconut source)
            _coconut_case_arg_1 = arg  #111 (line in Coconut source)
            return "s"  #111 (line in Coconut source)
        if _coconut.isinstance(arg, int):  #112 (line in Coconut source)
            _coconut_case_arg_2 = arg  #112 (line in Coconut source)
            return "d"  #112 (line in Coconut source)
        return "g"  #113 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'str'})  #107 (line in Coconut source)
    def _default_conv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """The conversion that %v uses for arg."""  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #110 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_0  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #110 (line in Coconut source)
                if len(arg) == 1:  #110 (line in Coconut source)

                    return "c"  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #111 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #111 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_1  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #111 (line in Coconut source)

                return "s"  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, int):  #112 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_2  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #112 (line in Coconut source)

                return "d"  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)

                return "g"  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_conv', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




@_coconut_tco  #116 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[int]) -> Maybe[int]:  #116 (line in Coconut source)
    if x is None:  #116 (line in Coconut source)
        return nothing  #116 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #116 (line in Coconut source)


class _coconut_union_FormatAdjustment(_coconut.union_base):  #119 (line in Coconut source)
    """
    data FormatAdjustment = LeftAdjust | ZeroPad
    """  #122 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftAdjust], _coconut.typing.Type[ZeroPad]], ...]]'  #119 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatAdjustment]]'  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_union_variants = ('LeftAdjust', 'ZeroPad')  #119 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FormatAdjustment = _coconut.class_named(_coconut_py_str('FormatAdjustment'))(_coconut_union_FormatAdjustment)  #119 (line in Coconut source)
class LeftAdjust(_coconut_union_FormatAdjustment, _coconut.collections.namedtuple("LeftAdjust", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class ZeroPad(_coconut_union_FormatAdjustment, _coconut.collections.namedtuple("ZeroPad", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)



if TYPE_CHECKING:  #119 (line in Coconut source)
    FormatAdjustment = LeftAdjust | ZeroPad  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _coconut_union_FormatAdjustment.__union_variants__ = (LeftAdjust, ZeroPad)  #119 (line in Coconut source)
    _coconut_union_FormatAdjustment.__union__ = _coconut_union_FormatAdjustment  #119 (line in Coconut source)
    FormatAdjustment = _coconut_union_FormatAdjustment  #119 (line in Coconut source)

class _coconut_union_FormatSign(_coconut.union_base):  #127 (line in Coconut source)
    """
    data FormatSign = SignPlus | SignSpace
    """  #130 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SignPlus], _coconut.typing.Type[SignSpace]], ...]]'  #127 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatSign]]'  #127 (line in Coconut source)
    else:  #127 (line in Coconut source)
        _coconut_union_variants = ('SignPlus', 'SignSpace')  #127 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FormatSign = _coconut.class_named(_coconut_py_str('FormatSign'))(_coconut_union_FormatSign)  #127 (line in Coconut source)
class SignPlus(_coconut_union_FormatSign, _coconut.collections.namedtuple("SignPlus", ()), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ()  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

class SignSpace(_coconut_union_FormatSign, _coconut.collections.namedtuple("SignSpace", ()), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ()  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)



if TYPE_CHECKING:  #127 (line in Coconut source)
    FormatSign = SignPlus | SignSpace  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    _coconut_union_FormatSign.__union_variants__ = (SignPlus, SignSpace)  #127 (line in Coconut source)
    _coconut_union_FormatSign.__union__ = _coconut_union_FormatSign  #127 (line in Coconut source)
    FormatSign = _coconut_union_FormatSign  #127 (line in Coconut source)

class FieldFormat(_coconut.NamedTuple("FieldFormat", [("fmtWidth", 'Maybe[int]'), ("fmtPrecision", 'Maybe[int]'), ("fmtFlags", 'str'), ("fmtChar", 'str')])):  #135 (line in Coconut source)
    """
    data FieldFormat
    -- what a format specifier asks for: a width, a precision, any of the
    --  flags -+ 0#, and the formatting character; the flags are also given
    --  as Haskell's fields, fmtAdjust, fmtSign, and fmtAlternate
    """  #146 (line in Coconut source)

    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        fmtWidth: Maybe[int]  #135 (line in Coconut source)
        fmtPrecision: Maybe[int]  #135 (line in Coconut source)
        fmtFlags: str  #135 (line in Coconut source)
        fmtChar: str  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmtWidth, fmtPrecision, fmtFlags, fmtChar,) = _coconut.data_field_getters(4)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    def __new__(cls,  #135 (line in Coconut source)
        fmtWidth: Maybe[int]=nothing,  #136 (line in Coconut source)
        fmtPrecision: Maybe[int]=nothing,  #137 (line in Coconut source)
        fmtFlags: str="",  #138 (line in Coconut source)
        fmtChar: str="v"):  #139 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fmtWidth, fmtPrecision, fmtFlags, fmtChar))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #135 (line in Coconut source)
        _field_defaults = {"fmtWidth": __new__.__defaults__[0], "fmtPrecision": __new__.__defaults__[1], "fmtFlags": __new__.__defaults__[2], "fmtChar": __new__.__defaults__[3]}  #135 (line in Coconut source)

    @property  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def fmtAdjust(self) -> Maybe[FormatAdjustment]:  #149 (line in Coconut source)
        if "-" in self.fmtFlags:  #152 (line in Coconut source)
            return _coconut_tail_call_of(Just)(LeftAdjust())  #151 (line in Coconut source)
        if "0" in self.fmtFlags:  #154 (line in Coconut source)
            return _coconut_tail_call_of(Just)(ZeroPad())  #153 (line in Coconut source)
        return nothing  #155 (line in Coconut source)


    @property  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def fmtSign(self) -> Maybe[FormatSign]:  #159 (line in Coconut source)
        if "+" in self.fmtFlags:  #162 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignPlus())  #161 (line in Coconut source)
        if " " in self.fmtFlags:  #164 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignSpace())  #163 (line in Coconut source)
        return nothing  #165 (line in Coconut source)


    @property  #168 (line in Coconut source)
    def fmtAlternate(self) -> bool:  #169 (line in Coconut source)
        return "#" in self.fmtFlags  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar'))  #169 (line in Coconut source)

class PrintfArg(T.Protocol):  #172 (line in Coconut source)
    """
    class PrintfArg a where
        formatArg :: a -> FieldFormatter
    -- how printf formats a type: __formatArg__ gets the FieldFormat and
    --  returns the string (usually by passing it on to formatArg with
    --  something printf can format already)
    """  #179 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat, /) -> str:  #180 (line in Coconut source)
        ...  #180 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #180 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #180 (line in Coconut source)

if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #183 (line in Coconut source)

        _coconut_case_arg_3 = arg  #185 (line in Coconut source)
        if (defines)(_coconut_case_arg_3, "__formatArg__"):  #185 (line in Coconut source)
            return method(_coconut_case_arg_3, "__formatArg__")(  #186 (line in Coconut source)
                FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #187 (line in Coconut source)
        if conv == "v":  #189 (line in Coconut source)
            _coconut_case_arg_4 = _coconut_sentinel  #189 (line in Coconut source)
            return _format_one(  #189 (line in Coconut source)
                flags, width, prec, _default_conv(_coconut_case_arg_4), _coconut_case_arg_4)  #190 (line in Coconut source)
        if conv == "c":  #192 (line in Coconut source)
            _coconut_case_arg_5 = _coconut_sentinel  #192 (line in Coconut source)
            return _pad("", "", str(_coconut_case_arg_5), width, "-" in flags, False)  #192 (line in Coconut source)
        if conv == "s":  #193 (line in Coconut source)
            _coconut_case_arg_6 = _coconut_sentinel  #193 (line in Coconut source)
            text = _coconut_case_arg_6 if (isinstance)(_coconut_case_arg_6, str) else show(_coconut_case_arg_6)  #194 (line in Coconut source)
            return _pad(  #195 (line in Coconut source)
                "", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #196 (line in Coconut source)
        _coconut_case_item_1 = arg  #198 (line in Coconut source)
        if _coconut.bool():  #198 (line in Coconut source)
            _coconut_case_arg_7 = _coconut_sentinel  #198 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #198 (line in Coconut source)
            if conv in "diuxXob":  #198 (line in Coconut source)
                prefix, digits = _int_body(conv, "#" in flags, _coconut_case_arg_7, prec)  #199 (line in Coconut source)
                sign = "-" if _coconut_case_arg_7 < 0 else _sign_flag(flags) if conv in "di" else ""  #200 (line in Coconut source)
                return _pad(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #201 (line in Coconut source)
        _coconut_case_item_2 = arg  #202 (line in Coconut source)
        if _coconut.bool():  #202 (line in Coconut source)
            _coconut_case_arg_8 = _coconut_sentinel  #202 (line in Coconut source)
            if conv in "eEfFgG":  #202 (line in Coconut source)
                x = float(_coconut_case_arg_8)  #203 (line in Coconut source)
                float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #204 (line in Coconut source)
                return _pad(  #205 (line in Coconut source)
                    float_sign,  #206 (line in Coconut source)
                    "",  #207 (line in Coconut source)
                    _float_body(conv, "#" in flags, x, prec),  #208 (line in Coconut source)
                    width,  #209 (line in Coconut source)
                    "-" in flags,  #210 (line in Coconut source)
                    "0" in flags and x == x)  #211 (line in Coconut source)
        errorBadFormat(conv)  #214 (line in Coconut source)


        #: the flags, width, precision, and conversion of a format specifier
        return None  #213 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('0 flags, width, prec, conv, arg', {"flags": 'str', "width": '_coconut.typing.Optional[int]', "prec": '_coconut.typing.Optional[int]', "conv": 'str', "arg": 'T.Any', "return": 'str'})  #183 (line in Coconut source)
    def _format_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #183 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #183 (line in Coconut source)
        while True:  #183 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
            if not _coconut_match_check_1:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #185 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #185 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #185 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #185 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #185 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_3  #185 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_4  #185 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_5  #185 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_6  #185 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #185 (line in Coconut source)
                    width = _coconut_match_set_name_width  #185 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #185 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #185 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #185 (line in Coconut source)
                    if (defines)(arg, "__formatArg__"):  #185 (line in Coconut source)

                        return _coconut_tail_call_of(method(arg, "__formatArg__"))(  #186 (line in Coconut source)
                            FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #187 (line in Coconut source)
                    else:  #185 (line in Coconut source)
                        _coconut_match_check_1 = False  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #189 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #189 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #189 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #189 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #189 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #189 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_8  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
                if _coconut_match_check_1:  #189 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #189 (line in Coconut source)
                    width = _coconut_match_set_name_width  #189 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #189 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #189 (line in Coconut source)

                    try:  #189 (line in Coconut source)
                        _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #189 (line in Coconut source)
                    except _coconut.NameError:  #189 (line in Coconut source)
                        _coconut_tre_check_0 = False  #189 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #189 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #189 (line in Coconut source)
                            flags, width, prec, _default_conv(arg), arg)  #190 (line in Coconut source)
                        continue  #189 (line in Coconut source)
                    else:  #189 (line in Coconut source)
                        return _coconut_tail_call_of(_format_one)(  #189 (line in Coconut source)
                            flags, width, prec, _default_conv(arg), arg)  #190 (line in Coconut source)


            if not _coconut_match_check_1:  #192 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #192 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #192 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #192 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #192 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_1 = True  #192 (line in Coconut source)
                if _coconut_match_check_1:  #192 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #192 (line in Coconut source)
                    width = _coconut_match_set_name_width  #192 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #192 (line in Coconut source)

                    return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #192 (line in Coconut source)

            if not _coconut_match_check_1:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #193 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #193 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #193 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #193 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #193 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
                if _coconut_match_check_1:  #193 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #193 (line in Coconut source)
                    width = _coconut_match_set_name_width  #193 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #193 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #193 (line in Coconut source)

                    text = arg if (isinstance)(arg, str) else show(arg)  #194 (line in Coconut source)
                    return _coconut_tail_call_of(_pad)(  #195 (line in Coconut source)
                        "", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #196 (line in Coconut source)

            if not _coconut_match_check_1:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #198 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #198 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #198 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #198 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #198 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_11  #198 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_12  #198 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_13  #198 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_14  #198 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, int):  #198 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_1 = True  #198 (line in Coconut source)
                if _coconut_match_check_1:  #198 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #198 (line in Coconut source)
                    width = _coconut_match_set_name_width  #198 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #198 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #198 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #198 (line in Coconut source)
                    if conv in "diuxXob":  #198 (line in Coconut source)

                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #199 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #200 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #201 (line in Coconut source)
                    else:  #198 (line in Coconut source)
                        _coconut_match_check_1 = False  #198 (line in Coconut source)

            if not _coconut_match_check_1:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #202 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #202 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #202 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #202 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #202 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_16  #202 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_17  #202 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_18  #202 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_19  #202 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_20, (int, float)):  #202 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_20  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_1 = True  #202 (line in Coconut source)
                if _coconut_match_check_1:  #202 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #202 (line in Coconut source)
                    width = _coconut_match_set_name_width  #202 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #202 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #202 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #202 (line in Coconut source)
                    if conv in "eEfFgG":  #202 (line in Coconut source)

                        x = float(arg)  #203 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #204 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #205 (line in Coconut source)
                            float_sign,  #206 (line in Coconut source)
                            "",  #207 (line in Coconut source)
                            _float_body(conv, "#" in flags, x, prec),  #208 (line in Coconut source)
                            width,  #209 (line in Coconut source)
                            "-" in flags,  #210 (line in Coconut source)
                            "0" in flags and x == x)  #211 (line in Coconut source)
                    else:  #202 (line in Coconut source)
                        _coconut_match_check_1 = False  #202 (line in Coconut source)

            if not _coconut_match_check_1:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_1 = True  #213 (line in Coconut source)
                if _coconut_match_check_1:  #213 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #213 (line in Coconut source)

                    errorBadFormat(conv)  #214 (line in Coconut source)




            if _coconut_match_check_1 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            return None  #183 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #183 (line in Coconut source)



if TYPE_CHECKING:  #218 (line in Coconut source)
    _Spec = _coconut.TypeAliasType("_Spec", '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])')  # type: _coconut.typing.TypeAlias  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #218 (line in Coconut source)



if TYPE_CHECKING:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #221 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #221 (line in Coconut source)
            if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #221 (line in Coconut source)
                pass  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(spec, spec if not _coconut.isinstance(spec, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #221 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.abc.Sequence) and not _coconut.isinstance(spec, (_coconut.str, _coconut.bytes)) and _coconut.len(spec) == 4 and _coconut.bool():  #223 (line in Coconut source)
            _coconut_case_item_3 = spec[3]  # pyright: ignore[reportGeneralTypeIssues]  #223 (line in Coconut source)
            assert _coconut_case_item_3 == "%"  #223 (line in Coconut source)
            return "%"  #223 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.abc.Sequence) and not _coconut.isinstance(spec, (_coconut.str, _coconut.bytes)) and _coconut.len(spec) == 4:  #224 (line in Coconut source)
            flags = spec[0]  # pyright: ignore[reportGeneralTypeIssues]  #224 (line in Coconut source)
            width_s = spec[1]  # pyright: ignore[reportGeneralTypeIssues]  #224 (line in Coconut source)
            prec_s = spec[2]  # pyright: ignore[reportGeneralTypeIssues]  #224 (line in Coconut source)
            conv = spec[3]  # pyright: ignore[reportGeneralTypeIssues]  #224 (line in Coconut source)
            width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #225 (line in Coconut source)
            prec_arg = (  #226 (line in Coconut source)
                next_arg()  #227 (line in Coconut source)
                if prec_s == "*"  #228 (line in Coconut source)
                else (int(prec_s) if prec_s else (0 if prec_s == "" else None)))  #229 (line in Coconut source)
            neg_width = width_arg is not None and width_arg < 0  #231 (line in Coconut source)
            return _format_one(  #232 (line in Coconut source)
                flags + ("-" if neg_width else ""),  #233 (line in Coconut source)
                abs(width_arg) if width_arg is not None else None,  #234 (line in Coconut source)
                prec_arg,  #235 (line in Coconut source)
                conv,  #236 (line in Coconut source)
                next_arg())  #237 (line in Coconut source)


        raise _coconut.NotImplementedError  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    @_coconut_match_params('1 spec, next_arg', {"spec": '_Spec', "next_arg": '_coconut.typing.Callable[[], T.Any]', "return": 'str'})  #221 (line in Coconut source)
    def _format_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #223 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 4) and (_coconut_match_temp_21[3] == "%"):  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #223 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _, _, "%"), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)

                return "%"  #223 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #224 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 4):  #224 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_22[0]  #224 (line in Coconut source)
                    _coconut_match_set_name_width_s = _coconut_match_temp_22[1]  #224 (line in Coconut source)
                    _coconut_match_set_name_prec_s = _coconut_match_temp_22[2]  #224 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_22[3]  #224 (line in Coconut source)
                    _coconut_match_set_name_next_arg = _coconut_match_temp_23  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #224 (line in Coconut source)
                width_s = _coconut_match_set_name_width_s  #224 (line in Coconut source)
                prec_s = _coconut_match_set_name_prec_s  #224 (line in Coconut source)
                conv = _coconut_match_set_name_conv  #224 (line in Coconut source)
                next_arg = _coconut_match_set_name_next_arg  #224 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #224 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((flags, width_s, prec_s, conv), next_arg)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #224 (line in Coconut source)

                width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #225 (line in Coconut source)
                prec_arg = (  #226 (line in Coconut source)
                    next_arg()  #227 (line in Coconut source)
                    if prec_s == "*"  #228 (line in Coconut source)
                    else (int(prec_s) if prec_s else (0 if prec_s == "" else None)))  #229 (line in Coconut source)
                neg_width = width_arg is not None and width_arg < 0  #231 (line in Coconut source)
                return _coconut_tail_call_of(_format_one)(  #232 (line in Coconut source)
                    flags + ("-" if neg_width else ""),  #233 (line in Coconut source)
                    abs(width_arg) if width_arg is not None else None,  #234 (line in Coconut source)
                    prec_arg,  #235 (line in Coconut source)
                    conv,  #236 (line in Coconut source)
                    next_arg())  #237 (line in Coconut source)



        if _coconut_match_check_2 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




_missing = sentinel("_missing")  #241 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #244 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #249 (line in Coconut source)
    arg_iter = iter(args)  #250 (line in Coconut source)

    def next_arg() -> T.Any:  #252 (line in Coconut source)
        arg = next(arg_iter, _missing)  #253 (line in Coconut source)
        if arg is _missing:  #254 (line in Coconut source)
            errorMissingArgument()  #255 (line in Coconut source)
        return arg  #256 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, lambda: {"T": lambda: T})  #252 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #258 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #259 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #260 (line in Coconut source)
    tail = fmt[starts[-1]:]  #261 (line in Coconut source)
    if "%" in tail:  #262 (line in Coconut source)
        errorShortFormat()  #263 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #264 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #265 (line in Coconut source)
        errorShortFormat()  #266 (line in Coconut source)
    return "".join((lit + f for lit, f in zip(literals, formatted))) + tail  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #244 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #270 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(stdout, printfString(fmt, *args), "printf"))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #278 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, printfString(fmt, *args), "hPrintf"))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def formatArg(x: T.Any, fmt: FieldFormat) -> str:  #285 (line in Coconut source)
    """
    formatArg :: PrintfArg a => a -> FieldFormatter
    -- x formatted as printf would with that specifier
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_format_one)(  #290 (line in Coconut source)
        fmt.fmtFlags,  #291 (line in Coconut source)
        _from_maybe(fmt.fmtWidth),  #292 (line in Coconut source)
        _from_maybe(fmt.fmtPrecision),  #293 (line in Coconut source)
        fmt.fmtChar,  #294 (line in Coconut source)
        x)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatArg)  #285 (line in Coconut source)


def _from_maybe(x: Maybe[int]) -> _coconut.typing.Optional[int]:  #299 (line in Coconut source)
    return x.x if (isinstance)(x, Just) else None  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #299 (line in Coconut source)


formatString = formatArg  #302 (line in Coconut source)
formatChar = formatArg  #303 (line in Coconut source)
formatInt = formatArg  #304 (line in Coconut source)
formatInteger = formatArg  #305 (line in Coconut source)
formatRealFloat = formatArg  #306 (line in Coconut source)


def vFmt(char: str, fmt: FieldFormat) -> FieldFormat:  #309 (line in Coconut source)
    """
    vFmt :: Char -> FieldFormat -> FieldFormat
    -- fmt, with %v standing for %char
    """  #313 (line in Coconut source)
    return (  #314 (line in Coconut source)
        FieldFormat(fmt.fmtWidth, fmt.fmtPrecision, fmt.fmtFlags, char)  #315 (line in Coconut source)
        if fmt.fmtChar == "v"  #316 (line in Coconut source)
        else fmt)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vFmt)  #309 (line in Coconut source)


__all__ = [  #321 (line in Coconut source)
    "printf",  #322 (line in Coconut source)
    "printfString",  #323 (line in Coconut source)
    "hPrintf",  #324 (line in Coconut source)
    "PrintfArg",  #325 (line in Coconut source)
    "FieldFormat",  #326 (line in Coconut source)
    "formatArg",  #327 (line in Coconut source)
    "formatString",  #328 (line in Coconut source)
    "formatChar",  #329 (line in Coconut source)
    "formatInt",  #330 (line in Coconut source)
    "formatInteger",  #331 (line in Coconut source)
    "formatRealFloat",  #332 (line in Coconut source)
    "vFmt",  #333 (line in Coconut source)
    "FormatAdjustment",  #334 (line in Coconut source)
    "LeftAdjust",  #335 (line in Coconut source)
    "ZeroPad",  #336 (line in Coconut source)
    "FormatSign",  #337 (line in Coconut source)
    "SignPlus",  #338 (line in Coconut source)
    "SignSpace",  #339 (line in Coconut source)
    "perror",  #340 (line in Coconut source)
    "errorBadFormat",  #341 (line in Coconut source)
    "errorShortFormat",  #342 (line in Coconut source)
    "errorMissingArgument",  #343 (line in Coconut source)
    "errorBadArgument"]  #344 (line in Coconut source)
