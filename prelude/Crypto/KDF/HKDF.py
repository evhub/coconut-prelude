#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73856d43

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Crypto/KDF/HKDF.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.KDF.HKDF (the crypton package): any number of keys out of one secret
(which has to be hard to guess already, unlike a password).

    prk = extract(SHA256(), salt, secret)
    (expand(prk, b"encryption", 32), expand(prk, b"signing", 32))

This module is meant to be imported qualified.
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



from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.Crypto.Hash import digestFromByteString  #12 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #13 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #14 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #15 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #15 (line in Coconut source)
from prelude.Data.ByteArray import convert  #15 (line in Coconut source)


class PRK(_coconut.NamedTuple("PRK", [("algorithm", 'HashAlgorithm'), ("key", 'ScrubbedBytes')])):  #18 (line in Coconut source)
    """
    data PRK a
    """  #21 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('algorithm', 'key')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        algorithm: HashAlgorithm  #18 (line in Coconut source)
        key: ScrubbedBytes  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, key,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    @_coconut_tco  #23 (line in Coconut source)
    def __bytes__(self) -> bytes:  #23 (line in Coconut source)
        return _coconut_tail_call_of(convert)(self.key)  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'key'))  #23 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def extract(alg: HashAlgorithm, salt: ByteArrayAccess, secret: ByteArrayAccess) -> PRK:  #26 (line in Coconut source)
    """
    extract :: (HashAlgorithm a, ByteArrayAccess salt, ByteArrayAccess ikm) => salt -> ikm -> PRK a
    -- with the algorithm first, which Haskell tells from the type
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(extractSkip)(alg, hmac(alg, salt, secret))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #26 (line in Coconut source)


def extractSkip(alg: HashAlgorithm, secret: ByteArrayAccess) -> PRK:  #34 (line in Coconut source)
    """
    extractSkip :: ByteArrayAccess ikm => ikm -> PRK a
    -- for a secret that's as good as random already
    """  #38 (line in Coconut source)
    return PRK(alg, ScrubbedBytes(convert(secret)))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractSkip)  #34 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def expand(prk: PRK, info: ByteArrayAccess, size: int) -> bytes:  #42 (line in Coconut source)
    """
    expand :: (HashAlgorithm a, ByteArrayAccess info, ByteArray out) => PRK a -> info -> Int -> out
    -- size bytes that are for info, at most 255 times as many as a digest has
    """  #46 (line in Coconut source)
    _coconut_where_count__0 = -(-size // hashDigestSize(prk.algorithm))  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def _coconut_lambda_0(block: bytes, i: int):  #53 (line in Coconut source)
        return _coconut_tail_call_of(convert)(  #53 (line in Coconut source)
            hmac(prk.algorithm, prk, block + convert(info) + bytes([i,])))  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"bytes": lambda: bytes, "int": lambda: int})  #53 (line in Coconut source)



    _coconut_where_after_0 = _coconut_lambda_0  #53 (line in Coconut source)
    _coconut_where_blocks_0 = scan(_coconut_where_after_0, range(1, _coconut_where_count__0 + 1), b"")  #56 (line in Coconut source)


    if _coconut_where_count__0 > 255:  #48 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"HKDF: can't make {size} bytes")  #48 (line in Coconut source)
    return b"".join(_coconut_where_blocks_0)[:max(size, 0)]  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #42 (line in Coconut source)


def toPRK(alg: HashAlgorithm, b: ByteArrayAccess) -> Maybe[PRK]:  #59 (line in Coconut source)
    """
    toPRK :: (HashAlgorithm a, ByteArrayAccess ba) => ba -> Maybe (PRK a)
    -- if it's as long as a digest of alg is
    """  #63 (line in Coconut source)
    return (fmap)(_coconut_partial(extractSkip, alg), digestFromByteString(alg, b))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPRK)  #59 (line in Coconut source)


__all__ = [  #67 (line in Coconut source)
    "PRK",  #68 (line in Coconut source)
    "extract",  #69 (line in Coconut source)
    "extractSkip",  #70 (line in Coconut source)
    "expand",  #71 (line in Coconut source)
    "toPRK"]  #72 (line in Coconut source)
