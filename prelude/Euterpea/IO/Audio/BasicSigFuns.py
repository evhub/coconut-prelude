#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2d578f2

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


def _interpolated(  #75 (line in Coconut source)
    between: _coconut.typing.Callable[[float, float, float], float],  #76 (line in Coconut source)
    start: float,  #77 (line in Coconut source)
    segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Callable[[float], float]:  #78 (line in Coconut source)
    """A function that goes from one point to the next (between is given both, and how far it is from the first)."""  #80 (line in Coconut source)
    placed = _with_ends(segments)  #81 (line in Coconut source)
    starts = [start, *map(_coconut.operator.itemgetter((1)), segments)]  #82 (line in Coconut source)

    def value(x: float) -> float:  #84 (line in Coconut source)
        here = [  #85 (line in Coconut source)
            y2 if length <= 0 else between(y1, y2, (x - at) / length)  #86 (line in Coconut source)
            for (at, length, y2), y1 in zip(placed, starts) if x <= at + length]  #87 (line in Coconut source)
        return here[0] if here else starts[-1] if segments else 0.0  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"float": lambda: float})  #84 (line in Coconut source)


    return value  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpolated)  #75 (line in Coconut source)


def _straight(y1: float, y2: float, x: float) -> float:  #94 (line in Coconut source)
    return y1 + (y2 - y1) * x  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_straight)  #94 (line in Coconut source)


def _curved(y1: float, y2: float, x: float) -> float:  #97 (line in Coconut source)
    return abs(y2 - y1) * (_math.exp(1 - x if y2 < y1 else x) - 1) / (_math.e - 1) + min(y1, y2)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curved)  #97 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def tableLinear(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #101 (line in Coconut source)
    """
    tableLinear :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    -- straight lines
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), False, size)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinear)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def tableLinearN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #109 (line in Coconut source)
    """
    tableLinearN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    -- (the functions whose names end in N make tables whose loudest sample
    --  is 1 or -1)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_straight, start, segments), True, size)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLinearN)  #109 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def tableExpon(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #118 (line in Coconut source)
    """
    tableExpon :: Int -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), False, size)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExpon)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def tableExponN(size: int, start: float, segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Table:  #125 (line in Coconut source)
    """
    tableExponN :: TableSize -> StartPt -> [(SegLength, EndPt)] -> Table
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_interpolated(_curved, start, segments), True, size)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableExponN)  #125 (line in Coconut source)


def _sines(partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> _coconut.typing.Callable[[float], float]:  #132 (line in Coconut source)
    return lambda x: sum(  #133 (line in Coconut source)
        (strength * _math.sin(2 * _math.pi * (x * n + degrees / 360))  #134 (line in Coconut source)
        for n, strength, degrees in partials))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sines)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def tableSines3(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #139 (line in Coconut source)
    """
    tableSines3 :: Int -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    -- sines, whose phases are in degrees
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), False, size)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def tableSines3N(size: int, partials: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]) -> Table:  #147 (line in Coconut source)
    """
    tableSines3N :: TableSize -> [(PartialNum, PartialStrength, PhaseOffset)] -> Table
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_sines(partials), True, size)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines3N)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _harmonics(strengths: _coconut.typing.Sequence[float]) -> _coconut.typing.Callable[[float], float]:  #154 (line in Coconut source)
    return _coconut_tail_call_of(_sines)([(i + 1, strength, 0) for i, strength in enumerate(strengths)])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_harmonics)  #154 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def tableSines(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #158 (line in Coconut source)
    """
    tableSines :: Int -> [PartialStrength] -> Table
    -- how loud each partial is, from the first
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), False, size)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSines)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def tableSinesN(size: int, strengths: _coconut.typing.Sequence[float]) -> Table:  #166 (line in Coconut source)
    """
    tableSinesN :: TableSize -> [PartialStrength] -> Table
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_harmonics(strengths), True, size)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableSinesN)  #166 (line in Coconut source)


def _bessel(end: float) -> _coconut.typing.Callable[[float], float]:  #173 (line in Coconut source)
    return lambda x: _math.log(1 + sum(  #174 (line in Coconut source)
        (c * (x * end / 3.75)**(2 * (i + 1))  #175 (line in Coconut source)
        for i,  #176 (line in Coconut source)
        c in enumerate(  #177 (line in Coconut source)
            [3.5156229, 3.0899424, 1.2067492, 0.2659732, 0.0360768, 0.0045813]))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bessel)  #173 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def tableBessel(size: int, end: float) -> Table:  #183 (line in Coconut source)
    """
    tableBessel :: Int -> Double -> Table
    -- the logarithm of a Bessel function, from 0 to some number
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), False, size)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBessel)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def tableBesselN(size: int, end: float) -> Table:  #191 (line in Coconut source)
    """
    tableBesselN :: TableSize -> Double -> Table
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(funToTable)(_bessel(end), True, size)  #195 (line in Coconut source)


# Oscillators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBesselN)  #191 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _phases(start: float) -> SigFun[float, float]:  #201 (line in Coconut source)
    return _coconut_tail_call_of(delayed)(  #201 (line in Coconut source)
        start, lambda rate: lambda phase, freq: (phase + freq / rate) % 1)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phases)  #201 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def osc(table: Table, phase: float) -> SigFun[float, float]:  #206 (line in Coconut source)
    """
    osc :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- reads the table over and over, as many times in a second as its input
    --  is, from a place between 0 and 1
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read(table))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(osc)  #206 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def oscI(table: Table, phase: float) -> SigFun[float, float]:  #215 (line in Coconut source)
    """
    oscI :: Clock p => Table -> Double -> ArrowP a p Double Double
    -- osc, but between two of the table's samples it's between them too
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_phases(phase).__fmap__)(_read_between(table))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscI)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def oscFixed(freq: float) -> SigFun[T.Any, float]:  #223 (line in Coconut source)
    """
    oscFixed :: Clock p => Double -> ArrowP a p () Double
    -- a sine
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: _math.sin(2 * _math.pi * freq * i / rate), count(2)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscFixed)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _once(  #231 (line in Coconut source)
    read: _coconut.typing.Callable[[float], float],  #232 (line in Coconut source)
    table: Table,  #233 (line in Coconut source)
    wait: float,  #234 (line in Coconut source)
    d: float  #235 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #236 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #237 (line in Coconut source)
        first, size = samplesUntil(wait, rate), d * rate  #238 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #239 (line in Coconut source)
            _itertools.repeat(table.samples[0], first),  #240 (line in Coconut source)
            map(  #241 (line in Coconut source)
                lambda i: read((first + i - wait * rate) / size),  #242 (line in Coconut source)
                range(samplesUntil(wait + d, rate) - first)),  #243 (line in Coconut source)
            _itertools.repeat(table.samples[table.size - 1]))  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #237 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #231 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def oscDur(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #251 (line in Coconut source)
    """
    oscDur :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    -- reads the table once, after some seconds, for some seconds
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read(table), table, wait, d)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDur)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def oscDurI(table: Table, wait: float, d: float) -> SigFun[T.Any, float]:  #259 (line in Coconut source)
    """
    oscDurI :: Clock p => Table -> Double -> Double -> ArrowP a p () Double
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_once)(_read_between(table), table, wait, d)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscDurI)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def oscPartials(table: Table, phase: float) -> SigFun[(_coconut.typing.Tuple[float, int]), float]:  #266 (line in Coconut source)
    """
    oscPartials :: Clock p => Table -> Double -> Signal p (Double, Int) Double
    -- the average of that many harmonics
    """  #270 (line in Coconut source)
    read = _read(table)  #271 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #273 (line in Coconut source)
    else:  #272 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #272 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #272 (line in Coconut source)
                at = _coconut_sentinel  #272 (line in Coconut source)
                n = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((at, n))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #272 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((at, n))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_match_temp_0[0]  #272 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[1]  #272 (line in Coconut source)
            if _coconut_match_kwargs:  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((at, n))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            at = _coconut_match_set_name_at  #272 (line in Coconut source)
            n = _coconut_match_set_name_n  #272 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #272 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((at, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
            return sum((read(at * i % 1) for i in range(1, n + 1))) / n  #273 (line in Coconut source)

    return _coconut_tail_call_of(_phases(phase).__first__().__fmap__)(  #272 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(sum((read(at * i % 1) for i in range(1, n + 1))) / n) for [at, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oscPartials)  #266 (line in Coconut source)


class _coconut_union_PluckDecayMethod(_coconut.union_base):  #277 (line in Coconut source)
    """
    data PluckDecayMethod = SimpleAveraging | StretchedAveraging Double | SimpleDrum Double | ...
    -- (those that Haskell's pluck doesn't implement aren't here)
    """  #281 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SimpleAveraging], _coconut.typing.Type[WeightedAveraging]], ...]]'  #277 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PluckDecayMethod]]'  #277 (line in Coconut source)
    else:  #277 (line in Coconut source)
        _coconut_union_variants = ('SimpleAveraging', 'WeightedAveraging')  #277 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PluckDecayMethod'))(_coconut_union_PluckDecayMethod)  #277 (line in Coconut source)
class SimpleAveraging(_coconut_union_PluckDecayMethod, _coconut.collections.namedtuple("SimpleAveraging", ()), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ()  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

class WeightedAveraging(_coconut_union_PluckDecayMethod, _coconut.typing.NamedTuple("WeightedAveraging", [("this", 'float'), ("before", 'float')]), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('this', 'before')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        this: float  #283 (line in Coconut source)
        before: float  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (this, before,) = _coconut.data_field_getters(2)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('this', 'before'))  #283 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    PluckDecayMethod = SimpleAveraging | WeightedAveraging  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union_variants__ = (SimpleAveraging, WeightedAveraging)  #277 (line in Coconut source)
    _coconut_union_PluckDecayMethod.__union__ = _coconut_union_PluckDecayMethod  #277 (line in Coconut source)
    PluckDecayMethod = _coconut_union_PluckDecayMethod  #277 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def pluck(table: Table, freq: float, method: PluckDecayMethod) -> SigFun[T.Any, float]:  #286 (line in Coconut source)
    """
    pluck :: Clock p => Table -> Double -> PluckDecayMethod -> Signal p Double Double
    -- a string, which starts as the table is, and gets smoother as it sounds
    """  #290 (line in Coconut source)
    this, before = (0.5, 0.5) if (isinstance)(method, SimpleAveraging) else method  # type: ignore  #291 (line in Coconut source)
    read = _read(table)  #292 (line in Coconut source)

    def smoothed(state: (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float])) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], float]):  #294 (line in Coconut source)
        string, last = state  #295 (line in Coconut source)
        return (  #296 (line in Coconut source)
            [this * z + before * z1 for z, z1 in zip(string, [last, *string])],  #297 (line in Coconut source)
            string[-1])  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothed, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #294 (line in Coconut source)


    def sounds(rate: float) -> _coconut.typing.Iterable[float]:  #301 (line in Coconut source)
        size = max(64, int(rate / freq))  #302 (line in Coconut source)
        return (  #303 (line in Coconut source)
            (flatten)(  #306 (line in Coconut source)
            (map)(_coconut.operator.itemgetter((0)),  #305 (line in Coconut source)
            _coconut_iter_getitem(iterate(smoothed, ([*(read(i / size) for i in range(size)), 0.0], 0.0)), _coconut.slice(1, None)))))  #304 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sounds, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #301 (line in Coconut source)


    return _coconut_tail_call_of(source)(sounds)  #309 (line in Coconut source)


# Delays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pluck)  #286 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _delay_from(contents: _coconut.typing.Callable[[float], _coconut.typing.Sequence[float]]) -> SigFun[float, float]:  #315 (line in Coconut source)
    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #316 (line in Coconut source)
        now, before = _itertools.tee(xs)  #317 (line in Coconut source)
        return iter(map(lambda _, y: y, now, _itertools.chain(contents(rate), before)))  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #316 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay_from)  #315 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def delayLine(seconds_: float) -> SigFun[float, float]:  #323 (line in Coconut source)
    """
    delayLine :: Clock p => Double -> Signal p Double Double
    -- (one sample later than that, as in Haskell)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda rate: [0.0,] * (int(rate * seconds_) + 1))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine)  #323 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def delayLineT(size: int, table: Table) -> SigFun[float, float]:  #331 (line in Coconut source)
    """
    delayLineT :: Clock p => Int -> Table -> Signal p Double Double
    -- by that many samples, which are the table's at first
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_delay_from)(lambda _: [*map(lambda i: _read(table)(i / size), range(size)), 0.0])  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLineT)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def delayLine1(longest: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #339 (line in Coconut source)
    """
    delayLine1 :: Clock p => Double -> Signal p (Double, Double) Double
    -- a signal, and how long to delay it, up to the longest there can be
    """  #343 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #345 (line in Coconut source)
        size = int(rate * longest) + 1  #346 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #347 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #349 (line in Coconut source)
            x, wait = sample  #350 (line in Coconut source)
            y = past[-1 - int(rate * min(longest, wait))]  #351 (line in Coconut source)
            past.append(x)  # NOQA (this run's own)  #352 (line in Coconut source)
            return y  #353 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #349 (line in Coconut source)


        return iter(map(step, xs))  #355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #345 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #357 (line in Coconut source)


# Noise:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayLine1)  #339 (line in Coconut source)


def _randoms(seed: int) -> T.Iterator[float]:  # type: ignore  #363 (line in Coconut source)
    return iter(_random.Random(seed).random, None)  # type: ignore  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_randoms)  # type: ignore  #363 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def noiseWhite(seed: int) -> SigFun[T.Any, float]:  #366 (line in Coconut source)
    """
    noiseWhite :: Int -> Signal p () Double
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda _: (x * 2 - 1 for x in _randoms(seed)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseWhite)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _noise_at(  #373 (line in Coconut source)
    between: _coconut.typing.Callable[[float, float, float], float],  #374 (line in Coconut source)
    seed: int  #375 (line in Coconut source)
    ) -> SigFun[float, float]:  #376 (line in Coconut source)
    """Noise that has as many random numbers in a second as its input is."""  #377 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[float]) -> T.Iterator[float]:  #379 (line in Coconut source)
        numbers = _randoms(seed)  #380 (line in Coconut source)

        def step(state: (_coconut.typing.Tuple[float, float, float]), freq: float) -> (_coconut.typing.Tuple[float, float, float]):  #382 (line in Coconut source)
            since, x1, x2 = state  #383 (line in Coconut source)
            return (  #384 (line in Coconut source)
                (since + 1, x1, x2)  #385 (line in Coconut source)
                if since + 1 < rate / freq  #386 (line in Coconut source)
                else (0, x2, next(numbers)))  #387 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #382 (line in Coconut source)


        now, before = _itertools.tee(xs)  #390 (line in Coconut source)
        states = _itertools.accumulate(  #391 (line in Coconut source)
            before, step, initial=(0, next(numbers), next(numbers)))  #392 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_lambda_1 = (lambda freq, _coconut_lambda_arg_1: ([(between(  #397 (line in Coconut source)
                            x1, x2, since * freq / rate  #398 (line in Coconut source)
                        ) * 2 - 1) for  #399 (line in Coconut source)
                        [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #397 (line in Coconut source)
        else:  #394 (line in Coconut source)
            @_coconut_match_params('2 freq, _coconut_match_arg_1')  #394 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
                if TYPE_CHECKING:  #394 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_sentinel  #394 (line in Coconut source)
                    _coconut_match_set_name_since = _coconut_sentinel  #394 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_sentinel  #394 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_sentinel  #394 (line in Coconut source)
                    freq = _coconut_sentinel  #394 (line in Coconut source)
                    since = _coconut_sentinel  #394 (line in Coconut source)
                    x1 = _coconut_sentinel  #394 (line in Coconut source)
                    x2 = _coconut_sentinel  #394 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("freq" not in _coconut_match_kwargs)):  #394 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (freq, (since, x1, x2))', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)
                _coconut_match_set_name_freq = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #394 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #394 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (freq, (since, x1, x2))', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)
                _coconut_match_set_name_since = _coconut_match_temp_1[0]  #394 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_match_temp_1[1]  #394 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_1[2]  #394 (line in Coconut source)
                if _coconut_match_kwargs:  #394 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (freq, (since, x1, x2))', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)
                freq = _coconut_match_set_name_freq  #394 (line in Coconut source)
                since = _coconut_match_set_name_since  #394 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #394 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #394 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #394 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (freq, (since, x1, x2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #394 (line in Coconut source)
                return between(  #397 (line in Coconut source)
                                x1, x2, since * freq / rate  #398 (line in Coconut source)
                            ) * 2 - 1  #399 (line in Coconut source)

        return iter(  #394 (line in Coconut source)
            map((  #395 (line in Coconut source)
                    ((lambda freq, _coconut_lambda_arg_1: ([(between(  #397 (line in Coconut source)
                        x1, x2, since * freq / rate  #398 (line in Coconut source)
                    ) * 2 - 1) for  #399 (line in Coconut source)
                    [since, x1, x2] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #397 (line in Coconut source)
                now,  #401 (line in Coconut source)
                states))  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #379 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noise_at)  #373 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def noiseBLI(seed: int) -> SigFun[float, float]:  #409 (line in Coconut source)
    """
    noiseBLI :: Clock p => Int -> Signal p Double Double
    -- with straight lines between the random numbers
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(_straight, seed)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLI)  #409 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def noiseBLH(seed: int) -> SigFun[float, float]:  #417 (line in Coconut source)
    """
    noiseBLH :: Clock p => Int -> Signal p Double Double
    -- which stays at each one until the next
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(_noise_at)(lambda x1, *_: x1, seed)  #422 (line in Coconut source)


# Filters:


#: what's filtered, which is first in every filter's input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noiseBLH)  #417 (line in Coconut source)


_signal: SigFun[T.Any, float] = SigFun.__arr__(lambda x: x[0])  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #429 (line in Coconut source)


@_lru_cache(256)  #432 (line in Coconut source)
def _averaging(freq: float, rate: float) -> (_coconut.typing.Tuple[float, float]):  #433 (line in Coconut source)
    """How much of its input, and of its state, a low-pass filter has next."""  #434 (line in Coconut source)
    b = 2 - _math.cos(2 * _math.pi * freq / rate)  #435 (line in Coconut source)
    kept = b - _math.sqrt(b * b - 1)  #436 (line in Coconut source)
    return (1 - kept, kept)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaging)  #432 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def balance(freq: int) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #440 (line in Coconut source)
    """
    balance :: Clock p => Int -> Signal p (Double, Double) Double
    -- the first signal, as loud as the second
    """  #444 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #446 (line in Coconut source)
        new, old = _averaging(freq, rate)  #447 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #448 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_sentinel  #448 (line in Coconut source)
                sigs = _coconut_sentinel  #448 (line in Coconut source)
                refs = _coconut_sentinel  #448 (line in Coconut source)
                sig = _coconut_sentinel  #448 (line in Coconut source)
                ref = _coconut_sentinel  #448 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #448 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #448 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #448 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sigs, refs), (sig, ref))', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #448 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1]  #448 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #448 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sigs, refs), (sig, ref))', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #448 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sigs, refs), (sig, ref))', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)
            _coconut_match_set_name_sigs = _coconut_match_temp_2[0]  #448 (line in Coconut source)
            _coconut_match_set_name_refs = _coconut_match_temp_2[1]  #448 (line in Coconut source)
            _coconut_match_set_name_sig = _coconut_match_temp_3[0]  #448 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_match_temp_3[1]  #448 (line in Coconut source)
            if _coconut_match_kwargs:  #448 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sigs, refs), (sig, ref))', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)
            sigs = _coconut_match_set_name_sigs  #448 (line in Coconut source)
            refs = _coconut_match_set_name_refs  #448 (line in Coconut source)
            sig = _coconut_match_set_name_sig  #448 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #448 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #448 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sigs, refs), (sig, ref))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #448 (line in Coconut source)
            return (new * sig * sig + old * sigs, new * ref * ref + old * refs)  #450 (line in Coconut source)

        return (_coconut_lambda_2)  #448 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #446 (line in Coconut source)


    both: SigFun[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), (_coconut.typing.Tuple[float, float])])] = SigFun.__arr__(  #454 (line in Coconut source)
        lambda x: (x, x))  #455 (line in Coconut source)
    if TYPE_CHECKING:  #457 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(  #459 (line in Coconut source)
                    refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #460 (line in Coconut source)
                [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #459 (line in Coconut source)
    else:  #457 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #457 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_match_set_name_sigs = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_sig = _coconut_sentinel  #457 (line in Coconut source)
                sigs = _coconut_sentinel  #457 (line in Coconut source)
                refs = _coconut_sentinel  #457 (line in Coconut source)
                sig = _coconut_sentinel  #457 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((sigs, refs), (sig, _)))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #457 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((sigs, refs), (sig, _)))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #457 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_4[1]  #457 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((sigs, refs), (sig, _)))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
            _coconut_match_set_name_sigs = _coconut_match_temp_5[0]  #457 (line in Coconut source)
            _coconut_match_set_name_refs = _coconut_match_temp_5[1]  #457 (line in Coconut source)
            _coconut_match_set_name_sig = _coconut_match_temp_6[0]  #457 (line in Coconut source)
            if _coconut_match_kwargs:  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((sigs, refs), (sig, _)))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
            sigs = _coconut_match_set_name_sigs  #457 (line in Coconut source)
            refs = _coconut_match_set_name_refs  #457 (line in Coconut source)
            sig = _coconut_match_set_name_sig  #457 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #457 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((sigs, refs), (sig, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #457 (line in Coconut source)
            return sig * _math.sqrt(  #459 (line in Coconut source)
                        refs / sigs if sigs else refs)  #460 (line in Coconut source)

    return _coconut_tail_call_of(both.__andThen__(delayed((0.0, 0.0), step).__first__()).__fmap__)(  #457 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(sig * _math.sqrt(  #459 (line in Coconut source)
                refs / sigs if sigs else refs)) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #460 (line in Coconut source)
            [sigs, refs] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [sig, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(balance)  #440 (line in Coconut source)


def _averaged(rate: float, y: float, sig: float, freq: float) -> float:  #466 (line in Coconut source)
    new, old = _averaging(freq, rate)  #467 (line in Coconut source)
    return new * sig + old * y  #468 (line in Coconut source)


#: filterLowPass :: Clock p => Signal p (Double, Double) Double
#: -- a signal, and the frequency at which it's half as loud
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_averaged)  #466 (line in Coconut source)


filterLowPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = delayed(  #473 (line in Coconut source)
    0.0, lambda rate: lambda y, sample: _averaged(rate, y, *sample))  #474 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)

#: filterHighPass :: Clock p => Signal p (Double, Double) Double
filterHighPass: SigFun[(_coconut.typing.Tuple[float, float]), float] = _signal - filterLowPass  #478 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #478 (line in Coconut source)


@_lru_cache(256)  #481 (line in Coconut source)
def _resonance(  #482 (line in Coconut source)
    scale: int,  #483 (line in Coconut source)
    center: float,  #484 (line in Coconut source)
    width: float,  #485 (line in Coconut source)
    rate: float) -> (  #486 (line in Coconut source)
    _coconut.typing.Tuple[float, float, float]):  #487 (line in Coconut source)
    c3 = _math.exp(-width * 2 * _math.pi / rate)  #488 (line in Coconut source)
    c2 = 4 * c3 * _math.cos(center * 2 * _math.pi / rate) / (c3 + 1)  #489 (line in Coconut source)
    c1 = (  #490 (line in Coconut source)
        (1 - c3) * _math.sqrt(1 - c2 * c2 / (4 * c3)) if scale == 1  #491 (line in Coconut source)
        else _math.sqrt(((c3 + 1)**2 - c2 * c2) * (1 - c3) / (c3 + 1)) if scale == 2  #492 (line in Coconut source)
        else 1.0)  #493 (line in Coconut source)
    return (c1, c2, c3)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resonance)  #481 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def filterBandPass(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #498 (line in Coconut source)
    """
    filterBandPass :: Clock p => Int -> Signal p (Double, Double, Double) Double
    -- a signal, the frequency at the center, and how wide the band is. The
    --  scale is 1 to leave the center as loud as it was, 2 for noise to stay
    --  as loud as it was, and 0 to not change how loud it is
    """  #504 (line in Coconut source)

    def step(  #506 (line in Coconut source)
        rate: float,  #507 (line in Coconut source)
        state: (_coconut.typing.Tuple[float, float]),  #508 (line in Coconut source)
        sample: (_coconut.typing.Tuple[float, float, float])) -> (  #509 (line in Coconut source)
        _coconut.typing.Tuple[float, float]):  #510 (line in Coconut source)
        y1, y2 = state  #511 (line in Coconut source)
        sig, center, width = sample  #512 (line in Coconut source)
        c1, c2, c3 = _resonance(scale, center, width, rate)  #513 (line in Coconut source)
        return (c1 * sig + c2 * y1 - c3 * y2, y1)  #514 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #506 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0), lambda rate: _coconut_partial(step, rate), lambda state: state[0])  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandPass)  #498 (line in Coconut source)


def filterBandStop(scale: int) -> SigFun[(_coconut.typing.Tuple[float, float, float]), float]:  #519 (line in Coconut source)
    """
    filterBandStop :: Clock p => Int -> Signal p (Double, Double, Double) Double
    """  #522 (line in Coconut source)
    return _signal - filterBandPass(scale)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBandStop)  #519 (line in Coconut source)


if TYPE_CHECKING:  #526 (line in Coconut source)
    _Coefficients = _coconut.TypeAliasType("_Coefficients", '(_coconut.typing.Tuple[float, float, float, float, float])')  # type: _coconut.typing.TypeAlias  #526 (line in Coconut source)
else:  #526 (line in Coconut source)
    _Coefficients = _coconut_type_alias('_Coefficients', '(_coconut.typing.Tuple[float, float, float, float, float])', _coconut.globals())  #526 (line in Coconut source)



@_lru_cache(256)  #529 (line in Coconut source)
def _low_pass(freq: float, rate: float) -> _Coefficients:  #530 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * freq)  #531 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #532 (line in Coconut source)
    return (a, 2 * a, a, 2 * (1 - c * c) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_pass)  #529 (line in Coconut source)


@_lru_cache(256)  #536 (line in Coconut source)
def _high_pass(freq: float, rate: float) -> _Coefficients:  #537 (line in Coconut source)
    c = _math.tan(_math.pi / rate * freq)  #538 (line in Coconut source)
    a = 1 / (1 + _math.sqrt(2) * c + c * c)  #539 (line in Coconut source)
    return (a, -2 * a, a, 2 * (c * c - 1) * a, (1 - _math.sqrt(2) * c + c * c) * a)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_high_pass)  #536 (line in Coconut source)


@_lru_cache(256)  #543 (line in Coconut source)
def _band_pass(center: float, width: float, rate: float) -> _Coefficients:  #544 (line in Coconut source)
    c = 1 / _math.tan(_math.pi / rate * width)  #545 (line in Coconut source)
    a = 1 / (1 + c)  #546 (line in Coconut source)
    return (a, 0, -a, -c * 2 * _math.cos(2 * _math.pi / rate * center) * a, (c - 1) * a)  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_pass)  #543 (line in Coconut source)


@_lru_cache(256)  #550 (line in Coconut source)
def _band_stop(center: float, width: float, rate: float) -> _Coefficients:  #551 (line in Coconut source)
    c = _math.tan(_math.pi / rate * width)  #552 (line in Coconut source)
    a = 1 / (1 + c)  #553 (line in Coconut source)
    middle = -2 * _math.cos(2 * _math.pi / rate * center) * a  #554 (line in Coconut source)
    return (a, middle, a, middle, (1 - c) * a)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_band_stop)  #550 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _butterworth(coefficients: _coconut.typing.Callable[..., _Coefficients]) -> SigFun[T.Any, float]:  #558 (line in Coconut source)
    """A filter of a signal, by numbers that go by the rest of the input."""  #559 (line in Coconut source)

    def step(rate: float) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #561 (line in Coconut source)
        def next_(state: (_coconut.typing.Tuple[float, float, float]), sample: T.Any) -> (_coconut.typing.Tuple[float, float, float]):  #562 (line in Coconut source)
            _, t1, t2 = state  #563 (line in Coconut source)
            sig, *how = sample  #564 (line in Coconut source)
            a1, a2, a3, a4, a5 = coefficients(*how, rate)  #565 (line in Coconut source)
            t = sig - a4 * t1 - a5 * t2  #566 (line in Coconut source)
            return (t * a1 + a2 * t1 + a3 * t2, t, t1)  #567 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "T": lambda: T})  #562 (line in Coconut source)


        return next_  #569 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #561 (line in Coconut source)


    return _coconut_tail_call_of(stateful)((0.0, 0.0, 0.0), step, lambda state: state[0])  #571 (line in Coconut source)


#: filterLowPassBW :: Clock p => Signal p (Double, Double) Double
#: -- a Butterworth filter, as the others whose names end in BW are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_butterworth)  #558 (line in Coconut source)


filterLowPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_low_pass)  #576 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #576 (line in Coconut source)

#: filterHighPassBW :: Clock p => Signal p (Double, Double) Double
filterHighPassBW: SigFun[(_coconut.typing.Tuple[float, float]), float] = _butterworth(_high_pass)  #579 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #579 (line in Coconut source)

#: filterBandPassBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandPassBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_pass)  #582 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #582 (line in Coconut source)

#: filterBandStopBW :: Clock p => Signal p (Double, Double, Double) Double
filterBandStopBW: SigFun[(_coconut.typing.Tuple[float, float, float]), float] = _butterworth(_band_stop)  #585 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #585 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def filterComb(loop_time: float) -> SigFun[(_coconut.typing.Tuple[float, float]), float]:  #588 (line in Coconut source)
    """
    filterComb :: Clock p => Double -> Signal p (Double, Double) Double
    -- echoes, that many seconds apart: a signal, and how long it takes until
    --  they're a thousandth as loud
    """  #593 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[(_coconut.typing.Tuple[float, float])]) -> T.Iterator[float]:  #595 (line in Coconut source)
        size = int(rate * loop_time) + 1  #596 (line in Coconut source)
        past: T.Deque[float] = _deque([0.0,] * size, maxlen=size)  #597 (line in Coconut source)

        def step(sample: (_coconut.typing.Tuple[float, float])) -> float:  #599 (line in Coconut source)
            sig, fade = sample  #600 (line in Coconut source)
            y = past[0]  #601 (line in Coconut source)
            past.append(sig + y * _math.exp(-6.9078 * loop_time / fade))  # NOQA (this run's own)  #602 (line in Coconut source)
            return y  #603 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #599 (line in Coconut source)


        return iter(map(step, xs))  #605 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut})  #595 (line in Coconut source)


    return _coconut_tail_call_of(SigFun)(run)  #607 (line in Coconut source)


# Envelopes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterComb)  #588 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def envLine(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #613 (line in Coconut source)
    """
    envLine :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- from one number to another in some seconds (and on from there)
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start + (end - start) * i / (rate * d), count()))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLine)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def envExpon(start: float, d: float, end: float) -> SigFun[T.Any, float]:  #621 (line in Coconut source)
    """
    envExpon :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- (neither can be 0)
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: start * (end / start)**(i / (rate * d)), count()))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExpon)  #621 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def _segments(  #629 (line in Coconut source)
    between: _coconut.typing.Callable[[float, float, float], float],  #630 (line in Coconut source)
    points: _coconut.typing.Sequence[float],  #631 (line in Coconut source)
    durations: _coconut.typing.Sequence[float]  #632 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #633 (line in Coconut source)
    """Through some points, with some seconds between them, and then staying at the last."""  #634 (line in Coconut source)

    @_coconut_tco  #636 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #636 (line in Coconut source)
        sizes = [d * rate for d in durations]  #637 (line in Coconut source)
        starts = [*scan((_coconut.operator.add), sizes, 0.0),]  #638 (line in Coconut source)
        within = flatten((  #639 (line in Coconut source)
                (between(y1, y2, (i - start) / size)  #641 (line in Coconut source)
                for i in range(samplesUntil(start, 1), samplesUntil(start + size, 1)))  #642 (line in Coconut source)
            for y1, y2, start, size in zip(points, points[1:], starts, sizes) if size > 0))  #644 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(within, _itertools.repeat(points[-1]))  #646 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #636 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #629 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def envLineSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #651 (line in Coconut source)
    """
    envLineSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    -- lines through some points, with some seconds between them (it stays at
    --  the last one, where Haskell's goes on as the last line does)
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(_straight, points, durations)  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envLineSeg)  #651 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def envExponSeg(points: _coconut.typing.Sequence[float], durations: _coconut.typing.Sequence[float]) -> SigFun[T.Any, float]:  #660 (line in Coconut source)
    """
    envExponSeg :: Clock p => [Double] -> [Double] -> Signal p () Double
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(_segments)(  #664 (line in Coconut source)
        lambda y1, y2, x: y1 * (y2 / y1)**x,  #665 (line in Coconut source)
        [max(0.001, points[0]), *points[1:]],  #666 (line in Coconut source)
        durations)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envExponSeg)  #660 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def envASR(rise: float, d: float, decay: float) -> SigFun[T.Any, float]:  #671 (line in Coconut source)
    """
    envASR :: Clock p => Double -> Double -> Double -> Signal p () Double
    -- up to 1 in some seconds, and down to 0 at the end of all of them
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(envLineSeg)([0, 1, 1, 0], [rise, d - rise - decay, decay])  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envASR)  #671 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def envCSEnvlpx(  #679 (line in Coconut source)
    rise: float,  #680 (line in Coconut source)
    d: float,  #681 (line in Coconut source)
    decay: float,  #682 (line in Coconut source)
    table: Table,  #683 (line in Coconut source)
    steady: float,  #684 (line in Coconut source)
    end: float  #685 (line in Coconut source)
    ) -> SigFun[T.Any, float]:  #686 (line in Coconut source)
    """
    envCSEnvlpx :: Clock p => Double -> Double -> Double -> Table -> Double -> Double -> Signal p () Double
    -- goes up as the table does, changes by a factor until it's time to
    --  end, and then by another one
    """  #691 (line in Coconut source)
    read = _read(table)  #692 (line in Coconut source)

    @_coconut_tco  #694 (line in Coconut source)
    def samples_at(rate: float) -> _coconut.typing.Iterable[float]:  #694 (line in Coconut source)
        rising = samplesUntil(rise, rate)  #695 (line in Coconut source)
        staying = max(samplesUntil(d - decay, rate) - rising, 0)  #696 (line in Coconut source)
        top = (  #697 (line in Coconut source)
            read(min((rising - 1) / (rise * rate + 0.5), 1))  #698 (line in Coconut source)
            if rising  #699 (line in Coconut source)
            else table.samples[0])  #700 (line in Coconut source)
        step1 = steady**(1 / ((d - rise - decay) * rate + 0.5))  #702 (line in Coconut source)
        step2 = end**(1 / (rate * decay))  #703 (line in Coconut source)
        after = top * step1**staying  #704 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.chain)(  #705 (line in Coconut source)
            (read(i / (rise * rate + 0.5)) for i in range(rising)),  #706 (line in Coconut source)
            (top * step1**(i + 1) for i in range(staying)),  #707 (line in Coconut source)
            map(lambda i: after * step2**(i + 1), count()))  #708 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #694 (line in Coconut source)


    return _coconut_tail_call_of(source)(samples_at)  #711 (line in Coconut source)


# Events, which are Maybes:


#: samples :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(envCSEnvlpx)  #679 (line in Coconut source)


samples: SigFun[T.Any, Maybe[Unit]] = constA(Just(()))  #718 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #718 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _every(d: float) -> SigFun[T.Any, Maybe[Unit]]:  #721 (line in Coconut source)
    return _coconut_tail_call_of(source)(lambda rate: map(lambda i: Just(()) if i % (rate * d) < 1 else nothing, count()))  #722 (line in Coconut source)


#: milliseconds :: Clock p => Signal p () (SEvent ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #721 (line in Coconut source)


milliseconds: SigFun[T.Any, Maybe[Unit]] = _every(1 / 1000)  #726 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #726 (line in Coconut source)

#: seconds :: Clock p => Signal p () (SEvent ())
seconds: SigFun[T.Any, Maybe[Unit]] = _every(1)  #729 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #729 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def countTime(n: int, ticks: SigFun[T.Any, Maybe[Unit]]) -> SigFun[T.Any, Maybe[Unit]]:  #732 (line in Coconut source)
    """
    countTime :: Clock p => Int -> Signal p () (SEvent ()) -> Signal p () (SEvent ())
    -- one event for each n of them (a sample after it)
    """  #736 (line in Coconut source)
    return _coconut_tail_call_of(ticks.__andThen__)(  #737 (line in Coconut source)
        delayed(0, lambda _: lambda i, event: i % n + ((isinstance)(event, Just))).__fmap__(  #738 (line in Coconut source)
            lambda i: Just(()) if i == n else nothing))  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTime)  #732 (line in Coconut source)


__all__ = [  #744 (line in Coconut source)
    "constA",  #745 (line in Coconut source)
    "Table",  #746 (line in Coconut source)
    "funToTable",  #747 (line in Coconut source)
    "tableLinear",  #748 (line in Coconut source)
    "tableLinearN",  #749 (line in Coconut source)
    "tableExpon",  #750 (line in Coconut source)
    "tableExponN",  #751 (line in Coconut source)
    "tableSines3",  #752 (line in Coconut source)
    "tableSines3N",  #753 (line in Coconut source)
    "tableSines",  #754 (line in Coconut source)
    "tableSinesN",  #755 (line in Coconut source)
    "tableBessel",  #756 (line in Coconut source)
    "tableBesselN",  #757 (line in Coconut source)
    "osc",  #758 (line in Coconut source)
    "oscI",  #759 (line in Coconut source)
    "oscFixed",  #760 (line in Coconut source)
    "oscDur",  #761 (line in Coconut source)
    "oscDurI",  #762 (line in Coconut source)
    "oscPartials",  #763 (line in Coconut source)
    "PluckDecayMethod",  #764 (line in Coconut source)
    "SimpleAveraging",  #765 (line in Coconut source)
    "WeightedAveraging",  #766 (line in Coconut source)
    "pluck",  #767 (line in Coconut source)
    "delayLine",  #768 (line in Coconut source)
    "delayLineT",  #769 (line in Coconut source)
    "delayLine1",  #770 (line in Coconut source)
    "noiseWhite",  #771 (line in Coconut source)
    "noiseBLI",  #772 (line in Coconut source)
    "noiseBLH",  #773 (line in Coconut source)
    "balance",  #774 (line in Coconut source)
    "filterLowPass",  #775 (line in Coconut source)
    "filterHighPass",  #776 (line in Coconut source)
    "filterBandPass",  #777 (line in Coconut source)
    "filterBandStop",  #778 (line in Coconut source)
    "filterLowPassBW",  #779 (line in Coconut source)
    "filterHighPassBW",  #780 (line in Coconut source)
    "filterBandPassBW",  #781 (line in Coconut source)
    "filterBandStopBW",  #782 (line in Coconut source)
    "filterComb",  #783 (line in Coconut source)
    "envLine",  #784 (line in Coconut source)
    "envExpon",  #785 (line in Coconut source)
    "envLineSeg",  #786 (line in Coconut source)
    "envExponSeg",  #787 (line in Coconut source)
    "envASR",  #788 (line in Coconut source)
    "envCSEnvlpx",  #789 (line in Coconut source)
    "samples",  #790 (line in Coconut source)
    "milliseconds",  #791 (line in Coconut source)
    "seconds",  #792 (line in Coconut source)
    "countTime"]  #793 (line in Coconut source)
