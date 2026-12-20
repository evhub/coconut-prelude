#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cbacf64

# Compiled with Coconut version 3.3.1-post_dev12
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
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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

from prelude.util import unalias  #28 (line in Coconut source)
from prelude.util import type_parts  #28 (line in Coconut source)
from prelude.base.enum import minBound  #29 (line in Coconut source)
from prelude.base.enum import maxBound  #29 (line in Coconut source)
from prelude.base.enum import fromEnum  #29 (line in Coconut source)
from prelude.base.enum import toEnum  #29 (line in Coconut source)
from prelude.base.enum import _is_enum  #29 (line in Coconut source)
from prelude.base.enum import _is_bounded_enum  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.Data.IORef import IORef  #31 (line in Coconut source)
from prelude.Data.IORef import readIORef  #31 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #31 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #31 (line in Coconut source)
from prelude.Data.Tuple import swap  #32 (line in Coconut source)


# SplitMix64:

_MASK64 = 2**64 - 1  #37 (line in Coconut source)
_GOLDEN_GAMMA = 0x9E3779B97F4A7C15  #38 (line in Coconut source)


def _shift_xor_multiply(n: int, k: int, z: int) -> int:  #41 (line in Coconut source)
    return ((z ^ (z >> n)) * k) & _MASK64  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_xor_multiply)  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _mix64(z: int) -> int:  #44 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 33))))((_shift_xor_multiply)(33, 0xC4CEB9FE1A85EC53, (_shift_xor_multiply)(33, 0xFF51AFD7ED558CCD, z)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64)  #44 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _mix64_variant13(z: int) -> int:  #53 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 31))))((_shift_xor_multiply)(27, 0x94D049BB133111EB, (_shift_xor_multiply)(30, 0xBF58476D1CE4E5B9, z)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64_variant13)  #53 (line in Coconut source)


def _mix_gamma(z: int) -> int:  #62 (line in Coconut source)
# an odd gamma with enough bit transitions
    _coconut_where_g_0 = _mix64_variant13(z) | 1  #65 (line in Coconut source)


    return (_coconut_where_g_0 if bin(_coconut_where_g_0 ^ (_coconut_where_g_0 >> 1)).count("1") >= 24 else _coconut_where_g_0 ^ 0xAAAAAAAAAAAAAAAA)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix_gamma)  #62 (line in Coconut source)


class StdGen(_coconut.typing.NamedTuple("StdGen", [("seed", 'int'), ("gamma", 'int')])):  #68 (line in Coconut source)
    """
    data StdGen  -- a SplitMix64 generator: StdGen(seed, gamma)
    """  #71 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('seed', 'gamma')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, gamma,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __genWord64__(self) -> (_coconut.typing.Tuple[int, StdGen]):  #73 (line in Coconut source)
        _coconut_where_seed2_0 = (self.seed + self.gamma) & _MASK64  #75 (line in Coconut source)

        return (_mix64(_coconut_where_seed2_0), StdGen(_coconut_where_seed2_0, self.gamma))  #74 (line in Coconut source)


    def __split__(self) -> (_coconut.typing.Tuple[StdGen, StdGen]):  #77 (line in Coconut source)
        _coconut_where_seed2_1 = (self.seed + self.gamma) & _MASK64  #79 (line in Coconut source)
        _coconut_where_seed3_0 = (_coconut_where_seed2_1 + self.gamma) & _MASK64  #80 (line in Coconut source)


        return (StdGen(_coconut_where_seed3_0, self.gamma), StdGen(_mix64(_coconut_where_seed2_1), _mix_gamma(_coconut_where_seed3_0)))  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def mkStdGen(n: int) -> StdGen:  #83 (line in Coconut source)
    """
    mkStdGen :: Int -> StdGen
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(StdGen)(_mix64(n & _MASK64), _mix_gamma((n + _GOLDEN_GAMMA) & _MASK64))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStdGen)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def genWord64(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #90 (line in Coconut source)
    """
    genWord64 :: RandomGen g => g -> (Word64, g)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(g.__genWord64__)()  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def genWord32(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #97 (line in Coconut source)
    """
    genWord32 :: RandomGen g => g -> (Word32, g)
    -- the low 32 bits of genWord64
    """  #101 (line in Coconut source)
    @_coconut_mark_as_match  #102 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        _coconut_match_check_0 = False  #102 (line in Coconut source)
        _coconut_match_temp_0 = False  #102 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #102 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            w = _coconut_sentinel  #102 (line in Coconut source)
            g2 = _coconut_sentinel  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #102 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #102 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if _coconut_match_args_len == 1:  #102 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #102 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #102 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
        if _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #102 (line in Coconut source)
                w = _coconut_match_set_name_w  #102 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #102 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #102 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #102 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
        if _coconut_match_check_0 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)', _coconut_match_args)  #102 (line in Coconut source)
        return (w & 0xFFFFFFFF, g2)  #102 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(genWord64(g))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord32)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def split(g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #105 (line in Coconut source)
    """
    split :: RandomGen g => g -> (g, g)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(g.__split__)()  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def genWord64R(m: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #112 (line in Coconut source)
    """
    genWord64R :: RandomGen g => Word64 -> g -> (Word64, g)
    -- uniform in [0, m], by bitmask with rejection
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_bitmask_with_rejection)(m, g)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64R)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _bitmask_with_rejection(r: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #120 (line in Coconut source)
    """A uniform integer in [0, r], from as many 64-bit words as r needs."""  #121 (line in Coconut source)
    while True:  #120 (line in Coconut source)
        words = max(1, (r.bit_length() + 63) // 64)  #122 (line in Coconut source)
        mask = (1 << max(1, r.bit_length())) - 1  #123 (line in Coconut source)
        x, g2 = _gen_words(words, 0, g)  #124 (line in Coconut source)
        if x & mask <= r:  #125 (line in Coconut source)
            return (x & mask, g2)  #125 (line in Coconut source)
        try:  #125 (line in Coconut source)
            _coconut_tre_check_0 = _bitmask_with_rejection is _coconut_recursive_func_0  #125 (line in Coconut source)
        except _coconut.NameError:  #125 (line in Coconut source)
            _coconut_tre_check_0 = False  #125 (line in Coconut source)
        if _coconut_tre_check_0:  #125 (line in Coconut source)
            (r, g,) = (r, g2,)  #125 (line in Coconut source)
            continue  #125 (line in Coconut source)
        else:  #125 (line in Coconut source)
            return _coconut_tail_call_of(_bitmask_with_rejection)(r, g2)  #125 (line in Coconut source)
        return None  #120 (line in Coconut source)


_coconut_recursive_func_0 = _bitmask_with_rejection  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmask_with_rejection)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _gen_words(n: int, acc: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #128 (line in Coconut source)
    while True:  #128 (line in Coconut source)
        if n == 0:  #129 (line in Coconut source)
            return (acc, g)  #130 (line in Coconut source)
        w, g2 = genWord64(g)  #131 (line in Coconut source)
        try:  #132 (line in Coconut source)
            _coconut_tre_check_0 = _gen_words is _coconut_recursive_func_1  #132 (line in Coconut source)
        except _coconut.NameError:  #132 (line in Coconut source)
            _coconut_tre_check_0 = False  #132 (line in Coconut source)
        if _coconut_tre_check_0:  #132 (line in Coconut source)
            (n, acc, g,) = (n - 1, (acc << 64) | w, g2,)  #132 (line in Coconut source)
            continue  #132 (line in Coconut source)
        else:  #132 (line in Coconut source)
            return _coconut_tail_call_of(_gen_words)(n - 1, (acc << 64) | w, g2)  #132 (line in Coconut source)
        return None  #128 (line in Coconut source)





_coconut_recursive_func_1 = _gen_words  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_words)  #128 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def randomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #138 (line in Coconut source)
    """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #143 (line in Coconut source)
    lo, hi = bounds  #144 (line in Coconut source)
    if (hasattr)(type(lo), "__randomR__"):  #145 (line in Coconut source)
        return _coconut_tail_call_of(type(lo).__randomR__)(bounds, g)  #146 (line in Coconut source)
    _coconut_case_match_to_0 = lo  #147 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, bool):  #148 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_self_match(bool, _coconut_case_match_to_0)  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_case_match_check_0 = True  #148 (line in Coconut source)
    if _coconut_case_match_check_0:  #148 (line in Coconut source)
        _coconut_case_match_check_0 = False  #148 (line in Coconut source)
        if not _coconut_case_match_check_0:  #148 (line in Coconut source)
            if _coconut_match_temp_2:  #148 (line in Coconut source)
                _coconut_case_match_check_0 = True  #148 (line in Coconut source)

        if not _coconut_case_match_check_0:  #148 (line in Coconut source)
            if not _coconut_match_temp_2:  #148 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #148 (line in Coconut source)
                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #148 (line in Coconut source)
                    raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #148 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_3) < 0:  #148 (line in Coconut source)
                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #148 (line in Coconut source)
                _coconut_case_match_check_0 = True  #148 (line in Coconut source)


    if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
        @_coconut_mark_as_match  #149 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
            _coconut_match_check_1 = False  #149 (line in Coconut source)
            _coconut_match_temp_4 = False  #149 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #149 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                n = _coconut_sentinel  #149 (line in Coconut source)
                g2 = _coconut_sentinel  #149 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #149 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #149 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #149 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #149 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #149 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #149 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_5[0]  #149 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_5[1]  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #149 (line in Coconut source)
                    n = _coconut_match_set_name_n  #149 (line in Coconut source)
                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #149 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #149 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_4):  #149 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
            if _coconut_match_check_1 is False:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('return _random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)', _coconut_match_args)  #149 (line in Coconut source)
            return (bool(n), g2)  #149 (line in Coconut source)

        return _coconut_tail_call_of((_coconut_lambda_1))(_random_int_r(int(lo), int(hi), g))  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, int):  #150 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_self_match(int, _coconut_case_match_to_0)  # type: _coconut.bool  #150 (line in Coconut source)
            _coconut_case_match_check_0 = True  #150 (line in Coconut source)
        if _coconut_case_match_check_0:  #150 (line in Coconut source)
            _coconut_case_match_check_0 = False  #150 (line in Coconut source)
            if not _coconut_case_match_check_0:  #150 (line in Coconut source)
                if _coconut_match_temp_6:  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)

            if not _coconut_case_match_check_0:  #150 (line in Coconut source)
                if not _coconut_match_temp_6:  #150 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #150 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #150 (line in Coconut source)
                        raise _coconut.TypeError("int.__match_args__ must be a tuple")  #150 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_7) < 0:  #150 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
            return _coconut_tail_call_of(_random_int_r)(lo, hi, g)  #151 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, float):  #152 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_self_match(float, _coconut_case_match_to_0)  # type: _coconut.bool  #152 (line in Coconut source)
            _coconut_case_match_check_0 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_0:  #152 (line in Coconut source)
            _coconut_case_match_check_0 = False  #152 (line in Coconut source)
            if not _coconut_case_match_check_0:  #152 (line in Coconut source)
                if _coconut_match_temp_8:  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)

            if not _coconut_case_match_check_0:  #152 (line in Coconut source)
                if not _coconut_match_temp_8:  #152 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #152 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple):  #152 (line in Coconut source)
                        raise _coconut.TypeError("float.__match_args__ must be a tuple")  #152 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_9) < 0:  #152 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_9),))  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
            return _coconut_tail_call_of(_random_float_r)(lo, float(hi), g)  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #154 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_self_match(str, _coconut_case_match_to_0)  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_case_match_check_0 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_0:  #154 (line in Coconut source)
            _coconut_case_match_check_0 = False  #154 (line in Coconut source)
            if not _coconut_case_match_check_0:  #154 (line in Coconut source)
                if _coconut_match_temp_10:  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)

            if not _coconut_case_match_check_0:  #154 (line in Coconut source)
                if not _coconut_match_temp_10:  #154 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #154 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple):  #154 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #154 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_11) < 0:  #154 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            @_coconut_mark_as_match  #155 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
                _coconut_match_check_2 = False  #155 (line in Coconut source)
                _coconut_match_temp_12 = False  #155 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_g3 = _coconut_sentinel  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    c = _coconut_sentinel  #155 (line in Coconut source)
                    g3 = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #155 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #155 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #155 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
                if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #155 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #155 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #155 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_13[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_g3 = _coconut_match_temp_13[1]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_match_check_2:  #155 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #155 (line in Coconut source)
                        c = _coconut_match_set_name_c  #155 (line in Coconut source)
                    if _coconut_match_set_name_g3 is not _coconut_sentinel:  #155 (line in Coconut source)
                        g3 = _coconut_match_set_name_g3  #155 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_12):  #155 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(ord(lo), ord(hi), g) |> def ((c, g3)) => (chr(c), g3)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
                if _coconut_match_check_2 is False:  #155 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return _random_int_r(ord(lo), ord(hi), g) |> def ((c, g3)) => (chr(c), g3)', _coconut_match_args)  #155 (line in Coconut source)
                return (chr(c), g3)  #155 (line in Coconut source)

            return _coconut_tail_call_of((_coconut_lambda_2))(_random_int_r(ord(lo), ord(hi), g))  #155 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_is_enum(lo)):  #156 (line in Coconut source)
            _coconut_case_match_check_0 = False  #156 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                assert _is_enum(lo)  #156 (line in Coconut source)
            @_coconut_mark_as_match  #157 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
                _coconut_match_check_3 = False  #157 (line in Coconut source)
                _coconut_match_temp_14 = False  #157 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_g4 = _coconut_sentinel  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    e = _coconut_sentinel  #157 (line in Coconut source)
                    g4 = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #157 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #157 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #157 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
                if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #157 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #157 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)  #157 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_15[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_g4 = _coconut_match_temp_15[1]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_3 = True  #157 (line in Coconut source)
                if _coconut_match_check_3:  #157 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #157 (line in Coconut source)
                        e = _coconut_match_set_name_e  #157 (line in Coconut source)
                    if _coconut_match_set_name_g4 is not _coconut_sentinel:  #157 (line in Coconut source)
                        g4 = _coconut_match_set_name_g4  #157 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_14):  #157 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g4)) => (toEnum(e, type(lo)), g4)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
                if _coconut_match_check_3 is False:  #157 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return _random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g4)) => (toEnum(e, type(lo)), g4)', _coconut_match_args)  #157 (line in Coconut source)
                return (toEnum(e, type(lo)), g4)  #157 (line in Coconut source)

            return _coconut_tail_call_of((_coconut_lambda_3))(_random_int_r(fromEnum(lo), fromEnum(hi), g))  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(lo, tuple) and (isinstance)(hi, tuple) and len(lo) == len(hi)):  #158 (line in Coconut source)
            _coconut_case_match_check_0 = False  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                assert (isinstance)(lo, tuple) and (isinstance)(hi, tuple) and len(lo) == len(hi)  #158 (line in Coconut source)
            return _coconut_tail_call_of(_random_each)(randomR, zip(lo, hi), g)  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        raise TypeError("no Random instance for {_coconut_format_0}".format(_coconut_format_0=(type(lo).__name__)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomR)  #138 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _random_int_r(lo: int, hi: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #164 (line in Coconut source)
    @_coconut_mark_as_match  #165 (line in Coconut source)
    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        _coconut_match_check_4 = False  #165 (line in Coconut source)
        _coconut_match_temp_16 = False  #165 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            x = _coconut_sentinel  #165 (line in Coconut source)
            g2 = _coconut_sentinel  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #165 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #165 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #165 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if _coconut_match_args_len == 1:  #165 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #165 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #165 (line in Coconut source)
                _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #165 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_17[1]  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_4 = True  #165 (line in Coconut source)
        if _coconut_match_check_4:  #165 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #165 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #165 (line in Coconut source)
        if _coconut_match_check_4 and (_coconut_match_temp_16):  #165 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
        if _coconut_match_check_4 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)', _coconut_match_args)  #165 (line in Coconut source)
        return (min(lo, hi) + x, g2)  #165 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_4))(_bitmask_with_rejection(abs(hi - lo), g))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_int_r)  #164 (line in Coconut source)


def _random_float_r(lo: float, hi: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #168 (line in Coconut source)
    if lo == hi:  #169 (line in Coconut source)
        return (lo, g)  #170 (line in Coconut source)
    w, g2 = genWord64(g)  #171 (line in Coconut source)
    x = w / _MASK64  #172 (line in Coconut source)
    return (x * lo + (1 - x) * hi, g2)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_float_r)  #168 (line in Coconut source)


def _random_each(step: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], args: _coconut.typing.Iterable[T.Any], g: T.Any) -> (_coconut.typing.Tuple[tuple, T.Any]):  #176 (line in Coconut source)
# a tuple of step(arg, g) for each arg, threading g through
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            acc = arg = _coconut.typing.cast(_coconut.typing.Any, None)  #178 (line in Coconut source)
        else:  #178 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
            try: arg = _coconut_lambda_locals_0['arg'] if 'arg' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
        @_coconut_mark_as_match  #178 (line in Coconut source)
        def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
            _coconut_match_check_5 = False  #178 (line in Coconut source)
            _coconut_match_temp_18 = False  #178 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                x = _coconut_sentinel  #178 (line in Coconut source)
                g2 = _coconut_sentinel  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #178 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #178 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #178 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #178 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #178 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #178 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19[0]  #178 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_19[1]  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_5 = True  #178 (line in Coconut source)
            if _coconut_match_check_5:  #178 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #178 (line in Coconut source)
                    x = _coconut_match_set_name_x  #178 (line in Coconut source)
                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #178 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #178 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_18):  #178 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
            if _coconut_match_check_5 is False:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),', _coconut_match_args)  #178 (line in Coconut source)
            return (acc[0] + (x,), g2)  #178 (line in Coconut source)

        return _coconut_lambda_5  #178 (line in Coconut source)
    return reduce(lambda acc, arg: ((_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: acc, lambda: arg, )))))(step(arg, acc[1])), args, ((), g))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_each)  #176 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #185 (line in Coconut source)
    return type_parts(tp)[0]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #185 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def random(tp: T.Any, g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #188 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_mark_as_match  #193 (line in Coconut source)
    def random(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #188 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #188 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_2._coconut_tco_func.__defaults__[0]  # type: ignore  #188 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #188 (line in Coconut source)
        while True:  #188 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #188 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #188 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #188 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #188 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
            if not _coconut_match_check_6:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #195 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    tp = _coconut_sentinel  #195 (line in Coconut source)
                    g = _coconut_sentinel  #195 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #195 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #195 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_20  #195 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_21  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_6 = True  #195 (line in Coconut source)
                if _coconut_match_check_6:  #195 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #195 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #195 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #195 (line in Coconut source)
                        g = _coconut_match_set_name_g  #195 (line in Coconut source)
                if _coconut_match_check_6 and not (unalias(tp) is not tp):  #195 (line in Coconut source)
                    _coconut_match_check_6 = False  #195 (line in Coconut source)

                if _coconut_match_check_6:  #195 (line in Coconut source)

                        if TYPE_CHECKING:  #195 (line in Coconut source)
                            assert unalias(tp) is not tp  #195 (line in Coconut source)
                        try:  #195 (line in Coconut source)
                            _coconut_tre_check_0 = random is _coconut_recursive_func_2  #195 (line in Coconut source)
                        except _coconut.NameError:  #195 (line in Coconut source)
                            _coconut_tre_check_0 = False  #195 (line in Coconut source)
                        if _coconut_tre_check_0:  #195 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), g)  #195 (line in Coconut source)
                            continue  #195 (line in Coconut source)
                        else:  #195 (line in Coconut source)
                            return _coconut_tail_call_of(random)(unalias(tp), g)  #195 (line in Coconut source)


            if not _coconut_match_check_6:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #196 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    tp = _coconut_sentinel  #196 (line in Coconut source)
                    g = _coconut_sentinel  #196 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #196 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #196 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_22  #196 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_6 = True  #196 (line in Coconut source)
                if _coconut_match_check_6:  #196 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #196 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #196 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #196 (line in Coconut source)
                        g = _coconut_match_set_name_g  #196 (line in Coconut source)
                if _coconut_match_check_6 and not ((hasattr)(_origin(tp), "__random__")):  #196 (line in Coconut source)
                    _coconut_match_check_6 = False  #196 (line in Coconut source)

                if _coconut_match_check_6:  #196 (line in Coconut source)

                        if TYPE_CHECKING:  #196 (line in Coconut source)
                            assert (hasattr)(_origin(tp), "__random__")  #196 (line in Coconut source)
                        return _coconut_tail_call_of(_origin(tp).__random__)(g)  #196 (line in Coconut source)

            if not _coconut_match_check_6:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #197 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    tp = _coconut_sentinel  #197 (line in Coconut source)
                    g = _coconut_sentinel  #197 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #197 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #197 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_24  #197 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_25  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_6 = True  #197 (line in Coconut source)
                if _coconut_match_check_6:  #197 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #197 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #197 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #197 (line in Coconut source)
                        g = _coconut_match_set_name_g  #197 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is tuple):  #197 (line in Coconut source)
                    _coconut_match_check_6 = False  #197 (line in Coconut source)

                if _coconut_match_check_6:  #197 (line in Coconut source)

                        if TYPE_CHECKING:  #197 (line in Coconut source)
                            assert _origin(tp) is tuple  #197 (line in Coconut source)
                        return _coconut_tail_call_of(_random_each)(random, T.get_args(tp), g)  #197 (line in Coconut source)

            if not _coconut_match_check_6:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #198 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    tp = _coconut_sentinel  #198 (line in Coconut source)
                    g = _coconut_sentinel  #198 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #198 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #198 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  #198 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_27  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_6 = True  #198 (line in Coconut source)
                if _coconut_match_check_6:  #198 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #198 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #198 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #198 (line in Coconut source)
                        g = _coconut_match_set_name_g  #198 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is bool):  #198 (line in Coconut source)
                    _coconut_match_check_6 = False  #198 (line in Coconut source)

                if _coconut_match_check_6:  #198 (line in Coconut source)

                        if TYPE_CHECKING:  #198 (line in Coconut source)
                            assert _origin(tp) is bool  #198 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((False, True), g)  #198 (line in Coconut source)

            if not _coconut_match_check_6:  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #199 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    tp = _coconut_sentinel  #199 (line in Coconut source)
                    g = _coconut_sentinel  #199 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #199 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #199 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_28  #199 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_29  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_6 = True  #199 (line in Coconut source)
                if _coconut_match_check_6:  #199 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #199 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #199 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #199 (line in Coconut source)
                        g = _coconut_match_set_name_g  #199 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is int):  #199 (line in Coconut source)
                    _coconut_match_check_6 = False  #199 (line in Coconut source)

                if _coconut_match_check_6:  #199 (line in Coconut source)

                        if TYPE_CHECKING:  #199 (line in Coconut source)
                            assert _origin(tp) is int  #199 (line in Coconut source)
                        @_coconut_mark_as_match  #200 (line in Coconut source)
                        def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
                            _coconut_match_check_7 = False  #200 (line in Coconut source)
                            _coconut_match_temp_30 = False  #200 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_sentinel  #200 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_sentinel  #200 (line in Coconut source)
                            if TYPE_CHECKING:  #200 (line in Coconut source)
                                w = _coconut_sentinel  #200 (line in Coconut source)
                                g2 = _coconut_sentinel  #200 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #200 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #200 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #200 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_args[0]  #200 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #200 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #200 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_31[0]  #200 (line in Coconut source)
                                    _coconut_match_set_name_g2 = _coconut_match_temp_31[1]  #200 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                        _coconut_match_check_7 = True  #200 (line in Coconut source)
                            if _coconut_match_check_7:  #200 (line in Coconut source)
                                if _coconut_match_set_name_w is not _coconut_sentinel:  #200 (line in Coconut source)
                                    w = _coconut_match_set_name_w  #200 (line in Coconut source)
                                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #200 (line in Coconut source)
                                    g2 = _coconut_match_set_name_g2  #200 (line in Coconut source)
                            if _coconut_match_check_7 and (_coconut_match_temp_30):  #200 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
                            if _coconut_match_check_7 is False:  #200 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)', _coconut_match_args)  #200 (line in Coconut source)
                            return (w - 2**64 if w >= 2**63 else w, g2)  #200 (line in Coconut source)

                        return _coconut_tail_call_of((_coconut_lambda_6))(genWord64(g))  #199 (line in Coconut source)

            if not _coconut_match_check_6:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #200 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    tp = _coconut_sentinel  #200 (line in Coconut source)
                    g = _coconut_sentinel  #200 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #200 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #200 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_32  #200 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_33  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_6 = True  #200 (line in Coconut source)
                if _coconut_match_check_6:  #200 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #200 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #200 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #200 (line in Coconut source)
                        g = _coconut_match_set_name_g  #200 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is float):  #200 (line in Coconut source)
                    _coconut_match_check_6 = False  #200 (line in Coconut source)

                if _coconut_match_check_6:  #200 (line in Coconut source)

                        if TYPE_CHECKING:  #200 (line in Coconut source)
                            assert _origin(tp) is float  #200 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((0.0, 1.0), g)  #200 (line in Coconut source)

            if not _coconut_match_check_6:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #201 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    tp = _coconut_sentinel  #201 (line in Coconut source)
                    g = _coconut_sentinel  #201 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #201 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #201 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_34  #201 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_35  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_6 = True  #201 (line in Coconut source)
                if _coconut_match_check_6:  #201 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #201 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #201 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #201 (line in Coconut source)
                        g = _coconut_match_set_name_g  #201 (line in Coconut source)
                if _coconut_match_check_6 and not (_origin(tp) is str or _is_bounded_enum(_origin(tp))):  #201 (line in Coconut source)
                    _coconut_match_check_6 = False  #201 (line in Coconut source)

                if _coconut_match_check_6:  #201 (line in Coconut source)

                        if TYPE_CHECKING:  #201 (line in Coconut source)
                            assert _origin(tp) is str or _is_bounded_enum(_origin(tp))  #201 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((minBound(_origin(tp)), maxBound(_origin(tp))), g)  #201 (line in Coconut source)

            if not _coconut_match_check_6:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #204 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    tp = _coconut_sentinel  #204 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_36  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_6 = True  #204 (line in Coconut source)
                if _coconut_match_check_6:  #204 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #204 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #204 (line in Coconut source)

                if _coconut_match_check_6:  #204 (line in Coconut source)

                        raise TypeError("no Random instance for {_coconut_format_0!r}".format(_coconut_format_0=(_origin(tp))))  #205 (line in Coconut source)



            if _coconut_match_check_6 is False:  #188 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def random:', _coconut_match_args)  #188 (line in Coconut source)
            return None  #188 (line in Coconut source)

    _coconut_recursive_func_2 = random  #188 (line in Coconut source)



@_coconut_tco  #208 (line in Coconut source)
def randomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #208 (line in Coconut source)
    """
    randomRs :: (Random a, RandomGen g) => (a, a) -> g -> [a]
    -- an infinite iterator
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(randomR, bounds), g)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRs)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def randoms(tp: T.Any, g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #216 (line in Coconut source)
    """
    randoms :: (Random a, RandomGen g) => g -> [a]
    -- an infinite iterator
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(random, tp), g)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randoms)  #216 (line in Coconut source)


uniform = random  #224 (line in Coconut source)
uniformR = randomR  #225 (line in Coconut source)


# The global generator:


@_coconut_tco  #231 (line in Coconut source)
def _entropy() -> int:  #231 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(_os.urandom(8), "little")  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entropy)  #231 (line in Coconut source)


_theStdGen: IORef = IORef(mkStdGen(_entropy()))  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def initStdGen() -> IO:  #237 (line in Coconut source)
    """
    initStdGen :: IO StdGen
    -- a generator seeded from system entropy
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mkStdGen(_entropy()))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initStdGen)  #237 (line in Coconut source)


getStdGen: IO = readIORef(_theStdGen)  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def setStdGen(g: StdGen) -> IO:  #248 (line in Coconut source)
    """
    setStdGen :: StdGen -> IO ()
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_theStdGen, g)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdGen)  #248 (line in Coconut source)


newStdGen: IO = atomicModifyIORef(_theStdGen, split)  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def getStdRandom(func: _coconut.typing.Callable[[StdGen], (_coconut.typing.Tuple[T.Any, StdGen])]) -> IO:  #258 (line in Coconut source)
    """
    getStdRandom :: (StdGen -> (a, StdGen)) -> IO a
    -- applies func to the global generator, keeps the new generator, and
    --  returns the value
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(_theStdGen, _coconut_base_compose(func, (swap, 0, False)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdRandom)  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def randomIO(tp: T.Any) -> IO:  #267 (line in Coconut source)
    """
    randomIO :: Random a => IO a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(random, tp))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomIO)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def randomRIO(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> IO:  #274 (line in Coconut source)
    """
    randomRIO :: Random a => (a, a) -> IO a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(randomR, bounds))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRIO)  #274 (line in Coconut source)


__all__ = ["StdGen", "mkStdGen", "genWord64", "genWord32", "genWord64R", "split", "randomR", "random", "randomRs", "randoms", "uniform", "uniformR", "initStdGen", "getStdGen", "setStdGen", "newStdGen", "getStdRandom", "randomIO", "randomRIO"]  #281 (line in Coconut source)
