#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd71bbb6b

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Formatting/Formatters.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting.Formatters: formats for one value.

This module is meant to be imported qualified, since many of its names are
Python's too (or import the ones you need from it with a backslash:
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.enum import fromEnum  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.Data.Scientific import FPFormat  #13 (line in Coconut source)
from prelude.Data.Scientific import Generic  #13 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #13 (line in Coconut source)
from prelude.Formatting.Buildable import build as _build  #14 (line in Coconut source)
from prelude.Formatting.Internal import _Int  #15 (line in Coconut source)
from prelude.Formatting.Internal import Format  #15 (line in Coconut source)
from prelude.Formatting.Internal import format  #15 (line in Coconut source)
from prelude.Formatting.Internal import later  #15 (line in Coconut source)
from prelude.Formatting.Internal import now  #15 (line in Coconut source)
from prelude.Numeric import showFFloat  #16 (line in Coconut source)
from prelude.Data import Text  #17 (line in Coconut source)


_int = int  #20 (line in Coconut source)
_to_float = float  #21 (line in Coconut source)


# Text:

#: text :: Format r (Text -> r)
#: -- a str (as string and stext are)
text = later(ident)  #28 (line in Coconut source)

#: stext :: Format r (Strict.Text -> r)
stext = text  #31 (line in Coconut source)

#: string :: Format r (String -> r)
string = text  #34 (line in Coconut source)

#: builder :: Format r (Builder -> r)
builder = text  #37 (line in Coconut source)

#: char :: Format r (Char -> r)
char = text  #40 (line in Coconut source)

#: shown :: Show a => Format r (a -> r)
#: -- in Haskell's syntax
shown = later(show)  #44 (line in Coconut source)

#: build :: Buildable a => Format r (a -> r)
#: -- for a value of any type (see Formatting.Buildable)
build = later(_build)  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def fconst(x: str) -> Format:  #51 (line in Coconut source)
    """
    fconst :: Builder -> Format r (a -> r)
    -- the same text, whatever its argument is
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(later)(const(x))  #56 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fconst)  #51 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def base(b: _Int) -> Format:  #62 (line in Coconut source)
    """
    base :: Integral a => Int -> Format r (a -> r)
    -- digits in any base up to 36
    """  #66 (line in Coconut source)
    if b not in range(2, 37):  #67 (line in Coconut source)
        error(f"base: Invalid base {b}")  #68 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(_in_base, b))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(base)  #62 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    def _in_base(b: _Int, n: _Int) -> str:  #72 (line in Coconut source)
        """A number's digits in a base."""  #72 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_match_params('0 b, n', {"b": '_Int', "n": '_Int', "return": 'str'})  #72 (line in Coconut source)
    def _in_base(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """A number's digits in a base."""  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #72 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #75 (line in Coconut source)
                b = _coconut_sentinel  #75 (line in Coconut source)
                n = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #75 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0  #75 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                b = _coconut_match_set_name_b  #75 (line in Coconut source)
                n = _coconut_match_set_name_n  #75 (line in Coconut source)
                if n < 0:  #75 (line in Coconut source)

                    return "-" + _in_base(b, -n)  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #76 (line in Coconut source)
                b = _coconut_sentinel  #76 (line in Coconut source)
                n = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #76 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #76 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #76 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                b = _coconut_match_set_name_b  #76 (line in Coconut source)
                n = _coconut_match_set_name_n  #76 (line in Coconut source)
                if n < b:  #76 (line in Coconut source)

                    return _digits[n]  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #77 (line in Coconut source)
                b = _coconut_sentinel  #77 (line in Coconut source)
                n = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #77 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4  #77 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                b = _coconut_match_set_name_b  #77 (line in Coconut source)
                n = _coconut_match_set_name_n  #77 (line in Coconut source)

                return "".join(reversed([_digits[rest % b] for rest in _quotients(b, n)]))  #77 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_base:', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




_digits: str = "0123456789abcdefghijklmnopqrstuvwxyz"  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


def _quotients(b: _Int, n: _Int) -> _coconut.typing.Iterable[_Int]:  #83 (line in Coconut source)
    return takewhile(_coconut_partial((_coconut.operator.ne), 0), iterate(((lambda _: _ // b) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ // b)), n))  #83 (line in Coconut source)


#: int :: Integral a => Format r (a -> r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotients)  #83 (line in Coconut source)


int = later(lambda n: str(_int(n)))  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _fixed(places: _Int, x: T.Any) -> str:  #90 (line in Coconut source)
    return _coconut_tail_call_of(showFFloat(Just(places), _to_float(x)))("")  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _shortest(x: T.Any) -> str:  #93 (line in Coconut source)
    if x == _int(x):  #93 (line in Coconut source)
        return str(_int(x))  #93 (line in Coconut source)
    return _coconut_tail_call_of(showFFloat(nothing, _to_float(x)))("")  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def fixed(places: _Int) -> Format:  #96 (line in Coconut source)
    """
    fixed :: Real a => Int -> Format r (a -> r)
    -- with that many digits after the decimal point
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(_fixed, places))  #101 (line in Coconut source)


#: shortest :: Real a => Format r (a -> r)
#: -- the fewest digits that are only this number, never with an exponent
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #96 (line in Coconut source)


shortest = later(_shortest)  #106 (line in Coconut source)

#: float :: Real a => Format r (a -> r)
float = shortest  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def scifmt(fmt: FPFormat, places: Maybe[_Int]) -> Format:  #112 (line in Coconut source)
    """scifmt :: FPFormat -> Maybe Int -> Format r (Scientific -> r)"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(formatScientific, fmt, places))  #114 (line in Coconut source)


#: sci :: Format r (Scientific -> r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scifmt)  #112 (line in Coconut source)


sci = scifmt(Generic(), nothing)  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def groupInt(size: _Int, separator: str) -> Format:  #121 (line in Coconut source)
    """
    groupInt :: (Buildable n, Integral n) => Int -> Char -> Format r (n -> r)
    -- digits in groups of that many, with something between them
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(_grouped, size, separator))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupInt)  #121 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _grouped(size: _Int, separator: str, n: _Int) -> str:  #129 (line in Coconut source)
        """A number, with its digits in groups."""  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('0 size, separator, n', {"size": '_Int', "separator": 'str', "n": '_Int', "return": 'str'})  #129 (line in Coconut source)
    def _grouped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """A number, with its digits in groups."""  #129 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #132 (line in Coconut source)
                n = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #132 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #132 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                n = _coconut_match_set_name_n  #132 (line in Coconut source)

                return str(n)  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #133 (line in Coconut source)
                size = _coconut_sentinel  #133 (line in Coconut source)
                separator = _coconut_sentinel  #133 (line in Coconut source)
                n = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("separator" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("size")  #133 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("separator")  #133 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #133 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_7  #133 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_match_temp_8  #133 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_9  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                size = _coconut_match_set_name_size  #133 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #133 (line in Coconut source)
                n = _coconut_match_set_name_n  #133 (line in Coconut source)
                if n < 0:  #133 (line in Coconut source)

                    return "-" + _grouped(size, separator, -n)  #133 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_1 = False  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #134 (line in Coconut source)
                size = _coconut_sentinel  #134 (line in Coconut source)
                separator = _coconut_sentinel  #134 (line in Coconut source)
                n = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("separator" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("size")  #134 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("separator")  #134 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #134 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_10  #134 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_match_temp_11  #134 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_12  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                size = _coconut_match_set_name_size  #134 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #134 (line in Coconut source)
                n = _coconut_match_set_name_n  #134 (line in Coconut source)

                return (((separator[::-1].join)(  #136 (line in Coconut source)
                    Text.chunksOf(size, str(n)[::-1])))[_coconut.slice(None, None,  #135 (line in Coconut source)
                    -1)])  #137 (line in Coconut source)


#: commas :: (Buildable n, Integral n) => Format r (n -> r)
#: -- 1,234,567

        if _coconut_match_check_1 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grouped:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




commas = groupInt(3, ",")  #143 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _ordinal(n: _Int) -> str:  #146 (line in Coconut source)
        """The ending of a number that's a place in an order."""  #146 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_Int', "return": 'str'})  #147 (line in Coconut source)
    def _ordinal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """The ending of a number that's a place in an order."""  #146 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #146 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #149 (line in Coconut source)
                n = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #149 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                n = _coconut_match_set_name_n  #149 (line in Coconut source)
                if 3 < n % 100 < 21:  #149 (line in Coconut source)

                    return "th"  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_2 = False  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #150 (line in Coconut source)
                n = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #150 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_14  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                n = _coconut_match_set_name_n  #150 (line in Coconut source)

                return _coconut_tail_call_of({1: "st", 2: "nd", 3: "rd"}.get)(n % 10, "th")  #150 (line in Coconut source)


#: ords :: Integral n => Format r (n -> r)
#: -- 1st, 2nd, 3rd, 4th

        if _coconut_match_check_2 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ordinal:', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




ords = later(lambda n: str(n) + _ordinal(n))  #155 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def plural(one: str, other: str) -> Format:  #158 (line in Coconut source)
    """
    plural :: (Num a, Eq a) => Text -> Text -> Format r (a -> r)
    -- the first for 1, and the second for any other number
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(later)(lambda n: one if n == 1 else other)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #158 (line in Coconut source)


def _from_enum(x: T.Any) -> str:  #166 (line in Coconut source)
    return str(fromEnum(x))  #166 (line in Coconut source)


#: asInt :: Enum a => Format r (a -> r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_enum)  #166 (line in Coconut source)


asInt = later(_from_enum)  #170 (line in Coconut source)

#: bin :: Integral a => Format r (a -> r)
bin = base(2)  #173 (line in Coconut source)

#: oct :: Integral a => Format r (a -> r)
oct = base(8)  #176 (line in Coconut source)

#: hex :: Integral a => Format r (a -> r)
hex = base(16)  #179 (line in Coconut source)

#: prefixBin :: Integral a => Format r (a -> r)
prefixBin = now("0b") % bin  #182 (line in Coconut source)

#: prefixOct :: Integral a => Format r (a -> r)
prefixOct = now("0o") % oct  #185 (line in Coconut source)

#: prefixHex :: Integral a => Format r (a -> r)
prefixHex = now("0x") % hex  #188 (line in Coconut source)


_sizes: _coconut.typing.Sequence[str] = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def bytes(decimal: Format) -> Format:  #194 (line in Coconut source)
    """
    bytes :: (Ord f, Integral a, Fractional f) => Format Builder (f -> Builder) -> Format r (a -> r)
    -- a number of bytes, in the largest unit that fits, whose number is
    --  written with the given format: bytes(fixed(2)) makes 1.15GB
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(_bytes, decimal))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bytes)  #194 (line in Coconut source)


def _bytes(decimal: Format, n: _Int) -> str:  #203 (line in Coconut source)
    unit = sum((1 for k in range(1, len(_sizes)) if abs(n) >= 1024**k))  #204 (line in Coconut source)
    return format(decimal, n / 1024**unit) + _sizes[unit]  #205 (line in Coconut source)


# Widths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def left(width: _Int, pad: str) -> Format:  #211 (line in Coconut source)
    """
    left :: Buildable a => Int -> Char -> Format r (a -> r)
    -- padded at its left
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_build, (_coconut_partial(Text.justifyRight, width, pad), 0, False)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def right(width: _Int, pad: str) -> Format:  #219 (line in Coconut source)
    """
    right :: Buildable a => Int -> Char -> Format r (a -> r)
    -- padded at its right
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_build, (_coconut_partial(Text.justifyLeft, width, pad), 0, False)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def center(width: _Int, pad: str) -> Format:  #227 (line in Coconut source)
    """center :: Buildable a => Int -> Char -> Format r (a -> r)"""  #228 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_build, (_coconut_partial(Text.center, width, pad), 0, False)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #227 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def fitLeft(width: _Int) -> Format:  #232 (line in Coconut source)
    """
    fitLeft :: Buildable a => Int -> Format r (a -> r)
    -- no more than that many of its first characters
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_build, (_coconut.operator.itemgetter((_coconut.slice(None, width))), 0, False)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitLeft)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def fitRight(width: _Int) -> Format:  #240 (line in Coconut source)
    """
    fitRight :: Buildable a => Int -> Format r (a -> r)
    -- no more than that many of its last characters
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_build, (_coconut_partial(Text.takeEnd, width), 0, False)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitRight)  #240 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "text",  #249 (line in Coconut source)
    "stext",  #250 (line in Coconut source)
    "string",  #251 (line in Coconut source)
    "builder",  #252 (line in Coconut source)
    "char",  #253 (line in Coconut source)
    "shown",  #254 (line in Coconut source)
    "build",  #255 (line in Coconut source)
    "fconst",  #256 (line in Coconut source)
    "base",  #257 (line in Coconut source)
    "int",  #258 (line in Coconut source)
    "fixed",  #259 (line in Coconut source)
    "shortest",  #260 (line in Coconut source)
    "float",  #261 (line in Coconut source)
    "scifmt",  #262 (line in Coconut source)
    "sci",  #263 (line in Coconut source)
    "groupInt",  #264 (line in Coconut source)
    "commas",  #265 (line in Coconut source)
    "ords",  #266 (line in Coconut source)
    "plural",  #267 (line in Coconut source)
    "asInt",  #268 (line in Coconut source)
    "bin",  #269 (line in Coconut source)
    "oct",  #270 (line in Coconut source)
    "hex",  #271 (line in Coconut source)
    "prefixBin",  #272 (line in Coconut source)
    "prefixOct",  #273 (line in Coconut source)
    "prefixHex",  #274 (line in Coconut source)
    "bytes",  #275 (line in Coconut source)
    "left",  #276 (line in Coconut source)
    "right",  #277 (line in Coconut source)
    "center",  #278 (line in Coconut source)
    "fitLeft",  #279 (line in Coconut source)
    "fitRight"]  #280 (line in Coconut source)
