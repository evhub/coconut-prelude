#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38e8ad59

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Euterpea/IO/Audio/BasicSigFuns.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.Audio.BasicSigFuns (the Euterpea package): oscillators,
envelopes, filters, noise, delays, and the tables that they read.

    sine = tableSinesN(4096, [1])
    envASR(0.01, 1, 0.1) * andThen(constA(440), osc(sine, 0))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



import itertools as _itertools  #9 (line in Coconut source)
import math as _math  #10 (line in Coconut source)
import random as _random  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
from collections import deque as _deque  #13 (line in Coconut source)
from functools import lru_cache as _lru_cache  #14 (line in Coconut source)

from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import SigFun  #17 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import delayed  #17 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import samplesUntil  #17 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import source  #17 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import stateful  #17 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def constA(x: _coconut_typevar_A_0) -> SigFun[T.Any, _coconut_typevar_A_0]:  #20 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda _: _itertools.repeat(x))  #20 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constA)  #20 (line in Coconut source)


class Table(_coconut.typing.NamedTuple("Table", [("size", 'int'), ("samples", '_coconut.typing.Sequence[float]'), ("normalized", 'bool')])):  #26 (line in Coconut source)
    """
    data Table
    -- samples of a function from 0 to 1, with one more for its end
    """  #30 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('size', 'samples', 'normalized')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        size: int  #26 (line in Coconut source)
        samples: _coconut.typing.Sequence[float]  #26 (line in Coconut source)
        normalized: bool  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, samples, normalized,) = _coconut.data_field_getters(3)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls, size: int, samples: _coconut.typing.Sequence[float], normalized: bool=False):  #26 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size, samples, normalized))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #26 (line in Coconut source)
        _field_defaults = {"normalized": __new__.__defaults__[0]}  #26 (line in Coconut source)

    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #31 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, f"Table with {self.size} entries: {list(self.samples)}"))  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'samples', 'normalized'))  #31 (line in Coconut source)

def funToTable(func: _coconut.typing.Callable[[float], float], normalize: bool, size: int) -> Table:  #34 (line in Coconut source)
    """
    funToTable :: (Double -> Double) -> Bool -> Int -> Table
    """  #37 (line in Coconut source)
    samples = [func(i / size) for i in range(size)]  #38 (line in Coconut source)
    loudest = max(map(abs, samples), default=0)  #39 (line in Coconut source)
    scaled = [y / loudest for y in samples] if normalize and loudest else samples  #40 (line in Coconut source)
    return Table(size, [*scaled, scaled[0]], normalize)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funToTable)  #34 (line in Coconut source)


def _read(table: Table) -> _coconut.typing.Callable[[float], float]:  #44 (line in Coconut source)
    size, samples, _ = table  #45 (line in Coconut source)
    return lambda pos: samples[int(size * pos)]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #44 (line in Coconut source)


def _read_between(table: Table) -> _coconut.typing.Callable[[float], float]:  #49 (line in Coconut source)
    size, samples, _ = table  #50 (line in Coconut source)

    def read(pos: float) -> float:  #52 (line in Coconut source)
        at = size * pos  #53 (line in Coconut source)
        i = int(at) % size  #54 (line in Coconut source)
        return samples[i] + (samples[i + 1] - samples[i]) * (at - int(at))  #55 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"float": lambda: float})  #52 (line in Coconut source)


    return read  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_between)  #49 (line in Coconut source)


def _with_ends(segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]:  #60 (line in Coconut source)
    """Segments that are from 0 to 1 together, if they were longer, as where each starts, its length, and its end."""  #61 (line in Coconut source)
    total = max(sum((length for length, _ in segments)), 1)  #62 (line in Coconut source)
    lengths = [length / total for length, _ in segments]  #63 (line in Coconut source)
    return list(zip(scan((_coconut.operator.add), lengths, 0.0), lengths, map(_coconut.operator.itemgetter((1)), segments)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ends)  #60 (line in Coconut source)


def _interpolated(between: _coconut.typing.Callable[[float, float, float], float], start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Callable[[float], float]:  #67 (line in Coconut source)
    """A function that goes from one point to the next (between is given both, and how far it is from the first)."""  #68 (line in Coconut source)
    placed = _with_ends(segments)  #69 (line in Coconut source)
    starts = [start, *map(_coconut.operator.itemgetter((1)), segments)]  #70 (line in Coconut source)

    def value(x: float) -> float:  #72 (line in Coconut source)
        here = [  #73 (line in Coconut source)
            y2 if length <= 0 else between(y1, y2, (x - at) / length)  #74 (line in Coconut source)
            for (at, length, y2), y1 in zip(placed, starts) if x <= at + length]  #75 (line in Coconut source)
        return here[0] if here else starts[-1] if segments else 0.0  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"float": lambda: float})  #72 (line in Coconut source)


    return value  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpolated)  #67 (line in Coconut source)


def _straight(y1: float, y2: float, x: float) -> float:  #82 (line in Coconut source)
    return y1 + (y2 - y1) * x  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_straight)  #82 (line in Coconut source)


def _curved(y1: float, y2: float, x: float) -> float:  #85 (line in Coconut source)
    return abs(y2 - y1) * (_math.exp(1 - x if y2 < y1 else x) - 1) / (_math.e - 1) + min(y1, y2)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curved)  #85 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def tableLinear(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #89 (line in Coconut source)
    """
    tableLinear :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    -- straight lines
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), False, size)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinear)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def tableLinearN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #97 (line in Coconut source)
    """
    tableLinearN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    -- (the functions whose names end in N make tables whose loudest sample
    --  is 1 or -1)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), True, size)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinearN)  #97 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def tableExpon(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #106 (line in Coconut source)
    """
    tableExpon :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), False, size)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExpon)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def tableExponN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #113 (line in Coconut source)
    """
    tableExponN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), True, size)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExponN)  #113 (line in Coconut source)


def _sines(partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> _coconut.typing.Callable[[float], float]:  #120 (line in Coconut source)
    return lambda x: sum((strength * _math.sin(2 * _math.pi * (x * n + degrees / 360)) for n, strength, degrees in partials))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sines)  #120 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def tableSines3(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #124 (line in Coconut source)
    """
    tableSines3 :: Int -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    -- sines, whose phases are in degrees
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), False, size)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def tableSines3N(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #132 (line in Coconut source)
    """
    tableSines3N :: TableSize -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), True, size)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3N)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _harmonics(strengths: _coconut.typing.Sequence[float]) -> _coconut.typing.Callable[[float], float]:  #139 (line in Coconut source)
    return _coconut_tail_call_of(_sines)([(i + 1, strength, 0) for i, strength in enumerate(strengths)])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_harmonics)  #139 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def tableSines(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #143 (line in Coconut source)
    """
    tableSines :: Int -> [PartialStrength] -> Table
    -- how loud each partial is, from the first
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), False, size)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def tableSinesN(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #151 (line in Coconut source)
    """
    tableSinesN :: TableSize -> [PartialStrength] -> Table
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), True, size)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSinesN)  #151 (line in Coconut source)


def _bessel(end: float) -> _coconut.typing.Callable[[float], float]:  #158 (line in Coconut source)
    return lambda x: _math.log(1 + sum(  #159 (line in Coconut source)
        (c * (x * end / 3.75)**(2 * (i + 1))  #160 (line in Coconut source)
        for i, c in enumerate([3.5156229, 3.0899424, 1.2067492, 0.2659732, 0.0360768, 0.0045813]))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bessel)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def tableBessel(size: int, end: float) -> Table:  #165 (line in Coconut source)
    """
    tableBessel :: Int -> Double -> Table
    -- the logarithm of a Bessel function, from 0 to some number
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), False, size)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBessel)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def tableBesselN(size: int, end: float) -> Table:  #173 (line in Coconut source)
    """
    tableBesselN :: TableSize -> Double -> Table
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), True, size)  #177 (line in Coconut source)


# Oscillators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBesselN)  #173 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _phases(start: float) -> SigFun[float, float]:  #183 (line in Coconut source)
    return _coconut_tail_call_of(delayed)(start, lambda rate: lambda phase, freq: (phase + freq / rate) % 1)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phases)  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def osc(table: Table, phase: float) -> SigFun[float, float]:  #186 (line in Coconut source)
    """
    osc :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- reads the table over and over, as many times in a second as its input
    --  is, from a place between 0 and 1
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read(table))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(osc)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def oscI(table: Table, phase: float) -> SigFun[float, float]:  #195 (line in Coconut source)
    """
    oscI :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- osc, but between two of the table's samples it's between them too
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read_between(table))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscI)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def oscFixed(freq: float) -> SigFun[T.Any, float]:  #203 (line in Coconut source)
    """
    oscFixed :: Clock p => Double -> ArrowP a p () Double
    -- a sine
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: _math.sin(2 * _math.pi * freq * i / rate), count(2)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscFixed)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _once(read: _coconut.typing.Callable[[float], float], table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #211 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #212 (line in Coconut source)
        first, size = samplesUntil(wait, rate), d * rate  #213 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #214 (line in Coconut source)
            _itertools.repeat(table.samples[0], first),  #215 (line in Coconut source)
            map(lambda i: read((first + i - wait * rate) / size), range(samplesUntil(wait + d, rate) - first)),  #216 (line in Coconut source)
            _itertools.repeat(table.samples[table.size - 1]))  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #212 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #211 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def oscDur(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #223 (line in Coconut source)
    """
    oscDur :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    -- reads the table once, after some seconds, for some seconds
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read(table), table, wait, d)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDur)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def oscDurI(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #231 (line in Coconut source)
    """
    oscDurI :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read_between(table), table, wait, d)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDurI)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def oscPartials(table: Table, phase: float) -> SigFun[(_coconut.typing.Tuple[float, int]), float]:  #238 (line in Coconut source)
    """
    oscPartials :: Clock p => Table -> Double -> Signal p (Double, Int) Double
    -- the average of that many harmonics
    """  #242 (line in Coconut source)
    read = _read(table)  #243 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #245 (line in Coconut source)
    else:  #244 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #244 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
            _coconut_match_check_0 = False  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #244 (line in Coconut source)
                at = _coconut_sentinel  #244 (line in Coconut source)
                n = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #244 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #244 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_0[0]  #244 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[1]  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                at = _coconut_match_set_name_at  #244 (line in Coconut source)
                n = _coconut_match_set_name_n  #244 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #244 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((at, n)) => sum(read(at * i % 1) for i in range(1, n + 1)) / n),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
            if _coconut_match_check_0 is False:  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((at, n)) => sum(read(at * i % 1) for i in range(1, n + 1)) / n),', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
            return sum((read(at * i % 1) for i in range(1, n + 1))) / n  #245 (line in Coconut source)

    return _coconut_tail_call_of(_phases(phase).__first__().__fmap__)(  #244 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscPartials)  #238 (line in Coconut source)


class _coconut_union_PluckDecayMethod(_coconut.union_base):  #249 (line in Coconut source)
    """
    data PluckDecayMethod = SimpleAveraging | StretchedAveraging Double | SimpleDrum Double | ...
    -- (those that Haskell's pluck doesn't implement aren't here)
    """  #253 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SimpleAveraging], _coconut.typing.Type[WeightedAveraging]], ...]]'  #249 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PluckDecayMethod]]'  #249 (line in Coconut source)
    else:  #249 (line in Coconut source)
        _coconut_union_variants = ('SimpleAveraging', 'WeightedAveraging')  #249 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PluckDecayMethod'))(_coconut_union_PluckDecayMethod)  #249 (line in Coconut source)
class SimpleAveraging(_coconut_union_PluckDecayMethod, _coconut.collections.namedtuple("SimpleAveraging", ()), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ()  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

class WeightedAveraging(_coconut_union_PluckDecayMethod, _coconut.typing.NamedTuple("WeightedAveraging", [("this", 'float'), ("before", 'float')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('this', 'before')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        this: float  #255 (line in Coconut source)
        before: float  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (this, before,) = _coconut.data_field_getters(2)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('this', 'before'))  #255 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    PluckDecayMethod = SimpleAveraging | WeightedAveraging  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union_variants__ = (SimpleAveraging, WeightedAveraging)  #249 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union__ = _coconut_union_PluckDecayMethod  #249 (line in Coconut source)
    PluckDecayMethod = _coconut_union_PluckDecayMethod  #249 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def pluck(table: Table, freq: float, method: PluckDecayMethod) -> SigFun[T.Any, float]:  #258 (line in Coconut source)
    """
    pluck :: Clock p => Table -> Double -> PluckDecayMethod -> Signal p Double Double
    -- a string, which starts as the table is, and gets smoother as it sounds
    """  #262 (line in Coconut source)
    this, before = (0.5, 0.5) if (isinstance)(method, SimpleAveraging) else method  # type: ignore  #263 (line in Coconut source)
    read = _read(table)  #264 (line in Coconut source)

    def smoothed(state: (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float])) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float]):  #266 (line in Coconut source)
        string, last = state  #267 (line in Coconut source)
        return ([this * z + before * z1 for z, z1 in zip(string, [last, *string])], string[-1])  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothed, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #266 (line in Coconut source)


    def sounds(rate: float) -> _coconut.typing.Iterable[float]:  #270 (line in Coconut source)
        size = max(64, int(rate / freq))  #271 (line in Coconut source)
        return (  #272 (line in Coconut source)
            (flatten)(  #275 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((0)),  #274 (line in Coconut source)
            _coconut_iter_getitem(iterate(smoothed, ([*(read(i / size) for i in range(size)), 0.0], 0.0)), _coconut.slice(1, None)))))  #273 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sounds, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #270 (line in Coconut source)


    return _coconut_tail_call_of(source)(sounds)  #278 (line in Coconut source)


# Delays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pluck)  #258 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _delay_from(contents: _coconut.typing.Callable[[float], _coconut.typing.Sequence[float]]) -> SigFun[float, float]:  #284 (line in Coconut source)
    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #285 (line in Coconut source)
        now, before = _itertools.tee(xs)  #286 (line in Coconut source)
        return iter(map(lambda _, y: y, now, _itertools.chain(contents(rate), before)))  #287 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #285 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay_from)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def delayLine(seconds_: float) -> SigFun[float, float]:  #292 (line in Coconut source)
    """
    delayLine :: Clock p => Double -> Signal p Double Double
    -- (one sample later than that, as in Haskell)
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda rate: [0.0,] * (int(rate * seconds_) + 1))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def delayLineT(size: int, table: Table) -> SigFun[float, float]:  #300 (line in Coconut source)
    """
    delayLineT :: Clock p => Int -> Table -> Signal p Double Double
    -- by that many samples, which are the table's at first
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda _: [*map(lambda i: _read(table)(i / size), range(size)), 0.0])  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLineT)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def delayLine1(longest: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #308 (line in Coconut source)
    """
    delayLine1 :: Clock p => Double -> Signal p (Double, Double) Double
    -- a signal, and how long to delay it, up to the longest there can be
    """  #312 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #314 (line in Coconut source)
        size = int(rate * longest) + 1  #315 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #316 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #318 (line in Coconut source)
            x, wait = sample  #319 (line in Coconut source)
            y = past[-1 - int(rate * min(longest, wait))]  #320 (line in Coconut source)
            past.append(x)  # NOQA (this run's own)  #321 (line in Coconut source)
            return y  #322 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #318 (line in Coconut source)


        return iter(map(step, xs))  #324 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #314 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #326 (line in Coconut source)


# Noise:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine1)  #308 (line in Coconut source)


def _randoms(seed: int) -> T.Iterator[float]:  # type: ignore  #332 (line in Coconut source)
    return iter(_random.Random(seed).random, None)  # type: ignore  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_randoms)  # type: ignore  #332 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def noiseWhite(seed: int) -> SigFun[T.Any, float]:  #335 (line in Coconut source)
    """
    noiseWhite :: Int -> Signal p () Double
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda _: (x * 2 - 1 for x in _randoms(seed)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseWhite)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _noise_at(between: _coconut.typing.Callable[[float, float, float], float], seed: int) -> SigFun[float, float]:  #342 (line in Coconut source)
    """Noise that has as many random numbers in a second as its input is."""  #343 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #345 (line in Coconut source)
        numbers = _randoms(seed)  #346 (line in Coconut source)

        def step(state: (_coconut.typing.Tuple[float, float, float]), freq: float) -> (_coconut.typing.Tuple[float, float, float]):  #348 (line in Coconut source)
            since, x1, x2 = state  #349 (line in Coconut source)
            return (since + 1, x1, x2) if since + 1 < rate / freq else (0, x2, next(numbers))  #350 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #348 (line in Coconut source)


        now, before = _itertools.tee(xs)  #352 (line in Coconut source)
        states = _itertools.accumulate(before, step, initial=(0, next(numbers), next(numbers)))  #353 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_lambda_1 = (lambda freq, _coconut_lambda_arg_1: ([(between(x1, x2, since * freq / rate) * 2 - 1) for [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #354 (line in Coconut source)
        else:  #354 (line in Coconut source)
            @_coconut_match_params('2 freq, _coconut_match_arg_1')  #354 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
                _coconut_match_check_1 = False  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_sentinel  #354 (line in Coconut source)
                    _coconut_match_set_name_since = _coconut_sentinel  #354 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_sentinel  #354 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_sentinel  #354 (line in Coconut source)
                    freq = _coconut_sentinel  #354 (line in Coconut source)
                    since = _coconut_sentinel  #354 (line in Coconut source)
                    x1 = _coconut_sentinel  #354 (line in Coconut source)
                    x2 = _coconut_sentinel  #354 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("freq" not in _coconut_match_kwargs):  #354 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_args[0]  #354 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #354 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #354 (line in Coconut source)
                        _coconut_match_set_name_since = _coconut_match_temp_1[0]  #354 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_1[1]  #354 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_1[2]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_1 = True  #354 (line in Coconut source)
                if _coconut_match_check_1:  #354 (line in Coconut source)
                    freq = _coconut_match_set_name_freq  #354 (line in Coconut source)
                    since = _coconut_match_set_name_since  #354 (line in Coconut source)
                    x1 = _coconut_match_set_name_x1  #354 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #354 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #354 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return iter(map((def (freq, (since, x1, x2)) => between(x1, x2, since * freq / rate) * 2 - 1), now, states))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
                if _coconut_match_check_1 is False:  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return iter(map((def (freq, (since, x1, x2)) => between(x1, x2, since * freq / rate) * 2 - 1), now, states))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                return between(x1, x2, since * freq / rate) * 2 - 1  #354 (line in Coconut source)

        return iter(map((((lambda freq, _coconut_lambda_arg_1: ([(between(x1, x2, since * freq / rate) * 2 - 1) for [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), now, states))  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #345 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noise_at)  #342 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def noiseBLI(seed: int) -> SigFun[float, float]:  #359 (line in Coconut source)
    """
    noiseBLI :: Clock p => Int -> Signal p Double Double
    -- with straight lines between the random numbers
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(_straight, seed)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLI)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def noiseBLH(seed: int) -> SigFun[float, float]:  #367 (line in Coconut source)
    """
    noiseBLH :: Clock p => Int -> Signal p Double Double
    -- which stays at each one until the next
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(lambda x1, *_: x1, seed)  #372 (line in Coconut source)


# Filters:


#: what's filtered, which is first in every filter's input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLH)  #367 (line in Coconut source)


_signal: SigFun[T.Any, float] = SigFun.__arr__(lambda x: x[0])  #379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)


@_lru_cache(256)  #382 (line in Coconut source)
def _averaging(freq: float, rate: float) -> (_coconut.typing.Tuple[float, float]):  #383 (line in Coconut source)
    """How much of its input, and of its state, a low-pass filter has next."""  #384 (line in Coconut source)
    b = 2 - _math.cos(2 * _math.pi * freq / rate)  #385 (line in Coconut source)
    kept = b - _math.sqrt(b * b - 1)  #386 (line in Coconut source)
    return (1 - kept, kept)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaging)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def balance(freq: int) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #390 (line in Coconut source)
    """
    balance :: Clock p => Int -> Signal p (Double, Double) Double
    -- the first signal, as loud as the second
    """  #394 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #396 (line in Coconut source)
        new, old = _averaging(freq, rate)  #397 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #398 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
            _coconut_match_check_2 = False  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_sentinel  #398 (line in Coconut source)
                sigs = _coconut_sentinel  #398 (line in Coconut source)
                refs = _coconut_sentinel  #398 (line in Coconut source)
                sig = _coconut_sentinel  #398 (line in Coconut source)
                ref = _coconut_sentinel  #398 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #398 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
            if _coconut_match_args_len == 2:  #398 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #398 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #398 (line in Coconut source)
                    _coconut_match_set_name_sigs = _coconut_match_temp_2[0]  #398 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_2[1]  #398 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_3[0]  #398 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_3[1]  #398 (line in Coconut source)
                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                        _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                sigs = _coconut_match_set_name_sigs  #398 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #398 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #398 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #398 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #398 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return (def ((sigs, refs), (sig, ref)) => (new * sig * sig + old * sigs, new * ref * ref + old * refs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)
            if _coconut_match_check_2 is False:  #398 (line in Coconut source)
                raise _coconut_FunctionMatchError('return (def ((sigs, refs), (sig, ref)) => (new * sig * sig + old * sigs, new * ref * ref + old * refs))', _coconut_match_args, _coconut_match_kwargs)  #398 (line in Coconut source)
            return (new * sig * sig + old * sigs, new * ref * ref + old * refs)  #398 (line in Coconut source)

        return (_coconut_lambda_2)  #398 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #396 (line in Coconut source)


    both: SigFun[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])] = SigFun.__arr__(lambda x: (x, x))  #400 (line in Coconut source)
    if TYPE_CHECKING:  #401 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #402 (line in Coconut source)
    else:  #401 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #401 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
            _coconut_match_check_3 = False  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #401 (line in Coconut source)
                sigs = _coconut_sentinel  #401 (line in Coconut source)
                refs = _coconut_sentinel  #401 (line in Coconut source)
                sig = _coconut_sentinel  #401 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
            if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #401 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #401 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #401 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4[1]  #401 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #401 (line in Coconut source)
                        _coconut_match_set_name_sigs = _coconut_match_temp_5[0]  #401 (line in Coconut source)
                        _coconut_match_set_name_refs = _coconut_match_temp_5[1]  #401 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_6[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                sigs = _coconut_match_set_name_sigs  #401 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #401 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #401 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #401 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (((sigs, refs), (sig, _))) => sig * _math.sqrt(refs / sigs if sigs else refs)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)
            if _coconut_match_check_3 is False:  #401 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (((sigs, refs), (sig, _))) => sig * _math.sqrt(refs / sigs if sigs else refs)),', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)
            return sig * _math.sqrt(refs / sigs if sigs else refs)  #402 (line in Coconut source)

    return _coconut_tail_call_of(both.__andThen__(delayed((0.0, 0.0), step).__first__()).__fmap__)(  #401 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(balance)  #390 (line in Coconut source)


def _averaged(rate: float, y: float, sig: float, freq: float) -> float:  #406 (line in Coconut source)
    new, old = _averaging(freq, rate)  #407 (line in Coconut source)
    return new * sig + old * y  #408 (line in Coconut source)


#: filterLowPass :: Clock p => Signal p (Double, Double) Double
#: -- a signal, and the frequency at which it's half as loud
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaged)  #406 (line in Coconut source)


filterLowPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = delayed(0.0, lambda rate: lambda y, sample: _averaged(rate, y, *sample))  #413 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #413 (line in Coconut source)

#: filterHighPass :: Clock p => Signal p (Double, Double) Double
filterHighPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = _signal - filterLowPass  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #416 (line in Coconut source)


@_lru_cache(256)  #419 (line in Coconut source)
def _resonance(scale: int, center: float, width: float, rate: float) -> (_coconut.typing.Tuple[float, float, float]):  #420 (line in Coconut source)
    c3 = _math.exp(-width * 2 * _math.pi / rate)  #421 (line in Coconut source)
    c2 = 4 * c3 * _math.cos(center * 2 * _math.pi / rate) / (c3 + 1)  #422 (line in Coconut source)
    c1 = (  #423 (line in Coconut source)
        (1 - c3) * _math.sqrt(1 - c2 * c2 / (4 * c3)) if scale == 1  #424 (line in Coconut source)
        else _math.sqrt(((c3 + 1)**2 - c2 * c2) * (1 - c3) / (c3 + 1)) if scale == 2  #425 (line in Coconut source)
        else 1.0)  #426 (line in Coconut source)
    return (c1, c2, c3)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resonance)  #419 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def filterBandPass(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #431 (line in Coconut source)
    """
    filterBandPass :: Clock p => Int -> Signal p (Double, Double, Double) Double
    -- a signal, the frequency at the center, and how wide the band is. The
    --  scale is 1 to leave the center as loud as it was, 2 for noise to stay
    --  as loud as it was, and 0 to not change how loud it is
    """  #437 (line in Coconut source)

    def step(rate: float, state: (_coconut.typing.Tuple[float, float]), sample: (_coconut.typing.Tuple[float, float, float])) -> (_coconut.typing.Tuple[float, float]):  #439 (line in Coconut source)
        y1, y2 = state  #440 (line in Coconut source)
        sig, center, width = sample  #441 (line in Coconut source)
        c1, c2, c3 = _resonance(scale, center, width, rate)  #442 (line in Coconut source)
        return (c1 * sig + c2 * y1 - c3 * y2, y1)  #443 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #439 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0), lambda rate: _coconut_partial(step, rate), lambda state: state[0])  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandPass)  #431 (line in Coconut source)


def filterBandStop(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #448 (line in Coconut source)
    """
    filterBandStop :: Clock p => Int -> Signal p (Double, Double, Double) Double
    """  #451 (line in Coconut source)
    return _signal - filterBandPass(scale)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandStop)  #448 (line in Coconut source)


if TYPE_CHECKING:  #455 (line in Coconut source)
    _Coefficients = _coconut.TypeAliasType("_Coefficients", '(_coconut.typing.Tuple[float, float, float, float, float])')  # type: _coconut.typing.TypeAlias  #455 (line in Coconut source)
else:  #455 (line in Coconut source)
    _Coefficients = _coconut_type_alias('_Coefficients', '(_coconut.typing.Tuple[float, float, float, float, float])', _coconut.globals())  #455 (line in Coconut source)



@_lru_cache(256)  #458 (line in Coconut source)
def _low_pass(freq: float, rate: float) -> _Coefficients:  #459 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * freq)  #460 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #461 (line in Coconut source)
    return (a, 2 * a, a, 2 * (1 - c * c) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_pass)  #458 (line in Coconut source)


@_lru_cache(256)  #465 (line in Coconut source)
def _high_pass(freq: float, rate: float) -> _Coefficients:  #466 (line in Coconut source)
    c = _math.tan(_math.pi / rate * freq)  #467 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #468 (line in Coconut source)
    return (a, -2 * a, a, 2 * (c * c - 1) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_high_pass)  #465 (line in Coconut source)


@_lru_cache(256)  #472 (line in Coconut source)
def _band_pass(center: float, width: float, rate: float) -> _Coefficients:  #473 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * width)  #474 (line in Coconut source)
    a = 1 / (1 + c)  #475 (line in Coconut source)
    return (a, 0, -a, -c * 2 * _math.cos(2 * _math.pi / rate * center) * a, (c - 1) * a)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_pass)  #472 (line in Coconut source)


@_lru_cache(256)  #479 (line in Coconut source)
def _band_stop(center: float, width: float, rate: float) -> _Coefficients:  #480 (line in Coconut source)
    c = _math.tan(_math.pi / rate * width)  #481 (line in Coconut source)
    a = 1 / (1 + c)  #482 (line in Coconut source)
    middle = -2 * _math.cos(2 * _math.pi / rate * center) * a  #483 (line in Coconut source)
    return (a, middle, a, middle, (1 - c) * a)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_stop)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _butterworth(coefficients: _coconut.typing.Callable[..., _Coefficients]) -> SigFun[T.Any, float]:  #487 (line in Coconut source)
    """A filter of a signal, by numbers that go by the rest of the input."""  #488 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #490 (line in Coconut source)
        def next_(state: (_coconut.typing.Tuple[float, float, float]), sample: T.Any) -> (_coconut.typing.Tuple[float, float, float]):  #491 (line in Coconut source)
            _, t1, t2 = state  #492 (line in Coconut source)
            sig, *how = sample  #493 (line in Coconut source)
            a1, a2, a3, a4, a5 = coefficients(*how, rate)  #494 (line in Coconut source)
            t = sig - a4 * t1 - a5 * t2  #495 (line in Coconut source)
            return (t * a1 + a2 * t1 + a3 * t2, t, t1)  #496 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "T": lambda: T})  #491 (line in Coconut source)


        return next_  #498 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #490 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0, 0.0), step, lambda state: state[0])  #500 (line in Coconut source)


#: filterLowPassBW :: Clock p => Signal p (Double, Double) Double
#: -- a Butterworth filter, as the others whose names end in BW are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_butterworth)  #487 (line in Coconut source)


filterLowPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_low_pass)  #505 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #505 (line in Coconut source)

#: filterHighPassBW :: Clock p => Signal p (Double, Double) Double
filterHighPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_high_pass)  #508 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)

#: filterBandPassBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandPassBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_pass)  #511 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #511 (line in Coconut source)

#: filterBandStopBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandStopBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_stop)  #514 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #514 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def filterComb(loop_time: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #517 (line in Coconut source)
    """
    filterComb :: Clock p => Double -> Signal p (Double, Double) Double
    -- echoes, that many seconds apart: a signal, and how long it takes until
    --  they're a thousandth as loud
    """  #522 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #524 (line in Coconut source)
        size = int(rate * loop_time) + 1  #525 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #526 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #528 (line in Coconut source)
            sig, fade = sample  #529 (line in Coconut source)
            y = past[0]  #530 (line in Coconut source)
            past.append(sig + y * _math.exp(-6.9078 * loop_time / fade))  # NOQA (this run's own)  #531 (line in Coconut source)
            return y  #532 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #528 (line in Coconut source)


        return iter(map(step, xs))  #534 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #524 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #536 (line in Coconut source)


# Envelopes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterComb)  #517 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def envLine(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #542 (line in Coconut source)
    """
    envLine :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- from one number to another in some seconds (and on from there)
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start + (end - start) * i / (rate * d), count()))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLine)  #542 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def envExpon(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #550 (line in Coconut source)
    """
    envExpon :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- (neither can be 0)
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start * (end / start)**(i / (rate * d)), count()))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExpon)  #550 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _segments(between: _coconut.typing.Callable[[float, float, float], float], points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #558 (line in Coconut source)
    """Through some points, with some seconds between them, and then staying at the last."""  #559 (line in Coconut source)

    @_coconut_tco  #561 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #561 (line in Coconut source)
        sizes = [d * rate for d in durations]  #562 (line in Coconut source)
        starts = [*scan((_coconut.operator.add), sizes, 0.0),]  #563 (line in Coconut source)
        within = flatten(  #564 (line in Coconut source)
            ((between(y1, y2, (i - start) / size) for i in range(samplesUntil(start, 1), samplesUntil(start + size, 1)))  #565 (line in Coconut source)
            for y1, y2, start, size in zip(points, points[1:], starts, sizes) if size > 0))  #566 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(within, _itertools.repeat(points[-1]))  #568 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #561 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #558 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def envLineSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #573 (line in Coconut source)
    """
    envLineSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    -- lines through some points, with some seconds between them (it stays at
    --  the last one, where Haskell's goes on as the last line does)
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(_straight, points, durations)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLineSeg)  #573 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def envExponSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #582 (line in Coconut source)
    """
    envExponSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(lambda y1, y2, x: y1 * (y2 / y1)**x, [max(0.001, points[0]), *points[1:]], durations)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExponSeg)  #582 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def envASR(rise: float, d: float, decay: float) -> SigFun[T.Any, float]:  #589 (line in Coconut source)
    """
    envASR :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- up to 1 in some seconds, and down to 0 at the end of all of them
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(envLineSeg)([0, 1, 1, 0], [rise, d - rise - decay, decay])  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envASR)  #589 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def envCSEnvlpx(rise: float, d: float, decay: float, table: Table, steady: float, end: float) -> SigFun[T.Any, float]:  #597 (line in Coconut source)
    """
    envCSEnvlpx :: Clock p => Double -> Double -> Double -> Table -> Double -> Double -> Signal p () Double
    -- goes up as the table does, changes by a factor until it's time to
    --  end, and then by another one
    """  #602 (line in Coconut source)
    read = _read(table)  #603 (line in Coconut source)

    @_coconut_tco  #605 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #605 (line in Coconut source)
        rising = samplesUntil(rise, rate)  #606 (line in Coconut source)
        staying = max(samplesUntil(d - decay, rate) - rising, 0)  #607 (line in Coconut source)
        top = read(min((rising - 1) / (rise * rate + 0.5), 1)) if rising else table.samples[0]  #608 (line in Coconut source)
        step1 = steady**(1 / ((d - rise - decay) * rate + 0.5))  #609 (line in Coconut source)
        step2 = end**(1 / (rate * decay))  #610 (line in Coconut source)
        after = top * step1**staying  #611 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #612 (line in Coconut source)
            (read(i / (rise * rate + 0.5)) for i in range(rising)),  #613 (line in Coconut source)
            (top * step1**(i + 1) for i in range(staying)),  #614 (line in Coconut source)
            map(lambda i: after * step2**(i + 1), count()))  #615 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #605 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #618 (line in Coconut source)


# Events, which are Maybes:


#: samples :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(envCSEnvlpx)  #597 (line in Coconut source)


samples: SigFun[T.Any, Maybe[Unit]] = constA(Just(()))  #625 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #625 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def _every(d: float) -> SigFun[T.Any, Maybe[Unit]]:  #628 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: Just(()) if i % (rate * d) < 1 else nothing, count()))  #629 (line in Coconut source)


#: milliseconds :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #628 (line in Coconut source)


milliseconds: SigFun[T.Any, Maybe[Unit]] = _every(1 / 1000)  #633 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #633 (line in Coconut source)

#: seconds :: Clock p => Signal p () (SEvent ())
seconds: SigFun[T.Any, Maybe[Unit]] = _every(1)  #636 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #636 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def countTime(n: int, ticks: SigFun[T.Any, Maybe[Unit]]) -> SigFun[T.Any, Maybe[Unit]]:  #639 (line in Coconut source)
    """
    countTime :: Clock p => Int -> Signal p () (SEvent ()) -> Signal p () (SEvent ())
    -- one event for each n of them (a sample after it)
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(ticks.__andThen__)(  #644 (line in Coconut source)
        delayed(0, lambda _: lambda i, event: i % n + ((isinstance)(event, Just))).__fmap__(lambda i: Just(()) if i == n else nothing))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTime)  #639 (line in Coconut source)


__all__ = [  #649 (line in Coconut source)
    "constA",  #650 (line in Coconut source)
    "Table",  #651 (line in Coconut source)
    "funToTable",  #652 (line in Coconut source)
    "tableLinear",  #653 (line in Coconut source)
    "tableLinearN",  #654 (line in Coconut source)
    "tableExpon",  #655 (line in Coconut source)
    "tableExponN",  #656 (line in Coconut source)
    "tableSines3",  #657 (line in Coconut source)
    "tableSines3N",  #658 (line in Coconut source)
    "tableSines",  #659 (line in Coconut source)
    "tableSinesN",  #660 (line in Coconut source)
    "tableBessel",  #661 (line in Coconut source)
    "tableBesselN",  #662 (line in Coconut source)
    "osc",  #663 (line in Coconut source)
    "oscI",  #664 (line in Coconut source)
    "oscFixed",  #665 (line in Coconut source)
    "oscDur",  #666 (line in Coconut source)
    "oscDurI",  #667 (line in Coconut source)
    "oscPartials",  #668 (line in Coconut source)
    "PluckDecayMethod",  #669 (line in Coconut source)
    "SimpleAveraging",  #670 (line in Coconut source)
    "WeightedAveraging",  #671 (line in Coconut source)
    "pluck",  #672 (line in Coconut source)
    "delayLine",  #673 (line in Coconut source)
    "delayLineT",  #674 (line in Coconut source)
    "delayLine1",  #675 (line in Coconut source)
    "noiseWhite",  #676 (line in Coconut source)
    "noiseBLI",  #677 (line in Coconut source)
    "noiseBLH",  #678 (line in Coconut source)
    "balance",  #679 (line in Coconut source)
    "filterLowPass",  #680 (line in Coconut source)
    "filterHighPass",  #681 (line in Coconut source)
    "filterBandPass",  #682 (line in Coconut source)
    "filterBandStop",  #683 (line in Coconut source)
    "filterLowPassBW",  #684 (line in Coconut source)
    "filterHighPassBW",  #685 (line in Coconut source)
    "filterBandPassBW",  #686 (line in Coconut source)
    "filterBandStopBW",  #687 (line in Coconut source)
    "filterComb",  #688 (line in Coconut source)
    "envLine",  #689 (line in Coconut source)
    "envExpon",  #690 (line in Coconut source)
    "envLineSeg",  #691 (line in Coconut source)
    "envExponSeg",  #692 (line in Coconut source)
    "envASR",  #693 (line in Coconut source)
    "envCSEnvlpx",  #694 (line in Coconut source)
    "samples",  #695 (line in Coconut source)
    "milliseconds",  #696 (line in Coconut source)
    "seconds",  #697 (line in Coconut source)
    "countTime"]  #698 (line in Coconut source)
