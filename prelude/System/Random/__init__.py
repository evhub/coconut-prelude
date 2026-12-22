#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ab9ba96

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/System/Random/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
__split__ (and __toSeed__ and __fromSeed__, to be saved as a Seed). See
System.Random.Stateful for generators that live in a monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import os as _os  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #27 (line in Coconut source)

from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.util import unalias  #30 (line in Coconut source)
from prelude.util import type_parts  #30 (line in Coconut source)
from prelude.base.enum import minBound  #31 (line in Coconut source)
from prelude.base.enum import maxBound  #31 (line in Coconut source)
from prelude.base.enum import fromEnum  #31 (line in Coconut source)
from prelude.base.enum import toEnum  #31 (line in Coconut source)
from prelude.base.enum import _is_enum  #31 (line in Coconut source)
from prelude.base.enum import _is_bounded_enum  #31 (line in Coconut source)
from prelude.base.classes import pure  #32 (line in Coconut source)
from prelude.base.classes import fail  #32 (line in Coconut source)
from prelude.base.classes import bind  #32 (line in Coconut source)
from prelude.base.classes import asTypeOf  #32 (line in Coconut source)
from prelude.base.io import IO  #33 (line in Coconut source)
from prelude.Data.IORef import IORef  #34 (line in Coconut source)
from prelude.Data.IORef import readIORef  #34 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #34 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #34 (line in Coconut source)
from prelude.Data.Tuple import swap  #35 (line in Coconut source)


# SplitMix64:

_MASK64 = 2**64 - 1  #40 (line in Coconut source)
_GOLDEN_GAMMA = 0x9E3779B97F4A7C15  #41 (line in Coconut source)


def _shift_xor_multiply(n: int, k: int, z: int) -> int:  #44 (line in Coconut source)
    return ((z ^ (z >> n)) * k) & _MASK64  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_xor_multiply)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _mix64(z: int) -> int:  #47 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 33))))((_shift_xor_multiply)(33, 0xC4CEB9FE1A85EC53, (_shift_xor_multiply)(33, 0xFF51AFD7ED558CCD, z)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64)  #47 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _mix64_variant13(z: int) -> int:  #56 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 31))))((_shift_xor_multiply)(27, 0x94D049BB133111EB, (_shift_xor_multiply)(30, 0xBF58476D1CE4E5B9, z)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64_variant13)  #56 (line in Coconut source)


def _mix_gamma(z: int) -> int:  #65 (line in Coconut source)
# an odd gamma with enough bit transitions
    _coconut_where_g_0 = _mix64_variant13(z) | 1  #68 (line in Coconut source)


    return (_coconut_where_g_0 if bin(_coconut_where_g_0 ^ (_coconut_where_g_0 >> 1)).count("1") >= 24 else _coconut_where_g_0 ^ 0xAAAAAAAAAAAAAAAA)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix_gamma)  #65 (line in Coconut source)


class StdGen(_coconut.typing.NamedTuple("StdGen", [("seed", 'int'), ("gamma", 'int')])):  #71 (line in Coconut source)
    """
    data StdGen  -- a SplitMix64 generator: StdGen(seed, gamma)
    """  #74 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('seed', 'gamma')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        seed: int  #71 (line in Coconut source)
        gamma: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, gamma,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

    def __genWord64__(self) -> (_coconut.typing.Tuple[int, StdGen]):  #76 (line in Coconut source)
        _coconut_where_seed2_0 = (self.seed + self.gamma) & _MASK64  #78 (line in Coconut source)

        return (_mix64(_coconut_where_seed2_0), StdGen(_coconut_where_seed2_0, self.gamma))  #77 (line in Coconut source)


    def __split__(self) -> (_coconut.typing.Tuple[StdGen, StdGen]):  #80 (line in Coconut source)
        _coconut_where_seed2_1 = (self.seed + self.gamma) & _MASK64  #82 (line in Coconut source)
        _coconut_where_seed3_0 = (_coconut_where_seed2_1 + self.gamma) & _MASK64  #83 (line in Coconut source)

        return (StdGen(_coconut_where_seed3_0, self.gamma), StdGen(_mix64(_coconut_where_seed2_1), _mix_gamma(_coconut_where_seed3_0)))  #81 (line in Coconut source)


    def __toSeed__(self) -> bytes:  #85 (line in Coconut source)
        return self.seed.to_bytes(8, "little") + self.gamma.to_bytes(8, "little")  #85 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __fromSeed__(raw: bytes) -> StdGen:  #88 (line in Coconut source)
        return StdGen(int.from_bytes(raw[:8], "little"), int.from_bytes(raw[8:], "little") | 1)  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __seedSize__() -> int:  #92 (line in Coconut source)
        return 16  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'gamma'))  #92 (line in Coconut source)

def mkStdGen(n: int) -> StdGen:  #95 (line in Coconut source)
    """
    mkStdGen :: Int -> StdGen
    """  #98 (line in Coconut source)
    return StdGen(_mix64(n & _MASK64), _mix_gamma((n + _GOLDEN_GAMMA) & _MASK64))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStdGen)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def genWord64(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #102 (line in Coconut source)
    """
    genWord64 :: RandomGen g => g -> (Word64, g)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(g.__genWord64__)()  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def genWord32(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #109 (line in Coconut source)
    """
    genWord32 :: RandomGen g => g -> (Word32, g)
    -- the low 32 bits of genWord64
    """  #113 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        _coconut_match_check_0 = False  #114 (line in Coconut source)
        _coconut_match_temp_0 = False  #114 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #114 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            w = _coconut_sentinel  #114 (line in Coconut source)
            g2 = _coconut_sentinel  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #114 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #114 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if _coconut_match_args_len == 1:  #114 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #114 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #114 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #114 (line in Coconut source)
                w = _coconut_match_set_name_w  #114 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #114 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #114 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #114 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
        if _coconut_match_check_0 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)', _coconut_match_args)  #114 (line in Coconut source)
        return (w & 0xFFFFFFFF, g2)  #114 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(genWord64(g))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord32)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def split(g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #117 (line in Coconut source)
    """
    split :: RandomGen g => g -> (g, g)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(g.__split__)()  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def genWord64R(m: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #124 (line in Coconut source)
    """
    genWord64R :: RandomGen g => Word64 -> g -> (Word64, g)
    -- uniform in [0, m], by bitmask with rejection
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_bitmask_with_rejection)(m, g)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64R)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _bitmask_with_rejection(r: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #132 (line in Coconut source)
    """A uniform integer in [0, r], from as many 64-bit words as r needs."""  #133 (line in Coconut source)
    while True:  #132 (line in Coconut source)
        words = max(1, (r.bit_length() + 63) // 64)  #134 (line in Coconut source)
        mask = (1 << max(1, r.bit_length())) - 1  #135 (line in Coconut source)
        x, g2 = _gen_words(words, 0, g)  #136 (line in Coconut source)
        if x & mask <= r:  #137 (line in Coconut source)
            return (x & mask, g2)  #137 (line in Coconut source)
        try:  #137 (line in Coconut source)
            _coconut_tre_check_0 = _bitmask_with_rejection is _coconut_recursive_func_0  #137 (line in Coconut source)
        except _coconut.NameError:  #137 (line in Coconut source)
            _coconut_tre_check_0 = False  #137 (line in Coconut source)
        if _coconut_tre_check_0:  #137 (line in Coconut source)
            (r, g,) = (r, g2,)  #137 (line in Coconut source)
            continue  #137 (line in Coconut source)
        else:  #137 (line in Coconut source)
            return _coconut_tail_call_of(_bitmask_with_rejection)(r, g2)  #137 (line in Coconut source)
        return None  #132 (line in Coconut source)


_coconut_recursive_func_0 = _bitmask_with_rejection  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmask_with_rejection)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _gen_words(n: int, acc: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #140 (line in Coconut source)
    while True:  #140 (line in Coconut source)
        if n == 0:  #141 (line in Coconut source)
            return (acc, g)  #142 (line in Coconut source)
        w, g2 = genWord64(g)  #143 (line in Coconut source)
        try:  #144 (line in Coconut source)
            _coconut_tre_check_0 = _gen_words is _coconut_recursive_func_1  #144 (line in Coconut source)
        except _coconut.NameError:  #144 (line in Coconut source)
            _coconut_tre_check_0 = False  #144 (line in Coconut source)
        if _coconut_tre_check_0:  #144 (line in Coconut source)
            (n, acc, g,) = (n - 1, (acc << 64) | w, g2,)  #144 (line in Coconut source)
            continue  #144 (line in Coconut source)
        else:  #144 (line in Coconut source)
            return _coconut_tail_call_of(_gen_words)(n - 1, (acc << 64) | w, g2)  #144 (line in Coconut source)
        return None  #140 (line in Coconut source)





_coconut_recursive_func_1 = _gen_words  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_words)  #140 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def randomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #150 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('1 bounds, g', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "g": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #155 (line in Coconut source)
    def randomR(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #150 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #150 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #150 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #150 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #150 (line in Coconut source)
        if not _coconut_match_check_1:  #157 (line in Coconut source)
            if not TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_case_fact_0 = (1 <= _coconut_match_args_len <= 2)  #157 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
                _coconut_match_temp_2 = False  #157 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    lo = _coconut_sentinel  #157 (line in Coconut source)
                    hi = _coconut_sentinel  #157 (line in Coconut source)
                    g = _coconut_sentinel  #157 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #157 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #157 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #157 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_3[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_3[1]  #157 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_4  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_1 = True  #157 (line in Coconut source)
                if _coconut_match_check_1:  #157 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #157 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #157 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #157 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #157 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #157 (line in Coconut source)
                        g = _coconut_match_set_name_g  #157 (line in Coconut source)
                if _coconut_match_check_1 and not ((defines)(type(lo), "__randomR__")):  #157 (line in Coconut source)
                    _coconut_match_check_1 = False  #157 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_2):  #157 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)

            if _coconut_match_check_1:  #157 (line in Coconut source)

                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        assert (defines)(type(lo), "__randomR__")  #157 (line in Coconut source)
                    return _coconut_tail_call_of(method(type(lo), "__randomR__"))((lo, hi), g)  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
                _coconut_match_temp_5 = False  #158 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                    lo = _coconut_sentinel  #158 (line in Coconut source)
                    hi = _coconut_sentinel  #158 (line in Coconut source)
                    g = _coconut_sentinel  #158 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #158 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #158 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], bool)):  #158 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #158 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_6[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_6[1]  #158 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_7  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_1 = True  #158 (line in Coconut source)
                if _coconut_match_check_1:  #158 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #158 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #158 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #158 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #158 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #158 (line in Coconut source)
                        g = _coconut_match_set_name_g  #158 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_5):  #158 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)

            if _coconut_match_check_1:  #158 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #159 (line in Coconut source)
                    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
                        _coconut_match_check_2 = False  #159 (line in Coconut source)
                        _coconut_match_temp_8 = False  #159 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #159 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #159 (line in Coconut source)
                        if TYPE_CHECKING:  #159 (line in Coconut source)
                            n = _coconut_sentinel  #159 (line in Coconut source)
                            g2 = _coconut_sentinel  #159 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #159 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #159 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #159 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_args[0]  #159 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #159 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #159 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_9[0]  #159 (line in Coconut source)
                                _coconut_match_set_name_g2 = _coconut_match_temp_9[1]  #159 (line in Coconut source)
                                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                    _coconut_match_check_2 = True  #159 (line in Coconut source)
                        if _coconut_match_check_2:  #159 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #159 (line in Coconut source)
                                n = _coconut_match_set_name_n  #159 (line in Coconut source)
                            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #159 (line in Coconut source)
                                g2 = _coconut_match_set_name_g2  #159 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_8):  #159 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #159 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)', _coconut_match_args)  #159 (line in Coconut source)
                        return (bool(n), g2)  #159 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_lambda_1))(_random_int_r(int(lo), int(hi), g))  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                _coconut_match_temp_10 = False  #160 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                    lo = _coconut_sentinel  #160 (line in Coconut source)
                    hi = _coconut_sentinel  #160 (line in Coconut source)
                    g = _coconut_sentinel  #160 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #160 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and ((isinstance)(_coconut_match_temp_11[0], int)):  #160 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #160 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_11[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_11[1]  #160 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_12  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_match_check_1:  #160 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #160 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #160 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #160 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #160 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #160 (line in Coconut source)
                        g = _coconut_match_set_name_g  #160 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_10):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)

            if _coconut_match_check_1:  #160 (line in Coconut source)

                    return _coconut_tail_call_of(_random_int_r)(lo, hi, g)  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
                _coconut_match_temp_13 = False  #161 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                    lo = _coconut_sentinel  #161 (line in Coconut source)
                    hi = _coconut_sentinel  #161 (line in Coconut source)
                    g = _coconut_sentinel  #161 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #161 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #161 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and ((isinstance)(_coconut_match_temp_14[0], float)):  #161 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #161 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_14[0]  #161 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_14[1]  #161 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_15  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
                if _coconut_match_check_1:  #161 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #161 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #161 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #161 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #161 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #161 (line in Coconut source)
                        g = _coconut_match_set_name_g  #161 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_13):  #161 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)

            if _coconut_match_check_1:  #161 (line in Coconut source)

                    return _coconut_tail_call_of(_random_float_r)(lo, float(hi), g)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                _coconut_match_temp_16 = False  #162 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                    lo = _coconut_sentinel  #162 (line in Coconut source)
                    hi = _coconut_sentinel  #162 (line in Coconut source)
                    g = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #162 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #162 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2) and ((isinstance)(_coconut_match_temp_17[0], str)):  #162 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #162 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_17[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_17[1]  #162 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_18  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_1 = True  #162 (line in Coconut source)
                if _coconut_match_check_1:  #162 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #162 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #162 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #162 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #162 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #162 (line in Coconut source)
                        g = _coconut_match_set_name_g  #162 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_16):  #162 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)

            if _coconut_match_check_1:  #162 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #163 (line in Coconut source)
                    def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
                        _coconut_match_check_3 = False  #163 (line in Coconut source)
                        _coconut_match_temp_19 = False  #163 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_sentinel  #163 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #163 (line in Coconut source)
                        if TYPE_CHECKING:  #163 (line in Coconut source)
                            c = _coconut_sentinel  #163 (line in Coconut source)
                            g2 = _coconut_sentinel  #163 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #163 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #163 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #163 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_args[0]  #163 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #163 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #163 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_20[0]  #163 (line in Coconut source)
                                _coconut_match_set_name_g2 = _coconut_match_temp_20[1]  #163 (line in Coconut source)
                                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                    _coconut_match_check_3 = True  #163 (line in Coconut source)
                        if _coconut_match_check_3:  #163 (line in Coconut source)
                            if _coconut_match_set_name_c is not _coconut_sentinel:  #163 (line in Coconut source)
                                c = _coconut_match_set_name_c  #163 (line in Coconut source)
                            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #163 (line in Coconut source)
                                g2 = _coconut_match_set_name_g2  #163 (line in Coconut source)
                        if _coconut_match_check_3 and (_coconut_match_temp_19):  #163 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #163 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)', _coconut_match_args)  #163 (line in Coconut source)
                        return (chr(c), g2)  #163 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_lambda_2))(_random_int_r(ord(lo), ord(hi), g))  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                _coconut_match_temp_21 = False  #164 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                    lo = _coconut_sentinel  #164 (line in Coconut source)
                    hi = _coconut_sentinel  #164 (line in Coconut source)
                    g = _coconut_sentinel  #164 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #164 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2) and ((_is_enum)(_coconut_match_temp_22[0])):  #164 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #164 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_22[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_22[1]  #164 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_23  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
                if _coconut_match_check_1:  #164 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #164 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #164 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #164 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #164 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #164 (line in Coconut source)
                        g = _coconut_match_set_name_g  #164 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_21):  #164 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)

            if _coconut_match_check_1:  #164 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #165 (line in Coconut source)
                    def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
                        _coconut_match_check_4 = False  #165 (line in Coconut source)
                        _coconut_match_temp_24 = False  #165 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #165 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #165 (line in Coconut source)
                        if TYPE_CHECKING:  #165 (line in Coconut source)
                            e = _coconut_sentinel  #165 (line in Coconut source)
                            g2 = _coconut_sentinel  #165 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #165 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #165 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #165 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_args[0]  #165 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_25, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #165 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)  #165 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_25[0]  #165 (line in Coconut source)
                                _coconut_match_set_name_g2 = _coconut_match_temp_25[1]  #165 (line in Coconut source)
                                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                    _coconut_match_check_4 = True  #165 (line in Coconut source)
                        if _coconut_match_check_4:  #165 (line in Coconut source)
                            if _coconut_match_set_name_e is not _coconut_sentinel:  #165 (line in Coconut source)
                                e = _coconut_match_set_name_e  #165 (line in Coconut source)
                            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #165 (line in Coconut source)
                                g2 = _coconut_match_set_name_g2  #165 (line in Coconut source)
                        if _coconut_match_check_4 and (_coconut_match_temp_24):  #165 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #165 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)', _coconut_match_args)  #165 (line in Coconut source)
                        return (toEnum(e, type(lo)), g2)  #165 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_lambda_3))(_random_int_r(fromEnum(lo), fromEnum(hi), g))  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                _coconut_match_temp_26 = False  #166 (line in Coconut source)
                _coconut_match_set_name_los = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_his = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    los = _coconut_sentinel  #166 (line in Coconut source)
                    his = _coconut_sentinel  #166 (line in Coconut source)
                    g = _coconut_sentinel  #166 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #166 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #166 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2) and ((isinstance)(_coconut_match_temp_27[0], tuple)) and ((isinstance)(_coconut_match_temp_27[1], tuple)):  #166 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #166 (line in Coconut source)
                        _coconut_match_set_name_los = _coconut_match_temp_27[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_his = _coconut_match_temp_27[1]  #166 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_28  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)
                    if _coconut_match_set_name_los is not _coconut_sentinel:  #166 (line in Coconut source)
                        los = _coconut_match_set_name_los  #166 (line in Coconut source)
                    if _coconut_match_set_name_his is not _coconut_sentinel:  #166 (line in Coconut source)
                        his = _coconut_match_set_name_his  #166 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #166 (line in Coconut source)
                        g = _coconut_match_set_name_g  #166 (line in Coconut source)
                if _coconut_match_check_1 and not (len(los) == len(his)):  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #166 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_26):  #166 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)

            if _coconut_match_check_1:  #166 (line in Coconut source)

                    if TYPE_CHECKING:  #166 (line in Coconut source)
                        assert len(los) == len(his)  #166 (line in Coconut source)
                    return _coconut_tail_call_of(_random_each)(randomR, zip(los, his), g)  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
                _coconut_match_temp_29 = False  #168 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                    lo = _coconut_sentinel  #168 (line in Coconut source)
                if _coconut_match_args_len == 2:  #168 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #168 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2):  #168 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)  #168 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_30[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_match_check_1:  #168 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #168 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #168 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_29):  #168 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)

            if _coconut_match_check_1:  #168 (line in Coconut source)

                    raise TypeError("no Random instance for {_coconut_format_0}".format(_coconut_format_0=(type(lo).__name__)))  #169 (line in Coconut source)



        if _coconut_match_check_1 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def randomR:', _coconut_match_args)  #150 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def _random_int_r(lo: int, hi: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #172 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #173 (line in Coconut source)
    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        _coconut_match_check_5 = False  #173 (line in Coconut source)
        _coconut_match_temp_31 = False  #173 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_sentinel  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            x = _coconut_sentinel  #173 (line in Coconut source)
            g2 = _coconut_sentinel  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #173 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #173 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #173 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if _coconut_match_args_len == 1:  #173 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_args[0]  #173 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #173 (line in Coconut source)
                _coconut_match_temp_31 = _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32[0]  #173 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_32[1]  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_5 = True  #173 (line in Coconut source)
        if _coconut_match_check_5:  #173 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)
            if _coconut_match_set_name_g2 is not _coconut_sentinel:  #173 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #173 (line in Coconut source)
        if _coconut_match_check_5 and (_coconut_match_temp_31):  #173 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
        if _coconut_match_check_5 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)', _coconut_match_args)  #173 (line in Coconut source)
        return (min(lo, hi) + x, g2)  #173 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_4))(_bitmask_with_rejection(abs(hi - lo), g))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_int_r)  #172 (line in Coconut source)


def _random_float_r(lo: float, hi: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #176 (line in Coconut source)
    if lo == hi:  #177 (line in Coconut source)
        return (lo, g)  #178 (line in Coconut source)
    w, g2 = genWord64(g)  #179 (line in Coconut source)
    x = w / _MASK64  #180 (line in Coconut source)
    return (x * lo + (1 - x) * hi, g2)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_float_r)  #176 (line in Coconut source)


def _random_each(step: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], args: _coconut.typing.Iterable[T.Any], g: T.Any) -> (_coconut.typing.Tuple[tuple, T.Any]):  #184 (line in Coconut source)
# a tuple of step(arg, g) for each arg, threading g through
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            acc = arg = _coconut.typing.cast(_coconut.typing.Any, None)  #186 (line in Coconut source)
        else:  #186 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #186 (line in Coconut source)
            except _coconut.NameError: pass  #186 (line in Coconut source)
            try: arg = _coconut_lambda_locals_0['arg'] if 'arg' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #186 (line in Coconut source)
            except _coconut.NameError: pass  #186 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #186 (line in Coconut source)
        def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
            _coconut_match_check_6 = False  #186 (line in Coconut source)
            _coconut_match_temp_33 = False  #186 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #186 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                x = _coconut_sentinel  #186 (line in Coconut source)
                g2 = _coconut_sentinel  #186 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #186 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #186 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #186 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #186 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #186 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34[0]  #186 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_34[1]  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_6 = True  #186 (line in Coconut source)
            if _coconut_match_check_6:  #186 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #186 (line in Coconut source)
                    x = _coconut_match_set_name_x  #186 (line in Coconut source)
                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #186 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #186 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_33):  #186 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)
            if _coconut_match_check_6 is False:  #186 (line in Coconut source)
                raise _coconut_FunctionMatchError('(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),', _coconut_match_args)  #186 (line in Coconut source)
            return (acc[0] + (x,), g2)  #186 (line in Coconut source)

        return _coconut_lambda_5  #186 (line in Coconut source)
    return reduce(lambda acc, arg: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: acc, lambda: arg, )))))(step(arg, acc[1])), args, ((), g))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_each)  #184 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #193 (line in Coconut source)
    return type_parts(tp)[0]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #193 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def random(tp: T.Any, g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #196 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #196 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 tp, g', {"tp": 'T.Any', "g": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #201 (line in Coconut source)
    def random(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #196 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #196 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #196 (line in Coconut source)
        while True:  #196 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #196 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #196 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
            if not _coconut_match_check_7:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    tp = _coconut_sentinel  #203 (line in Coconut source)
                    g = _coconut_sentinel  #203 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #203 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #203 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_35  #203 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_36  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_7 = True  #203 (line in Coconut source)
                if _coconut_match_check_7:  #203 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #203 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #203 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #203 (line in Coconut source)
                        g = _coconut_match_set_name_g  #203 (line in Coconut source)
                if _coconut_match_check_7 and not (unalias(tp) is not tp):  #203 (line in Coconut source)
                    _coconut_match_check_7 = False  #203 (line in Coconut source)

                if _coconut_match_check_7:  #203 (line in Coconut source)

                        if TYPE_CHECKING:  #203 (line in Coconut source)
                            assert unalias(tp) is not tp  #203 (line in Coconut source)
                        try:  #203 (line in Coconut source)
                            _coconut_tre_check_0 = random is _coconut_recursive_func_2  #203 (line in Coconut source)
                        except _coconut.NameError:  #203 (line in Coconut source)
                            _coconut_tre_check_0 = False  #203 (line in Coconut source)
                        if _coconut_tre_check_0:  #203 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), g)  #203 (line in Coconut source)
                            continue  #203 (line in Coconut source)
                        else:  #203 (line in Coconut source)
                            return _coconut_tail_call_of(random)(unalias(tp), g)  #203 (line in Coconut source)


            if not _coconut_match_check_7:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #204 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #204 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                    tp = _coconut_sentinel  #204 (line in Coconut source)
                    g = _coconut_sentinel  #204 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #204 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_37  #204 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_38  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_7 = True  #204 (line in Coconut source)
                if _coconut_match_check_7:  #204 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #204 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #204 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #204 (line in Coconut source)
                        g = _coconut_match_set_name_g  #204 (line in Coconut source)
                if _coconut_match_check_7 and not ((defines)(_origin(tp), "__random__")):  #204 (line in Coconut source)
                    _coconut_match_check_7 = False  #204 (line in Coconut source)

                if _coconut_match_check_7:  #204 (line in Coconut source)

                        if TYPE_CHECKING:  #204 (line in Coconut source)
                            assert (defines)(_origin(tp), "__random__")  #204 (line in Coconut source)
                        return _coconut_tail_call_of(method(_origin(tp), "__random__"))(g)  #204 (line in Coconut source)

            if not _coconut_match_check_7:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #205 (line in Coconut source)
                if TYPE_CHECKING:  #205 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                    tp = _coconut_sentinel  #205 (line in Coconut source)
                    g = _coconut_sentinel  #205 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #205 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_39  #205 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_40  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_7 = True  #205 (line in Coconut source)
                if _coconut_match_check_7:  #205 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #205 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #205 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #205 (line in Coconut source)
                        g = _coconut_match_set_name_g  #205 (line in Coconut source)
                if _coconut_match_check_7 and not (_origin(tp) is tuple):  #205 (line in Coconut source)
                    _coconut_match_check_7 = False  #205 (line in Coconut source)

                if _coconut_match_check_7:  #205 (line in Coconut source)

                        if TYPE_CHECKING:  #205 (line in Coconut source)
                            assert _origin(tp) is tuple  #205 (line in Coconut source)
                        return _coconut_tail_call_of(_random_each)(random, T.get_args(tp), g)  #205 (line in Coconut source)

            if not _coconut_match_check_7:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                    tp = _coconut_sentinel  #206 (line in Coconut source)
                    g = _coconut_sentinel  #206 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #206 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #206 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_41  #206 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_42  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_7 = True  #206 (line in Coconut source)
                if _coconut_match_check_7:  #206 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #206 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #206 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #206 (line in Coconut source)
                        g = _coconut_match_set_name_g  #206 (line in Coconut source)
                if _coconut_match_check_7 and not (_origin(tp) is bool):  #206 (line in Coconut source)
                    _coconut_match_check_7 = False  #206 (line in Coconut source)

                if _coconut_match_check_7:  #206 (line in Coconut source)

                        if TYPE_CHECKING:  #206 (line in Coconut source)
                            assert _origin(tp) is bool  #206 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((False, True), g)  #206 (line in Coconut source)

            if not _coconut_match_check_7:  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #207 (line in Coconut source)
                if TYPE_CHECKING:  #207 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
                    tp = _coconut_sentinel  #207 (line in Coconut source)
                    g = _coconut_sentinel  #207 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #207 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #207 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_43  #207 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_44  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_7 = True  #207 (line in Coconut source)
                if _coconut_match_check_7:  #207 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #207 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #207 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #207 (line in Coconut source)
                        g = _coconut_match_set_name_g  #207 (line in Coconut source)
                if _coconut_match_check_7 and not (_origin(tp) is int):  #207 (line in Coconut source)
                    _coconut_match_check_7 = False  #207 (line in Coconut source)

                if _coconut_match_check_7:  #207 (line in Coconut source)

                        if TYPE_CHECKING:  #207 (line in Coconut source)
                            assert _origin(tp) is int  #207 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #208 (line in Coconut source)
                        def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
                            _coconut_match_check_8 = False  #208 (line in Coconut source)
                            _coconut_match_temp_45 = False  #208 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_sentinel  #208 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_sentinel  #208 (line in Coconut source)
                            if TYPE_CHECKING:  #208 (line in Coconut source)
                                w = _coconut_sentinel  #208 (line in Coconut source)
                                g2 = _coconut_sentinel  #208 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #208 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #208 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #208 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_args[0]  #208 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_46, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #208 (line in Coconut source)
                                    _coconut_match_temp_45 = _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)  #208 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_46[0]  #208 (line in Coconut source)
                                    _coconut_match_set_name_g2 = _coconut_match_temp_46[1]  #208 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                        _coconut_match_check_8 = True  #208 (line in Coconut source)
                            if _coconut_match_check_8:  #208 (line in Coconut source)
                                if _coconut_match_set_name_w is not _coconut_sentinel:  #208 (line in Coconut source)
                                    w = _coconut_match_set_name_w  #208 (line in Coconut source)
                                if _coconut_match_set_name_g2 is not _coconut_sentinel:  #208 (line in Coconut source)
                                    g2 = _coconut_match_set_name_g2  #208 (line in Coconut source)
                            if _coconut_match_check_8 and (_coconut_match_temp_45):  #208 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)
                            if _coconut_match_check_8 is False:  #208 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)', _coconut_match_args)  #208 (line in Coconut source)
                            return (w - 2**64 if w >= 2**63 else w, g2)  #208 (line in Coconut source)

                        return _coconut_tail_call_of((_coconut_lambda_6))(genWord64(g))  #207 (line in Coconut source)

            if not _coconut_match_check_7:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #208 (line in Coconut source)
                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                    tp = _coconut_sentinel  #208 (line in Coconut source)
                    g = _coconut_sentinel  #208 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #208 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #208 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_47  #208 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_48  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_7 = True  #208 (line in Coconut source)
                if _coconut_match_check_7:  #208 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #208 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #208 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #208 (line in Coconut source)
                        g = _coconut_match_set_name_g  #208 (line in Coconut source)
                if _coconut_match_check_7 and not (_origin(tp) is float):  #208 (line in Coconut source)
                    _coconut_match_check_7 = False  #208 (line in Coconut source)

                if _coconut_match_check_7:  #208 (line in Coconut source)

                        if TYPE_CHECKING:  #208 (line in Coconut source)
                            assert _origin(tp) is float  #208 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((0.0, 1.0), g)  #208 (line in Coconut source)

            if not _coconut_match_check_7:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                    tp = _coconut_sentinel  #209 (line in Coconut source)
                    g = _coconut_sentinel  #209 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #209 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #209 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_49  #209 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_50  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_7 = True  #209 (line in Coconut source)
                if _coconut_match_check_7:  #209 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #209 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #209 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #209 (line in Coconut source)
                        g = _coconut_match_set_name_g  #209 (line in Coconut source)
                if _coconut_match_check_7 and not (_origin(tp) is str or _is_bounded_enum(_origin(tp))):  #209 (line in Coconut source)
                    _coconut_match_check_7 = False  #209 (line in Coconut source)

                if _coconut_match_check_7:  #209 (line in Coconut source)

                        if TYPE_CHECKING:  #209 (line in Coconut source)
                            assert _origin(tp) is str or _is_bounded_enum(_origin(tp))  #209 (line in Coconut source)
                        return _coconut_tail_call_of(randomR)((minBound(_origin(tp)), maxBound(_origin(tp))), g)  #209 (line in Coconut source)

            if not _coconut_match_check_7:  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #212 (line in Coconut source)
                if TYPE_CHECKING:  #212 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                    tp = _coconut_sentinel  #212 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_7 = True  #212 (line in Coconut source)
                if _coconut_match_check_7:  #212 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #212 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #212 (line in Coconut source)

                if _coconut_match_check_7:  #212 (line in Coconut source)

                        raise TypeError("no Random instance for {_coconut_format_0!r}".format(_coconut_format_0=(_origin(tp))))  #213 (line in Coconut source)



            if _coconut_match_check_7 is False:  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def random:', _coconut_match_args)  #196 (line in Coconut source)
            return None  #196 (line in Coconut source)

    _coconut_recursive_func_2 = random  #196 (line in Coconut source)



@_coconut_tco  #216 (line in Coconut source)
def randomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #216 (line in Coconut source)
    """
    randomRs :: (Random a, RandomGen g) => (a, a) -> g -> [a]
    -- an infinite iterator
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(randomR, bounds), g)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRs)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def randoms(tp: T.Any, g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #224 (line in Coconut source)
    """
    randoms :: (Random a, RandomGen g) => g -> [a]
    -- an infinite iterator
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(random, tp), g)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randoms)  #224 (line in Coconut source)


uniform = random  #232 (line in Coconut source)
uniformR = randomR  #233 (line in Coconut source)


# The global generator:


@_coconut_tco  #239 (line in Coconut source)
def _entropy() -> int:  #239 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(_os.urandom(8), "little")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entropy)  #239 (line in Coconut source)


_theStdGen: IORef = IORef(mkStdGen(_entropy()))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def initStdGen() -> IO[StdGen]:  #245 (line in Coconut source)
    """
    initStdGen :: IO StdGen
    -- a generator seeded from system entropy
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mkStdGen(_entropy()))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initStdGen)  #245 (line in Coconut source)


getStdGen: IO[StdGen] = readIORef(_theStdGen)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def setStdGen(g: StdGen) -> IO:  #256 (line in Coconut source)
    """
    setStdGen :: StdGen -> IO ()
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_theStdGen, g)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdGen)  #256 (line in Coconut source)


newStdGen: IO[StdGen] = atomicModifyIORef(_theStdGen, split)  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def getStdRandom(func: _coconut.typing.Callable[[StdGen], (_coconut.typing.Tuple[_coconut_typevar_A_0, StdGen])]) -> IO[_coconut_typevar_A_0]:  #266 (line in Coconut source)
    """
    getStdRandom :: (StdGen -> (a, StdGen)) -> IO a
    -- applies func to the global generator, keeps the new generator, and
    --  returns the value
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(_theStdGen, _coconut_base_compose(func, (swap, 0, False)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdRandom)  #266 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def randomIO(tp: T.Any) -> IO[T.Any]:  #275 (line in Coconut source)
    """
    randomIO :: Random a => IO a
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(random, tp))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomIO)  #275 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def randomRIO(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1])) -> IO[_coconut_typevar_A_1]:  #282 (line in Coconut source)
    """
    randomRIO :: Random a => (a, a) -> IO a
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(randomR, bounds))  #286 (line in Coconut source)


# More from random 1.2 and 1.3:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRIO)  #282 (line in Coconut source)


splitGen = split  #291 (line in Coconut source)
mkStdGen64 = mkStdGen  #292 (line in Coconut source)
uniforms = randoms  #293 (line in Coconut source)
uniformRs = randomRs  #294 (line in Coconut source)


class RandomGen(T.Protocol):  #297 (line in Coconut source)
    """
    class RandomGen g where genWord64 :: g -> (Word64, g)
    """  #300 (line in Coconut source)
    def __genWord64__(self) -> (_coconut.typing.Tuple[int, T.Any]):  #301 (line in Coconut source)
        ...  #301 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #301 (line in Coconut source)

class SplitGen(RandomGen, T.Protocol):  #304 (line in Coconut source)
    """
    class RandomGen g => SplitGen g where splitGen :: g -> (g, g)
    """  #307 (line in Coconut source)
    def __split__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #308 (line in Coconut source)
        ...  #308 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #308 (line in Coconut source)

def _low_bits(bits: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #311 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_g2_0 = genWord64(g)  #313 (line in Coconut source)


    return (_coconut_where_w_0 & ((1 << bits) - 1), _coconut_where_g2_0)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_bits)  #311 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def genWord8(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #316 (line in Coconut source)
    """
    genWord8 :: RandomGen g => g -> (Word8, g)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(8, g)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord8)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def genWord16(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #323 (line in Coconut source)
    """
    genWord16 :: RandomGen g => g -> (Word16, g)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(16, g)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord16)  #323 (line in Coconut source)


genWord32R = genWord64R  #330 (line in Coconut source)


def _repeat(n: int, step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], g: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #333 (line in Coconut source)
    """The n values that step makes in turn, starting from g."""  #334 (line in Coconut source)
    _coconut_where_steps_0 = list(scan(lambda acc, _: step(acc[1]), range(n), (None, g)))[1:]  #336 (line in Coconut source)


    return ([x for x, _ in _coconut_where_steps_0], _coconut_where_steps_0[-1][1] if _coconut_where_steps_0 else g)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #333 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def uniformList(n: int, tp: T.Any, g: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #339 (line in Coconut source)
    """
    uniformList :: (Uniform a, RandomGen g) => Int -> g -> ([a], g)
    -- n values of type tp
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniform, tp), g)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformList)  #339 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def uniformListR(n: int, bounds: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2]), g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_2], T.Any]):  #347 (line in Coconut source)
    """
    uniformListR :: (UniformRange a, RandomGen g) => Int -> (a, a) -> g -> ([a], g)
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniformR, bounds), g)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListR)  #347 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #354 (line in Coconut source)

def uniformShuffleList(xs: _coconut.typing.Iterable[_coconut_typevar_A_3], g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_3], T.Any]):  #354 (line in Coconut source)
    """
    uniformShuffleList :: RandomGen g => [a] -> g -> ([a], g)
    -- sorts xs by a random 128-bit number for each (so its order isn't the
    --  one that Haskell gives for the same generator)
    """  #359 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #361 (line in Coconut source)
    _coconut_where_keys_0, _coconut_where_g2_1 = _repeat(len(_coconut_where_items_0), _coconut_partial(_gen_words, 2, 0), g)  #362 (line in Coconut source)


    return ([x for _, x in sorted(zip(_coconut_where_keys_0, _coconut_where_items_0), key=_coconut.operator.itemgetter((0)))], _coconut_where_g2_1)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleList)  #354 (line in Coconut source)


def uniformByteString(n: int, g: T.Any) -> (_coconut.typing.Tuple[bytes, T.Any]):  #365 (line in Coconut source)
    """
    uniformByteString :: RandomGen g => Int -> g -> (ByteString, g)
    -- n random bytes
    """  #369 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_g2_2 = _repeat((n + 7) // 8, genWord64, g)  #371 (line in Coconut source)


    return (b"".join((w.to_bytes(8, "little") for w in _coconut_where_found_0))[:n], _coconut_where_g2_2)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformByteString)  #365 (line in Coconut source)


uniformShortByteString = genByteString = genShortByteString = uniformByteString  #374 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    def isInRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), x: T.Any) -> bool:  #377 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), x: T.Any) -> None:  #377 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.tuple) and _coconut.len(bounds) == 2:  #377 (line in Coconut source)
            pass  #377 (line in Coconut source)
        else:  #377 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(bounds, bounds if not _coconut.isinstance(bounds, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #377 (line in Coconut source)

else:  #377 (line in Coconut source)
    @_coconut_match_params('1 bounds, x', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "x": 'T.Any', "return": 'bool'})  #377 (line in Coconut source)
    def isInRange(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #377 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #377 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #377 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #377 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #377 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #377 (line in Coconut source)
        if not _coconut_match_check_9:  #383 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #383 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
                _coconut_match_temp_51 = False  #383 (line in Coconut source)
                _coconut_match_set_name_los = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_set_name_his = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #383 (line in Coconut source)
                if TYPE_CHECKING:  #383 (line in Coconut source)
                    los = _coconut_sentinel  #383 (line in Coconut source)
                    his = _coconut_sentinel  #383 (line in Coconut source)
                    xs = _coconut_sentinel  #383 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #383 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #383 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_52, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2) and ((isinstance)(_coconut_match_temp_52[0], tuple)):  #383 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)  #383 (line in Coconut source)
                        _coconut_match_set_name_los = _coconut_match_temp_52[0]  #383 (line in Coconut source)
                        _coconut_match_set_name_his = _coconut_match_temp_52[1]  #383 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_9 = True  #383 (line in Coconut source)
                if _coconut_match_check_9:  #383 (line in Coconut source)
                    if _coconut_match_set_name_los is not _coconut_sentinel:  #383 (line in Coconut source)
                        los = _coconut_match_set_name_los  #383 (line in Coconut source)
                    if _coconut_match_set_name_his is not _coconut_sentinel:  #383 (line in Coconut source)
                        his = _coconut_match_set_name_his  #383 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #383 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #383 (line in Coconut source)
                if _coconut_match_check_9 and not (type(los) is tuple):  #383 (line in Coconut source)
                    _coconut_match_check_9 = False  #383 (line in Coconut source)
                if _coconut_match_check_9 and (_coconut_match_temp_51):  #383 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def isInRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #383 (line in Coconut source)

            if _coconut_match_check_9:  #383 (line in Coconut source)

                    if TYPE_CHECKING:  #383 (line in Coconut source)
                        assert type(los) is tuple  #383 (line in Coconut source)
                    return all((isInRange((lo, hi), x) for lo, hi, x in zip(los, his, xs)))  #383 (line in Coconut source)

        if not _coconut_match_check_9:  #386 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #386 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
                _coconut_match_temp_54 = False  #386 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #386 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #386 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #386 (line in Coconut source)
                if TYPE_CHECKING:  #386 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
                    lo = _coconut_sentinel  #386 (line in Coconut source)
                    hi = _coconut_sentinel  #386 (line in Coconut source)
                    x = _coconut_sentinel  #386 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #386 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #386 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #386 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)  #386 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_55[0]  #386 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_55[1]  #386 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_56  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_9 = True  #386 (line in Coconut source)
                if _coconut_match_check_9:  #386 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #386 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #386 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #386 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #386 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #386 (line in Coconut source)
                        x = _coconut_match_set_name_x  #386 (line in Coconut source)
                if _coconut_match_check_9 and (_coconut_match_temp_54):  #386 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def isInRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #386 (line in Coconut source)

            if _coconut_match_check_9:  #386 (line in Coconut source)

                    return lo <= x <= hi or hi <= x <= lo  #386 (line in Coconut source)


# Seeds:



        if _coconut_match_check_9 is False:  #377 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInRange:', _coconut_match_args)  #377 (line in Coconut source)




class SeedGen(T.Protocol):  #392 (line in Coconut source)
    """
    class SeedGen g where
        fromSeed :: Seed g -> g
        toSeed :: g -> Seed g
    """  #397 (line in Coconut source)
    def __toSeed__(self) -> bytes:  #398 (line in Coconut source)
        ...  #398 (line in Coconut source)


    @staticmethod  #400 (line in Coconut source)
    def __fromSeed__(raw: bytes, /) -> T.Any:  #401 (line in Coconut source)
        ...  #401 (line in Coconut source)


    @staticmethod  #403 (line in Coconut source)
    def __seedSize__() -> int:  #404 (line in Coconut source)
        ...  #404 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #404 (line in Coconut source)

class Seed(_coconut.typing.NamedTuple("Seed", [("unSeed", 'bytes')])):  #407 (line in Coconut source)
    """
    data Seed g
    -- a generator's state as bytes, to save it and load it again
    """  #411 (line in Coconut source)


    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ('unSeed',)  #407 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        unSeed: bytes  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #407 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #407 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeed,) = _coconut.data_field_getters(1)  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeed',))  #407 (line in Coconut source)

unSeed = ((lambda _coconut_obj: _coconut_obj.unSeed) if TYPE_CHECKING else _coconut.operator.attrgetter("unSeed"))  #414 (line in Coconut source)
unSeedToByteString = unSeed  #415 (line in Coconut source)


def toSeed(g: T.Any) -> Seed:  #418 (line in Coconut source)
    """
    toSeed :: SeedGen g => g -> Seed g
    """  #421 (line in Coconut source)
    return Seed(method(g, "__toSeed__")())  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def fromSeed(seed: Seed, tp: T.Any=StdGen) -> T.Any:  #425 (line in Coconut source)
    """
    fromSeed :: SeedGen g => Seed g -> g
    -- a generator of type tp
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__fromSeed__"))(seed.unSeed)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #425 (line in Coconut source)


def toSeed64(g: T.Any) -> T.List[int]:  #433 (line in Coconut source)
    """
    toSeed64 :: SeedGen g => g -> NonEmpty Word64
    """  #436 (line in Coconut source)
    _coconut_where_raw_0 = toSeed(g).unSeed  #438 (line in Coconut source)


    return [int.from_bytes(_coconut_where_raw_0[i:i + 8], "little") for i in range(0, len(_coconut_where_raw_0), 8)]  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed64)  #433 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def fromSeed64(words: _coconut.typing.Iterable[int], tp: T.Any=StdGen) -> T.Any:  #441 (line in Coconut source)
    """
    fromSeed64 :: SeedGen g => NonEmpty Word64 -> g
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(fromSeed)(Seed(b"".join((w.to_bytes(8, "little") for w in words))[:seedSize(tp)]), tp)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed64)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def seedSize(tp: T.Any=StdGen) -> int:  #448 (line in Coconut source)
    """
    seedSize :: SeedGen g => Int
    -- how many bytes a Seed of a tp has
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__seedSize__"))()  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seedSize)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def mkSeed(raw: bytes, tp: T.Any=StdGen) -> T.Any:  #456 (line in Coconut source)
    """
    mkSeed :: (SeedGen g, MonadFail m) => ByteArray -> m (Seed g)
    -- pure(seed), or fail(message) if raw has the wrong length for a tp
    """  #460 (line in Coconut source)
    if len(raw) == seedSize(tp):  #461 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Seed(raw))  #461 (line in Coconut source)
    return _coconut_tail_call_of(fail)("Unexpected number of bytes: {_coconut_format_0}. Exactly {_coconut_format_1} bytes is required by the {_coconut_format_2}".format(_coconut_format_0=(len(raw)), _coconut_format_1=(seedSize(tp)), _coconut_format_2=(tp.__name__)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSeed)  #456 (line in Coconut source)


mkSeedFromByteString = mkSeed  #466 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #469 (line in Coconut source)

def withSeed(seed: Seed, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_4, T.Any])], tp: T.Any=StdGen) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, Seed]):  #469 (line in Coconut source)
    """
    withSeed :: SeedGen g => Seed g -> (g -> (a, g)) -> (a, Seed g)
    """  #472 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_g_1 = func(fromSeed(seed, tp))  #474 (line in Coconut source)


    return (_coconut_where_x_0, toSeed(_coconut_where_g_1))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeed)  #469 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def withSeedFile(path: str, action: _coconut.typing.Callable[[Seed], IO[(_coconut.typing.Tuple[_coconut_typevar_A_5, Seed])]], tp: T.Any=StdGen) -> IO[_coconut_typevar_A_5]:  #477 (line in Coconut source)
    """
    withSeedFile :: SeedGen g => FilePath -> (Seed g -> IO (a, Seed g)) -> IO a
    -- reads the seed in a file, and writes back the one that action gives
    """  #481 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #482 (line in Coconut source)
    def _coconut_lambda_7(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
        _coconut_match_check_10 = False  #482 (line in Coconut source)
        _coconut_match_temp_57 = False  #482 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #482 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut_sentinel  #482 (line in Coconut source)
        if TYPE_CHECKING:  #482 (line in Coconut source)
            x = _coconut_sentinel  #482 (line in Coconut source)
            seed = _coconut_sentinel  #482 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #482 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #482 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #482 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
        if _coconut_match_args_len == 1:  #482 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_match_args[0]  #482 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_58, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #482 (line in Coconut source)
                _coconut_match_temp_57 = _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)  #482 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58[0]  #482 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_temp_58[1]  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_10 = True  #482 (line in Coconut source)
        if _coconut_match_check_10:  #482 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)
            if _coconut_match_set_name_seed is not _coconut_sentinel:  #482 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #482 (line in Coconut source)
        if _coconut_match_check_10 and (_coconut_match_temp_57):  #482 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((x, seed)) => IO(() => _write_bytes(path, seed.unSeed)) |> fmap$(const(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
        if _coconut_match_check_10 is False:  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError(') `bind` (def ((x, seed)) => IO(() => _write_bytes(path, seed.unSeed)) |> fmap$(const(x)))', _coconut_match_args)  #482 (line in Coconut source)
        return (fmap)(const(x), IO(lambda: _write_bytes(path, seed.unSeed)))  #482 (line in Coconut source)

    return _coconut_tail_call_of((bind))((bind)(IO(lambda: _read_bytes(path)), (lambda raw: (bind)(((asTypeOf)(mkSeed(raw, tp), IO(_coconut_partial(ident, ())))), action))), (_coconut_lambda_7))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedFile)  #477 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #487 (line in Coconut source)
    with open(path, "rb") as f:  #488 (line in Coconut source)
        return f.read()  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #487 (line in Coconut source)


def _write_bytes(path: str, raw: bytes) -> None:  #492 (line in Coconut source)
    with open(path, "wb") as f:  #493 (line in Coconut source)
        f.write(raw)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #492 (line in Coconut source)


__all__ = ["StdGen", "mkStdGen", "genWord64", "genWord32", "genWord64R", "split", "randomR", "random", "randomRs", "randoms", "uniform", "uniformR", "initStdGen", "getStdGen", "setStdGen", "newStdGen", "getStdRandom", "randomIO", "randomRIO", "RandomGen", "SplitGen", "splitGen", "mkStdGen64", "genWord8", "genWord16", "genWord32R", "uniforms", "uniformRs", "uniformList", "uniformListR", "uniformShuffleList", "uniformByteString", "uniformShortByteString", "genByteString", "genShortByteString", "isInRange", "SeedGen", "Seed", "toSeed", "fromSeed", "toSeed64", "fromSeed64", "seedSize", "mkSeed", "unSeed", "mkSeedFromByteString", "unSeedToByteString", "withSeed", "withSeedFile"]  #497 (line in Coconut source)
