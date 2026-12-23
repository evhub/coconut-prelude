#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd380f10

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.Crypto.Hash import Digest  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashFinalize  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashInitWith  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdate  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdates  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #14 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashBlockSize  #14 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #15 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #15 (line in Coconut source)
from prelude.Data.ByteArray import convert  #15 (line in Coconut source)
from prelude.Data.ByteArray import xor  #15 (line in Coconut source)
import prelude.Crypto.Hash as _Hash  #16 (line in Coconut source)


class HMAC(_coconut.typing.NamedTuple("HMAC", [("hmacGetDigest", 'Digest')])):  #19 (line in Coconut source)
    """
    newtype HMAC a = HMAC {hmacGetDigest :: Digest a}
    """  #22 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('hmacGetDigest',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        hmacGetDigest: Digest  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hmacGetDigest,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    @_coconut_tco  #24 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #24 (line in Coconut source)
        if TYPE_CHECKING:  #25 (line in Coconut source)
            return (isinstance)(other, HMAC) and constEq(self.hmacGetDigest, T.cast(HMAC, other).hmacGetDigest)  #25 (line in Coconut source)
        else:  #25 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, HMAC)  #25 (line in Coconut source)
            if not _coconut_tail_operand_0:  #25 (line in Coconut source)
                return _coconut_tail_operand_0  #25 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(self.hmacGetDigest, T.cast(HMAC, other).hmacGetDigest)  #25 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #27 (line in Coconut source)
        return not self == other  #27 (line in Coconut source)


    def __hash__(self) -> int:  #29 (line in Coconut source)
        return hash(self.hmacGetDigest)  #29 (line in Coconut source)


    def __bytes__(self) -> bytes:  #31 (line in Coconut source)
        return self.hmacGetDigest.digest  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hmacGetDigest',))  #31 (line in Coconut source)

class Context(_coconut.typing.NamedTuple("Context", [("outer", '_Hash.Context'), ("inner", '_Hash.Context')])):  #34 (line in Coconut source)
    """
    data Context hashalg
    -- an HMAC of the bytes so far, which doesn't change: adding more makes a new one
    """  #38 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('outer', 'inner')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        outer: _Hash.Context  #34 (line in Coconut source)
        inner: _Hash.Context  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, inner,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __repr__(self) -> str:  #40 (line in Coconut source)
        return "<Context>"  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'inner'))  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def _fit_key(alg: HashAlgorithm, key: bytes) -> bytes:  #43 (line in Coconut source)
    """A key that's as long as a block of the hash."""  #44 (line in Coconut source)
    _coconut_where_size_0 = hashBlockSize(alg)  #46 (line in Coconut source)
    _coconut_where_fitting_0 = key if len(key) <= _coconut_where_size_0 else convert(hashWith(alg, key))  #47 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_fitting_0.ljust)(_coconut_where_size_0, b"\0")  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fit_key)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def hmac(alg: HashAlgorithm, key: ByteArrayAccess, message: ByteArrayAccess) -> HMAC:  #50 (line in Coconut source)
    """
    hmac :: (ByteArrayAccess key, ByteArrayAccess message, HashAlgorithm a) => key -> message -> HMAC a
    -- with the algorithm first, which Haskell tells from the type
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(finalize)(update(initialize(alg, key), message))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmac)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def hmacLazy(alg: HashAlgorithm, key: ByteArrayAccess, chunks: _coconut.typing.Iterable[ByteArrayAccess]) -> HMAC:  #58 (line in Coconut source)
    """
    hmacLazy :: (ByteArrayAccess key, HashAlgorithm a) => key -> Lazy.ByteString -> HMAC a
    -- of a message in chunks, one at a time
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(finalize)(updates(initialize(alg, key), chunks))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmacLazy)  #58 (line in Coconut source)


def initialize(alg: HashAlgorithm, key: ByteArrayAccess) -> Context:  #66 (line in Coconut source)
    """
    initialize :: (ByteArrayAccess key, HashAlgorithm a) => key -> Context a
    """  #69 (line in Coconut source)
    _coconut_where_fitted_0 = _fit_key(alg, convert(key))  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _coconut_lambda_0(pad: int):  #72 (line in Coconut source)
        return _coconut_tail_call_of(hashUpdate)(hashInitWith(alg), xor(_coconut_where_fitted_0, bytes([pad,]) * len(_coconut_where_fitted_0)))  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #72 (line in Coconut source)



    _coconut_where_start_0 = _coconut_lambda_0  #72 (line in Coconut source)


    return Context(_coconut_where_start_0(0x5c), _coconut_where_start_0(0x36))  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #66 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def update(ctx: Context, b: ByteArrayAccess) -> Context:  #75 (line in Coconut source)
    """
    update :: (ByteArrayAccess message, HashAlgorithm a) => Context a -> message -> Context a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(updates)(ctx, [b,])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #75 (line in Coconut source)


def updates(ctx: Context, bs: _coconut.typing.Iterable[ByteArrayAccess]) -> Context:  #82 (line in Coconut source)
    """
    updates :: (ByteArrayAccess message, HashAlgorithm a) => Context a -> [message] -> Context a
    """  #85 (line in Coconut source)
    return Context(ctx.outer, hashUpdates(ctx.inner, bs))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updates)  #82 (line in Coconut source)


def finalize(ctx: Context) -> HMAC:  #89 (line in Coconut source)
    """
    finalize :: HashAlgorithm a => Context a -> HMAC a
    """  #92 (line in Coconut source)
    return HMAC(hashFinalize(hashUpdate(ctx.outer, hashFinalize(ctx.inner))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #89 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "HMAC",  #97 (line in Coconut source)
    "Context",  #98 (line in Coconut source)
    "hmac",  #99 (line in Coconut source)
    "hmacLazy",  #100 (line in Coconut source)
    "initialize",  #101 (line in Coconut source)
    "update",  #102 (line in Coconut source)
    "updates",  #103 (line in Coconut source)
    "finalize"]  #104 (line in Coconut source)
