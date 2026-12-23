#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf00e279

# Compiled with Coconut version 3.4.0-post_dev22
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev22', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import type_parts  #24 (line in Coconut source)
from prelude.util import unalias  #24 (line in Coconut source)
from prelude.Data.Int import FixedInt  #25 (line in Coconut source)
from prelude.Data.Vector import Vector  #26 (line in Coconut source)
from prelude.System.Random.Stateful import uniformListM  #27 (line in Coconut source)
from prelude.System.Random.Stateful import uniformM  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.System.Random.Stateful import uniformRM  # NOQA (re-exported)  #28 (line in Coconut source)


_low32 = 2**32 - 1  #31 (line in Coconut source)

#: Where a generator's state, after its 256 words, has the index of the last
#: one that was used, and the carry.
_index, _carry = 256, 257  #35 (line in Coconut source)

_multiplier = 1540315826  #37 (line in Coconut source)


class Gen():  #40 (line in Coconut source)
    """
    data Gen s
    -- a mutable generator. Use it from one thread at a time.
    """  #44 (line in Coconut source)
    __slots__ = ("_state",)  #45 (line in Coconut source)

    def __init__(self, state: _coconut.typing.Iterable[int]) -> None:  #47 (line in Coconut source)
        self._state: T.List[int] = list(state)  #48 (line in Coconut source)


    def _word32(self) -> int:  #50 (line in Coconut source)
        """The next number, changing the generator."""  #51 (line in Coconut source)
        state = self._state  #52 (line in Coconut source)
        i = (state[_index] + 1) & 255  #53 (line in Coconut source)
        t = _multiplier * state[i] + state[_carry]  #54 (line in Coconut source)
        high = t >> 32  #55 (line in Coconut source)
        x = ((t & _low32) + high) & _low32  #56 (line in Coconut source)
# (what's carried over from adding the carry)
        word, carry = ((x + 1) & _low32, high + 1) if x < high else (x, high)  #58 (line in Coconut source)
        state[i], state[_index], state[_carry] = word, i, carry  # NOQA (the generator is mutable)  #59 (line in Coconut source)
        return word  #60 (line in Coconut source)


    def _word64(self) -> int:  #62 (line in Coconut source)
        return (self._word32() << 32) | self._word32()  #62 (line in Coconut source)

# As a generator of System.Random's, for the functions that __modifyGen__
#  is given:


    def __genWord64__(self) -> (_coconut.typing.Tuple[int, Gen]):  #67 (line in Coconut source)
        return (self._word64(), self)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> IO[T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: func(self)[0])  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __thaw__(self, g: Seed) -> IO[Gen]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(restore)(g)  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #71 (line in Coconut source)

GenIO = GenST = Gen  #74 (line in Coconut source)


class Seed(_coconut.typing.NamedTuple("Seed", [("fromSeed", 'Vector[int]')])):  #77 (line in Coconut source)
    """
    newtype Seed = Seed {fromSeed :: Vector Word32}
    -- the state of a generator, which is what save gives
    """  #81 (line in Coconut source)


#: The words that create starts from.
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('fromSeed',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        fromSeed: Vector[int]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromSeed,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromSeed',))  #77 (line in Coconut source)

_default_seed = (  #85 (line in Coconut source)
    0x7042e8b3, 0x06f7f4c5, 0x789ea382, 0x6fb15ad8, 0x54f7a879, 0x0474b184, 0xb3f8f692, 0x4114ea35,  #86 (line in Coconut source)
    0xb6af0230, 0xebb457d2, 0x47693630, 0x15bc0433, 0x2e1e5b18, 0xbe91129c, 0xcc0815a0, 0xb1260436,  #87 (line in Coconut source)
    0xd6f605b1, 0xeaadd777, 0x8f59f791, 0xe7149ed9, 0x72d49dd5, 0xd68d9ded, 0xe2a13153, 0x67648eab,  #88 (line in Coconut source)
    0x48d6a1a1, 0xa69ab6d7, 0x236f34ec, 0x4e717a21, 0x9d07553d, 0x6683a701, 0x19004315, 0x7b6429c5,  #89 (line in Coconut source)
    0x84964f99, 0x982eb292, 0x3a8be83e, 0xc1df1845, 0x3cf7b527, 0xb66a7d3f, 0xf93f6838, 0x736b1c85,  #90 (line in Coconut source)
    0x5f0825c1, 0x37e9904b, 0x724cd7b3, 0xfdcb7a46, 0xfdd39f52, 0x715506d5, 0xbd1b6637, 0xadabc0c0,  #91 (line in Coconut source)
    0x219037fc, 0x9d71b317, 0x3bec717b, 0xd4501d20, 0xd95ea1c9, 0xbe717202, 0xa254bd61, 0xd78a6c5b,  #92 (line in Coconut source)
    0x043a5b16, 0x0f447a25, 0xf4862a00, 0x48a48b75, 0x1e580143, 0xd5b6a11b, 0x6fb5b0a4, 0x5aaf27f9,  #93 (line in Coconut source)
    0x668bcd0e, 0x3fdf18fd, 0x8fdcec4a, 0x5255ce87, 0xa1b24dbf, 0x3ee4c2e1, 0x9087eea2, 0xa4131b26,  #94 (line in Coconut source)
    0x694531a5, 0xa143d867, 0xd9f77c03, 0xf0085918, 0x1e85071c, 0x164d1aba, 0xe61abab5, 0xb8b0c124,  #95 (line in Coconut source)
    0x84899697, 0xea022359, 0x0cc7fa0c, 0xd6499adf, 0x746da638, 0xd9e5d200, 0xefb3360b, 0x9426716a,  #96 (line in Coconut source)
    0xabddf8c2, 0xdd1ed9e4, 0x17e1d567, 0xa9a65000, 0x2f37dbc5, 0x9a4b8fd5, 0xaeb22492, 0x0ebe8845,  #97 (line in Coconut source)
    0xd89dd090, 0xcfbb88c6, 0xb1325561, 0x6d811d90, 0x03aa86f4, 0xbddba397, 0x0986b9ed, 0x6f4cfc69,  #98 (line in Coconut source)
    0xc02b43bc, 0xee916274, 0xde7d9659, 0x7d3afd93, 0xf52a7095, 0xf21a009c, 0xfd3f795e, 0x98cef25b,  #99 (line in Coconut source)
    0x6cb3af61, 0x6fa0e310, 0x0196d036, 0xbc198bca, 0x15b0412d, 0xde454349, 0x5719472b, 0x8244ebce,  #100 (line in Coconut source)
    0xee61afc6, 0xa60c9cb5, 0x1f4d1fd0, 0xe4fb3059, 0xab9ec0f9, 0x8d8b0255, 0x4e7430bf, 0x3a22aa6b,  #101 (line in Coconut source)
    0x27de22d3, 0x60c4b6e6, 0x0cf61eb3, 0x469a87df, 0xa4da1388, 0xf650f6aa, 0x3db87d68, 0xcdb6964c,  #102 (line in Coconut source)
    0xb2649b6c, 0x6a880fa9, 0x1b0c845b, 0xe0af2f28, 0xfc1d5da9, 0xf64878a6, 0x667ca525, 0x2114b1ce,  #103 (line in Coconut source)
    0x2d119ae3, 0x8d29d3bf, 0x1a1b4922, 0x3132980e, 0xd59e4385, 0x4dbd49b8, 0x2de0bb05, 0xd6c96598,  #104 (line in Coconut source)
    0xb4c527c3, 0xb5562afc, 0x61eeb602, 0x05aa192a, 0x7d127e77, 0xc719222d, 0xde7cf8db, 0x2de439b8,  #105 (line in Coconut source)
    0x250b5f1a, 0xd7b21053, 0xef6c14a1, 0x2041f80f, 0xc287332e, 0xbb1dbfd3, 0x783bb979, 0x9a2e6327,  #106 (line in Coconut source)
    0x6eb03027, 0x0225fa2f, 0xa319bc89, 0x864112d4, 0xfe990445, 0xe5e2e07c, 0xf7c6acb8, 0x1bc92142,  #107 (line in Coconut source)
    0x12e9b40e, 0x2979282d, 0x05278e70, 0xe160ba4c, 0xc1de0909, 0x458b9bf4, 0xbfce9c94, 0xa276f72a,  #108 (line in Coconut source)
    0x8441597d, 0x67adc2da, 0x6162b854, 0x7f9b2f4a, 0x0d995b6b, 0x193b643d, 0x399362b3, 0x8b653a4b,  #109 (line in Coconut source)
    0x1028d2db, 0x2b3df842, 0x6eecafaf, 0x261667e9, 0x9c7e8cda, 0x46063eab, 0x7ce7a3a1, 0xadc899c9,  #110 (line in Coconut source)
    0x017291c4, 0x528d1a93, 0x9a1ee498, 0xbb7d4d43, 0x7837f0ed, 0x34a230cc, 0x614a628d, 0xb03f93b8,  #111 (line in Coconut source)
    0xd72e3b08, 0x604c98db, 0x3cfacb79, 0x8b81646a, 0xc0f082fa, 0xd1f92388, 0xe5a91e39, 0xf95c756d,  #112 (line in Coconut source)
    0x1177742f, 0xf8819323, 0x5c060b80, 0x96c1cd8f, 0x47d7b440, 0xbbb84197, 0x35f749cc, 0x95b0e132,  #113 (line in Coconut source)
    0x8d90ad54, 0x5c3f9423, 0x4994005b, 0xb58f53b9, 0x32df7348, 0x60f61c29, 0x9eae2f32, 0x85a3d398,  #114 (line in Coconut source)
    0x3b995dd4, 0x94c5e460, 0x8e54b9f3, 0x87bc6e2a, 0x90bbf1ea, 0x55d44719, 0x2cbbfe6e, 0x439d82f0,  #115 (line in Coconut source)
    0x4eb3782d, 0xc3f1e669, 0x61ff8d9e, 0x0909238d, 0xef406165, 0x09c1d762, 0x705d184f, 0x188f2cc4,  #116 (line in Coconut source)
    0x9c5aa12a, 0xc7a5d70e, 0xbc78cb1b, 0x1d26ae62, 0x23f96ae3, 0xd456bf32, 0xe4654f55, 0x31462bd8)  #117 (line in Coconut source)


def _expand(seed: _coconut.typing.Sequence[int]) -> Vector[int]:  #121 (line in Coconut source)
    """A generator's whole state, from any number of words."""  #122 (line in Coconut source)
    if len(seed) == 258:  #123 (line in Coconut source)
        return (*seed[:256], seed[_index] & 255, seed[_carry] % _multiplier)  #124 (line in Coconut source)
    words = (  #125 (line in Coconut source)
        seed[i] if i < len(seed)  #126 (line in Coconut source)
        else default ^ seed[i % len(seed)] if seed  #127 (line in Coconut source)
        else default  #128 (line in Coconut source)
        for i, default in enumerate(_default_seed))  #129 (line in Coconut source)
    return (*words, 255, 362436)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #121 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def initialize(seed: _coconut.typing.Sequence[int]) -> IO[Gen]:  #134 (line in Coconut source)
    """
    initialize :: (PrimMonad m, Vector v Word32) => v Word32 -> m (Gen (PrimState m))
    -- from 256 random words, preferably, or fewer, or a saved Seed's 258
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(_expand(seed)))  #139 (line in Coconut source)


#: create :: PrimMonad m => m (Gen (PrimState m))
#: -- a generator that always starts the same
if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #134 (line in Coconut source)


create: IO[Gen] = initialize(())  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


def toSeed(words: _coconut.typing.Sequence[int]) -> Seed:  #147 (line in Coconut source)
    """
    toSeed :: Vector v Word32 => v Word32 -> Seed
    """  #150 (line in Coconut source)
    return Seed(_expand(words))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeed)  #147 (line in Coconut source)


def fromSeed(seed: Seed) -> Vector[int]:  #154 (line in Coconut source)
    """
    fromSeed :: Seed -> Vector Word32
    """  #157 (line in Coconut source)
    return seed.fromSeed  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def save(gen: Gen) -> IO[Seed]:  #161 (line in Coconut source)
    """
    save :: PrimMonad m => Gen (PrimState m) -> m Seed
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Seed(tuple(gen._state)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(save)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def restore(seed: Seed) -> IO[Gen]:  #168 (line in Coconut source)
    """
    restore :: PrimMonad m => Seed -> m (Gen (PrimState m))
    -- a new generator that goes on from where another was
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Gen(seed.fromSeed))  #173 (line in Coconut source)


#: createSystemSeed :: IO Seed
#: -- from the operating system's randomness
if not TYPE_CHECKING: _coconut_lazy_annotate_def(restore)  #168 (line in Coconut source)


createSystemSeed: IO[Seed] = IO(  #178 (line in Coconut source)
    lambda: toSeed([int.from_bytes(word, "little") for word in zip(*[iter(_os.urandom(1024)),] * 4)]))  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)

#: createSystemRandom :: IO GenIO
#: -- this is slow, so make a generator once and use it from then on
createSystemRandom: IO[Gen] = (bind)(createSystemSeed, restore)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def withSystemRandomST(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #187 (line in Coconut source)
    """
    withSystemRandomST :: (forall s. Gen s -> ST s a) -> IO a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(createSystemRandom.__bind__)(action)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemRandomST)  #187 (line in Coconut source)


withSystemRandom = withSystemRandomST  #194 (line in Coconut source)


# Uniformly distributed values:


@_coconut_tco  #200 (line in Coconut source)
def uniform(tp: T.Any, gen: Gen) -> IO[T.Any]:  #200 (line in Coconut source)
    """
    uniform :: (Variate a, PrimMonad m) => Gen (PrimState m) -> m a
    -- a value of type tp: any Int, a float that's more than 0 and at most 1, a
    --  bool, one of Data.Int's or Data.Word's types, or a tuple of those
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate(gen, type_parts(unalias(tp))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #200 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _variate(gen: Gen, parts: (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])) -> T.Any:  #209 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(gen: Gen, parts: (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])) -> None:  #209 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #209 (line in Coconut source)
            pass  #209 (line in Coconut source)
        else:  #209 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #209 (line in Coconut source)

else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('2 gen, parts', {"gen": 'Gen', "parts": '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])', "return": 'T.Any'})  #210 (line in Coconut source)
    def _variate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #211 (line in Coconut source)
                gen = _coconut_sentinel  #211 (line in Coconut source)
                cls = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #211 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_0[0]  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #211 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #211 (line in Coconut source)
                if cls is bool:  #211 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #211 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)

                    return bool(gen._word32() & 1)  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut_match_check_0 = False  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #212 (line in Coconut source)
                gen = _coconut_sentinel  #212 (line in Coconut source)
                cls = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #212 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #212 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_1[0]  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #212 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #212 (line in Coconut source)
                if cls is float:  #212 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #212 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)

                    return _coconut_tail_call_of(_unit_float)(gen._word32(), gen._word32())  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_0 = False  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #213 (line in Coconut source)
                gen = _coconut_sentinel  #213 (line in Coconut source)
                cls = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #213 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #213 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_2[0]  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #213 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #213 (line in Coconut source)
                if cls is int:  #213 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #213 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                    return _coconut_tail_call_of(_signed)(gen._word64())  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_0 = False  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_sentinel  #214 (line in Coconut source)
                gen = _coconut_sentinel  #214 (line in Coconut source)
                cls = _coconut_sentinel  #214 (line in Coconut source)
                tps = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #214 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #214 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_3[0]  #214 (line in Coconut source)
                    _coconut_match_set_name_tps = _coconut_match_temp_3[1]  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #214 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #214 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #214 (line in Coconut source)
                if cls is tuple:  #214 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #214 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)

                    return tuple((_variate(gen, type_parts(unalias(tp))) for tp in tps))  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_0 = False  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #215 (line in Coconut source)
                gen = _coconut_sentinel  #215 (line in Coconut source)
                cls = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("gen" not in _coconut_match_kwargs):  #215 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #215 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_4[0]  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #215 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #215 (line in Coconut source)
                if issubclass(cls, FixedInt):  #215 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #215 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                    return _coconut_tail_call_of(cls)(gen._word64() if cls._bits > 32 else gen._word32())  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_0 = False  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #216 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #216 (line in Coconut source)
                cls = _coconut_sentinel  #216 (line in Coconut source)
            if _coconut_match_args_len == 2:  #216 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #216 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #216 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_5[0]  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #216 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #216 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _variate:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"uniform: no Variate instance for {cls.__name__}")  #216 (line in Coconut source)



        if _coconut_match_check_0 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate:', _coconut_match_args)  #209 (line in Coconut source)




def _signed(w: int) -> int:  #219 (line in Coconut source)
    return w - 2**64 if w >= 2**63 else w  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #219 (line in Coconut source)


def _unit_float(w1: int, w2: int) -> float:  #222 (line in Coconut source)
# (both words are signed, and what's below 2^-53 isn't used)
    return ((w1 ^ 2**31) - 2**31) * 2.0**-32 + (0.5 + 2.0**-53) + (w2 & 0xFFFFF) * 2.0**-52  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_float)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def uniformR(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: Gen) -> IO[T.Any]:  #227 (line in Coconut source)
    """
    uniformR :: (Variate a, PrimMonad m) => (a, a) -> Gen (PrimState m) -> m a
    -- between two bounds, including them, except for the first of two floats
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _variate_in(gen, *bounds))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformR)  #227 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _variate_in(gen: Gen, a: T.Any, b: T.Any) -> T.Any:  #235 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('0 gen, a, b', {"gen": 'Gen', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #236 (line in Coconut source)
    def _variate_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #235 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #237 (line in Coconut source)
                gen = _coconut_sentinel  #237 (line in Coconut source)
                a = _coconut_sentinel  #237 (line in Coconut source)
                b = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #237 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #237 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #237 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, bool):  #237 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_6  #237 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7  #237 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_8  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #237 (line in Coconut source)
                a = _coconut_match_set_name_a  #237 (line in Coconut source)
                b = _coconut_match_set_name_b  #237 (line in Coconut source)

                return a if a == b else bool(gen._word32() & 1)  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #238 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #238 (line in Coconut source)
                gen = _coconut_sentinel  #238 (line in Coconut source)
                a = _coconut_sentinel  #238 (line in Coconut source)
                b = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #238 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #238 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #238 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, float):  #238 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_9  #238 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10  #238 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_11  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #238 (line in Coconut source)
                a = _coconut_match_set_name_a  #238 (line in Coconut source)
                b = _coconut_match_set_name_b  #238 (line in Coconut source)

                return a + (b - a) * _unit_float(gen._word32(), gen._word32())  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #239 (line in Coconut source)
                gen = _coconut_sentinel  #239 (line in Coconut source)
                a = _coconut_sentinel  #239 (line in Coconut source)
                b = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #239 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #239 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #239 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, tuple):  #239 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_12  #239 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #239 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_14  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #239 (line in Coconut source)
                a = _coconut_match_set_name_a  #239 (line in Coconut source)
                b = _coconut_match_set_name_b  #239 (line in Coconut source)

                return tuple((_variate_in(gen, x, y) for x, y in zip(a, b)))  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #240 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #240 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #240 (line in Coconut source)
                gen = _coconut_sentinel  #240 (line in Coconut source)
                a = _coconut_sentinel  #240 (line in Coconut source)
                b = _coconut_sentinel  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #240 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #240 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #240 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, FixedInt):  #240 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_15  #240 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_16  #240 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_17  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #240 (line in Coconut source)
                a = _coconut_match_set_name_a  #240 (line in Coconut source)
                b = _coconut_match_set_name_b  #240 (line in Coconut source)

                return _coconut_tail_call_of(type(a))(  #240 (line in Coconut source)
                    _int_in(gen, min(int(a), int(b)), abs(int(a) - int(b)) + 1, a._bits))  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #243 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_sentinel  #243 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #243 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #243 (line in Coconut source)
                gen = _coconut_sentinel  #243 (line in Coconut source)
                a = _coconut_sentinel  #243 (line in Coconut source)
                b = _coconut_sentinel  #243 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #243 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #243 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #243 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, int):  #243 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_18  #243 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_19  #243 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_20  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #243 (line in Coconut source)
                a = _coconut_match_set_name_a  #243 (line in Coconut source)
                b = _coconut_match_set_name_b  #243 (line in Coconut source)

                return _coconut_tail_call_of(_int_in)(gen, min(a, b), abs(a - b) + 1, 64)  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #244 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #244 (line in Coconut source)
                a = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("a" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[1]  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                a = _coconut_match_set_name_a  #244 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"uniformR: no Variate instance for {type(a).__name__}")  #244 (line in Coconut source)



        if _coconut_match_check_1 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variate_in:', _coconut_match_args)  #235 (line in Coconut source)




@_coconut_tco  #247 (line in Coconut source)
def _int_in(gen: Gen, low: int, size: int, bits: int) -> int:  #247 (line in Coconut source)
    """One of size ints from low on, trying again if a word is above the last multiple of size."""  #248 (line in Coconut source)
    while True:  #247 (line in Coconut source)
        word = gen._word64() if bits > 32 else gen._word32() & (2**bits - 1)  #249 (line in Coconut source)
        if size == 2**bits:  #250 (line in Coconut source)
            return low + word  #251 (line in Coconut source)
        each = (2**bits - 1) // size  #252 (line in Coconut source)
        if word < each * size:  #253 (line in Coconut source)
            return low + word // each  #253 (line in Coconut source)
        try:  #253 (line in Coconut source)
            _coconut_tre_check_0 = _int_in is _coconut_recursive_func_0  #253 (line in Coconut source)
        except _coconut.NameError:  #253 (line in Coconut source)
            _coconut_tre_check_0 = False  #253 (line in Coconut source)
        if _coconut_tre_check_0:  #253 (line in Coconut source)
            continue  #253 (line in Coconut source)
        else:  #253 (line in Coconut source)
            return _coconut_tail_call_of(_int_in)(gen, low, size, bits)  #253 (line in Coconut source)
        return None  #247 (line in Coconut source)


_coconut_recursive_func_0 = _int_in  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_in)  #247 (line in Coconut source)


def uniformVector(gen: T.Any, n: int, tp: T.Any=float) -> T.Any:  #256 (line in Coconut source)
    """
    uniformVector :: (PrimMonad m, StatefulGen g m, Uniform a, Vector v a) => g -> Int -> m (v a)
    """  #259 (line in Coconut source)
    return (fmap)(tuple, uniformListM(n, tp, gen))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformVector)  #256 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #263 (line in Coconut source)

def asGenIO(action: _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_1]]) -> _coconut.typing.Callable[[Gen], IO[_coconut_typevar_A_1]]:  #263 (line in Coconut source)
    """
    asGenIO :: (GenIO -> IO a) -> (GenIO -> IO a)
    """  #266 (line in Coconut source)
    return action  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenIO)  #263 (line in Coconut source)


asGenST = asGenIO  #270 (line in Coconut source)


__all__ = [  #273 (line in Coconut source)
    "uniformM",  #274 (line in Coconut source)
    "uniformRM",  #275 (line in Coconut source)
    "Gen",  #276 (line in Coconut source)
    "GenIO",  #277 (line in Coconut source)
    "Seed",  #278 (line in Coconut source)
    "initialize",  #279 (line in Coconut source)
    "create",  #280 (line in Coconut source)
    "toSeed",  #281 (line in Coconut source)
    "fromSeed",  #282 (line in Coconut source)
    "save",  #283 (line in Coconut source)
    "restore",  #284 (line in Coconut source)
    "createSystemSeed",  #285 (line in Coconut source)
    "createSystemRandom",  #286 (line in Coconut source)
    "withSystemRandomST",  #287 (line in Coconut source)
    "withSystemRandom",  #288 (line in Coconut source)
    "uniform",  #289 (line in Coconut source)
    "uniformR",  #290 (line in Coconut source)
    "uniformVector",  #291 (line in Coconut source)
    "asGenIO",  #292 (line in Coconut source)
    "asGenST"]  #293 (line in Coconut source)
