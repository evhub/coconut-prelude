#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39934cbc

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #110 (line in Coconut source)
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
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #111 (line in Coconut source)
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
                if (_coconut.isinstance)(_coconut_match_temp_2, int):  #112 (line in Coconut source)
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
    FormatAdjustment: _coconut.typing.TypeAlias = LeftAdjust | ZeroPad  #119 (line in Coconut source)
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
    FormatSign: _coconut.typing.TypeAlias = SignPlus | SignSpace  #127 (line in Coconut source)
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
        if "-" in self.fmtFlags:  #151 (line in Coconut source)
            return _coconut_tail_call_of(Just)(LeftAdjust())  #150 (line in Coconut source)
        if "0" in self.fmtFlags:  #153 (line in Coconut source)
            return _coconut_tail_call_of(Just)(ZeroPad())  #152 (line in Coconut source)
        return nothing  #154 (line in Coconut source)


    @property  #157 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def fmtSign(self) -> Maybe[FormatSign]:  #158 (line in Coconut source)
        if "+" in self.fmtFlags:  #160 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignPlus())  #159 (line in Coconut source)
        if " " in self.fmtFlags:  #162 (line in Coconut source)
            return _coconut_tail_call_of(Just)(SignSpace())  #161 (line in Coconut source)
        return nothing  #163 (line in Coconut source)


    @property  #166 (line in Coconut source)
    def fmtAlternate(self) -> bool:  #167 (line in Coconut source)
        return "#" in self.fmtFlags  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmtWidth', 'fmtPrecision', 'fmtFlags', 'fmtChar'))  #167 (line in Coconut source)

class PrintfArg(T.Protocol):  #170 (line in Coconut source)
    """
    class PrintfArg a where
        formatArg :: a -> FieldFormatter
    -- how printf formats a type: __formatArg__ gets the FieldFormat and
    --  returns the string (usually by passing it on to formatArg with
    --  something printf can format already)
    """  #177 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat, /) -> str:  #178 (line in Coconut source)
        ...  #178 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #178 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #178 (line in Coconut source)

if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _format_one(flags: str, width: _coconut.typing.Optional[int], prec: _coconut.typing.Optional[int], conv: str, arg: T.Any) -> str:  #181 (line in Coconut source)

        _coconut_case_arg_3 = arg  #183 (line in Coconut source)
        if (defines)(_coconut_case_arg_3, "__formatArg__"):  #183 (line in Coconut source)
            return method(_coconut_case_arg_3, "__formatArg__")(  #184 (line in Coconut source)
                FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #185 (line in Coconut source)
        if conv == "v":  #187 (line in Coconut source)
            _coconut_case_arg_4 = _coconut_sentinel  #187 (line in Coconut source)
            return _format_one(  #187 (line in Coconut source)
                flags, width, prec, _default_conv(_coconut_case_arg_4), _coconut_case_arg_4)  #188 (line in Coconut source)
        if conv == "c":  #190 (line in Coconut source)
            _coconut_case_arg_5 = _coconut_sentinel  #190 (line in Coconut source)
            return _pad("", "", str(_coconut_case_arg_5), width, "-" in flags, False)  #190 (line in Coconut source)
        if conv == "s":  #191 (line in Coconut source)
            _coconut_case_arg_6 = _coconut_sentinel  #191 (line in Coconut source)
            text = _coconut_case_arg_6 if (_coconut.isinstance)(_coconut_case_arg_6, str) else show(_coconut_case_arg_6)  #192 (line in Coconut source)
            return _pad(  #193 (line in Coconut source)
                "", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #194 (line in Coconut source)
        _coconut_case_item_1 = arg  #196 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            _coconut_case_arg_7 = _coconut_sentinel  #196 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #196 (line in Coconut source)
            if conv in "diuxXob":  #196 (line in Coconut source)
                prefix, digits = _int_body(conv, "#" in flags, _coconut_case_arg_7, prec)  #197 (line in Coconut source)
                sign = "-" if _coconut_case_arg_7 < 0 else _sign_flag(flags) if conv in "di" else ""  #198 (line in Coconut source)
                return _pad(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #199 (line in Coconut source)
        _coconut_case_item_2 = arg  #200 (line in Coconut source)
        if _coconut.bool():  #200 (line in Coconut source)
            _coconut_case_arg_8 = _coconut_sentinel  #200 (line in Coconut source)
            if conv in "eEfFgG":  #200 (line in Coconut source)
                x = float(_coconut_case_arg_8)  #201 (line in Coconut source)
                float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #202 (line in Coconut source)
                return _pad(  #203 (line in Coconut source)
                    float_sign,  #204 (line in Coconut source)
                    "",  #205 (line in Coconut source)
                    _float_body(conv, "#" in flags, x, prec),  #206 (line in Coconut source)
                    width,  #207 (line in Coconut source)
                    "-" in flags,  #208 (line in Coconut source)
                    "0" in flags and x == x)  #209 (line in Coconut source)
        errorBadFormat(conv)  #212 (line in Coconut source)


        #: the flags, width, precision, and conversion of a format specifier
        return None  #211 (line in Coconut source)
else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 flags, width, prec, conv, arg', {"flags": 'str', "width": '_coconut.typing.Optional[int]', "prec": '_coconut.typing.Optional[int]', "conv": 'str', "arg": 'T.Any', "return": 'str'})  #181 (line in Coconut source)
    def _format_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #181 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #181 (line in Coconut source)
        while True:  #181 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #181 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
            if not _coconut_match_check_1:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #183 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #183 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #183 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #183 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #183 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_3  #183 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_4  #183 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_5  #183 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_6  #183 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
                if _coconut_match_check_1:  #183 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #183 (line in Coconut source)
                    width = _coconut_match_set_name_width  #183 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #183 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #183 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #183 (line in Coconut source)
                    if (defines)(arg, "__formatArg__"):  #183 (line in Coconut source)

                        return _coconut_tail_call_of(method(arg, "__formatArg__"))(  #184 (line in Coconut source)
                            FieldFormat(_maybe(width), _maybe(prec), flags, conv))  #185 (line in Coconut source)
                    else:  #183 (line in Coconut source)
                        _coconut_match_check_1 = False  #183 (line in Coconut source)

            if not _coconut_match_check_1:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                    if _coconut_match_args[3] == "v":  #187 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #187 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #187 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #187 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_8  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #187 (line in Coconut source)
                    width = _coconut_match_set_name_width  #187 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #187 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #187 (line in Coconut source)

                    try:  #187 (line in Coconut source)
                        _coconut_tre_check_0 = _format_one is _coconut_recursive_func_0  #187 (line in Coconut source)
                    except _coconut.NameError:  #187 (line in Coconut source)
                        _coconut_tre_check_0 = False  #187 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #187 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #187 (line in Coconut source)
                            flags, width, prec, _default_conv(arg), arg)  #188 (line in Coconut source)
                        continue  #187 (line in Coconut source)
                    else:  #187 (line in Coconut source)
                        return _coconut_tail_call_of(_format_one)(  #187 (line in Coconut source)
                            flags, width, prec, _default_conv(arg), arg)  #188 (line in Coconut source)


            if not _coconut_match_check_1:  #190 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                    if _coconut_match_args[3] == "c":  #190 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #190 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #190 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #190 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
                if _coconut_match_check_1:  #190 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #190 (line in Coconut source)
                    width = _coconut_match_set_name_width  #190 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_pad)("", "", str(arg), width, "-" in flags, False)  #190 (line in Coconut source)

            if not _coconut_match_check_1:  #191 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("flags" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                    if _coconut_match_args[3] == "s":  #191 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_args[0]  #191 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_args[1]  #191 (line in Coconut source)
                        _coconut_match_set_name_prec = _coconut_match_args[2]  #191 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #191 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_10  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
                if _coconut_match_check_1:  #191 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #191 (line in Coconut source)
                    width = _coconut_match_set_name_width  #191 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #191 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #191 (line in Coconut source)

                    text = arg if (_coconut.isinstance)(arg, str) else show(arg)  #192 (line in Coconut source)
                    return _coconut_tail_call_of(_pad)(  #193 (line in Coconut source)
                        "", "", text[:prec] if prec is not None else text, width, "-" in flags, False)  #194 (line in Coconut source)

            if not _coconut_match_check_1:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #196 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #196 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #196 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #196 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #196 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_11  #196 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_12  #196 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_13  #196 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_14  #196 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_15, int):  #196 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_1 = True  #196 (line in Coconut source)
                if _coconut_match_check_1:  #196 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #196 (line in Coconut source)
                    width = _coconut_match_set_name_width  #196 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #196 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #196 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #196 (line in Coconut source)
                    if conv in "diuxXob":  #196 (line in Coconut source)

                        prefix, digits = _int_body(conv, "#" in flags, arg, prec)  #197 (line in Coconut source)
                        sign = "-" if arg < 0 else _sign_flag(flags) if conv in "di" else ""  #198 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(sign, prefix, digits, width, "-" in flags, "0" in flags and prec is None)  #199 (line in Coconut source)
                    else:  #196 (line in Coconut source)
                        _coconut_match_check_1 = False  #196 (line in Coconut source)

            if not _coconut_match_check_1:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("conv" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("arg" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #200 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #200 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prec")  #200 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("conv")  #200 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("arg")  #200 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_16  #200 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_17  #200 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_18  #200 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_19  #200 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_20, (int, float)):  #200 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_20  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_1 = True  #200 (line in Coconut source)
                if _coconut_match_check_1:  #200 (line in Coconut source)
                    flags = _coconut_match_set_name_flags  #200 (line in Coconut source)
                    width = _coconut_match_set_name_width  #200 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #200 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #200 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #200 (line in Coconut source)
                    if conv in "eEfFgG":  #200 (line in Coconut source)

                        x = float(arg)  #201 (line in Coconut source)
                        float_sign = "-" if x < 0 or str(x).startswith("-") else _sign_flag(flags)  #202 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #203 (line in Coconut source)
                            float_sign,  #204 (line in Coconut source)
                            "",  #205 (line in Coconut source)
                            _float_body(conv, "#" in flags, x, prec),  #206 (line in Coconut source)
                            width,  #207 (line in Coconut source)
                            "-" in flags,  #208 (line in Coconut source)
                            "0" in flags and x == x)  #209 (line in Coconut source)
                    else:  #200 (line in Coconut source)
                        _coconut_match_check_1 = False  #200 (line in Coconut source)

            if not _coconut_match_check_1:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("conv" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_args[3]  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    conv = _coconut_match_set_name_conv  #211 (line in Coconut source)

                    errorBadFormat(conv)  #212 (line in Coconut source)




            if _coconut_match_check_1 is False:  #181 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_one', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
            return None  #181 (line in Coconut source)

    _coconut_recursive_func_0 = _format_one  #181 (line in Coconut source)



if TYPE_CHECKING:  #216 (line in Coconut source)
    _Spec = _coconut.TypeAliasType("_Spec", '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])')  # type: _coconut.typing.TypeAlias  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    _Spec = _coconut_type_alias('_Spec', '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], _coconut.typing.Optional[str], str])', _coconut.globals())  #216 (line in Coconut source)



if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def _format_spec(spec: _Spec, next_arg: _coconut.typing.Callable[[], T.Any]) -> str:  #219 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #219 (line in Coconut source)
            if _coconut.isinstance(spec, _coconut.tuple) and _coconut.len(spec) == 4:  #219 (line in Coconut source)
                pass  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(spec, spec if not _coconut.isinstance(spec, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #219 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((spec,)))  #221 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.abc.Sequence) and not _coconut.isinstance(spec, (_coconut.str, _coconut.bytes)) and _coconut.len(spec) == 4 and _coconut.bool():  #221 (line in Coconut source)
            _coconut_case_item_3 = spec[3]  # pyright: ignore[reportGeneralTypeIssues]  #221 (line in Coconut source)
            assert _coconut_case_item_3 == "%"  #221 (line in Coconut source)
            return "%"  #221 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((spec,)))  #222 (line in Coconut source)
        if _coconut.isinstance(spec, _coconut.abc.Sequence) and not _coconut.isinstance(spec, (_coconut.str, _coconut.bytes)) and _coconut.len(spec) == 4:  #222 (line in Coconut source)
            flags = spec[0]  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            width_s = spec[1]  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            prec_s = spec[2]  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            conv = spec[3]  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #223 (line in Coconut source)
            prec_arg = (  #224 (line in Coconut source)
                next_arg()  #225 (line in Coconut source)
                if prec_s == "*"  #226 (line in Coconut source)
                else (int(prec_s) if prec_s else (0 if prec_s == "" else None)))  #227 (line in Coconut source)
            neg_width = width_arg is not None and width_arg < 0  #229 (line in Coconut source)
            return _format_one(  #230 (line in Coconut source)
                flags + ("-" if neg_width else ""),  #231 (line in Coconut source)
                abs(width_arg) if width_arg is not None else None,  #232 (line in Coconut source)
                prec_arg,  #233 (line in Coconut source)
                conv,  #234 (line in Coconut source)
                next_arg())  #235 (line in Coconut source)


        raise _coconut.NotImplementedError  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('1 spec, next_arg', {"spec": '_Spec', "next_arg": '_coconut.typing.Callable[[], T.Any]', "return": 'str'})  #219 (line in Coconut source)
    def _format_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if not _coconut_match_check_2:  #221 (line in Coconut source)
            if _coconut_match_args_len == 2:  #221 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #221 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 4) and (_coconut_match_temp_21[3] == "%"):  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #221 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _, _, "%"), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)

                return "%"  #221 (line in Coconut source)

        if not _coconut_match_check_2:  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("next_arg" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("next_arg")  #222 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 4):  #222 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_22[0]  #222 (line in Coconut source)
                    _coconut_match_set_name_width_s = _coconut_match_temp_22[1]  #222 (line in Coconut source)
                    _coconut_match_set_name_prec_s = _coconut_match_temp_22[2]  #222 (line in Coconut source)
                    _coconut_match_set_name_conv = _coconut_match_temp_22[3]  #222 (line in Coconut source)
                    _coconut_match_set_name_next_arg = _coconut_match_temp_23  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_match_check_2:  #222 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #222 (line in Coconut source)
                width_s = _coconut_match_set_name_width_s  #222 (line in Coconut source)
                prec_s = _coconut_match_set_name_prec_s  #222 (line in Coconut source)
                conv = _coconut_match_set_name_conv  #222 (line in Coconut source)
                next_arg = _coconut_match_set_name_next_arg  #222 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #222 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((flags, width_s, prec_s, conv), next_arg)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)

                width_arg = next_arg() if width_s == "*" else (int(width_s) if width_s else None)  #223 (line in Coconut source)
                prec_arg = (  #224 (line in Coconut source)
                    next_arg()  #225 (line in Coconut source)
                    if prec_s == "*"  #226 (line in Coconut source)
                    else (int(prec_s) if prec_s else (0 if prec_s == "" else None)))  #227 (line in Coconut source)
                neg_width = width_arg is not None and width_arg < 0  #229 (line in Coconut source)
                return _coconut_tail_call_of(_format_one)(  #230 (line in Coconut source)
                    flags + ("-" if neg_width else ""),  #231 (line in Coconut source)
                    abs(width_arg) if width_arg is not None else None,  #232 (line in Coconut source)
                    prec_arg,  #233 (line in Coconut source)
                    conv,  #234 (line in Coconut source)
                    next_arg())  #235 (line in Coconut source)



        if _coconut_match_check_2 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_spec', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




_missing = sentinel("_missing")  #239 (line in Coconut source)


def printfString(fmt: str, *args: T.Any) -> str:  #242 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = String
    -- e.g. printfString("%5.2f|%-4d|%s", 3.14159, 42, "hi") ==
    --  " 3.14|42  |hi"
    """  #247 (line in Coconut source)
    arg_iter = iter(args)  #248 (line in Coconut source)

    def next_arg() -> T.Any:  #250 (line in Coconut source)
        arg = next(arg_iter, _missing)  #251 (line in Coconut source)
        if arg is _missing:  #252 (line in Coconut source)
            errorMissingArgument()  #253 (line in Coconut source)
        return arg  #254 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_arg, None, lambda: {"T": lambda: T})  #250 (line in Coconut source)


    matches = list(_spec_re.finditer(fmt))  #256 (line in Coconut source)
    starts = [0,] + [m.end() for m in matches]  #257 (line in Coconut source)
    literals = [fmt[start:m.start()] for start, m in zip(starts, matches)]  #258 (line in Coconut source)
    tail = fmt[starts[-1]:]  #259 (line in Coconut source)
    if "%" in tail:  #260 (line in Coconut source)
        errorShortFormat()  #261 (line in Coconut source)
    formatted = [_format_spec(T.cast(_Spec, m.groups()), next_arg) for m in matches]  #262 (line in Coconut source)
    if next(arg_iter, _missing) is not _missing:  #263 (line in Coconut source)
        errorShortFormat()  #264 (line in Coconut source)
    return "".join([lit + f for lit, f in zip(literals, formatted)]) + tail  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printfString)  #242 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def printf(fmt: str, *args: T.Any) -> IO[Unit]:  #268 (line in Coconut source)
    """
    printf :: PrintfType r => String -> r  -- at r = IO ()
    -- an IO action that prints the formatted string (with no newline)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(stdout, printfString(fmt, *args), "printf"))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printf)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def hPrintf(handle: T.Any, fmt: str, *args: T.Any) -> IO[Unit]:  #276 (line in Coconut source)
    """
    hPrintf :: HPrintfType r => Handle -> String -> r
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(handle, printfString(fmt, *args), "hPrintf"))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPrintf)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def formatArg(x: T.Any, fmt: FieldFormat) -> str:  #283 (line in Coconut source)
    """
    formatArg :: PrintfArg a => a -> FieldFormatter
    -- x formatted as printf would with that specifier
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_format_one)(  #288 (line in Coconut source)
        fmt.fmtFlags,  #289 (line in Coconut source)
        _from_maybe(fmt.fmtWidth),  #290 (line in Coconut source)
        _from_maybe(fmt.fmtPrecision),  #291 (line in Coconut source)
        fmt.fmtChar,  #292 (line in Coconut source)
        x)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatArg)  #283 (line in Coconut source)


def _from_maybe(x: Maybe[int]) -> _coconut.typing.Optional[int]:  #297 (line in Coconut source)
    return x.x if (isinstance)(x, Just) else None  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #297 (line in Coconut source)


formatString = formatArg  #300 (line in Coconut source)
formatChar = formatArg  #301 (line in Coconut source)
formatInt = formatArg  #302 (line in Coconut source)
formatInteger = formatArg  #303 (line in Coconut source)
formatRealFloat = formatArg  #304 (line in Coconut source)


def vFmt(char: str, fmt: FieldFormat) -> FieldFormat:  #307 (line in Coconut source)
    """
    vFmt :: Char -> FieldFormat -> FieldFormat
    -- fmt, with %v standing for %char
    """  #311 (line in Coconut source)
    return (  #312 (line in Coconut source)
        FieldFormat(fmt.fmtWidth, fmt.fmtPrecision, fmt.fmtFlags, char)  #313 (line in Coconut source)
        if fmt.fmtChar == "v"  #314 (line in Coconut source)
        else fmt)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vFmt)  #307 (line in Coconut source)


__all__ = [  #319 (line in Coconut source)
    "printf",  #320 (line in Coconut source)
    "printfString",  #321 (line in Coconut source)
    "hPrintf",  #322 (line in Coconut source)
    "PrintfArg",  #323 (line in Coconut source)
    "FieldFormat",  #324 (line in Coconut source)
    "formatArg",  #325 (line in Coconut source)
    "formatString",  #326 (line in Coconut source)
    "formatChar",  #327 (line in Coconut source)
    "formatInt",  #328 (line in Coconut source)
    "formatInteger",  #329 (line in Coconut source)
    "formatRealFloat",  #330 (line in Coconut source)
    "vFmt",  #331 (line in Coconut source)
    "FormatAdjustment",  #332 (line in Coconut source)
    "LeftAdjust",  #333 (line in Coconut source)
    "ZeroPad",  #334 (line in Coconut source)
    "FormatSign",  #335 (line in Coconut source)
    "SignPlus",  #336 (line in Coconut source)
    "SignSpace",  #337 (line in Coconut source)
    "perror",  #338 (line in Coconut source)
    "errorBadFormat",  #339 (line in Coconut source)
    "errorShortFormat",  #340 (line in Coconut source)
    "errorMissingArgument",  #341 (line in Coconut source)
    "errorBadArgument"]  #342 (line in Coconut source)
