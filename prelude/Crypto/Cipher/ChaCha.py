#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e56d872

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Crypto/Cipher/ChaCha.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Cipher.ChaCha (the crypton package): the ChaCha stream cipher, whose stream
of random-looking bytes is xored with a message, both to encrypt and to decrypt it.

    state = initialize(20, key, nonce)
    encrypted, rest = combine(state, message)
    combine(state, encrypted)[0] == message

Never use a nonce twice with the same key. Nothing here tells whether a message was
changed: Crypto.Cipher.ChaChaPoly1305 does.

Python's ints add and shift as many numbers at once as fit in them, so each of the
words of ChaCha's state is an int with that word of every block, 64 bits apart.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import struct as _struct  #16 (line in Coconut source)

from prelude.base.types import error  #18 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #19 (line in Coconut source)
from prelude.Data.ByteArray import convert  #19 (line in Coconut source)
from prelude.Data.ByteArray import xor  #19 (line in Coconut source)


class State(_coconut.NamedTuple("State", [("rounds", 'int'), ("words", '_coconut.typing.Sequence[int]'), ("left", 'bytes')])):  #22 (line in Coconut source)
    """
    data State
    -- what there is to encrypt with next, which doesn't change: each step makes a
    --  new one. left is what hasn't been used of the last block
    """  #27 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('rounds', 'words', 'left')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        rounds: int  #22 (line in Coconut source)
        words: _coconut.typing.Sequence[int]  #22 (line in Coconut source)
        left: bytes  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rounds, words, left,) = _coconut.data_field_getters(3)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __repr__(self) -> str:  #29 (line in Coconut source)
        return "<State>"  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rounds', 'words', 'left'))  #29 (line in Coconut source)

def initialize(rounds: int, key: ByteArrayAccess, nonce: ByteArrayAccess) -> State:  #32 (line in Coconut source)
    """
    initialize :: (ByteArrayAccess key, ByteArrayAccess nonce) => Int -> key -> nonce -> State
    -- with 8, 12, or 20 rounds, a key of 16 or 32 bytes, and a nonce of 8 or 12
    """  #36 (line in Coconut source)
    k, n = convert(key), convert(nonce)  #37 (line in Coconut source)
    if len(k) not in (16, 32):  #38 (line in Coconut source)
        error("ChaCha: key length should be 128 or 256 bits")  #39 (line in Coconut source)
    if len(n) not in (8, 12):  #40 (line in Coconut source)
        error("ChaCha: nonce length should be 64 or 96 bits")  #41 (line in Coconut source)
    if rounds not in (8, 12, 20):  #42 (line in Coconut source)
        error("ChaCha: rounds should be 8, 12 or 20")  #43 (line in Coconut source)
    return State(rounds, _words(k, n.rjust(16, b"\0")), b"")  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #32 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def initializeX(rounds: int, key: ByteArrayAccess, nonce: ByteArrayAccess) -> State:  #47 (line in Coconut source)
    """
    initializeX :: (ByteArrayAccess key, ByteArrayAccess nonce) => Int -> key -> nonce -> State
    -- XChaCha, whose nonces are 24 bytes long, so that random ones never repeat
    """  #51 (line in Coconut source)
    k, n = convert(key), convert(nonce)  #52 (line in Coconut source)
    if len(k) != 32:  #53 (line in Coconut source)
        error("XChaCha: key length should be 256 bits")  #54 (line in Coconut source)
    if len(n) != 24:  #55 (line in Coconut source)
        error("XChaCha: nonce length should be 192 bits")  #56 (line in Coconut source)
    if rounds not in (8, 12, 20):  #57 (line in Coconut source)
        error("XChaCha: rounds should be 8, 12 or 20")  #58 (line in Coconut source)
    mixed = _mix(rounds, 1, _words(k, n[:16]))  #59 (line in Coconut source)
    return _coconut_tail_call_of(initialize)(rounds, _struct.pack("<8I", *mixed[:4], *mixed[12:]), n[16:])  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initializeX)  #47 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _words(key: bytes, rest: bytes) -> _coconut.typing.Sequence[int]:  #63 (line in Coconut source)
    """ChaCha's state, whose last words are the counter and the nonce."""  #64 (line in Coconut source)
    _coconut_where_constant_0 = f"expand {len(key)}-byte k".encode()  #68 (line in Coconut source)


    if len(  #65 (line in Coconut source)
        key  #66 (line in Coconut source)
        ) == 32:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_struct.unpack)("<16I", _coconut_where_constant_0 + key.ljust(32, b"\0") + rest)  #65 (line in Coconut source)
    return _coconut_tail_call_of(_struct.unpack)("<16I", _coconut_where_constant_0 + key * 2 + rest)  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #63 (line in Coconut source)


def combine(state: State, b: ByteArrayAccess) -> (_coconut.typing.Tuple[bytes, State]):  #71 (line in Coconut source)
    """
    combine :: ByteArray ba => State -> ba -> (ba, State)
    -- encrypts or decrypts, and gives what to go on with too
    """  #75 (line in Coconut source)
    _coconut_where_message_0 = convert(b)  #77 (line in Coconut source)
    _coconut_where_stream_0, _coconut_where_after_0 = generate(state, len(_coconut_where_message_0))  #78 (line in Coconut source)


    return (xor(_coconut_where_message_0, _coconut_where_stream_0), _coconut_where_after_0)  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine)  #71 (line in Coconut source)


def generate(state: State, n: int) -> (_coconut.typing.Tuple[bytes, State]):  #81 (line in Coconut source)
    """
    generate :: ByteArray ba => State -> Int -> (ba, State)
    -- the next bytes of the stream
    """  #85 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #87 (line in Coconut source)
    _coconut_where_blocks_0 = max(-((len(state.left) - _coconut_where_size_0) // 64), 0)  #88 (line in Coconut source)
    _coconut_where_stream_1 = state.left + _stream(state.rounds, _coconut_where_blocks_0, state.words)  #89 (line in Coconut source)
    _coconut_where_words_0 = _counting(getCounter64(state) + _coconut_where_blocks_0, state.words)  #90 (line in Coconut source)


    return (_coconut_where_stream_1[:_coconut_where_size_0], state._replace(words=_coconut_where_words_0, left=_coconut_where_stream_1[_coconut_where_size_0:]))  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #81 (line in Coconut source)


def getCounter64(state: State) -> int:  #93 (line in Coconut source)
    """
    getCounter64 :: ChaChaState a => a -> Word64
    -- how many blocks there have been (with a nonce of 12 bytes, 4 of those are in
    --  the upper half)
    """  #98 (line in Coconut source)
    return state.words[12] | state.words[13] << 32  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCounter64)  #93 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def setCounter64(n: int, state: State) -> State:  #102 (line in Coconut source)
    """
    setCounter64 :: ChaChaState a => Word64 -> a -> a
    -- what's left of a block that has been started is still used first
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(words=_counting(n, state.words))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCounter64)  #102 (line in Coconut source)


def getCounter32(state: State) -> int:  #110 (line in Coconut source)
    """
    getCounter32 :: ChaChaState a => a -> Word32
    """  #113 (line in Coconut source)
    return state.words[12]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCounter32)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def setCounter32(n: int, state: State) -> State:  #117 (line in Coconut source)
    """
    setCounter32 :: ChaChaState a => Word32 -> a -> a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(words=(*state.words[:12], n % 2**32, *state.words[13:]))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCounter32)  #117 (line in Coconut source)


def _counting(n: int, words: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #124 (line in Coconut source)
    return (*words[:12],  #125 (line in Coconut source)
        n % 2**32,  #126 (line in Coconut source)
        n >> 32 & 0xFFFFFFFF,  #127 (line in Coconut source)
        *words[14:])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counting)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _stream(rounds: int, blocks: int, words: _coconut.typing.Sequence[int]) -> bytes:  #132 (line in Coconut source)
    """Some blocks of the stream."""  #133 (line in Coconut source)
    if blocks == 0:  #134 (line in Coconut source)
        return b""  #135 (line in Coconut source)
    ones = int.from_bytes(b"\1\0\0\0\0\0\0\0" * blocks, "little")  #136 (line in Coconut source)
    _coconut_where_first_0 = words[12] | words[13] << 32  #138 (line in Coconut source)
    counters = range(_coconut_where_first_0, _coconut_where_first_0 + blocks)  #137 (line in Coconut source)

    lanes = [  #139 (line in Coconut source)
        *(word * ones for word in words[:12]),  #140 (line in Coconut source)
        _lanes([n & 0xFFFFFFFF for n in counters]),  #141 (line in Coconut source)
        _lanes([n >> 32 & 0xFFFFFFFF for n in counters]),  #142 (line in Coconut source)
        *(word * ones for word in words[14:])]  #143 (line in Coconut source)
    mask = 0xFFFFFFFF * ones  #145 (line in Coconut source)
    sums = [  #146 (line in Coconut source)
        (a + b) & mask for a, b in zip(_mix(rounds, blocks, lanes), lanes)]  #147 (line in Coconut source)
    # Two words at a time, as numbers of 64 bits, and then block by block.
    pairs = [  #150 (line in Coconut source)
        memoryview((low | high << 32).to_bytes(8 * blocks, "little")).cast("Q")  #151 (line in Coconut source)
        for low, high in zip(sums[::2], sums[1::2])]  #152 (line in Coconut source)
    return _coconut_tail_call_of(_struct.pack)(f"={8 * blocks}Q", *flatten(zip(*pairs)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream)  #132 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _lanes(ns: _coconut.typing.Sequence[int]) -> int:  #157 (line in Coconut source)
    return _coconut_tail_call_of((int.from_bytes))(_struct.pack(f"<{len(ns)}Q", *ns), "little")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lanes)  #157 (line in Coconut source)


def _mix(rounds: int, blocks: int, words: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #162 (line in Coconut source)
    """What the rounds make of the state's words, for that many blocks at once."""  #163 (line in Coconut source)
    mask = int.from_bytes(b"\xff\xff\xff\xff\0\0\0\0" * blocks, "little")  #164 (line in Coconut source)

    def turned(n: int, by: int) -> int:  #166 (line in Coconut source)
        return (n << by | n >> 32 - by) & mask  #166 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(turned, None, lambda: {"int": lambda: int})  #166 (line in Coconut source)


    def quarter(a: int, b: int, c: int, d: int) -> (_coconut.typing.Tuple[int, int, int, int]):  #168 (line in Coconut source)
        a1 = (a + b) & mask  #169 (line in Coconut source)
        d1 = turned(d ^ a1, 16)  #170 (line in Coconut source)
        c1 = (c + d1) & mask  #171 (line in Coconut source)
        b1 = turned(b ^ c1, 12)  #172 (line in Coconut source)
        a2 = (a1 + b1) & mask  #173 (line in Coconut source)
        d2 = turned(d1 ^ a2, 8)  #174 (line in Coconut source)
        c2 = (c1 + d2) & mask  #175 (line in Coconut source)
        return a2, turned(b1 ^ c2, 7), c2, d2  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(quarter, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #168 (line in Coconut source)


    def double(ws: _coconut.typing.Sequence[int], _: int) -> _coconut.typing.Sequence[int]:  #178 (line in Coconut source)
        # Down the columns, and then along the diagonals.
        a, b, c, d = zip(*map(quarter, ws[:4], ws[4:8], ws[8:12], ws[12:]))  #180 (line in Coconut source)
        e, f, g, h = zip(  #181 (line in Coconut source)
            *map(quarter, a, b[1:] + b[:1], c[2:] + c[:2], d[3:] + d[:3]))  #182 (line in Coconut source)
        return (*e, *f[3:], *f[:3], *g[2:], *g[:2], *h[1:], *h[:1])  #184 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(double, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #178 (line in Coconut source)


    return reduce(double, range(rounds // 2), words)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix)  #162 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "State",  #190 (line in Coconut source)
    "combine",  #191 (line in Coconut source)
    "generate",  #192 (line in Coconut source)
    "getCounter32",  #193 (line in Coconut source)
    "getCounter64",  #194 (line in Coconut source)
    "initialize",  #195 (line in Coconut source)
    "initializeX",  #196 (line in Coconut source)
    "setCounter32",  #197 (line in Coconut source)
    "setCounter64"]  #198 (line in Coconut source)
