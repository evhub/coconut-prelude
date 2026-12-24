#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b57baa8

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/Numeric/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Lens: isos and prisms for numbers.

    "ff" ^? hex_ == Just(255)
    5 |> adding(2) *~ 10 == 68
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
import string as _string  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #12 (line in Coconut source)
from prelude.Control.Lens.Iso import involuted  #12 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #14 (line in Coconut source)


_DIGITS = _string.digits + _string.ascii_lowercase  #17 (line in Coconut source)


def _show_base(n: int, x: int) -> str:  #20 (line in Coconut source)
    _coconut_where_digits_0 = unfold(lambda rest: (_DIGITS[rest % n], rest // n) if rest else None, abs(x))  #22 (line in Coconut source)


    return ("-" if x < 0 else "") + ("".join(_coconut_where_digits_0)[::-1] or "0")  #21 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_base)  #20 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _read_base(n: int, s: str) -> Maybe[int]:  #25 (line in Coconut source)
# (int would also allow spaces, underscores, a plus sign, and prefixes such as 0x)
    _coconut_where_digits_1 = s.removeprefix("-").lower()  #28 (line in Coconut source)


    if _coconut_where_digits_1 and all((c in _DIGITS[:n] for c in _coconut_where_digits_1)):  #27 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(s, n))  #27 (line in Coconut source)
    return nothing  #27 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_base)  #25 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def base(n: int) -> Prism:  #31 (line in Coconut source)
    """
    base :: Integral a => Int -> Prism' String a
    -- integers written in base n, from 2 to 36
    """  #35 (line in Coconut source)
    if not 2 <= n <= 36:  #36 (line in Coconut source)
        raise ValueError(f"base: Invalid base {n}")  #37 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(_coconut_partial(_show_base, n), _coconut_partial(_read_base, n))  #38 (line in Coconut source)


#: binary, octal, decimal, hex :: Integral a => Prism' String a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(base)  #31 (line in Coconut source)


binary: Prism = base(2)  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
octal: Prism = base(8)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
decimal: Prism = base(10)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
hex_: Prism = base(16)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: integral :: (Integral a, Integral b) => Prism Integer Integer a b
#: -- a number that's a whole number, as an int
integral: Prism = prism_(ident, lambda x: Just(int(x)) if x == int(x) else nothing)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: negated :: Num a => Iso' a a
negated: Iso = involuted(lambda x: -x)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


def _nonzero(name: str, n: T.Any) -> T.Any:  #55 (line in Coconut source)
    if n == 0:  #56 (line in Coconut source)
        raise ValueError(f"Numeric.Lens.{name}: argument 0")  #57 (line in Coconut source)
    return n  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #55 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def adding(n: T.Any) -> Iso:  #61 (line in Coconut source)
    """
    adding :: Num a => a -> Iso' a a
    -- n more than a number: 5 ^. adding(2) == 7
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(iso)((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())), (_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adding)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def subtracting(n: T.Any) -> Iso:  #69 (line in Coconut source)
    """
    subtracting :: Num a => a -> Iso' a a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(iso)((_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtracting)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def multiplying(n: T.Any) -> Iso:  #76 (line in Coconut source)
    """
    multiplying :: Fractional a => a -> Iso' a a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(iso)((_coconut_complex_partial(_coconut.operator.mul, {1: _nonzero("multiplying", n)}, 2, ())), (_coconut_complex_partial(_coconut.operator.truediv, {1: n}, 2, ())))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplying)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def dividing(n: T.Any) -> Iso:  #83 (line in Coconut source)
    """
    dividing :: Fractional a => a -> Iso' a a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(iso)((_coconut_complex_partial(_coconut.operator.truediv, {1: _nonzero("dividing", n)}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: n}, 2, ())))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dividing)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def exponentiating(n: T.Any) -> Iso:  #90 (line in Coconut source)
    """
    exponentiating :: Floating a => a -> Iso' a a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(iso)((_coconut_complex_partial(_coconut.operator.pow, {1: _nonzero("exponentiating", n)}, 2, ())), (_coconut_complex_partial(_coconut.operator.pow, {1: (1 / n)}, 2, ())))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentiating)  #90 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "_DIGITS",  #98 (line in Coconut source)
    "base",  #99 (line in Coconut source)
    "binary",  #100 (line in Coconut source)
    "octal",  #101 (line in Coconut source)
    "decimal",  #102 (line in Coconut source)
    "hex_",  #103 (line in Coconut source)
    "integral",  #104 (line in Coconut source)
    "negated",  #105 (line in Coconut source)
    "adding",  #106 (line in Coconut source)
    "subtracting",  #107 (line in Coconut source)
    "multiplying",  #108 (line in Coconut source)
    "dividing",  #109 (line in Coconut source)
    "exponentiating"]  #110 (line in Coconut source)
