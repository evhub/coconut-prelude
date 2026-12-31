#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x664c0c5d

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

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
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.classes import fail  #40 (line in Coconut source)
from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.base.classes import asTypeOf  #40 (line in Coconut source)
from prelude.base.io import IO  #41 (line in Coconut source)
from prelude.Data.IORef import IORef  #42 (line in Coconut source)
from prelude.Data.IORef import readIORef  #42 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #42 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #42 (line in Coconut source)
from prelude.Data.Tuple import swap  #43 (line in Coconut source)


# SplitMix64:

_MASK64 = 2**64 - 1  #48 (line in Coconut source)
_GOLDEN_GAMMA = 0x9E3779B97F4A7C15  #49 (line in Coconut source)


def _shift_xor_multiply(n: int, k: int, z: int) -> int:  #52 (line in Coconut source)
    return ((z ^ (z >> n)) * k) & _MASK64  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_xor_multiply)  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _mix64(z: int) -> int:  #55 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 33))))(  #59 (line in Coconut source)
        (_shift_xor_multiply)(33, 0xC4CEB9FE1A85EC53,  #58 (line in Coconut source)
        (_shift_xor_multiply)(33, 0xFF51AFD7ED558CCD, z)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _mix64_variant13(z: int) -> int:  #63 (line in Coconut source)
    return _coconut_tail_call_of(((lambda y: y ^ (y >> 31))))(  #67 (line in Coconut source)
        (_shift_xor_multiply)(27, 0x94D049BB133111EB,  #66 (line in Coconut source)
        (_shift_xor_multiply)(30, 0xBF58476D1CE4E5B9, z)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix64_variant13)  #63 (line in Coconut source)


def _mix_gamma(z: int) -> int:  #71 (line in Coconut source)
    # an odd gamma with enough bit transitions
    _coconut_where_g_0 = _mix64_variant13(z) | 1  #74 (line in Coconut source)


    return (_coconut_where_g_0 if bin(_coconut_where_g_0 ^ (_coconut_where_g_0 >> 1)).count("1") >= 24 else _coconut_where_g_0 ^ 0xAAAAAAAAAAAAAAAA)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix_gamma)  #71 (line in Coconut source)


class StdGen(_coconut.NamedTuple("StdGen", [("seed", 'int'), ("gamma", 'int')])):  #77 (line in Coconut source)
    """
    data StdGen  -- a SplitMix64 generator: StdGen(seed, gamma)
    """  #80 (line in Coconut source)

    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('seed', 'gamma')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        seed: int  #77 (line in Coconut source)
        gamma: int  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, gamma,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    def __genWord64__(self) -> (_coconut.typing.Tuple[int, StdGen]):  #82 (line in Coconut source)
        _coconut_where_seed2_0 = (self.seed + self.gamma) & _MASK64  #84 (line in Coconut source)

        return (_mix64(_coconut_where_seed2_0), StdGen(_coconut_where_seed2_0, self.gamma))  #83 (line in Coconut source)


    def __split__(self) -> (_coconut.typing.Tuple[StdGen, StdGen]):  #86 (line in Coconut source)
        _coconut_where_seed2_1 = (self.seed + self.gamma) & _MASK64  #88 (line in Coconut source)
        _coconut_where_seed3_0 = (_coconut_where_seed2_1 + self.gamma) & _MASK64  #89 (line in Coconut source)

        return (StdGen(_coconut_where_seed3_0, self.gamma), StdGen(_mix64(_coconut_where_seed2_1), _mix_gamma(_coconut_where_seed3_0)))  #87 (line in Coconut source)


    def __toSeed__(self) -> bytes:  #91 (line in Coconut source)
        return (self.seed.to_bytes(8, "little") + self.gamma.to_bytes(8, "little"))  #92 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __fromSeed__(raw: bytes) -> StdGen:  #96 (line in Coconut source)
        return StdGen(int.from_bytes(raw[:8], "little"), int.from_bytes(raw[8:], "little") | 1)  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __seedSize__() -> int:  #100 (line in Coconut source)
        return 16  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'gamma'))  #100 (line in Coconut source)

def mkStdGen(n: int) -> StdGen:  #103 (line in Coconut source)
    """
    mkStdGen :: Int -> StdGen
    """  #106 (line in Coconut source)
    return StdGen(_mix64(n & _MASK64), _mix_gamma((n + _GOLDEN_GAMMA) & _MASK64))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStdGen)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def genWord64(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #110 (line in Coconut source)
    """
    genWord64 :: RandomGen g => g -> (Word64, g)
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(g.__genWord64__)()  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def genWord32(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #117 (line in Coconut source)
    """
    genWord32 :: RandomGen g => g -> (Word32, g)
    -- the low 32 bits of genWord64
    """  #121 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #122 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #122 (line in Coconut source)
            w = _coconut_sentinel  #122 (line in Coconut source)
            g2 = _coconut_sentinel  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #122 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_0[0]  #122 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_match_temp_0[1]  #122 (line in Coconut source)
        if _coconut_match_kwargs:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
        w = _coconut_match_set_name_w  #122 (line in Coconut source)
        g2 = _coconut_match_set_name_g2  #122 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #122 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((w, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
        return (w & 0xFFFFFFFF, g2)  #122 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(genWord64(g))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord32)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def split(g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #125 (line in Coconut source)
    """
    split :: RandomGen g => g -> (g, g)
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(g.__split__)()  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def genWord64R(m: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #132 (line in Coconut source)
    """
    genWord64R :: RandomGen g => Word64 -> g -> (Word64, g)
    -- uniform in [0, m], by bitmask with rejection
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_bitmask_with_rejection)(m, g)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord64R)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _bitmask_with_rejection(r: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #140 (line in Coconut source)
    """A uniform integer in [0, r], from as many 64-bit words as r needs."""  #141 (line in Coconut source)
    while True:  #140 (line in Coconut source)
        words = max(1, (r.bit_length() + 63) // 64)  #142 (line in Coconut source)
        mask = (1 << max(1, r.bit_length())) - 1  #143 (line in Coconut source)
        x, g2 = _gen_words(words, 0, g)  #144 (line in Coconut source)
        if x & mask <= r:  #145 (line in Coconut source)
            return (x & mask, g2)  #145 (line in Coconut source)
        try:  #145 (line in Coconut source)
            _coconut_tre_check_0 = _bitmask_with_rejection is _coconut_recursive_func_0  #145 (line in Coconut source)
        except _coconut.NameError:  #145 (line in Coconut source)
            _coconut_tre_check_0 = False  #145 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #145 (line in Coconut source)
            (r, g,) = (r, g2,)  #145 (line in Coconut source)
            continue  #145 (line in Coconut source)
        else:  #145 (line in Coconut source)
            return _coconut_tail_call_of(_bitmask_with_rejection)(r, g2)  #145 (line in Coconut source)
        return None  #140 (line in Coconut source)


_coconut_recursive_func_0 = _bitmask_with_rejection  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmask_with_rejection)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _gen_words(n: int, acc: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #148 (line in Coconut source)
    while True:  #148 (line in Coconut source)
        if n == 0:  #149 (line in Coconut source)
            return (acc, g)  #150 (line in Coconut source)
        w, g2 = genWord64(g)  #151 (line in Coconut source)
        try:  #152 (line in Coconut source)
            _coconut_tre_check_0 = _gen_words is _coconut_recursive_func_1  #152 (line in Coconut source)
        except _coconut.NameError:  #152 (line in Coconut source)
            _coconut_tre_check_0 = False  #152 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #152 (line in Coconut source)
            (n, acc, g,) = (n - 1, (acc << 64) | w, g2,)  #152 (line in Coconut source)
            continue  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            return _coconut_tail_call_of(_gen_words)(n - 1, (acc << 64) | w, g2)  #152 (line in Coconut source)
        return None  #148 (line in Coconut source)





_coconut_recursive_func_1 = _gen_words  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_words)  #148 (line in Coconut source)


# Random:
if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def randomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #158 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #158 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #165 (line in Coconut source)
        _coconut_case_item_0 = bounds  #165 (line in Coconut source)
        if _coconut.bool():  #165 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #165 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #165 (line in Coconut source)
            _coconut_case_lo_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
            _coconut_case_hi_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
            _coconut_case_g_0 = g  #167 (line in Coconut source)
            if (defines)(type(_coconut_case_lo_0), "__randomR__"):  #167 (line in Coconut source)
                return method(type(_coconut_case_lo_0), "__randomR__")((_coconut_case_lo_0, _coconut_case_hi_0), _coconut_case_g_0)  #168 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #169 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_lo_1 = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_case_item_1 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, bool)  #169 (line in Coconut source)
            _coconut_case_hi_1 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #170 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #170 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #170 (line in Coconut source)
                    n = _coconut_sentinel  #170 (line in Coconut source)
                    g2 = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #170 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #170 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #170 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1[0]  #170 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #170 (line in Coconut source)
                if _coconut_match_kwargs:  #170 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                n = _coconut_match_set_name_n  #170 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #170 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #170 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)
                return (bool(n), g2)  #170 (line in Coconut source)

            return (_coconut_lambda_1)(_random_int_r(int(_coconut_case_lo_1), int(_coconut_case_hi_1), g))  #170 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #171 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #171 (line in Coconut source)
            _coconut_case_lo_2 = _coconut_sentinel  #171 (line in Coconut source)
            _coconut_case_item_2 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #171 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #171 (line in Coconut source)
            _coconut_case_hi_2 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #171 (line in Coconut source)
            return _random_int_r(_coconut_case_lo_2, _coconut_case_hi_2, g)  #171 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #172 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #172 (line in Coconut source)
            _coconut_case_lo_3 = _coconut_sentinel  #172 (line in Coconut source)
            _coconut_case_item_3 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, float)  #172 (line in Coconut source)
            _coconut_case_hi_3 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            return _random_float_r(_coconut_case_lo_3, float(_coconut_case_hi_3), g)  #172 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #173 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2 and _coconut.bool():  #173 (line in Coconut source)
            _coconut_case_lo_4 = _coconut_sentinel  #173 (line in Coconut source)
            _coconut_case_item_4 = bounds[0]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, str)  #173 (line in Coconut source)
            _coconut_case_hi_4 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #174 (line in Coconut source)
                    c = _coconut_sentinel  #174 (line in Coconut source)
                    g2 = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #174 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #174 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #174 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2[0]  #174 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_2[1]  #174 (line in Coconut source)
                if _coconut_match_kwargs:  #174 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                c = _coconut_match_set_name_c  #174 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #174 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #174 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
                return (chr(c), g2)  #174 (line in Coconut source)

            return (_coconut_lambda_2)(_random_int_r(ord(_coconut_case_lo_4), ord(_coconut_case_hi_4), g))  #174 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #175 (line in Coconut source)
        _coconut_case_item_5 = bounds  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_lo_5 = _coconut_sentinel  #175 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #175 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #175 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            _coconut_case_hi_5 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #176 (line in Coconut source)
                    e = _coconut_sentinel  #176 (line in Coconut source)
                    g2 = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_3[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                e = _coconut_match_set_name_e  #176 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return (toEnum(e, type(_coconut_case_lo_5)), g2)  #177 (line in Coconut source)

            return (_coconut_lambda_3)(_random_int_r(fromEnum(_coconut_case_lo_5), fromEnum(_coconut_case_hi_5), g))  #176 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #179 (line in Coconut source)
        _coconut_case_item_7 = bounds  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            los = _coconut_sentinel  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #179 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #179 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, tuple)  #179 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, tuple)  #179 (line in Coconut source)
            his = _coconut_case_item_9  #179 (line in Coconut source)
            _coconut_case_g_1 = g  #179 (line in Coconut source)
            if len(los) == len(his):  #179 (line in Coconut source)
                return _random_each(randomR, zip(los, his), _coconut_case_g_1)  #180 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #181 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #181 (line in Coconut source)
            _coconut_case_lo_6 = _coconut_sentinel  #181 (line in Coconut source)
            raise TypeError(f"no Random instance for {type(_coconut_case_lo_6).__name__}")  #182 (line in Coconut source)


        raise _coconut.NotImplementedError  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('1 bounds, g', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "g": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #158 (line in Coconut source)
    def randomR(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """
    randomR :: (Random a, RandomGen g) => (a, a) -> g -> (a, g)
    -- a value in the inclusive range, and the next generator; the bounds
    --  can come in either order
    """  #158 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #165 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #165 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_4[0]  #165 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_4[1]  #165 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_5  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #165 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #165 (line in Coconut source)
                g = _coconut_match_set_name_g  #165 (line in Coconut source)
                if (defines)(type(lo), "__randomR__"):  #167 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #165 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, hi), g if type(lo) `defines` "__randomR__")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)

                    return _coconut_tail_call_of(method(type(lo), "__randomR__"))((lo, hi), g)  #168 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_0 = False  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], bool)):  #169 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_6[0]  #169 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_6[1]  #169 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_7  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #169 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #169 (line in Coconut source)
                g = _coconut_match_set_name_g  #169 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #169 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` bool, hi), g)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #170 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
                    if TYPE_CHECKING:  #170 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #170 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #170 (line in Coconut source)
                        n = _coconut_sentinel  #170 (line in Coconut source)
                        g2 = _coconut_sentinel  #170 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #170 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #170 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #170 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #170 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_1[1]  #170 (line in Coconut source)
                    if _coconut_match_kwargs:  #170 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, g2))', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
                    n = _coconut_match_set_name_n  #170 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #170 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #170 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)
                    return (bool(n), g2)  #170 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_1))(_random_int_r(int(lo), int(hi), g))  #170 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2) and ((isinstance)(_coconut_match_temp_8[0], int)):  #171 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_8[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_8[1]  #171 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_9  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #171 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #171 (line in Coconut source)
                g = _coconut_match_set_name_g  #171 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #171 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` int, hi), g)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)

                return _coconut_tail_call_of(_random_int_r)(lo, hi, g)  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((isinstance)(_coconut_match_temp_10[0], float)):  #172 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_10[0]  #172 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_10[1]  #172 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_11  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #172 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #172 (line in Coconut source)
                g = _coconut_match_set_name_g  #172 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #172 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` float, hi), g)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                return _coconut_tail_call_of(_random_float_r)(lo, float(hi), g)  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #173 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((isinstance)(_coconut_match_temp_12[0], str)):  #173 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_12[0]  #173 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_12[1]  #173 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_13  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #173 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #173 (line in Coconut source)
                g = _coconut_match_set_name_g  #173 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #173 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` str, hi), g)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
                    if TYPE_CHECKING:  #174 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_sentinel  #174 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #174 (line in Coconut source)
                        c = _coconut_sentinel  #174 (line in Coconut source)
                        g2 = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #174 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #174 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_2[0]  #174 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_2[1]  #174 (line in Coconut source)
                    if _coconut_match_kwargs:  #174 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((c, g2))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                    c = _coconut_match_set_name_c  #174 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #174 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
                    return (chr(c), g2)  #174 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_2))(_random_int_r(ord(lo), ord(hi), g))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #175 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and ((_is_enum)(_coconut_match_temp_14[0])):  #175 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_14[0]  #175 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_14[1]  #175 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_15  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #175 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #175 (line in Coconut source)
                g = _coconut_match_set_name_g  #175 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `_is_enum`, hi), g)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                    if TYPE_CHECKING:  #176 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #176 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_sentinel  #176 (line in Coconut source)
                        e = _coconut_sentinel  #176 (line in Coconut source)
                        g2 = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #176 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_3[1]  #176 (line in Coconut source)
                    if _coconut_match_kwargs:  #176 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((e, g2))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                    e = _coconut_match_set_name_e  #176 (line in Coconut source)
                    g2 = _coconut_match_set_name_g2  #176 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #176 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                    return (toEnum(e, type(lo)), g2)  #177 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_lambda_3))(_random_int_r(fromEnum(lo), fromEnum(hi), g))  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #179 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2) and ((isinstance)(_coconut_match_temp_16[0], tuple)):  #179 (line in Coconut source)
                    _coconut_match_set_name_los = _coconut_match_temp_16[0]  #179 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_17  #179 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16[1], tuple):  #179 (line in Coconut source)
                        _coconut_match_set_name_his = _coconut_match_temp_16[1]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                los = _coconut_match_set_name_los  #179 (line in Coconut source)
                his = _coconut_match_set_name_his  #179 (line in Coconut source)
                g = _coconut_match_set_name_g  #179 (line in Coconut source)
                if len(los) == len(his):  #179 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #179 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((los `isinstance` tuple, his `isinstance` tuple), g if len(los) == len(his))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

                    return _coconut_tail_call_of(_random_each)(randomR, zip(los, his), g)  #180 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_0 = False  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2:  #181 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #181 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #181 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_18[0]  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #181 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #181 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)

                raise TypeError(f"no Random instance for {type(lo).__name__}")  #182 (line in Coconut source)



        if _coconut_match_check_0 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def randomR', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




@_coconut_tco  #185 (line in Coconut source)
def _random_int_r(lo: int, hi: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #185 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #186 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #186 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_sentinel  #186 (line in Coconut source)
            x = _coconut_sentinel  #186 (line in Coconut source)
            g2 = _coconut_sentinel  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_args[0]  #186 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #186 (line in Coconut source)
        _coconut_match_set_name_g2 = _coconut_match_temp_19[1]  #186 (line in Coconut source)
        if _coconut_match_kwargs:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)
        x = _coconut_match_set_name_x  #186 (line in Coconut source)
        g2 = _coconut_match_set_name_g2  #186 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #186 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)
        return (min(lo, hi) + x, g2)  #186 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_4))(_bitmask_with_rejection(abs(hi - lo), g))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_int_r)  #185 (line in Coconut source)


def _random_float_r(lo: float, hi: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #189 (line in Coconut source)
    if lo == hi:  #190 (line in Coconut source)
        return (lo, g)  #191 (line in Coconut source)
    w, g2 = genWord64(g)  #192 (line in Coconut source)
    x = w / _MASK64  #193 (line in Coconut source)
    return (x * lo + (1 - x) * hi, g2)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_float_r)  #189 (line in Coconut source)


def _random_each(  #197 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #198 (line in Coconut source)
    args: _coconut.typing.Iterable[T.Any],  #199 (line in Coconut source)
    g: T.Any) -> (  #200 (line in Coconut source)
    _coconut.typing.Tuple[tuple, T.Any]):  #201 (line in Coconut source)
    # a tuple of step(arg, g) for each arg, threading g through
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            acc = arg = _coconut.typing.cast(_coconut.typing.Any, None)  #204 (line in Coconut source)
        else:  #203 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #203 (line in Coconut source)
            except _coconut.NameError: pass  #203 (line in Coconut source)
            try: arg = _coconut_lambda_locals_0['arg'] if 'arg' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #203 (line in Coconut source)
            except _coconut.NameError: pass  #203 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_sentinel  #203 (line in Coconut source)
                x = _coconut_sentinel  #203 (line in Coconut source)
                g2 = _coconut_sentinel  #203 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #203 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #203 (line in Coconut source)
            _coconut_match_set_name_g2 = _coconut_match_temp_20[1]  #203 (line in Coconut source)
            if _coconut_match_kwargs:  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g2))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
            x = _coconut_match_set_name_x  #203 (line in Coconut source)
            g2 = _coconut_match_set_name_g2  #203 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #203 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
            return (acc[0] + (x,), g2)  #204 (line in Coconut source)

        return _coconut_lambda_5  #203 (line in Coconut source)
    return reduce(  #203 (line in Coconut source)
        lambda acc, arg: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: acc, lambda: arg, )))))(step(arg, acc[1])),  #204 (line in Coconut source)
        args,  #205 (line in Coconut source)
        ((), g))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_each)  #197 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #210 (line in Coconut source)
    return type_parts(tp)[0]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #210 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def random(tp: TypeForm[_coconut_typevar_A_0], g: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]):  #213 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #213 (line in Coconut source)

        _coconut_case_g_2 = g  #220 (line in Coconut source)
        if unalias(tp) is not tp:  #220 (line in Coconut source)
            return random(unalias(tp), _coconut_case_g_2)  #220 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_case_g_3 = g  #221 (line in Coconut source)
        if (defines)(_origin(_coconut_case_tp_0), "__random__"):  #223 (line in Coconut source)
            return method(_origin(_coconut_case_tp_0), "__random__")(_coconut_case_g_3)  #224 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  # type: ignore  #225 (line in Coconut source)
        _coconut_case_g_4 = g  # type: ignore  #225 (line in Coconut source)
        if _origin(_coconut_case_tp_1) is tuple:  # type: ignore  #225 (line in Coconut source)
            return _random_each(random, T.get_args(_coconut_case_tp_1), _coconut_case_g_4)  # type: ignore  #225 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #226 (line in Coconut source)
        _coconut_case_g_5 = g  #226 (line in Coconut source)
        if _origin(_coconut_case_tp_2) is bool:  #226 (line in Coconut source)
            return randomR((False, True), _coconut_case_g_5)  #226 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #227 (line in Coconut source)
        _coconut_case_g_6 = g  #227 (line in Coconut source)
        if _origin(_coconut_case_tp_3) is int:  #227 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #227 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
                if TYPE_CHECKING:  #227 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #227 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_sentinel  #227 (line in Coconut source)
                    w = _coconut_sentinel  #227 (line in Coconut source)
                    g2 = _coconut_sentinel  #227 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #227 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #227 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #227 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_21[0]  #227 (line in Coconut source)
                _coconut_match_set_name_g2 = _coconut_match_temp_21[1]  #227 (line in Coconut source)
                if _coconut_match_kwargs:  #227 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                w = _coconut_match_set_name_w  #227 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #227 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #227 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((w, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
                return (w - 2**64 if w >= 2**63 else w, g2)  #228 (line in Coconut source)

            return (_coconut_lambda_6)(genWord64(_coconut_case_g_6))  #227 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #230 (line in Coconut source)
        _coconut_case_g_7 = g  #230 (line in Coconut source)
        if _origin(_coconut_case_tp_4) is float:  #230 (line in Coconut source)
            return randomR((0.0, 1.0), _coconut_case_g_7)  #230 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #231 (line in Coconut source)
        _coconut_case_g_8 = g  #231 (line in Coconut source)
        if _origin(_coconut_case_tp_5) is str or _is_bounded_enum(_origin(_coconut_case_tp_5)):  #231 (line in Coconut source)
            return randomR(  #231 (line in Coconut source)
                (minBound(_origin(_coconut_case_tp_5)), maxBound(_origin(_coconut_case_tp_5))), _coconut_case_g_8)  #232 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #234 (line in Coconut source)
        raise TypeError(f"no Random instance for {_origin(_coconut_case_tp_6)!r}")  #235 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 tp, g', {"g": 'T.Any'})  #213 (line in Coconut source)
    def random(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """
    random :: (Random a, RandomGen g) => g -> (a, g)
    -- random(T, g): a value of type T (ints span Haskell's Int, floats are
    --  in [0, 1], and Bounded Enum types span their bounds)
    """  #213 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #213 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #213 (line in Coconut source)
        while True:  #213 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
            if not _coconut_match_check_1:  #220 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #220 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #220 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_22  #220 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
                if _coconut_match_check_1:  #220 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #220 (line in Coconut source)
                    g = _coconut_match_set_name_g  #220 (line in Coconut source)
                    if unalias(tp) is not tp:  #220 (line in Coconut source)

                        try:  #220 (line in Coconut source)
                            _coconut_tre_check_0 = random is _coconut_recursive_func_2  #220 (line in Coconut source)
                        except _coconut.NameError:  #220 (line in Coconut source)
                            _coconut_tre_check_0 = False  #220 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #220 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), g)  #220 (line in Coconut source)
                            continue  #220 (line in Coconut source)
                        else:  #220 (line in Coconut source)
                            return _coconut_tail_call_of(random)(unalias(tp), g)  #220 (line in Coconut source)

                    else:  #220 (line in Coconut source)
                        _coconut_match_check_1 = False  #220 (line in Coconut source)

            if not _coconut_match_check_1:  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #221 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #221 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_24  #221 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_25  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_1 = True  #221 (line in Coconut source)
                if _coconut_match_check_1:  #221 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #221 (line in Coconut source)
                    g = _coconut_match_set_name_g  #221 (line in Coconut source)
                    if (defines)(_origin(tp), "__random__"):  #223 (line in Coconut source)

                        return _coconut_tail_call_of(method(_origin(tp), "__random__"))(g)  #224 (line in Coconut source)
                    else:  #223 (line in Coconut source)
                        _coconut_match_check_1 = False  #221 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  # type: ignore  #225 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #225 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  # type: ignore  #225 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  # type: ignore  #225 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_27  # type: ignore  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #225 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #225 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #225 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  # type: ignore  #225 (line in Coconut source)
                    g = _coconut_match_set_name_g  # type: ignore  #225 (line in Coconut source)
                    if _origin(tp) is tuple:  # type: ignore  #225 (line in Coconut source)

                        return _coconut_tail_call_of(_random_each)(random, T.get_args(tp), g)  # type: ignore  #225 (line in Coconut source)
                    else:  # type: ignore  #225 (line in Coconut source)
                        _coconut_match_check_1 = False  # type: ignore  #225 (line in Coconut source)

            if not _coconut_match_check_1:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #226 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #226 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_28  #226 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_29  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_1 = True  #226 (line in Coconut source)
                if _coconut_match_check_1:  #226 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #226 (line in Coconut source)
                    g = _coconut_match_set_name_g  #226 (line in Coconut source)
                    if _origin(tp) is bool:  #226 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)((False, True), g)  #226 (line in Coconut source)
                    else:  #226 (line in Coconut source)
                        _coconut_match_check_1 = False  #226 (line in Coconut source)

            if not _coconut_match_check_1:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #227 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #227 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_30  #227 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_31  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
                if _coconut_match_check_1:  #227 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #227 (line in Coconut source)
                    g = _coconut_match_set_name_g  #227 (line in Coconut source)
                    if _origin(tp) is int:  #227 (line in Coconut source)

                        @_coconut_match_params('1 _coconut_match_arg_0')  #227 (line in Coconut source)
                        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
                            if TYPE_CHECKING:  #227 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_sentinel  #227 (line in Coconut source)
                                _coconut_match_set_name_g2 = _coconut_sentinel  #227 (line in Coconut source)
                                w = _coconut_sentinel  #227 (line in Coconut source)
                                g2 = _coconut_sentinel  #227 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #227 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_args[0]  #227 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #227 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_21[0]  #227 (line in Coconut source)
                            _coconut_match_set_name_g2 = _coconut_match_temp_21[1]  #227 (line in Coconut source)
                            if _coconut_match_kwargs:  #227 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((w, g2))', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
                            w = _coconut_match_set_name_w  #227 (line in Coconut source)
                            g2 = _coconut_match_set_name_g2  #227 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #227 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((w, g2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
                            return (w - 2**64 if w >= 2**63 else w, g2)  #228 (line in Coconut source)

                        return _coconut_tail_call_of((_coconut_lambda_6))(genWord64(g))  #227 (line in Coconut source)
                    else:  #227 (line in Coconut source)
                        _coconut_match_check_1 = False  #227 (line in Coconut source)

            if not _coconut_match_check_1:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #230 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #230 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_32  #230 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_33  #230 (line in Coconut source)
                    if not _coconut_match_kwargs:  #230 (line in Coconut source)
                        _coconut_match_check_1 = True  #230 (line in Coconut source)
                if _coconut_match_check_1:  #230 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #230 (line in Coconut source)
                    g = _coconut_match_set_name_g  #230 (line in Coconut source)
                    if _origin(tp) is float:  #230 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)((0.0, 1.0), g)  #230 (line in Coconut source)
                    else:  #230 (line in Coconut source)
                        _coconut_match_check_1 = False  #230 (line in Coconut source)

            if not _coconut_match_check_1:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #231 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #231 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_34  #231 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_35  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
                if _coconut_match_check_1:  #231 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #231 (line in Coconut source)
                    g = _coconut_match_set_name_g  #231 (line in Coconut source)
                    if _origin(tp) is str or _is_bounded_enum(_origin(tp)):  #231 (line in Coconut source)

                        return _coconut_tail_call_of(randomR)(  #231 (line in Coconut source)
                            (minBound(_origin(tp)), maxBound(_origin(tp))), g)  #232 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_1 = False  #231 (line in Coconut source)

            if not _coconut_match_check_1:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
                if _coconut_match_check_1:  #234 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #234 (line in Coconut source)

                    raise TypeError(f"no Random instance for {_origin(tp)!r}")  #235 (line in Coconut source)



            if _coconut_match_check_1 is False:  #213 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def random[A]', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
            return None  #213 (line in Coconut source)

    _coconut_recursive_func_2 = random  #213 (line in Coconut source)



@_coconut_tco  #238 (line in Coconut source)
def randomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), g: T.Any) -> _coconut.typing.Iterable[T.Any]:  #238 (line in Coconut source)
    """
    randomRs :: (Random a, RandomGen g) => (a, a) -> g -> [a]
    -- an infinite iterator
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(randomR, bounds), g)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRs)  #238 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def randoms(tp: TypeForm[_coconut_typevar_A_1], g: T.Any) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #246 (line in Coconut source)
    """
    randoms :: (Random a, RandomGen g) => g -> [a]
    -- an infinite iterator
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(random, tp), g)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randoms)  #246 (line in Coconut source)


uniform = random  #254 (line in Coconut source)
uniformR = randomR  #255 (line in Coconut source)


# The global generator:


@_coconut_tco  #261 (line in Coconut source)
def _entropy() -> int:  #261 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(_os.urandom(8), "little")  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entropy)  #261 (line in Coconut source)


_theStdGen: IORef = IORef(mkStdGen(_entropy()))  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def initStdGen() -> IO[StdGen]:  #267 (line in Coconut source)
    """
    initStdGen :: IO StdGen
    -- a generator seeded from system entropy
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mkStdGen(_entropy()))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initStdGen)  #267 (line in Coconut source)


getStdGen: IO[StdGen] = readIORef(_theStdGen)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def setStdGen(g: StdGen) -> IO:  #278 (line in Coconut source)
    """
    setStdGen :: StdGen -> IO ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_theStdGen, g)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdGen)  #278 (line in Coconut source)


newStdGen: IO[StdGen] = atomicModifyIORef(_theStdGen, split)  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def getStdRandom(func: _coconut.typing.Callable[[StdGen], (_coconut.typing.Tuple[_coconut_typevar_A_2, StdGen])]) -> IO[_coconut_typevar_A_2]:  #288 (line in Coconut source)
    """
    getStdRandom :: (StdGen -> (a, StdGen)) -> IO a
    -- applies func to the global generator, keeps the new generator, and
    --  returns the value
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(_theStdGen, _coconut_base_compose(func, (swap, 0, False)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdRandom)  #288 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def randomIO(tp: TypeForm[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #297 (line in Coconut source)
    """
    randomIO :: Random a => IO a
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(random, tp))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomIO)  #297 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def randomRIO(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])) -> IO[_coconut_typevar_A_4]:  #304 (line in Coconut source)
    """
    randomRIO :: Random a => (a, a) -> IO a
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(getStdRandom)(_coconut_partial(randomR, bounds))  #308 (line in Coconut source)


# More from random 1.2 and 1.3:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomRIO)  #304 (line in Coconut source)


splitGen = split  #313 (line in Coconut source)
mkStdGen64 = mkStdGen  #314 (line in Coconut source)
uniforms = randoms  #315 (line in Coconut source)
uniformRs = randomRs  #316 (line in Coconut source)


class RandomGen(T.Protocol):  #319 (line in Coconut source)
    """
    class RandomGen g where genWord64 :: g -> (Word64, g)
    """  #322 (line in Coconut source)
    def __genWord64__(self) -> (_coconut.typing.Tuple[int, T.Any]):  #323 (line in Coconut source)
        ...  #323 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #323 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #323 (line in Coconut source)

class SplitGen(RandomGen, T.Protocol):  #326 (line in Coconut source)
    """
    class RandomGen g => SplitGen g where splitGen :: g -> (g, g)
    """  #329 (line in Coconut source)
    def __split__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #330 (line in Coconut source)
        ...  #330 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #330 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #330 (line in Coconut source)

def _low_bits(bits: int, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #333 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_g2_0 = genWord64(g)  #335 (line in Coconut source)


    return (_coconut_where_w_0 & ((1 << bits) - 1), _coconut_where_g2_0)  #334 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_bits)  #333 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def genWord8(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #338 (line in Coconut source)
    """
    genWord8 :: RandomGen g => g -> (Word8, g)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(8, g)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord8)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def genWord16(g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #345 (line in Coconut source)
    """
    genWord16 :: RandomGen g => g -> (Word16, g)
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_low_bits)(16, g)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWord16)  #345 (line in Coconut source)


genWord32R = genWord64R  #352 (line in Coconut source)


def _repeat(n: int, step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], g: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #355 (line in Coconut source)
    """The n values that step makes in turn, starting from g."""  #356 (line in Coconut source)
    _coconut_where_steps_0 = list(scan(lambda acc, _: step(acc[1]), range(n), (None, g)))[1:]  #358 (line in Coconut source)


    return ([x for x, _ in _coconut_where_steps_0], _coconut_where_steps_0[-1][1] if _coconut_where_steps_0 else g)  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #355 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def uniformList(n: int, tp: TypeForm[_coconut_typevar_A_5], g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_5], T.Any]):  #361 (line in Coconut source)
    """
    uniformList :: (Uniform a, RandomGen g) => Int -> g -> ([a], g)
    -- n values of type tp
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniform, tp), g)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformList)  #361 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def uniformListR(n: int, bounds: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6]), g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], T.Any]):  #369 (line in Coconut source)
    """
    uniformListR :: (UniformRange a, RandomGen g) => Int -> (a, a) -> g -> ([a], g)
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(_repeat)(n, _coconut_partial(uniformR, bounds), g)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListR)  #369 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #376 (line in Coconut source)

def uniformShuffleList(xs: _coconut.typing.Iterable[_coconut_typevar_A_7], g: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_7], T.Any]):  #376 (line in Coconut source)
    """
    uniformShuffleList :: RandomGen g => [a] -> g -> ([a], g)
    -- sorts xs by a random 128-bit number for each (so its order isn't the
    --  one that Haskell gives for the same generator)
    """  #381 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #383 (line in Coconut source)
    _coconut_where_keys_0, _coconut_where_g2_1 = _repeat(len(_coconut_where_items_0), _coconut_partial(_gen_words, 2, 0), g)  #384 (line in Coconut source)


    return ([x for _, x in sorted(zip(_coconut_where_keys_0, _coconut_where_items_0), key=_coconut.operator.itemgetter((0)))], _coconut_where_g2_1)  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleList)  #376 (line in Coconut source)


def uniformByteString(n: int, g: T.Any) -> (_coconut.typing.Tuple[bytes, T.Any]):  #387 (line in Coconut source)
    """
    uniformByteString :: RandomGen g => Int -> g -> (ByteString, g)
    -- n random bytes
    """  #391 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_g2_2 = _repeat((n + 7) // 8, genWord64, g)  #393 (line in Coconut source)


    return (b"".join((w.to_bytes(8, "little") for w in _coconut_where_found_0))[:n], _coconut_where_g2_2)  #392 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformByteString)  #387 (line in Coconut source)


uniformShortByteString = genByteString = genShortByteString = uniformByteString  #396 (line in Coconut source)


if TYPE_CHECKING:  #399 (line in Coconut source)
    def isInRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), x: T.Any) -> bool:  #399 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #399 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #399 (line in Coconut source)
            if _coconut.isinstance(bounds, _coconut.tuple) and _coconut.len(bounds) == 2:  #399 (line in Coconut source)
                pass  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(bounds, bounds if not _coconut.isinstance(bounds, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #399 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #405 (line in Coconut source)
        _coconut_case_item_10 = bounds  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #405 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #405 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, tuple)  #405 (line in Coconut source)
            los = _coconut_case_item_11  #405 (line in Coconut source)
            his = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            xs = x  #406 (line in Coconut source)
            if type(los) is tuple:  #405 (line in Coconut source)
                return all(  #405 (line in Coconut source)
                    (isInRange((lo, hi), x) for lo, hi, x in zip(los, his, xs)))  #406 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #408 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #408 (line in Coconut source)
            _coconut_case_lo_7 = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_case_hi_6 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #408 (line in Coconut source)
            return _coconut_case_lo_7 <= x <= _coconut_case_hi_6 or _coconut_case_hi_6 <= x <= _coconut_case_lo_7  #408 (line in Coconut source)


        # Seeds:


        raise _coconut.NotImplementedError  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    @_coconut_match_params('1 bounds, x', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "x": 'T.Any', "return": 'bool'})  #399 (line in Coconut source)
    def isInRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
        """
    isInRange :: UniformRange a => (a, a) -> a -> Bool
    -- whether a value is one that uniformR(bounds) could give
    """  #399 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #399 (line in Coconut source)
        if not _coconut_match_check_2:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #405 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2) and ((isinstance)(_coconut_match_temp_36[0], tuple)):  #405 (line in Coconut source)
                    _coconut_match_set_name_los = _coconut_match_temp_36[0]  #405 (line in Coconut source)
                    _coconut_match_set_name_his = _coconut_match_temp_36[1]  #405 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_37  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_2 = True  #405 (line in Coconut source)
            if _coconut_match_check_2:  #405 (line in Coconut source)
                los = _coconut_match_set_name_los  #405 (line in Coconut source)
                his = _coconut_match_set_name_his  #405 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #405 (line in Coconut source)
                if type(los) is tuple:  #405 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #405 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((los `isinstance` tuple, his), xs if type(los) is tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)

                    return all(  #405 (line in Coconut source)
                        (isInRange((lo, hi), x) for lo, hi, x in zip(los, his, xs)))  #406 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    _coconut_match_check_2 = False  #405 (line in Coconut source)

        if not _coconut_match_check_2:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #408 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #408 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_38[0]  #408 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_38[1]  #408 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_2 = True  #408 (line in Coconut source)
            if _coconut_match_check_2:  #408 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #408 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #408 (line in Coconut source)
                x = _coconut_match_set_name_x  #408 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #408 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, hi), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)

                return lo <= x <= hi or hi <= x <= lo  #408 (line in Coconut source)






        if _coconut_match_check_2 is False:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInRange', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)




class SeedGen(T.Protocol):  #414 (line in Coconut source)
    """
    class SeedGen g where
        fromSeed :: Seed g -> g
        toSeed :: g -> Seed g
    """  #419 (line in Coconut source)
    def __toSeed__(self) -> bytes:  #420 (line in Coconut source)
        ...  #420 (line in Coconut source)


    @staticmethod  #422 (line in Coconut source)
    def __fromSeed__(raw: bytes, /) -> T.Any:  #423 (line in Coconut source)
        ...  #423 (line in Coconut source)


    @staticmethod  #425 (line in Coconut source)
    def __seedSize__() -> int:  #426 (line in Coconut source)
        ...  #426 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #426 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #426 (line in Coconut source)

class Seed(_coconut.NamedTuple("Seed", [("unSeed", 'bytes')])):  #429 (line in Coconut source)
    """
    data Seed g
    -- a generator's state as bytes, to save it and load it again
    """  #433 (line in Coconut source)


    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('unSeed',)  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        unSeed: bytes  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSeed,) = _coconut.data_field_getters(1)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSeed',))  #429 (line in Coconut source)

unSeed = ((lambda _coconut_obj: _coconut_obj.unSeed) if TYPE_CHECKING else _coconut.operator.attrgetter("unSeed"))  #436 (line in Coconut source)
unSeedToByteString = unSeed  #437 (line in Coconut source)


def toSeed(g: T.Any) -> Seed:  #440 (line in Coconut source)
    """
    toSeed :: SeedGen g => g -> Seed g
    """  #443 (line in Coconut source)
    return Seed(method(g, "__toSeed__")())  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def fromSeed(seed: Seed, tp: T.Any=StdGen) -> T.Any:  #447 (line in Coconut source)
    """
    fromSeed :: SeedGen g => Seed g -> g
    -- a generator of type tp
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__fromSeed__"))(seed.unSeed)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #447 (line in Coconut source)


def toSeed64(g: T.Any) -> T.List[int]:  #455 (line in Coconut source)
    """
    toSeed64 :: SeedGen g => g -> NonEmpty Word64
    """  #458 (line in Coconut source)
    _coconut_where_raw_0 = toSeed(g).unSeed  #460 (line in Coconut source)


    return [int.from_bytes(_coconut_where_raw_0[i:i + 8], "little") for i in range(0, len(_coconut_where_raw_0), 8)]  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed64)  #455 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def fromSeed64(words: _coconut.typing.Iterable[int], tp: T.Any=StdGen) -> T.Any:  #463 (line in Coconut source)
    """
    fromSeed64 :: SeedGen g => NonEmpty Word64 -> g
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(fromSeed)(Seed(b"".join((w.to_bytes(8, "little") for w in words))[:seedSize(tp)]), tp)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed64)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def seedSize(tp: T.Any=StdGen) -> int:  #470 (line in Coconut source)
    """
    seedSize :: SeedGen g => Int
    -- how many bytes a Seed of a tp has
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__seedSize__"))()  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seedSize)  #470 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def mkSeed(raw: bytes, tp: T.Any=StdGen) -> T.Any:  #478 (line in Coconut source)
    """
    mkSeed :: (SeedGen g, MonadFail m) => ByteArray -> m (Seed g)
    -- pure(seed), or fail(message) if raw has the wrong length for a tp
    """  #482 (line in Coconut source)
    if len(raw) == seedSize(tp):  #483 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Seed(raw))  #483 (line in Coconut source)
    return _coconut_tail_call_of(fail)(  #483 (line in Coconut source)
        f"Unexpected number of bytes: {len(raw)}. Exactly {seedSize(tp)} bytes is required by the {tp.__name__}")  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSeed)  #478 (line in Coconut source)


mkSeedFromByteString = mkSeed  #488 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #491 (line in Coconut source)

def withSeed(seed: Seed, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_8, T.Any])], tp: T.Any=StdGen) -> (_coconut.typing.Tuple[_coconut_typevar_A_8, Seed]):  #491 (line in Coconut source)
    """
    withSeed :: SeedGen g => Seed g -> (g -> (a, g)) -> (a, Seed g)
    """  #494 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_g_1 = func(fromSeed(seed, tp))  #496 (line in Coconut source)


    return (_coconut_where_x_0, toSeed(_coconut_where_g_1))  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeed)  #491 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def withSeedFile(  #499 (line in Coconut source)
    path: str,  #500 (line in Coconut source)
    action: _coconut.typing.Callable[[Seed], IO[(_coconut.typing.Tuple[_coconut_typevar_A_9, Seed])]],  #501 (line in Coconut source)
    tp: T.Any=StdGen  #502 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_9]:  #503 (line in Coconut source)
    """
    withSeedFile :: SeedGen g => FilePath -> (Seed g -> IO (a, Seed g)) -> IO a
    -- reads the seed in a file, and writes back the one that action gives
    """  #507 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #508 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #508 (line in Coconut source)
        if TYPE_CHECKING:  #508 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #508 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #508 (line in Coconut source)
            x = _coconut_sentinel  #508 (line in Coconut source)
            seed = _coconut_sentinel  #508 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #510 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #508 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #508 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seed))', _coconut_match_args, _coconut_match_kwargs)  #508 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_args[0]  #508 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2)):  #508 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seed))', _coconut_match_args, _coconut_match_kwargs)  #508 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #508 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut_match_temp_40[1]  #508 (line in Coconut source)
        if _coconut_match_kwargs:  #508 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seed))', _coconut_match_args, _coconut_match_kwargs)  #508 (line in Coconut source)
        x = _coconut_match_set_name_x  #508 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #508 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #508 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, seed))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #508 (line in Coconut source)
        return (fmap)(const(x), IO(lambda: _write_bytes(path, seed.unSeed)))  #510 (line in Coconut source)

    return _coconut_tail_call_of((bind))((bind)(IO(lambda: _read_bytes(path)),  #508 (line in Coconut source)
        (lambda raw: (bind)(((asTypeOf)(mkSeed(raw, tp), IO(_coconut_partial(ident, ())))), action))), (_coconut_lambda_7))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedFile)  #499 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #513 (line in Coconut source)
    with open(path, "rb") as f:  #514 (line in Coconut source)
        return f.read()  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #513 (line in Coconut source)


def _write_bytes(path: str, raw: bytes) -> None:  #518 (line in Coconut source)
    with open(path, "wb") as f:  #519 (line in Coconut source)
        f.write(raw)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #518 (line in Coconut source)


__all__ = [  #523 (line in Coconut source)
    "StdGen",  #524 (line in Coconut source)
    "mkStdGen",  #525 (line in Coconut source)
    "genWord64",  #526 (line in Coconut source)
    "genWord32",  #527 (line in Coconut source)
    "genWord64R",  #528 (line in Coconut source)
    "split",  #529 (line in Coconut source)
    "randomR",  #530 (line in Coconut source)
    "random",  #531 (line in Coconut source)
    "randomRs",  #532 (line in Coconut source)
    "randoms",  #533 (line in Coconut source)
    "uniform",  #534 (line in Coconut source)
    "uniformR",  #535 (line in Coconut source)
    "initStdGen",  #536 (line in Coconut source)
    "getStdGen",  #537 (line in Coconut source)
    "setStdGen",  #538 (line in Coconut source)
    "newStdGen",  #539 (line in Coconut source)
    "getStdRandom",  #540 (line in Coconut source)
    "randomIO",  #541 (line in Coconut source)
    "randomRIO",  #542 (line in Coconut source)
    "RandomGen",  #543 (line in Coconut source)
    "SplitGen",  #544 (line in Coconut source)
    "splitGen",  #545 (line in Coconut source)
    "mkStdGen64",  #546 (line in Coconut source)
    "genWord8",  #547 (line in Coconut source)
    "genWord16",  #548 (line in Coconut source)
    "genWord32R",  #549 (line in Coconut source)
    "uniforms",  #550 (line in Coconut source)
    "uniformRs",  #551 (line in Coconut source)
    "uniformList",  #552 (line in Coconut source)
    "uniformListR",  #553 (line in Coconut source)
    "uniformShuffleList",  #554 (line in Coconut source)
    "uniformByteString",  #555 (line in Coconut source)
    "uniformShortByteString",  #556 (line in Coconut source)
    "genByteString",  #557 (line in Coconut source)
    "genShortByteString",  #558 (line in Coconut source)
    "isInRange",  #559 (line in Coconut source)
    "SeedGen",  #560 (line in Coconut source)
    "Seed",  #561 (line in Coconut source)
    "toSeed",  #562 (line in Coconut source)
    "fromSeed",  #563 (line in Coconut source)
    "toSeed64",  #564 (line in Coconut source)
    "fromSeed64",  #565 (line in Coconut source)
    "seedSize",  #566 (line in Coconut source)
    "mkSeed",  #567 (line in Coconut source)
    "unSeed",  #568 (line in Coconut source)
    "mkSeedFromByteString",  #569 (line in Coconut source)
    "unSeedToByteString",  #570 (line in Coconut source)
    "withSeed",  #571 (line in Coconut source)
    "withSeedFile"]  #572 (line in Coconut source)
