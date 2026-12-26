#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa3e0edc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Crypto/Hash/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Hash (the crypton package): cryptographic hashes.

    show(hashWith(SHA256(), b"hello"))  # "2cf24dba5fb0a30e26e83b2ac5b9e29e..."
    convert(hashWith(SHA256(), b"hello"))  # its bytes, with Data.ByteArray

Haskell tells which algorithm is meant from the type of the result, so where
there's no other way to tell, the functions here take it first. (These are
too fast to hash passwords with: Crypto.KDF.Scrypt is for those.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b_160  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b_224  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b_256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b_384  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2b_512  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2s  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2s_160  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2s_224  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import Blake2s_256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import MD5  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import RIPEMD160  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA224  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA384  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_224  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_384  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_512  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512t_224  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512t_256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHAKE128  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHAKE256  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import _digest_of  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import _new  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashBlockSize  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #47 (line in Coconut source)
from prelude.Data.ByteArray import convert  #47 (line in Coconut source)


class Digest(_coconut.NamedTuple("Digest", [("algorithm", 'HashAlgorithm'), ("digest", 'bytes')])):  #50 (line in Coconut source)
    """
    data Digest a
    -- shown in hexadecimal; Data.ByteArray's functions work on its bytes
    """  #54 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('algorithm', 'digest')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        algorithm: HashAlgorithm  #50 (line in Coconut source)
        digest: bytes  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, digest,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __bytes__(self) -> bytes:  #56 (line in Coconut source)
        return self.digest  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __show__(self) -> str:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.digest.hex)()  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __str__(self) -> str:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.digest.hex)()  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'digest'))  #60 (line in Coconut source)

class Context(_coconut.NamedTuple("Context", [("algorithm", 'HashAlgorithm'), ("state", 'T.Any')])):  #63 (line in Coconut source)
    """
    data Context a
    -- a hash of the bytes so far, which doesn't change: adding more makes a new one
    """  #67 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('algorithm', 'state')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        algorithm: HashAlgorithm  #63 (line in Coconut source)
        state: T.Any  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, state,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __repr__(self) -> str:  #69 (line in Coconut source)
        return f"<Context {self.algorithm}>"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'state'))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def hashWith(alg: HashAlgorithm, b: ByteArrayAccess) -> Digest:  #72 (line in Coconut source)
    """
    hashWith :: (ByteArrayAccess ba, HashAlgorithm alg) => alg -> ba -> Digest alg
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(hashFinalize)(hashUpdate(hashInitWith(alg), b))  #76 (line in Coconut source)


#: hash :: (ByteArrayAccess ba, HashAlgorithm a) => ba -> Digest a
#: (the same as hashWith here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashWith)  #72 (line in Coconut source)


hash = hashWith  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def hashlazy(alg: HashAlgorithm, chunks: _coconut.typing.Iterable[ByteArrayAccess]) -> Digest:  #84 (line in Coconut source)
    """
    hashlazy :: HashAlgorithm a => Lazy.ByteString -> Digest a
    -- the hash of some chunks of bytes, such as those of a file, one at a time
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(hashFinalize)(hashUpdates(hashInitWith(alg), chunks))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashlazy)  #84 (line in Coconut source)


def hashInitWith(alg: HashAlgorithm) -> Context:  #92 (line in Coconut source)
    """
    hashInitWith :: HashAlgorithm alg => alg -> Context alg
    """  #95 (line in Coconut source)
    return Context(alg, _new(alg))  #96 (line in Coconut source)


#: hashInit :: HashAlgorithm a => Context a
#: (the same as hashInitWith here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashInitWith)  #92 (line in Coconut source)


hashInit = hashInitWith  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def hashUpdate(ctx: Context, b: ByteArrayAccess) -> Context:  #104 (line in Coconut source)
    """
    hashUpdate :: (ByteArrayAccess ba, HashAlgorithm a) => Context a -> ba -> Context a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(hashUpdates)(ctx, [b,])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashUpdate)  #104 (line in Coconut source)


def hashUpdates(ctx: Context, bs: _coconut.typing.Iterable[ByteArrayAccess]) -> Context:  #111 (line in Coconut source)
    """
    hashUpdates :: (HashAlgorithm a, ByteArrayAccess ba) => Context a -> [ba] -> Context a
    """  #114 (line in Coconut source)
    state = ctx.state.copy()  #115 (line in Coconut source)
    consume(map(_coconut_base_compose(convert, (state.update, 0, False)), bs))  #116 (line in Coconut source)
    return Context(ctx.algorithm, state)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashUpdates)  #111 (line in Coconut source)


def hashFinalize(ctx: Context) -> Digest:  #120 (line in Coconut source)
    """
    hashFinalize :: HashAlgorithm a => Context a -> Digest a
    """  #123 (line in Coconut source)
    return Digest(ctx.algorithm, _digest_of(ctx.algorithm, ctx.state))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashFinalize)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def digestFromByteString(alg: HashAlgorithm, b: ByteArrayAccess) -> Maybe[Digest]:  #127 (line in Coconut source)
    """
    digestFromByteString :: (HashAlgorithm a, ByteArrayAccess ba) => ba -> Maybe (Digest a)
    -- if it's as long as a digest of alg is
    """  #131 (line in Coconut source)
    if len(convert(b)) == hashDigestSize(alg):  #132 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Digest(alg, convert(b)))  #132 (line in Coconut source)
    return nothing  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digestFromByteString)  #127 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "Blake2b",  #136 (line in Coconut source)
    "Blake2b_160",  #137 (line in Coconut source)
    "Blake2b_224",  #138 (line in Coconut source)
    "Blake2b_256",  #139 (line in Coconut source)
    "Blake2b_384",  #140 (line in Coconut source)
    "Blake2b_512",  #141 (line in Coconut source)
    "Blake2s",  #142 (line in Coconut source)
    "Blake2s_160",  #143 (line in Coconut source)
    "Blake2s_224",  #144 (line in Coconut source)
    "Blake2s_256",  #145 (line in Coconut source)
    "HashAlgorithm",  #146 (line in Coconut source)
    "MD5",  #147 (line in Coconut source)
    "RIPEMD160",  #148 (line in Coconut source)
    "SHA1",  #149 (line in Coconut source)
    "SHA224",  #150 (line in Coconut source)
    "SHA256",  #151 (line in Coconut source)
    "SHA384",  #152 (line in Coconut source)
    "SHA3_224",  #153 (line in Coconut source)
    "SHA3_256",  #154 (line in Coconut source)
    "SHA3_384",  #155 (line in Coconut source)
    "SHA3_512",  #156 (line in Coconut source)
    "SHA512",  #157 (line in Coconut source)
    "SHA512t_224",  #158 (line in Coconut source)
    "SHA512t_256",  #159 (line in Coconut source)
    "SHAKE128",  #160 (line in Coconut source)
    "SHAKE256",  #161 (line in Coconut source)
    "hashBlockSize",  #162 (line in Coconut source)
    "hashDigestSize",  #163 (line in Coconut source)
    "Digest",  #164 (line in Coconut source)
    "Context",  #165 (line in Coconut source)
    "hashWith",  #166 (line in Coconut source)
    "hash",  #167 (line in Coconut source)
    "hashlazy",  #168 (line in Coconut source)
    "hashInitWith",  #169 (line in Coconut source)
    "hashInit",  #170 (line in Coconut source)
    "hashUpdate",  #171 (line in Coconut source)
    "hashUpdates",  #172 (line in Coconut source)
    "hashFinalize",  #173 (line in Coconut source)
    "digestFromByteString"]  #174 (line in Coconut source)
