#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x191b47a2

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Crypto/PubKey/RSA/PKCS15.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.RSA.PKCS15 (the crypton package): signatures, and encryption, as
in version 1.5 of the PKCS #1 standard. This module is meant to be imported
qualified.

    signature = await PKCS15.signSafer(Just(SHA256()), private, message)
    PKCS15.verify(Just(SHA256()), public, message, signature)

Its signatures (RS256, in JSON web tokens) are fine, but use OAEP for
encryption if you can: telling anyone whether something could be decrypted is
enough for them to decrypt it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import secrets as _secrets  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.Crypto.Hash import Digest  #19 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #19 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import MD5  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import RIPEMD160  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA224  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA384  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_224  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_256  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_384  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_512  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512t_224  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512t_256  #20 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateBlinder  #36 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import dp  #37 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import ep  #37 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Blinder  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Error  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageNotRecognized  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageSizeIncorrect  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageTooLong  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import SignatureTooLong  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_n  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_size  #38 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #50 (line in Coconut source)


# Hashes:


#: what goes before each hash, in ASN.1: how long it all is, and which algorithm it's from
#: (SHA3's are as OpenSSL and others write them; crypton's leave out the 0500)
_PREFIXES = {  #58 (line in Coconut source)
    MD5: "3020300c06082a864886f70d020505000410",  #59 (line in Coconut source)
    SHA1: "3021300906052b0e03021a05000414",  #60 (line in Coconut source)
    SHA224: "302d300d06096086480165030402040500041c",  #61 (line in Coconut source)
    SHA256: "3031300d060960864801650304020105000420",  #62 (line in Coconut source)
    SHA384: "3041300d060960864801650304020205000430",  #63 (line in Coconut source)
    SHA512: "3051300d060960864801650304020305000440",  #64 (line in Coconut source)
    SHA512t_224: "302d300d06096086480165030402050500041c",  #65 (line in Coconut source)
    SHA512t_256: "3031300d060960864801650304020605000420",  #66 (line in Coconut source)
    SHA3_224: "302d300d06096086480165030402070500041c",  #67 (line in Coconut source)
    SHA3_256: "3031300d060960864801650304020805000420",  #68 (line in Coconut source)
    SHA3_384: "3041300d060960864801650304020905000430",  #69 (line in Coconut source)
    SHA3_512: "3051300d060960864801650304020a05000440",  #70 (line in Coconut source)
    RIPEMD160: "3021300906052b2403020105000414"}  #71 (line in Coconut source)


def hashDigestASN1(digest: Digest) -> bytes:  #75 (line in Coconut source)
    """
    hashDigestASN1 :: (HashAlgorithmASN1 hashAlg, ByteArray out) => Digest hashAlg -> out
    -- a digest, with which algorithm it's from
    """  #79 (line in Coconut source)
    prefix = _PREFIXES.get(type(digest.algorithm))  #80 (line in Coconut source)
    if prefix is None:  #81 (line in Coconut source)
        raise TypeError(f"there aren't signatures of {digest.algorithm} digests")  #82 (line in Coconut source)
    return bytes.fromhex(prefix) + digest.digest  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashDigestASN1)  #75 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _info(alg: Maybe[HashAlgorithm], message: bytes) -> bytes:  #86 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(message, (lambda a: hashDigestASN1(hashWith(a, message))), alg)  #87 (line in Coconut source)


# Padding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info)  #86 (line in Coconut source)


def _nonzero(n: int) -> bytes:  #93 (line in Coconut source)
    return bytes((_secrets.randbelow(255) + 1 for _ in range(n)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def pad(size: int, message: bytes) -> IO[Either[Error, bytes]]:  #96 (line in Coconut source)
    """
    pad :: (MonadRandom m, ByteArray message) => Int -> message -> m (Either Error message)
    -- for encryption
    """  #100 (line in Coconut source)
    if len(message) > size - 11:  #101 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Left(MessageTooLong()))  #101 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Right(  #101 (line in Coconut source)
        b"\0\2" + _nonzero(size - len(message) - 3) + b"\0" + message))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #96 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def padSignature(size: int, info: bytes) -> Either[Error, bytes]:  #106 (line in Coconut source)
    """
    padSignature :: ByteArray signature => Int -> signature -> Either Error signature
    """  #109 (line in Coconut source)
    if size < len(info) + 11:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Left)(SignatureTooLong())  #110 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #110 (line in Coconut source)
        b"\0\1" + b"\xff" * (size - len(info) - 3) + b"\0" + info)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padSignature)  #106 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def unpad(padded: bytes) -> Either[Error, bytes]:  #115 (line in Coconut source)
    """
    unpad :: ByteArray bytearray => bytearray -> Either Error bytearray
    """  #118 (line in Coconut source)
    end = padded.find(b"\0", 2)  #119 (line in Coconut source)
    # (all of it's looked at either way)
    good = all([constEq(padded[:2], b"\0\2"), end >= 10])  #121 (line in Coconut source)
    if good:  #122 (line in Coconut source)
        return _coconut_tail_call_of(Right)(padded[end + 1:])  #122 (line in Coconut source)
    return _coconut_tail_call_of(Left)(MessageNotRecognized())  #122 (line in Coconut source)


# Signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpad)  #115 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _signed(  #128 (line in Coconut source)
    blinder: Maybe[Blinder],  #129 (line in Coconut source)
    key: PrivateKey,  #130 (line in Coconut source)
    info: bytes  #131 (line in Coconut source)
    ) -> Either[Error, bytes]:  #132 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(dp, blinder, key), padSignature(private_size(key), info))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #128 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def _blinded(key: PrivateKey, use: _coconut.typing.Callable[[Maybe[Blinder]], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(generateBlinder(private_n(key)).__fmap__)(lambda b: use(Just(b)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blinded)  #136 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def sign(  #140 (line in Coconut source)
    blinder: Maybe[Blinder],  #141 (line in Coconut source)
    alg: Maybe[HashAlgorithm],  #142 (line in Coconut source)
    key: PrivateKey,  #143 (line in Coconut source)
    message: bytes  #144 (line in Coconut source)
    ) -> Either[Error, bytes]:  #145 (line in Coconut source)
    """
    sign :: HashAlgorithmASN1 hashAlg => Maybe Blinder -> Maybe hashAlg -> PrivateKey -> ByteString -> Either Error ByteString
    -- without an algorithm, the message has to be a hash already
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_signed)(blinder, key, _info(alg, message))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sign)  #140 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def signSafer(  #153 (line in Coconut source)
    alg: Maybe[HashAlgorithm],  #154 (line in Coconut source)
    key: PrivateKey,  #155 (line in Coconut source)
    message: bytes  #156 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #157 (line in Coconut source)
    """
    signSafer :: (HashAlgorithmASN1 hashAlg, MonadRandom m) => Maybe hashAlg -> PrivateKey -> ByteString -> m (Either Error ByteString)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_blinded)(key, _coconut_complex_partial(sign, {1: alg, 2: key, 3: message}, 4, ()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signSafer)  #153 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def signDigest(  #164 (line in Coconut source)
    blinder: Maybe[Blinder],  #165 (line in Coconut source)
    key: PrivateKey,  #166 (line in Coconut source)
    digest: Digest  #167 (line in Coconut source)
    ) -> Either[Error, bytes]:  #168 (line in Coconut source)
    """
    signDigest :: HashAlgorithmASN1 hashAlg => Maybe Blinder -> PrivateKey -> Digest hashAlg -> Either Error ByteString
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_signed)(blinder, key, hashDigestASN1(digest))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigest)  #164 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def signSaferDigest(key: PrivateKey, digest: Digest) -> IO[Either[Error, bytes]]:  #175 (line in Coconut source)
    """
    signSaferDigest :: (HashAlgorithmASN1 hashAlg, MonadRandom m) => PrivateKey -> Digest hashAlg -> m (Either Error ByteString)
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_blinded)(key, _coconut_complex_partial(signDigest, {1: key, 2: digest}, 3, ()))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signSaferDigest)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def signDigestInfo(  #182 (line in Coconut source)
    blinder: Maybe[Blinder],  #183 (line in Coconut source)
    key: PrivateKey,  #184 (line in Coconut source)
    info: bytes  #185 (line in Coconut source)
    ) -> Either[Error, bytes]:  #186 (line in Coconut source)
    """
    signDigestInfo :: Maybe Blinder -> PrivateKey -> ByteString -> Either Error ByteString
    -- of a digest that already says which algorithm it's from
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_signed)(blinder, key, info)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigestInfo)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def signSaferDigestInfo(key: PrivateKey, info: bytes) -> IO[Either[Error, bytes]]:  #194 (line in Coconut source)
    """
    signSaferDigestInfo :: MonadRandom m => PrivateKey -> ByteString -> m (Either Error ByteString)
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_blinded)(key, _coconut_complex_partial(_signed, {1: key, 2: info}, 3, ()))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signSaferDigestInfo)  #194 (line in Coconut source)


def _verified(key: PublicKey, info: bytes, signature: bytes) -> bool:  #201 (line in Coconut source)
    # (what it has to be is made, rather than taking the signature apart, which
    # is easy to get wrong)
    return (len(signature) == key.public_size  #204 (line in Coconut source)
        and int.from_bytes(signature, "big") < key.public_n  #205 (line in Coconut source)
        and padSignature(key.public_size, info) == Right(ep(key, signature)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verified)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def verify(  #210 (line in Coconut source)
    alg: Maybe[HashAlgorithm],  #211 (line in Coconut source)
    key: PublicKey,  #212 (line in Coconut source)
    message: bytes,  #213 (line in Coconut source)
    signature: bytes  #214 (line in Coconut source)
    ) -> bool:  #215 (line in Coconut source)
    """
    verify :: HashAlgorithmASN1 hashAlg => Maybe hashAlg -> PublicKey -> ByteString -> ByteString -> Bool
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_verified)(key, _info(alg, message), signature)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verify)  #210 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def verifyDigest(key: PublicKey, digest: Digest, signature: bytes) -> bool:  #222 (line in Coconut source)
    """
    verifyDigest :: HashAlgorithmASN1 hashAlg => PublicKey -> Digest hashAlg -> ByteString -> Bool
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_verified)(key, hashDigestASN1(digest), signature)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyDigest)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def verifyDigestInfo(key: PublicKey, info: bytes, signature: bytes) -> bool:  #229 (line in Coconut source)
    """
    verifyDigestInfo :: PublicKey -> ByteString -> ByteString -> Bool
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_verified)(key, info, signature)  #233 (line in Coconut source)


# Encryption:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyDigestInfo)  #229 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def encrypt(key: PublicKey, message: bytes) -> IO[Either[Error, bytes]]:  #239 (line in Coconut source)
    """
    encrypt :: (MonadRandom m, ByteArray ba) => PublicKey -> ba -> m (Either Error ByteString)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(pad(key.public_size, message).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut_partial(ep, key)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encrypt)  #239 (line in Coconut source)


def _decryptable(key: PrivateKey, c: bytes) -> bool:  #246 (line in Coconut source)
    return len(c) == private_size(key) and int.from_bytes(c, "big") < private_n(key)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decryptable)  #246 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def decrypt(blinder: Maybe[Blinder], key: PrivateKey, c: bytes) -> Either[Error, bytes]:  #250 (line in Coconut source)
    """
    decrypt :: ByteArray ba => Maybe Blinder -> PrivateKey -> ByteString -> Either Error ba
    """  #253 (line in Coconut source)
    if _decryptable(key, c):  #254 (line in Coconut source)
        return _coconut_tail_call_of(unpad)(dp(blinder, key, c))  #254 (line in Coconut source)
    return _coconut_tail_call_of(Left)(MessageSizeIncorrect())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decrypt)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def decryptSafer(key: PrivateKey, c: bytes) -> IO[Either[Error, bytes]]:  #257 (line in Coconut source)
    """
    decryptSafer :: (MonadRandom m, ByteArray ba) => PrivateKey -> ByteString -> m (Either Error ba)
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_blinded)(key, _coconut_complex_partial(decrypt, {1: key, 2: c}, 3, ()))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decryptSafer)  #257 (line in Coconut source)


__all__ = [  #264 (line in Coconut source)
    "hashDigestASN1",  #265 (line in Coconut source)
    "pad",  #266 (line in Coconut source)
    "padSignature",  #267 (line in Coconut source)
    "unpad",  #268 (line in Coconut source)
    "sign",  #269 (line in Coconut source)
    "signSafer",  #270 (line in Coconut source)
    "signDigest",  #271 (line in Coconut source)
    "signSaferDigest",  #272 (line in Coconut source)
    "signDigestInfo",  #273 (line in Coconut source)
    "signSaferDigestInfo",  #274 (line in Coconut source)
    "verify",  #275 (line in Coconut source)
    "verifyDigest",  #276 (line in Coconut source)
    "verifyDigestInfo",  #277 (line in Coconut source)
    "encrypt",  #278 (line in Coconut source)
    "decrypt",  #279 (line in Coconut source)
    "decryptSafer"]  #280 (line in Coconut source)
