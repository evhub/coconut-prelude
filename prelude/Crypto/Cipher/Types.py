#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x131be331

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Crypto/Cipher/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Cipher.Types (the crypton package): what block ciphers have in common, and
the ways to encrypt more than a block with one.

    key = throwCryptoError(cipherInit(AES256, secret))
    iv = makeIV(AES256, unIO(getRandomBytes(16))).x
    ctrCombine(key, iv, ctrCombine(key, iv, message)) == message

Unless something else tells whether a message was changed, use an AEAD mode, with
an iv that's never used twice with the same key:

    aead = throwCryptoError(aeadInit(AEAD_GCM(), key, nonce))
    tag, encrypted = aeadSimpleEncrypt(aead, header, message, 16)
    aeadSimpleDecrypt(aead, header, encrypted, tag) == Just(message)

All of this is written in Python, on whole strings of bytes at a time. It's
quicker than it sounds for long messages, but how long it takes isn't guaranteed
to tell nothing about the key: to encrypt for others to time, use something
that's made for that.

A cipher is a data type with Cipher and BlockCipher's (or BlockCipher128's) dunder
methods.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import itertools as _itertools  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.types import error  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_AEADModeNotSupported  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_AuthenticationTagSizeInvalid  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_IvSizeInvalid  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_ParameterInvalid  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #29 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #29 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #38 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #38 (line in Coconut source)
from prelude.Data.ByteArray import convert  #38 (line in Coconut source)
from prelude.Data.ByteArray import xor  #38 (line in Coconut source)


# Ciphers:


class _coconut_union_KeySizeSpecifier(_coconut.union_base):  #44 (line in Coconut source)
    """
    data KeySizeSpecifier = KeySizeRange Int Int | KeySizeEnum [Int] | KeySizeFixed Int
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[KeySizeRange], _coconut.typing.Type[KeySizeEnum], _coconut.typing.Type[KeySizeFixed]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KeySizeSpecifier]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('KeySizeRange', 'KeySizeEnum', 'KeySizeFixed')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KeySizeSpecifier = _coconut.class_named(_coconut_py_str('KeySizeSpecifier'))(_coconut_union_KeySizeSpecifier)  #44 (line in Coconut source)
class KeySizeRange(_coconut_union_KeySizeSpecifier, _coconut.NamedTuple("KeySizeRange", [("smallest", 'int'), ("largest", 'int')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('smallest', 'largest')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        smallest: int  #48 (line in Coconut source)
        largest: int  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (smallest, largest,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('smallest', 'largest'))  #48 (line in Coconut source)
class KeySizeEnum(_coconut_union_KeySizeSpecifier, _coconut.NamedTuple("KeySizeEnum", [("sizes", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('sizes',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        sizes: _coconut.typing.Sequence[int]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sizes,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sizes',))  #49 (line in Coconut source)
class KeySizeFixed(_coconut_union_KeySizeSpecifier, _coconut.NamedTuple("KeySizeFixed", [("size", 'int')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('size',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        size: int  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #50 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    KeySizeSpecifier: _coconut.typing.TypeAlias = KeySizeRange | KeySizeEnum | KeySizeFixed  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_KeySizeSpecifier.__union_variants__ = (KeySizeRange, KeySizeEnum, KeySizeFixed)  #44 (line in Coconut source)
    _coconut_union_KeySizeSpecifier.__union__ = _coconut_union_KeySizeSpecifier  #44 (line in Coconut source)
    KeySizeSpecifier = _coconut_union_KeySizeSpecifier  #44 (line in Coconut source)

class Cipher():  #53 (line in Coconut source)
    """
    class Cipher cipher where
      cipherInit :: ByteArray key => key -> CryptoFailable cipher
      cipherName :: cipher -> String
      cipherKeySize :: cipher -> KeySizeSpecifier
    """  #59 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)

    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __cipherInit__(key: bytes) -> CryptoFailable[T.Any]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __cipherInit__")  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __cipherName__() -> str:  #66 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __cipherName__")  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __cipherKeySize__() -> KeySizeSpecifier:  #69 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __cipherKeySize__")  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

class BlockCipher(Cipher):  #72 (line in Coconut source)
    """
    class Cipher cipher => BlockCipher cipher where
      blockSize :: cipher -> Int
      ecbEncrypt, ecbDecrypt :: ByteArray ba => cipher -> ba -> ba
    -- the last two get any number of whole blocks
    """  #78 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)

    @staticmethod  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def __blockSize__() -> int:  #82 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __blockSize__")  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __ecbEncrypt__(self, b: bytes, /) -> bytes:  #84 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __ecbEncrypt__")  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __ecbDecrypt__(self, b: bytes, /) -> bytes:  #86 (line in Coconut source)
        return _coconut_tail_call_of(error)("no __ecbDecrypt__")  #86 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #86 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)

class BlockCipher128(BlockCipher):  #89 (line in Coconut source)
    """
    class BlockCipher cipher => BlockCipher128 cipher
    -- with blocks of 16 bytes, for xtsEncrypt and the AEAD modes
    """  #93 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)

    @staticmethod  #96 (line in Coconut source)
    def __blockSize__() -> int:  #97 (line in Coconut source)
        return 16  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #97 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='Cipher', infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def cipherInit(tp: type[_coconut_typevar_C_0], key: ByteArrayAccess) -> CryptoFailable[_coconut_typevar_C_0]:  #100 (line in Coconut source)
    """
    cipherInit :: (Cipher cipher, ByteArray key) => key -> CryptoFailable cipher
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(tp.__cipherInit__)(convert(key))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cipherInit)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def cipherName(cipher: _coconut.typing.Union[Cipher, type[Cipher]]) -> str:  #107 (line in Coconut source)
    """
    cipherName :: Cipher cipher => cipher -> String
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(cipher.__cipherName__)()  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cipherName)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def cipherKeySize(cipher: _coconut.typing.Union[Cipher, type[Cipher]]) -> KeySizeSpecifier:  #114 (line in Coconut source)
    """
    cipherKeySize :: Cipher cipher => cipher -> KeySizeSpecifier
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(cipher.__cipherKeySize__)()  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cipherKeySize)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def blockSize(cipher: _coconut.typing.Union[BlockCipher, type[BlockCipher]]) -> int:  #121 (line in Coconut source)
    """
    blockSize :: BlockCipher cipher => cipher -> Int
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(cipher.__blockSize__)()  #125 (line in Coconut source)


# Initialization vectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockSize)  #121 (line in Coconut source)


class IV(_coconut.NamedTuple("IV", [("bytes", 'bytes')])):  #131 (line in Coconut source)
    """
    data IV c
    -- what to start with: as many bytes as a block has. bytes(iv) gives them.
    """  #135 (line in Coconut source)

    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('bytes',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        bytes: bytes  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

    def __bytes__(self) -> bytes:  #137 (line in Coconut source)
        return self.bytes  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #137 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def makeIV(cipher: _coconut.typing.Union[BlockCipher, type[BlockCipher]], b: ByteArrayAccess) -> Maybe[IV]:  #140 (line in Coconut source)
    """
    makeIV :: (ByteArrayAccess b, BlockCipher c) => b -> Maybe (IV c)
    -- with the cipher, or its type, first, which Haskell tells from the result
    """  #144 (line in Coconut source)
    _coconut_where_iv_0 = convert(b)  #146 (line in Coconut source)


    if len(_coconut_where_iv_0) == blockSize(cipher):  #145 (line in Coconut source)
        return _coconut_tail_call_of(Just)(IV(_coconut_where_iv_0))  #145 (line in Coconut source)
    return nothing  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeIV)  #140 (line in Coconut source)


def nullIV(cipher: _coconut.typing.Union[BlockCipher, type[BlockCipher]]) -> IV:  #149 (line in Coconut source)
    """
    nullIV :: BlockCipher c => IV c
    """  #152 (line in Coconut source)
    return IV(b"\0" * blockSize(cipher))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullIV)  #149 (line in Coconut source)


def ivAdd(iv: IV, n: int) -> IV:  #156 (line in Coconut source)
    """
    ivAdd :: IV c -> Int -> IV c
    -- as one big-endian number, which starts again from 0 after the last
    """  #160 (line in Coconut source)
    _coconut_where_size_0 = len(iv.bytes)  #162 (line in Coconut source)


    return IV(((_number(iv.bytes) + n) % 2**(8 * _coconut_where_size_0)).to_bytes(_coconut_where_size_0, "big"))  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ivAdd)  #156 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _number(b: bytes) -> int:  #165 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(b, "big")  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _block(n: int) -> bytes:  #168 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)(16, "big")  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #168 (line in Coconut source)


def _blocks(size: int, b: bytes) -> _coconut.typing.Sequence[bytes]:  #171 (line in Coconut source)
    return [b[i:i + size] for i in range(0, len(b), size)]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #171 (line in Coconut source)


def _whole(cipher: BlockCipher, b: ByteArrayAccess) -> bytes:  #176 (line in Coconut source)
    """What's encrypted, if it's whole blocks."""  #177 (line in Coconut source)
    whole = convert(b)  #178 (line in Coconut source)
    if len(whole) % blockSize(cipher) != 0:  #179 (line in Coconut source)
        error(  #180 (line in Coconut source)
            "Encryption error: input length must be a multiple of block size"  #181 (line in Coconut source)
            + f" ({blockSize(cipher)}). Its length is: {len(whole)}")  #182 (line in Coconut source)
    return whole  #184 (line in Coconut source)


# Modes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #176 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def ecbEncrypt(cipher: BlockCipher, b: ByteArrayAccess) -> bytes:  #190 (line in Coconut source)
    """
    ecbEncrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> ba -> ba
    -- each block on its own, which shows which are the same. This is for making
    --  other modes from.
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(cipher.__ecbEncrypt__)(_whole(cipher, b))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ecbEncrypt)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def ecbDecrypt(cipher: BlockCipher, b: ByteArrayAccess) -> bytes:  #199 (line in Coconut source)
    """
    ecbDecrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> ba -> ba
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(cipher.__ecbDecrypt__)(_whole(cipher, b))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ecbDecrypt)  #199 (line in Coconut source)


def cbcEncrypt(cipher: BlockCipher, iv: IV, b: ByteArrayAccess) -> bytes:  #206 (line in Coconut source)
    """
    cbcEncrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> IV cipher -> ba -> ba
    """  #209 (line in Coconut source)
    return b"".join(_chained(cipher, iv.bytes, _whole(cipher, b)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbcEncrypt)  #206 (line in Coconut source)


def _chained(cipher: BlockCipher, iv: bytes, b: bytes) -> _coconut.typing.Iterable[bytes]:  #213 (line in Coconut source)
    return (_coconut_iter_getitem(((scan)(lambda last, block: cipher.__ecbEncrypt__(xor(last, block)),  #215 (line in Coconut source)
        _blocks(blockSize(cipher), b)  #214 (line in Coconut source)
        , iv)), (_coconut.slice(1, None))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chained)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def cbcDecrypt(cipher: BlockCipher, iv: IV, b: ByteArrayAccess) -> bytes:  #220 (line in Coconut source)
    """
    cbcDecrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> IV cipher -> ba -> ba
    """  #223 (line in Coconut source)
    _coconut_where_message_0 = _whole(cipher, b)  #225 (line in Coconut source)


    return _coconut_tail_call_of(xor)(cipher.__ecbDecrypt__(_coconut_where_message_0), iv.bytes + _coconut_where_message_0)  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbcDecrypt)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def cfbEncrypt(cipher: BlockCipher, iv: IV, b: ByteArrayAccess) -> bytes:  #228 (line in Coconut source)
    """
    cfbEncrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> IV cipher -> ba -> ba
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of((b"".join))(  #232 (line in Coconut source)
        _coconut_iter_getitem(((_coconut_complex_partial(scan, {0: lambda last, block: xor(block, cipher.__ecbEncrypt__(last)), 2: iv.bytes}, 3, ()))(  #234 (line in Coconut source)
        _blocks(blockSize(cipher), convert(b)))), (_coconut.slice(1, None))))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfbEncrypt)  #228 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def cfbDecrypt(cipher: BlockCipher, iv: IV, b: ByteArrayAccess) -> bytes:  #240 (line in Coconut source)
    """
    cfbDecrypt :: (BlockCipher cipher, ByteArray ba) => cipher -> IV cipher -> ba -> ba
    """  #243 (line in Coconut source)
    _coconut_where_message_1 = convert(b)  #245 (line in Coconut source)
    _coconut_where_size_1 = blockSize(cipher)  #246 (line in Coconut source)
    _coconut_where_before_0 = (iv.bytes + _coconut_where_message_1)[:-(-len(_coconut_where_message_1) // _coconut_where_size_1) * _coconut_where_size_1]  #247 (line in Coconut source)


    return _coconut_tail_call_of(xor)(_coconut_where_message_1, cipher.__ecbEncrypt__(_coconut_where_before_0))  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfbDecrypt)  #240 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def ctrCombine(cipher: BlockCipher, iv: IV, b: ByteArrayAccess) -> bytes:  #250 (line in Coconut source)
    """
    ctrCombine :: (BlockCipher cipher, ByteArray ba) => cipher -> IV cipher -> ba -> ba
    -- encrypts and decrypts: it's xor with what the iv, and the numbers after it,
    --  are encrypted as
    """  #255 (line in Coconut source)
    _coconut_where_message_2 = convert(b)  #257 (line in Coconut source)
    _coconut_where_size_2 = blockSize(cipher)  #258 (line in Coconut source)
    _coconut_where_start_0 = _number(iv.bytes)  #259 (line in Coconut source)
    _coconut_where_counters_0 = b"".join(  #260 (line in Coconut source)
        (((_coconut_where_start_0 + i) % 2**(8 * _coconut_where_size_2)).to_bytes(_coconut_where_size_2, "big")  #261 (line in Coconut source)
        for i in range(-(-len(_coconut_where_message_2) // _coconut_where_size_2))))  #262 (line in Coconut source)


    return _coconut_tail_call_of(xor)(_coconut_where_message_2, cipher.__ecbEncrypt__(_coconut_where_counters_0))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ctrCombine)  #250 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def xtsEncrypt(  #266 (line in Coconut source)
    ciphers: (_coconut.typing.Tuple[BlockCipher128, BlockCipher128]),  #267 (line in Coconut source)
    iv: IV,  #268 (line in Coconut source)
    offset: int,  #269 (line in Coconut source)
    b: ByteArrayAccess  #270 (line in Coconut source)
    ) -> bytes:  #271 (line in Coconut source)
    """
    xtsEncrypt :: (BlockCipher128 cipher, ByteArray ba) => (cipher, cipher) -> IV cipher -> DataUnitOffset -> ba -> ba
    -- for disks: the iv says which sector it is, and offset how many blocks of it
    --  come before these
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(_xts)(ecbEncrypt, ciphers, iv, offset, b)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xtsEncrypt)  #266 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def xtsDecrypt(  #280 (line in Coconut source)
    ciphers: (_coconut.typing.Tuple[BlockCipher128, BlockCipher128]),  #281 (line in Coconut source)
    iv: IV,  #282 (line in Coconut source)
    offset: int,  #283 (line in Coconut source)
    b: ByteArrayAccess  #284 (line in Coconut source)
    ) -> bytes:  #285 (line in Coconut source)
    """
    xtsDecrypt :: (BlockCipher128 cipher, ByteArray ba) => (cipher, cipher) -> IV cipher -> DataUnitOffset -> ba -> ba
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_xts)(ecbDecrypt, ciphers, iv, offset, b)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xtsDecrypt)  #280 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _xts(  #292 (line in Coconut source)
    run: _coconut.typing.Callable[[BlockCipher, bytes], bytes],  #293 (line in Coconut source)
    ciphers: (_coconut.typing.Tuple[BlockCipher128, BlockCipher128]),  #294 (line in Coconut source)
    iv: IV,  #295 (line in Coconut source)
    offset: int,  #296 (line in Coconut source)
    b: ByteArrayAccess  #297 (line in Coconut source)
    ) -> bytes:  #298 (line in Coconut source)
    _coconut_where_message_3 = _whole(ciphers[0], b)  #300 (line in Coconut source)
    _coconut_where_first_0 = int.from_bytes(ciphers[1].__ecbEncrypt__(iv.bytes), "little")  #301 (line in Coconut source)
    _coconut_where_tweaks_0 = (  #302 (line in Coconut source)
        (b"".join)(  #305 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.to_bytes(16, "little")) if TYPE_CHECKING else _coconut.operator.methodcaller("to_bytes", 16, "little")),  #304 (line in Coconut source)
        _coconut_iter_getitem(iterate(_double, _coconut_where_first_0), _coconut.slice(offset, offset + len(_coconut_where_message_3) // 16)))))  #303 (line in Coconut source)


    return _coconut_tail_call_of(xor)(run(ciphers[0], xor(_coconut_where_message_3, _coconut_where_tweaks_0)), _coconut_where_tweaks_0)  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xts)  #292 (line in Coconut source)


def _double(n: int) -> int:  #309 (line in Coconut source)
    """Twice a number in the field with 2 ** 128 elements."""  #310 (line in Coconut source)
    return (n << 1) ^ ((n >> 127) * ((1 << 128) | 0x87))  #311 (line in Coconut source)


# Authenticated encryption:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double)  #309 (line in Coconut source)


class AuthTag(_coconut.NamedTuple("AuthTag", [("unAuthTag", 'bytes')])):  #317 (line in Coconut source)
    """
    newtype AuthTag = AuthTag {unAuthTag :: Bytes}
    -- == doesn't tell, by how long it takes, how much is right
    """  #321 (line in Coconut source)

    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('unAuthTag',)  #317 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        unAuthTag: bytes  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unAuthTag,) = _coconut.data_field_getters(1)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)

    @_coconut_tco  #323 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            return ((_coconut.isinstance)(other, AuthTag)  #324 (line in Coconut source)
                and constEq(self.unAuthTag, T.cast(AuthTag, other).unAuthTag))  #325 (line in Coconut source)
        else:  #325 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, AuthTag)  #325 (line in Coconut source)
            if not _coconut_tail_operand_0:  #325 (line in Coconut source)
                return _coconut_tail_operand_0  #325 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(self.unAuthTag, T.cast(AuthTag, other).unAuthTag)  #325 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #328 (line in Coconut source)
        return not self == other  #328 (line in Coconut source)


    def __hash__(self) -> int:  #330 (line in Coconut source)
        return hash(self.unAuthTag)  #330 (line in Coconut source)


    def __bytes__(self) -> bytes:  #332 (line in Coconut source)
        return self.unAuthTag  #332 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unAuthTag',))  #332 (line in Coconut source)

class _coconut_union_CCM_M(_coconut.union_base):  #335 (line in Coconut source)
    """
    data CCM_M = CCM_M4 | CCM_M6 | CCM_M8 | CCM_M10 | CCM_M12 | CCM_M14 | CCM_M16
    -- how long a tag is
    """  #339 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    if TYPE_CHECKING:  #335 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CCM_M4], _coconut.typing.Type[CCM_M6], _coconut.typing.Type[CCM_M8], _coconut.typing.Type[CCM_M10], _coconut.typing.Type[CCM_M12], _coconut.typing.Type[CCM_M14], _coconut.typing.Type[CCM_M16]], ...]]'  #335 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CCM_M]]'  #335 (line in Coconut source)
    else:  #335 (line in Coconut source)
        _coconut_union_variants = ('CCM_M4', 'CCM_M6', 'CCM_M8', 'CCM_M10', 'CCM_M12', 'CCM_M14', 'CCM_M16')  #335 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CCM_M = _coconut.class_named(_coconut_py_str('CCM_M'))(_coconut_union_CCM_M)  #335 (line in Coconut source)
class CCM_M4(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M4", ()), _coconut.union_variant):  #340 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ()  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)

class CCM_M6(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M6", ()), _coconut.union_variant):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ()  #341 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)

class CCM_M8(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M8", ()), _coconut.union_variant):  #342 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    _coconut_is_data = True  #342 (line in Coconut source)
    __match_args__ = ()  #342 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #342 (line in Coconut source)
    def __eq__(self, other):  #342 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #342 (line in Coconut source)
    def __hash__(self):  #342 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #342 (line in Coconut source)
    if not TYPE_CHECKING:  #342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #342 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #342 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #342 (line in Coconut source)

class CCM_M10(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M10", ()), _coconut.union_variant):  #343 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ()  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)

class CCM_M12(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M12", ()), _coconut.union_variant):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ()  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)

class CCM_M14(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M14", ()), _coconut.union_variant):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ()  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)

class CCM_M16(_coconut_union_CCM_M, _coconut.collections.namedtuple("CCM_M16", ()), _coconut.union_variant):  #346 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ()  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)



if TYPE_CHECKING:  #335 (line in Coconut source)
    CCM_M: _coconut.typing.TypeAlias = CCM_M4 | CCM_M6 | CCM_M8 | CCM_M10 | CCM_M12 | CCM_M14 | CCM_M16  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    _coconut_union_CCM_M.__union_variants__ = (CCM_M4, CCM_M6, CCM_M8, CCM_M10, CCM_M12, CCM_M14, CCM_M16)  #335 (line in Coconut source)
    _coconut_union_CCM_M.__union__ = _coconut_union_CCM_M  #335 (line in Coconut source)
    CCM_M = _coconut_union_CCM_M  #335 (line in Coconut source)

class _coconut_union_CCM_L(_coconut.union_base):  #349 (line in Coconut source)
    """
    data CCM_L = CCM_L2 | CCM_L3 | CCM_L4
    -- how many bytes a message's length is in
    """  #353 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CCM_L2], _coconut.typing.Type[CCM_L3], _coconut.typing.Type[CCM_L4]], ...]]'  #349 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CCM_L]]'  #349 (line in Coconut source)
    else:  #349 (line in Coconut source)
        _coconut_union_variants = ('CCM_L2', 'CCM_L3', 'CCM_L4')  #349 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CCM_L = _coconut.class_named(_coconut_py_str('CCM_L'))(_coconut_union_CCM_L)  #349 (line in Coconut source)
class CCM_L2(_coconut_union_CCM_L, _coconut.collections.namedtuple("CCM_L2", ()), _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ()  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)

class CCM_L3(_coconut_union_CCM_L, _coconut.collections.namedtuple("CCM_L3", ()), _coconut.union_variant):  #355 (line in Coconut source)
    __slots__ = ()  #355 (line in Coconut source)
    _coconut_is_data = True  #355 (line in Coconut source)
    __match_args__ = ()  #355 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #355 (line in Coconut source)
    def __eq__(self, other):  #355 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #355 (line in Coconut source)
    def __hash__(self):  #355 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #355 (line in Coconut source)
    if not TYPE_CHECKING:  #355 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #355 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #355 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #355 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #355 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #355 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #355 (line in Coconut source)

class CCM_L4(_coconut_union_CCM_L, _coconut.collections.namedtuple("CCM_L4", ()), _coconut.union_variant):  #356 (line in Coconut source)
    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ()  #356 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)



if TYPE_CHECKING:  #349 (line in Coconut source)
    CCM_L: _coconut.typing.TypeAlias = CCM_L2 | CCM_L3 | CCM_L4  #349 (line in Coconut source)
else:  #349 (line in Coconut source)
    _coconut_union_CCM_L.__union_variants__ = (CCM_L2, CCM_L3, CCM_L4)  #349 (line in Coconut source)
    _coconut_union_CCM_L.__union__ = _coconut_union_CCM_L  #349 (line in Coconut source)
    CCM_L = _coconut_union_CCM_L  #349 (line in Coconut source)

class _coconut_union_AEADMode(_coconut.union_base):  #359 (line in Coconut source)
    """
    data AEADMode
      = AEAD_OCB | AEAD_OCB_TAG Int | AEAD_CCM Int CCM_M CCM_L | AEAD_EAX | AEAD_CWC | AEAD_GCM
    -- AEAD_CCM gets the message's length, and AEAD_OCB_TAG the tag's (it's 16 for
    --  AEAD_OCB). There's nothing for EAX and CWC yet, which Haskell hasn't either.
    """  #365 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    if TYPE_CHECKING:  #359 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AEAD_OCB], _coconut.typing.Type[AEAD_OCB_TAG], _coconut.typing.Type[AEAD_CCM], _coconut.typing.Type[AEAD_EAX], _coconut.typing.Type[AEAD_CWC], _coconut.typing.Type[AEAD_GCM]], ...]]'  #359 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AEADMode]]'  #359 (line in Coconut source)
    else:  #359 (line in Coconut source)
        _coconut_union_variants = ('AEAD_OCB', 'AEAD_OCB_TAG', 'AEAD_CCM', 'AEAD_EAX', 'AEAD_CWC', 'AEAD_GCM')  #359 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AEADMode = _coconut.class_named(_coconut_py_str('AEADMode'))(_coconut_union_AEADMode)  #359 (line in Coconut source)
class AEAD_OCB(_coconut_union_AEADMode, _coconut.collections.namedtuple("AEAD_OCB", ()), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ()  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)

class AEAD_OCB_TAG(_coconut_union_AEADMode, _coconut.NamedTuple("AEAD_OCB_TAG", [("taglen", 'int')]), _coconut.union_variant):  #367 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('taglen',)  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        taglen: int  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (taglen,) = _coconut.data_field_getters(1)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('taglen',))  #367 (line in Coconut source)
class AEAD_CCM(_coconut_union_AEADMode, _coconut.NamedTuple("AEAD_CCM", [("length", 'int'), ("m", 'CCM_M'), ("l", 'CCM_L')]), _coconut.union_variant):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('length', 'm', 'l')  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        length: int  #368 (line in Coconut source)
        m: CCM_M  #368 (line in Coconut source)
        l: CCM_L  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length, m, l,) = _coconut.data_field_getters(3)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length', 'm', 'l'))  #368 (line in Coconut source)
class AEAD_EAX(_coconut_union_AEADMode, _coconut.collections.namedtuple("AEAD_EAX", ()), _coconut.union_variant):  #369 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ()  #369 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)

class AEAD_CWC(_coconut_union_AEADMode, _coconut.collections.namedtuple("AEAD_CWC", ()), _coconut.union_variant):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ()  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)

class AEAD_GCM(_coconut_union_AEADMode, _coconut.collections.namedtuple("AEAD_GCM", ()), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ()  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)



if TYPE_CHECKING:  #359 (line in Coconut source)
    AEADMode: _coconut.typing.TypeAlias = AEAD_OCB | AEAD_OCB_TAG | AEAD_CCM | AEAD_EAX | AEAD_CWC | AEAD_GCM  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    _coconut_union_AEADMode.__union_variants__ = (AEAD_OCB, AEAD_OCB_TAG, AEAD_CCM, AEAD_EAX, AEAD_CWC, AEAD_GCM)  #359 (line in Coconut source)
    _coconut_union_AEADMode.__union__ = _coconut_union_AEADMode  #359 (line in Coconut source)
    AEADMode = _coconut_union_AEADMode  #359 (line in Coconut source)

class AEAD():  #374 (line in Coconut source)
    """
    data AEAD cipher
    -- a message that's being encrypted or decrypted. It doesn't change: each step
    --  gives another one.
    """  #379 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)

    @_coconut_tco  #382 (line in Coconut source)
    def __aeadAppendHeader__(self, aad: bytes, /) -> AEAD:  #382 (line in Coconut source)
        return _coconut_tail_call_of(error)("no header")  #382 (line in Coconut source)


    @_coconut_tco  #384 (line in Coconut source)
    def __aeadEncrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #384 (line in Coconut source)
        return _coconut_tail_call_of(error)("no encryption")  #384 (line in Coconut source)


    @_coconut_tco  #386 (line in Coconut source)
    def __aeadDecrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #386 (line in Coconut source)
        return _coconut_tail_call_of(error)("no decryption")  #386 (line in Coconut source)


    @_coconut_tco  #388 (line in Coconut source)
    def __aeadFinalize__(self, taglen: int, /) -> AuthTag:  #388 (line in Coconut source)
        return _coconut_tail_call_of(error)("no tag")  #388 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #388 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def aeadAppendHeader(aead: AEAD, aad: ByteArrayAccess) -> AEAD:  #391 (line in Coconut source)
    """
    aeadAppendHeader :: ByteArrayAccess aad => AEAD cipher -> aad -> AEAD cipher
    -- data that isn't encrypted, but can't be changed either
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(aead.__aeadAppendHeader__)(convert(aad))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadAppendHeader)  #391 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def aeadEncrypt(aead: AEAD, b: ByteArrayAccess) -> (_coconut.typing.Tuple[bytes, AEAD]):  #399 (line in Coconut source)
    """
    aeadEncrypt :: ByteArray ba => AEAD cipher -> ba -> (ba, AEAD cipher)
    -- a message can be encrypted in pieces of any size, except with OCB, where
    --  all but the last have to be whole blocks
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(aead.__aeadEncrypt__)(convert(b))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadEncrypt)  #399 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def aeadDecrypt(aead: AEAD, b: ByteArrayAccess) -> (_coconut.typing.Tuple[bytes, AEAD]):  #408 (line in Coconut source)
    """
    aeadDecrypt :: ByteArray ba => AEAD cipher -> ba -> (ba, AEAD cipher)
    -- only trust what it gives if the tag is right
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(aead.__aeadDecrypt__)(convert(b))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadDecrypt)  #408 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def aeadFinalize(aead: AEAD, taglen: int) -> AuthTag:  #416 (line in Coconut source)
    """
    aeadFinalize :: AEAD cipher -> Int -> AuthTag
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(aead.__aeadFinalize__)(taglen)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadFinalize)  #416 (line in Coconut source)


def aeadSimpleEncrypt(  #423 (line in Coconut source)
    aead: AEAD,  #424 (line in Coconut source)
    header: ByteArrayAccess,  #425 (line in Coconut source)
    b: ByteArrayAccess,  #426 (line in Coconut source)
    taglen: int) -> (  #427 (line in Coconut source)
    _coconut.typing.Tuple[AuthTag, bytes]):  #428 (line in Coconut source)
    """
    aeadSimpleEncrypt :: (ByteArrayAccess aad, ByteArray ba) => AEAD a -> aad -> ba -> Int -> (AuthTag, ba)
    """  #431 (line in Coconut source)
    _coconut_where_output_0, _coconut_where_final_0 = aeadEncrypt(aeadAppendHeader(aead, header), b)  #433 (line in Coconut source)


    return (aeadFinalize(_coconut_where_final_0, taglen), _coconut_where_output_0)  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadSimpleEncrypt)  #423 (line in Coconut source)


_MINIMUM_TAG_LENGTH = 4  #436 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def aeadSimpleDecrypt(  #439 (line in Coconut source)
    aead: AEAD,  #440 (line in Coconut source)
    header: ByteArrayAccess,  #441 (line in Coconut source)
    b: ByteArrayAccess,  #442 (line in Coconut source)
    tag: AuthTag  #443 (line in Coconut source)
    ) -> Maybe[bytes]:  #444 (line in Coconut source)
    """
    aeadSimpleDecrypt :: (ByteArrayAccess aad, ByteArray ba) => AEAD a -> aad -> ba -> AuthTag -> Maybe ba
    -- Nothing if the tag is wrong, or has less than 4 bytes
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(tryAeadSimpleDecrypt)(aead, header, b, len(tag.unAuthTag), tag)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadSimpleDecrypt)  #439 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def tryAeadSimpleDecrypt(  #452 (line in Coconut source)
    aead: AEAD,  #453 (line in Coconut source)
    header: ByteArrayAccess,  #454 (line in Coconut source)
    b: ByteArrayAccess,  #455 (line in Coconut source)
    taglen: int,  #456 (line in Coconut source)
    tag: AuthTag  #457 (line in Coconut source)
    ) -> Maybe[bytes]:  #458 (line in Coconut source)
    """
    tryAeadSimpleDecrypt :: (ByteArrayAccess aad, ByteArray ba) => AEAD a -> aad -> ba -> Int -> AuthTag -> Maybe ba
    -- also Nothing if the tag isn't as long as it should be
    """  #462 (line in Coconut source)
    _coconut_where_output_1, _coconut_where_final_1 = aeadDecrypt(aeadAppendHeader(aead, header), b)  #472 (line in Coconut source)


    if (taglen >= _MINIMUM_TAG_LENGTH  #466 (line in Coconut source)
            and len(tag.unAuthTag) == taglen  #467 (line in Coconut source)
            and aeadFinalize(_coconut_where_final_1, taglen) == tag):  #468 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_output_1)  #464 (line in Coconut source)
    return nothing  #470 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAeadSimpleDecrypt)  #452 (line in Coconut source)


if TYPE_CHECKING:  #475 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    def aeadInit(mode: AEADMode, cipher: BlockCipher, iv: ByteArrayAccess) -> CryptoFailable[AEAD]:  #475 (line in Coconut source)
        """
    aeadInit :: (BlockCipher cipher, ByteArrayAccess iv) => AEADMode -> cipher -> iv -> CryptoFailable (AEAD cipher)
    -- the iv is best 12 bytes long for GCM and OCB, and has to be 13, 12, or 11
    --  for CCM, with CCM_L2, CCM_L3, or CCM_L4
    """  #475 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(BlockCipher128, _coconut.typing.cast(BlockCipher128, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
        if _coconut.is_instance(cipher, _coconut_case_instance_0):  #486 (line in Coconut source)
            _coconut_case_cipher_0 = cipher  #486 (line in Coconut source)
            return _mode(  #486 (line in Coconut source)
                mode, _coconut_case_cipher_0, convert(iv))  #487 (line in Coconut source)
        return CryptoFailed(CryptoError_AEADModeNotSupported())  #489 (line in Coconut source)


else:  #475 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    @_coconut_match_params('0 mode, cipher, iv', {"mode": 'AEADMode', "cipher": 'BlockCipher', "iv": 'ByteArrayAccess', "return": 'CryptoFailable[AEAD]'})  #475 (line in Coconut source)
    def aeadInit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)
        """
    aeadInit :: (BlockCipher cipher, ByteArrayAccess iv) => AEADMode -> cipher -> iv -> CryptoFailable (AEAD cipher)
    -- the iv is best 12 bytes long for GCM and OCB, and has to be 13, 12, or 11
    --  for CCM, with CCM_L2, CCM_L3, or CCM_L4
    """  #475 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #475 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #475 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #475 (line in Coconut source)
        if not _coconut_match_check_0:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cipher" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #486 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cipher")  #486 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #486 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_temp_0  #486 (line in Coconut source)
                _coconut_match_set_name_cipher = _coconut_match_temp_1  #486 (line in Coconut source)
                _coconut_match_set_name_iv = _coconut_match_temp_2  #486 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, BlockCipher128):  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_0 = True  #486 (line in Coconut source)
            if _coconut_match_check_0:  #486 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #486 (line in Coconut source)
                cipher = _coconut_match_set_name_cipher  #486 (line in Coconut source)
                iv = _coconut_match_set_name_iv  #486 (line in Coconut source)

                return _coconut_tail_call_of(_mode)(  #486 (line in Coconut source)
                    mode, cipher, convert(iv))  #487 (line in Coconut source)

        if not _coconut_match_check_0:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 3:  #489 (line in Coconut source)
                if not _coconut_match_kwargs:  #489 (line in Coconut source)
                    _coconut_match_check_0 = True  #489 (line in Coconut source)
            if _coconut_match_check_0:  #489 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_AEADModeNotSupported())  #489 (line in Coconut source)



        if _coconut_match_check_0 is False:  #475 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def aeadInit', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)




if TYPE_CHECKING:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    def _mode(mode: AEADMode, cipher: BlockCipher128, iv: bytes) -> CryptoFailable[AEAD]:  #492 (line in Coconut source)

        _coconut_case_item_0 = mode  #494 (line in Coconut source)
        if _coconut.bool():  #494 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_0, AEAD_GCM) or _coconut.isinstance(_coconut_case_item_0, AEAD_OCB) or _coconut.isinstance(_coconut_case_item_0, AEAD_OCB_TAG))  #494 (line in Coconut source)
            return CryptoFailed(CryptoError_IvSizeInvalid())  #495 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_GCM):  #496 (line in Coconut source)
            return CryptoPassed(_gcm(cipher, iv))  #496 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_OCB):  #497 (line in Coconut source)
            return _mode(AEAD_OCB_TAG(16), cipher, iv)  #497 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_OCB_TAG):  #498 (line in Coconut source)
            _coconut_case_taglen_0 = mode.taglen  #498 (line in Coconut source)
            if not 1 <= _coconut_case_taglen_0 <= 16:  #498 (line in Coconut source)
                return CryptoFailed(CryptoError_AuthenticationTagSizeInvalid())  #499 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_OCB_TAG):  #500 (line in Coconut source)
            if len(iv) > 15:  #500 (line in Coconut source)
                return CryptoFailed(CryptoError_IvSizeInvalid())  #501 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_OCB_TAG):  #502 (line in Coconut source)
            _coconut_case_taglen_1 = mode.taglen  #502 (line in Coconut source)
            return CryptoPassed(_ocb(cipher, iv, _coconut_case_taglen_1))  #502 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_CCM):  #503 (line in Coconut source)
            _coconut_case_l_0 = mode.l  #503 (line in Coconut source)
            if len(iv) != 15 - _ccm_number(_coconut_case_l_0):  #503 (line in Coconut source)
                return CryptoFailed(CryptoError_IvSizeInvalid())  #504 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_CCM):  #505 (line in Coconut source)
            _coconut_case_l_1 = _coconut_sentinel  #505 (line in Coconut source)
            _coconut_case_n_0 = mode.length  #505 (line in Coconut source)
            if not 0 <= _coconut_case_n_0 < 256**_ccm_number(_coconut_case_l_1):  #505 (line in Coconut source)
                return CryptoFailed(CryptoError_ParameterInvalid())  #506 (line in Coconut source)
        if _coconut.isinstance(mode, AEAD_CCM):  #507 (line in Coconut source)
            _coconut_case_l_2 = _coconut_sentinel  #507 (line in Coconut source)
            _coconut_case_n_1 = mode.length  #507 (line in Coconut source)
            m = mode.m  #507 (line in Coconut source)
            return CryptoPassed(_CCM(cipher, iv, _coconut_case_n_1, _ccm_number(m), _ccm_number(_coconut_case_l_2), b"", b"", b""))  #508 (line in Coconut source)
        return CryptoFailed(CryptoError_AEADModeNotSupported())  #509 (line in Coconut source)


else:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    @_coconut_match_params('1 mode, cipher, iv', {"mode": 'AEADMode', "cipher": 'BlockCipher128', "iv": 'bytes', "return": 'CryptoFailable[AEAD]'})  #492 (line in Coconut source)
    def _mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #492 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #492 (line in Coconut source)
        while True:  #492 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #492 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #492 (line in Coconut source)
            if not _coconut_match_check_1:  #494 (line in Coconut source)
                if _coconut_match_args_len == 3:  #494 (line in Coconut source)
                    if _coconut_match_args[2] == b"":  #494 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_1 = True  #494 (line in Coconut source)
                if _coconut_match_check_1:  #494 (line in Coconut source)
                    _coconut_match_check_1 = False  #494 (line in Coconut source)
                    if not _coconut_match_check_1:  #494 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, AEAD_GCM):  #494 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is AEAD_GCM and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, AEAD_GCM, 'AEAD_GCM', 0)  #494 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #494 (line in Coconut source)
                                _coconut_match_check_1 = True  #494 (line in Coconut source)

                    if not _coconut_match_check_1:  #494 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3  #494 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, AEAD_OCB):  #494 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is AEAD_OCB and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, AEAD_OCB, 'AEAD_OCB', 0)  #494 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #494 (line in Coconut source)
                                _coconut_match_check_1 = True  #494 (line in Coconut source)

                    if not _coconut_match_check_1:  #494 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_3  #494 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, AEAD_OCB_TAG):  #494 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is AEAD_OCB_TAG and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, AEAD_OCB_TAG, 'AEAD_OCB_TAG', 1)  #494 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #494 (line in Coconut source)
                                _coconut_match_check_1 = True  #494 (line in Coconut source)

                if _coconut_match_check_1:  #494 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #495 (line in Coconut source)

            if not _coconut_match_check_1:  #496 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("cipher" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #496 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cipher")  #496 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #496 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, AEAD_GCM):  #496 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AEAD_GCM and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AEAD_GCM, 'AEAD_GCM', 0)  #496 (line in Coconut source)
                        _coconut_match_set_name_cipher = _coconut_match_temp_10  #496 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_11  #496 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #496 (line in Coconut source)
                            if not _coconut_match_kwargs:  #496 (line in Coconut source)
                                _coconut_match_check_1 = True  #496 (line in Coconut source)
                if _coconut_match_check_1:  #496 (line in Coconut source)
                    cipher = _coconut_match_set_name_cipher  #496 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #496 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(_gcm(cipher, iv))  #496 (line in Coconut source)

            if not _coconut_match_check_1:  #497 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("cipher" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #497 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cipher")  #497 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #497 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, AEAD_OCB):  #497 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is AEAD_OCB and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, AEAD_OCB, 'AEAD_OCB', 0)  #497 (line in Coconut source)
                        _coconut_match_set_name_cipher = _coconut_match_temp_14  #497 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_15  #497 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #497 (line in Coconut source)
                            if not _coconut_match_kwargs:  #497 (line in Coconut source)
                                _coconut_match_check_1 = True  #497 (line in Coconut source)
                if _coconut_match_check_1:  #497 (line in Coconut source)
                    cipher = _coconut_match_set_name_cipher  #497 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #497 (line in Coconut source)

                    try:  #497 (line in Coconut source)
                        _coconut_tre_check_0 = _mode is _coconut_recursive_func_0  #497 (line in Coconut source)
                    except _coconut.NameError:  #497 (line in Coconut source)
                        _coconut_tre_check_0 = False  #497 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #497 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(AEAD_OCB_TAG(16), cipher, iv)  #497 (line in Coconut source)
                        continue  #497 (line in Coconut source)
                    else:  #497 (line in Coconut source)
                        return _coconut_tail_call_of(_mode)(AEAD_OCB_TAG(16), cipher, iv)  #497 (line in Coconut source)


            if not _coconut_match_check_1:  #498 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
                if _coconut_match_args_len == 3:  #498 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #498 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, AEAD_OCB_TAG):  #498 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is AEAD_OCB_TAG and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, AEAD_OCB_TAG, 'AEAD_OCB_TAG', 1)  #498 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #498 (line in Coconut source)
                            _coconut_match_set_name_taglen = _coconut_match_temp_18[0]  #498 (line in Coconut source)
                            if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                _coconut_match_check_1 = True  #498 (line in Coconut source)
                if _coconut_match_check_1:  #498 (line in Coconut source)
                    taglen = _coconut_match_set_name_taglen  #498 (line in Coconut source)
                    if not 1 <= taglen <= 16:  #498 (line in Coconut source)

                        return _coconut_tail_call_of(CryptoFailed)(CryptoError_AuthenticationTagSizeInvalid())  #499 (line in Coconut source)
                    else:  #498 (line in Coconut source)
                        _coconut_match_check_1 = False  #498 (line in Coconut source)

            if not _coconut_match_check_1:  #500 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #500 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #500 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #500 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, AEAD_OCB_TAG):  #500 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is AEAD_OCB_TAG and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, AEAD_OCB_TAG, 'AEAD_OCB_TAG', 1)  #500 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_20  #500 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #500 (line in Coconut source)
                            if not _coconut_match_kwargs:  #500 (line in Coconut source)
                                _coconut_match_check_1 = True  #500 (line in Coconut source)
                if _coconut_match_check_1:  #500 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #500 (line in Coconut source)
                    if len(iv) > 15:  #500 (line in Coconut source)

                        return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #501 (line in Coconut source)
                    else:  #500 (line in Coconut source)
                        _coconut_match_check_1 = False  #500 (line in Coconut source)

            if not _coconut_match_check_1:  #502 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("cipher" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #502 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cipher")  #502 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #502 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, AEAD_OCB_TAG):  #502 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AEAD_OCB_TAG and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, AEAD_OCB_TAG, 'AEAD_OCB_TAG', 1)  #502 (line in Coconut source)
                        _coconut_match_set_name_cipher = _coconut_match_temp_23  #502 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_24  #502 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #502 (line in Coconut source)
                            _coconut_match_set_name_taglen = _coconut_match_temp_25[0]  #502 (line in Coconut source)
                            if not _coconut_match_kwargs:  #502 (line in Coconut source)
                                _coconut_match_check_1 = True  #502 (line in Coconut source)
                if _coconut_match_check_1:  #502 (line in Coconut source)
                    taglen = _coconut_match_set_name_taglen  #502 (line in Coconut source)
                    cipher = _coconut_match_set_name_cipher  #502 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #502 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(_ocb(cipher, iv, taglen))  #502 (line in Coconut source)

            if not _coconut_match_check_1:  #503 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #503 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #503 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, AEAD_CCM):  #503 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is AEAD_CCM and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, AEAD_CCM, 'AEAD_CCM', 3)  #503 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_27  #503 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #503 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_28[2]  #503 (line in Coconut source)
                            if not _coconut_match_kwargs:  #503 (line in Coconut source)
                                _coconut_match_check_1 = True  #503 (line in Coconut source)
                if _coconut_match_check_1:  #503 (line in Coconut source)
                    l = _coconut_match_set_name_l  #503 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #503 (line in Coconut source)
                    if len(iv) != 15 - _ccm_number(l):  #503 (line in Coconut source)

                        return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #504 (line in Coconut source)
                    else:  #503 (line in Coconut source)
                        _coconut_match_check_1 = False  #503 (line in Coconut source)

            if not _coconut_match_check_1:  #505 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #505 (line in Coconut source)
                if _coconut_match_args_len == 3:  #505 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #505 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, AEAD_CCM):  #505 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is AEAD_CCM and _coconut.len(_coconut_match_temp_29) == 3 else _coconut_match_data_fields(_coconut_match_temp_29, AEAD_CCM, 'AEAD_CCM', 3)  #505 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #505 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_30[0]  #505 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_30[2]  #505 (line in Coconut source)
                            if not _coconut_match_kwargs:  #505 (line in Coconut source)
                                _coconut_match_check_1 = True  #505 (line in Coconut source)
                if _coconut_match_check_1:  #505 (line in Coconut source)
                    n = _coconut_match_set_name_n  #505 (line in Coconut source)
                    l = _coconut_match_set_name_l  #505 (line in Coconut source)
                    if not 0 <= n < 256**_ccm_number(l):  #505 (line in Coconut source)

                        return _coconut_tail_call_of(CryptoFailed)(CryptoError_ParameterInvalid())  #506 (line in Coconut source)
                    else:  #505 (line in Coconut source)
                        _coconut_match_check_1 = False  #505 (line in Coconut source)

            if not _coconut_match_check_1:  #507 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("cipher" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("iv" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #507 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cipher")  #507 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("iv")  #507 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, AEAD_CCM):  #507 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is AEAD_CCM and _coconut.len(_coconut_match_temp_31) == 3 else _coconut_match_data_fields(_coconut_match_temp_31, AEAD_CCM, 'AEAD_CCM', 3)  #507 (line in Coconut source)
                        _coconut_match_set_name_cipher = _coconut_match_temp_32  #507 (line in Coconut source)
                        _coconut_match_set_name_iv = _coconut_match_temp_33  #507 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #507 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_34[0]  #507 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_34[1]  #507 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_34[2]  #507 (line in Coconut source)
                            if not _coconut_match_kwargs:  #507 (line in Coconut source)
                                _coconut_match_check_1 = True  #507 (line in Coconut source)
                if _coconut_match_check_1:  #507 (line in Coconut source)
                    n = _coconut_match_set_name_n  #507 (line in Coconut source)
                    m = _coconut_match_set_name_m  #507 (line in Coconut source)
                    l = _coconut_match_set_name_l  #507 (line in Coconut source)
                    cipher = _coconut_match_set_name_cipher  #507 (line in Coconut source)
                    iv = _coconut_match_set_name_iv  #507 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(_CCM(cipher, iv, n, _ccm_number(m), _ccm_number(l), b"", b"", b""))  #508 (line in Coconut source)

            if not _coconut_match_check_1:  #509 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #509 (line in Coconut source)
                if _coconut_match_args_len == 3:  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_1 = True  #509 (line in Coconut source)
                if _coconut_match_check_1:  #509 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoFailed)(CryptoError_AEADModeNotSupported())  #509 (line in Coconut source)



            if _coconut_match_check_1 is False:  #492 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _mode', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)
            return None  #492 (line in Coconut source)

    _coconut_recursive_func_0 = _mode  #492 (line in Coconut source)



def _ccm_number(x: _coconut.typing.Union[CCM_M, CCM_L]) -> int:  #512 (line in Coconut source)
    """The number in the name of one of CCM's parameters."""  #513 (line in Coconut source)
    return (int)(type(x).__name__[5:])  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ccm_number)  #512 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _keystream(  #517 (line in Coconut source)
    cipher: BlockCipher128,  #518 (line in Coconut source)
    counter: _coconut.typing.Callable[[int], bytes],  #519 (line in Coconut source)
    offset: int,  #520 (line in Coconut source)
    b: bytes  #521 (line in Coconut source)
    ) -> bytes:  #522 (line in Coconut source)
    """b, xor what the counters are encrypted as, from a byte on."""  #523 (line in Coconut source)
    _coconut_where_counters_1 = b"".join(  #525 (line in Coconut source)
        map(counter, range(offset // 16, -(-(offset + len(b)) // 16))))  #526 (line in Coconut source)


    return _coconut_tail_call_of(xor)(b, cipher.__ecbEncrypt__(_coconut_where_counters_1)[offset % 16:])  #524 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keystream)  #517 (line in Coconut source)


def _padded(b: bytes) -> bytes:  #530 (line in Coconut source)
    return b + b"\0" * (-len(b) % 16)  #530 (line in Coconut source)


# GCM (NIST's SP 800-38D):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #530 (line in Coconut source)


class _GCM(_coconut.NamedTuple("_GCM", [("cipher", 'BlockCipher128'), ("table", '_coconut.typing.Sequence[dict[str, int]]'), ("start", 'bytes'), ("header", 'bytes'), ("output", 'bytes')]),  #536 (line in Coconut source)
    AEAD):  #542 (line in Coconut source)
    """
    The table has what GHASH multiplies by, the start is the first counter, and the
    output what's been encrypted.
    """  #546 (line in Coconut source)

    __slots__ = ()  #536 (line in Coconut source)
    _coconut_is_data = True  #536 (line in Coconut source)
    __match_args__ = ('cipher', 'table', 'start', 'header', 'output')  #536 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #536 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #536 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #536 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #536 (line in Coconut source)
    def __eq__(self, other):  #536 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #536 (line in Coconut source)
    def __hash__(self):  #536 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        cipher: BlockCipher128  #536 (line in Coconut source)
        table: _coconut.typing.Sequence[dict[str, int]]  #536 (line in Coconut source)
        start: bytes  #536 (line in Coconut source)
        header: bytes  #536 (line in Coconut source)
        output: bytes  #536 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #536 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #536 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #536 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #536 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #536 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cipher, table, start, header, output,) = _coconut.data_field_getters(5)  #536 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #536 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #536 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #536 (line in Coconut source)
        __iter_getitem__ = None  #536 (line in Coconut source)

    @_coconut_tco  #548 (line in Coconut source)
    def __aeadAppendHeader__(self, aad: bytes, /) -> AEAD:  #548 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(header=self.header + aad)  #549 (line in Coconut source)


    @_coconut_tco  #551 (line in Coconut source)
    def _combine(self, b: bytes) -> bytes:  #551 (line in Coconut source)
        if len(self.output) + len(b) > 2**36 - 32:  #552 (line in Coconut source)
            error("AES-GCM: a message is limited to 2^36 - 32 bytes")  #553 (line in Coconut source)
        prefix, first = self.start[:12], _number(self.start[12:])  #554 (line in Coconut source)
        counter = lambda i: prefix + ((first + 1 + i) % 2**32).to_bytes(4, "big")  #555 (line in Coconut source)
        return _coconut_tail_call_of(_keystream)(self.cipher, counter, len(self.output), b)  #556 (line in Coconut source)


    def __aeadEncrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #558 (line in Coconut source)
        _coconut_where_encrypted_0 = self._combine(b)  #560 (line in Coconut source)

        return (_coconut_where_encrypted_0, self._replace(output=self.output + _coconut_where_encrypted_0))  #559 (line in Coconut source)


    def __aeadDecrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #562 (line in Coconut source)
        return (self._combine(b), self._replace(output=self.output + b))  #563 (line in Coconut source)


    def __aeadFinalize__(self, taglen: int, /) -> AuthTag:  #565 (line in Coconut source)
        _coconut_where_lengths_0 = ((len(self.header) * 8) << 64) | (len(self.output) * 8)  #567 (line in Coconut source)
        _coconut_where_hashed_0 = _ghash(  #568 (line in Coconut source)
            self.table,  #569 (line in Coconut source)
            _padded(self.header) + _padded(self.output) + _block(_coconut_where_lengths_0))  #570 (line in Coconut source)


        return AuthTag(xor(self.cipher.__ecbEncrypt__(self.start), _coconut_where_hashed_0)[:taglen])  #566 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cipher', 'table', 'start', 'header', 'output'))  #568 (line in Coconut source)

def _gcm(cipher: BlockCipher128, iv: bytes) -> _GCM:  #574 (line in Coconut source)
    _coconut_where_table_0 = _ghash_table((_number)(cipher.__ecbEncrypt__(b"\0" * 16)))  #576 (line in Coconut source)
    _coconut_where_start_1 = (  #577 (line in Coconut source)
        iv + b"\0\0\0\1"  #578 (line in Coconut source)
        if len(iv) == 12  #579 (line in Coconut source)
        else _ghash(_coconut_where_table_0, _padded(iv) + _block(len(iv) * 8)))  #580 (line in Coconut source)


    return _GCM(cipher, _coconut_where_table_0, _coconut_where_start_1, b"", b"")  #575 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gcm)  #574 (line in Coconut source)


def _ghash_table(h: int) -> _coconut.typing.Sequence[dict[str, int]]:  #584 (line in Coconut source)
    """
    The products of h and each hexadecimal digit, for each of a block's 32 of them.
    The highest bit is the coefficient of x ** 0.
    """  #588 (line in Coconut source)
    _coconut_where_halved_0 = lambda n: (n >> 1) ^ ((n & 1) * (0xe1 << 120))  #598 (line in Coconut source)


    return [{  #589 (line in Coconut source)
            f"{digit:x}": reduce(  #591 (line in Coconut source)
                (_coconut.operator.xor), [p for p, bit in zip(four, (8, 4, 2, 1)) if digit & bit], 0)  #592 (line in Coconut source)
            for digit in range(16)}  #594 (line in Coconut source)
        for four in groupsof(4, _coconut_iter_getitem(iterate(_coconut_where_halved_0, h), _coconut.slice(None, 128)))]  #596 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ghash_table)  #584 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _ghash(table: _coconut.typing.Sequence[dict[str, int]], b: bytes) -> bytes:  #601 (line in Coconut source)
    _coconut_where_step_0 = lambda y, block: (  #603 (line in Coconut source)
        (reduce)((_coconut.operator.xor), map((_coconut.operator.getitem), table, f"{y ^ _number(block):032x}")))  #604 (line in Coconut source)


    # CCM (RFC 3610):


    return _coconut_tail_call_of(_block)(reduce(_coconut_where_step_0, _blocks(16, b), 0))  #602 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ghash)  #601 (line in Coconut source)


class _CCM(_coconut.NamedTuple("_CCM", [("cipher", 'BlockCipher128'), ("nonce", 'bytes'), ("length", 'int'), ("m", 'int'), ("l", 'int'), ("header", 'bytes'), ("plain", 'bytes'), ("output", 'bytes')]),  #611 (line in Coconut source)
    AEAD):  #620 (line in Coconut source)
    """The parameters, and what there has been so far of the header and the message."""  #621 (line in Coconut source)

    __slots__ = ()  #611 (line in Coconut source)
    _coconut_is_data = True  #611 (line in Coconut source)
    __match_args__ = ('cipher', 'nonce', 'length', 'm', 'l', 'header', 'plain', 'output')  #611 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #611 (line in Coconut source)
    def __eq__(self, other):  #611 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #611 (line in Coconut source)
    def __hash__(self):  #611 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #611 (line in Coconut source)
    if not TYPE_CHECKING:  #611 (line in Coconut source)
        cipher: BlockCipher128  #611 (line in Coconut source)
        nonce: bytes  #611 (line in Coconut source)
        length: int  #611 (line in Coconut source)
        m: int  #611 (line in Coconut source)
        l: int  #611 (line in Coconut source)
        header: bytes  #611 (line in Coconut source)
        plain: bytes  #611 (line in Coconut source)
        output: bytes  #611 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #611 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #611 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #611 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #611 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #611 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cipher, nonce, length, m, l, header, plain, output,) = _coconut.data_field_getters(8)  #611 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #611 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #611 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #611 (line in Coconut source)
        __iter_getitem__ = None  #611 (line in Coconut source)

    def _counter(self, i: int) -> bytes:  #623 (line in Coconut source)
        return bytes([self.l - 1,]) + self.nonce + i.to_bytes(self.l, "big")  #624 (line in Coconut source)


    @_coconut_tco  #626 (line in Coconut source)
    def _combine(self, b: bytes) -> bytes:  #626 (line in Coconut source)
        return _coconut_tail_call_of(_keystream)(self.cipher, lambda i: self._counter(i + 1), len(self.plain), b)  #627 (line in Coconut source)


    @_coconut_tco  #629 (line in Coconut source)
    def __aeadAppendHeader__(self, aad: bytes, /) -> AEAD:  #629 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(header=self.header + aad)  #630 (line in Coconut source)


    def __aeadEncrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #632 (line in Coconut source)
        return (self._combine(b), self._replace(plain=self.plain + b))  #633 (line in Coconut source)


    def __aeadDecrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #635 (line in Coconut source)
        _coconut_where_plain_0 = self._combine(b)  #637 (line in Coconut source)

        return (_coconut_where_plain_0, self._replace(plain=self.plain + _coconut_where_plain_0))  #636 (line in Coconut source)


    def __aeadFinalize__(self, taglen: int, /) -> AuthTag:  #639 (line in Coconut source)
        """The tag, which is empty, and so right for nothing, if the length is wrong."""  #640 (line in Coconut source)
        _coconut_where_flags_0 = (0x40 if self.header else 0) + 8 * ((self.m - 2) // 2) + self.l - 1  #646 (line in Coconut source)
        _coconut_where_first_1 = bytes([_coconut_where_flags_0,]) + self.nonce + self.length.to_bytes(self.l, "big")  #647 (line in Coconut source)
        _coconut_where_mac_0 = (_coconut_iter_getitem(((_chained)(self.cipher, b"\0" * 16,  #650 (line in Coconut source)
            _coconut_where_first_1 + _padded(_ccm_header(self.header)) + _padded(self.plain))), (-1)))  #649 (line in Coconut source)


        return (  #641 (line in Coconut source)
            AuthTag(xor(_coconut_where_mac_0, self.cipher.__ecbEncrypt__(self._counter(0)))[:taglen])  #642 (line in Coconut source)
            if len(self.plain) == self.length  #643 (line in Coconut source)
            else AuthTag(b""))  #644 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cipher', 'nonce', 'length', 'm', 'l', 'header', 'plain', 'output'))  #648 (line in Coconut source)

if TYPE_CHECKING:  #655 (line in Coconut source)
    def _ccm_header(aad: bytes) -> bytes:  #655 (line in Coconut source)
        """What's authenticated of a header: its length, and then the header."""  #655 (line in Coconut source)

        if _coconut.bool():  #658 (line in Coconut source)
            return b""  #658 (line in Coconut source)
        if len(aad) < 0xff00:  #659 (line in Coconut source)
            return len(aad).to_bytes(2, "big") + aad  #659 (line in Coconut source)
        return b"\xff\xfe" + len(aad).to_bytes(4, "big") + aad  #660 (line in Coconut source)


# OCB (RFC 7253):


else:  #655 (line in Coconut source)
    @_coconut_match_params('0 aad', {"aad": 'bytes', "return": 'bytes'})  #655 (line in Coconut source)
    def _ccm_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #655 (line in Coconut source)
        """What's authenticated of a header: its length, and then the header."""  #655 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #655 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #655 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #655 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #655 (line in Coconut source)
        if not _coconut_match_check_2:  #658 (line in Coconut source)
            if _coconut_match_args_len == 1:  #658 (line in Coconut source)
                if _coconut_match_args[0] == b"":  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_2 = True  #658 (line in Coconut source)
            if _coconut_match_check_2:  #658 (line in Coconut source)

                return b""  #658 (line in Coconut source)

        if not _coconut_match_check_2:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("aad" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("aad")  #659 (line in Coconut source)
                _coconut_match_set_name_aad = _coconut_match_temp_35  #659 (line in Coconut source)
                if not _coconut_match_kwargs:  #659 (line in Coconut source)
                    _coconut_match_check_2 = True  #659 (line in Coconut source)
            if _coconut_match_check_2:  #659 (line in Coconut source)
                aad = _coconut_match_set_name_aad  #659 (line in Coconut source)
                if len(aad) < 0xff00:  #659 (line in Coconut source)

                    return len(aad).to_bytes(2, "big") + aad  #659 (line in Coconut source)
                else:  #659 (line in Coconut source)
                    _coconut_match_check_2 = False  #659 (line in Coconut source)

        if not _coconut_match_check_2:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("aad" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("aad")  #660 (line in Coconut source)
                _coconut_match_set_name_aad = _coconut_match_temp_36  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_2 = True  #660 (line in Coconut source)
            if _coconut_match_check_2:  #660 (line in Coconut source)
                aad = _coconut_match_set_name_aad  #660 (line in Coconut source)

                return b"\xff\xfe" + len(aad).to_bytes(4, "big") + aad  #660 (line in Coconut source)






        if _coconut_match_check_2 is False:  #655 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ccm_header', _coconut_match_args, _coconut_match_kwargs)  #655 (line in Coconut source)




class _OCB(_coconut.NamedTuple("_OCB", [("cipher", 'BlockCipher128'), ("star", 'int'), ("taglen", 'int'), ("offset", 'int'), ("blocks", 'int'), ("checksum", 'int'), ("header", 'bytes'), ("done", 'bool')]),  #666 (line in Coconut source)
    AEAD):  #675 (line in Coconut source)
    """
    Star is what the zero block is encrypted as, from which the others that offsets
    are made from come, and blocks how many there have been.
    """  #679 (line in Coconut source)

    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('cipher', 'star', 'taglen', 'offset', 'blocks', 'checksum', 'header', 'done')  #666 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        cipher: BlockCipher128  #666 (line in Coconut source)
        star: int  #666 (line in Coconut source)
        taglen: int  #666 (line in Coconut source)
        offset: int  #666 (line in Coconut source)
        blocks: int  #666 (line in Coconut source)
        checksum: int  #666 (line in Coconut source)
        header: bytes  #666 (line in Coconut source)
        done: bool  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cipher, star, taglen, offset, blocks, checksum, header, done,) = _coconut.data_field_getters(8)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #666 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #666 (line in Coconut source)
        __iter_getitem__ = None  #666 (line in Coconut source)

    @_coconut_tco  #681 (line in Coconut source)
    def __aeadAppendHeader__(self, aad: bytes, /) -> AEAD:  #681 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(header=self.header + aad)  #682 (line in Coconut source)


    def _run(self, encrypting: bool, b: bytes) -> (_coconut.typing.Tuple[bytes, AEAD]):  #684 (line in Coconut source)
        if b and self.done:  #685 (line in Coconut source)
            error("AEAD_OCB: only the last piece of a message can end inside of a block")  #686 (line in Coconut source)
        whole, rest = b[:len(b) // 16 * 16], b[len(b) // 16 * 16:]  #687 (line in Coconut source)
        offsets = (  #688 (line in Coconut source)
            (list)(  #690 (line in Coconut source)
            _coconut_iter_getitem(_ocb_offsets(self.star, self.blocks, self.offset), _coconut.slice(None, len(whole) // 16))))  #689 (line in Coconut source)
        masks = b"".join(map(_block, offsets))  #692 (line in Coconut source)
        run = self.cipher.__ecbEncrypt__ if encrypting else self.cipher.__ecbDecrypt__  #693 (line in Coconut source)
        output = xor(run(xor(whole, masks)), masks)  #694 (line in Coconut source)
        last = offsets[-1] if offsets else self.offset  #695 (line in Coconut source)
        last_star = last ^ self.star  #696 (line in Coconut source)
        end = xor(rest, self.cipher.__ecbEncrypt__(_block(last_star))) if rest else b""  #697 (line in Coconut source)
        plain = (whole, rest) if encrypting else (output, end)  #698 (line in Coconut source)
        sums = map(_number, _blocks(16, plain[0]))  #699 (line in Coconut source)
        ending = _number(_padded(plain[1] + b"\x80")) if rest else 0  #700 (line in Coconut source)
        return output + end, self._replace(  #701 (line in Coconut source)
            offset=last_star if rest else last,  #702 (line in Coconut source)
            blocks=self.blocks + len(offsets),  #703 (line in Coconut source)
            checksum=reduce((_coconut.operator.xor), sums, self.checksum) ^ ending,  #704 (line in Coconut source)
            done=self.done or bool(rest))  #705 (line in Coconut source)


    @_coconut_tco  #708 (line in Coconut source)
    def __aeadEncrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #708 (line in Coconut source)
        return _coconut_tail_call_of(self._run)(True, b)  #708 (line in Coconut source)


    @_coconut_tco  #710 (line in Coconut source)
    def __aeadDecrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #710 (line in Coconut source)
        return _coconut_tail_call_of(self._run)(False, b)  #710 (line in Coconut source)


    def __aeadFinalize__(self, taglen: int, /) -> AuthTag:  #712 (line in Coconut source)
        _coconut_where_size_3 = min(taglen, self.taglen)  #714 (line in Coconut source)
        _coconut_where_ending_0 = self.checksum ^ self.offset ^ _double(self.star)  #715 (line in Coconut source)
        _coconut_where_hashed_1 = _block(_ocb_hash(self.cipher, self.star, self.header))  #716 (line in Coconut source)


        return AuthTag(xor(self.cipher.__ecbEncrypt__(_block(_coconut_where_ending_0)), _coconut_where_hashed_1)[:_coconut_where_size_3])  #713 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cipher', 'star', 'taglen', 'offset', 'blocks', 'checksum', 'header', 'done'))  #716 (line in Coconut source)

def _ocb(cipher: BlockCipher128, iv: bytes, taglen: int) -> _OCB:  #719 (line in Coconut source)
    _coconut_where_star_0 = (_number)(cipher.__ecbEncrypt__(b"\0" * 16))  #721 (line in Coconut source)
    _coconut_where_nonce_0 = _number(iv) | (1 << (8 * len(iv))) | ((taglen * 8 % 128) << 121)  #722 (line in Coconut source)
    _coconut_where_bottom_0 = _coconut_where_nonce_0 & 63  #723 (line in Coconut source)
    _coconut_where_top_0 = cipher.__ecbEncrypt__(_block(_coconut_where_nonce_0 ^ _coconut_where_bottom_0))  #724 (line in Coconut source)
    _coconut_where_stretch_0 = _coconut_where_top_0 + xor(_coconut_where_top_0[:8], _coconut_where_top_0[1:9])  #725 (line in Coconut source)
    _coconut_where_offset_0 = (_number(_coconut_where_stretch_0) >> (64 - _coconut_where_bottom_0)) % 2**128  #726 (line in Coconut source)


    return _OCB(cipher, _coconut_where_star_0, taglen, _coconut_where_offset_0, 0, 0, b"", False)  #720 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ocb)  #719 (line in Coconut source)


def _ocb_offsets(star: int, done: int, offset: int) -> _coconut.typing.Iterable[int]:  #729 (line in Coconut source)
    """The offsets of the blocks after the first few, the last of which had offset."""  #730 (line in Coconut source)
    _coconut_where_ls_0 = iterate(_double, _double(_double(star)))  #737 (line in Coconut source)


    return (  #731 (line in Coconut source)
        _coconut_iter_getitem(((scan)((_coconut.operator.xor),  #734 (line in Coconut source)
        (map)(lambda i: _coconut_iter_getitem(_coconut_where_ls_0, (i & -i).bit_length() - 1),  #733 (line in Coconut source)
        _itertools.count(done + 1))  #732 (line in Coconut source)
        , offset)), (_coconut.slice(1, None))))  #734 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ocb_offsets)  #729 (line in Coconut source)


def _ocb_hash(cipher: BlockCipher128, star: int, aad: bytes) -> int:  #740 (line in Coconut source)
    _coconut_where_whole_0, _coconut_where_rest_0 = aad[:len(aad) // 16 * 16], aad[len(aad) // 16 * 16:]  #746 (line in Coconut source)
    _coconut_where_offsets_0 = (list)(_coconut_iter_getitem(_ocb_offsets(star, 0, 0), _coconut.slice(None, len(_coconut_where_whole_0) // 16)))  #747 (line in Coconut source)
    _coconut_where_end_0 = [(_coconut_where_offsets_0[-1] if _coconut_where_offsets_0 else 0) ^ star,] if _coconut_where_rest_0 else []  #748 (line in Coconut source)
    _coconut_where_masks_0 = _coconut_where_offsets_0 + _coconut_where_end_0  #749 (line in Coconut source)
    _coconut_where_blocks_0 = _coconut_where_whole_0 + (_padded(_coconut_where_rest_0 + b"\x80") if _coconut_where_rest_0 else b"")  #750 (line in Coconut source)


    return ((reduce)((_coconut.operator.xor),  #744 (line in Coconut source)
        (map)(_number,  #743 (line in Coconut source)
        (_blocks)(16,  #742 (line in Coconut source)
        cipher.__ecbEncrypt__(xor(_coconut_where_blocks_0, b"".join(map(_block, _coconut_where_masks_0))))))  #741 (line in Coconut source)
        , 0))  #744 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ocb_hash)  #740 (line in Coconut source)


__all__ = [  #753 (line in Coconut source)
    "Cipher",  #754 (line in Coconut source)
    "BlockCipher",  #755 (line in Coconut source)
    "BlockCipher128",  #756 (line in Coconut source)
    "cipherInit",  #757 (line in Coconut source)
    "cipherName",  #758 (line in Coconut source)
    "cipherKeySize",  #759 (line in Coconut source)
    "blockSize",  #760 (line in Coconut source)
    "KeySizeSpecifier",  #761 (line in Coconut source)
    "KeySizeRange",  #762 (line in Coconut source)
    "KeySizeEnum",  #763 (line in Coconut source)
    "KeySizeFixed",  #764 (line in Coconut source)
    "IV",  #765 (line in Coconut source)
    "makeIV",  #766 (line in Coconut source)
    "nullIV",  #767 (line in Coconut source)
    "ivAdd",  #768 (line in Coconut source)
    "ecbEncrypt",  #769 (line in Coconut source)
    "ecbDecrypt",  #770 (line in Coconut source)
    "cbcEncrypt",  #771 (line in Coconut source)
    "cbcDecrypt",  #772 (line in Coconut source)
    "cfbEncrypt",  #773 (line in Coconut source)
    "cfbDecrypt",  #774 (line in Coconut source)
    "ctrCombine",  #775 (line in Coconut source)
    "xtsEncrypt",  #776 (line in Coconut source)
    "xtsDecrypt",  #777 (line in Coconut source)
    "AEADMode",  #778 (line in Coconut source)
    "AEAD_OCB",  #779 (line in Coconut source)
    "AEAD_OCB_TAG",  #780 (line in Coconut source)
    "AEAD_CCM",  #781 (line in Coconut source)
    "AEAD_EAX",  #782 (line in Coconut source)
    "AEAD_CWC",  #783 (line in Coconut source)
    "AEAD_GCM",  #784 (line in Coconut source)
    "CCM_M",  #785 (line in Coconut source)
    "CCM_M4",  #786 (line in Coconut source)
    "CCM_M6",  #787 (line in Coconut source)
    "CCM_M8",  #788 (line in Coconut source)
    "CCM_M10",  #789 (line in Coconut source)
    "CCM_M12",  #790 (line in Coconut source)
    "CCM_M14",  #791 (line in Coconut source)
    "CCM_M16",  #792 (line in Coconut source)
    "CCM_L",  #793 (line in Coconut source)
    "CCM_L2",  #794 (line in Coconut source)
    "CCM_L3",  #795 (line in Coconut source)
    "CCM_L4",  #796 (line in Coconut source)
    "AEAD",  #797 (line in Coconut source)
    "AuthTag",  #798 (line in Coconut source)
    "aeadInit",  #799 (line in Coconut source)
    "aeadAppendHeader",  #800 (line in Coconut source)
    "aeadEncrypt",  #801 (line in Coconut source)
    "aeadDecrypt",  #802 (line in Coconut source)
    "aeadFinalize",  #803 (line in Coconut source)
    "aeadSimpleEncrypt",  #804 (line in Coconut source)
    "aeadSimpleDecrypt",  #805 (line in Coconut source)
    "tryAeadSimpleDecrypt"]  #806 (line in Coconut source)
