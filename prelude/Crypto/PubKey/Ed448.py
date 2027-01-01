#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7c86b9e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Crypto/PubKey/Ed448.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.Ed448 (the crypton package): signatures with EdDSA (RFC 8032),
whose keys are larger than Ed25519's, and harder to break

    key = await generateSecretKey()
    signature = sign(key, toPublic(key), message)
    verify(toPublic(key), message, signature)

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



import hashlib as _hashlib  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_PublicKeySizeInvalid  #16 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_SecretKeyStructureInvalid  #16 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #16 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #16 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #16 (line in Coconut source)
from prelude.Crypto.PubKey.Keys import EdwardsCurve  #23 (line in Coconut source)
from prelude.Crypto.PubKey.Keys import Opaque  #23 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #24 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #25 (line in Coconut source)
from prelude.Data.ByteArray import convert  #25 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #25 (line in Coconut source)


class PublicKey(Opaque):  #28 (line in Coconut source)
    """Bytes that anyone can know."""  #29 (line in Coconut source)


class SecretKey(ScrubbedBytes):  #32 (line in Coconut source)
    """Bytes that aren't shown."""  #33 (line in Coconut source)


class Signature(Opaque):  #36 (line in Coconut source)
    """A number of bytes, of which each message has its own."""  #37 (line in Coconut source)


#: publicKeySize :: Int
publicKeySize = 57  #41 (line in Coconut source)

#: secretKeySize :: Int
secretKeySize = 57  #44 (line in Coconut source)

#: signatureSize :: Int
signatureSize = 114  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def publicKey(b: ByteArrayAccess) -> CryptoFailable[PublicKey]:  #50 (line in Coconut source)
    """publicKey :: ByteArrayAccess ba => ba -> CryptoFailable PublicKey"""  #51 (line in Coconut source)
    if len(convert(b)) == publicKeySize:  #54 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(PublicKey(convert(b)))  #53 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_PublicKeySizeInvalid())  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publicKey)  #50 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def secretKey(b: ByteArrayAccess) -> CryptoFailable[SecretKey]:  #59 (line in Coconut source)
    """secretKey :: ByteArrayAccess ba => ba -> CryptoFailable SecretKey"""  #60 (line in Coconut source)
    if len(convert(b)) == secretKeySize:  #63 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(SecretKey(convert(b)))  #62 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_SecretKeyStructureInvalid())  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secretKey)  #59 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def signature(b: ByteArrayAccess) -> CryptoFailable[Signature]:  #68 (line in Coconut source)
    """signature :: ByteArrayAccess ba => ba -> CryptoFailable Signature"""  #69 (line in Coconut source)
    if len(convert(b)) == signatureSize:  #72 (line in Coconut source)
        return _coconut_tail_call_of(CryptoPassed)(Signature(convert(b)))  #71 (line in Coconut source)
    return _coconut_tail_call_of(CryptoFailed)(CryptoError_SecretKeyStructureInvalid())  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signature)  #68 (line in Coconut source)


_curve = EdwardsCurve(  #77 (line in Coconut source)
    p=2**448 - 2**224 - 1,  #78 (line in Coconut source)
    a=1,  #79 (line in Coconut source)
    d=2**448 - 2**224 - 1 - 39081,  #80 (line in Coconut source)
    order=2**446  #81 (line in Coconut source)
    - 13818066809895115352007386748515426880336692474882178609894547503885,  #82 (line in Coconut source)
    size=57,  #83 (line in Coconut source)
    base=(  #84 (line in Coconut source)
        0x4f1970c66bed0ded221d15a622bf36da9e146570470f1767ea6de324a3d3a46412ae1af72ab66511433b80e18b00938e2626a82bc70cc05e,  #85 (line in Coconut source)
        0x693f46716eb6bc248876203756c9c7624bea73736ca3984087789c1e05a0c2d73ad3ff1ce67c39c4fdbd132c4ed7c8ad9808795bf230fa14,  #86 (line in Coconut source)
        1))  #87 (line in Coconut source)

_PREFIX = b"SigEd448\0\0"  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _hash(b: bytes) -> bytes:  #94 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.shake_256(b).digest)(114)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash)  #94 (line in Coconut source)


def _clamped(n: int) -> int:  #97 (line in Coconut source)
    return n & ((1 << 447) - 4) | 1 << 447  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamped)  #97 (line in Coconut source)


def _split(key: SecretKey) -> (_coconut.typing.Tuple[int, bytes]):  #100 (line in Coconut source)
    """The number that signs, and what makes numbers that nobody can guess."""  #101 (line in Coconut source)
    b = _hash(key)  #102 (line in Coconut source)
    return (_clamped(int.from_bytes(b[:publicKeySize], "little")), b[publicKeySize:])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #100 (line in Coconut source)


def toPublic(key: SecretKey) -> PublicKey:  #106 (line in Coconut source)
    """toPublic :: SecretKey -> PublicKey"""  #107 (line in Coconut source)
    return PublicKey(_curve.encode(_curve.times(_split(key)[0], _curve.base)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPublic)  #106 (line in Coconut source)


def _number(b: bytes) -> int:  #111 (line in Coconut source)
    return (int.from_bytes(_hash(_PREFIX + b), "little") % _curve.order)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def sign(key: SecretKey, public: PublicKey, message: ByteArrayAccess) -> Signature:  #116 (line in Coconut source)
    """
    sign :: ByteArrayAccess ba => SecretKey -> PublicKey -> ba -> Signature
    -- the public key is worked out again, since a wrong one would give the
    --  secret key away. unsafeSign takes your word for it
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(unsafeSign)(key, toPublic(key), message)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sign)  #116 (line in Coconut source)


def unsafeSign(  #125 (line in Coconut source)
    key: SecretKey,  #126 (line in Coconut source)
    public: PublicKey,  #127 (line in Coconut source)
    message: ByteArrayAccess  #128 (line in Coconut source)
    ) -> Signature:  #129 (line in Coconut source)
    """
    unsafeSign :: ByteArrayAccess ba => SecretKey -> PublicKey -> ba -> Signature
    """  #132 (line in Coconut source)
    data = convert(message)  #133 (line in Coconut source)
    secret, prefix = _split(key)  #134 (line in Coconut source)
    r = _number(prefix + data)  #135 (line in Coconut source)
    point = _curve.encode(_curve.times(r + _curve.order, _curve.base))  #136 (line in Coconut source)
    s = (r + _number(point + public + data) * secret) % _curve.order  #137 (line in Coconut source)
    return Signature(point + s.to_bytes(publicKeySize, "little"))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSign)  #125 (line in Coconut source)


def verify(  #141 (line in Coconut source)
    public: PublicKey,  #142 (line in Coconut source)
    message: ByteArrayAccess,  #143 (line in Coconut source)
    signature: Signature  #144 (line in Coconut source)
    ) -> bool:  #145 (line in Coconut source)
    """
    verify :: ByteArrayAccess ba => PublicKey -> ba -> Signature -> Bool
    """  #148 (line in Coconut source)
    first = signature[:publicKeySize]  #149 (line in Coconut source)
    s = int.from_bytes(signature[publicKeySize:], "little")  #150 (line in Coconut source)
    _coconut_case_match_to_0 = _curve.decode(public)  #151 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #152 (line in Coconut source)
        key = _coconut.unmatched  #152 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #152 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #152 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #152 (line in Coconut source)
            _coconut_case_match_check_0 = True  #152 (line in Coconut source)
    if _coconut_case_match_check_0:  #152 (line in Coconut source)
        key = _coconut_match_set_name_key  #152 (line in Coconut source)
    if _coconut_case_match_check_0 and not (s < _curve.order):  #152 (line in Coconut source)
        _coconut_case_match_check_0 = False  #152 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            assert s < _curve.order  #152 (line in Coconut source)
        k = _number(first + public + convert(message))  #153 (line in Coconut source)
        # (the point that it has to be, as bytes, without having to decode first)
        return _curve.encode(_curve.minus(  #155 (line in Coconut source)
            _curve.times(s, _curve.base), _curve.times(k, key)  #156 (line in Coconut source)
            )) == first  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        return False  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verify)  #141 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def generateSecretKey() -> IO[SecretKey]:  #162 (line in Coconut source)
    """generateSecretKey :: MonadRandom m => m SecretKey"""  #163 (line in Coconut source)
    return _coconut_tail_call_of(getRandomBytes(secretKeySize).__fmap__)(SecretKey)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateSecretKey)  #162 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "PublicKey",  #168 (line in Coconut source)
    "SecretKey",  #169 (line in Coconut source)
    "Signature",  #170 (line in Coconut source)
    "publicKeySize",  #171 (line in Coconut source)
    "secretKeySize",  #172 (line in Coconut source)
    "signatureSize",  #173 (line in Coconut source)
    "publicKey",  #174 (line in Coconut source)
    "secretKey",  #175 (line in Coconut source)
    "signature",  #176 (line in Coconut source)
    "toPublic",  #177 (line in Coconut source)
    "sign",  #178 (line in Coconut source)
    "unsafeSign",  #179 (line in Coconut source)
    "verify",  #180 (line in Coconut source)
    "generateSecretKey"]  #181 (line in Coconut source)
