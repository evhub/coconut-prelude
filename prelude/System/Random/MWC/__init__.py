#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x69097e2f

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/System/Random/MWC/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Random.MWC (the mwc-random package): Marsaglia's MWC256 generator, whose
numbers are the same ones as in Haskell.

    @do
    async def roll():
        gen = await createSystemRandom          # or create, for the same ones every time
        dice = await uniformR((1, 6), gen)
        x = await uniform(float, gen)           # more than 0, and at most 1
        height = await normal(170, 10, gen)     # from System.Random.MWC.Distributions
        return pure((dice, x, height))

The type to generate comes first, as in System.Random. A Gen is changed in
place, by actions that are in IO, and in ST, which is the same here. It works
with everything in System.Random.Stateful too.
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



import os as _os  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)
from prelude.util import unalias  #25 (line in Coconut source)
from prelude.Data.Int import FixedInt  #26 (line in Coconut source)
from prelude.Data.Vector import Vector  #27 (line in Coconut source)
from prelude.System.Random.Stateful import uniformListM  #28 (line in Coconut source)
from prelude.System.Random.Stateful import uniformM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.System.Random.Stateful import uniformRM  # NOQA (re-exported)  #29 (line in Coconut source)


_low32 = 2**32 - 1  #32 (line in Coconut source)

#: Where a generator's state, after its 256 words, has the index of the last
#: one that was used, and the carry.
_index, _carry = 256, 257  #36 (line in Coconut source)

_multiplier = 1540315826  #38 (line in Coconut source)


class Gen():  #41 (line in Coconut source)
    """
    data Gen s
    -- a mutable generator. Use it from one thread at a time.
    """  #45 (line in Coconut source)
    __slots__ = ("_state",)  #46 (line in Coconut source)

    def __init__(self, state: _coconut.typing.Iterable[int]) -> None:  #48 (line in Coconut source)
        self._state: T.List[int] = list(state)  #49 (line in Coconut source)


    def _word32(self) -> int:  #51 (line in Coconut source)
        """The next number, changing the generator."""  #52 (line in Coconut source)
        state = self._state  #53 (line in Coconut source)
        i = (state[_index] + 1) & 255  #54 (line in Coconut source)
        t = _multiplier * state[i] + state[_carry]  #55 (line in Coconut source)
        high = t >> 32  #56 (line in Coconut source)
        x = ((t & _low32) + high) & _low32  #57 (line in Coconut source)
# (what's carried over from adding the carry)
        word, carry = ((x + 1) & _low32, high + 1) if x < high else (x, high)  #59 (line in Coconut source)
        state[i], state[_index], state[_carry] = word, i, carry  # NOQA (the generator is mutable)  #60 (line in Coconut source)
        return word  #61 (line in Coconut source)


    def _word64(self) -> int:  #63 (line in Coconut source)
        return (self._word32() << 32) | self._word32()  #63 (line in Coconut source)

# As a generator of System.Random's, for the functions that __modifyGen__
#  is given:


    def __genWord64__(self) -> (_coconut.typing.Tuple[int, Gen]):  #68 (line in Coconut source)
        return (self._word64(), self)  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> IO[T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: func(self)[0])  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __thaw__(self, g: Seed) -> IO[Gen]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(restore)(g)  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

GenIO = GenST = Gen  #75 (line in Coconut source)


class Seed(_coconut.typing.NamedTuple("Seed", [("fromSeed", 'Vector[int]')])):  #78 (line in Coconut source)
    """
    newtype Seed = Seed {fromSeed :: Vector Word32}
    -- the state of a generator, which is what save gives
    """  #82 (line in Coconut source)


#: The words that create starts from.
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('fromSeed',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        fromSeed: Vector[int]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromSeed,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromSeed',))  #78 (line in Coconut source)

_default_seed = (  #86 (line in Coconut source)
    0x7042e8b3,  #87 (line in Coconut source)
    0x06f7f4c5,  #88 (line in Coconut source)
    0x789ea382,  #89 (line in Coconut source)
    0x6fb15ad8,  #90 (line in Coconut source)
    0x54f7a879,  #91 (line in Coconut source)
    0x0474b184,  #92 (line in Coconut source)
    0xb3f8f692,  #93 (line in Coconut source)
    0x4114ea35,  #94 (line in Coconut source)
    0xb6af0230,  #95 (line in Coconut source)
    0xebb457d2,  #96 (line in Coconut source)
    0x47693630,  #97 (line in Coconut source)
    0x15bc0433,  #98 (line in Coconut source)
    0x2e1e5b18,  #99 (line in Coconut source)
    0xbe91129c,  #100 (line in Coconut source)
    0xcc0815a0,  #101 (line in Coconut source)
    0xb1260436,  #102 (line in Coconut source)
    0xd6f605b1,  #103 (line in Coconut source)
    0xeaadd777,  #104 (line in Coconut source)
    0x8f59f791,  #105 (line in Coconut source)
    0xe7149ed9,  #106 (line in Coconut source)
    0x72d49dd5,  #107 (line in Coconut source)
    0xd68d9ded,  #108 (line in Coconut source)
    0xe2a13153,  #109 (line in Coconut source)
    0x67648eab,  #110 (line in Coconut source)
    0x48d6a1a1,  #111 (line in Coconut source)
    0xa69ab6d7,  #112 (line in Coconut source)
    0x236f34ec,  #113 (line in Coconut source)
    0x4e717a21,  #114 (line in Coconut source)
    0x9d07553d,  #115 (line in Coconut source)
    0x6683a701,  #116 (line in Coconut source)
    0x19004315,  #117 (line in Coconut source)
    0x7b6429c5,  #118 (line in Coconut source)
    0x84964f99,  #119 (line in Coconut source)
    0x982eb292,  #120 (line in Coconut source)
    0x3a8be83e,  #121 (line in Coconut source)
    0xc1df1845,  #122 (line in Coconut source)
    0x3cf7b527,  #123 (line in Coconut source)
    0xb66a7d3f,  #124 (line in Coconut source)
    0xf93f6838,  #125 (line in Coconut source)
    0x736b1c85,  #126 (line in Coconut source)
    0x5f0825c1,  #127 (line in Coconut source)
    0x37e9904b,  #128 (line in Coconut source)
    0x724cd7b3,  #129 (line in Coconut source)
    0xfdcb7a46,  #130 (line in Coconut source)
    0xfdd39f52,  #131 (line in Coconut source)
    0x715506d5,  #132 (line in Coconut source)
    0xbd1b6637,  #133 (line in Coconut source)
    0xadabc0c0,  #134 (line in Coconut source)
    0x219037fc,  #135 (line in Coconut source)
    0x9d71b317,  #136 (line in Coconut source)
    0x3bec717b,  #137 (line in Coconut source)
    0xd4501d20,  #138 (line in Coconut source)
    0xd95ea1c9,  #139 (line in Coconut source)
    0xbe717202,  #140 (line in Coconut source)
    0xa254bd61,  #141 (line in Coconut source)
    0xd78a6c5b,  #142 (line in Coconut source)
    0x043a5b16,  #143 (line in Coconut source)
    0x0f447a25,  #144 (line in Coconut source)
    0xf4862a00,  #145 (line in Coconut source)
    0x48a48b75,  #146 (line in Coconut source)
    0x1e580143,  #147 (line in Coconut source)
    0xd5b6a11b,  #148 (line in Coconut source)
    0x6fb5b0a4,  #149 (line in Coconut source)
    0x5aaf27f9,  #150 (line in Coconut source)
    0x668bcd0e,  #151 (line in Coconut source)
    0x3fdf18fd,  #152 (line in Coconut source)
    0x8fdcec4a,  #153 (line in Coconut source)
    0x5255ce87,  #154 (line in Coconut source)
    0xa1b24dbf,  #155 (line in Coconut source)
    0x3ee4c2e1,  #156 (line in Coconut source)
    0x9087eea2,  #157 (line in Coconut source)
    0xa4131b26,  #158 (line in Coconut source)
    0x694531a5,  #159 (line in Coconut source)
    0xa143d867,  #160 (line in Coconut source)
    0xd9f77c03,  #161 (line in Coconut source)
    0xf0085918,  #162 (line in Coconut source)
    0x1e85071c,  #163 (line in Coconut source)
    0x164d1aba,  #164 (line in Coconut source)
    0xe61abab5,  #165 (line in Coconut source)
    0xb8b0c124,  #166 (line in Coconut source)
    0x84899697,  #167 (line in Coconut source)
    0xea022359,  #168 (line in Coconut source)
    0x0cc7fa0c,  #169 (line in Coconut source)
    0xd6499adf,  #170 (line in Coconut source)
    0x746da638,  #171 (line in Coconut source)
    0xd9e5d200,  #172 (line in Coconut source)
    0xefb3360b,  #173 (line in Coconut source)
    0x9426716a,  #174 (line in Coconut source)
    0xabddf8c2,  #175 (line in Coconut source)
    0xdd1ed9e4,  #176 (line in Coconut source)
    0x17e1d567,  #177 (line in Coconut source)
    0xa9a65000,  #178 (line in Coconut source)
    0x2f37dbc5,  #179 (line in Coconut source)
    0x9a4b8fd5,  #180 (line in Coconut source)
    0xaeb22492,  #181 (line in Coconut source)
    0x0ebe8845,  #182 (line in Coconut source)
    0xd89dd090,  #183 (line in Coconut source)
    0xcfbb88c6,  #184 (line in Coconut source)
    0xb1325561,  #185 (line in Coconut source)
    0x6d811d90,  #186 (line in Coconut source)
    0x03aa86f4,  #187 (line in Coconut source)
    0xbddba397,  #188 (line in Coconut source)
    0x0986b9ed,  #189 (line in Coconut source)
    0x6f4cfc69,  #190 (line in Coconut source)
    0xc02b43bc,  #191 (line in Coconut source)
    0xee916274,  #192 (line in Coconut source)
    0xde7d9659,  #193 (line in Coconut source)
    0x7d3afd93,  #194 (line in Coconut source)
    0xf52a7095,  #195 (line in Coconut source)
    0xf21a009c,  #196 (line in Coconut source)
    0xfd3f795e,  #197 (line in Coconut source)
    0x98cef25b,  #198 (line in Coconut source)
    0x6cb3af61,  #199 (line in Coconut source)
    0x6fa0e310,  #200 (line in Coconut source)
    0x0196d036,  #201 (line in Coconut source)
    0xbc198bca,  #202 (line in Coconut source)
    0x15b0412d,  #203 (line in Coconut source)
    0xde454349,  #204 (line in Coconut source)
    0x5719472b,  #205 (line in Coconut source)
    0x8244ebce,  #206 (line in Coconut source)
    0xee61afc6,  #207 (line in Coconut source)
    0xa60c9cb5,  #208 (line in Coconut source)
    0x1f4d1fd0,  #209 (line in Coconut source)
    0xe4fb3059,  #210 (line in Coconut source)
    0xab9ec0f9,  #211 (line in Coconut source)
    0x8d8b0255,  #212 (line in Coconut source)
    0x4e7430bf,  #213 (line in Coconut source)
    0x3a22aa6b,  #214 (line in Coconut source)
    0x27de22d3,  #215 (line in Coconut source)
    0x60c4b6e6,  #216 (line in Coconut source)
    0x0cf61eb3,  #217 (line in Coconut source)
    0x469a87df,  #218 (line in Coconut source)
    0xa4da1388,  #219 (line in Coconut source)
    0xf650f6aa,  #220 (line in Coconut source)
    0x3db87d68,  #221 (line in Coconut source)
    0xcdb6964c,  #222 (line in Coconut source)
    0xb2649b6c,  #223 (line in Coconut source)
    0x6a880fa9,  #224 (line in Coconut source)
    0x1b0c845b,  #225 (line in Coconut source)
    0xe0af2f28,  #226 (line in Coconut source)
    0xfc1d5da9,  #227 (line in Coconut source)
    0xf64878a6,  #228 (line in Coconut source)
    0x667ca525,  #229 (line in Coconut source)
    0x2114b1ce,  #230 (line in Coconut source)
    0x2d119ae3,  #231 (line in Coconut source)
    0x8d29d3bf,  #232 (line in Coconut source)
    0x1a1b4922,  #233 (line in Coconut source)
    0x3132980e,  #234 (line in Coconut source)
    0xd59e4385,  #235 (line in Coconut source)
    0x4dbd49b8,  #236 (line in Coconut source)
    0x2de0bb05,  #237 (line in Coconut source)
    0xd6c96598,  #238 (line in Coconut source)
    0xb4c527c3,  #239 (line in Coconut source)
    0xb5562afc,  #240 (line in Coconut source)
    0x61eeb602,  #241 (line in Coconut source)
    0x05aa192a,  #242 (line in Coconut source)
    0x7d127e77,  #243 (line in Coconut source)
    0xc719222d,  #244 (line in Coconut source)
    0xde7cf8db,  #245 (line in Coconut source)
    0x2de439b8,  #246 (line in Coconut source)
    0x250b5f1a,  #247 (line in Coconut source)
    0xd7b21053,  #248 (line in Coconut source)
    0xef6c14a1,  #249 (line in Coconut source)
    0x2041f80f,  #250 (line in Coconut source)
    0xc287332e,  #251 (line in Coconut source)
    0xbb1dbfd3,  #252 (line in Coconut source)
    0x783bb979,  #253 (line in Coconut source)
    0x9a2e6327,  #254 (line in Coconut source)
    0x6eb03027,  #255 (line in Coconut source)
    0x0225fa2f,  #256 (line in Coconut source)
    0xa319bc89,  #257 (line in Coconut source)
    0x864112d4,  #258 (line in Coconut source)
    0xfe990445,  #259 (line in Coconut source)
    0xe5e2e07c,  #260 (line in Coconut source)
    0xf7c6acb8,  #261 (line in Coconut source)
    0x1bc92142,  #262 (line in Coconut source)
    0x12e9b40e,  #263 (line in Coconut source)
    0x2979282d,  #264 (line in Coconut source)
    0x05278e70,  #265 (line in Coconut source)
    0xe160ba4c,  #266 (line in Coconut source)
    0xc1de0909,  #267 (line in Coconut source)
    0x458b9bf4,  #268 (line in Coconut source)
    0xbfce9c94,  #269 (line in Coconut source)
    0xa276f72a,  #270 (line in Coconut source)
    0x8441597d,  #271 (line in Coconut source)
    0x67adc2da,  #272 (line in Coconut source)
    0x6162b854,  #273 (line in Coconut source)
    0x7f9b2f4a,  #274 (line in Coconut source)
    0x0d995b6b,  #275 (line in Coconut source)
    0x193b643d,  #276 (line in Coconut source)
    0x399362b3,  #277 (line in Coconut source)
    0x8b653a4b,  #278 (line in Coconut source)
    0x1028d2db,  #279 (line in Coconut source)
    0x2b3df842,  #280 (line in Coconut source)
    0x6eecafaf,  #281 (line in Coconut source)
    0x261667e9,  #282 (line in Coconut source)
    0x9c7e8cda,  #283 (line in Coconut source)
    0x46063eab,  #284 (line in Coconut source)
    0x7ce7a3a1,  #285 (line in Coconut source)
    0xadc899c9,  #286 (line in Coconut source)
    0x017291c4,  #287 (line in Coconut source)
    0x528d1a93,  #288 (line in Coconut source)
    0x9a1ee498,  #289 (line in Coconut source)
    0xbb7d4d43,  #290 (line in Coconut source)
    0x7837f0ed,  #291 (line in Coconut source)
    0x34a230cc,  #292 (line in Coconut source)
    0x614a628d,  #293 (line in Coconut source)
    0xb03f93b8,  #294 (line in Coconut source)
    0xd72e3b08,  #295 (line in Coconut source)
    0x604c98db,  #296 (line in Coconut source)
    0x3cfacb79,  #297 (line in Coconut source)
    0x8b81646a,  #298 (line in Coconut source)
    0xc0f082fa,  #299 (line in Coconut source)
    0xd1f92388,  #300 (line in Coconut source)
    0xe5a91e39,  #301 (line in Coconut source)
    0xf95c756d,  #302 (line in Coconut source)
    0x1177742f,  #303 (line in Coconut source)
    0xf8819323,  #304 (line in Coconut source)
    0x5c060b80,  #305 (line in Coconut source)
    0x96c1cd8f,  #306 (line in Coconut source)
    0x47d7b440,  #307 (line in Coconut source)
    0xbbb84197,  #308 (line in Coconut source)
    0x35f749cc,  #309 (line in Coconut source)
    0x95b0e132,  #310 (line in Coconut source)
    0x8d90ad54,  #311 (line in Coconut source)
    0x5c3f9423,  #312 (line in Coconut source)
    0x4994005b,  #313 (line in Coconut source)
    0xb58f53b9,  #314 (line in Coconut source)
    0x32df7348,  #315 (line in Coconut source)
    0x60f61c29,  #316 (line in Coconut source)
    0x9eae2f32,  #317 (line in Coconut source)
    0x85a3d398,  #318 (line in Coconut source)
    0x3b995dd4,  #319 (line in Coconut source)
    0x94c5e460,  #320 (line in Coconut source)
    0x8e54b9f3,  #321 (line in Coconut source)
    0x87bc6e2a,  #322 (line in Coconut source)
    0x90bbf1ea,  #323 (line in Coconut source)
    0x55d44719,  #324 (line in Coconut source)
    0x2cbbfe6e,  #325 (line in Coconut source)
    0x439d82f0,  #326 (line in Coconut source)
    0x4eb3782d,  #327 (line in Coconut source)
    0xc3f1e669,  #328 (line in Coconut source)
    0x61ff8d9e,  #329 (line in Coconut source)
    0x0909238d,  #330 (line in Coconut source)
    0xef406165,  #331 (line in Coconut source)
    0x09c1d762,  #332 (line in Coconut source)
    0x705d184f,  #333 (line in Coconut source)
    0x188f2cc4,  #334 (line in Coconut source)
    0x9c5aa12a,  #335 (line in Coconut source)
    0xc7a5d70e,  #336 (line in Coconut source)
    0xbc78cb1b,  #337 (line in Coconut source)
    0x1d26ae62,  #338 (line in Coconut source)
    0x23f96ae3,  #339 (line in Coconut source)
    0xd456bf32,  #340 (line in Coconut source)
    0xe4654f55,  #341 (line in Coconut source)
    0x31462bd8)  #342 (line in Coconut source)


def _expand(seed: _coconut.typing.Sequence[int]) -> Vector[int]:  #346 (line in Coconut source)
    """A generator's whole state, from any number of words."""  #347 (line in Coconut source)
    if len(seed) == 258:  #348 (line in Coconut source)
        return (*seed[:256], seed[_index] & 255, seed[_carry] % _multiplier)  #349 (line in Coconut source)
    words = (  #350 (line in Coconut source)
        seed[i] if i < len(seed)  #351 (line in Coconut source)
        else default ^ seed[i % len(seed)] if seed  #352 (line in Coconut source)
        else default  #353 (line in Coconut source)
        for i, default in enumerate(_default_seed))  #354 (line in Coconut source)
    return (*words, 255, 362436)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #346 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def initialize(seed: _coconut.typing.Sequence[int]) -> IO[Gen]:  #359 (line in Coconut source)
    """
    initialize :: (PrimMonad m, Vector v Word32) => v Word32 -> m (Gen (PrimState m))
    -- from 256 random words, preferably, or fewer, or a saved Seed's 258
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(_expand(seed)))  #364 (line in Coconut source)


#: create :: PrimMonad m => m (Gen (PrimState m))
#: -- a generator that always starts the same
if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #359 (line in Coconut source)


create: IO[Gen] = initialize(())  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


def toSeed(words: _coconut.typing.Sequence[int]) -> Seed:  #372 (line in Coconut source)
    """
    toSeed :: Vector v Word32 => v Word32 -> Seed
    """  #375 (line in Coconut source)
    return Seed(_expand(words))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #372 (line in Coconut source)


def fromSeed(seed: Seed) -> Vector[int]:  #379 (line in Coconut source)
    """
    fromSeed :: Seed -> Vector Word32
    """  #382 (line in Coconut source)
    return seed.fromSeed  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def save(gen: Gen) -> IO[Seed]:  #386 (line in Coconut source)
    """
    save :: PrimMonad m => Gen (PrimState m) -> m Seed
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Seed(tuple(gen._state)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(save)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def restore(seed: Seed) -> IO[Gen]:  #393 (line in Coconut source)
    """
    restore :: PrimMonad m => Seed -> m (Gen (PrimState m))
    -- a new generator that goes on from where another was
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(seed.fromSeed))  #398 (line in Coconut source)


#: createSystemSeed :: IO Seed
#: -- from the operating system's randomness
if not TYPE_CHECKING: _coconut_lazy_annotate_def(restore)  #393 (line in Coconut source)


createSystemSeed: IO[Seed] = IO(  #403 (line in Coconut source)
    lambda: toSeed(  #404 (line in Coconut source)
        [int.from_bytes(word, "little") for word in zip(*[iter(_os.urandom(1024)),] * 4)]))  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #403 (line in Coconut source)

#: createSystemRandom :: IO GenIO
#: -- this is slow, so make a generator once and use it from then on
createSystemRandom: IO[Gen] = (bind)(createSystemSeed, restore)  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #411 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def withSystemRandomST(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #414 (line in Coconut source)
    """
    withSystemRandomST :: (forall s. Gen s -> ST s a) -> IO a
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(createSystemRandom.__bind__)(action)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemRandomST)  #414 (line in Coconut source)


withSystemRandom = withSystemRandomST  #421 (line in Coconut source)


# Uniformly distributed values:


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def uniform(tp: TypeForm[_coconut_typevar_A_1], gen: Gen) -> IO[_coconut_typevar_A_1]:  #427 (line in Coconut source)
    """
    uniform :: (Variate a, PrimMonad m) => Gen (PrimState m) -> m a
    -- a value of type tp: any Int, a float that's more than 0 and at most 1, a
    --  bool, one of Data.Int's or Data.Word's types, or a tuple of those
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate(gen, type_parts(unalias(tp))))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #427 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _variate(gen: Gen, parts: (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])) -> T.Any:  #436 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #436 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #436 (line in Coconut source)
                pass  #436 (line in Coconut source)
            else:  #436 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #436 (line in Coconut source)
        _coconut_case_item_0 = parts  #438 (line in Coconut source)
        if _coconut.bool():  #438 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #438 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #438 (line in Coconut source)
            _coconut_case_cls_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #438 (line in Coconut source)
            if _coconut_case_cls_0 is bool:  #438 (line in Coconut source)
                return bool(gen._word32() & 1)  #438 (line in Coconut source)
        _coconut_case_item_1 = parts  #439 (line in Coconut source)
        if _coconut.bool():  #439 (line in Coconut source)
            _coconut_case_cls_1 = _coconut_sentinel  #439 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #439 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #439 (line in Coconut source)
            if _coconut_case_cls_1 is float:  #439 (line in Coconut source)
                return _unit_float(gen._word32(), gen._word32())  #439 (line in Coconut source)
        _coconut_case_item_2 = parts  #440 (line in Coconut source)
        if _coconut.bool():  #440 (line in Coconut source)
            _coconut_case_cls_2 = _coconut_sentinel  #440 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #440 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #440 (line in Coconut source)
            if _coconut_case_cls_2 is int:  #440 (line in Coconut source)
                return _signed(gen._word64())  #440 (line in Coconut source)
        _coconut_case_item_3 = parts  #441 (line in Coconut source)
        if _coconut.bool():  #441 (line in Coconut source)
            _coconut_case_cls_3 = _coconut_sentinel  #441 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #441 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #441 (line in Coconut source)
            tps = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #441 (line in Coconut source)
            if _coconut_case_cls_3 is tuple:  #441 (line in Coconut source)
                return tuple(  #441 (line in Coconut source)
                    (_variate(gen, type_parts(unalias(tp))) for tp in tps))  #442 (line in Coconut source)
        _coconut_case_item_4 = parts  #444 (line in Coconut source)
        if _coconut.bool():  #444 (line in Coconut source)
            _coconut_case_cls_4 = _coconut_sentinel  #444 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #444 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #444 (line in Coconut source)
            if issubclass(_coconut_case_cls_4, FixedInt):  #444 (line in Coconut source)
                return _coconut_case_cls_4(gen._word64() if _coconut_case_cls_4._bits > 32 else gen._word32())  #445 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #447 (line in Coconut source)
            _coconut_case_cls_5 = _coconut_sentinel  #447 (line in Coconut source)
            return error(f"uniform: no Variate instance for {_coconut_case_cls_5.__name__}")  #447 (line in Coconut source)


        raise _coconut.NotImplementedError  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('2 gen, parts', {"gen": 'Gen', "parts": '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])', "return": 'T.Any'})  #437 (line in Coconut source)
    def _variate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        if not _coconut_match_check_0:  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #438 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #438 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_0[0]  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_0 = True  #438 (line in Coconut source)
            if _coconut_match_check_0:  #438 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #438 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #438 (line in Coconut source)
                if cls is bool:  #438 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #438 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)

                    return bool(gen._word32() & 1)  #438 (line in Coconut source)
                else:  #438 (line in Coconut source)
                    _coconut_match_check_0 = False  #438 (line in Coconut source)

        if not _coconut_match_check_0:  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #439 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #439 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_1[0]  #439 (line in Coconut source)
                    if not _coconut_match_kwargs:  #439 (line in Coconut source)
                        _coconut_match_check_0 = True  #439 (line in Coconut source)
            if _coconut_match_check_0:  #439 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #439 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #439 (line in Coconut source)
                if cls is float:  #439 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #439 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)

                    return _coconut_tail_call_of(_unit_float)(gen._word32(), gen._word32())  #439 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    _coconut_match_check_0 = False  #439 (line in Coconut source)

        if not _coconut_match_check_0:  #440 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #440 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #440 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #440 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_2[0]  #440 (line in Coconut source)
                    if not _coconut_match_kwargs:  #440 (line in Coconut source)
                        _coconut_match_check_0 = True  #440 (line in Coconut source)
            if _coconut_match_check_0:  #440 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #440 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #440 (line in Coconut source)
                if cls is int:  #440 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #440 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #440 (line in Coconut source)

                    return _coconut_tail_call_of(_signed)(gen._word64())  #440 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut_match_check_0 = False  #440 (line in Coconut source)

        if not _coconut_match_check_0:  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #441 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #441 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_3[0]  #441 (line in Coconut source)
                    _coconut_match_set_name_tps = _coconut_match_temp_3[1]  #441 (line in Coconut source)
                    if not _coconut_match_kwargs:  #441 (line in Coconut source)
                        _coconut_match_check_0 = True  #441 (line in Coconut source)
            if _coconut_match_check_0:  #441 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #441 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #441 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #441 (line in Coconut source)
                if cls is tuple:  #441 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #441 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)

                    return tuple(  #441 (line in Coconut source)
                        (_variate(gen, type_parts(unalias(tp))) for tp in tps))  #442 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_0 = False  #441 (line in Coconut source)

        if not _coconut_match_check_0:  #444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #444 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #444 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_4[0]  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_0 = True  #444 (line in Coconut source)
            if _coconut_match_check_0:  #444 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #444 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #444 (line in Coconut source)
                if issubclass(cls, FixedInt):  #444 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #444 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                    return _coconut_tail_call_of(cls)(  #444 (line in Coconut source)
                        gen._word64() if cls._bits > 32 else gen._word32())  #445 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_0 = False  #444 (line in Coconut source)

        if not _coconut_match_check_0:  #447 (line in Coconut source)
            if _coconut_match_args_len == 2:  #447 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #447 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #447 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_5[0]  #447 (line in Coconut source)
                    if not _coconut_match_kwargs:  #447 (line in Coconut source)
                        _coconut_match_check_0 = True  #447 (line in Coconut source)
            if _coconut_match_check_0:  #447 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #447 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #447 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"uniform: no Variate instance for {cls.__name__}")  #447 (line in Coconut source)



        if _coconut_match_check_0 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate:', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




def _signed(w: int) -> int:  #450 (line in Coconut source)
    return w - 2**64 if w >= 2**63 else w  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #450 (line in Coconut source)


def _unit_float(w1: int, w2: int) -> float:  #453 (line in Coconut source)
# (both words are signed, and what's below 2^-53 isn't used)
    return ((w1 ^ 2**31) - 2**31) * 2.0**-32 + (0.5 + 2.0**-53) + (w2 & 0xFFFFF) * 2.0**-52  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_float)  #453 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def uniformR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: Gen) -> IO[T.Any]:  #458 (line in Coconut source)
    """
    uniformR :: (Variate a, PrimMonad m) => (a, a) -> Gen (PrimState m) -> m a
    -- between two bounds, including them, except for the first of two floats
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate_in(gen, *bounds))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformR)  #458 (line in Coconut source)


if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _variate_in(gen: Gen, a: T.Any, b: T.Any) -> T.Any:  #466 (line in Coconut source)

        if _coconut.isinstance(a, bool):  #468 (line in Coconut source)
            _coconut_case_a_0 = a  #468 (line in Coconut source)
            return _coconut_case_a_0 if _coconut_case_a_0 == b else bool(gen._word32() & 1)  #468 (line in Coconut source)
        if _coconut.isinstance(a, float):  #469 (line in Coconut source)
            _coconut_case_a_1 = a  #469 (line in Coconut source)
            return _coconut_case_a_1 + (b - _coconut_case_a_1) * _unit_float(  #469 (line in Coconut source)
                gen._word32(), gen._word32())  #470 (line in Coconut source)
        if _coconut.isinstance(a, tuple):  #472 (line in Coconut source)
            _coconut_case_a_2 = a  #472 (line in Coconut source)
            return tuple(  #472 (line in Coconut source)
                (_variate_in(gen, x, y) for x, y in zip(_coconut_case_a_2, b)))  #473 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(FixedInt, _coconut.typing.cast(FixedInt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #475 (line in Coconut source)
        if _coconut.is_instance(a, _coconut_case_instance_0):  #475 (line in Coconut source)
            _coconut_case_a_3 = a  #475 (line in Coconut source)
            return type(_coconut_case_a_3)(  #475 (line in Coconut source)
                _int_in(gen, min(int(_coconut_case_a_3), int(b)), abs(int(_coconut_case_a_3) - int(b)) + 1, _coconut_case_a_3._bits))  #476 (line in Coconut source)
        if _coconut.isinstance(a, int):  #478 (line in Coconut source)
            _coconut_case_a_4 = a  #478 (line in Coconut source)
            return _int_in(gen, min(_coconut_case_a_4, b), abs(_coconut_case_a_4 - b) + 1, 64)  #478 (line in Coconut source)
        return error(f"uniformR: no Variate instance for {type(a).__name__}")  #479 (line in Coconut source)


else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('0 gen, a, b', {"gen": 'Gen', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #467 (line in Coconut source)
    def _variate_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #466 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #466 (line in Coconut source)
        if not _coconut_match_check_1:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #468 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #468 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #468 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #468 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_6  #468 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_8  #468 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, bool):  #468 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7  #468 (line in Coconut source)
                    if not _coconut_match_kwargs:  #468 (line in Coconut source)
                        _coconut_match_check_1 = True  #468 (line in Coconut source)
            if _coconut_match_check_1:  #468 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #468 (line in Coconut source)
                a = _coconut_match_set_name_a  #468 (line in Coconut source)
                b = _coconut_match_set_name_b  #468 (line in Coconut source)

                return a if a == b else bool(gen._word32() & 1)  #468 (line in Coconut source)

        if not _coconut_match_check_1:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #469 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #469 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #469 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_9  #469 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  #469 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, float):  #469 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10  #469 (line in Coconut source)
                    if not _coconut_match_kwargs:  #469 (line in Coconut source)
                        _coconut_match_check_1 = True  #469 (line in Coconut source)
            if _coconut_match_check_1:  #469 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #469 (line in Coconut source)
                a = _coconut_match_set_name_a  #469 (line in Coconut source)
                b = _coconut_match_set_name_b  #469 (line in Coconut source)

                return a + (b - a) * _unit_float(  #469 (line in Coconut source)
                    gen._word32(), gen._word32())  #470 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #472 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #472 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #472 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_12  #472 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_14  #472 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, tuple):  #472 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_1 = True  #472 (line in Coconut source)
            if _coconut_match_check_1:  #472 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #472 (line in Coconut source)
                a = _coconut_match_set_name_a  #472 (line in Coconut source)
                b = _coconut_match_set_name_b  #472 (line in Coconut source)

                return tuple(  #472 (line in Coconut source)
                    (_variate_in(gen, x, y) for x, y in zip(a, b)))  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #475 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #475 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #475 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_15  #475 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_17  #475 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, FixedInt):  #475 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_16  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_match_check_1:  #475 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #475 (line in Coconut source)
                a = _coconut_match_set_name_a  #475 (line in Coconut source)
                b = _coconut_match_set_name_b  #475 (line in Coconut source)

                return _coconut_tail_call_of(type(a))(  #475 (line in Coconut source)
                    _int_in(gen, min(int(a), int(b)), abs(int(a) - int(b)) + 1, a._bits))  #476 (line in Coconut source)

        if not _coconut_match_check_1:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #478 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #478 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #478 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_18  #478 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_20  #478 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, int):  #478 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_19  #478 (line in Coconut source)
                    if not _coconut_match_kwargs:  #478 (line in Coconut source)
                        _coconut_match_check_1 = True  #478 (line in Coconut source)
            if _coconut_match_check_1:  #478 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #478 (line in Coconut source)
                a = _coconut_match_set_name_a  #478 (line in Coconut source)
                b = _coconut_match_set_name_b  #478 (line in Coconut source)

                return _coconut_tail_call_of(_int_in)(gen, min(a, b), abs(a - b) + 1, 64)  #478 (line in Coconut source)

        if not _coconut_match_check_1:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("a" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[1]  #479 (line in Coconut source)
                if not _coconut_match_kwargs:  #479 (line in Coconut source)
                    _coconut_match_check_1 = True  #479 (line in Coconut source)
            if _coconut_match_check_1:  #479 (line in Coconut source)
                a = _coconut_match_set_name_a  #479 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"uniformR: no Variate instance for {type(a).__name__}")  #479 (line in Coconut source)



        if _coconut_match_check_1 is False:  #466 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate_in:', _coconut_match_args, _coconut_match_kwargs)  #466 (line in Coconut source)




@_coconut_tco  #482 (line in Coconut source)
def _int_in(gen: Gen, low: int, size: int, bits: int) -> int:  #482 (line in Coconut source)
    """One of size ints from low on, trying again if a word is above the last multiple of size."""  #483 (line in Coconut source)
    while True:  #482 (line in Coconut source)
        word = gen._word64() if bits > 32 else gen._word32() & (2**bits - 1)  #484 (line in Coconut source)
        if size == 2**bits:  #485 (line in Coconut source)
            return low + word  #486 (line in Coconut source)
        each = (2**bits - 1) // size  #487 (line in Coconut source)
        if word < each * size:  #488 (line in Coconut source)
            return low + word // each  #488 (line in Coconut source)
        try:  #488 (line in Coconut source)
            _coconut_tre_check_0 = _int_in is _coconut_recursive_func_0  #488 (line in Coconut source)
        except _coconut.NameError:  #488 (line in Coconut source)
            _coconut_tre_check_0 = False  #488 (line in Coconut source)
        if _coconut_tre_check_0:  #488 (line in Coconut source)
            continue  #488 (line in Coconut source)
        else:  #488 (line in Coconut source)
            return _coconut_tail_call_of(_int_in)(gen, low, size, bits)  #488 (line in Coconut source)
        return None  #482 (line in Coconut source)


_coconut_recursive_func_0 = _int_in  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_in)  #482 (line in Coconut source)


def uniformVector(gen: T.Any, n: int, tp: T.Any=float) -> T.Any:  #491 (line in Coconut source)
    """
    uniformVector :: (PrimMonad m, StatefulGen g m, Uniform a, Vector v a) => g -> Int -> m (v a)
    """  #494 (line in Coconut source)
    return (fmap)(tuple, uniformListM(n, tp, gen))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformVector)  #491 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #498 (line in Coconut source)

def asGenIO(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_2]]) -> _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_2]]:  #498 (line in Coconut source)
    """
    asGenIO :: (GenIO -> IO a) -> (GenIO -> IO a)
    """  #501 (line in Coconut source)
    return action  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenIO)  #498 (line in Coconut source)


asGenST = asGenIO  #505 (line in Coconut source)


__all__ = [  #508 (line in Coconut source)
    "uniformM",  #509 (line in Coconut source)
    "uniformRM",  #510 (line in Coconut source)
    "Gen",  #511 (line in Coconut source)
    "GenIO",  #512 (line in Coconut source)
    "Seed",  #513 (line in Coconut source)
    "initialize",  #514 (line in Coconut source)
    "create",  #515 (line in Coconut source)
    "toSeed",  #516 (line in Coconut source)
    "fromSeed",  #517 (line in Coconut source)
    "save",  #518 (line in Coconut source)
    "restore",  #519 (line in Coconut source)
    "createSystemSeed",  #520 (line in Coconut source)
    "createSystemRandom",  #521 (line in Coconut source)
    "withSystemRandomST",  #522 (line in Coconut source)
    "withSystemRandom",  #523 (line in Coconut source)
    "uniform",  #524 (line in Coconut source)
    "uniformR",  #525 (line in Coconut source)
    "uniformVector",  #526 (line in Coconut source)
    "asGenIO",  #527 (line in Coconut source)
    "asGenST"]  #528 (line in Coconut source)
