#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb5782b8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/CF.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.CF: cuckoo filters.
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
from prelude.Database.Redis.Types import enumerated  #10 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #10 (line in Coconut source)
from prelude.Database.Redis.Types import option  #10 (line in Coconut source)
from prelude.Database.Redis.Types import record  #10 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #10 (line in Coconut source)


class CFInfo(_coconut.NamedTuple("CFInfo", [("cfInfoSize", 'int'), ("cfInfoBuckets", 'int'), ("cfInfoFilters", 'int'), ("cfInfoItemsInserted", 'int'), ("cfInfoItemsDeleted", 'int'), ("cfInfoBucketSize", 'int'), ("cfInfoExpansion", 'int'), ("cfInfoMaxIterations", 'int')])):  #15 (line in Coconut source)
    """
    data CFInfo = CFInfo {..}
    """  #27 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('cfInfoSize', 'cfInfoBuckets', 'cfInfoFilters', 'cfInfoItemsInserted', 'cfInfoItemsDeleted', 'cfInfoBucketSize', 'cfInfoExpansion', 'cfInfoMaxIterations')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        cfInfoSize: int  #15 (line in Coconut source)
        cfInfoBuckets: int  #15 (line in Coconut source)
        cfInfoFilters: int  #15 (line in Coconut source)
        cfInfoItemsInserted: int  #15 (line in Coconut source)
        cfInfoItemsDeleted: int  #15 (line in Coconut source)
        cfInfoBucketSize: int  #15 (line in Coconut source)
        cfInfoExpansion: int  #15 (line in Coconut source)
        cfInfoMaxIterations: int  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cfInfoSize, cfInfoBuckets, cfInfoFilters, cfInfoItemsInserted, cfInfoItemsDeleted, cfInfoBucketSize, cfInfoExpansion, cfInfoMaxIterations,) = _coconut.data_field_getters(8)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, CFInfo]:  #30 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #30 (line in Coconut source)
            CFInfo, [  #31 (line in Coconut source)
                "Size",  #33 (line in Coconut source)
                "Number of buckets",  #34 (line in Coconut source)
                "Number of filters",  #35 (line in Coconut source)
                "Number of items inserted",  #36 (line in Coconut source)
                "Number of items deleted",  #37 (line in Coconut source)
                "Bucket size",  #38 (line in Coconut source)
                "Expansion rate",  #39 (line in Coconut source)
                "Max iterations"],  #40 (line in Coconut source)
            r)  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfInfoSize', 'cfInfoBuckets', 'cfInfoFilters', 'cfInfoItemsInserted', 'cfInfoItemsDeleted', 'cfInfoBucketSize', 'cfInfoExpansion', 'cfInfoMaxIterations'))  #30 (line in Coconut source)

class CFReserveOpts(_coconut.NamedTuple("CFReserveOpts", [("cfReserveBucketSize", 'Maybe[int]'), ("cfReserveMaxIterations", 'Maybe[int]'), ("cfReserveExpansion", 'Maybe[int]')])):  #46 (line in Coconut source)
    """
    data CFReserveOpts = CFReserveOpts {..}
    """  #53 (line in Coconut source)


    #: defaultCFReserveOpts :: CFReserveOpts
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('cfReserveBucketSize', 'cfReserveMaxIterations', 'cfReserveExpansion')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        cfReserveBucketSize: Maybe[int]  #46 (line in Coconut source)
        cfReserveMaxIterations: Maybe[int]  #46 (line in Coconut source)
        cfReserveExpansion: Maybe[int]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cfReserveBucketSize, cfReserveMaxIterations, cfReserveExpansion,) = _coconut.data_field_getters(3)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls,  #46 (line in Coconut source)
        cfReserveBucketSize: Maybe[int]=nothing,  #47 (line in Coconut source)
        cfReserveMaxIterations: Maybe[int]=nothing,  #48 (line in Coconut source)
        cfReserveExpansion: Maybe[int]=nothing):  #49 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cfReserveBucketSize, cfReserveMaxIterations, cfReserveExpansion))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #46 (line in Coconut source)
        _field_defaults = {"cfReserveBucketSize": __new__.__defaults__[0], "cfReserveMaxIterations": __new__.__defaults__[1], "cfReserveExpansion": __new__.__defaults__[2]}  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfReserveBucketSize', 'cfReserveMaxIterations', 'cfReserveExpansion'))  #46 (line in Coconut source)

defaultCFReserveOpts: CFReserveOpts = CFReserveOpts()  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


class CFInsertOpts(_coconut.NamedTuple("CFInsertOpts", [("cfInsertCapacity", 'Maybe[int]'), ("cfInsertNoCreate", 'bool')])):  #60 (line in Coconut source)
    """
    data CFInsertOpts = CFInsertOpts {..}
    """  #66 (line in Coconut source)


    #: defaultCFInsertOpts :: CFInsertOpts
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('cfInsertCapacity', 'cfInsertNoCreate')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        cfInsertCapacity: Maybe[int]  #60 (line in Coconut source)
        cfInsertNoCreate: bool  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cfInsertCapacity, cfInsertNoCreate,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls,  #60 (line in Coconut source)
        cfInsertCapacity: Maybe[int]=nothing,  #61 (line in Coconut source)
        cfInsertNoCreate: bool=False):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cfInsertCapacity, cfInsertNoCreate))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #60 (line in Coconut source)
        _field_defaults = {"cfInsertCapacity": __new__.__defaults__[0], "cfInsertNoCreate": __new__.__defaults__[1]}  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfInsertCapacity', 'cfInsertNoCreate'))  #60 (line in Coconut source)

defaultCFInsertOpts: CFInsertOpts = CFInsertOpts()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


class _coconut_union_CFInsertResult(_coconut.union_base):  #73 (line in Coconut source)
    """
    data CFInsertResult = CFInsertAdded | CFInsertAlreadyExists |
        CFInsertFilterFull
    """  #77 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CFInsertAdded], _coconut.typing.Type[CFInsertAlreadyExists], _coconut.typing.Type[CFInsertFilterFull]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CFInsertResult]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('CFInsertAdded', 'CFInsertAlreadyExists', 'CFInsertFilterFull')  #73 (line in Coconut source)

    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, CFInsertResult]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(  #84 (line in Coconut source)
            _INSERTION, r)  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CFInsertResult = _coconut.class_named(_coconut_py_str('CFInsertResult'))(_coconut_union_CFInsertResult)  #73 (line in Coconut source)
class CFInsertAdded(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertAdded", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class CFInsertAlreadyExists(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertAlreadyExists", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class CFInsertFilterFull(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertFilterFull", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    CFInsertResult = CFInsertAdded | CFInsertAlreadyExists | CFInsertFilterFull  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_CFInsertResult.__union_variants__ = (CFInsertAdded, CFInsertAlreadyExists, CFInsertFilterFull)  #73 (line in Coconut source)
    _coconut_union_CFInsertResult.__union__ = _coconut_union_CFInsertResult  #73 (line in Coconut source)
    CFInsertResult = _coconut_union_CFInsertResult  #73 (line in Coconut source)

_INSERTION: dict[_coconut.typing.Union[int, bytes], CFInsertResult] = {  #89 (line in Coconut source)
    1: CFInsertAdded(),  #90 (line in Coconut source)
    0: CFInsertAlreadyExists(),  #91 (line in Coconut source)
    -1: CFInsertFilterFull()}  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


def _cfReserveOptsToArgs(opts: CFReserveOpts) -> T.List[T.Any]:  #96 (line in Coconut source)
    return [  #97 (line in Coconut source)
        *option(opts.cfReserveBucketSize, "BUCKETSIZE"),  #98 (line in Coconut source)
        *option(opts.cfReserveMaxIterations, "MAXITERATIONS"),  #99 (line in Coconut source)
        *option(opts.cfReserveExpansion, "EXPANSION")]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cfReserveOptsToArgs)  #96 (line in Coconut source)


def _cfInsertOptsToArgs(opts: CFInsertOpts) -> T.List[T.Any]:  #104 (line in Coconut source)
    return [  #105 (line in Coconut source)
        *option(opts.cfInsertCapacity, "CAPACITY"),  #106 (line in Coconut source)
        *flag(opts.cfInsertNoCreate, "NOCREATE")]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cfInsertOptsToArgs)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def cfadd(key: ByteString, item: ByteString) -> Returning[bool]:  #111 (line in Coconut source)
    """
    cfadd :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- adds an item to a Cuckoo filter
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.ADD", key, item])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfadd)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def cfaddnx(key: ByteString, item: ByteString) -> Returning[bool]:  #119 (line in Coconut source)
    """
    cfaddnx :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- adds an item to a Cuckoo filter only if it did not already exist
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.ADDNX", key, item])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfaddnx)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def cfcount(key: ByteString, item: ByteString) -> Returning[int]:  #127 (line in Coconut source)
    """
    cfcount :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- returns the number of times an item might appear in a Cuckoo filter
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["CF.COUNT", key, item])  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfcount)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def cfdel(key: ByteString, item: ByteString) -> Returning[bool]:  #135 (line in Coconut source)
    """
    cfdel :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- deletes an item from a Cuckoo filter
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.DEL", key, item])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfdel)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def cfexists(key: ByteString, item: ByteString) -> Returning[bool]:  #143 (line in Coconut source)
    """
    cfexists :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- checks whether an item may exist in a Cuckoo filter
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.EXISTS", key, item])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfexists)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def cfinfo(key: ByteString) -> Returning[CFInfo]:  #151 (line in Coconut source)
    """
    cfinfo :: RedisCtx m f => ByteString -> m (f CFInfo)
    -- returns information about a Cuckoo filter
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(CFInfo, ["CF.INFO", key])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinfo)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def cfinsertOpts(  #159 (line in Coconut source)
    key: ByteString,  #160 (line in Coconut source)
    items: _coconut.typing.Sequence[ByteString],  #161 (line in Coconut source)
    opts: CFInsertOpts  #162 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #163 (line in Coconut source)
    """
    cfinsertOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> CFInsertOpts -> m (f
        [CFInsertResult])
    -- adds one or more items to a Cuckoo filter, creating it when needed
    """  #168 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CFInsertResult]  #169 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[CFInsertResult]', _coconut_type_expr_0],  #169 (line in Coconut source)
        ["CF.INSERT", key, *_cfInsertOptsToArgs(opts), "ITEMS", *items])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertOpts)  #159 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def cfinsert(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #175 (line in Coconut source)
    """
    cfinsert :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [CFInsertResult])
    -- adds one or more items to a Cuckoo filter, creating it when needed
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(cfinsertOpts)(key, items, defaultCFInsertOpts)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsert)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def cfinsertnxOpts(  #183 (line in Coconut source)
    key: ByteString,  #184 (line in Coconut source)
    items: _coconut.typing.Sequence[ByteString],  #185 (line in Coconut source)
    opts: CFInsertOpts  #186 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #187 (line in Coconut source)
    """
    cfinsertnxOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> CFInsertOpts -> m (f
        [CFInsertResult])
    -- adds one or more items to a Cuckoo filter only if they did not already exist
    """  #192 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CFInsertResult]  #193 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[CFInsertResult]', _coconut_type_expr_1],  #193 (line in Coconut source)
        ["CF.INSERTNX", key, *_cfInsertOptsToArgs(opts), "ITEMS", *items])  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertnxOpts)  #183 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def cfinsertnx(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #199 (line in Coconut source)
    """
    cfinsertnx :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [CFInsertResult])
    -- adds one or more items to a Cuckoo filter only if they did not already exist
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(cfinsertnxOpts)(key, items, defaultCFInsertOpts)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertnx)  #199 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def cfmexists(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #207 (line in Coconut source)
    """
    cfmexists :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- checks whether one or more items may exist in a Cuckoo filter
    """  #211 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #212 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_2], ["CF.MEXISTS", key, *items])  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfmexists)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def cfreserveOpts(  #215 (line in Coconut source)
    key: ByteString,  #216 (line in Coconut source)
    capacity: int,  #217 (line in Coconut source)
    opts: CFReserveOpts  #218 (line in Coconut source)
    ) -> Returning[Status]:  #219 (line in Coconut source)
    """
    cfreserveOpts :: RedisCtx m f => ByteString -> Integer -> CFReserveOpts -> m (f Status)
    -- creates an empty Cuckoo filter
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CF.RESERVE", key, capacity, *_cfReserveOptsToArgs(opts)])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfreserveOpts)  #215 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def cfreserve(key: ByteString, capacity: int) -> Returning[Status]:  #227 (line in Coconut source)
    """
    cfreserve :: RedisCtx m f => ByteString -> Integer -> m (f Status)
    -- creates an empty Cuckoo filter
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(cfreserveOpts)(key, capacity, defaultCFReserveOpts)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfreserve)  #227 (line in Coconut source)


__all__ = [  #235 (line in Coconut source)
    "CFInfo",  #236 (line in Coconut source)
    "CFReserveOpts",  #237 (line in Coconut source)
    "defaultCFReserveOpts",  #238 (line in Coconut source)
    "CFInsertOpts",  #239 (line in Coconut source)
    "defaultCFInsertOpts",  #240 (line in Coconut source)
    "CFInsertResult",  #241 (line in Coconut source)
    "CFInsertAdded",  #242 (line in Coconut source)
    "CFInsertAlreadyExists",  #243 (line in Coconut source)
    "CFInsertFilterFull",  #244 (line in Coconut source)
    "cfadd",  #245 (line in Coconut source)
    "cfaddnx",  #246 (line in Coconut source)
    "cfcount",  #247 (line in Coconut source)
    "cfdel",  #248 (line in Coconut source)
    "cfexists",  #249 (line in Coconut source)
    "cfinfo",  #250 (line in Coconut source)
    "cfinsertOpts",  #251 (line in Coconut source)
    "cfinsert",  #252 (line in Coconut source)
    "cfinsertnxOpts",  #253 (line in Coconut source)
    "cfinsertnx",  #254 (line in Coconut source)
    "cfmexists",  #255 (line in Coconut source)
    "cfreserveOpts",  #256 (line in Coconut source)
    "cfreserve"]  #257 (line in Coconut source)
