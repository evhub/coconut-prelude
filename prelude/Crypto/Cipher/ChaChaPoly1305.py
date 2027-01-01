#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x22ed209e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Crypto/Cipher/ChaChaPoly1305.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Cipher.ChaChaPoly1305 (the crypton package): RFC 8439's way to encrypt a
message with ChaCha20 so that changing it, or its header, doesn't go unnoticed.

    aead = throwCryptoError(aeadChacha20poly1305Init(key, nonce))
    tag, encrypted = aeadSimpleEncrypt(aead, header, message, 16)
    aeadSimpleDecrypt(aead, header, encrypted, tag) == Just(message)

Never use a nonce twice with the same key. `nonce24` and `initializeX` are
XChaCha20-Poly1305, whose nonces are long enough to be chosen at random; the steps
of both are

    state = appendAAD(header, initializeX(key, nonce)) |> finalizeAAD
    encrypted, after = encrypt(message, state)
    tag = finalize(after)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import builtins as _builtins  #18 (line in Coconut source)

from prelude.base.classes import liftA2  #20 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.Crypto.Cipher.Types import AEAD  #22 (line in Coconut source)
from prelude.Crypto.Cipher.Types import AuthTag  #22 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_IvSizeInvalid  #23 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_KeySizeInvalid  #23 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #23 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #23 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #23 (line in Coconut source)
from prelude.Crypto.Error import throwCryptoError  #23 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #31 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #31 (line in Coconut source)
from prelude.Data.ByteArray import convert  #31 (line in Coconut source)
from prelude.Data.ByteArray import take  #31 (line in Coconut source)
import prelude.Crypto.Cipher.ChaCha as _ChaCha  #37 (line in Coconut source)
import prelude.Crypto.MAC.Poly1305 as _Poly1305  #38 (line in Coconut source)


class Key(_coconut.NamedTuple("Key", [("bytes", 'ScrubbedBytes')])):  #41 (line in Coconut source)
    """
    data Key
    """  #44 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('bytes',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        bytes: ScrubbedBytes  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __bytes__(self) -> _builtins.bytes:  #46 (line in Coconut source)
        return _coconut_tail_call_of(convert)(self.bytes)  #46 (line in Coconut source)


    def __repr__(self) -> str:  #48 (line in Coconut source)
        return "<Key>"  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #48 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def key(b: ByteArrayAccess) -> CryptoFailable[Key]:  #51 (line in Coconut source)
        """
    key :: ByteArrayAccess ba => ba -> CryptoFailable Key
    -- 32 bytes
    """  #51 (line in Coconut source)

        if len(convert(b)) == 32:  #57 (line in Coconut source)
            return CryptoPassed(Key(ScrubbedBytes(convert(b))))  #57 (line in Coconut source)
        return CryptoFailed(CryptoError_KeySizeInvalid())  #58 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 b', {"b": 'ByteArrayAccess', "return": 'CryptoFailable[Key]'})  #51 (line in Coconut source)
    def key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    key :: ByteArrayAccess ba => ba -> CryptoFailable Key
    -- 32 bytes
    """  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #57 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                b = _coconut_match_set_name_b  #57 (line in Coconut source)
                if len(convert(b)) == 32:  #57 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(Key(ScrubbedBytes(convert(b))))  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_KeySizeInvalid())  #58 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def key', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




class Nonce(_coconut.NamedTuple("Nonce", [("bytes", 'bytes'), ("constant", 'int')])):  #61 (line in Coconut source)
    """
    data Nonce
    -- 12 bytes, the first few of which stay the same
    """  #65 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('bytes', 'constant')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        bytes: bytes  #61 (line in Coconut source)
        constant: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes, constant,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    def __bytes__(self) -> _builtins.bytes:  #67 (line in Coconut source)
        return self.bytes  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes', 'constant'))  #67 (line in Coconut source)

class XNonce(_coconut.NamedTuple("XNonce", [("bytes", 'bytes')])):  #70 (line in Coconut source)
    """
    data XNonce
    """  #73 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('bytes',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        bytes: bytes  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __bytes__(self) -> _builtins.bytes:  #75 (line in Coconut source)
        return self.bytes  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #75 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def nonce12(iv: ByteArrayAccess) -> CryptoFailable[Nonce]:  #78 (line in Coconut source)
        """
    nonce12 :: ByteArrayAccess iv => iv -> CryptoFailable Nonce
    """  #78 (line in Coconut source)

        if len(convert(iv)) == 12:  #83 (line in Coconut source)
            return CryptoPassed(Nonce(convert(iv), 0))  #83 (line in Coconut source)
        return CryptoFailed(CryptoError_IvSizeInvalid())  #84 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 iv', {"iv": 'ByteArrayAccess', "return": 'CryptoFailable[Nonce]'})  #78 (line in Coconut source)
    def nonce12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    nonce12 :: ByteArrayAccess iv => iv -> CryptoFailable Nonce
    """  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("iv" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("iv")  #83 (line in Coconut source)
                _coconut_match_set_name_iv = _coconut_match_temp_1  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                iv = _coconut_match_set_name_iv  #83 (line in Coconut source)
                if len(convert(iv)) == 12:  #83 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(Nonce(convert(iv), 0))  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_1 = False  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #84 (line in Coconut source)



        if _coconut_match_check_1 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nonce12', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def nonce8(constant: ByteArrayAccess, iv: ByteArrayAccess) -> CryptoFailable[Nonce]:  #87 (line in Coconut source)
        """
    nonce8 :: ByteArrayAccess ba => ba -> ba -> CryptoFailable Nonce
    -- from 4 bytes that stay the same and 8 others
    """  #87 (line in Coconut source)

        if len(convert(constant)) == 4 and len(convert(iv)) == 8:  #93 (line in Coconut source)
            return CryptoPassed(Nonce(convert(constant) + convert(iv), 4))  #94 (line in Coconut source)
        return CryptoFailed(CryptoError_IvSizeInvalid())  #95 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 constant, iv', {"constant": 'ByteArrayAccess', "iv": 'ByteArrayAccess', "return": 'CryptoFailable[Nonce]'})  #87 (line in Coconut source)
    def nonce8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    nonce8 :: ByteArrayAccess ba => ba -> ba -> CryptoFailable Nonce
    -- from 4 bytes that stay the same and 8 others
    """  #87 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("constant" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("iv" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("constant")  #93 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("iv")  #93 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_match_temp_2  #93 (line in Coconut source)
                _coconut_match_set_name_iv = _coconut_match_temp_3  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_2 = True  #93 (line in Coconut source)
            if _coconut_match_check_2:  #93 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #93 (line in Coconut source)
                iv = _coconut_match_set_name_iv  #93 (line in Coconut source)
                if len(convert(constant)) == 4 and len(convert(iv)) == 8:  #93 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(Nonce(convert(constant) + convert(iv), 4))  #94 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_2 = False  #93 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #95 (line in Coconut source)



        if _coconut_match_check_2 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nonce8', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def nonce24(iv: ByteArrayAccess) -> CryptoFailable[XNonce]:  #98 (line in Coconut source)
        """
    nonce24 :: ByteArrayAccess ba => ba -> CryptoFailable XNonce
    """  #98 (line in Coconut source)

        if len(convert(iv)) == 24:  #103 (line in Coconut source)
            return CryptoPassed(XNonce(convert(iv)))  #103 (line in Coconut source)
        return CryptoFailed(CryptoError_IvSizeInvalid())  #104 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 iv', {"iv": 'ByteArrayAccess', "return": 'CryptoFailable[XNonce]'})  #98 (line in Coconut source)
    def nonce24(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    nonce24 :: ByteArrayAccess ba => ba -> CryptoFailable XNonce
    """  #98 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_3:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("iv" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("iv")  #103 (line in Coconut source)
                _coconut_match_set_name_iv = _coconut_match_temp_4  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_3 = True  #103 (line in Coconut source)
            if _coconut_match_check_3:  #103 (line in Coconut source)
                iv = _coconut_match_set_name_iv  #103 (line in Coconut source)
                if len(convert(iv)) == 24:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(XNonce(convert(iv)))  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_3 = False  #103 (line in Coconut source)

        if not _coconut_match_check_3:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_3 = True  #104 (line in Coconut source)
            if _coconut_match_check_3:  #104 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_IvSizeInvalid())  #104 (line in Coconut source)



        if _coconut_match_check_3 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nonce24', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def incrementNonce(nonce: Nonce) -> Nonce:  #107 (line in Coconut source)
    """
    incrementNonce :: Nonce -> Nonce
    -- the next one, for a counter that starts at its smallest byte
    """  #111 (line in Coconut source)
    _coconut_where_counter_0 = nonce.bytes[nonce.constant:]  #113 (line in Coconut source)
    _coconut_where_size_0 = len(_coconut_where_counter_0)  #114 (line in Coconut source)
    _coconut_where_after_0 = (int.from_bytes(_coconut_where_counter_0, "little") + 1) % 256**_coconut_where_size_0  #115 (line in Coconut source)
    _coconut_where_counted_0 = _coconut_where_after_0.to_bytes(_coconut_where_size_0, "little")  #116 (line in Coconut source)


    return _coconut_tail_call_of(nonce._replace)(bytes=nonce.bytes[:nonce.constant] + _coconut_where_counted_0)  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(incrementNonce)  #107 (line in Coconut source)


class State(_coconut.NamedTuple("State", [("cipher", '_ChaCha.State'), ("mac", '_Poly1305.State'), ("header", 'int'), ("size", 'int'), ("limit", 'int')])):  #119 (line in Coconut source)
    """
    data State
    -- with the lengths of the header and of what's been encrypted, and how long that
    --  can be before the cipher's counter starts again
    """  #130 (line in Coconut source)

    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('cipher', 'mac', 'header', 'size', 'limit')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        cipher: _ChaCha.State  #119 (line in Coconut source)
        mac: _Poly1305.State  #119 (line in Coconut source)
        header: int  #119 (line in Coconut source)
        size: int  #119 (line in Coconut source)
        limit: int  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cipher, mac, header, size, limit,) = _coconut.data_field_getters(5)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

    def __repr__(self) -> str:  #132 (line in Coconut source)
        return "<State>"  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cipher', 'mac', 'header', 'size', 'limit'))  #132 (line in Coconut source)

if TYPE_CHECKING:  #135 (line in Coconut source)
    ChaCha20Poly1305 = _coconut.TypeAliasType("ChaCha20Poly1305", 'State')  # type: _coconut.typing.TypeAlias  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    ChaCha20Poly1305 = _coconut_type_alias('ChaCha20Poly1305', 'State', _coconut.globals())  #135 (line in Coconut source)



def _start(limit: int, cipher: _ChaCha.State) -> State:  #138 (line in Coconut source)
    """The first block of the stream is what the code's key comes from."""  #139 (line in Coconut source)
    _coconut_where_block_0, _coconut_where_after_1 = _ChaCha.generate(cipher, 64)  #141 (line in Coconut source)
    _coconut_where_mac_key_0 = throwCryptoError(_Poly1305.key(take(32, _coconut_where_block_0)))  #142 (line in Coconut source)


    return State(_coconut_where_after_1, _Poly1305.initialize(_coconut_where_mac_key_0), 0, 0, limit)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def initialize(k: Key, nonce: Nonce) -> State:  #145 (line in Coconut source)
    """
    initialize :: Key -> Nonce -> State
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_start)(2**38 - 64, _ChaCha.initialize(20, bytes(k), nonce.bytes))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def initializeX(k: Key, nonce: XNonce) -> State:  #152 (line in Coconut source)
    """
    initializeX :: Key -> XNonce -> State
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_start)(2**64 - 1, _ChaCha.initializeX(20, bytes(k), nonce.bytes))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initializeX)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def appendAAD(header: ByteArrayAccess, state: State) -> State:  #159 (line in Coconut source)
    """
    appendAAD :: ByteArrayAccess ba => ba -> State -> State
    -- adds to the header, which isn't encrypted but can't be changed either
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(  #164 (line in Coconut source)
        mac=_Poly1305.update(state.mac, header),  #165 (line in Coconut source)
        header=state.header + len(convert(header)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendAAD)  #159 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def finalizeAAD(state: State) -> State:  #170 (line in Coconut source)
    """
    finalizeAAD :: State -> State
    -- after the header, and before the message
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(mac=_Poly1305.update(state.mac, _padding(state.header)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalizeAAD)  #170 (line in Coconut source)


def _padding(size: int) -> bytes:  #178 (line in Coconut source)
    return b"\0" * (-size % 16)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padding)  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _fitting(b: ByteArrayAccess, state: State) -> bytes:  #181 (line in Coconut source)
    """A message, if the nonce's counter goes on for long enough for it."""  #182 (line in Coconut source)
    _coconut_where_message_0 = convert(b)  #190 (line in Coconut source)


    if len(_coconut_where_message_0) <= state.limit - state.size:  #185 (line in Coconut source)
        return _coconut_where_message_0  #185 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #186 (line in Coconut source)
            "ChaChaPoly1305: message longer than the nonce's counter allows")  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitting)  #181 (line in Coconut source)


def encrypt(b: ByteArrayAccess, state: State) -> (_coconut.typing.Tuple[bytes, State]):  #193 (line in Coconut source)
    """
    encrypt :: ByteArray ba => ba -> State -> (ba, State)
    """  #196 (line in Coconut source)
    _coconut_where_encrypted_0, _coconut_where_cipher_0 = _ChaCha.combine(state.cipher, _fitting(b, state))  #198 (line in Coconut source)


    return (_coconut_where_encrypted_0, _after(state, _coconut_where_cipher_0, _coconut_where_encrypted_0))  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encrypt)  #193 (line in Coconut source)


def decrypt(b: ByteArrayAccess, state: State) -> (_coconut.typing.Tuple[bytes, State]):  #201 (line in Coconut source)
    """
    decrypt :: ByteArray ba => ba -> State -> (ba, State)
    -- don't trust the message before comparing what `finalize` makes with its tag
    """  #205 (line in Coconut source)
    _coconut_where_encrypted_1 = _fitting(b, state)  #207 (line in Coconut source)
    _coconut_where_message_1, _coconut_where_cipher_1 = _ChaCha.combine(state.cipher, _coconut_where_encrypted_1)  #208 (line in Coconut source)


    return (_coconut_where_message_1, _after(state, _coconut_where_cipher_1, _coconut_where_encrypted_1))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decrypt)  #201 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _after(state: State, cipher: _ChaCha.State, encrypted: bytes) -> State:  #211 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(  #212 (line in Coconut source)
        cipher=cipher,  #213 (line in Coconut source)
        mac=_Poly1305.update(state.mac, encrypted),  #214 (line in Coconut source)
        size=state.size + len(encrypted))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def finalize(state: State) -> _Poly1305.Auth:  #219 (line in Coconut source)
    """
    finalize :: State -> Auth
    -- the message's tag
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_Poly1305.finalize)(  #224 (line in Coconut source)
        _Poly1305.updates(  #225 (line in Coconut source)
            state.mac, [  #226 (line in Coconut source)
                _padding(state.size),  #228 (line in Coconut source)
                state.header.to_bytes(8, "little"),  #229 (line in Coconut source)
                state.size.to_bytes(8, "little")]))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #219 (line in Coconut source)


class _AEADState(_coconut.NamedTuple("_AEADState", [("after_header", 'bool'), ("state", 'State')]), AEAD):  #236 (line in Coconut source)
    """Crypto.Cipher.Types' functions for a State, which add what ends the header."""  #237 (line in Coconut source)

    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('after_header', 'state')  #236 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        after_header: bool  #236 (line in Coconut source)
        state: State  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after_header, state,) = _coconut.data_field_getters(2)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #236 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #236 (line in Coconut source)
        __iter_getitem__ = None  #236 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def _ready(self) -> State:  #239 (line in Coconut source)
        if self.after_header:  #240 (line in Coconut source)
            return self.state  #240 (line in Coconut source)
        return _coconut_tail_call_of(finalizeAAD)(self.state)  #240 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __aeadAppendHeader__(self, aad: bytes, /) -> AEAD:  #243 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(state=appendAAD(aad, self.state))  #244 (line in Coconut source)


    def __aeadEncrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #246 (line in Coconut source)
        _coconut_where_encrypted_2, _coconut_where_after_2 = encrypt(b, self._ready())  #248 (line in Coconut source)

        return (_coconut_where_encrypted_2, _AEADState(True, _coconut_where_after_2))  #247 (line in Coconut source)


    def __aeadDecrypt__(self, b: bytes, /) -> (_coconut.typing.Tuple[bytes, AEAD]):  #250 (line in Coconut source)
        _coconut_where_message_2, _coconut_where_after_3 = decrypt(b, self._ready())  #252 (line in Coconut source)

        return (_coconut_where_message_2, _AEADState(True, _coconut_where_after_3))  #251 (line in Coconut source)


    @_coconut_tco  #254 (line in Coconut source)
    def __aeadFinalize__(self, _: int, /) -> AuthTag:  #254 (line in Coconut source)
        return _coconut_tail_call_of(AuthTag)(  #254 (line in Coconut source)
            bytes(finalize(self._ready())))  #255 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after_header', 'state'))  #254 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def aeadChacha20poly1305Init(  #259 (line in Coconut source)
    k: ByteArrayAccess,  #260 (line in Coconut source)
    nonce: ByteArrayAccess  #261 (line in Coconut source)
    ) -> CryptoFailable[AEAD]:  #262 (line in Coconut source)
    """
    aeadChacha20poly1305Init :: (ByteArrayAccess k, ByteArrayAccess n) => k -> n -> CryptoFailable (AEAD ChaCha20Poly1305)
    -- for Crypto.Cipher.Types' functions, with a key of 32 bytes, a nonce of 12, and
    --  tags that are always 16
    """  #267 (line in Coconut source)
    def _coconut_where_started_0(a: Key, n: Nonce) -> AEAD:  #268 (line in Coconut source)
        return _AEADState(False, initialize(a, n))  #269 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_started_0, None, lambda: {"Key": lambda: Key, "Nonce": lambda: Nonce, "AEAD": lambda: AEAD})  #269 (line in Coconut source)


    return _coconut_tail_call_of(liftA2)(_coconut_where_started_0, key(k), nonce12(nonce))  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(aeadChacha20poly1305Init)  #259 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "ChaCha20Poly1305",  #273 (line in Coconut source)
    "Key",  #274 (line in Coconut source)
    "Nonce",  #275 (line in Coconut source)
    "State",  #276 (line in Coconut source)
    "XNonce",  #277 (line in Coconut source)
    "aeadChacha20poly1305Init",  #278 (line in Coconut source)
    "appendAAD",  #279 (line in Coconut source)
    "decrypt",  #280 (line in Coconut source)
    "encrypt",  #281 (line in Coconut source)
    "finalize",  #282 (line in Coconut source)
    "finalizeAAD",  #283 (line in Coconut source)
    "incrementNonce",  #284 (line in Coconut source)
    "initialize",  #285 (line in Coconut source)
    "initializeX",  #286 (line in Coconut source)
    "key",  #287 (line in Coconut source)
    "nonce12",  #288 (line in Coconut source)
    "nonce24",  #289 (line in Coconut source)
    "nonce8"]  #290 (line in Coconut source)
