#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20a543e6

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def constA(x: _coconut_typevar_A_0) -> SigFun[T.Any, _coconut_typevar_A_0]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda _: _itertools.repeat(x))  #26 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constA)  #26 (line in Coconut source)


class Table(_coconut.typing.NamedTuple("Table", [("size", 'int'), ("samples", '_coconut.typing.Sequence[float]'), ("normalized", 'bool')])):  #32 (line in Coconut source)
    """
    data Table
    -- samples of a function from 0 to 1, with one more for its end
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('size', 'samples', 'normalized')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        size: int  #32 (line in Coconut source)
        samples: _coconut.typing.Sequence[float]  #32 (line in Coconut source)
        normalized: bool  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, samples, normalized,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls, size: int, samples: _coconut.typing.Sequence[float], normalized: bool=False):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size, samples, normalized))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #32 (line in Coconut source)
        _field_defaults = {"normalized": __new__.__defaults__[0]}  #32 (line in Coconut source)

    def __showsPrec__(self, _: int) -> _coconut.typing.Callable[[str], str]:  #37 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, f"Table with {self.size} entries: {list(self.samples)}"))  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'samples', 'normalized'))  #37 (line in Coconut source)

def funToTable(func: _coconut.typing.Callable[[float], float], normalize: bool, size: int) -> Table:  #42 (line in Coconut source)
    """
    funToTable :: (Double -> Double) -> Bool -> Int -> Table
    """  #45 (line in Coconut source)
    samples = [func(i / size) for i in range(size)]  #46 (line in Coconut source)
    loudest = max(map(abs, samples), default=0)  #47 (line in Coconut source)
    scaled = [y / loudest for y in samples] if normalize and loudest else samples  #48 (line in Coconut source)
    return Table(size, [*scaled, scaled[0]], normalize)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funToTable)  #42 (line in Coconut source)


def _read(table: Table) -> _coconut.typing.Callable[[float], float]:  #52 (line in Coconut source)
    size, samples, _ = table  #53 (line in Coconut source)
    return lambda pos: samples[int(size * pos)]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #52 (line in Coconut source)


def _read_between(table: Table) -> _coconut.typing.Callable[[float], float]:  #57 (line in Coconut source)
    size, samples, _ = table  #58 (line in Coconut source)

    def read(pos: float) -> float:  #60 (line in Coconut source)
        at = size * pos  #61 (line in Coconut source)
        i = int(at) % size  #62 (line in Coconut source)
        return samples[i] + (samples[i + 1] - samples[i]) * (at - int(at))  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"float": lambda: float})  #60 (line in Coconut source)


    return read  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_between)  #57 (line in Coconut source)


def _with_ends(segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]:  #68 (line in Coconut source)
    """Segments that are from 0 to 1 together, if they were longer, as where each starts, its length, and its end."""  #69 (line in Coconut source)
    total = max(sum((length for length, _ in segments)), 1)  #70 (line in Coconut source)
    lengths = [length / total for length, _ in segments]  #71 (line in Coconut source)
    return list(zip(scan((_coconut.operator.add), lengths, 0.0), lengths, map(_coconut.operator.itemgetter((1)), segments)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ends)  #68 (line in Coconut source)


def _interpolated(between: _coconut.typing.Callable[[float, float, float], float], start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Callable[[float], float]:  #75 (line in Coconut source)
    """A function that goes from one point to the next (between is given both, and how far it is from the first)."""  #76 (line in Coconut source)
    placed = _with_ends(segments)  #77 (line in Coconut source)
    starts = [start, *map(_coconut.operator.itemgetter((1)), segments)]  #78 (line in Coconut source)

    def value(x: float) -> float:  #80 (line in Coconut source)
        here = [  #81 (line in Coconut source)
            y2 if length <= 0 else between(y1, y2, (x - at) / length)  #82 (line in Coconut source)
            for (at, length, y2), y1 in zip(placed, starts) if x <= at + length]  #83 (line in Coconut source)
        return here[0] if here else starts[-1] if segments else 0.0  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"float": lambda: float})  #80 (line in Coconut source)


    return value  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpolated)  #75 (line in Coconut source)


def _straight(y1: float, y2: float, x: float) -> float:  #90 (line in Coconut source)
    return y1 + (y2 - y1) * x  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_straight)  #90 (line in Coconut source)


def _curved(y1: float, y2: float, x: float) -> float:  #93 (line in Coconut source)
    return abs(y2 - y1) * (_math.exp(1 - x if y2 < y1 else x) - 1) / (_math.e - 1) + min(y1, y2)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curved)  #93 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def tableLinear(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #97 (line in Coconut source)
    """
    tableLinear :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    -- straight lines
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), False, size)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinear)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def tableLinearN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #105 (line in Coconut source)
    """
    tableLinearN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    -- (the functions whose names end in N make tables whose loudest sample
    --  is 1 or -1)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), True, size)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinearN)  #105 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def tableExpon(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #114 (line in Coconut source)
    """
    tableExpon :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), False, size)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExpon)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def tableExponN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #121 (line in Coconut source)
    """
    tableExponN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), True, size)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExponN)  #121 (line in Coconut source)


def _sines(partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> _coconut.typing.Callable[[float], float]:  #128 (line in Coconut source)
    return lambda x: sum(  #129 (line in Coconut source)
        (strength * _math.sin(2 * _math.pi * (x * n + degrees / 360))  #130 (line in Coconut source)
        for n, strength, degrees in partials))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sines)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def tableSines3(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #135 (line in Coconut source)
    """
    tableSines3 :: Int -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    -- sines, whose phases are in degrees
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), False, size)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def tableSines3N(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #143 (line in Coconut source)
    """
    tableSines3N :: TableSize -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), True, size)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3N)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _harmonics(strengths: _coconut.typing.Sequence[float]) -> _coconut.typing.Callable[[float], float]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(_sines)([(i + 1, strength, 0) for i, strength in enumerate(strengths)])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_harmonics)  #150 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def tableSines(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #154 (line in Coconut source)
    """
    tableSines :: Int -> [PartialStrength] -> Table
    -- how loud each partial is, from the first
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), False, size)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def tableSinesN(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #162 (line in Coconut source)
    """
    tableSinesN :: TableSize -> [PartialStrength] -> Table
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), True, size)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSinesN)  #162 (line in Coconut source)


def _bessel(end: float) -> _coconut.typing.Callable[[float], float]:  #169 (line in Coconut source)
    return lambda x: _math.log(1 + sum(  #170 (line in Coconut source)
        (c * (x * end / 3.75)**(2 * (i + 1))  #171 (line in Coconut source)
        for i,  #172 (line in Coconut source)
        c in enumerate(  #173 (line in Coconut source)
            [3.5156229, 3.0899424, 1.2067492, 0.2659732, 0.0360768, 0.0045813]))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bessel)  #169 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def tableBessel(size: int, end: float) -> Table:  #179 (line in Coconut source)
    """
    tableBessel :: Int -> Double -> Table
    -- the logarithm of a Bessel function, from 0 to some number
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), False, size)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBessel)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def tableBesselN(size: int, end: float) -> Table:  #187 (line in Coconut source)
    """
    tableBesselN :: TableSize -> Double -> Table
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), True, size)  #191 (line in Coconut source)


# Oscillators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBesselN)  #187 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _phases(start: float) -> SigFun[float, float]:  #197 (line in Coconut source)
    return _coconut_tail_call_of(delayed)(  #197 (line in Coconut source)
        start, lambda rate: lambda phase, freq: (phase + freq / rate) % 1)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phases)  #197 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def osc(table: Table, phase: float) -> SigFun[float, float]:  #202 (line in Coconut source)
    """
    osc :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- reads the table over and over, as many times in a second as its input
    --  is, from a place between 0 and 1
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read(table))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(osc)  #202 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def oscI(table: Table, phase: float) -> SigFun[float, float]:  #211 (line in Coconut source)
    """
    oscI :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- osc, but between two of the table's samples it's between them too
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read_between(table))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscI)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def oscFixed(freq: float) -> SigFun[T.Any, float]:  #219 (line in Coconut source)
    """
    oscFixed :: Clock p => Double -> ArrowP a p () Double
    -- a sine
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: _math.sin(2 * _math.pi * freq * i / rate), count(2)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscFixed)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _once(  #227 (line in Coconut source)
    read: _coconut.typing.Callable[[float], float],  #228 (line in Coconut source)
    table: Table,  #229 (line in Coconut source)
    wait: float,  #230 (line in Coconut source)
    d: float  #231 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #232 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #233 (line in Coconut source)
        first, size = samplesUntil(wait, rate), d * rate  #234 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #235 (line in Coconut source)
            _itertools.repeat(table.samples[0], first),  #236 (line in Coconut source)
            map(  #237 (line in Coconut source)
                lambda i: read((first + i - wait * rate) / size),  #238 (line in Coconut source)
                range(samplesUntil(wait + d, rate) - first)),  #239 (line in Coconut source)
            _itertools.repeat(table.samples[table.size - 1]))  #241 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #233 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #227 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def oscDur(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #247 (line in Coconut source)
    """
    oscDur :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    -- reads the table once, after some seconds, for some seconds
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read(table), table, wait, d)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDur)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def oscDurI(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #255 (line in Coconut source)
    """
    oscDurI :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read_between(table), table, wait, d)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDurI)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def oscPartials(table: Table, phase: float) -> SigFun[(_coconut.typing.Tuple[float, int]), float]:  #262 (line in Coconut source)
    """
    oscPartials :: Clock p => Table -> Double -> Signal p (Double, Int) Double
    -- the average of that many harmonics
    """  #266 (line in Coconut source)
    read = _read(table)  #267 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #269 (line in Coconut source)
    else:  #268 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #268 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
            _coconut_match_check_0 = False  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #268 (line in Coconut source)
                at = _coconut_sentinel  #268 (line in Coconut source)
                n = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #268 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #268 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_0[0]  #268 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[1]  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                at = _coconut_match_set_name_at  #268 (line in Coconut source)
                n = _coconut_match_set_name_n  #268 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #268 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((at, n)) => sum(read(at * i % 1) for i in range(1, n + 1)) / n),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
            if _coconut_match_check_0 is False:  #268 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((at, n)) => sum(read(at * i % 1) for i in range(1, n + 1)) / n),', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)
            return sum((read(at * i % 1) for i in range(1, n + 1))) / n  #269 (line in Coconut source)

    return _coconut_tail_call_of(_phases(phase).__first__().__fmap__)(  #268 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscPartials)  #262 (line in Coconut source)


class _coconut_union_PluckDecayMethod(_coconut.union_base):  #273 (line in Coconut source)
    """
    data PluckDecayMethod = SimpleAveraging | StretchedAveraging Double | SimpleDrum Double | ...
    -- (those that Haskell's pluck doesn't implement aren't here)
    """  #277 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    if TYPE_CHECKING:  #273 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SimpleAveraging], _coconut.typing.Type[WeightedAveraging]], ...]]'  #273 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PluckDecayMethod]]'  #273 (line in Coconut source)
    else:  #273 (line in Coconut source)
        _coconut_union_variants = ('SimpleAveraging', 'WeightedAveraging')  #273 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PluckDecayMethod'))(_coconut_union_PluckDecayMethod)  #273 (line in Coconut source)
class SimpleAveraging(_coconut_union_PluckDecayMethod, _coconut.collections.namedtuple("SimpleAveraging", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

class WeightedAveraging(_coconut_union_PluckDecayMethod, _coconut.typing.NamedTuple("WeightedAveraging", [("this", 'float'), ("before", 'float')]), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('this', 'before')  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        this: float  #279 (line in Coconut source)
        before: float  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (this, before,) = _coconut.data_field_getters(2)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('this', 'before'))  #279 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    PluckDecayMethod = SimpleAveraging | WeightedAveraging  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union_variants__ = (SimpleAveraging, WeightedAveraging)  #273 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union__ = _coconut_union_PluckDecayMethod  #273 (line in Coconut source)
    PluckDecayMethod = _coconut_union_PluckDecayMethod  #273 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def pluck(table: Table, freq: float, method: PluckDecayMethod) -> SigFun[T.Any, float]:  #282 (line in Coconut source)
    """
    pluck :: Clock p => Table -> Double -> PluckDecayMethod -> Signal p Double Double
    -- a string, which starts as the table is, and gets smoother as it sounds
    """  #286 (line in Coconut source)
    this, before = (0.5, 0.5) if (isinstance)(method, SimpleAveraging) else method  # type: ignore  #287 (line in Coconut source)
    read = _read(table)  #288 (line in Coconut source)

    def smoothed(state: (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float])) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float]):  #290 (line in Coconut source)
        string, last = state  #291 (line in Coconut source)
        return (  #292 (line in Coconut source)
            [this * z + before * z1 for z, z1 in zip(string, [last, *string])],  #293 (line in Coconut source)
            string[-1])  #294 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothed, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #290 (line in Coconut source)


    def sounds(rate: float) -> _coconut.typing.Iterable[float]:  #297 (line in Coconut source)
        size = max(64, int(rate / freq))  #298 (line in Coconut source)
        return (  #299 (line in Coconut source)
            (flatten)(  #302 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((0)),  #301 (line in Coconut source)
            _coconut_iter_getitem(iterate(smoothed, ([*(read(i / size) for i in range(size)), 0.0], 0.0)), _coconut.slice(1, None)))))  #300 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sounds, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #297 (line in Coconut source)


    return _coconut_tail_call_of(source)(sounds)  #305 (line in Coconut source)


# Delays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pluck)  #282 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _delay_from(contents: _coconut.typing.Callable[[float], _coconut.typing.Sequence[float]]) -> SigFun[float, float]:  #311 (line in Coconut source)
    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #312 (line in Coconut source)
        now, before = _itertools.tee(xs)  #313 (line in Coconut source)
        return iter(map(lambda _, y: y, now, _itertools.chain(contents(rate), before)))  #314 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #312 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay_from)  #311 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def delayLine(seconds_: float) -> SigFun[float, float]:  #319 (line in Coconut source)
    """
    delayLine :: Clock p => Double -> Signal p Double Double
    -- (one sample later than that, as in Haskell)
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda rate: [0.0,] * (int(rate * seconds_) + 1))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def delayLineT(size: int, table: Table) -> SigFun[float, float]:  #327 (line in Coconut source)
    """
    delayLineT :: Clock p => Int -> Table -> Signal p Double Double
    -- by that many samples, which are the table's at first
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda _: [*map(lambda i: _read(table)(i / size), range(size)), 0.0])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLineT)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def delayLine1(longest: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #335 (line in Coconut source)
    """
    delayLine1 :: Clock p => Double -> Signal p (Double, Double) Double
    -- a signal, and how long to delay it, up to the longest there can be
    """  #339 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #341 (line in Coconut source)
        size = int(rate * longest) + 1  #342 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #343 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #345 (line in Coconut source)
            x, wait = sample  #346 (line in Coconut source)
            y = past[-1 - int(rate * min(longest, wait))]  #347 (line in Coconut source)
            past.append(x)  # NOQA (this run's own)  #348 (line in Coconut source)
            return y  #349 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #345 (line in Coconut source)


        return iter(map(step, xs))  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #341 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #353 (line in Coconut source)


# Noise:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine1)  #335 (line in Coconut source)


def _randoms(seed: int) -> T.Iterator[float]:  # type: ignore  #359 (line in Coconut source)
    return iter(_random.Random(seed).random, None)  # type: ignore  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_randoms)  # type: ignore  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def noiseWhite(seed: int) -> SigFun[T.Any, float]:  #362 (line in Coconut source)
    """
    noiseWhite :: Int -> Signal p () Double
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda _: (x * 2 - 1 for x in _randoms(seed)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseWhite)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _noise_at(  #369 (line in Coconut source)
    between: _coconut.typing.Callable[[float, float, float], float],  #370 (line in Coconut source)
    seed: int  #371 (line in Coconut source)
    ) -> SigFun[float, float]:  #372 (line in Coconut source)
    """Noise that has as many random numbers in a second as its input is."""  #373 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #375 (line in Coconut source)
        numbers = _randoms(seed)  #376 (line in Coconut source)

        def step(state: (_coconut.typing.Tuple[float, float, float]), freq: float) -> (_coconut.typing.Tuple[float, float, float]):  #378 (line in Coconut source)
            since, x1, x2 = state  #379 (line in Coconut source)
            return (  #380 (line in Coconut source)
                (since + 1, x1, x2)  #381 (line in Coconut source)
                if since + 1 < rate / freq  #382 (line in Coconut source)
                else (0, x2, next(numbers)))  #383 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #378 (line in Coconut source)


        now, before = _itertools.tee(xs)  #386 (line in Coconut source)
        states = _itertools.accumulate(  #387 (line in Coconut source)
            before, step, initial=(0, next(numbers), next(numbers)))  #388 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_lambda_1 = (lambda freq, _coconut_lambda_arg_1: ([(between(x1, x2, since * freq / rate) * 2 - 1) for [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #390 (line in Coconut source)
        else:  #390 (line in Coconut source)
            @_coconut_match_params('2 freq, _coconut_match_arg_1')  #390 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)
                _coconut_match_check_1 = False  #390 (line in Coconut source)
                if TYPE_CHECKING:  #390 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_sentinel  #390 (line in Coconut source)
                    _coconut_match_set_name_since = _coconut_sentinel  #390 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_sentinel  #390 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_sentinel  #390 (line in Coconut source)
                    freq = _coconut_sentinel  #390 (line in Coconut source)
                    since = _coconut_sentinel  #390 (line in Coconut source)
                    x1 = _coconut_sentinel  #390 (line in Coconut source)
                    x2 = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("freq" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_args[0]  #390 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #390 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #390 (line in Coconut source)
                        _coconut_match_set_name_since = _coconut_match_temp_1[0]  #390 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_1[1]  #390 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_1[2]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_1 = True  #390 (line in Coconut source)
                if _coconut_match_check_1:  #390 (line in Coconut source)
                    freq = _coconut_match_set_name_freq  #390 (line in Coconut source)
                    since = _coconut_match_set_name_since  #390 (line in Coconut source)
                    x1 = _coconut_match_set_name_x1  #390 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #390 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #390 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return iter(map((def (freq, (since, x1, x2)) => between(x1, x2, since * freq / rate) * 2 - 1), now, states))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #390 (line in Coconut source)
                if _coconut_match_check_1 is False:  #390 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return iter(map((def (freq, (since, x1, x2)) => between(x1, x2, since * freq / rate) * 2 - 1), now, states))', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)
                return between(x1, x2, since * freq / rate) * 2 - 1  #390 (line in Coconut source)

        return iter(map((((lambda freq, _coconut_lambda_arg_1: ([(between(x1, x2, since * freq / rate) * 2 - 1) for [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), now, states))  #390 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #375 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noise_at)  #369 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def noiseBLI(seed: int) -> SigFun[float, float]:  #395 (line in Coconut source)
    """
    noiseBLI :: Clock p => Int -> Signal p Double Double
    -- with straight lines between the random numbers
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(_straight, seed)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLI)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def noiseBLH(seed: int) -> SigFun[float, float]:  #403 (line in Coconut source)
    """
    noiseBLH :: Clock p => Int -> Signal p Double Double
    -- which stays at each one until the next
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(lambda x1, *_: x1, seed)  #408 (line in Coconut source)


# Filters:


#: what's filtered, which is first in every filter's input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLH)  #403 (line in Coconut source)


_signal: SigFun[T.Any, float] = SigFun.__arr__(lambda x: x[0])  #415 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #415 (line in Coconut source)


@_lru_cache(256)  #418 (line in Coconut source)
def _averaging(freq: float, rate: float) -> (_coconut.typing.Tuple[float, float]):  #419 (line in Coconut source)
    """How much of its input, and of its state, a low-pass filter has next."""  #420 (line in Coconut source)
    b = 2 - _math.cos(2 * _math.pi * freq / rate)  #421 (line in Coconut source)
    kept = b - _math.sqrt(b * b - 1)  #422 (line in Coconut source)
    return (1 - kept, kept)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaging)  #418 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def balance(freq: int) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #426 (line in Coconut source)
    """
    balance :: Clock p => Int -> Signal p (Double, Double) Double
    -- the first signal, as loud as the second
    """  #430 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #432 (line in Coconut source)
        new, old = _averaging(freq, rate)  #433 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #434 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #434 (line in Coconut source)
            _coconut_match_check_2 = False  #434 (line in Coconut source)
            if TYPE_CHECKING:  #434 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #434 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #434 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #434 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_sentinel  #434 (line in Coconut source)
                sigs = _coconut_sentinel  #434 (line in Coconut source)
                refs = _coconut_sentinel  #434 (line in Coconut source)
                sig = _coconut_sentinel  #434 (line in Coconut source)
                ref = _coconut_sentinel  #434 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #434 (line in Coconut source)
            if _coconut_match_args_len == 2:  #434 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #434 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #434 (line in Coconut source)
                    _coconut_match_set_name_sigs = _coconut_match_temp_2[0]  #434 (line in Coconut source)
                    _coconut_match_set_name_refs = _coconut_match_temp_2[1]  #434 (line in Coconut source)
                    _coconut_match_set_name_sig = _coconut_match_temp_3[0]  #434 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_3[1]  #434 (line in Coconut source)
                    if not _coconut_match_kwargs:  #434 (line in Coconut source)
                        _coconut_match_check_2 = True  #434 (line in Coconut source)
            if _coconut_match_check_2:  #434 (line in Coconut source)
                sigs = _coconut_match_set_name_sigs  #434 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #434 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #434 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #434 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #434 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return (def ((sigs, refs), (sig, ref)) => (new * sig * sig + old * sigs, new * ref * ref + old * refs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)
            if _coconut_match_check_2 is False:  #434 (line in Coconut source)
                raise _coconut_FunctionMatchError('return (def ((sigs, refs), (sig, ref)) => (new * sig * sig + old * sigs, new * ref * ref + old * refs))', _coconut_match_args, _coconut_match_kwargs)  #434 (line in Coconut source)
            return (new * sig * sig + old * sigs, new * ref * ref + old * refs)  #434 (line in Coconut source)

        return (_coconut_lambda_2)  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #432 (line in Coconut source)


    both: SigFun[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])] = SigFun.__arr__(lambda x: (x, x))  #436 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #438 (line in Coconut source)
    else:  #437 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #437 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
            _coconut_match_check_3 = False  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #437 (line in Coconut source)
                sigs = _coconut_sentinel  #437 (line in Coconut source)
                refs = _coconut_sentinel  #437 (line in Coconut source)
                sig = _coconut_sentinel  #437 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #437 (line in Coconut source)
            if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #437 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #437 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #437 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4[1]  #437 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #437 (line in Coconut source)
                        _coconut_match_set_name_sigs = _coconut_match_temp_5[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_refs = _coconut_match_temp_5[1]  #437 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_6[0]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_3 = True  #437 (line in Coconut source)
            if _coconut_match_check_3:  #437 (line in Coconut source)
                sigs = _coconut_match_set_name_sigs  #437 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #437 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #437 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #437 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (((sigs, refs), (sig, _))) => sig * _math.sqrt(refs / sigs if sigs else refs)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #437 (line in Coconut source)
            if _coconut_match_check_3 is False:  #437 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (((sigs, refs), (sig, _))) => sig * _math.sqrt(refs / sigs if sigs else refs)),', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)
            return sig * _math.sqrt(refs / sigs if sigs else refs)  #438 (line in Coconut source)

    return _coconut_tail_call_of(both.__andThen__(delayed((0.0, 0.0), step).__first__()).__fmap__)(  #437 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(balance)  #426 (line in Coconut source)


def _averaged(rate: float, y: float, sig: float, freq: float) -> float:  #442 (line in Coconut source)
    new, old = _averaging(freq, rate)  #443 (line in Coconut source)
    return new * sig + old * y  #444 (line in Coconut source)


#: filterLowPass :: Clock p => Signal p (Double, Double) Double
#: -- a signal, and the frequency at which it's half as loud
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaged)  #442 (line in Coconut source)


filterLowPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = delayed(0.0, lambda rate: lambda y, sample: _averaged(rate, y, *sample))  #449 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #449 (line in Coconut source)

#: filterHighPass :: Clock p => Signal p (Double, Double) Double
filterHighPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = _signal - filterLowPass  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #452 (line in Coconut source)


@_lru_cache(256)  #455 (line in Coconut source)
def _resonance(scale: int, center: float, width: float, rate: float) -> (_coconut.typing.Tuple[float, float, float]):  #456 (line in Coconut source)
    c3 = _math.exp(-width * 2 * _math.pi / rate)  #457 (line in Coconut source)
    c2 = 4 * c3 * _math.cos(center * 2 * _math.pi / rate) / (c3 + 1)  #458 (line in Coconut source)
    c1 = (  #459 (line in Coconut source)
        (1 - c3) * _math.sqrt(1 - c2 * c2 / (4 * c3)) if scale == 1  #460 (line in Coconut source)
        else _math.sqrt(((c3 + 1)**2 - c2 * c2) * (1 - c3) / (c3 + 1)) if scale == 2  #461 (line in Coconut source)
        else 1.0)  #462 (line in Coconut source)
    return (c1, c2, c3)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resonance)  #455 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def filterBandPass(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #467 (line in Coconut source)
    """
    filterBandPass :: Clock p => Int -> Signal p (Double, Double, Double) Double
    -- a signal, the frequency at the center, and how wide the band is. The
    --  scale is 1 to leave the center as loud as it was, 2 for noise to stay
    --  as loud as it was, and 0 to not change how loud it is
    """  #473 (line in Coconut source)

    def step(rate: float, state: (_coconut.typing.Tuple[float, float]), sample: (_coconut.typing.Tuple[float, float, float])) -> (_coconut.typing.Tuple[float, float]):  #475 (line in Coconut source)
        y1, y2 = state  #476 (line in Coconut source)
        sig, center, width = sample  #477 (line in Coconut source)
        c1, c2, c3 = _resonance(scale, center, width, rate)  #478 (line in Coconut source)
        return (c1 * sig + c2 * y1 - c3 * y2, y1)  #479 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #475 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0), lambda rate: _coconut_partial(step, rate), lambda state: state[0])  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandPass)  #467 (line in Coconut source)


def filterBandStop(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #484 (line in Coconut source)
    """
    filterBandStop :: Clock p => Int -> Signal p (Double, Double, Double) Double
    """  #487 (line in Coconut source)
    return _signal - filterBandPass(scale)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandStop)  #484 (line in Coconut source)


if TYPE_CHECKING:  #491 (line in Coconut source)
    _Coefficients = _coconut.TypeAliasType("_Coefficients", '(_coconut.typing.Tuple[float, float, float, float, float])')  # type: _coconut.typing.TypeAlias  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    _Coefficients = _coconut_type_alias('_Coefficients', '(_coconut.typing.Tuple[float, float, float, float, float])', _coconut.globals())  #491 (line in Coconut source)



@_lru_cache(256)  #494 (line in Coconut source)
def _low_pass(freq: float, rate: float) -> _Coefficients:  #495 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * freq)  #496 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #497 (line in Coconut source)
    return (a, 2 * a, a, 2 * (1 - c * c) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_pass)  #494 (line in Coconut source)


@_lru_cache(256)  #501 (line in Coconut source)
def _high_pass(freq: float, rate: float) -> _Coefficients:  #502 (line in Coconut source)
    c = _math.tan(_math.pi / rate * freq)  #503 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #504 (line in Coconut source)
    return (a, -2 * a, a, 2 * (c * c - 1) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_high_pass)  #501 (line in Coconut source)


@_lru_cache(256)  #508 (line in Coconut source)
def _band_pass(center: float, width: float, rate: float) -> _Coefficients:  #509 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * width)  #510 (line in Coconut source)
    a = 1 / (1 + c)  #511 (line in Coconut source)
    return (a, 0, -a, -c * 2 * _math.cos(2 * _math.pi / rate * center) * a, (c - 1) * a)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_pass)  #508 (line in Coconut source)


@_lru_cache(256)  #515 (line in Coconut source)
def _band_stop(center: float, width: float, rate: float) -> _Coefficients:  #516 (line in Coconut source)
    c = _math.tan(_math.pi / rate * width)  #517 (line in Coconut source)
    a = 1 / (1 + c)  #518 (line in Coconut source)
    middle = -2 * _math.cos(2 * _math.pi / rate * center) * a  #519 (line in Coconut source)
    return (a, middle, a, middle, (1 - c) * a)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_stop)  #515 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _butterworth(coefficients: _coconut.typing.Callable[..., _Coefficients]) -> SigFun[T.Any, float]:  #523 (line in Coconut source)
    """A filter of a signal, by numbers that go by the rest of the input."""  #524 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #526 (line in Coconut source)
        def next_(state: (_coconut.typing.Tuple[float, float, float]), sample: T.Any) -> (_coconut.typing.Tuple[float, float, float]):  #527 (line in Coconut source)
            _, t1, t2 = state  #528 (line in Coconut source)
            sig, *how = sample  #529 (line in Coconut source)
            a1, a2, a3, a4, a5 = coefficients(*how, rate)  #530 (line in Coconut source)
            t = sig - a4 * t1 - a5 * t2  #531 (line in Coconut source)
            return (t * a1 + a2 * t1 + a3 * t2, t, t1)  #532 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "T": lambda: T})  #527 (line in Coconut source)


        return next_  #534 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #526 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0, 0.0), step, lambda state: state[0])  #536 (line in Coconut source)


#: filterLowPassBW :: Clock p => Signal p (Double, Double) Double
#: -- a Butterworth filter, as the others whose names end in BW are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_butterworth)  #523 (line in Coconut source)


filterLowPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_low_pass)  #541 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #541 (line in Coconut source)

#: filterHighPassBW :: Clock p => Signal p (Double, Double) Double
filterHighPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_high_pass)  #544 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #544 (line in Coconut source)

#: filterBandPassBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandPassBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_pass)  #547 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #547 (line in Coconut source)

#: filterBandStopBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandStopBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_stop)  #550 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #550 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def filterComb(loop_time: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #553 (line in Coconut source)
    """
    filterComb :: Clock p => Double -> Signal p (Double, Double) Double
    -- echoes, that many seconds apart: a signal, and how long it takes until
    --  they're a thousandth as loud
    """  #558 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #560 (line in Coconut source)
        size = int(rate * loop_time) + 1  #561 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #562 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #564 (line in Coconut source)
            sig, fade = sample  #565 (line in Coconut source)
            y = past[0]  #566 (line in Coconut source)
            past.append(sig + y * _math.exp(-6.9078 * loop_time / fade))  # NOQA (this run's own)  #567 (line in Coconut source)
            return y  #568 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #564 (line in Coconut source)


        return iter(map(step, xs))  #570 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #560 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #572 (line in Coconut source)


# Envelopes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterComb)  #553 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def envLine(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #578 (line in Coconut source)
    """
    envLine :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- from one number to another in some seconds (and on from there)
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start + (end - start) * i / (rate * d), count()))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLine)  #578 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def envExpon(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #586 (line in Coconut source)
    """
    envExpon :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- (neither can be 0)
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start * (end / start)**(i / (rate * d)), count()))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExpon)  #586 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def _segments(  #594 (line in Coconut source)
    between: _coconut.typing.Callable[[float, float, float], float],  #595 (line in Coconut source)
    points: _coconut.typing.Sequence[float],  #596 (line in Coconut source)
    durations: _coconut.typing.Sequence[float]  #597 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #598 (line in Coconut source)
    """Through some points, with some seconds between them, and then staying at the last."""  #599 (line in Coconut source)

    @_coconut_tco  #601 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #601 (line in Coconut source)
        sizes = [d * rate for d in durations]  #602 (line in Coconut source)
        starts = [*scan((_coconut.operator.add), sizes, 0.0),]  #603 (line in Coconut source)
        within = flatten((  #604 (line in Coconut source)
                (between(y1, y2, (i - start) / size)  #606 (line in Coconut source)
                for i in range(samplesUntil(start, 1), samplesUntil(start + size, 1)))  #607 (line in Coconut source)
            for y1, y2, start, size in zip(points, points[1:], starts, sizes) if size > 0))  #609 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(within, _itertools.repeat(points[-1]))  #611 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #601 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #594 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def envLineSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #616 (line in Coconut source)
    """
    envLineSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    -- lines through some points, with some seconds between them (it stays at
    --  the last one, where Haskell's goes on as the last line does)
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(_straight, points, durations)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLineSeg)  #616 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def envExponSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #625 (line in Coconut source)
    """
    envExponSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(  #629 (line in Coconut source)
        lambda y1, y2, x: y1 * (y2 / y1)**x,  #630 (line in Coconut source)
        [max(0.001, points[0]), *points[1:]],  #631 (line in Coconut source)
        durations)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExponSeg)  #625 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def envASR(rise: float, d: float, decay: float) -> SigFun[T.Any, float]:  #636 (line in Coconut source)
    """
    envASR :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- up to 1 in some seconds, and down to 0 at the end of all of them
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(envLineSeg)([0, 1, 1, 0], [rise, d - rise - decay, decay])  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envASR)  #636 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def envCSEnvlpx(  #644 (line in Coconut source)
    rise: float,  #645 (line in Coconut source)
    d: float,  #646 (line in Coconut source)
    decay: float,  #647 (line in Coconut source)
    table: Table,  #648 (line in Coconut source)
    steady: float,  #649 (line in Coconut source)
    end: float  #650 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #651 (line in Coconut source)
    """
    envCSEnvlpx :: Clock p => Double -> Double -> Double -> Table -> Double -> Double -> Signal p () Double
    -- goes up as the table does, changes by a factor until it's time to
    --  end, and then by another one
    """  #656 (line in Coconut source)
    read = _read(table)  #657 (line in Coconut source)

    @_coconut_tco  #659 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #659 (line in Coconut source)
        rising = samplesUntil(rise, rate)  #660 (line in Coconut source)
        staying = max(samplesUntil(d - decay, rate) - rising, 0)  #661 (line in Coconut source)
        top = (  #662 (line in Coconut source)
            read(min((rising - 1) / (rise * rate + 0.5), 1))  #663 (line in Coconut source)
            if rising  #664 (line in Coconut source)
            else table.samples[0])  #665 (line in Coconut source)
        step1 = steady**(1 / ((d - rise - decay) * rate + 0.5))  #667 (line in Coconut source)
        step2 = end**(1 / (rate * decay))  #668 (line in Coconut source)
        after = top * step1**staying  #669 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #670 (line in Coconut source)
            (read(i / (rise * rate + 0.5)) for i in range(rising)),  #671 (line in Coconut source)
            (top * step1**(i + 1) for i in range(staying)),  #672 (line in Coconut source)
            map(lambda i: after * step2**(i + 1), count()))  #673 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #659 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #676 (line in Coconut source)


# Events, which are Maybes:


#: samples :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(envCSEnvlpx)  #644 (line in Coconut source)


samples: SigFun[T.Any, Maybe[Unit]] = constA(Just(()))  #683 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #683 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _every(d: float) -> SigFun[T.Any, Maybe[Unit]]:  #686 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: Just(()) if i % (rate * d) < 1 else nothing, count()))  #687 (line in Coconut source)


#: milliseconds :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #686 (line in Coconut source)


milliseconds: SigFun[T.Any, Maybe[Unit]] = _every(1 / 1000)  #691 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #691 (line in Coconut source)

#: seconds :: Clock p => Signal p () (SEvent ())
seconds: SigFun[T.Any, Maybe[Unit]] = _every(1)  #694 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #694 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def countTime(n: int, ticks: SigFun[T.Any, Maybe[Unit]]) -> SigFun[T.Any, Maybe[Unit]]:  #697 (line in Coconut source)
    """
    countTime :: Clock p => Int -> Signal p () (SEvent ()) -> Signal p () (SEvent ())
    -- one event for each n of them (a sample after it)
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(ticks.__andThen__)(  #702 (line in Coconut source)
        delayed(0, lambda _: lambda i, event: i % n + ((isinstance)(event, Just))).__fmap__(  #703 (line in Coconut source)
            lambda i: Just(()) if i == n else nothing))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTime)  #697 (line in Coconut source)


__all__ = [  #709 (line in Coconut source)
    "constA",  #710 (line in Coconut source)
    "Table",  #711 (line in Coconut source)
    "funToTable",  #712 (line in Coconut source)
    "tableLinear",  #713 (line in Coconut source)
    "tableLinearN",  #714 (line in Coconut source)
    "tableExpon",  #715 (line in Coconut source)
    "tableExponN",  #716 (line in Coconut source)
    "tableSines3",  #717 (line in Coconut source)
    "tableSines3N",  #718 (line in Coconut source)
    "tableSines",  #719 (line in Coconut source)
    "tableSinesN",  #720 (line in Coconut source)
    "tableBessel",  #721 (line in Coconut source)
    "tableBesselN",  #722 (line in Coconut source)
    "osc",  #723 (line in Coconut source)
    "oscI",  #724 (line in Coconut source)
    "oscFixed",  #725 (line in Coconut source)
    "oscDur",  #726 (line in Coconut source)
    "oscDurI",  #727 (line in Coconut source)
    "oscPartials",  #728 (line in Coconut source)
    "PluckDecayMethod",  #729 (line in Coconut source)
    "SimpleAveraging",  #730 (line in Coconut source)
    "WeightedAveraging",  #731 (line in Coconut source)
    "pluck",  #732 (line in Coconut source)
    "delayLine",  #733 (line in Coconut source)
    "delayLineT",  #734 (line in Coconut source)
    "delayLine1",  #735 (line in Coconut source)
    "noiseWhite",  #736 (line in Coconut source)
    "noiseBLI",  #737 (line in Coconut source)
    "noiseBLH",  #738 (line in Coconut source)
    "balance",  #739 (line in Coconut source)
    "filterLowPass",  #740 (line in Coconut source)
    "filterHighPass",  #741 (line in Coconut source)
    "filterBandPass",  #742 (line in Coconut source)
    "filterBandStop",  #743 (line in Coconut source)
    "filterLowPassBW",  #744 (line in Coconut source)
    "filterHighPassBW",  #745 (line in Coconut source)
    "filterBandPassBW",  #746 (line in Coconut source)
    "filterBandStopBW",  #747 (line in Coconut source)
    "filterComb",  #748 (line in Coconut source)
    "envLine",  #749 (line in Coconut source)
    "envExpon",  #750 (line in Coconut source)
    "envLineSeg",  #751 (line in Coconut source)
    "envExponSeg",  #752 (line in Coconut source)
    "envASR",  #753 (line in Coconut source)
    "envCSEnvlpx",  #754 (line in Coconut source)
    "samples",  #755 (line in Coconut source)
    "milliseconds",  #756 (line in Coconut source)
    "seconds",  #757 (line in Coconut source)
    "countTime"]  #758 (line in Coconut source)
