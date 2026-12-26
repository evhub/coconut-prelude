#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb342585

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Crypto/MAC/HMAC.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.MAC.HMAC (the crypton package): codes that only someone who has a key
can have made from a message.

    code = hmac(SHA256(), key, message)
    code == HMAC(received)  # in a time that doesn't tell how much is right

This module is meant to be imported qualified, apart from hmac and HMAC.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Crypto.Hash import Digest  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashFinalize  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashInitWith  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdate  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdates  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #21 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashBlockSize  #21 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #22 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #22 (line in Coconut source)
from prelude.Data.ByteArray import convert  #22 (line in Coconut source)
from prelude.Data.ByteArray import xor  #22 (line in Coconut source)
import prelude.Crypto.Hash as _Hash  #23 (line in Coconut source)


class HMAC(_coconut.NamedTuple("HMAC", [("hmacGetDigest", 'Digest')])):  #26 (line in Coconut source)
    """
    newtype HMAC a = HMAC {hmacGetDigest :: Digest a}
    """  #29 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('hmacGetDigest',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        hmacGetDigest: Digest  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hmacGetDigest,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #31 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            return (isinstance)(other, HMAC) and constEq(  #32 (line in Coconut source)
                self.hmacGetDigest, T.cast(HMAC, other).hmacGetDigest)  #33 (line in Coconut source)
        else:  #32 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, HMAC)  #32 (line in Coconut source)
            if not _coconut_tail_operand_0:  #32 (line in Coconut source)
                return _coconut_tail_operand_0  #32 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(  #32 (line in Coconut source)
                self.hmacGetDigest, T.cast(HMAC, other).hmacGetDigest)  #33 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #36 (line in Coconut source)
        return not self == other  #36 (line in Coconut source)


    def __hash__(self) -> int:  #38 (line in Coconut source)
        return hash(self.hmacGetDigest)  #38 (line in Coconut source)


    def __bytes__(self) -> bytes:  #40 (line in Coconut source)
        return self.hmacGetDigest.digest  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hmacGetDigest',))  #40 (line in Coconut source)

class Context(_coconut.NamedTuple("Context", [("outer", '_Hash.Context'), ("inner", '_Hash.Context')])):  #43 (line in Coconut source)
    """
    data Context hashalg
    -- an HMAC of the bytes so far, which doesn't change: adding more makes a new one
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('outer', 'inner')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        outer: _Hash.Context  #43 (line in Coconut source)
        inner: _Hash.Context  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, inner,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __repr__(self) -> str:  #49 (line in Coconut source)
        return "<Context>"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'inner'))  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def _fit_key(alg: HashAlgorithm, key: bytes) -> bytes:  #52 (line in Coconut source)
    """A key that's as long as a block of the hash."""  #53 (line in Coconut source)
    _coconut_where_size_0 = hashBlockSize(alg)  #55 (line in Coconut source)
    _coconut_where_fitting_0 = key if len(key) <= _coconut_where_size_0 else convert(hashWith(alg, key))  #56 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_fitting_0.ljust)(_coconut_where_size_0, b"\0")  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fit_key)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def hmac(alg: HashAlgorithm, key: ByteArrayAccess, message: ByteArrayAccess) -> HMAC:  #59 (line in Coconut source)
    """
    hmac :: (ByteArrayAccess key, ByteArrayAccess message, HashAlgorithm a) => key -> message -> HMAC a
    -- with the algorithm first, which Haskell tells from the type
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(finalize)(update(initialize(alg, key), message))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmac)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def hmacLazy(  #67 (line in Coconut source)
    alg: HashAlgorithm,  #68 (line in Coconut source)
    key: ByteArrayAccess,  #69 (line in Coconut source)
    chunks: _coconut.typing.Iterable[ByteArrayAccess]  #70 (line in Coconut source)
    ) -> HMAC:  #71 (line in Coconut source)
    """
    hmacLazy :: (ByteArrayAccess key, HashAlgorithm a) => key -> Lazy.ByteString -> HMAC a
    -- of a message in chunks, one at a time
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(finalize)(updates(initialize(alg, key), chunks))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmacLazy)  #67 (line in Coconut source)


def initialize(alg: HashAlgorithm, key: ByteArrayAccess) -> Context:  #79 (line in Coconut source)
    """
    initialize :: (ByteArrayAccess key, HashAlgorithm a) => key -> Context a
    """  #82 (line in Coconut source)
    _coconut_where_fitted_0 = _fit_key(alg, convert(key))  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _coconut_lambda_0(pad: int):  #85 (line in Coconut source)
        return _coconut_tail_call_of(hashUpdate)(  #85 (line in Coconut source)
            hashInitWith(alg), xor(_coconut_where_fitted_0, bytes([pad,]) * len(_coconut_where_fitted_0)))  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #85 (line in Coconut source)



    _coconut_where_start_0 = _coconut_lambda_0  #85 (line in Coconut source)


    return Context(_coconut_where_start_0(0x5c), _coconut_where_start_0(0x36))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #79 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def update(ctx: Context, b: ByteArrayAccess) -> Context:  #90 (line in Coconut source)
    """
    update :: (ByteArrayAccess message, HashAlgorithm a) => Context a -> message -> Context a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(updates)(ctx, [b,])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #90 (line in Coconut source)


def updates(ctx: Context, bs: _coconut.typing.Iterable[ByteArrayAccess]) -> Context:  #97 (line in Coconut source)
    """
    updates :: (ByteArrayAccess message, HashAlgorithm a) => Context a -> [message] -> Context a
    """  #100 (line in Coconut source)
    return Context(ctx.outer, hashUpdates(ctx.inner, bs))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updates)  #97 (line in Coconut source)


def finalize(ctx: Context) -> HMAC:  #104 (line in Coconut source)
    """
    finalize :: HashAlgorithm a => Context a -> HMAC a
    """  #107 (line in Coconut source)
    return HMAC(hashFinalize(hashUpdate(ctx.outer, hashFinalize(ctx.inner))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #104 (line in Coconut source)


__all__ = [  #111 (line in Coconut source)
    "HMAC",  #112 (line in Coconut source)
    "Context",  #113 (line in Coconut source)
    "hmac",  #114 (line in Coconut source)
    "hmacLazy",  #115 (line in Coconut source)
    "initialize",  #116 (line in Coconut source)
    "update",  #117 (line in Coconut source)
    "updates",  #118 (line in Coconut source)
    "finalize"]  #119 (line in Coconut source)
