#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52ccd029

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.typevars import TypeForm  #30 (line in Coconut source)
from prelude.util import unalias  #31 (line in Coconut source)
from prelude.util import type_parts  #31 (line in Coconut source)
from prelude.base.enum import minBound  #32 (line in Coconut source)
from prelude.base.enum import maxBound  #32 (line in Coconut source)
from prelude.base.enum import fromEnum  #32 (line in Coconut source)
from prelude.base.enum import toEnum  #32 (line in Coconut source)
from prelude.base.enum import _is_enum  #32 (line in Coconut source)
from prelude.base.enum import _is_bounded_enum  #32 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.classes import fail  #33 (line in Coconut source)
from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import asTypeOf  #33 (line in Coconut source)
from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.Data.IORef import IORef  #35 (line in Coconut source)
from prelude.Data.IORef import readIORef  #35 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #35 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #35 (line in Coconut source)
from prelude.Data.Tuple import swap  #36 (line in Coconut source)


# SplitMix64:

_MASK64 = 2**64 - 1  #41 (line in Coconut source)
_GOLDEN_GAMMA = 0x9E3779B97F4A7C15  #42 (line in Coconut source)


def _shift_xor_multiply(n: int, k: int, z: int) -> int:  #45 (line in Coconut source)
    return ((z ^ (z >> n)) * k) & _MASK64  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_xor_multiply)  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _mix64(z: int) -> int:  #48 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 33))))(  #49 (line in Coconut source)
        (_shift_xor_multiply)(33, 0xC4CEB9FE1A85EC53,  #52 (line in Coconut source)
        (_shift_xor_multiply)(33, 0xFF51AFD7ED558CCD, z)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64)  #48 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _mix64_variant13(z: int) -> int:  #57 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 31))))(  #58 (line in Coconut source)
        (_shift_xor_multiply)(27, 0x94D049BB133111EB,  #61 (line in Coconut source)
        (_shift_xor_multiply)(30, 0xBF58476D1CE4E5B9, z)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64_variant13)  #57 (line in Coconut source)


def _mix_gamma(z: int) -> int:  #66 (line in Coconut source)
# an odd gamma with enough bit transitions
    _coconut_where_g_0 = _mix64_variant13(z) | 1  #69 (line in Coconut source)


    return (_coconut_where_g_0 if bin(_coconut_where_g_0 ^ (_coconut_where_g_0 >> 1)).count("1") >= 24 else _coconut_where_g_0 ^ 0xAAAAAAAAAAAAAAAA)  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix_gamma)  #66 (line in Coconut source)


class StdGen(_coconut.typing.NamedTuple("StdGen", [("seed", 'int'), ("gamma", 'int')])):  #72 (line in Coconut source)
    """
    data StdGen  -- a SplitMix64 generator: StdGen(seed, gamma)
    """  #75 (line in Coconut source)

    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('seed', 'gamma')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        seed: int  #72 (line in Coconut source)
        gamma: int  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, gamma,) = _coconut.data_field_getters(2)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __genWord64__(self) -> (_coconut.typing.Tuple[int, StdGen]):  #77 (line in Coconut source)
        _coconut_where_seed2_0 = (self.seed + self.gamma) & _MASK64  #79 (line in Coconut source)

        return (_mix64(_coconut_where_seed2_0), StdGen(_coconut_where_seed2_0, self.gamma))  #78 (line in Coconut source)


    def __split__(self) -> (_coconut.typing.Tuple[StdGen, StdGen]):  #81 (line in Coconut source)
        _coconut_where_seed2_1 = (self.seed + self.gamma) & _MASK64  #83 (line in Coconut source)
        _coconut_where_seed3_0 = (_coconut_where_seed2_1 + self.gamma) & _MASK64  #84 (line in Coconut source)

        return (StdGen(_coconut_where_seed3_0, self.gamma), StdGen(_mix64(_coconut_where_seed2_1), _mix_gamma(_coconut_where_seed3_0)))  #82 (line in Coconut source)


    def __toSeed__(self) -> bytes:  #86 (line in Coconut source)
        return self.seed.to_bytes(8, "little") + self.gamma.to_bytes(8, "little")  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    def __fromSeed__(raw: bytes) -> StdGen:  #89 (line in Coconut source)
        return StdGen(int.from_bytes(raw[:8], "little"), int.from_bytes(raw[8:], "little") | 1)  #90 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    def __seedSize__() -> int:  #93 (line in Coconut source)
        return 16  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'gamma'))  #93 (line in Coconut source)

def mkStdGen(n: int) -> StdGen:  #96 (line in Coconut source)
    """
    mkStdGen :: Int -> StdGen
    """  #99 (line in Coconut source)
    return StdGen(_mix64(n & _MASK64), _mix_gamma((n + _GOLDEN_GAMMA) & _MASK64))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStdGen)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def genWord64(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #103 (line in Coconut source)
    """
    genWord64 :: RandomGen g => g -> (Word64, g)
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(g.__genWord64__)()  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def genWord32(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #110 (line in Coconut source)
    """
    genWord32 :: RandomGen g => g -> (Word32, g)
    -- the low 32 bits of genWord64
    """  #114 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #115 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        _coconut_match_check_0 = False  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #115 (line in Coconut source)
            w = _coconut_sentinel  #115 (line in Coconut source)
            g2 = _coconut_sentinel  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if _coconut_match_args_len == 1:  #115 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #115 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #115 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0[0]  #115 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_0[1]  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
        if _coconut_match_check_0:  #115 (line in Coconut source)
            w = _coconut_match_set_name_w  #115 (line in Coconut source)
            g2 = _coconut_match_set_name_g2  #115 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #115 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('genWord64(g) |> def ((w, g2)) => (w & 0xFFFFFFFF, g2)', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
        return (w & 0xFFFFFFFF, g2)  #115 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(genWord64(g))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord32)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def split(g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #118 (line in Coconut source)
    """
    split :: RandomGen g => g -> (g, g)
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(g.__split__)()  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def genWord64R(m: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #125 (line in Coconut source)
    """
    genWord64R :: RandomGen g => Word64 -> g -> (Word64, g)
    -- uniform in [0, m], by bitmask with rejection
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_bitmask_with_rejection)(m, g)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64R)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _bitmask_with_rejection(r: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #133 (line in Coconut source)
    """A uniform integer in [0, r], from as many 64-bit words as r needs."""  #134 (line in Coconut source)
    while True:  #133 (line in Coconut source)
        words = max(1, (r.bit_length() + 63) // 64)  #135 (line in Coconut source)
        mask = (1 << max(1, r.bit_length())) - 1  #136 (line in Coconut source)
        x, g2 = _gen_words(words, 0, g)  #137 (line in Coconut source)
        if x & mask <= r:  #138 (line in Coconut source)
            return (x & mask, g2)  #138 (line in Coconut source)
        try:  #138 (line in Coconut source)
            _coconut_tre_check_0 = _bitmask_with_rejection is _coconut_recursive_func_0  #138 (line in Coconut source)
        except _coconut.NameError:  #138 (line in Coconut source)
            _coconut_tre_check_0 = False  #138 (line in Coconut source)
        if _coconut_tre_check_0:  #138 (line in Coconut source)
            (r, g,) = (r, g2,)  #138 (line in Coconut source)
            continue  #138 (line in Coconut source)
        else:  #138 (line in Coconut source)
            return _coconut_tail_call_of(_bitmask_with_rejection)(r, g2)  #138 (line in Coconut source)
        return None  #133 (line in Coconut source)


_coconut_recursive_func_0 = _bitmask_with_rejection  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmask_with_rejection)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _gen_words(n: int, acc: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #141 (line in Coconut source)
    while True:  #141 (line in Coconut source)
        if n == 0:  #142 (line in Coconut source)
            return (acc, g)  #143 (line in Coconut source)
        w, g2 = genWord64(g)  #144 (line in Coconut source)
        try:  #145 (line in Coconut source)
            _coconut_tre_check_0 = _gen_words is _coconut_recursive_func_1  #145 (line in Coconut source)
        except _coconut.NameError:  #145 (line in Coconut source)
            _coconut_tre_check_0 = False  #145 (line in Coconut source)
        if _coconut_tre_check_0:  #145 (line in Coconut source)
            (n, acc, g,) = (n - 1, (acc << 64) | w, g2,)  #145 (line in Coconut source)
            continue  #145 (line in Coconut source)
        else:  #145 (line in Coconut source)
            return _coconut_tail_call_of(_gen_words)(n - 1, (acc << 64) | w, g2)  #145 (line in Coconut source)
        return None  #141 (line in Coconut source)





_coconut_recursive_func_1 = _gen_words  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_words)  #141 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def randomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #151 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #151 (line in Coconut source)

        _coconut_case_item_0 = bounds  #158 (line in Coconut source)
        if _coconut.bool():  #158 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #158 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #158 (line in Coconut source)
            _coconut_case_lo_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            _coconut_case_hi_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            _coconut_case_g_0 = g  #158 (line in Coconut source)
            if (defines)(type(_coconut_case_lo_0), "__randomR__"):  #158 (line in Coconut source)
                return method(type(_coconut_case_lo_0), "__randomR__")((_coconut_case_lo_0, _coconut_case_hi_0), _coconut_case_g_0)  #158 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_lo_1 = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_case_item_1 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #159 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, bool)  #159 (line in Coconut source)
            _coconut_case_hi_1 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #159 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
                _coconut_match_check_1 = False  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #160 (line in Coconut source)
                    n = _coconut_sentinel  #160 (line in Coconut source)
                    g2 = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
                if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #160 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #160 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_match_check_1:  #160 (line in Coconut source)
                    n = _coconut_match_set_name_n  #160 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #160 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                if _coconut_match_check_1 is False:  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                return (bool(n), g2)  #160 (line in Coconut source)

            return (_coconut_lambda_1)(_random_int_r(int(_coconut_case_lo_1), int(_coconut_case_hi_1), g))  #160 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #161 (line in Coconut source)
            _coconut_case_lo_2 = _coconut_sentinel  #161 (line in Coconut source)
            _coconut_case_item_2 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #161 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #161 (line in Coconut source)
            _coconut_case_hi_2 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #161 (line in Coconut source)
            return _random_int_r(_coconut_case_lo_2, _coconut_case_hi_2, g)  #161 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_lo_3 = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_case_item_3 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, float)  #162 (line in Coconut source)
            _coconut_case_hi_3 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)
            return _random_float_r(_coconut_case_lo_3, float(_coconut_case_hi_3), g)  #162 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #163 (line in Coconut source)
            _coconut_case_lo_4 = _coconut_sentinel  #163 (line in Coconut source)
            _coconut_case_item_4 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, str)  #163 (line in Coconut source)
            _coconut_case_hi_4 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #164 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
                _coconut_match_check_2 = False  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #164 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #164 (line in Coconut source)
                    c = _coconut_sentinel  #164 (line in Coconut source)
                    g2 = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #164 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #164 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_2[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_match_temp_2[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_2 = True  #164 (line in Coconut source)
                if _coconut_match_check_2:  #164 (line in Coconut source)
                    c = _coconut_match_set_name_c  #164 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #164 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #164 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
                if _coconut_match_check_2 is False:  #164 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                return (chr(c), g2)  #164 (line in Coconut source)

            return (_coconut_lambda_2)(_random_int_r(ord(_coconut_case_lo_4), ord(_coconut_case_hi_4), g))  #164 (line in Coconut source)
        _coconut_case_item_5 = bounds  #165 (line in Coconut source)
        if _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_lo_5 = _coconut_sentinel  #165 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #165 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #165 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
            _coconut_case_hi_5 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #166 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
                _coconut_match_check_3 = False  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #166 (line in Coconut source)
                    e = _coconut_sentinel  #166 (line in Coconut source)
                    g2 = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #166 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_3[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_match_temp_3[1]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                if _coconut_match_check_3:  #166 (line in Coconut source)
                    e = _coconut_match_set_name_e  #166 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #166 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #166 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)
                if _coconut_match_check_3 is False:  #166 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)
                return (toEnum(e, type(_coconut_case_lo_5)), g2)  #166 (line in Coconut source)

            return (_coconut_lambda_3)(_random_int_r(fromEnum(_coconut_case_lo_5), fromEnum(_coconut_case_hi_5), g))  #166 (line in Coconut source)
        _coconut_case_item_7 = bounds  #167 (line in Coconut source)
        if _coconut.bool():  #167 (line in Coconut source)
            los = _coconut_sentinel  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #167 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #167 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, tuple)  #167 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, tuple)  #167 (line in Coconut source)
            his = _coconut_case_item_9  #167 (line in Coconut source)
            _coconut_case_g_1 = g  #167 (line in Coconut source)
            if len(los) == len(his):  #167 (line in Coconut source)
                return _random_each(randomR, zip(los, his), _coconut_case_g_1)  #168 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #169 (line in Coconut source)
            _coconut_case_lo_6 = _coconut_sentinel  #169 (line in Coconut source)
            raise TypeError(f"no Random instance for {type(_coconut_case_lo_6).__name__}")  #170 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('1 bounds, g', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "g": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #156 (line in Coconut source)
    def randomR(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #151 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_4:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #158 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #158 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_4[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_4[1]  #158 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_5  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_4 = True  #158 (line in Coconut source)
            if _coconut_match_check_4:  #158 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #158 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #158 (line in Coconut source)
                g = _coconut_match_set_name_g  #158 (line in Coconut source)
                if (defines)(type(lo), "__randomR__"):  #158 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #158 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)

                    return _coconut_tail_call_of(method(type(lo), "__randomR__"))((lo, hi), g)  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_4 = False  #158 (line in Coconut source)

        if not _coconut_match_check_4:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #159 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], bool)):  #159 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_6[0]  #159 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_6[1]  #159 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_7  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_4 = True  #159 (line in Coconut source)
            if _coconut_match_check_4:  #159 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #159 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #159 (line in Coconut source)
                g = _coconut_match_set_name_g  #159 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #159 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
                    _coconut_match_check_1 = False  #160 (line in Coconut source)
                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #160 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #160 (line in Coconut source)
                        n = _coconut_sentinel  #160 (line in Coconut source)
                        g2 = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #160 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #160 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_1 = True  #160 (line in Coconut source)
                    if _coconut_match_check_1:  #160 (line in Coconut source)
                        n = _coconut_match_set_name_n  #160 (line in Coconut source)
                        g2 = _coconut_match_set_name_g2  #160 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #160 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #160 (line in Coconut source)
                        raise _coconut_FunctionMatchError('_random_int_r(int(lo), int(hi), g) |> def ((n, g2)) => (bool(n), g2)', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                    return (bool(n), g2)  #160 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_1))(_random_int_r(int(lo), int(hi), g))  #160 (line in Coconut source)

        if not _coconut_match_check_4:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #161 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2) and ((isinstance)(_coconut_match_temp_8[0], int)):  #161 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_8[0]  #161 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_8[1]  #161 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_9  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #161 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #161 (line in Coconut source)
                g = _coconut_match_set_name_g  #161 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #161 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)

                return _coconut_tail_call_of(_random_int_r)(lo, hi, g)  #161 (line in Coconut source)

        if not _coconut_match_check_4:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #162 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], float)):  #162 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_10[0]  #162 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_10[1]  #162 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_11  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_4 = True  #162 (line in Coconut source)
            if _coconut_match_check_4:  #162 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #162 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #162 (line in Coconut source)
                g = _coconut_match_set_name_g  #162 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #162 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)

                return _coconut_tail_call_of(_random_float_r)(lo, float(hi), g)  #162 (line in Coconut source)

        if not _coconut_match_check_4:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #163 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((isinstance)(_coconut_match_temp_12[0], str)):  #163 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_12[0]  #163 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_12[1]  #163 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_13  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_4 = True  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #163 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #163 (line in Coconut source)
                g = _coconut_match_set_name_g  #163 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #163 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #164 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
                    _coconut_match_check_2 = False  #164 (line in Coconut source)
                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_sentinel  #164 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #164 (line in Coconut source)
                        c = _coconut_sentinel  #164 (line in Coconut source)
                        g2 = _coconut_sentinel  #164 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #164 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #164 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_2[0]  #164 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_match_temp_2[1]  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_2 = True  #164 (line in Coconut source)
                    if _coconut_match_check_2:  #164 (line in Coconut source)
                        c = _coconut_match_set_name_c  #164 (line in Coconut source)
                        g2 = _coconut_match_set_name_g2  #164 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #164 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
                    if _coconut_match_check_2 is False:  #164 (line in Coconut source)
                        raise _coconut_FunctionMatchError('_random_int_r(ord(lo), ord(hi), g) |> def ((c, g2)) => (chr(c), g2)', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                    return (chr(c), g2)  #164 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_2))(_random_int_r(ord(lo), ord(hi), g))  #164 (line in Coconut source)

        if not _coconut_match_check_4:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #165 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and ((_is_enum)(_coconut_match_temp_14[0])):  #165 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_14[0]  #165 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_14[1]  #165 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_15  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_4 = True  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #165 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #165 (line in Coconut source)
                g = _coconut_match_set_name_g  #165 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #165 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #166 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
                    _coconut_match_check_3 = False  #166 (line in Coconut source)
                    if TYPE_CHECKING:  #166 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #166 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #166 (line in Coconut source)
                        e = _coconut_sentinel  #166 (line in Coconut source)
                        g2 = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #166 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #166 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_3[0]  #166 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_match_temp_3[1]  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_3 = True  #166 (line in Coconut source)
                    if _coconut_match_check_3:  #166 (line in Coconut source)
                        e = _coconut_match_set_name_e  #166 (line in Coconut source)
                        g2 = _coconut_match_set_name_g2  #166 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #166 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #166 (line in Coconut source)
                        raise _coconut_FunctionMatchError('_random_int_r(fromEnum(lo), fromEnum(hi), g) |> def ((e, g2)) => (toEnum(e, type(lo)), g2)', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)
                    return (toEnum(e, type(lo)), g2)  #166 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_3))(_random_int_r(fromEnum(lo), fromEnum(hi), g))  #166 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #167 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2) and ((isinstance)(_coconut_match_temp_16[0], tuple)):  #167 (line in Coconut source)
                    _coconut_match_set_name_los = _coconut_match_temp_16[0]  #167 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_17  #167 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16[1], tuple):  #167 (line in Coconut source)
                        _coconut_match_set_name_his = _coconut_match_temp_16[1]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                los = _coconut_match_set_name_los  #167 (line in Coconut source)
                his = _coconut_match_set_name_his  #167 (line in Coconut source)
                g = _coconut_match_set_name_g  #167 (line in Coconut source)
                if len(los) == len(his):  #167 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #167 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)

                    return _coconut_tail_call_of(_random_each)(randomR, zip(los, his), g)  #168 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_4 = False  #167 (line in Coconut source)

        if not _coconut_match_check_4:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2:  #169 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #169 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_18[0]  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_4 = True  #169 (line in Coconut source)
            if _coconut_match_check_4:  #169 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #169 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #169 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def randomR:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)

                raise TypeError(f"no Random instance for {type(lo).__name__}")  #170 (line in Coconut source)



        if _coconut_match_check_4 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def randomR:', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




@_coconut_tco  #173 (line in Coconut source)
def _random_int_r(lo: int, hi: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #173 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        _coconut_match_check_5 = False  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #174 (line in Coconut source)
            x = _coconut_sentinel  #174 (line in Coconut source)
            g2 = _coconut_sentinel  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if _coconut_match_args_len == 1:  #174 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #174 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19[0]  #174 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_19[1]  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_5 = True  #174 (line in Coconut source)
        if _coconut_match_check_5:  #174 (line in Coconut source)
            x = _coconut_match_set_name_x  #174 (line in Coconut source)
            g2 = _coconut_match_set_name_g2  #174 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #174 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
        if _coconut_match_check_5 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('_bitmask_with_rejection(abs(hi - lo), g) |> def ((x, g2)) => (min(lo, hi) + x, g2)', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
        return (min(lo, hi) + x, g2)  #174 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_4))(_bitmask_with_rejection(abs(hi - lo), g))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_int_r)  #173 (line in Coconut source)


def _random_float_r(lo: float, hi: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #177 (line in Coconut source)
    if lo == hi:  #178 (line in Coconut source)
        return (lo, g)  #179 (line in Coconut source)
    w, g2 = genWord64(g)  #180 (line in Coconut source)
    x = w / _MASK64  #181 (line in Coconut source)
    return (x * lo + (1 - x) * hi, g2)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_float_r)  #177 (line in Coconut source)


def _random_each(step: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], args: _coconut.typing.Iterable[T.Any], g: T.Any) -> (_coconut.typing.Tuple[tuple, T.Any]):  #185 (line in Coconut source)
# a tuple of step(arg, g) for each arg, threading g through
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            acc = arg = _coconut.typing.cast(_coconut.typing.Any, None)  #188 (line in Coconut source)
        else:  #187 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
            try: arg = _coconut_lambda_locals_0['arg'] if 'arg' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #187 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
            _coconut_match_check_6 = False  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #187 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_sentinel  #187 (line in Coconut source)
                x = _coconut_sentinel  #187 (line in Coconut source)
                g2 = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #187 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #187 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #187 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_20[1]  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_6 = True  #187 (line in Coconut source)
            if _coconut_match_check_6:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #187 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #187 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
            if _coconut_match_check_6 is False:  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('(acc, arg) => step(arg, acc[1]) |> (def ((x, g2)) => (acc[0] + (x,), g2)),', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
            return (acc[0] + (x,), g2)  #188 (line in Coconut source)

        return _coconut_lambda_5  #187 (line in Coconut source)
    return reduce(  #187 (line in Coconut source)
        lambda acc, arg: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: acc, lambda: arg, )))))(step(arg, acc[1])),  #188 (line in Coconut source)
        args,  #189 (line in Coconut source)
        ((), g))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_each)  #185 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #194 (line in Coconut source)
    return type_parts(tp)[0]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #194 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def random(tp: TypeForm[_coconut_typevar_A_0], g: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]):  #197 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #197 (line in Coconut source)

        _coconut_case_g_2 = g  #204 (line in Coconut source)
        if unalias(tp) is not tp:  #204 (line in Coconut source)
            return random(unalias(tp), _coconut_case_g_2)  #204 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_sentinel  #205 (line in Coconut source)
        _coconut_case_g_3 = g  #205 (line in Coconut source)
        if (defines)(_origin(_coconut_case_tp_0), "__random__"):  #205 (line in Coconut source)
            return method(_origin(_coconut_case_tp_0), "__random__")(_coconut_case_g_3)  #205 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  # type: ignore  #206 (line in Coconut source)
        _coconut_case_g_4 = g  # type: ignore  #206 (line in Coconut source)
        if _origin(_coconut_case_tp_1) is tuple:  # type: ignore  #206 (line in Coconut source)
            return _random_each(random, T.get_args(_coconut_case_tp_1), _coconut_case_g_4)  # type: ignore  #206 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #207 (line in Coconut source)
        _coconut_case_g_5 = g  #207 (line in Coconut source)
        if _origin(_coconut_case_tp_2) is bool:  #207 (line in Coconut source)
            return randomR((False, True), _coconut_case_g_5)  #207 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #208 (line in Coconut source)
        _coconut_case_g_6 = g  #208 (line in Coconut source)
        if _origin(_coconut_case_tp_3) is int:  #208 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
                _coconut_match_check_7 = False  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #209 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #209 (line in Coconut source)
                    w = _coconut_sentinel  #209 (line in Coconut source)
                    g2 = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
                if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #209 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #209 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_21[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_match_temp_21[1]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_7 = True  #209 (line in Coconut source)
                if _coconut_match_check_7:  #209 (line in Coconut source)
                    w = _coconut_match_set_name_w  #209 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #209 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
                if _coconut_match_check_7 is False:  #209 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
                return (w - 2**64 if w >= 2**63 else w, g2)  #209 (line in Coconut source)

            return (_coconut_lambda_6)(genWord64(_coconut_case_g_6))  #208 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #209 (line in Coconut source)
        _coconut_case_g_7 = g  #209 (line in Coconut source)
        if _origin(_coconut_case_tp_4) is float:  #209 (line in Coconut source)
            return randomR((0.0, 1.0), _coconut_case_g_7)  #209 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #210 (line in Coconut source)
        _coconut_case_g_8 = g  #210 (line in Coconut source)
        if _origin(_coconut_case_tp_5) is str or _is_bounded_enum(_origin(_coconut_case_tp_5)):  #210 (line in Coconut source)
            return randomR(  #210 (line in Coconut source)
                (minBound(_origin(_coconut_case_tp_5)), maxBound(_origin(_coconut_case_tp_5))), _coconut_case_g_8)  #211 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #213 (line in Coconut source)
        raise TypeError(f"no Random instance for {_origin(_coconut_case_tp_6)!r}")  #214 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('0 tp, g', {"g": 'T.Any'})  #202 (line in Coconut source)
    def random(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #197 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #197 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #197 (line in Coconut source)
        while True:  #197 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #197 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
            if not _coconut_match_check_8:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #204 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_22  #204 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_8 = True  #204 (line in Coconut source)
                if _coconut_match_check_8:  #204 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #204 (line in Coconut source)
                    g = _coconut_match_set_name_g  #204 (line in Coconut source)
                    if unalias(tp) is not tp:  #204 (line in Coconut source)

                        try:  #204 (line in Coconut source)
                            _coconut_tre_check_0 = random is _coconut_recursive_func_2  #204 (line in Coconut source)
                        except _coconut.NameError:  #204 (line in Coconut source)
                            _coconut_tre_check_0 = False  #204 (line in Coconut source)
                        if _coconut_tre_check_0:  #204 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), g)  #204 (line in Coconut source)
                            continue  #204 (line in Coconut source)
                        else:  #204 (line in Coconut source)
                            return _coconut_tail_call_of(random)(unalias(tp), g)  #204 (line in Coconut source)

                    else:  #204 (line in Coconut source)
                        _coconut_match_check_8 = False  #204 (line in Coconut source)

            if not _coconut_match_check_8:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #205 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_24  #205 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_25  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_8 = True  #205 (line in Coconut source)
                if _coconut_match_check_8:  #205 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #205 (line in Coconut source)
                    g = _coconut_match_set_name_g  #205 (line in Coconut source)
                    if (defines)(_origin(tp), "__random__"):  #205 (line in Coconut source)

                        return _coconut_tail_call_of(method(_origin(tp), "__random__"))(g)  #205 (line in Coconut source)
                    else:  #205 (line in Coconut source)
                        _coconut_match_check_8 = False  #205 (line in Coconut source)

            if not _coconut_match_check_8:  # type: ignore  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #206 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  # type: ignore  #206 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #206 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  # type: ignore  #206 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  # type: ignore  #206 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_27  # type: ignore  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #206 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #206 (line in Coconut source)
                if _coconut_match_check_8:  # type: ignore  #206 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  # type: ignore  #206 (line in Coconut source)
                    g = _coconut_match_set_name_g  # type: ignore  #206 (line in Coconut source)
                    if _origin(tp) is tuple:  # type: ignore  #206 (line in Coconut source)

                        return _coconut_tail_call_of(_random_each)(random, T.get_args(tp), g)  # type: ignore  #206 (line in Coconut source)
                    else:  # type: ignore  #206 (line in Coconut source)
                        _coconut_match_check_8 = False  # type: ignore  #206 (line in Coconut source)

            if not _coconut_match_check_8:  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #207 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #207 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_28  #207 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_29  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_8 = True  #207 (line in Coconut source)
                if _coconut_match_check_8:  #207 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #207 (line in Coconut source)
                    g = _coconut_match_set_name_g  #207 (line in Coconut source)
                    if _origin(tp) is bool:  #207 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)((False, True), g)  #207 (line in Coconut source)
                    else:  #207 (line in Coconut source)
                        _coconut_match_check_8 = False  #207 (line in Coconut source)

            if not _coconut_match_check_8:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #208 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #208 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_30  #208 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_31  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_8 = True  #208 (line in Coconut source)
                if _coconut_match_check_8:  #208 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #208 (line in Coconut source)
                    g = _coconut_match_set_name_g  #208 (line in Coconut source)
                    if _origin(tp) is int:  #208 (line in Coconut source)

                        @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
                        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
                            _coconut_match_check_7 = False  #209 (line in Coconut source)
                            if TYPE_CHECKING:  #209 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_sentinel  #209 (line in Coconut source)
                                _coconut_match_set_name_g2 = _coconut_sentinel  #209 (line in Coconut source)
                                w = _coconut_sentinel  #209 (line in Coconut source)
                                g2 = _coconut_sentinel  #209 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_args[0]  #209 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #209 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_21[0]  #209 (line in Coconut source)
                                    _coconut_match_set_name_g2 = _coconut_match_temp_21[1]  #209 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                                        _coconut_match_check_7 = True  #209 (line in Coconut source)
                            if _coconut_match_check_7:  #209 (line in Coconut source)
                                w = _coconut_match_set_name_w  #209 (line in Coconut source)
                                g2 = _coconut_match_set_name_g2  #209 (line in Coconut source)
                            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #209 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
                            if _coconut_match_check_7 is False:  #209 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(tp, g if _origin(tp) is int) = genWord64(g) |> def ((w, g2)) => (w - 2**64 if w >= 2**63 else w, g2)', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
                            return (w - 2**64 if w >= 2**63 else w, g2)  #209 (line in Coconut source)

                        return _coconut_tail_call_of((_coconut_lambda_6))(genWord64(g))  #208 (line in Coconut source)
                    else:  #208 (line in Coconut source)
                        _coconut_match_check_8 = False  #208 (line in Coconut source)

            if not _coconut_match_check_8:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #209 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #209 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_32  #209 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_33  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_8 = True  #209 (line in Coconut source)
                if _coconut_match_check_8:  #209 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #209 (line in Coconut source)
                    g = _coconut_match_set_name_g  #209 (line in Coconut source)
                    if _origin(tp) is float:  #209 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)((0.0, 1.0), g)  #209 (line in Coconut source)
                    else:  #209 (line in Coconut source)
                        _coconut_match_check_8 = False  #209 (line in Coconut source)

            if not _coconut_match_check_8:  #210 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #210 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #210 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_34  #210 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_35  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_8 = True  #210 (line in Coconut source)
                if _coconut_match_check_8:  #210 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #210 (line in Coconut source)
                    g = _coconut_match_set_name_g  #210 (line in Coconut source)
                    if _origin(tp) is str or _is_bounded_enum(_origin(tp)):  #210 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)(  #210 (line in Coconut source)
                            (minBound(_origin(tp)), maxBound(_origin(tp))), g)  #211 (line in Coconut source)
                    else:  #210 (line in Coconut source)
                        _coconut_match_check_8 = False  #210 (line in Coconut source)

            if not _coconut_match_check_8:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_8 = True  #213 (line in Coconut source)
                if _coconut_match_check_8:  #213 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #213 (line in Coconut source)

                    raise TypeError(f"no Random instance for {_origin(tp)!r}")  #214 (line in Coconut source)



            if _coconut_match_check_8 is False:  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def random[A]:', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
            return None  #197 (line in Coconut source)

    _coconut_recursive_func_2 = random  #197 (line in Coconut source)



@_coconut_tco  #217 (line in Coconut source)
def randomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #217 (line in Coconut source)
    """
    randomRs :: (Random a, RandomGen g) => (a, a) -> g -> [a]
    -- an infinite iterator
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(randomR, bounds), g)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRs)  #217 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def randoms(tp: TypeForm[_coconut_typevar_A_1], g: T.Any) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #225 (line in Coconut source)
    """
    randoms :: (Random a, RandomGen g) => g -> [a]
    -- an infinite iterator
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(random, tp), g)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randoms)  #225 (line in Coconut source)


uniform = random  #233 (line in Coconut source)
uniformR = randomR  #234 (line in Coconut source)


# The global generator:


@_coconut_tco  #240 (line in Coconut source)
def _entropy() -> int:  #240 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(_os.urandom(8), "little")  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entropy)  #240 (line in Coconut source)


_theStdGen: IORef = IORef(mkStdGen(_entropy()))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def initStdGen() -> IO[StdGen]:  #246 (line in Coconut source)
    """
    initStdGen :: IO StdGen
    -- a generator seeded from system entropy
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mkStdGen(_entropy()))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initStdGen)  #246 (line in Coconut source)


getStdGen: IO[StdGen] = readIORef(_theStdGen)  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def setStdGen(g: StdGen) -> IO:  #257 (line in Coconut source)
    """
    setStdGen :: StdGen -> IO ()
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_theStdGen, g)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdGen)  #257 (line in Coconut source)


newStdGen: IO[StdGen] = atomicModifyIORef(_theStdGen, split)  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def getStdRandom(func: _coconut.typing.Callable[[StdGen], (_coconut.typing.Tuple[_coconut_typevar_A_2, StdGen])]) -> IO[_coconut_typevar_A_2]:  #267 (line in Coconut source)
    """
    getStdRandom :: (StdGen -> (a, StdGen)) -> IO a
    -- applies func to the global generator, keeps the new generator, and
    --  returns the value
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(_theStdGen, _coconut_base_compose(func, (swap, 0, False)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdRandom)  #267 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def randomIO(tp: TypeForm[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #276 (line in Coconut source)
    """
    randomIO :: Random a => IO a
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(random, tp))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomIO)  #276 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def randomRIO(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])) -> IO[_coconut_typevar_A_4]:  #283 (line in Coconut source)
    """
    randomRIO :: Random a => (a, a) -> IO a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(randomR, bounds))  #287 (line in Coconut source)


# More from random 1.2 and 1.3:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRIO)  #283 (line in Coconut source)


splitGen = split  #292 (line in Coconut source)
mkStdGen64 = mkStdGen  #293 (line in Coconut source)
uniforms = randoms  #294 (line in Coconut source)
uniformRs = randomRs  #295 (line in Coconut source)


class RandomGen(T.Protocol):  #298 (line in Coconut source)
    """
    class RandomGen g where genWord64 :: g -> (Word64, g)
    """  #301 (line in Coconut source)
    def __genWord64__(self) -> (_coconut.typing.Tuple[int, T.Any]):  #302 (line in Coconut source)
        ...  #302 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #302 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #302 (line in Coconut source)

class SplitGen(RandomGen, T.Protocol):  #305 (line in Coconut source)
    """
    class RandomGen g => SplitGen g where splitGen :: g -> (g, g)
    """  #308 (line in Coconut source)
    def __split__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #309 (line in Coconut source)
        ...  #309 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #309 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #309 (line in Coconut source)

def _low_bits(bits: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #312 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_g2_0 = genWord64(g)  #314 (line in Coconut source)


    return (_coconut_where_w_0 & ((1 << bits) - 1), _coconut_where_g2_0)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_bits)  #312 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def genWord8(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #317 (line in Coconut source)
    """
    genWord8 :: RandomGen g => g -> (Word8, g)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(8, g)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord8)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def genWord16(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #324 (line in Coconut source)
    """
    genWord16 :: RandomGen g => g -> (Word16, g)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(16, g)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord16)  #324 (line in Coconut source)


genWord32R = genWord64R  #331 (line in Coconut source)


def _repeat(n: int, step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], g: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #334 (line in Coconut source)
    """The n values that step makes in turn, starting from g."""  #335 (line in Coconut source)
    _coconut_where_steps_0 = list(scan(lambda acc, _: step(acc[1]), range(n), (None, g)))[1:]  #337 (line in Coconut source)


    return ([x for x, _ in _coconut_where_steps_0], _coconut_where_steps_0[-1][1] if _coconut_where_steps_0 else g)  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #334 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def uniformList(n: int, tp: TypeForm[_coconut_typevar_A_5], g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_5], T.Any]):  #340 (line in Coconut source)
    """
    uniformList :: (Uniform a, RandomGen g) => Int -> g -> ([a], g)
    -- n values of type tp
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniform, tp), g)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformList)  #340 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def uniformListR(n: int, bounds: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6]), g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], T.Any]):  #348 (line in Coconut source)
    """
    uniformListR :: (UniformRange a, RandomGen g) => Int -> (a, a) -> g -> ([a], g)
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniformR, bounds), g)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListR)  #348 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #355 (line in Coconut source)

def uniformShuffleList(xs: _coconut.typing.Iterable[_coconut_typevar_A_7], g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_7], T.Any]):  #355 (line in Coconut source)
    """
    uniformShuffleList :: RandomGen g => [a] -> g -> ([a], g)
    -- sorts xs by a random 128-bit number for each (so its order isn't the
    --  one that Haskell gives for the same generator)
    """  #360 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #362 (line in Coconut source)
    _coconut_where_keys_0, _coconut_where_g2_1 = _repeat(len(_coconut_where_items_0), _coconut_partial(_gen_words, 2, 0), g)  #363 (line in Coconut source)


    return ([x for _, x in sorted(zip(_coconut_where_keys_0, _coconut_where_items_0), key=_coconut.operator.itemgetter((0)))], _coconut_where_g2_1)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleList)  #355 (line in Coconut source)


def uniformByteString(n: int, g: T.Any) -> (_coconut.typing.Tuple[bytes, T.Any]):  #366 (line in Coconut source)
    """
    uniformByteString :: RandomGen g => Int -> g -> (ByteString, g)
    -- n random bytes
    """  #370 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_g2_2 = _repeat((n + 7) // 8, genWord64, g)  #372 (line in Coconut source)


    return (b"".join((w.to_bytes(8, "little") for w in _coconut_where_found_0))[:n], _coconut_where_g2_2)  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformByteString)  #366 (line in Coconut source)


uniformShortByteString = genByteString = genShortByteString = uniformByteString  #375 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    def isInRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), x: T.Any) -> bool:  #378 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #378 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #378 (line in Coconut source)
            if _coconut.isinstance(bounds, _coconut.tuple) and _coconut.len(bounds) == 2:  #378 (line in Coconut source)
                pass  #378 (line in Coconut source)
            else:  #378 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(bounds, bounds if not _coconut.isinstance(bounds, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #378 (line in Coconut source)
        _coconut_case_item_10 = bounds  #384 (line in Coconut source)
        if _coconut.bool():  #384 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #384 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #384 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #384 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, tuple)  #384 (line in Coconut source)
            los = _coconut_case_item_11  #384 (line in Coconut source)
            his = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #384 (line in Coconut source)
            xs = x  #385 (line in Coconut source)
            if type(los) is tuple:  #384 (line in Coconut source)
                return all(  #384 (line in Coconut source)
                    (isInRange((lo, hi), x) for lo, hi, x in zip(los, his, xs)))  #385 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #387 (line in Coconut source)
            _coconut_case_lo_7 = _coconut_sentinel  #387 (line in Coconut source)
            _coconut_case_hi_6 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
            return _coconut_case_lo_7 <= x <= _coconut_case_hi_6 or _coconut_case_hi_6 <= x <= _coconut_case_lo_7  #387 (line in Coconut source)


# Seeds:


        raise _coconut.NotImplementedError  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    @_coconut_match_params('1 bounds, x', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "x": 'T.Any', "return": 'bool'})  #378 (line in Coconut source)
    def isInRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #378 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #378 (line in Coconut source)
        if not _coconut_match_check_9:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #384 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2) and ((isinstance)(_coconut_match_temp_36[0], tuple)):  #384 (line in Coconut source)
                    _coconut_match_set_name_los = _coconut_match_temp_36[0]  #384 (line in Coconut source)
                    _coconut_match_set_name_his = _coconut_match_temp_36[1]  #384 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_37  #384 (line in Coconut source)
                    if not _coconut_match_kwargs:  #384 (line in Coconut source)
                        _coconut_match_check_9 = True  #384 (line in Coconut source)
            if _coconut_match_check_9:  #384 (line in Coconut source)
                los = _coconut_match_set_name_los  #384 (line in Coconut source)
                his = _coconut_match_set_name_his  #384 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #384 (line in Coconut source)
                if type(los) is tuple:  #384 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #384 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def isInRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #384 (line in Coconut source)

                    return all(  #384 (line in Coconut source)
                        (isInRange((lo, hi), x) for lo, hi, x in zip(los, his, xs)))  #385 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    _coconut_match_check_9 = False  #384 (line in Coconut source)

        if not _coconut_match_check_9:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #387 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_38[0]  #387 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_38[1]  #387 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_9 = True  #387 (line in Coconut source)
            if _coconut_match_check_9:  #387 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #387 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #387 (line in Coconut source)
                x = _coconut_match_set_name_x  #387 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #387 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def isInRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)

                return lo <= x <= hi or hi <= x <= lo  #387 (line in Coconut source)






        if _coconut_match_check_9 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInRange:', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




class SeedGen(T.Protocol):  #393 (line in Coconut source)
    """
    class SeedGen g where
        fromSeed :: Seed g -> g
        toSeed :: g -> Seed g
    """  #398 (line in Coconut source)
    def __toSeed__(self) -> bytes:  #399 (line in Coconut source)
        ...  #399 (line in Coconut source)


    @staticmethod  #401 (line in Coconut source)
    def __fromSeed__(raw: bytes, /) -> T.Any:  #402 (line in Coconut source)
        ...  #402 (line in Coconut source)


    @staticmethod  #404 (line in Coconut source)
    def __seedSize__() -> int:  #405 (line in Coconut source)
        ...  #405 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #405 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #405 (line in Coconut source)

class Seed(_coconut.typing.NamedTuple("Seed", [("unSeed", 'bytes')])):  #408 (line in Coconut source)
    """
    data Seed g
    -- a generator's state as bytes, to save it and load it again
    """  #412 (line in Coconut source)


    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('unSeed',)  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        unSeed: bytes  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeed,) = _coconut.data_field_getters(1)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeed',))  #408 (line in Coconut source)

unSeed = ((lambda _coconut_obj: _coconut_obj.unSeed) if TYPE_CHECKING else _coconut.operator.attrgetter("unSeed"))  #415 (line in Coconut source)
unSeedToByteString = unSeed  #416 (line in Coconut source)


def toSeed(g: T.Any) -> Seed:  #419 (line in Coconut source)
    """
    toSeed :: SeedGen g => g -> Seed g
    """  #422 (line in Coconut source)
    return Seed(method(g, "__toSeed__")())  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def fromSeed(seed: Seed, tp: T.Any=StdGen) -> T.Any:  #426 (line in Coconut source)
    """
    fromSeed :: SeedGen g => Seed g -> g
    -- a generator of type tp
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__fromSeed__"))(seed.unSeed)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #426 (line in Coconut source)


def toSeed64(g: T.Any) -> T.List[int]:  #434 (line in Coconut source)
    """
    toSeed64 :: SeedGen g => g -> NonEmpty Word64
    """  #437 (line in Coconut source)
    _coconut_where_raw_0 = toSeed(g).unSeed  #439 (line in Coconut source)


    return [int.from_bytes(_coconut_where_raw_0[i:i + 8], "little") for i in range(0, len(_coconut_where_raw_0), 8)]  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed64)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def fromSeed64(words: _coconut.typing.Iterable[int], tp: T.Any=StdGen) -> T.Any:  #442 (line in Coconut source)
    """
    fromSeed64 :: SeedGen g => NonEmpty Word64 -> g
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(fromSeed)(Seed(b"".join((w.to_bytes(8, "little") for w in words))[:seedSize(tp)]), tp)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed64)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def seedSize(tp: T.Any=StdGen) -> int:  #449 (line in Coconut source)
    """
    seedSize :: SeedGen g => Int
    -- how many bytes a Seed of a tp has
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__seedSize__"))()  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seedSize)  #449 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def mkSeed(raw: bytes, tp: T.Any=StdGen) -> T.Any:  #457 (line in Coconut source)
    """
    mkSeed :: (SeedGen g, MonadFail m) => ByteArray -> m (Seed g)
    -- pure(seed), or fail(message) if raw has the wrong length for a tp
    """  #461 (line in Coconut source)
    if len(raw) == seedSize(tp):  #462 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Seed(raw))  #462 (line in Coconut source)
    return _coconut_tail_call_of(fail)(  #462 (line in Coconut source)
        f"Unexpected number of bytes: {len(raw)}. Exactly {seedSize(tp)} bytes is required by the {tp.__name__}")  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSeed)  #457 (line in Coconut source)


mkSeedFromByteString = mkSeed  #467 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #470 (line in Coconut source)

def withSeed(seed: Seed, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_8, T.Any])], tp: T.Any=StdGen) -> (_coconut.typing.Tuple[_coconut_typevar_A_8, Seed]):  #470 (line in Coconut source)
    """
    withSeed :: SeedGen g => Seed g -> (g -> (a, g)) -> (a, Seed g)
    """  #473 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_g_1 = func(fromSeed(seed, tp))  #475 (line in Coconut source)


    return (_coconut_where_x_0, toSeed(_coconut_where_g_1))  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeed)  #470 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def withSeedFile(path: str, action: _coconut.typing.Callable[[Seed], IO[(_coconut.typing.Tuple[_coconut_typevar_A_9, Seed])]], tp: T.Any=StdGen) -> IO[_coconut_typevar_A_9]:  #478 (line in Coconut source)
    """
    withSeedFile :: SeedGen g => FilePath -> (Seed g -> IO (a, Seed g)) -> IO a
    -- reads the seed in a file, and writes back the one that action gives
    """  #482 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #483 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
        _coconut_match_check_10 = False  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #483 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #483 (line in Coconut source)
            x = _coconut_sentinel  #483 (line in Coconut source)
            seed = _coconut_sentinel  #483 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
        if _coconut_match_args_len == 1:  #483 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_args[0]  #483 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #483 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40[0]  #483 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_temp_40[1]  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_10 = True  #483 (line in Coconut source)
        if _coconut_match_check_10:  #483 (line in Coconut source)
            x = _coconut_match_set_name_x  #483 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #483 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #483 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((x, seed)) => IO(() => _write_bytes(path, seed.unSeed)) |> fmap$(const(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)
        if _coconut_match_check_10 is False:  #483 (line in Coconut source)
            raise _coconut_FunctionMatchError(') `bind` (def ((x, seed)) => IO(() => _write_bytes(path, seed.unSeed)) |> fmap$(const(x)))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
        return (fmap)(const(x), IO(lambda: _write_bytes(path, seed.unSeed)))  #485 (line in Coconut source)

    return _coconut_tail_call_of((bind))((bind)(IO(lambda: _read_bytes(path)),  #483 (line in Coconut source)
        (lambda raw: (bind)(((asTypeOf)(mkSeed(raw, tp), IO(_coconut_partial(ident, ())))), action))), (_coconut_lambda_7))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedFile)  #478 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #488 (line in Coconut source)
    with open(path, "rb") as f:  #489 (line in Coconut source)
        return f.read()  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #488 (line in Coconut source)


def _write_bytes(path: str, raw: bytes) -> None:  #493 (line in Coconut source)
    with open(path, "wb") as f:  #494 (line in Coconut source)
        f.write(raw)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #493 (line in Coconut source)


__all__ = [  #498 (line in Coconut source)
    "StdGen",  #499 (line in Coconut source)
    "mkStdGen",  #500 (line in Coconut source)
    "genWord64",  #501 (line in Coconut source)
    "genWord32",  #502 (line in Coconut source)
    "genWord64R",  #503 (line in Coconut source)
    "split",  #504 (line in Coconut source)
    "randomR",  #505 (line in Coconut source)
    "random",  #506 (line in Coconut source)
    "randomRs",  #507 (line in Coconut source)
    "randoms",  #508 (line in Coconut source)
    "uniform",  #509 (line in Coconut source)
    "uniformR",  #510 (line in Coconut source)
    "initStdGen",  #511 (line in Coconut source)
    "getStdGen",  #512 (line in Coconut source)
    "setStdGen",  #513 (line in Coconut source)
    "newStdGen",  #514 (line in Coconut source)
    "getStdRandom",  #515 (line in Coconut source)
    "randomIO",  #516 (line in Coconut source)
    "randomRIO",  #517 (line in Coconut source)
    "RandomGen",  #518 (line in Coconut source)
    "SplitGen",  #519 (line in Coconut source)
    "splitGen",  #520 (line in Coconut source)
    "mkStdGen64",  #521 (line in Coconut source)
    "genWord8",  #522 (line in Coconut source)
    "genWord16",  #523 (line in Coconut source)
    "genWord32R",  #524 (line in Coconut source)
    "uniforms",  #525 (line in Coconut source)
    "uniformRs",  #526 (line in Coconut source)
    "uniformList",  #527 (line in Coconut source)
    "uniformListR",  #528 (line in Coconut source)
    "uniformShuffleList",  #529 (line in Coconut source)
    "uniformByteString",  #530 (line in Coconut source)
    "uniformShortByteString",  #531 (line in Coconut source)
    "genByteString",  #532 (line in Coconut source)
    "genShortByteString",  #533 (line in Coconut source)
    "isInRange",  #534 (line in Coconut source)
    "SeedGen",  #535 (line in Coconut source)
    "Seed",  #536 (line in Coconut source)
    "toSeed",  #537 (line in Coconut source)
    "fromSeed",  #538 (line in Coconut source)
    "toSeed64",  #539 (line in Coconut source)
    "fromSeed64",  #540 (line in Coconut source)
    "seedSize",  #541 (line in Coconut source)
    "mkSeed",  #542 (line in Coconut source)
    "unSeed",  #543 (line in Coconut source)
    "mkSeedFromByteString",  #544 (line in Coconut source)
    "unSeedToByteString",  #545 (line in Coconut source)
    "withSeed",  #546 (line in Coconut source)
    "withSeedFile"]  #547 (line in Coconut source)
