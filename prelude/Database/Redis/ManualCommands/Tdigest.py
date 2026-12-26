#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41b369d5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/Tdigest.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.Tdigest: t-digests, which estimate quantiles.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #8 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #8 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #9 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #10 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #10 (line in Coconut source)
from prelude.Database.Redis.Types import option  #10 (line in Coconut source)
from prelude.Database.Redis.Types import record  #10 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #10 (line in Coconut source)


class TDigestCreateOpts(_coconut.NamedTuple("TDigestCreateOpts", [("tdigestCreateCompression", 'Maybe[int]')])):  #13 (line in Coconut source)
    """
    data TDigestCreateOpts = TDigestCreateOpts {..}
    """  #16 (line in Coconut source)


    #: defaultTDigestCreateOpts :: TDigestCreateOpts
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('tdigestCreateCompression',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        tdigestCreateCompression: Maybe[int]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tdigestCreateCompression,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls, tdigestCreateCompression: Maybe[int]=nothing):  #13 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tdigestCreateCompression,))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #13 (line in Coconut source)
        _field_defaults = {"tdigestCreateCompression": __new__.__defaults__[0]}  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tdigestCreateCompression',))  #13 (line in Coconut source)

defaultTDigestCreateOpts: TDigestCreateOpts = TDigestCreateOpts()  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


class TDigestMergeOpts(_coconut.NamedTuple("TDigestMergeOpts", [("tdigestMergeCompression", 'Maybe[int]'), ("tdigestMergeOverride", 'bool')])):  #23 (line in Coconut source)
    """
    data TDigestMergeOpts = TDigestMergeOpts {..}
    """  #29 (line in Coconut source)


    #: defaultTDigestMergeOpts :: TDigestMergeOpts
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('tdigestMergeCompression', 'tdigestMergeOverride')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        tdigestMergeCompression: Maybe[int]  #23 (line in Coconut source)
        tdigestMergeOverride: bool  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tdigestMergeCompression, tdigestMergeOverride,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    def __new__(cls,  #23 (line in Coconut source)
        tdigestMergeCompression: Maybe[int]=nothing,  #24 (line in Coconut source)
        tdigestMergeOverride: bool=False):  #25 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tdigestMergeCompression, tdigestMergeOverride))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #23 (line in Coconut source)
        _field_defaults = {"tdigestMergeCompression": __new__.__defaults__[0], "tdigestMergeOverride": __new__.__defaults__[1]}  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tdigestMergeCompression', 'tdigestMergeOverride'))  #23 (line in Coconut source)

defaultTDigestMergeOpts: TDigestMergeOpts = TDigestMergeOpts()  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


class TDigestInfo(_coconut.NamedTuple("TDigestInfo", [("tdigestInfoCompression", 'int'), ("tdigestInfoCapacity", 'int'), ("tdigestInfoMergedNodes", 'int'), ("tdigestInfoUnmergedNodes", 'int'), ("tdigestInfoMergedWeight", 'int'), ("tdigestInfoUnmergedWeight", 'int'), ("tdigestInfoObservations", 'int'), ("tdigestInfoTotalCompressions", 'int'), ("tdigestInfoMemoryUsage", 'int')])):  #36 (line in Coconut source)
    """
    data TDigestInfo = TDigestInfo {..}
    """  #49 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('tdigestInfoCompression', 'tdigestInfoCapacity', 'tdigestInfoMergedNodes', 'tdigestInfoUnmergedNodes', 'tdigestInfoMergedWeight', 'tdigestInfoUnmergedWeight', 'tdigestInfoObservations', 'tdigestInfoTotalCompressions', 'tdigestInfoMemoryUsage')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        tdigestInfoCompression: int  #36 (line in Coconut source)
        tdigestInfoCapacity: int  #36 (line in Coconut source)
        tdigestInfoMergedNodes: int  #36 (line in Coconut source)
        tdigestInfoUnmergedNodes: int  #36 (line in Coconut source)
        tdigestInfoMergedWeight: int  #36 (line in Coconut source)
        tdigestInfoUnmergedWeight: int  #36 (line in Coconut source)
        tdigestInfoObservations: int  #36 (line in Coconut source)
        tdigestInfoTotalCompressions: int  #36 (line in Coconut source)
        tdigestInfoMemoryUsage: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tdigestInfoCompression, tdigestInfoCapacity, tdigestInfoMergedNodes, tdigestInfoUnmergedNodes, tdigestInfoMergedWeight, tdigestInfoUnmergedWeight, tdigestInfoObservations, tdigestInfoTotalCompressions, tdigestInfoMemoryUsage,) = _coconut.data_field_getters(9)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @staticmethod  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, TDigestInfo]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #52 (line in Coconut source)
            TDigestInfo, [  #53 (line in Coconut source)
                "Compression",  #55 (line in Coconut source)
                "Capacity",  #56 (line in Coconut source)
                "Merged nodes",  #57 (line in Coconut source)
                "Unmerged nodes",  #58 (line in Coconut source)
                "Merged weight",  #59 (line in Coconut source)
                "Unmerged weight",  #60 (line in Coconut source)
                "Observations",  #61 (line in Coconut source)
                "Total compressions",  #62 (line in Coconut source)
                "Memory usage"],  #63 (line in Coconut source)
            r)  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tdigestInfoCompression', 'tdigestInfoCapacity', 'tdigestInfoMergedNodes', 'tdigestInfoUnmergedNodes', 'tdigestInfoMergedWeight', 'tdigestInfoUnmergedWeight', 'tdigestInfoObservations', 'tdigestInfoTotalCompressions', 'tdigestInfoMemoryUsage'))  #52 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def _tdigestCreateOptsToArgs(opts: TDigestCreateOpts) -> T.List[T.Any]:  #69 (line in Coconut source)
    return _coconut_tail_call_of(option)(opts.tdigestCreateCompression, "COMPRESSION")  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tdigestCreateOptsToArgs)  #69 (line in Coconut source)


def _tdigestMergeOptsToArgs(opts: TDigestMergeOpts) -> T.List[T.Any]:  #73 (line in Coconut source)
    return [  #74 (line in Coconut source)
        *option(opts.tdigestMergeCompression, "COMPRESSION"),  #75 (line in Coconut source)
        *flag(opts.tdigestMergeOverride, "OVERRIDE")]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tdigestMergeOptsToArgs)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def tdigestAdd(key: ByteString, values: _coconut.typing.Sequence[float]) -> Returning[Status]:  #80 (line in Coconut source)
    """
    tdigestAdd :: RedisCtx m f => ByteString -> NonEmpty Double -> m (f Status)
    -- adds one or more observations to a t-digest sketch
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TDIGEST.ADD", key, *values])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestAdd)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def tdigestByrank(key: ByteString, ranks: _coconut.typing.Sequence[int]) -> Returning[_coconut.typing.Sequence[float]]:  #88 (line in Coconut source)
    """
    tdigestByrank :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f [Double])
    -- returns observations by their ascending ranks from a t-digest sketch
    """  #92 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #93 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_0], ["TDIGEST.BYRANK", key, *ranks])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestByrank)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def tdigestByrevrank(key: ByteString, ranks: _coconut.typing.Sequence[int]) -> Returning[_coconut.typing.Sequence[float]]:  #96 (line in Coconut source)
    """
    tdigestByrevrank :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f [Double])
    -- returns observations by their descending ranks from a t-digest sketch
    """  #100 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #101 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_1], ["TDIGEST.BYREVRANK", key, *ranks])  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestByrevrank)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def tdigestCdf(key: ByteString, values: _coconut.typing.Sequence[float]) -> Returning[_coconut.typing.Sequence[float]]:  #104 (line in Coconut source)
    """
    tdigestCdf :: RedisCtx m f => ByteString -> NonEmpty Double -> m (f [Double])
    -- returns cumulative distribution estimates for one or more observations
    """  #108 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #109 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_2], ["TDIGEST.CDF", key, *values])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestCdf)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def tdigestCreateOpts(key: ByteString, opts: TDigestCreateOpts) -> Returning[Status]:  #112 (line in Coconut source)
    """
    tdigestCreateOpts :: RedisCtx m f => ByteString -> TDigestCreateOpts -> m (f Status)
    -- creates an empty t-digest sketch
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TDIGEST.CREATE", key, *_tdigestCreateOptsToArgs(opts)])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestCreateOpts)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def tdigestCreate(key: ByteString) -> Returning[Status]:  #120 (line in Coconut source)
    """
    tdigestCreate :: RedisCtx m f => ByteString -> m (f Status)
    -- creates an empty t-digest sketch
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(tdigestCreateOpts)(key, defaultTDigestCreateOpts)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestCreate)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def tdigestInfo(key: ByteString) -> Returning[TDigestInfo]:  #128 (line in Coconut source)
    """
    tdigestInfo :: RedisCtx m f => ByteString -> m (f TDigestInfo)
    -- returns information about a t-digest sketch
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(TDigestInfo, ["TDIGEST.INFO", key])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestInfo)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def tdigestMax(key: ByteString) -> Returning[float]:  #136 (line in Coconut source)
    """
    tdigestMax :: RedisCtx m f => ByteString -> m (f Double)
    -- returns the maximum observation in a t-digest sketch
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["TDIGEST.MAX", key])  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestMax)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def tdigestMergeOpts(  #144 (line in Coconut source)
    destination: ByteString,  #145 (line in Coconut source)
    sources: _coconut.typing.Sequence[ByteString],  #146 (line in Coconut source)
    opts: TDigestMergeOpts  #147 (line in Coconut source)
    ) -> Returning[Status]:  #148 (line in Coconut source)
    """
    tdigestMergeOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> TDigestMergeOpts -> m (f Status)
    -- merges multiple t-digest sketches into a destination sketch
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #153 (line in Coconut source)
        Status, [  #154 (line in Coconut source)
            "TDIGEST.MERGE",  #156 (line in Coconut source)
            destination,  #157 (line in Coconut source)
            len(sources),  #158 (line in Coconut source)
            *sources,  #159 (line in Coconut source)
            *_tdigestMergeOptsToArgs(opts)])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestMergeOpts)  #144 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def tdigestMerge(destination: ByteString, sources: _coconut.typing.Sequence[ByteString]) -> Returning[Status]:  #165 (line in Coconut source)
    """
    tdigestMerge :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Status)
    -- merges multiple t-digest sketches into a destination sketch
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(tdigestMergeOpts)(destination, sources, defaultTDigestMergeOpts)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestMerge)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def tdigestMin(key: ByteString) -> Returning[float]:  #173 (line in Coconut source)
    """
    tdigestMin :: RedisCtx m f => ByteString -> m (f Double)
    -- returns the minimum observation in a t-digest sketch
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["TDIGEST.MIN", key])  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestMin)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def tdigestQuantile(key: ByteString, quantiles: _coconut.typing.Sequence[float]) -> Returning[_coconut.typing.Sequence[float]]:  #181 (line in Coconut source)
    """
    tdigestQuantile :: RedisCtx m f => ByteString -> NonEmpty Double -> m (f [Double])
    -- returns quantile estimates for one or more quantiles
    """  #185 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #186 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_3], ["TDIGEST.QUANTILE", key, *quantiles])  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestQuantile)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def tdigestRank(key: ByteString, values: _coconut.typing.Sequence[float]) -> Returning[_coconut.typing.Sequence[int]]:  #189 (line in Coconut source)
    """
    tdigestRank :: RedisCtx m f => ByteString -> NonEmpty Double -> m (f [Integer])
    -- returns ascending rank estimates for one or more observations
    """  #193 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #194 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_4], ["TDIGEST.RANK", key, *values])  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestRank)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def tdigestReset(key: ByteString) -> Returning[Status]:  #197 (line in Coconut source)
    """
    tdigestReset :: RedisCtx m f => ByteString -> m (f Status)
    -- resets a t-digest sketch to its empty state
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TDIGEST.RESET", key])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestReset)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def tdigestRevrank(key: ByteString, values: _coconut.typing.Sequence[float]) -> Returning[_coconut.typing.Sequence[int]]:  #205 (line in Coconut source)
    """
    tdigestRevrank :: RedisCtx m f => ByteString -> NonEmpty Double -> m (f [Integer])
    -- returns descending rank estimates for one or more observations
    """  #209 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #210 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_5], ["TDIGEST.REVRANK", key, *values])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestRevrank)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def tdigestTrimmedMean(  #213 (line in Coconut source)
    key: ByteString,  #214 (line in Coconut source)
    lowCut: float,  #215 (line in Coconut source)
    highCut: float  #216 (line in Coconut source)
    ) -> Returning[float]:  #217 (line in Coconut source)
    """
    tdigestTrimmedMean :: RedisCtx m f => ByteString -> Double -> Double -> m (f Double)
    -- returns the trimmed mean for observations within the provided quantile range
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["TDIGEST.TRIMMED_MEAN", key, lowCut, highCut])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigestTrimmedMean)  #213 (line in Coconut source)


__all__ = [  #225 (line in Coconut source)
    "TDigestCreateOpts",  #226 (line in Coconut source)
    "defaultTDigestCreateOpts",  #227 (line in Coconut source)
    "TDigestMergeOpts",  #228 (line in Coconut source)
    "defaultTDigestMergeOpts",  #229 (line in Coconut source)
    "TDigestInfo",  #230 (line in Coconut source)
    "tdigestAdd",  #231 (line in Coconut source)
    "tdigestByrank",  #232 (line in Coconut source)
    "tdigestByrevrank",  #233 (line in Coconut source)
    "tdigestCdf",  #234 (line in Coconut source)
    "tdigestCreateOpts",  #235 (line in Coconut source)
    "tdigestCreate",  #236 (line in Coconut source)
    "tdigestInfo",  #237 (line in Coconut source)
    "tdigestMax",  #238 (line in Coconut source)
    "tdigestMergeOpts",  #239 (line in Coconut source)
    "tdigestMerge",  #240 (line in Coconut source)
    "tdigestMin",  #241 (line in Coconut source)
    "tdigestQuantile",  #242 (line in Coconut source)
    "tdigestRank",  #243 (line in Coconut source)
    "tdigestReset",  #244 (line in Coconut source)
    "tdigestRevrank",  #245 (line in Coconut source)
    "tdigestTrimmedMean"]  #246 (line in Coconut source)
