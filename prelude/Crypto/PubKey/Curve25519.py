#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1723477d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Crypto/PubKey/Curve25519.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.Curve25519 (the crypton package): X25519, which two people who
know each other's public keys get the same secret from (RFC 7748).

    dh(toPublic(theirs), mine) == dh(toPublic(mine), theirs)

This module is meant to be imported qualified.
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



from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_PublicKeySizeInvalid  #11 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_SecretKeySizeInvalid  #11 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_SharedSecretSizeInvalid  #11 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #11 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #11 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #11 (line in Coconut source)
from prelude.Crypto.PubKey.Keys import montgomeryLadder  #19 (line in Coconut source)
from prelude.Crypto.PubKey.Keys import Opaque  #19 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #20 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #21 (line in Coconut source)
from prelude.Data.ByteArray import convert  #21 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #21 (line in Coconut source)


class PublicKey(Opaque):  #24 (line in Coconut source)
    """Bytes that anyone can know."""  #25 (line in Coconut source)


class SecretKey(ScrubbedBytes):  #28 (line in Coconut source)
    """Bytes that aren't shown."""  #29 (line in Coconut source)


class DhSecret(ScrubbedBytes):  #32 (line in Coconut source)
    """
    newtype DhSecret = DhSecret ScrubbedBytes
    -- to be hashed (Crypto.KDF.HKDF), rather than used as it is
    """  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def publicKey(b: ByteArrayAccess) -> CryptoFailable[PublicKey]:  #39 (line in Coconut source)
    """publicKey :: ByteArrayAccess bs => bs -> CryptoFailable PublicKey"""  #40 (line in Coconut source)
    if len(convert(b)) == 32:  #43 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(PublicKey(convert(b)))  #42 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_PublicKeySizeInvalid())  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publicKey)  #39 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def secretKey(b: ByteArrayAccess) -> CryptoFailable[SecretKey]:  #48 (line in Coconut source)
    """secretKey :: ByteArrayAccess bs => bs -> CryptoFailable SecretKey"""  #49 (line in Coconut source)
    if len(convert(b)) == 32:  #52 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(SecretKey(convert(b)))  #51 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_SecretKeySizeInvalid())  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secretKey)  #48 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def dhSecret(b: ByteArrayAccess) -> CryptoFailable[DhSecret]:  #57 (line in Coconut source)
    """dhSecret :: ByteArrayAccess b => b -> CryptoFailable DhSecret"""  #58 (line in Coconut source)
    if len(convert(b)) == 32:  #61 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(DhSecret(convert(b)))  #60 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_SharedSecretSizeInvalid())  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dhSecret)  #57 (line in Coconut source)


_P = 2**255 - 19  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _times(key: SecretKey, u: bytes) -> bytes:  #69 (line in Coconut source)
    """A key's multiple of a point, which is given by its u."""  #70 (line in Coconut source)
    n = int.from_bytes(key, "little")  #71 (line in Coconut source)
    scalar = n & ((1 << 254) - 8) | 1 << 254  #72 (line in Coconut source)
    return _coconut_tail_call_of(montgomeryLadder(  #73 (line in Coconut source)
        _P, 121665, 255, scalar, int.from_bytes(u, "little") & (1 << 255) - 1  #74 (line in Coconut source)
        ).to_bytes)(32, "little")  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #69 (line in Coconut source)


def dh(public: PublicKey, secret: SecretKey) -> DhSecret:  #78 (line in Coconut source)
    """
    dh :: PublicKey -> SecretKey -> DhSecret
    -- someone who sends a bad public key can make it all zeros, which some
    --  protocols have to check for
    """  #83 (line in Coconut source)
    return DhSecret(_times(secret, public))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dh)  #78 (line in Coconut source)


def toPublic(key: SecretKey) -> PublicKey:  #87 (line in Coconut source)
    """toPublic :: SecretKey -> PublicKey"""  #88 (line in Coconut source)
    return PublicKey(_times(key, bytes([9,]) + bytes(31)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPublic)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def generateSecretKey() -> IO[SecretKey]:  #92 (line in Coconut source)
    """generateSecretKey :: MonadRandom m => m SecretKey"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(getRandomBytes(32).__fmap__)(SecretKey)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateSecretKey)  #92 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "PublicKey",  #98 (line in Coconut source)
    "SecretKey",  #99 (line in Coconut source)
    "DhSecret",  #100 (line in Coconut source)
    "publicKey",  #101 (line in Coconut source)
    "secretKey",  #102 (line in Coconut source)
    "dhSecret",  #103 (line in Coconut source)
    "dh",  #104 (line in Coconut source)
    "toPublic",  #105 (line in Coconut source)
    "generateSecretKey"]  #106 (line in Coconut source)
