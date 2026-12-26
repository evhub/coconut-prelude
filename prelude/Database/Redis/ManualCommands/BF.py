#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8b7bd36

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/BF.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.BF: Bloom filters on the server.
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


class BFInfo(_coconut.NamedTuple("BFInfo", [("bfInfoCapacity", 'int'), ("bfInfoSize", 'int'), ("bfInfoFilters", 'int'), ("bfInfoItems", 'int'), ("bfInfoExpansion", 'int')])):  #13 (line in Coconut source)
    """
    data BFInfo = BFInfo {..}
    """  #22 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('bfInfoCapacity', 'bfInfoSize', 'bfInfoFilters', 'bfInfoItems', 'bfInfoExpansion')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        bfInfoCapacity: int  #13 (line in Coconut source)
        bfInfoSize: int  #13 (line in Coconut source)
        bfInfoFilters: int  #13 (line in Coconut source)
        bfInfoItems: int  #13 (line in Coconut source)
        bfInfoExpansion: int  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bfInfoCapacity, bfInfoSize, bfInfoFilters, bfInfoItems, bfInfoExpansion,) = _coconut.data_field_getters(5)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, BFInfo]:  #25 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #25 (line in Coconut source)
            BFInfo, [  #26 (line in Coconut source)
                "Capacity",  #28 (line in Coconut source)
                "Size",  #29 (line in Coconut source)
                "Number of filters",  #30 (line in Coconut source)
                "Number of items inserted",  #31 (line in Coconut source)
                "Expansion rate"],  #32 (line in Coconut source)
            r)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bfInfoCapacity', 'bfInfoSize', 'bfInfoFilters', 'bfInfoItems', 'bfInfoExpansion'))  #25 (line in Coconut source)

class BFReserveOpts(_coconut.NamedTuple("BFReserveOpts", [("bfReserveExpansion", 'Maybe[int]'), ("bfReserveNonScaling", 'bool')])):  #38 (line in Coconut source)
    """
    data BFReserveOpts = BFReserveOpts {..}
    """  #44 (line in Coconut source)


    #: defaultBFReserveOpts :: BFReserveOpts
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('bfReserveExpansion', 'bfReserveNonScaling')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        bfReserveExpansion: Maybe[int]  #38 (line in Coconut source)
        bfReserveNonScaling: bool  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bfReserveExpansion, bfReserveNonScaling,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls,  #38 (line in Coconut source)
        bfReserveExpansion: Maybe[int]=nothing,  #39 (line in Coconut source)
        bfReserveNonScaling: bool=False):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (bfReserveExpansion, bfReserveNonScaling))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #38 (line in Coconut source)
        _field_defaults = {"bfReserveExpansion": __new__.__defaults__[0], "bfReserveNonScaling": __new__.__defaults__[1]}  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bfReserveExpansion', 'bfReserveNonScaling'))  #38 (line in Coconut source)

defaultBFReserveOpts: BFReserveOpts = BFReserveOpts()  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


class BFInsertOpts(_coconut.NamedTuple("BFInsertOpts", [("bfInsertCapacity", 'Maybe[int]'), ("bfInsertError", 'Maybe[float]'), ("bfInsertExpansion", 'Maybe[int]'), ("bfInsertNoCreate", 'bool'), ("bfInsertNonScaling", 'bool')])):  #51 (line in Coconut source)
    """
    data BFInsertOpts = BFInsertOpts {..}
    """  #60 (line in Coconut source)


    #: defaultBFInsertOpts :: BFInsertOpts
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('bfInsertCapacity', 'bfInsertError', 'bfInsertExpansion', 'bfInsertNoCreate', 'bfInsertNonScaling')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        bfInsertCapacity: Maybe[int]  #51 (line in Coconut source)
        bfInsertError: Maybe[float]  #51 (line in Coconut source)
        bfInsertExpansion: Maybe[int]  #51 (line in Coconut source)
        bfInsertNoCreate: bool  #51 (line in Coconut source)
        bfInsertNonScaling: bool  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bfInsertCapacity, bfInsertError, bfInsertExpansion, bfInsertNoCreate, bfInsertNonScaling,) = _coconut.data_field_getters(5)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    def __new__(cls,  #51 (line in Coconut source)
        bfInsertCapacity: Maybe[int]=nothing,  #52 (line in Coconut source)
        bfInsertError: Maybe[float]=nothing,  #53 (line in Coconut source)
        bfInsertExpansion: Maybe[int]=nothing,  #54 (line in Coconut source)
        bfInsertNoCreate: bool=False,  #55 (line in Coconut source)
        bfInsertNonScaling: bool=False):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (bfInsertCapacity, bfInsertError, bfInsertExpansion, bfInsertNoCreate, bfInsertNonScaling))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #51 (line in Coconut source)
        _field_defaults = {"bfInsertCapacity": __new__.__defaults__[0], "bfInsertError": __new__.__defaults__[1], "bfInsertExpansion": __new__.__defaults__[2], "bfInsertNoCreate": __new__.__defaults__[3], "bfInsertNonScaling": __new__.__defaults__[4]}  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bfInsertCapacity', 'bfInsertError', 'bfInsertExpansion', 'bfInsertNoCreate', 'bfInsertNonScaling'))  #51 (line in Coconut source)

defaultBFInsertOpts: BFInsertOpts = BFInsertOpts()  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


def _bfReserveOptsToArgs(opts: BFReserveOpts) -> T.List[T.Any]:  #67 (line in Coconut source)
    return [  #68 (line in Coconut source)
        *option(opts.bfReserveExpansion, "EXPANSION"),  #69 (line in Coconut source)
        *flag(opts.bfReserveNonScaling, "NONSCALING")]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bfReserveOptsToArgs)  #67 (line in Coconut source)


def _bfInsertOptsToArgs(opts: BFInsertOpts) -> T.List[T.Any]:  #74 (line in Coconut source)
    return [  #75 (line in Coconut source)
        *option(opts.bfInsertCapacity, "CAPACITY"),  #76 (line in Coconut source)
        *option(opts.bfInsertError, "ERROR"),  #77 (line in Coconut source)
        *option(opts.bfInsertExpansion, "EXPANSION"),  #78 (line in Coconut source)
        *flag(opts.bfInsertNoCreate, "NOCREATE"),  #79 (line in Coconut source)
        *flag(opts.bfInsertNonScaling, "NONSCALING")]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bfInsertOptsToArgs)  #74 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def bfadd(key: ByteString, item: ByteString) -> Returning[bool]:  #84 (line in Coconut source)
    """
    bfadd :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- adds an item to a Bloom filter
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["BF.ADD", key, item])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfadd)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def bfcard(key: ByteString) -> Returning[int]:  #92 (line in Coconut source)
    """
    bfcard :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the cardinality of a Bloom filter
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["BF.CARD", key])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfcard)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def bfexists(key: ByteString, item: ByteString) -> Returning[bool]:  #100 (line in Coconut source)
    """
    bfexists :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- determines whether an item was added to a Bloom filter
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["BF.EXISTS", key, item])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfexists)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def bfinfo(key: ByteString) -> Returning[BFInfo]:  #108 (line in Coconut source)
    """
    bfinfo :: RedisCtx m f => ByteString -> m (f BFInfo)
    -- returns information about a Bloom filter
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(BFInfo, ["BF.INFO", key])  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfo)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def bfinfoCapacity(key: ByteString) -> Returning[_coconut.typing.Sequence[int]]:  #116 (line in Coconut source)
    """
    bfinfoCapacity :: RedisCtx m f => ByteString -> m (f [Integer])
    -- returns the configured capacity of a Bloom filter
    """  #120 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #121 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], ["BF.INFO", key, "CAPACITY"])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfoCapacity)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def bfinfoSize(key: ByteString) -> Returning[_coconut.typing.Sequence[int]]:  #124 (line in Coconut source)
    """
    bfinfoSize :: RedisCtx m f => ByteString -> m (f [Integer])
    -- returns the size in bytes of a Bloom filter
    """  #128 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #129 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], ["BF.INFO", key, "SIZE"])  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfoSize)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def bfinfoFilters(key: ByteString) -> Returning[_coconut.typing.Sequence[int]]:  #132 (line in Coconut source)
    """
    bfinfoFilters :: RedisCtx m f => ByteString -> m (f [Integer])
    -- returns the number of sub-filters in a Bloom filter
    """  #136 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #137 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2], ["BF.INFO", key, "FILTERS"])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfoFilters)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def bfinfoItems(key: ByteString) -> Returning[_coconut.typing.Sequence[int]]:  #140 (line in Coconut source)
    """
    bfinfoItems :: RedisCtx m f => ByteString -> m (f [Integer])
    -- returns the number of unique inserted items detected by a Bloom filter
    """  #144 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #145 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_3], ["BF.INFO", key, "ITEMS"])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfoItems)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def bfinfoExpansion(key: ByteString) -> Returning[_coconut.typing.Sequence[Maybe[int]]]:  #148 (line in Coconut source)
    """
    bfinfoExpansion :: RedisCtx m f => ByteString -> m (f [Maybe Integer])
    -- returns the expansion rate of a Bloom filter
    """  #152 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[int]]  #153 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[int]]', _coconut_type_expr_4], ["BF.INFO", key, "EXPANSION"])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinfoExpansion)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def bfinsertOpts(  #156 (line in Coconut source)
    key: ByteString,  #157 (line in Coconut source)
    items: _coconut.typing.Sequence[ByteString],  #158 (line in Coconut source)
    opts: BFInsertOpts  #159 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bool]]:  #160 (line in Coconut source)
    """
    bfinsertOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> BFInsertOpts -> m (f [Bool])
    -- adds one or more items to a Bloom filter, creating it when needed
    """  #164 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #165 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_5]  #165 (line in Coconut source)
        , ["BF.INSERT", key, *_bfInsertOptsToArgs(opts), "ITEMS", *items])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinsertOpts)  #156 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def bfinsert(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #170 (line in Coconut source)
    """
    bfinsert :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- adds one or more items to a Bloom filter, creating it when needed
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(bfinsertOpts)(key, items, defaultBFInsertOpts)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfinsert)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def bfmadd(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #178 (line in Coconut source)
    """
    bfmadd :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- adds one or more items to a Bloom filter
    """  #182 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #183 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_6], ["BF.MADD", key, *items])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfmadd)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def bfmexists(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #186 (line in Coconut source)
    """
    bfmexists :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- checks whether one or more items were added to a Bloom filter
    """  #190 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #191 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_7], ["BF.MEXISTS", key, *items])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfmexists)  #186 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def bfreserveOpts(  #194 (line in Coconut source)
    key: ByteString,  #195 (line in Coconut source)
    errorRate: float,  #196 (line in Coconut source)
    capacity: int,  #197 (line in Coconut source)
    opts: BFReserveOpts  #198 (line in Coconut source)
    ) -> Returning[Status]:  #199 (line in Coconut source)
    """
    bfreserveOpts :: RedisCtx m f => ByteString -> Double -> Integer -> BFReserveOpts -> m (f Status)
    -- creates an empty Bloom filter
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #204 (line in Coconut source)
        Status, ["BF.RESERVE", key, errorRate, capacity, *_bfReserveOptsToArgs(opts)])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfreserveOpts)  #194 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def bfreserve(key: ByteString, errorRate: float, capacity: int) -> Returning[Status]:  #209 (line in Coconut source)
    """
    bfreserve :: RedisCtx m f => ByteString -> Double -> Integer -> m (f Status)
    -- creates an empty Bloom filter
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(bfreserveOpts)(key, errorRate, capacity, defaultBFReserveOpts)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfreserve)  #209 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "BFInfo",  #218 (line in Coconut source)
    "BFReserveOpts",  #219 (line in Coconut source)
    "defaultBFReserveOpts",  #220 (line in Coconut source)
    "BFInsertOpts",  #221 (line in Coconut source)
    "defaultBFInsertOpts",  #222 (line in Coconut source)
    "bfadd",  #223 (line in Coconut source)
    "bfcard",  #224 (line in Coconut source)
    "bfexists",  #225 (line in Coconut source)
    "bfinfo",  #226 (line in Coconut source)
    "bfinfoCapacity",  #227 (line in Coconut source)
    "bfinfoSize",  #228 (line in Coconut source)
    "bfinfoFilters",  #229 (line in Coconut source)
    "bfinfoItems",  #230 (line in Coconut source)
    "bfinfoExpansion",  #231 (line in Coconut source)
    "bfinsertOpts",  #232 (line in Coconut source)
    "bfinsert",  #233 (line in Coconut source)
    "bfmadd",  #234 (line in Coconut source)
    "bfmexists",  #235 (line in Coconut source)
    "bfreserveOpts",  #236 (line in Coconut source)
    "bfreserve"]  #237 (line in Coconut source)
