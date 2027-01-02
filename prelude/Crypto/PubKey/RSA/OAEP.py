#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd756d61

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Crypto/PubKey/RSA/OAEP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.RSA.OAEP (the crypton package): encryption of something short
that only the private key can undo. This module is meant to be imported
qualified.

    params = OAEP.defaultOAEPParams(SHA256())
    encrypted = await OAEP.encrypt(params, public, b"secret")
    await OAEP.decryptSafer(params, private, encrypted)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #14 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #15 (line in Coconut source)
from prelude.Crypto.PubKey.MaskGenFunction import MaskGenAlgorithm  #16 (line in Coconut source)
from prelude.Crypto.PubKey.MaskGenFunction import mgf1  #16 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateBlinder  #17 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import dp  #18 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Prim import ep  #18 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Blinder  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import Error  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import InvalidParameters  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageNotRecognized  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageSizeIncorrect  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import MessageTooLong  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_n  #19 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_size  #19 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #31 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #32 (line in Coconut source)
from prelude.Data.ByteArray import xor  #32 (line in Coconut source)


class OAEPParams(_coconut.NamedTuple("OAEPParams", [("oaepHash", 'HashAlgorithm'), ("oaepMaskGenAlg", 'MaskGenAlgorithm'), ("oaepLabel", 'Maybe[bytes]')])):  #35 (line in Coconut source)
    """
    data OAEPParams hash seed output = OAEPParams {
        oaepHash :: hash, oaepMaskGenAlg :: MaskGenAlgorithm seed output, oaepLabel :: Maybe ByteString
    }
    -- the label has to be the same to decrypt it
    """  #45 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('oaepHash', 'oaepMaskGenAlg', 'oaepLabel')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        oaepHash: HashAlgorithm  #35 (line in Coconut source)
        oaepMaskGenAlg: MaskGenAlgorithm  #35 (line in Coconut source)
        oaepLabel: Maybe[bytes]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oaepHash, oaepMaskGenAlg, oaepLabel,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    def __new__(cls,  #35 (line in Coconut source)
        oaepHash: HashAlgorithm,  #36 (line in Coconut source)
        oaepMaskGenAlg: MaskGenAlgorithm,  #37 (line in Coconut source)
        oaepLabel: Maybe[bytes]=nothing):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (oaepHash, oaepMaskGenAlg, oaepLabel))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #35 (line in Coconut source)
        _field_defaults = {"oaepLabel": __new__.__defaults__[0]}  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oaepHash', 'oaepMaskGenAlg', 'oaepLabel'))  #35 (line in Coconut source)

def defaultOAEPParams(alg: HashAlgorithm) -> OAEPParams:  #48 (line in Coconut source)
    """
    defaultOAEPParams :: HashAlgorithm hash => hash -> OAEPParams hash seed output
    """  #51 (line in Coconut source)
    return OAEPParams(alg, mgf1(alg))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOAEPParams)  #48 (line in Coconut source)


def _label(params: OAEPParams) -> bytes:  #55 (line in Coconut source)
    return bytes(hashWith(params.oaepHash, maybe(b"", ident, params.oaepLabel)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #55 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def encryptWithSeed(  #59 (line in Coconut source)
    seed: bytes,  #60 (line in Coconut source)
    params: OAEPParams,  #61 (line in Coconut source)
    key: PublicKey,  #62 (line in Coconut source)
    message: bytes  #63 (line in Coconut source)
    ) -> Either[Error, bytes]:  #64 (line in Coconut source)
    """
    encryptWithSeed
        :: HashAlgorithm hash => ByteString -> OAEPParams hash ByteString ByteString -> PublicKey -> ByteString -> Either Error ByteString
    -- with a seed of your own, which has to be as long as the hash
    """  #69 (line in Coconut source)
    hash_size, mask = hashDigestSize(params.oaepHash), params.oaepMaskGenAlg  #70 (line in Coconut source)
    padding = key.public_size - len(message) - 2 * hash_size - 2  #71 (line in Coconut source)
    if len(seed) != hash_size or key.public_size < 2 * hash_size + 2:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidParameters())  #73 (line in Coconut source)
    if padding < 0:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Left)(MessageTooLong())  #75 (line in Coconut source)
    block = _label(params) + bytes(padding) + b"\1" + message  #76 (line in Coconut source)
    masked = xor(block, mask(seed, len(block)))  #77 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ep(key, b"\0" + xor(seed, mask(masked, hash_size)) + masked))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encryptWithSeed)  #59 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def encrypt(  #81 (line in Coconut source)
    params: OAEPParams,  #82 (line in Coconut source)
    key: PublicKey,  #83 (line in Coconut source)
    message: bytes  #84 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #85 (line in Coconut source)
    """
    encrypt
        :: (HashAlgorithm hash, MonadRandom m) => OAEPParams hash ByteString ByteString -> PublicKey -> ByteString
        -> m (Either Error ByteString)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(  #91 (line in Coconut source)
        encryptWithSeed, {1: params, 2: key, 3: message}, 4, ()),  #92 (line in Coconut source)
        getRandomBytes(hashDigestSize(params.oaepHash)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encrypt)  #81 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _unpad(params: OAEPParams, padded: bytes) -> Either[Error, bytes]:  #97 (line in Coconut source)
    hash_size, mask = hashDigestSize(params.oaepHash), params.oaepMaskGenAlg  #98 (line in Coconut source)
    masked_seed, masked = padded[1:hash_size + 1], padded[hash_size + 1:]  #99 (line in Coconut source)
    seed = xor(masked_seed, mask(masked, hash_size))  #100 (line in Coconut source)
    block = xor(masked, mask(seed, len(masked)))  #101 (line in Coconut source)
    rest = block[hash_size:].lstrip(b"\0")  #102 (line in Coconut source)
    # (each of these is looked at whatever the others are, so that nobody can
    # tell which was wrong)
    good = all([  #105 (line in Coconut source)
        constEq(padded[:1], b"\0"),  #106 (line in Coconut source)
        constEq(block[:hash_size], _label(params)),  #107 (line in Coconut source)
        constEq(rest[:1], b"\1")])  #108 (line in Coconut source)
    if good:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Right)(rest[1:])  #110 (line in Coconut source)
    return _coconut_tail_call_of(Left)(MessageNotRecognized())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpad)  #97 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def decrypt(  #113 (line in Coconut source)
    blinder: Maybe[Blinder],  #114 (line in Coconut source)
    params: OAEPParams,  #115 (line in Coconut source)
    key: PrivateKey,  #116 (line in Coconut source)
    c: bytes  #117 (line in Coconut source)
    ) -> Either[Error, bytes]:  #118 (line in Coconut source)
    """
    decrypt
        :: HashAlgorithm hash => Maybe Blinder -> OAEPParams hash ByteString ByteString -> PrivateKey -> ByteString -> Either Error ByteString
    """  #122 (line in Coconut source)
    size = private_size(key)  #123 (line in Coconut source)
    if len(c) != size or int.from_bytes(c, "big") >= private_n(key):  #124 (line in Coconut source)
        return _coconut_tail_call_of(Left)(MessageSizeIncorrect())  #125 (line in Coconut source)
    if size < 2 * hashDigestSize(params.oaepHash) + 2:  #126 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidParameters())  #127 (line in Coconut source)
    return _coconut_tail_call_of(_unpad)(params, dp(blinder, key, c))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decrypt)  #113 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def decryptSafer(  #131 (line in Coconut source)
    params: OAEPParams,  #132 (line in Coconut source)
    key: PrivateKey,  #133 (line in Coconut source)
    c: bytes  #134 (line in Coconut source)
    ) -> IO[Either[Error, bytes]]:  #135 (line in Coconut source)
    """
    decryptSafer
        :: (HashAlgorithm hash, MonadRandom m) => OAEPParams hash ByteString ByteString -> PrivateKey -> ByteString
        -> m (Either Error ByteString)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda b: decrypt(Just(b), params, key, c), generateBlinder(private_n(key)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decryptSafer)  #131 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "OAEPParams",  #145 (line in Coconut source)
    "defaultOAEPParams",  #146 (line in Coconut source)
    "encryptWithSeed",  #147 (line in Coconut source)
    "encrypt",  #148 (line in Coconut source)
    "decrypt",  #149 (line in Coconut source)
    "decryptSafer"]  #150 (line in Coconut source)
