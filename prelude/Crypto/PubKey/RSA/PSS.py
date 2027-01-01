#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x154cc697

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Crypto/PubKey/RSA/PSS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.RSA.PSS (the crypton package): RSA's newer signatures, which are
different every time. This module is meant to be imported qualified.

    params = PSS.defaultPSSParams(SHA256())
    signature = await PSS.signSafer(params, private, message)
    PSS.verify(params, public, message, signature)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Crypto.Hash import Digest  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #14 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #15 (line in Coconut source)
from prelude.Crypto.PubKey.MaskGenFunction import MaskGenAlgorithm  #16 (line in Coconut source)
from prelude.Crypto.PubKey.MaskGenFunction import mgf1  #16 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateBlinder  #17 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import dp  #18 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import ep  #18 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Blinder  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Error  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import InvalidParameters  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_n  #19 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #22 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #23 (line in Coconut source)
from prelude.Data.ByteArray import xor  #23 (line in Coconut source)


class PSSParams(_coconut.NamedTuple("PSSParams", [("pssHash", 'HashAlgorithm'), ("pssMaskGenAlg", 'MaskGenAlgorithm'), ("pssSaltLength", 'int'), ("pssTrailerField", 'int')])):  #26 (line in Coconut source)
    """
    data PSSParams hash seed output = PSSParams {
        pssHash :: hash, pssMaskGenAlg :: MaskGenAlgorithm seed output, pssSaltLength :: Int, pssTrailerField :: Word8
    }
    """  #36 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('pssHash', 'pssMaskGenAlg', 'pssSaltLength', 'pssTrailerField')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        pssHash: HashAlgorithm  #26 (line in Coconut source)
        pssMaskGenAlg: MaskGenAlgorithm  #26 (line in Coconut source)
        pssSaltLength: int  #26 (line in Coconut source)
        pssTrailerField: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pssHash, pssMaskGenAlg, pssSaltLength, pssTrailerField,) = _coconut.data_field_getters(4)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls,  #26 (line in Coconut source)
        pssHash: HashAlgorithm,  #27 (line in Coconut source)
        pssMaskGenAlg: MaskGenAlgorithm,  #28 (line in Coconut source)
        pssSaltLength: int,  #29 (line in Coconut source)
        pssTrailerField: int=0xbc):  #30 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pssHash, pssMaskGenAlg, pssSaltLength, pssTrailerField))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #26 (line in Coconut source)
        _field_defaults = {"pssTrailerField": __new__.__defaults__[0]}  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pssHash', 'pssMaskGenAlg', 'pssSaltLength', 'pssTrailerField'))  #26 (line in Coconut source)

def defaultPSSParams(alg: HashAlgorithm) -> PSSParams:  #39 (line in Coconut source)
    """
    defaultPSSParams :: HashAlgorithm hash => hash -> PSSParams hash seed output
    -- with a salt that's as long as the hash
    """  #43 (line in Coconut source)
    return PSSParams(alg, mgf1(alg), hashDigestSize(alg))  #44 (line in Coconut source)


#: defaultPSSParamsSHA1 :: PSSParams SHA1 ByteString ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPSSParams)  #39 (line in Coconut source)


defaultPSSParamsSHA1: PSSParams = defaultPSSParams(SHA1())  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


def _cleared(bits: int, masked: bytes) -> bytes:  #51 (line in Coconut source)
    """Without the first bits, which could make it larger than the key's n."""  #52 (line in Coconut source)
    return (  #53 (line in Coconut source)
        masked  #54 (line in Coconut source)
        if bits % 8 == 1  #55 (line in Coconut source)
        else bytes([masked[0] & (0xff >> (-(bits - 1) % 8)),]) + masked[1:])  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleared)  #51 (line in Coconut source)


def _size(bits: int) -> int:  #60 (line in Coconut source)
    return (bits + 6) // 8  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #60 (line in Coconut source)


def _hashed(params: PSSParams, digest: Digest, salt: bytes) -> bytes:  #63 (line in Coconut source)
    return bytes(hashWith(params.pssHash, bytes(8) + digest.digest + salt))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashed)  #63 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _encoded(  #67 (line in Coconut source)
    salt: bytes,  #68 (line in Coconut source)
    params: PSSParams,  #69 (line in Coconut source)
    bits: int,  #70 (line in Coconut source)
    digest: Digest  #71 (line in Coconut source)
    ) -> Either[Error, bytes]:  #72 (line in Coconut source)
    padding = _size(bits) - hashDigestSize(params.pssHash) - len(salt) - 2  #73 (line in Coconut source)
    if padding < 0:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidParameters())  #75 (line in Coconut source)
    h = _hashed(params, digest, salt)  #76 (line in Coconut source)
    block = bytes(padding) + b"\1" + salt  #77 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #78 (line in Coconut source)
        _cleared(bits, xor(block, params.pssMaskGenAlg(h, len(block)))) + h  #79 (line in Coconut source)
        + bytes([params.pssTrailerField,]))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #67 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def signDigestWithSalt(  #84 (line in Coconut source)
    salt: bytes,  #85 (line in Coconut source)
    blinder: Maybe[Blinder],  #86 (line in Coconut source)
    params: PSSParams,  #87 (line in Coconut source)
    key: PrivateKey,  #88 (line in Coconut source)
    digest: Digest  #89 (line in Coconut source)
    ) -> Either[Error, bytes]:  #90 (line in Coconut source)
    """
    signDigestWithSalt
        :: HashAlgorithm hash => ByteString -> Maybe Blinder -> PSSParams hash ByteString ByteString -> PrivateKey -> Digest hash
        -> Either Error ByteString
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #96 (line in Coconut source)
        lambda encoded: dp(blinder, key, encoded),  #97 (line in Coconut source)
        _encoded(salt, params, private_n(key).bit_length(), digest))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigestWithSalt)  #84 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def signWithSalt(  #101 (line in Coconut source)
    salt: bytes,  #102 (line in Coconut source)
    blinder: Maybe[Blinder],  #103 (line in Coconut source)
    params: PSSParams,  #104 (line in Coconut source)
    key: PrivateKey,  #105 (line in Coconut source)
    message: bytes  #106 (line in Coconut source)
    ) -> Either[Error, bytes]:  #107 (line in Coconut source)
    """
    signWithSalt
        :: HashAlgorithm hash => ByteString -> Maybe Blinder -> PSSParams hash ByteString ByteString -> PrivateKey -> ByteString
        -> Either Error ByteString
    -- with a salt of your own
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(signDigestWithSalt)(salt, blinder, params, key, hashWith(params.pssHash, message))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signWithSalt)  #101 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def signDigest(  #117 (line in Coconut source)
    blinder: Maybe[Blinder],  #118 (line in Coconut source)
    params: PSSParams,  #119 (line in Coconut source)
    key: PrivateKey,  #120 (line in Coconut source)
    digest: Digest  #121 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #122 (line in Coconut source)
    """
    signDigest
        :: (HashAlgorithm hash, MonadRandom m) => Maybe Blinder -> PSSParams hash ByteString ByteString -> PrivateKey -> Digest hash
        -> m (Either Error ByteString)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(  #128 (line in Coconut source)
        signDigestWithSalt, {1: blinder, 2: params, 3: key, 4: digest}, 5, ()),  #129 (line in Coconut source)
        getRandomBytes(params.pssSaltLength))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signDigest)  #117 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def sign(  #134 (line in Coconut source)
    blinder: Maybe[Blinder],  #135 (line in Coconut source)
    params: PSSParams,  #136 (line in Coconut source)
    key: PrivateKey,  #137 (line in Coconut source)
    message: bytes  #138 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #139 (line in Coconut source)
    """
    sign
        :: (HashAlgorithm hash, MonadRandom m) => Maybe Blinder -> PSSParams hash ByteString ByteString -> PrivateKey -> ByteString
        -> m (Either Error ByteString)
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(signDigest)(blinder, params, key, hashWith(params.pssHash, message))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sign)  #134 (line in Coconut source)


@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def signDigestSafer(  #149 (line in Coconut source)
    params: PSSParams,  #150 (line in Coconut source)
    key: PrivateKey,  #151 (line in Coconut source)
    digest: Digest  #152 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #153 (line in Coconut source)
    """
    signDigestSafer
        :: (HashAlgorithm hash, MonadRandom m) => PSSParams hash ByteString ByteString -> PrivateKey -> Digest hash
        -> m (Either Error ByteString)
    """  #158 (line in Coconut source)
    blinder = await generateBlinder(private_n(key))  #159 (line in Coconut source)
    return signDigest(Just(blinder), params, key, digest)  #160 (line in Coconut source)



@_coconut_tco  #163 (line in Coconut source)
def signSafer(  #163 (line in Coconut source)
    params: PSSParams,  #164 (line in Coconut source)
    key: PrivateKey,  #165 (line in Coconut source)
    message: bytes  #166 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #167 (line in Coconut source)
    """
    signSafer
        :: (HashAlgorithm hash, MonadRandom m) => PSSParams hash ByteString ByteString -> PrivateKey -> ByteString
        -> m (Either Error ByteString)
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(signDigestSafer)(params, key, hashWith(params.pssHash, message))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signSafer)  #163 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def verifyDigest(  #176 (line in Coconut source)
    params: PSSParams,  #177 (line in Coconut source)
    key: PublicKey,  #178 (line in Coconut source)
    digest: Digest,  #179 (line in Coconut source)
    signature: bytes  #180 (line in Coconut source)
    ) -> bool:  #181 (line in Coconut source)
    """
    verifyDigest :: HashAlgorithm hash => PSSParams hash ByteString ByteString -> PublicKey -> Digest hash -> ByteString -> Bool
    """  #184 (line in Coconut source)
    bits, hash_size = key.public_n.bit_length(), hashDigestSize(params.pssHash)  #185 (line in Coconut source)
    size, salt_size = _size(bits), params.pssSaltLength  #186 (line in Coconut source)
    padding = size - hash_size - salt_size - 2  #187 (line in Coconut source)
    if (  #188 (line in Coconut source)
        len(signature) != key.public_size  #189 (line in Coconut source)
        or int.from_bytes(signature, "big") >= key.public_n  #190 (line in Coconut source)
        or padding < 0):  #191 (line in Coconut source)
        return False  #193 (line in Coconut source)
    opened = ep(key, signature)  #194 (line in Coconut source)
    before, encoded = opened[:-size], opened[-size:]  #195 (line in Coconut source)
    masked, h = encoded[:-hash_size - 1], encoded[-hash_size - 1:-1]  #196 (line in Coconut source)
    block = _cleared(bits, xor(masked, params.pssMaskGenAlg(h, len(masked))))  #197 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        return (not any(before)  #199 (line in Coconut source)
            and encoded[-1] == params.pssTrailerField  #200 (line in Coconut source)
            and masked == _cleared(bits, masked)  #201 (line in Coconut source)
            and block[:padding + 1] == bytes(padding) + b"\1"  #202 (line in Coconut source)
            and constEq(h, _hashed(params, digest, block[padding + 1:])))  #203 (line in Coconut source)
    else:  #199 (line in Coconut source)
        if any(before):  #199 (line in Coconut source)
            return False  #199 (line in Coconut source)
        _coconut_tail_operand_0 = encoded[-1] == params.pssTrailerField  #200 (line in Coconut source)
        if not _coconut_tail_operand_0:  #201 (line in Coconut source)
            return _coconut_tail_operand_0  #201 (line in Coconut source)
        _coconut_tail_operand_0 = masked == _cleared(bits, masked)  #201 (line in Coconut source)
        if not _coconut_tail_operand_0:  #202 (line in Coconut source)
            return _coconut_tail_operand_0  #202 (line in Coconut source)
        _coconut_tail_operand_0 = block[:padding + 1] == bytes(padding) + b"\1"  #202 (line in Coconut source)
        if not _coconut_tail_operand_0:  #203 (line in Coconut source)
            return _coconut_tail_operand_0  #203 (line in Coconut source)
        return _coconut_tail_call_of(constEq)(h, _hashed(params, digest, block[padding + 1:]))  #203 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyDigest)  #176 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def verify(  #207 (line in Coconut source)
    params: PSSParams,  #208 (line in Coconut source)
    key: PublicKey,  #209 (line in Coconut source)
    message: bytes,  #210 (line in Coconut source)
    signature: bytes  #211 (line in Coconut source)
    ) -> bool:  #212 (line in Coconut source)
    """
    verify :: HashAlgorithm hash => PSSParams hash ByteString ByteString -> PublicKey -> ByteString -> ByteString -> Bool
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(verifyDigest)(params, key, hashWith(params.pssHash, message), signature)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verify)  #207 (line in Coconut source)


__all__ = [  #219 (line in Coconut source)
    "PSSParams",  #220 (line in Coconut source)
    "defaultPSSParams",  #221 (line in Coconut source)
    "defaultPSSParamsSHA1",  #222 (line in Coconut source)
    "signDigestWithSalt",  #223 (line in Coconut source)
    "signWithSalt",  #224 (line in Coconut source)
    "signDigest",  #225 (line in Coconut source)
    "sign",  #226 (line in Coconut source)
    "signDigestSafer",  #227 (line in Coconut source)
    "signSafer",  #228 (line in Coconut source)
    "verifyDigest",  #229 (line in Coconut source)
    "verify"]  #230 (line in Coconut source)
