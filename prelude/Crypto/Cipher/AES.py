#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c6c8a3a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Crypto/Cipher/AES.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Cipher.AES (the crypton package): the AES cipher, with keys of 16, 24, or
32 bytes. See Crypto.Cipher.Types for how to use it.

    key = throwCryptoError(cipherInit(AES128, bytes(16)))
    ecbEncrypt(key, bytes(16)).hex() == "66e94bd4ef8a2c3b884cfa59ca342b2e"

Any number of blocks are encrypted at once: the first bytes of all of them are one
int, the second bytes another, and so on, and a whole int goes through the S-box
by way of bytes.translate. That takes as long for a few blocks as for hundreds, so
a few (as modes that have to wait for the last block encrypt) go through tables of
what rounds do to each byte instead.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import itertools as _itertools  #15 (line in Coconut source)
import struct as _struct  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.Crypto.Cipher.Types import BlockCipher128  #19 (line in Coconut source)
from prelude.Crypto.Cipher.Types import KeySizeFixed  #19 (line in Coconut source)
from prelude.Crypto.Cipher.Types import KeySizeSpecifier  #19 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_KeySizeInvalid  #24 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #24 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #24 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #24 (line in Coconut source)
from prelude.Data.ByteArray import xor  #30 (line in Coconut source)


# The field with 256 elements, and what bytes turn into:


def _double(x: int) -> int:  #36 (line in Coconut source)
    return (x << 1) ^ (0x11b * (x >> 7))  #36 (line in Coconut source)


#: The powers of 3, which are all of the elements but 0.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double)  #36 (line in Coconut source)


_powers = (tuple)(_coconut_iter_getitem(iterate(lambda x: x ^ _double(x), 1), _coconut.slice(None, 255)))  #40 (line in Coconut source)

_logarithms = {x: i for i, x in enumerate(_powers)}  #42 (line in Coconut source)


def _times(x: int, y: int) -> int:  #45 (line in Coconut source)
    return _powers[(_logarithms[x] + _logarithms[y]) % 255] if x and y else 0  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #45 (line in Coconut source)


def _substituted(x: int) -> int:  #49 (line in Coconut source)
    _coconut_where_inverse_0 = _powers[-_logarithms[x] % 255] if x else 0  #51 (line in Coconut source)
    _coconut_where_bits_0 = reduce((_coconut.operator.xor), [_coconut_where_inverse_0 << i for i in range(5)])  #52 (line in Coconut source)


    return (_coconut_where_bits_0 ^ _coconut_where_bits_0 >> 8) & 0xff ^ 0x63  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_substituted)  #49 (line in Coconut source)


_sbox = bytes(map(_substituted, range(256)))  #55 (line in Coconut source)
_sbox_doubled = bytes(map(_double, _sbox))  #56 (line in Coconut source)
_inverse_sbox = bytes(map(_sbox.index, range(256)))  #57 (line in Coconut source)
_inverse_sbox_times = [  #58 (line in Coconut source)
    bytes((_times(n, x) for x in _inverse_sbox)) for n in (14, 11, 13, 9)]  #59 (line in Coconut source)


# Keys:


if TYPE_CHECKING:  #66 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '_coconut.typing.Sequence[int]')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '_coconut.typing.Sequence[int]', _coconut.globals())  #66 (line in Coconut source)



def _round_keys(key: bytes) -> _coconut.typing.Sequence[_Key]:  #69 (line in Coconut source)
    """The 16 bytes that are added before the first round, and after each."""  #70 (line in Coconut source)
    _coconut_where_size_0 = len(key) // 4  #72 (line in Coconut source)
    _coconut_where_constants_0 = iterate(_double, 1)  #73 (line in Coconut source)
    _coconut_where_mixed_0 = lambda i, word: (  #74 (line in Coconut source)
        _xor_first(_coconut_iter_getitem(_coconut_where_constants_0, i // _coconut_where_size_0 - 1), (word[1:] + word[:1]).translate(_sbox))  #75 (line in Coconut source)
        if i % _coconut_where_size_0 == 0  #76 (line in Coconut source)
        else word.translate(_sbox)  #77 (line in Coconut source)
        if _coconut_where_size_0 > 6 and i % _coconut_where_size_0 == 4  #78 (line in Coconut source)
        else word)  #79 (line in Coconut source)
    _coconut_where_grown_0 = lambda ws, i: (*ws, bytes(map((_coconut.operator.xor), ws[-_coconut_where_size_0], _coconut_where_mixed_0(i, ws[-1]))))  #81 (line in Coconut source)
    _coconut_where_words_0 = reduce(  #82 (line in Coconut source)
        _coconut_where_grown_0,  #83 (line in Coconut source)
        range(_coconut_where_size_0, 4 * (_coconut_where_size_0 + 7)),  #84 (line in Coconut source)
        tuple(_coconut.map(bytes, groupsof(4, key))))  #85 (line in Coconut source)


    return (list)(groupsof(16, _itertools.chain.from_iterable(_coconut_where_words_0)))  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_keys)  #69 (line in Coconut source)


def _xor_first(x: int, word: bytes) -> bytes:  #89 (line in Coconut source)
    return bytes([word[0] ^ x,]) + word[1:]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xor_first)  #89 (line in Coconut source)


def _unmixed(key: _Key) -> _Key:  #92 (line in Coconut source)
    """A round's key, for when it's added after the columns are unmixed."""  #93 (line in Coconut source)
    return [  #94 (line in Coconut source)
        reduce(  #95 (line in Coconut source)
            (_coconut.operator.xor), [  #96 (line in Coconut source)
                _times(n, key[i - i % 4 + (i + j) % 4])  #98 (line in Coconut source)
                for j, n in enumerate((14, 11, 13, 9))])  #99 (line in Coconut source)
        for i in range(16)]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmixed)  #92 (line in Coconut source)


class AES(_coconut.NamedTuple("AES", [("encrypting", '_coconut.typing.Sequence[_Key]'), ("decrypting", '_coconut.typing.Sequence[_Key]'), ("words", '_coconut.typing.Sequence[_Key]')]), BlockCipher128):  #106 (line in Coconut source)
    """
    An AES cipher, which has each round's key, and those for encrypting as words too. AES128, AES192, and AES256 are those
    with keys of a certain size.
    """  #110 (line in Coconut source)

    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('encrypting', 'decrypting', 'words')  #106 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        encrypting: _coconut.typing.Sequence[_Key]  #106 (line in Coconut source)
        decrypting: _coconut.typing.Sequence[_Key]  #106 (line in Coconut source)
        words: _coconut.typing.Sequence[_Key]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encrypting, decrypting, words,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #106 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #106 (line in Coconut source)
        __iter_getitem__ = None  #106 (line in Coconut source)

    def __repr__(self) -> str:  #112 (line in Coconut source)
        return f"<{type(self).__name__}>"  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __ecbEncrypt__(self, b: bytes, /) -> bytes:  #114 (line in Coconut source)
        if len(b) > 16 * _A_FEW:  #116 (line in Coconut source)
            return _coconut_tail_call_of(_encrypt)(self.encrypting, b)  #115 (line in Coconut source)
        return b"".join(  #117 (line in Coconut source)
                (_encrypt_block(self.words, b[i:i + 16]) for i in range(0, len(b), 16)))  #118 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __ecbDecrypt__(self, b: bytes, /) -> bytes:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_decrypt)(self.decrypting, b)  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encrypting', 'decrypting', 'words'))  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def _initialize(tp: type, size: int, key: bytes) -> CryptoFailable[T.Any]:  #125 (line in Coconut source)
    _coconut_where_keys_0 = _round_keys(key) if len(key) == size else []  #136 (line in Coconut source)


    if len(key) == size:  #133 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(  #126 (line in Coconut source)
                tp(  #127 (line in Coconut source)
                    _coconut_where_keys_0, [_coconut_where_keys_0[-1], *map(_unmixed, _coconut_where_keys_0[-2:0:-1]), _coconut_where_keys_0[0]],  #129 (line in Coconut source)
                    list(map(_coconut_base_compose(bytes, (_words.unpack, 0, False)), _coconut_where_keys_0))))  #130 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_KeySizeInvalid())  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_initialize)  #125 (line in Coconut source)


class AES128(AES):  #139 (line in Coconut source)
    """
    AES with a key of 16 bytes
    """  #142 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)

    @staticmethod  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def __cipherInit__(key: bytes) -> CryptoFailable[AES128]:  #146 (line in Coconut source)
        return _coconut_tail_call_of(_initialize)(  #146 (line in Coconut source)
            AES128, 16, key)  #147 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    def __cipherName__() -> str:  #151 (line in Coconut source)
        return "AES128"  #151 (line in Coconut source)


    @staticmethod  #153 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def __cipherKeySize__() -> KeySizeSpecifier:  #154 (line in Coconut source)
        return _coconut_tail_call_of(KeySizeFixed)(16)  #154 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #154 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #154 (line in Coconut source)

class AES192(AES):  #157 (line in Coconut source)
    """
    AES with a key of 24 bytes
    """  #160 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)

    @staticmethod  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def __cipherInit__(key: bytes) -> CryptoFailable[AES192]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_initialize)(  #164 (line in Coconut source)
            AES192, 24, key)  #165 (line in Coconut source)


    @staticmethod  #168 (line in Coconut source)
    def __cipherName__() -> str:  #169 (line in Coconut source)
        return "AES192"  #169 (line in Coconut source)


    @staticmethod  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def __cipherKeySize__() -> KeySizeSpecifier:  #172 (line in Coconut source)
        return _coconut_tail_call_of(KeySizeFixed)(24)  #172 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #172 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #172 (line in Coconut source)

class AES256(AES):  #175 (line in Coconut source)
    """
    AES with a key of 32 bytes
    """  #178 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)

    @staticmethod  #181 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def __cipherInit__(key: bytes) -> CryptoFailable[AES256]:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_initialize)(  #182 (line in Coconut source)
            AES256, 32, key)  #183 (line in Coconut source)


    @staticmethod  #186 (line in Coconut source)
    def __cipherName__() -> str:  #187 (line in Coconut source)
        return "AES256"  #187 (line in Coconut source)


    @staticmethod  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def __cipherKeySize__() -> KeySizeSpecifier:  #190 (line in Coconut source)
        return _coconut_tail_call_of(KeySizeFixed)(32)  #190 (line in Coconut source)


    # A block at a time:


    #: How many blocks are quicker to encrypt one at a time.

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #190 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #190 (line in Coconut source)

_A_FEW = 12  #197 (line in Coconut source)

_words = _struct.Struct(">4I")  #199 (line in Coconut source)

#: What a round makes of a byte, by the row that it's in, as a column of the result.
_columns = [  #202 (line in Coconut source)
    [int.from_bytes(row[-i:] + row[:-i], "big") for row in rows]  #203 (line in Coconut source)
    for rows in [[bytes([_double(s), s, s, s ^ _double(s)]) for s in _sbox],]  #204 (line in Coconut source)
    for i in range(4)]  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _encrypt_block(keys: _coconut.typing.Sequence[_Key], b: bytes) -> bytes:  #209 (line in Coconut source)
    first, second, third, fourth = _columns  #210 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #211 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_match_set_name_d = _coconut.unmatched  #211 (line in Coconut source)
            p = _coconut.unmatched  #211 (line in Coconut source)
            q = _coconut.unmatched  #211 (line in Coconut source)
            r = _coconut.unmatched  #211 (line in Coconut source)
            s = _coconut.unmatched  #211 (line in Coconut source)
            a = _coconut.unmatched  #211 (line in Coconut source)
            b = _coconut.unmatched  #211 (line in Coconut source)
            c = _coconut.unmatched  #211 (line in Coconut source)
            d = _coconut.unmatched  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, q, r, s), (a, b, c, d))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #211 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[1]  #211 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 4)):  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, q, r, s), (a, b, c, d))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 4)):  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, q, r, s), (a, b, c, d))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_match_temp_0[0]  #211 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_match_temp_0[1]  #211 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_0[2]  #211 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_match_temp_0[3]  #211 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_1[0]  #211 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_1[1]  #211 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_1[2]  #211 (line in Coconut source)
        _coconut_match_set_name_d = _coconut_match_temp_1[3]  #211 (line in Coconut source)
        if _coconut_match_kwargs:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, q, r, s), (a, b, c, d))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
        p = _coconut_match_set_name_p  #211 (line in Coconut source)
        q = _coconut_match_set_name_q  #211 (line in Coconut source)
        r = _coconut_match_set_name_r  #211 (line in Coconut source)
        s = _coconut_match_set_name_s  #211 (line in Coconut source)
        a = _coconut_match_set_name_a  #211 (line in Coconut source)
        b = _coconut_match_set_name_b  #211 (line in Coconut source)
        c = _coconut_match_set_name_c  #211 (line in Coconut source)
        d = _coconut_match_set_name_d  #211 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #211 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, q, r, s), (a, b, c, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
        return (first[p >> 24] ^ second[q >> 16 & 255] ^ third[r >> 8 & 255] ^ fourth[  #212 (line in Coconut source)
                s & 255  #213 (line in Coconut source)
            ] ^ a,  #214 (line in Coconut source)
            first[q >> 24] ^ second[r >> 16 & 255] ^ third[s >> 8 & 255] ^ fourth[  #215 (line in Coconut source)
                p & 255  #216 (line in Coconut source)
            ] ^ b,  #217 (line in Coconut source)
            first[r >> 24] ^ second[s >> 16 & 255] ^ third[p >> 8 & 255] ^ fourth[  #218 (line in Coconut source)
                q & 255  #219 (line in Coconut source)
            ] ^ c,  #220 (line in Coconut source)
            first[s >> 24] ^ second[p >> 16 & 255] ^ third[q >> 8 & 255] ^ fourth[  #221 (line in Coconut source)
                r & 255  #222 (line in Coconut source)
            ] ^ d)  #223 (line in Coconut source)

    step = _coconut_lambda_0  #211 (line in Coconut source)
    start = tuple(map((_coconut.operator.xor), _words.unpack(b), keys[0]))  #225 (line in Coconut source)
    state = _words.pack(*reduce(step, keys[1:-1], start)).translate(_sbox)  #226 (line in Coconut source)
    return _coconut_tail_call_of(xor)(bytes((state[i * 5 % 16] for i in range(16))), _words.pack(*keys[-1]))  #227 (line in Coconut source)


# Blocks, as an int for each of a block's 16 bytes, which has that byte of every block:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encrypt_block)  #209 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _int(b: bytes) -> int:  #233 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(b, "little")  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int)  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _encrypt(keys: _coconut.typing.Sequence[_Key], b: bytes) -> bytes:  #236 (line in Coconut source)
    return _coconut_tail_call_of(_run)(keys, 4, _sbox, _mixed, b)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encrypt)  #236 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _decrypt(keys: _coconut.typing.Sequence[_Key], b: bytes) -> bytes:  #239 (line in Coconut source)
    return _coconut_tail_call_of(_run)(keys, -4, _inverse_sbox, _unmixed_columns, b)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrypt)  #239 (line in Coconut source)


def _run(  #243 (line in Coconut source)
    keys: _coconut.typing.Sequence[_Key],  #244 (line in Coconut source)
    shift: int,  #245 (line in Coconut source)
    box: bytes,  #246 (line in Coconut source)
    mix: _coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], _coconut.typing.Sequence[int]],  #247 (line in Coconut source)
    b: bytes  #248 (line in Coconut source)
    ) -> bytes:  #249 (line in Coconut source)
    """
    All of the rounds. A row takes its bytes from shift places further on than the row
    before does, and mix is the S-box and the mixing of columns, which the last round,
    with only the box, doesn't have.
    """  #254 (line in Coconut source)
    _coconut_where_n_0 = len(b) // 16  #256 (line in Coconut source)
    _coconut_where_ones_0 = _int(b"\1" * _coconut_where_n_0)  #257 (line in Coconut source)
    _coconut_where_added_0 = lambda planes, key: [plane ^ (k * _coconut_where_ones_0) for plane, k in zip(planes, key)]  #258 (line in Coconut source)
    _coconut_where_shifted_0 = lambda planes: [  #259 (line in Coconut source)
        planes[(i + shift * (i % 4)) % 16].to_bytes(_coconut_where_n_0, "little") for i in range(16)]  #260 (line in Coconut source)
    _coconut_where_start_0 = _coconut_where_added_0([_int(b[i::16]) for i in range(16)], keys[0])  #262 (line in Coconut source)
    _coconut_where_mixed_1 = reduce(  #263 (line in Coconut source)
        lambda planes, key: _coconut_where_added_0(mix(_coconut_where_shifted_0(planes)), key), keys[1:-1], _coconut_where_start_0)  #264 (line in Coconut source)
    _coconut_where_planes_0 = _coconut_where_added_0([_int(p.translate(box)) for p in _coconut_where_shifted_0(_coconut_where_mixed_1)], keys[-1])  #266 (line in Coconut source)


    return b"".join(map(bytes, zip(*map(_coconut.operator.methodcaller("to_bytes", _coconut_where_n_0, "little"), _coconut_where_planes_0))))  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #243 (line in Coconut source)


def _mixed(planes: _coconut.typing.Sequence[bytes]) -> _coconut.typing.Sequence[int]:  #269 (line in Coconut source)
    """The S-box, and then 2, 3, 1, and 1 times a byte and those below it."""  #270 (line in Coconut source)
    _coconut_where_once_0 = [_int(p.translate(_sbox)) for p in planes]  #278 (line in Coconut source)
    _coconut_where_twice_0 = [_int(p.translate(_sbox_doubled)) for p in planes]  #279 (line in Coconut source)


    return [  #271 (line in Coconut source)
        x ^ total ^ two ^ next_two  #272 (line in Coconut source)
        for i in range(0, 16, 4)  #273 (line in Coconut source)
        for column, doubled in [(_coconut_where_once_0[i:i + 4], _coconut_where_twice_0[i:i + 4]),]  #274 (line in Coconut source)
        for total in [reduce((_coconut.operator.xor), column),]  #275 (line in Coconut source)
        for x, two, next_two in zip(column, doubled, doubled[1:] + doubled[:1])]  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mixed)  #269 (line in Coconut source)


def _unmixed_columns(planes: _coconut.typing.Sequence[bytes]) -> _coconut.typing.Sequence[int]:  #282 (line in Coconut source)
    """The inverse S-box, and then 14, 11, 13, and 9 times a byte and those below it."""  #283 (line in Coconut source)
    _coconut_where_products_0 = [  #291 (line in Coconut source)
        [_int(p.translate(box)) for p in planes] for box in _inverse_sbox_times]  #292 (line in Coconut source)


    return [  #284 (line in Coconut source)
        reduce(  #285 (line in Coconut source)
            (_coconut.operator.xor),  #286 (line in Coconut source)
            [_coconut_where_products_0[j][i - i % 4 + (i + j) % 4] for j in range(4)])  #287 (line in Coconut source)
        for i in range(16)]  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmixed_columns)  #282 (line in Coconut source)


__all__ = [  #296 (line in Coconut source)
    "AES",  #297 (line in Coconut source)
    "AES128",  #298 (line in Coconut source)
    "AES192",  #299 (line in Coconut source)
    "AES256"]  #300 (line in Coconut source)
