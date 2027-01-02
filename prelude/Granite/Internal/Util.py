#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x563610cc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Util: numbers and labels.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import math  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Granite.Format import fixed  #9 (line in Coconut source)

#: eps :: Double
eps = 1e-12  #12 (line in Coconut source)


def clamp(low: T.Any, high: T.Any, x: T.Any) -> T.Any:  #15 (line in Coconut source)
    """
    clamp :: Ord a => a -> a -> a -> a
    """  #18 (line in Coconut source)
    return max(low, min(high, x))  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #15 (line in Coconut source)


def minimum_(xs: _coconut.typing.Sequence[float]) -> float:  #22 (line in Coconut source)
    """
    minimum' :: [Double] -> Double
    """  #25 (line in Coconut source)
    return min(xs, default=0)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #22 (line in Coconut source)


def maximum_(xs: _coconut.typing.Sequence[float]) -> float:  #29 (line in Coconut source)
    """
    maximum' :: [Double] -> Double
    """  #32 (line in Coconut source)
    return max(xs, default=1)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum_)  #29 (line in Coconut source)


def mod_(a: float, m: float) -> float:  #36 (line in Coconut source)
    """
    mod' :: Double -> Double -> Double
    """  #39 (line in Coconut source)
    return a - math.floor(a / m) * m  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod_)  #36 (line in Coconut source)


def angleWithin(angle: float, start: float, end: float) -> bool:  #43 (line in Coconut source)
    """
    angleWithin :: Double -> Double -> Double -> Bool
    """  #46 (line in Coconut source)
    return start <= angle <= end if end >= start else angle >= start or angle <= end  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(angleWithin)  #43 (line in Coconut source)


def quartiles(xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[float, float, float, float, float]):  #50 (line in Coconut source)
    """
    quartiles :: [Double] -> (Double, Double, Double, Double, Double)
    -- the least, the three quartiles, and the greatest (or just the mean, five
    --  times, of fewer than five)
    """  #55 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(xs)  #67 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #68 (line in Coconut source)
    _coconut_where_mean_0 = sum(xs) / _coconut_where_n_0 if _coconut_where_n_0 else 0  #69 (line in Coconut source)


    return ((_coconut_where_in_order_0[0], _coconut_where_in_order_0[_coconut_where_n_0 // 4], _coconut_where_in_order_0[_coconut_where_n_0 // 2], _coconut_where_in_order_0[3 * _coconut_where_n_0 // 4], _coconut_where_in_order_0[-1]) if  #56 (line in Coconut source)
        _coconut_where_n_0 >= 5  #64 (line in Coconut source)
        else (_coconut_where_mean_0, _coconut_where_mean_0, _coconut_where_mean_0, _coconut_where_mean_0, _coconut_where_mean_0))  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quartiles)  #50 (line in Coconut source)


def normalize(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]) -> T.List[(_coconut.typing.Tuple[str, float])]:  #72 (line in Coconut source)
    """
    normalize :: [(Text, Double)] -> [(Text, Double)]
    -- as parts of the whole
    """  #76 (line in Coconut source)
    _coconut_where_whole_0 = sum((abs(v) for _, v in xs)) + 1e-12  #78 (line in Coconut source)


    return [(name, max(0, v / _coconut_where_whole_0)) for name, v in xs]  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #72 (line in Coconut source)


def wcswidth(text: str) -> int:  #81 (line in Coconut source)
    """
    wcswidth :: Text -> Int
    -- how many characters a terminal shows, without the codes for colors
    """  #85 (line in Coconut source)
    return sum(  #86 (line in Coconut source)
        (len(part) if i == 0 else len(part.partition("m")[2])  #87 (line in Coconut source)
        for i, part in enumerate(text.split("\x1b["))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wcswidth)  #81 (line in Coconut source)


def ellipsisize(most: int, label: str) -> str:  #92 (line in Coconut source)
    """
    ellipsisize :: Int -> Text -> Text
    """  #95 (line in Coconut source)
    return (  #96 (line in Coconut source)
        ""  #97 (line in Coconut source)
        if most <= 0  #98 (line in Coconut source)
        else label[:most - 1] + "…"  #99 (line in Coconut source)
        if wcswidth(label) > most  #100 (line in Coconut source)
        else label)  #101 (line in Coconut source)


# how wide a character is, on average, by the size of the font
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ellipsisize)  #92 (line in Coconut source)


_ASPECT = 0.6  #106 (line in Coconut source)


def estLabelWidthPx(fontSize: float, text: str) -> float:  #109 (line in Coconut source)
    """
    estLabelWidthPx :: Double -> Text -> Double
    """  #112 (line in Coconut source)
    return wcswidth(text) * fontSize * _ASPECT  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(estLabelWidthPx)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def estMaxGlyphs(fontSize: float, limit: float) -> int:  #116 (line in Coconut source)
    """
    estMaxGlyphs :: Double -> Double -> Int
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(math.floor)(limit / (fontSize * _ASPECT))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(estMaxGlyphs)  #116 (line in Coconut source)


def truncatePx(fontSize: float, limit: float, full: str) -> (_coconut.typing.Tuple[str, Maybe[str]]):  #123 (line in Coconut source)
    """
    truncatePx :: Double -> Double -> Text -> (Text, Maybe Text)
    -- and the whole text, if it isn't all there
    """  #127 (line in Coconut source)
    return (  #128 (line in Coconut source)
        (full, nothing)  #129 (line in Coconut source)
        if estLabelWidthPx(fontSize, full) <= limit  #130 (line in Coconut source)
        else (ellipsisize(max(1, estMaxGlyphs(fontSize, limit)), full), Just(full)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncatePx)  #123 (line in Coconut source)


def justifyRight(n: int, s: str) -> str:  #135 (line in Coconut source)
    """
    justifyRight :: Int -> Text -> Text
    """  #138 (line in Coconut source)
    return " " * (n - wcswidth(s)) + s  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyRight)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def showD(d: float) -> str:  #142 (line in Coconut source)
    """
    showD :: Double -> Text
    -- a whole number, or one with two decimals
    """  #146 (line in Coconut source)
    if d == round(d):  #147 (line in Coconut source)
        return str(round(d))  #147 (line in Coconut source)
    return _coconut_tail_call_of(fixed)(2, d)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showD)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def escXml(text: str) -> str:  #150 (line in Coconut source)
    """
    escXml :: Text -> Text
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(text.replace("&", "&amp;")  #154 (line in Coconut source)
        .replace("<", "&lt;")  #156 (line in Coconut source)
        .replace(">", "&gt;")  #157 (line in Coconut source)
        .replace)('"', "&quot;")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escXml)  #150 (line in Coconut source)


def ticks1D(  #162 (line in Coconut source)
    screenLen: int,  #163 (line in Coconut source)
    want: int,  #164 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[float, float]),  #165 (line in Coconut source)
    invertY: bool  #166 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[int, float])]:  #167 (line in Coconut source)
    """
    ticks1D :: Int -> Int -> (Double, Double) -> Bool -> [(Int, Double)]
    -- where ticks are on a screen, and their values, with at most one at a place
    """  #171 (line in Coconut source)
    _coconut_where_n_1 = max(2, want)  #177 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = bounds  #178 (line in Coconut source)

    def _coconut_where__tick_0(t: float) -> (_coconut.typing.Tuple[int, float]):  #180 (line in Coconut source)
        return (round(t * max(0, screenLen - 1)),  #181 (line in Coconut source)
            _coconut_where_high_0 - t * (_coconut_where_high_0 - _coconut_where_low_0) if invertY else _coconut_where_low_0 + t * (_coconut_where_high_0 - _coconut_where_low_0))  #182 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__tick_0, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "int": lambda: int})  #180 (line in Coconut source)


    return sorted({  #172 (line in Coconut source)
            tick[0]: tick for tick in reversed([_coconut_where__tick_0(k / (_coconut_where_n_1 - 1)) for k in range(_coconut_where_n_1)])  #174 (line in Coconut source)
        }.values())  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ticks1D)  #162 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "angleWithin",  #187 (line in Coconut source)
    "clamp",  #188 (line in Coconut source)
    "ellipsisize",  #189 (line in Coconut source)
    "eps",  #190 (line in Coconut source)
    "escXml",  #191 (line in Coconut source)
    "estLabelWidthPx",  #192 (line in Coconut source)
    "estMaxGlyphs",  #193 (line in Coconut source)
    "justifyRight",  #194 (line in Coconut source)
    "maximum_",  #195 (line in Coconut source)
    "minimum_",  #196 (line in Coconut source)
    "mod_",  #197 (line in Coconut source)
    "normalize",  #198 (line in Coconut source)
    "quartiles",  #199 (line in Coconut source)
    "showD",  #200 (line in Coconut source)
    "ticks1D",  #201 (line in Coconut source)
    "truncatePx",  #202 (line in Coconut source)
    "wcswidth"]  #203 (line in Coconut source)
