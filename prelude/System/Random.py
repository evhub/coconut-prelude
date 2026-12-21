#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffd17d64

# Compiled with Coconut version 3.4.0-post_dev4
# This file was compiled from ../../prelude-source/System/Random.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Random: pseudo-random numbers (the random package).

A StdGen is an immutable SplitMix64 generator, the one random >= 1.2 uses:
random and randomR return a value and the next generator, and split makes
two independent generators. Since Python can't dispatch on a return type,
random takes the type to generate first, as with a type application
(random @Int g):

    import prelude.System.Random as R

    g = R.mkStdGen(42)
    x, g2 = R.randomR((1, 6), g)          # a die roll and the next generator
    rolls = R.randomRs((1, 6), g)$[:10]   # an infinite iterator, sliced
    coin, _ = R.random(bool, g)

random and randomR handle int, float, bool, and str (one Char) values,
tuples (random(T.Tuple[int, bool], g)), and Enum/Bounded types such as
derived unions. A type can define the static methods
__random__(g) and __randomR__(bounds, g), returning (value, next
generator), to support them; a generator type defines __genWord64__ and
__split__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev4', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import os as _os  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.util import unalias  #29 (line in Coconut source)
from prelude.util import type_parts  #29 (line in Coconut source)
from prelude.base.enum import minBound  #30 (line in Coconut source)
from prelude.base.enum import maxBound  #30 (line in Coconut source)
from prelude.base.enum import fromEnum  #30 (line in Coconut source)
from prelude.base.enum import toEnum  #30 (line in Coconut source)
from prelude.base.enum import _is_enum  #30 (line in Coconut source)
from prelude.base.enum import _is_bounded_enum  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.Data.IORef import IORef  #32 (line in Coconut source)
from prelude.Data.IORef import readIORef  #32 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #32 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #32 (line in Coconut source)
from prelude.Data.Tuple import swap  #33 (line in Coconut source)


# SplitMix64:

_MASK64 = 2**64 - 1  #38 (line in Coconut source)
_GOLDEN_GAMMA = 0x9E3779B97F4A7C15  #39 (line in Coconut source)


def _shift_xor_multiply(n: int, k: int, z: int) -> int:  #42 (line in Coconut source)
    return ((z ^ (z >> n)) * k) & _MASK64  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_xor_multiply)  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _mix64(z: int) -> int:  #45 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 33))))((_shift_xor_multiply)(33, 0xC4CEB9FE1A85EC53, (_shift_xor_multiply)(33, 0xFF51AFD7ED558CCD, z)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64)  #45 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _mix64_variant13(z: int) -> int:  #54 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 31))))((_shift_xor_multiply)(27, 0x94D049BB133111EB, (_shift_xor_multiply)(30, 0xBF58476D1CE4E5B9, z)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64_variant13)  #54 (line in Coconut source)


def _mix_gamma(z: int) -> int:  #63 (line in Coconut source)
# an odd gamma with enough bit transitions
    _coconut_where_g_0 = _mix64_variant13(z) | 1  #66 (line in Coconut source)


    return (_coconut_where_g_0 if bin(_coconut_where_g_0 ^ (_coconut_where_g_0 >> 1)).count("1") >= 24 else _coconut_where_g_0 ^ 0xAAAAAAAAAAAAAAAA)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix_gamma)  #63 (line in Coconut source)


class StdGen(_coconut.typing.NamedTuple("StdGen", [("seed", 'int'), ("gamma", 'int')])):  #69 (line in Coconut source)
    """
    data StdGen  -- a SplitMix64 generator: StdGen(seed, gamma)
    """  #72 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('seed', 'gamma')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, gamma,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __genWord64__(self) -> (_coconut.typing.Tuple[int, StdGen]):  #74 (line in Coconut source)
        _coconut_where_seed2_0 = (self.seed + self.gamma) & _MASK64  #76 (line in Coconut source)

        return (_mix64(_coconut_where_seed2_0), StdGen(_coconut_where_seed2_0, self.gamma))  #75 (line in Coconut source)


    def __split__(self) -> (_coconut.typing.Tuple[StdGen, StdGen]):  #78 (line in Coconut source)
        _coconut_where_seed2_1 = (self.seed + self.gamma) & _MASK64  #80 (line in Coconut source)
        _coconut_where_seed3_0 = (_coconut_where_seed2_1 + self.gamma) & _MASK64  #81 (line in Coconut source)


        return (StdGen(_coconut_where_seed3_0, self.gamma), StdGen(_mix64(_coconut_where_seed2_1), _mix_gamma(_coconut_where_seed3_0)))  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def mkStdGen(n: int) -> StdGen:  #84 (line in Coconut source)
    """
    mkStdGen :: Int -> StdGen
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(StdGen)(_mix64(n & _MASK64), _mix_gamma((n + _GOLDEN_GAMMA) & _MASK64))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStdGen)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def genWord64(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #91 (line in Coconut source)
    """
    genWord64 :: RandomGen g => g -> (Word64, g)
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(g.__genWord64__)()  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def genWord32(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #98 (line in Coconut source)
    """
    genWord32 :: RandomGen g => g -> (Word32, g)
    -- the low 32 bits of genWord64
    """  #102 (line in Coconut source)
    @_coconut_mark_as_match  #103 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        _coconut_match_check_0 = False  #103 (line in Coconut source)
        _coconut_match_temp_0 = False  #103 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #103 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            w = _coconut_sentinel  #103 (line in Coconut source)
            g2 = _coconut_sentinel  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #103 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if _coconut_match_args_len == 1:  #103 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #103 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #103 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1[0]  #103 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_0 = True  #103 (line in Coconut source)
        if _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #103 (line in Coconut source)
                w = _coconut_match_set_name_w  #103 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #103 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #103 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #103 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)', _coconut_match_args)  #103 (line in Coconut source)
        return (w & 0xFFFFFFFF, g2)  #103 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(genWord64(g))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord32)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def split(g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #106 (line in Coconut source)
    """
    split :: RandomGen g => g -> (g, g)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(g.__split__)()  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def genWord64R(m: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #113 (line in Coconut source)
    """
    genWord64R :: RandomGen g => Word64 -> g -> (Word64, g)
    -- uniform in [0, m], by bitmask with rejection
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_bitmask_with_rejection)(m, g)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64R)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _bitmask_with_rejection(r: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #121 (line in Coconut source)
    """A uniform integer in [0, r], from as many 64-bit words as r needs."""  #122 (line in Coconut source)
    while True:  #121 (line in Coconut source)
        words = max(1, (r.bit_length() + 63) // 64)  #123 (line in Coconut source)
        mask = (1 << max(1, r.bit_length())) - 1  #124 (line in Coconut source)
        x, g2 = _gen_words(words, 0, g)  #125 (line in Coconut source)
        if x & mask <= r:  #126 (line in Coconut source)
            return (x & mask, g2)  #126 (line in Coconut source)
        try:  #126 (line in Coconut source)
            _coconut_tre_check_0 = _bitmask_with_rejection is _coconut_recursive_func_0  #126 (line in Coconut source)
        except _coconut.NameError:  #126 (line in Coconut source)
            _coconut_tre_check_0 = False  #126 (line in Coconut source)
        if _coconut_tre_check_0:  #126 (line in Coconut source)
            (r, g,) = (r, g2,)  #126 (line in Coconut source)
            continue  #126 (line in Coconut source)
        else:  #126 (line in Coconut source)
            return _coconut_tail_call_of(_bitmask_with_rejection)(r, g2)  #126 (line in Coconut source)
        return None  #121 (line in Coconut source)


_coconut_recursive_func_0 = _bitmask_with_rejection  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmask_with_rejection)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _gen_words(n: int, acc: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #129 (line in Coconut source)
    while True:  #129 (line in Coconut source)
        if n == 0:  #130 (line in Coconut source)
            return (acc, g)  #131 (line in Coconut source)
        w, g2 = genWord64(g)  #132 (line in Coconut source)
        try:  #133 (line in Coconut source)
            _coconut_tre_check_0 = _gen_words is _coconut_recursive_func_1  #133 (line in Coconut source)
        except _coconut.NameError:  #133 (line in Coconut source)
            _coconut_tre_check_0 = False  #133 (line in Coconut source)
        if _coconut_tre_check_0:  #133 (line in Coconut source)
            (n, acc, g,) = (n - 1, (acc << 64) | w, g2,)  #133 (line in Coconut source)
            continue  #133 (line in Coconut source)
        else:  #133 (line in Coconut source)
            return _coconut_tail_call_of(_gen_words)(n - 1, (acc << 64) | w, g2)  #133 (line in Coconut source)
        return None  #129 (line in Coconut source)





_coconut_recursive_func_1 = _gen_words  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_words)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def randomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #139 (line in Coconut source)
    """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #144 (line in Coconut source)
    lo, hi = bounds  #145 (line in Coconut source)
    if (defines)(type(lo), "__randomR__"):  #146 (line in Coconut source)
        return _coconut_tail_call_of(method(type(lo), "__randomR__"))(bounds, g)  #147 (line in Coconut source)
    _coconut_case_match_to_0 = lo  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #149 (line in Coconut source)
        _coconut_match_temp_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, bool):  #149 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_self_match(bool, _coconut_case_match_to_0)  #149 (line in Coconut source)
        _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        _coconut_case_match_check_0 = False  #149 (line in Coconut source)
        if not _coconut_case_match_check_0:  #149 (line in Coconut source)
            if _coconut_match_temp_2:  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)

        if not _coconut_case_match_check_0:  #149 (line in Coconut source)
            if not _coconut_match_temp_2:  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)


    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        @_coconut_mark_as_match  #150 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
            _coconut_match_check_1 = False  #150 (line in Coconut source)
            _coconut_match_temp_3 = False  #150 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                n = _coconut_sentinel  #150 (line in Coconut source)
                g2 = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #150 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #150 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #150 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #150 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #150 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)  #150 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4[0]  #150 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_4[1]  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #150 (line in Coconut source)
                    n = _coconut_match_set_name_n  #150 (line in Coconut source)
                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #150 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #150 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_3):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            if _coconut_match_check_1 is False:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('return _random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)', _coconut_match_args)  #150 (line in Coconut source)
            return (bool(n), g2)  #150 (line in Coconut source)

        return _coconut_tail_call_of((_coconut_lambda_1))(_random_int_r(int(lo), int(hi), g))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
            _coconut_match_temp_5 = False  # type: _coconut.bool  #151 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, int):  #151 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_self_match(int, _coconut_case_match_to_0)  #151 (line in Coconut source)
            _coconut_case_match_check_0 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_0:  #151 (line in Coconut source)
            _coconut_case_match_check_0 = False  #151 (line in Coconut source)
            if not _coconut_case_match_check_0:  #151 (line in Coconut source)
                if _coconut_match_temp_5:  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)

            if not _coconut_case_match_check_0:  #151 (line in Coconut source)
                if not _coconut_match_temp_5:  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            return _coconut_tail_call_of(_random_int_r)(lo, hi, g)  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
            _coconut_match_temp_6 = False  # type: _coconut.bool  #153 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, float):  #153 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_self_match(float, _coconut_case_match_to_0)  #153 (line in Coconut source)
            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_0:  #153 (line in Coconut source)
            _coconut_case_match_check_0 = False  #153 (line in Coconut source)
            if not _coconut_case_match_check_0:  #153 (line in Coconut source)
                if _coconut_match_temp_6:  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)

            if not _coconut_case_match_check_0:  #153 (line in Coconut source)
                if not _coconut_match_temp_6:  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
            return _coconut_tail_call_of(_random_float_r)(lo, float(hi), g)  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
            _coconut_match_temp_7 = False  # type: _coconut.bool  #155 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #155 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_self_match(str, _coconut_case_match_to_0)  #155 (line in Coconut source)
            _coconut_case_match_check_0 = True  #155 (line in Coconut source)
        if _coconut_case_match_check_0:  #155 (line in Coconut source)
            _coconut_case_match_check_0 = False  #155 (line in Coconut source)
            if not _coconut_case_match_check_0:  #155 (line in Coconut source)
                if _coconut_match_temp_7:  #155 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #155 (line in Coconut source)

            if not _coconut_case_match_check_0:  #155 (line in Coconut source)
                if not _coconut_match_temp_7:  #155 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #155 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
            @_coconut_mark_as_match  #156 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
                _coconut_match_check_2 = False  #156 (line in Coconut source)
                _coconut_match_temp_8 = False  #156 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_g3 = _coconut_sentinel  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    c = _coconut_sentinel  #156 (line in Coconut source)
                    g3 = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #156 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #156 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #156 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #156 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #156 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_9[0]  #156 (line in Coconut source)
                        _coconut_match_set_name_g3 = _coconut_match_temp_9[1]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
                if _coconut_match_check_2:  #156 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #156 (line in Coconut source)
                        c = _coconut_match_set_name_c  #156 (line in Coconut source)
                    if _coconut_match_set_name_g3 is not _coconut_sentinel:  #156 (line in Coconut source)
                        g3 = _coconut_match_set_name_g3  #156 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_8):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(ord(lo), ord(hi), g) |> def ((c, g3)) => (chr(c), g3)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
                if _coconut_match_check_2 is False:  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return _random_int_r(ord(lo), ord(hi), g) |> def ((c, g3)) => (chr(c), g3)', _coconut_match_args)  #156 (line in Coconut source)
                return (chr(c), g3)  #156 (line in Coconut source)

            return _coconut_tail_call_of((_coconut_lambda_2))(_random_int_r(ord(lo), ord(hi), g))  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
        _coconut_case_match_check_0 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_is_enum(lo)):  #157 (line in Coconut source)
            _coconut_case_match_check_0 = False  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                assert _is_enum(lo)  #157 (line in Coconut source)
            @_coconut_mark_as_match  #158 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
                _coconut_match_check_3 = False  #158 (line in Coconut source)
                _coconut_match_temp_10 = False  #158 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_g4 = _coconut_sentinel  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    e = _coconut_sentinel  #158 (line in Coconut source)
                    g4 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #158 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #158 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #158 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
                if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #158 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #158 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #158 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_11[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_g4 = _coconut_match_temp_11[1]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_3 = True  #158 (line in Coconut source)
                if _coconut_match_check_3:  #158 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #158 (line in Coconut source)
                        e = _coconut_match_set_name_e  #158 (line in Coconut source)
                    if _coconut_match_set_name_g4 is not _coconut_sentinel:  #158 (line in Coconut source)
                        g4 = _coconut_match_set_name_g4  #158 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_10):  #158 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g4)) => (toEnum(e, type(lo)), g4)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)
                if _coconut_match_check_3 is False:  #158 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return _random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g4)) => (toEnum(e, type(lo)), g4)', _coconut_match_args)  #158 (line in Coconut source)
                return (toEnum(e, type(lo)), g4)  #158 (line in Coconut source)

            return _coconut_tail_call_of((_coconut_lambda_3))(_random_int_r(fromEnum(lo), fromEnum(hi), g))  #158 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
        _coconut_case_match_check_0 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(lo, tuple) and (isinstance)(hi, tuple) and len(lo) == len(hi)):  #159 (line in Coconut source)
            _coconut_case_match_check_0 = False  #159 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                assert (isinstance)(lo, tuple) and (isinstance)(hi, tuple) and len(lo) == len(hi)  #159 (line in Coconut source)
            return _coconut_tail_call_of(_random_each)(randomR, zip(lo, hi), g)  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
        raise TypeError("no Random instance for {_coconut_format_0}".format(_coconut_format_0=(type(lo).__name__)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomR)  #139 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _random_int_r(lo: int, hi: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #165 (line in Coconut source)
    @_coconut_mark_as_match  #166 (line in Coconut source)
    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        _coconut_match_check_4 = False  #166 (line in Coconut source)
        _coconut_match_temp_12 = False  #166 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #166 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            x = _coconut_sentinel  #166 (line in Coconut source)
            g2 = _coconut_sentinel  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #166 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #166 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #166 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if _coconut_match_args_len == 1:  #166 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #166 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #166 (line in Coconut source)
                _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #166 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #166 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_13[1]  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_4 = True  #166 (line in Coconut source)
        if _coconut_match_check_4:  #166 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #166 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #166 (line in Coconut source)
        if _coconut_match_check_4 and (_coconut_match_temp_12):  #166 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)
        if _coconut_match_check_4 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)', _coconut_match_args)  #166 (line in Coconut source)
        return (min(lo, hi) + x, g2)  #166 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_4))(_bitmask_with_rejection(abs(hi - lo), g))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_int_r)  #165 (line in Coconut source)


def _random_float_r(lo: float, hi: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #169 (line in Coconut source)
    if lo == hi:  #170 (line in Coconut source)
        return (lo, g)  #171 (line in Coconut source)
    w, g2 = genWord64(g)  #172 (line in Coconut source)
    x = w / _MASK64  #173 (line in Coconut source)
    return (x * lo + (1 - x) * hi, g2)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_float_r)  #169 (line in Coconut source)


def _random_each(step: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], args: _coconut.typing.Iterable[T.Any], g: T.Any) -> (_coconut.typing.Tuple[tuple, T.Any]):  #177 (line in Coconut source)
# a tuple of step(arg, g) for each arg, threading g through
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            acc = arg = _coconut.typing.cast(_coconut.typing.Any, None)  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #179 (line in Coconut source)
            except _coconut.NameError: pass  #179 (line in Coconut source)
            try: arg = _coconut_lambda_locals_0['arg'] if 'arg' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #179 (line in Coconut source)
            except _coconut.NameError: pass  #179 (line in Coconut source)
        @_coconut_mark_as_match  #179 (line in Coconut source)
        def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
            _coconut_match_check_5 = False  #179 (line in Coconut source)
            _coconut_match_temp_14 = False  #179 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #179 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                x = _coconut_sentinel  #179 (line in Coconut source)
                g2 = _coconut_sentinel  #179 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #179 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #179 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #179 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)  #179 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15[0]  #179 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_15[1]  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_5 = True  #179 (line in Coconut source)
            if _coconut_match_check_5:  #179 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #179 (line in Coconut source)
                    x = _coconut_match_set_name_x  #179 (line in Coconut source)
                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #179 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #179 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_14):  #179 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
            if _coconut_match_check_5 is False:  #179 (line in Coconut source)
                raise _coconut_FunctionMatchError('(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),', _coconut_match_args)  #179 (line in Coconut source)
            return (acc[0] + (x,), g2)  #179 (line in Coconut source)

        return _coconut_lambda_5  #179 (line in Coconut source)
    return reduce(lambda acc, arg: ((_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: acc, lambda: arg, )))))(step(arg, acc[1])), args, ((), g))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_each)  #177 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #186 (line in Coconut source)
    return type_parts(tp)[0]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #186 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def random(tp: T.Any, g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #189 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #189 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_mark_as_match  #194 (line in Coconut source)
    def random(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #189 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #189 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #189 (line in Coconut source)
        while True:  #189 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #189 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #189 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #189 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #189 (line in Coconut source)
            if not _coconut_match_check_6:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #196 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    tp = _coconut_sentinel  #196 (line in Coconut source)
                    g = _coconut_sentinel  #196 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #196 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #196 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_16  #196 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_17  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_6 = True  #196 (line in Coconut source)
                if _coconut_match_check_6:  #196 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #196 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #196 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #196 (line in Coconut source)
                        g = _coconut_match_set_name_g  #196 (line in Coconut source)
                if _coconut_match_check_6 and not (unalias(tp) is not tp):  #196 (line in Coconut source)
                    _coconut_match_check_6 = False  #196 (line in Coconut source)

                if _coconut_match_check_6:  #196 (line in Coconut source)

                        if TYPE_CHECKING:  #196 (line in Coconut source)
                            assert unalias(tp) is not tp  #196 (line in Coconut source)
                        try:  #196 (line in Coconut source)
                            _coconut_tre_check_0 = random is _coconut_recursive_func_2  #196 (line in Coconut source)
                        except _coconut.NameError:  #196 (line in Coconut source)
                            _coconut_tre_check_0 = False  #196 (line in Coconut source)
                        if _coconut_tre_check_0:  #196 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), g)  #196 (line in Coconut source)
                            continue  #196 (line in Coconut source)
                        else:  #196 (line in Coconut source)
                            return _coconut_tail_call_of(random)(unalias(tp), g)  #196 (line in Coconut source)


            if not _coconut_match_check_6:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #197 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                    tp = _coconut_sentinel  #197 (line in Coconut source)
                    g = _coconut_sentinel  #197 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #197 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #197 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_18  #197 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_19  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_6 = True  #197 (line in Coconut source)
                if _coconut_match_check_6:  #197 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #197 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #197 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #197 (line in Coconut source)
                        g = _coconut_match_set_name_g  #197 (line in Coconut source)
                if _coconut_match_check_6 and not ((defines)(_origin(tp), "__random__")):  #197 (line in Coconut source)
                    _coconut_match_check_6 = False  #197 (line in Coconut source)

                if _coconut_match_check_6:  #197 (line in Coconut source)

                        if TYPE_CHECKING:  #197 (line in Coconut source)
                            assert (defines)(_origin(tp), "__random__")  #197 (line in Coconut source)
                        return _coconut_tail_call_of(method(_origin(tp), "__random__"))(g)  #197 (line in Coconut source)

            if not _coconut_match_check_6:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #198 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                    tp = _coconut_sentinel  #198 (line in Coconut source)
                    g = _coconut_sentinel  #198 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #198 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #198 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_20  #198 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_21  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_6 = True  #198 (line in Coconut source)
                if _coconut_match_check_6:  #198 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #198 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #198 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #198 (line in Coconut source)
                        g = _coconut_match_set_name_g  #198 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is tuple):  #198 (line in Coconut source)
                    _coconut_match_check_6 = False  #198 (line in Coconut source)

                if _coconut_match_check_6:  #198 (line in Coconut source)

                        if TYPE_CHECKING:  #198 (line in Coconut source)
                            assert _origin(tp) is tuple  #198 (line in Coconut source)
                        return _coconut_tail_call_of(_random_each)(random, T.get_args(tp), g)  #198 (line in Coconut source)

            if not _coconut_match_check_6:  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #199 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                    tp = _coconut_sentinel  #199 (line in Coconut source)
                    g = _coconut_sentinel  #199 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #199 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #199 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_22  #199 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_6 = True  #199 (line in Coconut source)
                if _coconut_match_check_6:  #199 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #199 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #199 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #199 (line in Coconut source)
                        g = _coconut_match_set_name_g  #199 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is bool):  #199 (line in Coconut source)
                    _coconut_match_check_6 = False  #199 (line in Coconut source)

                if _coconut_match_check_6:  #199 (line in Coconut source)

                        if TYPE_CHECKING:  #199 (line in Coconut source)
                            assert _origin(tp) is bool  #199 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((False, True), g)  #199 (line in Coconut source)

            if not _coconut_match_check_6:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #200 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                    tp = _coconut_sentinel  #200 (line in Coconut source)
                    g = _coconut_sentinel  #200 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #200 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #200 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_24  #200 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_25  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_6 = True  #200 (line in Coconut source)
                if _coconut_match_check_6:  #200 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #200 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #200 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #200 (line in Coconut source)
                        g = _coconut_match_set_name_g  #200 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is int):  #200 (line in Coconut source)
                    _coconut_match_check_6 = False  #200 (line in Coconut source)

                if _coconut_match_check_6:  #200 (line in Coconut source)

                        if TYPE_CHECKING:  #200 (line in Coconut source)
                            assert _origin(tp) is int  #200 (line in Coconut source)
                        @_coconut_mark_as_match  #201 (line in Coconut source)
                        def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
                            _coconut_match_check_7 = False  #201 (line in Coconut source)
                            _coconut_match_temp_26 = False  #201 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_sentinel  #201 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_sentinel  #201 (line in Coconut source)
                            if TYPE_CHECKING:  #201 (line in Coconut source)
                                w = _coconut_sentinel  #201 (line in Coconut source)
                                g2 = _coconut_sentinel  #201 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #201 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #201 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #201 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_args[0]  #201 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #201 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #201 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_27[0]  #201 (line in Coconut source)
                                    _coconut_match_set_name_g2 = _coconut_match_temp_27[1]  #201 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                        _coconut_match_check_7 = True  #201 (line in Coconut source)
                            if _coconut_match_check_7:  #201 (line in Coconut source)
                                if _coconut_match_set_name_w is not _coconut_sentinel:  #201 (line in Coconut source)
                                    w = _coconut_match_set_name_w  #201 (line in Coconut source)
                                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #201 (line in Coconut source)
                                    g2 = _coconut_match_set_name_g2  #201 (line in Coconut source)
                            if _coconut_match_check_7 and (_coconut_match_temp_26):  #201 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
                            if _coconut_match_check_7 is False:  #201 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)', _coconut_match_args)  #201 (line in Coconut source)
                            return (w - 2**64 if w >= 2**63 else w, g2)  #201 (line in Coconut source)

                        return _coconut_tail_call_of((_coconut_lambda_6))(genWord64(g))  #200 (line in Coconut source)

            if not _coconut_match_check_6:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #201 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                    tp = _coconut_sentinel  #201 (line in Coconut source)
                    g = _coconut_sentinel  #201 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #201 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #201 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_28  #201 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_29  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_6 = True  #201 (line in Coconut source)
                if _coconut_match_check_6:  #201 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #201 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #201 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #201 (line in Coconut source)
                        g = _coconut_match_set_name_g  #201 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is float):  #201 (line in Coconut source)
                    _coconut_match_check_6 = False  #201 (line in Coconut source)

                if _coconut_match_check_6:  #201 (line in Coconut source)

                        if TYPE_CHECKING:  #201 (line in Coconut source)
                            assert _origin(tp) is float  #201 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((0.0, 1.0), g)  #201 (line in Coconut source)

            if not _coconut_match_check_6:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #202 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #202 (line in Coconut source)
                if TYPE_CHECKING:  #202 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                    tp = _coconut_sentinel  #202 (line in Coconut source)
                    g = _coconut_sentinel  #202 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #202 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #202 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_30  #202 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_31  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_6 = True  #202 (line in Coconut source)
                if _coconut_match_check_6:  #202 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #202 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #202 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #202 (line in Coconut source)
                        g = _coconut_match_set_name_g  #202 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is str or _is_bounded_enum(_origin(tp))):  #202 (line in Coconut source)
                    _coconut_match_check_6 = False  #202 (line in Coconut source)

                if _coconut_match_check_6:  #202 (line in Coconut source)

                        if TYPE_CHECKING:  #202 (line in Coconut source)
                            assert _origin(tp) is str or _is_bounded_enum(_origin(tp))  #202 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((minBound(_origin(tp)), maxBound(_origin(tp))), g)  #202 (line in Coconut source)

            if not _coconut_match_check_6:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #205 (line in Coconut source)
                if TYPE_CHECKING:  #205 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                    tp = _coconut_sentinel  #205 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_32  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_6 = True  #205 (line in Coconut source)
                if _coconut_match_check_6:  #205 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #205 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #205 (line in Coconut source)

                if _coconut_match_check_6:  #205 (line in Coconut source)

                        raise TypeError("no Random instance for {_coconut_format_0!r}".format(_coconut_format_0=(_origin(tp))))  #206 (line in Coconut source)



            if _coconut_match_check_6 is False:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def random:', _coconut_match_args)  #189 (line in Coconut source)
            return None  #189 (line in Coconut source)

    _coconut_recursive_func_2 = random  #189 (line in Coconut source)



@_coconut_tco  #209 (line in Coconut source)
def randomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #209 (line in Coconut source)
    """
    randomRs :: (Random a, RandomGen g) => (a, a) -> g -> [a]
    -- an infinite iterator
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(randomR, bounds), g)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRs)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def randoms(tp: T.Any, g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #217 (line in Coconut source)
    """
    randoms :: (Random a, RandomGen g) => g -> [a]
    -- an infinite iterator
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(random, tp), g)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randoms)  #217 (line in Coconut source)


uniform = random  #225 (line in Coconut source)
uniformR = randomR  #226 (line in Coconut source)


# The global generator:


@_coconut_tco  #232 (line in Coconut source)
def _entropy() -> int:  #232 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(_os.urandom(8), "little")  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entropy)  #232 (line in Coconut source)


_theStdGen: IORef = IORef(mkStdGen(_entropy()))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def initStdGen() -> IO[StdGen]:  #238 (line in Coconut source)
    """
    initStdGen :: IO StdGen
    -- a generator seeded from system entropy
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mkStdGen(_entropy()))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initStdGen)  #238 (line in Coconut source)


getStdGen: IO[StdGen] = readIORef(_theStdGen)  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def setStdGen(g: StdGen) -> IO:  #249 (line in Coconut source)
    """
    setStdGen :: StdGen -> IO ()
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_theStdGen, g)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdGen)  #249 (line in Coconut source)


newStdGen: IO[StdGen] = atomicModifyIORef(_theStdGen, split)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def getStdRandom(func: _coconut.typing.Callable[[StdGen], (_coconut.typing.Tuple[_coconut_typevar_A_0, StdGen])]) -> IO[_coconut_typevar_A_0]:  #259 (line in Coconut source)
    """
    getStdRandom :: (StdGen -> (a, StdGen)) -> IO a
    -- applies func to the global generator, keeps the new generator, and
    --  returns the value
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(_theStdGen, _coconut_base_compose(func, (swap, 0, False)))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdRandom)  #259 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def randomIO(tp: T.Any) -> IO[T.Any]:  #268 (line in Coconut source)
    """
    randomIO :: Random a => IO a
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(random, tp))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomIO)  #268 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def randomRIO(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1])) -> IO[_coconut_typevar_A_1]:  #275 (line in Coconut source)
    """
    randomRIO :: Random a => (a, a) -> IO a
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(randomR, bounds))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRIO)  #275 (line in Coconut source)


__all__ = ["StdGen", "mkStdGen", "genWord64", "genWord32", "genWord64R", "split", "randomR", "random", "randomRs", "randoms", "uniform", "uniformR", "initStdGen", "getStdGen", "setStdGen", "newStdGen", "getStdRandom", "randomIO", "randomRIO"]  #282 (line in Coconut source)
