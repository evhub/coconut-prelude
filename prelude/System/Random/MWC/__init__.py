#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb3b16721

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import os as _os  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)
from prelude.util import unalias  #25 (line in Coconut source)
from prelude.Data.Int import FixedInt  #26 (line in Coconut source)
from prelude.Data.Vector import Vector  #27 (line in Coconut source)
from prelude.System.Random.Stateful import uniformListM  #28 (line in Coconut source)
from prelude.System.Random.Stateful import uniformM  #29 (line in Coconut source)
from prelude.System.Random.Stateful import uniformRM  #29 (line in Coconut source)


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
    def __modifyGen__(  #70 (line in Coconut source)
        self,  #71 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]  #72 (line in Coconut source)
        ) -> IO[T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: func(self)[0])  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __thaw__(self, g: Seed) -> IO[Gen]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(restore)(g)  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

GenIO = GenST = Gen  #78 (line in Coconut source)


class Seed(_coconut.NamedTuple("Seed", [("fromSeed", 'Vector[int]')])):  #81 (line in Coconut source)
    """
    newtype Seed = Seed {fromSeed :: Vector Word32}
    -- the state of a generator, which is what save gives
    """  #85 (line in Coconut source)


    #: The words that create starts from.
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('fromSeed',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        fromSeed: Vector[int]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromSeed,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromSeed',))  #81 (line in Coconut source)

_default_seed = (  #89 (line in Coconut source)
    0x7042e8b3,  #90 (line in Coconut source)
    0x06f7f4c5,  #91 (line in Coconut source)
    0x789ea382,  #92 (line in Coconut source)
    0x6fb15ad8,  #93 (line in Coconut source)
    0x54f7a879,  #94 (line in Coconut source)
    0x0474b184,  #95 (line in Coconut source)
    0xb3f8f692,  #96 (line in Coconut source)
    0x4114ea35,  #97 (line in Coconut source)
    0xb6af0230,  #98 (line in Coconut source)
    0xebb457d2,  #99 (line in Coconut source)
    0x47693630,  #100 (line in Coconut source)
    0x15bc0433,  #101 (line in Coconut source)
    0x2e1e5b18,  #102 (line in Coconut source)
    0xbe91129c,  #103 (line in Coconut source)
    0xcc0815a0,  #104 (line in Coconut source)
    0xb1260436,  #105 (line in Coconut source)
    0xd6f605b1,  #106 (line in Coconut source)
    0xeaadd777,  #107 (line in Coconut source)
    0x8f59f791,  #108 (line in Coconut source)
    0xe7149ed9,  #109 (line in Coconut source)
    0x72d49dd5,  #110 (line in Coconut source)
    0xd68d9ded,  #111 (line in Coconut source)
    0xe2a13153,  #112 (line in Coconut source)
    0x67648eab,  #113 (line in Coconut source)
    0x48d6a1a1,  #114 (line in Coconut source)
    0xa69ab6d7,  #115 (line in Coconut source)
    0x236f34ec,  #116 (line in Coconut source)
    0x4e717a21,  #117 (line in Coconut source)
    0x9d07553d,  #118 (line in Coconut source)
    0x6683a701,  #119 (line in Coconut source)
    0x19004315,  #120 (line in Coconut source)
    0x7b6429c5,  #121 (line in Coconut source)
    0x84964f99,  #122 (line in Coconut source)
    0x982eb292,  #123 (line in Coconut source)
    0x3a8be83e,  #124 (line in Coconut source)
    0xc1df1845,  #125 (line in Coconut source)
    0x3cf7b527,  #126 (line in Coconut source)
    0xb66a7d3f,  #127 (line in Coconut source)
    0xf93f6838,  #128 (line in Coconut source)
    0x736b1c85,  #129 (line in Coconut source)
    0x5f0825c1,  #130 (line in Coconut source)
    0x37e9904b,  #131 (line in Coconut source)
    0x724cd7b3,  #132 (line in Coconut source)
    0xfdcb7a46,  #133 (line in Coconut source)
    0xfdd39f52,  #134 (line in Coconut source)
    0x715506d5,  #135 (line in Coconut source)
    0xbd1b6637,  #136 (line in Coconut source)
    0xadabc0c0,  #137 (line in Coconut source)
    0x219037fc,  #138 (line in Coconut source)
    0x9d71b317,  #139 (line in Coconut source)
    0x3bec717b,  #140 (line in Coconut source)
    0xd4501d20,  #141 (line in Coconut source)
    0xd95ea1c9,  #142 (line in Coconut source)
    0xbe717202,  #143 (line in Coconut source)
    0xa254bd61,  #144 (line in Coconut source)
    0xd78a6c5b,  #145 (line in Coconut source)
    0x043a5b16,  #146 (line in Coconut source)
    0x0f447a25,  #147 (line in Coconut source)
    0xf4862a00,  #148 (line in Coconut source)
    0x48a48b75,  #149 (line in Coconut source)
    0x1e580143,  #150 (line in Coconut source)
    0xd5b6a11b,  #151 (line in Coconut source)
    0x6fb5b0a4,  #152 (line in Coconut source)
    0x5aaf27f9,  #153 (line in Coconut source)
    0x668bcd0e,  #154 (line in Coconut source)
    0x3fdf18fd,  #155 (line in Coconut source)
    0x8fdcec4a,  #156 (line in Coconut source)
    0x5255ce87,  #157 (line in Coconut source)
    0xa1b24dbf,  #158 (line in Coconut source)
    0x3ee4c2e1,  #159 (line in Coconut source)
    0x9087eea2,  #160 (line in Coconut source)
    0xa4131b26,  #161 (line in Coconut source)
    0x694531a5,  #162 (line in Coconut source)
    0xa143d867,  #163 (line in Coconut source)
    0xd9f77c03,  #164 (line in Coconut source)
    0xf0085918,  #165 (line in Coconut source)
    0x1e85071c,  #166 (line in Coconut source)
    0x164d1aba,  #167 (line in Coconut source)
    0xe61abab5,  #168 (line in Coconut source)
    0xb8b0c124,  #169 (line in Coconut source)
    0x84899697,  #170 (line in Coconut source)
    0xea022359,  #171 (line in Coconut source)
    0x0cc7fa0c,  #172 (line in Coconut source)
    0xd6499adf,  #173 (line in Coconut source)
    0x746da638,  #174 (line in Coconut source)
    0xd9e5d200,  #175 (line in Coconut source)
    0xefb3360b,  #176 (line in Coconut source)
    0x9426716a,  #177 (line in Coconut source)
    0xabddf8c2,  #178 (line in Coconut source)
    0xdd1ed9e4,  #179 (line in Coconut source)
    0x17e1d567,  #180 (line in Coconut source)
    0xa9a65000,  #181 (line in Coconut source)
    0x2f37dbc5,  #182 (line in Coconut source)
    0x9a4b8fd5,  #183 (line in Coconut source)
    0xaeb22492,  #184 (line in Coconut source)
    0x0ebe8845,  #185 (line in Coconut source)
    0xd89dd090,  #186 (line in Coconut source)
    0xcfbb88c6,  #187 (line in Coconut source)
    0xb1325561,  #188 (line in Coconut source)
    0x6d811d90,  #189 (line in Coconut source)
    0x03aa86f4,  #190 (line in Coconut source)
    0xbddba397,  #191 (line in Coconut source)
    0x0986b9ed,  #192 (line in Coconut source)
    0x6f4cfc69,  #193 (line in Coconut source)
    0xc02b43bc,  #194 (line in Coconut source)
    0xee916274,  #195 (line in Coconut source)
    0xde7d9659,  #196 (line in Coconut source)
    0x7d3afd93,  #197 (line in Coconut source)
    0xf52a7095,  #198 (line in Coconut source)
    0xf21a009c,  #199 (line in Coconut source)
    0xfd3f795e,  #200 (line in Coconut source)
    0x98cef25b,  #201 (line in Coconut source)
    0x6cb3af61,  #202 (line in Coconut source)
    0x6fa0e310,  #203 (line in Coconut source)
    0x0196d036,  #204 (line in Coconut source)
    0xbc198bca,  #205 (line in Coconut source)
    0x15b0412d,  #206 (line in Coconut source)
    0xde454349,  #207 (line in Coconut source)
    0x5719472b,  #208 (line in Coconut source)
    0x8244ebce,  #209 (line in Coconut source)
    0xee61afc6,  #210 (line in Coconut source)
    0xa60c9cb5,  #211 (line in Coconut source)
    0x1f4d1fd0,  #212 (line in Coconut source)
    0xe4fb3059,  #213 (line in Coconut source)
    0xab9ec0f9,  #214 (line in Coconut source)
    0x8d8b0255,  #215 (line in Coconut source)
    0x4e7430bf,  #216 (line in Coconut source)
    0x3a22aa6b,  #217 (line in Coconut source)
    0x27de22d3,  #218 (line in Coconut source)
    0x60c4b6e6,  #219 (line in Coconut source)
    0x0cf61eb3,  #220 (line in Coconut source)
    0x469a87df,  #221 (line in Coconut source)
    0xa4da1388,  #222 (line in Coconut source)
    0xf650f6aa,  #223 (line in Coconut source)
    0x3db87d68,  #224 (line in Coconut source)
    0xcdb6964c,  #225 (line in Coconut source)
    0xb2649b6c,  #226 (line in Coconut source)
    0x6a880fa9,  #227 (line in Coconut source)
    0x1b0c845b,  #228 (line in Coconut source)
    0xe0af2f28,  #229 (line in Coconut source)
    0xfc1d5da9,  #230 (line in Coconut source)
    0xf64878a6,  #231 (line in Coconut source)
    0x667ca525,  #232 (line in Coconut source)
    0x2114b1ce,  #233 (line in Coconut source)
    0x2d119ae3,  #234 (line in Coconut source)
    0x8d29d3bf,  #235 (line in Coconut source)
    0x1a1b4922,  #236 (line in Coconut source)
    0x3132980e,  #237 (line in Coconut source)
    0xd59e4385,  #238 (line in Coconut source)
    0x4dbd49b8,  #239 (line in Coconut source)
    0x2de0bb05,  #240 (line in Coconut source)
    0xd6c96598,  #241 (line in Coconut source)
    0xb4c527c3,  #242 (line in Coconut source)
    0xb5562afc,  #243 (line in Coconut source)
    0x61eeb602,  #244 (line in Coconut source)
    0x05aa192a,  #245 (line in Coconut source)
    0x7d127e77,  #246 (line in Coconut source)
    0xc719222d,  #247 (line in Coconut source)
    0xde7cf8db,  #248 (line in Coconut source)
    0x2de439b8,  #249 (line in Coconut source)
    0x250b5f1a,  #250 (line in Coconut source)
    0xd7b21053,  #251 (line in Coconut source)
    0xef6c14a1,  #252 (line in Coconut source)
    0x2041f80f,  #253 (line in Coconut source)
    0xc287332e,  #254 (line in Coconut source)
    0xbb1dbfd3,  #255 (line in Coconut source)
    0x783bb979,  #256 (line in Coconut source)
    0x9a2e6327,  #257 (line in Coconut source)
    0x6eb03027,  #258 (line in Coconut source)
    0x0225fa2f,  #259 (line in Coconut source)
    0xa319bc89,  #260 (line in Coconut source)
    0x864112d4,  #261 (line in Coconut source)
    0xfe990445,  #262 (line in Coconut source)
    0xe5e2e07c,  #263 (line in Coconut source)
    0xf7c6acb8,  #264 (line in Coconut source)
    0x1bc92142,  #265 (line in Coconut source)
    0x12e9b40e,  #266 (line in Coconut source)
    0x2979282d,  #267 (line in Coconut source)
    0x05278e70,  #268 (line in Coconut source)
    0xe160ba4c,  #269 (line in Coconut source)
    0xc1de0909,  #270 (line in Coconut source)
    0x458b9bf4,  #271 (line in Coconut source)
    0xbfce9c94,  #272 (line in Coconut source)
    0xa276f72a,  #273 (line in Coconut source)
    0x8441597d,  #274 (line in Coconut source)
    0x67adc2da,  #275 (line in Coconut source)
    0x6162b854,  #276 (line in Coconut source)
    0x7f9b2f4a,  #277 (line in Coconut source)
    0x0d995b6b,  #278 (line in Coconut source)
    0x193b643d,  #279 (line in Coconut source)
    0x399362b3,  #280 (line in Coconut source)
    0x8b653a4b,  #281 (line in Coconut source)
    0x1028d2db,  #282 (line in Coconut source)
    0x2b3df842,  #283 (line in Coconut source)
    0x6eecafaf,  #284 (line in Coconut source)
    0x261667e9,  #285 (line in Coconut source)
    0x9c7e8cda,  #286 (line in Coconut source)
    0x46063eab,  #287 (line in Coconut source)
    0x7ce7a3a1,  #288 (line in Coconut source)
    0xadc899c9,  #289 (line in Coconut source)
    0x017291c4,  #290 (line in Coconut source)
    0x528d1a93,  #291 (line in Coconut source)
    0x9a1ee498,  #292 (line in Coconut source)
    0xbb7d4d43,  #293 (line in Coconut source)
    0x7837f0ed,  #294 (line in Coconut source)
    0x34a230cc,  #295 (line in Coconut source)
    0x614a628d,  #296 (line in Coconut source)
    0xb03f93b8,  #297 (line in Coconut source)
    0xd72e3b08,  #298 (line in Coconut source)
    0x604c98db,  #299 (line in Coconut source)
    0x3cfacb79,  #300 (line in Coconut source)
    0x8b81646a,  #301 (line in Coconut source)
    0xc0f082fa,  #302 (line in Coconut source)
    0xd1f92388,  #303 (line in Coconut source)
    0xe5a91e39,  #304 (line in Coconut source)
    0xf95c756d,  #305 (line in Coconut source)
    0x1177742f,  #306 (line in Coconut source)
    0xf8819323,  #307 (line in Coconut source)
    0x5c060b80,  #308 (line in Coconut source)
    0x96c1cd8f,  #309 (line in Coconut source)
    0x47d7b440,  #310 (line in Coconut source)
    0xbbb84197,  #311 (line in Coconut source)
    0x35f749cc,  #312 (line in Coconut source)
    0x95b0e132,  #313 (line in Coconut source)
    0x8d90ad54,  #314 (line in Coconut source)
    0x5c3f9423,  #315 (line in Coconut source)
    0x4994005b,  #316 (line in Coconut source)
    0xb58f53b9,  #317 (line in Coconut source)
    0x32df7348,  #318 (line in Coconut source)
    0x60f61c29,  #319 (line in Coconut source)
    0x9eae2f32,  #320 (line in Coconut source)
    0x85a3d398,  #321 (line in Coconut source)
    0x3b995dd4,  #322 (line in Coconut source)
    0x94c5e460,  #323 (line in Coconut source)
    0x8e54b9f3,  #324 (line in Coconut source)
    0x87bc6e2a,  #325 (line in Coconut source)
    0x90bbf1ea,  #326 (line in Coconut source)
    0x55d44719,  #327 (line in Coconut source)
    0x2cbbfe6e,  #328 (line in Coconut source)
    0x439d82f0,  #329 (line in Coconut source)
    0x4eb3782d,  #330 (line in Coconut source)
    0xc3f1e669,  #331 (line in Coconut source)
    0x61ff8d9e,  #332 (line in Coconut source)
    0x0909238d,  #333 (line in Coconut source)
    0xef406165,  #334 (line in Coconut source)
    0x09c1d762,  #335 (line in Coconut source)
    0x705d184f,  #336 (line in Coconut source)
    0x188f2cc4,  #337 (line in Coconut source)
    0x9c5aa12a,  #338 (line in Coconut source)
    0xc7a5d70e,  #339 (line in Coconut source)
    0xbc78cb1b,  #340 (line in Coconut source)
    0x1d26ae62,  #341 (line in Coconut source)
    0x23f96ae3,  #342 (line in Coconut source)
    0xd456bf32,  #343 (line in Coconut source)
    0xe4654f55,  #344 (line in Coconut source)
    0x31462bd8)  #345 (line in Coconut source)


def _expand(seed: _coconut.typing.Sequence[int]) -> Vector[int]:  #349 (line in Coconut source)
    """A generator's whole state, from any number of words."""  #350 (line in Coconut source)
    if len(seed) == 258:  #351 (line in Coconut source)
        return (*seed[:256], seed[_index] & 255, seed[_carry] % _multiplier)  #352 (line in Coconut source)
    words = (  #353 (line in Coconut source)
        seed[i] if i < len(seed)  #354 (line in Coconut source)
        else default ^ seed[i % len(seed)] if seed  #355 (line in Coconut source)
        else default  #356 (line in Coconut source)
        for i, default in enumerate(_default_seed))  #357 (line in Coconut source)
    return (*words, 255, 362436)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #349 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def initialize(seed: _coconut.typing.Sequence[int]) -> IO[Gen]:  #362 (line in Coconut source)
    """
    initialize :: (PrimMonad m, Vector v Word32) => v Word32 -> m (Gen (PrimState m))
    -- from 256 random words, preferably, or fewer, or a saved Seed's 258
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(_expand(seed)))  #367 (line in Coconut source)


#: create :: PrimMonad m => m (Gen (PrimState m))
#: -- a generator that always starts the same
if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #362 (line in Coconut source)


create: IO[Gen] = initialize(())  #372 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #372 (line in Coconut source)


def toSeed(words: _coconut.typing.Sequence[int]) -> Seed:  #375 (line in Coconut source)
    """
    toSeed :: Vector v Word32 => v Word32 -> Seed
    """  #378 (line in Coconut source)
    return Seed(_expand(words))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #375 (line in Coconut source)


def fromSeed(seed: Seed) -> Vector[int]:  #382 (line in Coconut source)
    """
    fromSeed :: Seed -> Vector Word32
    """  #385 (line in Coconut source)
    return seed.fromSeed  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def save(gen: Gen) -> IO[Seed]:  #389 (line in Coconut source)
    """
    save :: PrimMonad m => Gen (PrimState m) -> m Seed
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Seed(tuple(gen._state)))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(save)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def restore(seed: Seed) -> IO[Gen]:  #396 (line in Coconut source)
    """
    restore :: PrimMonad m => Seed -> m (Gen (PrimState m))
    -- a new generator that goes on from where another was
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(seed.fromSeed))  #401 (line in Coconut source)


#: createSystemSeed :: IO Seed
#: -- from the operating system's randomness
if not TYPE_CHECKING: _coconut_lazy_annotate_def(restore)  #396 (line in Coconut source)


createSystemSeed: IO[Seed] = IO(  #406 (line in Coconut source)
    lambda: toSeed(  #407 (line in Coconut source)
        [int.from_bytes(word, "little") for word in zip(*[iter(_os.urandom(1024)),] * 4)]))  #408 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #406 (line in Coconut source)

#: createSystemRandom :: IO GenIO
#: -- this is slow, so make a generator once and use it from then on
createSystemRandom: IO[Gen] = (bind)(createSystemSeed, restore)  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def withSystemRandomST(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #417 (line in Coconut source)
    """
    withSystemRandomST :: (forall s. Gen s -> ST s a) -> IO a
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(createSystemRandom.__bind__)(action)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemRandomST)  #417 (line in Coconut source)


withSystemRandom = withSystemRandomST  #424 (line in Coconut source)


# Uniformly distributed values:


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def uniform(tp: TypeForm[_coconut_typevar_A_1], gen: Gen) -> IO[_coconut_typevar_A_1]:  #430 (line in Coconut source)
    """
    uniform :: (Variate a, PrimMonad m) => Gen (PrimState m) -> m a
    -- a value of type tp: any Int, a float that's more than 0 and at most 1, a
    --  bool, one of Data.Int's or Data.Word's types, or a tuple of those
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate(gen, type_parts(unalias(tp))))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #430 (line in Coconut source)


if TYPE_CHECKING:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    def _variate(gen: Gen, parts: (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])) -> T.Any:  #439 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #439 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #439 (line in Coconut source)
                pass  #439 (line in Coconut source)
            else:  #439 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #439 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #441 (line in Coconut source)
        _coconut_case_item_0 = parts  #441 (line in Coconut source)
        if _coconut.bool():  #441 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #441 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #441 (line in Coconut source)
            _coconut_case_cls_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #441 (line in Coconut source)
            if _coconut_case_cls_0 is bool:  #441 (line in Coconut source)
                return bool(gen._word32() & 1)  #441 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #442 (line in Coconut source)
        _coconut_case_item_1 = parts  #442 (line in Coconut source)
        if _coconut.bool():  #442 (line in Coconut source)
            _coconut_case_cls_1 = _coconut_sentinel  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #442 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #442 (line in Coconut source)
            if _coconut_case_cls_1 is float:  #442 (line in Coconut source)
                return _unit_float(gen._word32(), gen._word32())  #442 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #443 (line in Coconut source)
        _coconut_case_item_2 = parts  #443 (line in Coconut source)
        if _coconut.bool():  #443 (line in Coconut source)
            _coconut_case_cls_2 = _coconut_sentinel  #443 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #443 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #443 (line in Coconut source)
            if _coconut_case_cls_2 is int:  #443 (line in Coconut source)
                return _signed(gen._word64())  #443 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #444 (line in Coconut source)
        _coconut_case_item_3 = parts  #444 (line in Coconut source)
        if _coconut.bool():  #444 (line in Coconut source)
            _coconut_case_cls_3 = _coconut_sentinel  #444 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #444 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #444 (line in Coconut source)
            tps = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            if _coconut_case_cls_3 is tuple:  #444 (line in Coconut source)
                return tuple(  #444 (line in Coconut source)
                    (_variate(gen, type_parts(unalias(tp))) for tp in tps))  #445 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #447 (line in Coconut source)
        _coconut_case_item_4 = parts  #447 (line in Coconut source)
        if _coconut.bool():  #447 (line in Coconut source)
            _coconut_case_cls_4 = _coconut_sentinel  #447 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #447 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #447 (line in Coconut source)
            if issubclass(_coconut_case_cls_4, FixedInt):  #447 (line in Coconut source)
                return _coconut_case_cls_4(gen._word64() if _coconut_case_cls_4._bits > 32 else gen._word32())  #448 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #450 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #450 (line in Coconut source)
            _coconut_case_cls_5 = _coconut_sentinel  #450 (line in Coconut source)
            return error(f"uniform: no Variate instance for {_coconut_case_cls_5.__name__}")  #450 (line in Coconut source)


        raise _coconut.NotImplementedError  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    @_coconut_match_params('2 gen, parts', {"gen": 'Gen', "parts": '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])', "return": 'T.Any'})  #439 (line in Coconut source)
    def _variate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        if not _coconut_match_check_0:  #441 (line in Coconut source)
            if not TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #441 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #441 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_args[0]  #441 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #441 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #441 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_0[0]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_0 = True  #441 (line in Coconut source)
                if _coconut_match_check_0:  #441 (line in Coconut source)
                    gen = _coconut_match_set_name_gen  #441 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #441 (line in Coconut source)
                    if cls is bool:  #441 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #441 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(gen, (cls, _) if cls is bool)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)

                        return bool(gen._word32() & 1)  #441 (line in Coconut source)
                    else:  #441 (line in Coconut source)
                        _coconut_match_check_0 = False  #441 (line in Coconut source)
                        if not TYPE_CHECKING:  #441 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #441 (line in Coconut source)

        if not _coconut_match_check_0:  #442 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #442 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #442 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_args[0]  #442 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #442 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #442 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_1[0]  #442 (line in Coconut source)
                        if not _coconut_match_kwargs:  #442 (line in Coconut source)
                            _coconut_match_check_0 = True  #442 (line in Coconut source)
                if _coconut_match_check_0:  #442 (line in Coconut source)
                    gen = _coconut_match_set_name_gen  #442 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #442 (line in Coconut source)
                    if cls is float:  #442 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #442 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(gen, (cls, _) if cls is float)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)

                        return _coconut_tail_call_of(_unit_float)(gen._word32(), gen._word32())  #442 (line in Coconut source)
                    else:  #442 (line in Coconut source)
                        _coconut_match_check_0 = False  #442 (line in Coconut source)
                        if not TYPE_CHECKING:  #442 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #442 (line in Coconut source)

        if not _coconut_match_check_0:  #443 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #443 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #443 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_args[0]  #443 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #443 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #443 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_2[0]  #443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #443 (line in Coconut source)
                            _coconut_match_check_0 = True  #443 (line in Coconut source)
                if _coconut_match_check_0:  #443 (line in Coconut source)
                    gen = _coconut_match_set_name_gen  #443 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #443 (line in Coconut source)
                    if cls is int:  #443 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #443 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(gen, (cls, _) if cls is int)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #443 (line in Coconut source)

                        return _coconut_tail_call_of(_signed)(gen._word64())  #443 (line in Coconut source)
                    else:  #443 (line in Coconut source)
                        _coconut_match_check_0 = False  #443 (line in Coconut source)
                        if not TYPE_CHECKING:  #443 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #443 (line in Coconut source)

        if not _coconut_match_check_0:  #444 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #444 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_args[0]  #444 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #444 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #444 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_3[0]  #444 (line in Coconut source)
                        _coconut_match_set_name_tps = _coconut_match_temp_3[1]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_0 = True  #444 (line in Coconut source)
                if _coconut_match_check_0:  #444 (line in Coconut source)
                    gen = _coconut_match_set_name_gen  #444 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #444 (line in Coconut source)
                    tps = _coconut_match_set_name_tps  #444 (line in Coconut source)
                    if cls is tuple:  #444 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #444 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(gen, (cls, tps) if cls is tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                        return tuple(  #444 (line in Coconut source)
                            (_variate(gen, type_parts(unalias(tp))) for tp in tps))  #445 (line in Coconut source)
                    else:  #444 (line in Coconut source)
                        _coconut_match_check_0 = False  #444 (line in Coconut source)
                        if not TYPE_CHECKING:  #444 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #444 (line in Coconut source)

        if not _coconut_match_check_0:  #447 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #447 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #447 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_args[0]  #447 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #447 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #447 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_4[0]  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_0 = True  #447 (line in Coconut source)
                if _coconut_match_check_0:  #447 (line in Coconut source)
                    gen = _coconut_match_set_name_gen  #447 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #447 (line in Coconut source)
                    if issubclass(cls, FixedInt):  #447 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #447 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(gen, (cls, _) if issubclass(cls, FixedInt))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)

                        return _coconut_tail_call_of(cls)(  #447 (line in Coconut source)
                            gen._word64() if cls._bits > 32 else gen._word32())  #448 (line in Coconut source)
                    else:  #447 (line in Coconut source)
                        _coconut_match_check_0 = False  #447 (line in Coconut source)
                        if not TYPE_CHECKING:  #447 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #447 (line in Coconut source)

        if not _coconut_match_check_0:  #450 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #450 (line in Coconut source)
                if _coconut_match_args_len == 2:  #450 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #450 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #450 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_5[0]  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_0 = True  #450 (line in Coconut source)
                if _coconut_match_check_0:  #450 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #450 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #450 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (cls, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"uniform: no Variate instance for {cls.__name__}")  #450 (line in Coconut source)



        if _coconut_match_check_0 is False:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)




def _signed(w: int) -> int:  #453 (line in Coconut source)
    return w - 2**64 if w >= 2**63 else w  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #453 (line in Coconut source)


def _unit_float(w1: int, w2: int) -> float:  #456 (line in Coconut source)
    # (both words are signed, and what's below 2^-53 isn't used)
    return ((w1 ^ 2**31) - 2**31) * 2.0**-32 + (0.5 + 2.0**-53) + (w2 & 0xFFFFF) * 2.0**-52  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_float)  #456 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def uniformR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: Gen) -> IO[T.Any]:  #461 (line in Coconut source)
    """
    uniformR :: (Variate a, PrimMonad m) => (a, a) -> Gen (PrimState m) -> m a
    -- between two bounds, including them, except for the first of two floats
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate_in(gen, *bounds))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformR)  #461 (line in Coconut source)


if TYPE_CHECKING:  #469 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    def _variate_in(gen: Gen, a: T.Any, b: T.Any) -> T.Any:  #469 (line in Coconut source)

        if _coconut.isinstance(a, bool):  #471 (line in Coconut source)
            _coconut_case_a_0 = a  #471 (line in Coconut source)
            return _coconut_case_a_0 if _coconut_case_a_0 == b else bool(gen._word32() & 1)  #471 (line in Coconut source)
        if _coconut.isinstance(a, float):  #472 (line in Coconut source)
            _coconut_case_a_1 = a  #472 (line in Coconut source)
            return _coconut_case_a_1 + (b - _coconut_case_a_1) * _unit_float(  #472 (line in Coconut source)
                gen._word32(), gen._word32())  #473 (line in Coconut source)
        if _coconut.isinstance(a, tuple):  #475 (line in Coconut source)
            _coconut_case_a_2 = a  #475 (line in Coconut source)
            return tuple(  #475 (line in Coconut source)
                (_variate_in(gen, x, y) for x, y in zip(_coconut_case_a_2, b)))  #476 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(FixedInt, _coconut.typing.cast(FixedInt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #478 (line in Coconut source)
        if _coconut.is_instance(a, _coconut_case_instance_0):  #478 (line in Coconut source)
            _coconut_case_a_3 = a  #478 (line in Coconut source)
            return type(_coconut_case_a_3)(  #478 (line in Coconut source)
                _int_in(gen, min(int(_coconut_case_a_3), int(b)), abs(int(_coconut_case_a_3) - int(b)) + 1, _coconut_case_a_3._bits))  #479 (line in Coconut source)
        if _coconut.isinstance(a, int):  #481 (line in Coconut source)
            _coconut_case_a_4 = a  #481 (line in Coconut source)
            return _int_in(gen, min(_coconut_case_a_4, b), abs(_coconut_case_a_4 - b) + 1, 64)  #481 (line in Coconut source)
        return error(f"uniformR: no Variate instance for {type(a).__name__}")  #482 (line in Coconut source)


else:  #469 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    @_coconut_match_params('0 gen, a, b', {"gen": 'Gen', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #469 (line in Coconut source)
    def _variate_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #469 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #469 (line in Coconut source)
        if not _coconut_match_check_1:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #471 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #471 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #471 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_6  #471 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_8  #471 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, bool):  #471 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7  #471 (line in Coconut source)
                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                        _coconut_match_check_1 = True  #471 (line in Coconut source)
            if _coconut_match_check_1:  #471 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #471 (line in Coconut source)
                a = _coconut_match_set_name_a  #471 (line in Coconut source)
                b = _coconut_match_set_name_b  #471 (line in Coconut source)

                return a if a == b else bool(gen._word32() & 1)  #471 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #472 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #472 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #472 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_9  #472 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  #472 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, float):  #472 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_1 = True  #472 (line in Coconut source)
            if _coconut_match_check_1:  #472 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #472 (line in Coconut source)
                a = _coconut_match_set_name_a  #472 (line in Coconut source)
                b = _coconut_match_set_name_b  #472 (line in Coconut source)

                return a + (b - a) * _unit_float(  #472 (line in Coconut source)
                    gen._word32(), gen._word32())  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #475 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #475 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #475 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_12  #475 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_14  #475 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, tuple):  #475 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_match_check_1:  #475 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #475 (line in Coconut source)
                a = _coconut_match_set_name_a  #475 (line in Coconut source)
                b = _coconut_match_set_name_b  #475 (line in Coconut source)

                return tuple(  #475 (line in Coconut source)
                    (_variate_in(gen, x, y) for x, y in zip(a, b)))  #476 (line in Coconut source)

        if not _coconut_match_check_1:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #478 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #478 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #478 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_15  #478 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_17  #478 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, FixedInt):  #478 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_16  #478 (line in Coconut source)
                    if not _coconut_match_kwargs:  #478 (line in Coconut source)
                        _coconut_match_check_1 = True  #478 (line in Coconut source)
            if _coconut_match_check_1:  #478 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #478 (line in Coconut source)
                a = _coconut_match_set_name_a  #478 (line in Coconut source)
                b = _coconut_match_set_name_b  #478 (line in Coconut source)

                return _coconut_tail_call_of(type(a))(  #478 (line in Coconut source)
                    _int_in(gen, min(int(a), int(b)), abs(int(a) - int(b)) + 1, a._bits))  #479 (line in Coconut source)

        if not _coconut_match_check_1:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #481 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #481 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #481 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_18  #481 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_20  #481 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_19, int):  #481 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_19  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_1 = True  #481 (line in Coconut source)
            if _coconut_match_check_1:  #481 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #481 (line in Coconut source)
                a = _coconut_match_set_name_a  #481 (line in Coconut source)
                b = _coconut_match_set_name_b  #481 (line in Coconut source)

                return _coconut_tail_call_of(_int_in)(gen, min(a, b), abs(a - b) + 1, 64)  #481 (line in Coconut source)

        if not _coconut_match_check_1:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("a" not in _coconut_match_kwargs):  #482 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[1]  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_1 = True  #482 (line in Coconut source)
            if _coconut_match_check_1:  #482 (line in Coconut source)
                a = _coconut_match_set_name_a  #482 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"uniformR: no Variate instance for {type(a).__name__}")  #482 (line in Coconut source)



        if _coconut_match_check_1 is False:  #469 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate_in', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)




@_coconut_tco  #485 (line in Coconut source)
def _int_in(gen: Gen, low: int, size: int, bits: int) -> int:  #485 (line in Coconut source)
    """One of size ints from low on, trying again if a word is above the last multiple of size."""  #486 (line in Coconut source)
    while True:  #485 (line in Coconut source)
        word = gen._word64() if bits > 32 else gen._word32() & (2**bits - 1)  #487 (line in Coconut source)
        if size == 2**bits:  #488 (line in Coconut source)
            return low + word  #489 (line in Coconut source)
        each = (2**bits - 1) // size  #490 (line in Coconut source)
        if word < each * size:  #491 (line in Coconut source)
            return low + word // each  #491 (line in Coconut source)
        try:  #491 (line in Coconut source)
            _coconut_tre_check_0 = _int_in is _coconut_recursive_func_0  #491 (line in Coconut source)
        except _coconut.NameError:  #491 (line in Coconut source)
            _coconut_tre_check_0 = False  #491 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #491 (line in Coconut source)
            continue  #491 (line in Coconut source)
        else:  #491 (line in Coconut source)
            return _coconut_tail_call_of(_int_in)(gen, low, size, bits)  #491 (line in Coconut source)
        return None  #485 (line in Coconut source)


_coconut_recursive_func_0 = _int_in  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_in)  #485 (line in Coconut source)


def uniformVector(gen: T.Any, n: int, tp: T.Any=float) -> T.Any:  #494 (line in Coconut source)
    """
    uniformVector :: (PrimMonad m, StatefulGen g m, Uniform a, Vector v a) => g -> Int -> m (v a)
    """  #497 (line in Coconut source)
    return (fmap)(tuple, uniformListM(n, tp, gen))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformVector)  #494 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #501 (line in Coconut source)

def asGenIO(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_2]]) -> _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_2]]:  #501 (line in Coconut source)
    """
    asGenIO :: (GenIO -> IO a) -> (GenIO -> IO a)
    """  #504 (line in Coconut source)
    return action  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenIO)  #501 (line in Coconut source)


asGenST = asGenIO  #508 (line in Coconut source)


__all__ = [  #511 (line in Coconut source)
    "uniformM",  #512 (line in Coconut source)
    "uniformRM",  #513 (line in Coconut source)
    "Gen",  #514 (line in Coconut source)
    "GenIO",  #515 (line in Coconut source)
    "Seed",  #516 (line in Coconut source)
    "initialize",  #517 (line in Coconut source)
    "create",  #518 (line in Coconut source)
    "toSeed",  #519 (line in Coconut source)
    "fromSeed",  #520 (line in Coconut source)
    "save",  #521 (line in Coconut source)
    "restore",  #522 (line in Coconut source)
    "createSystemSeed",  #523 (line in Coconut source)
    "createSystemRandom",  #524 (line in Coconut source)
    "withSystemRandomST",  #525 (line in Coconut source)
    "withSystemRandom",  #526 (line in Coconut source)
    "uniform",  #527 (line in Coconut source)
    "uniformR",  #528 (line in Coconut source)
    "uniformVector",  #529 (line in Coconut source)
    "asGenIO",  #530 (line in Coconut source)
    "asGenST"]  #531 (line in Coconut source)
