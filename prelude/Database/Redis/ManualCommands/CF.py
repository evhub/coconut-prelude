#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67a4fe84

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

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


class CFInfo(_coconut.typing.NamedTuple("CFInfo", [("cfInfoSize", 'int'), ("cfInfoBuckets", 'int'), ("cfInfoFilters", 'int'), ("cfInfoItemsInserted", 'int'), ("cfInfoItemsDeleted", 'int'), ("cfInfoBucketSize", 'int'), ("cfInfoExpansion", 'int'), ("cfInfoMaxIterations", 'int')])):  #15 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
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

    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, CFInfo]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #29 (line in Coconut source)
            CFInfo, [  #30 (line in Coconut source)
                "Size",  #32 (line in Coconut source)
                "Number of buckets",  #33 (line in Coconut source)
                "Number of filters",  #34 (line in Coconut source)
                "Number of items inserted",  #35 (line in Coconut source)
                "Number of items deleted",  #36 (line in Coconut source)
                "Bucket size",  #37 (line in Coconut source)
                "Expansion rate",  #38 (line in Coconut source)
                "Max iterations"],  #39 (line in Coconut source)
            r)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfInfoSize', 'cfInfoBuckets', 'cfInfoFilters', 'cfInfoItemsInserted', 'cfInfoItemsDeleted', 'cfInfoBucketSize', 'cfInfoExpansion', 'cfInfoMaxIterations'))  #29 (line in Coconut source)

class CFReserveOpts(_coconut.typing.NamedTuple("CFReserveOpts", [("cfReserveBucketSize", 'Maybe[int]'), ("cfReserveMaxIterations", 'Maybe[int]'), ("cfReserveExpansion", 'Maybe[int]')])):  #45 (line in Coconut source)
    """
    data CFReserveOpts = CFReserveOpts {..}
    """  #52 (line in Coconut source)


#: defaultCFReserveOpts :: CFReserveOpts
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('cfReserveBucketSize', 'cfReserveMaxIterations', 'cfReserveExpansion')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        cfReserveBucketSize: Maybe[int]  #45 (line in Coconut source)
        cfReserveMaxIterations: Maybe[int]  #45 (line in Coconut source)
        cfReserveExpansion: Maybe[int]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cfReserveBucketSize, cfReserveMaxIterations, cfReserveExpansion,) = _coconut.data_field_getters(3)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        cfReserveBucketSize: Maybe[int]=nothing,  #46 (line in Coconut source)
        cfReserveMaxIterations: Maybe[int]=nothing,  #47 (line in Coconut source)
        cfReserveExpansion: Maybe[int]=nothing):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cfReserveBucketSize, cfReserveMaxIterations, cfReserveExpansion))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #45 (line in Coconut source)
        _field_defaults = {"cfReserveBucketSize": __new__.__defaults__[0], "cfReserveMaxIterations": __new__.__defaults__[1], "cfReserveExpansion": __new__.__defaults__[2]}  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfReserveBucketSize', 'cfReserveMaxIterations', 'cfReserveExpansion'))  #45 (line in Coconut source)

defaultCFReserveOpts: CFReserveOpts = CFReserveOpts()  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


class CFInsertOpts(_coconut.typing.NamedTuple("CFInsertOpts", [("cfInsertCapacity", 'Maybe[int]'), ("cfInsertNoCreate", 'bool')])):  #59 (line in Coconut source)
    """
    data CFInsertOpts = CFInsertOpts {..}
    """  #65 (line in Coconut source)


#: defaultCFInsertOpts :: CFInsertOpts
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('cfInsertCapacity', 'cfInsertNoCreate')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        cfInsertCapacity: Maybe[int]  #59 (line in Coconut source)
        cfInsertNoCreate: bool  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cfInsertCapacity, cfInsertNoCreate,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls,  #59 (line in Coconut source)
        cfInsertCapacity: Maybe[int]=nothing,  #60 (line in Coconut source)
        cfInsertNoCreate: bool=False):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cfInsertCapacity, cfInsertNoCreate))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #59 (line in Coconut source)
        _field_defaults = {"cfInsertCapacity": __new__.__defaults__[0], "cfInsertNoCreate": __new__.__defaults__[1]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cfInsertCapacity', 'cfInsertNoCreate'))  #59 (line in Coconut source)

defaultCFInsertOpts: CFInsertOpts = CFInsertOpts()  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


class _coconut_union_CFInsertResult(_coconut.union_base):  #72 (line in Coconut source)
    """
    data CFInsertResult = CFInsertAdded | CFInsertAlreadyExists |
        CFInsertFilterFull
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CFInsertAdded], _coconut.typing.Type[CFInsertAlreadyExists], _coconut.typing.Type[CFInsertFilterFull]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CFInsertResult]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('CFInsertAdded', 'CFInsertAlreadyExists', 'CFInsertFilterFull')  #72 (line in Coconut source)

    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, CFInsertResult]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(  #83 (line in Coconut source)
            _INSERTION, r)  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CFInsertResult'))(_coconut_union_CFInsertResult)  #72 (line in Coconut source)
class CFInsertAdded(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertAdded", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class CFInsertAlreadyExists(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertAlreadyExists", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class CFInsertFilterFull(_coconut_union_CFInsertResult, _coconut.collections.namedtuple("CFInsertFilterFull", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    CFInsertResult = CFInsertAdded | CFInsertAlreadyExists | CFInsertFilterFull  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_CFInsertResult.__union_variants__ = (CFInsertAdded, CFInsertAlreadyExists, CFInsertFilterFull)  #72 (line in Coconut source)
    _coconut_union_CFInsertResult.__union__ = _coconut_union_CFInsertResult  #72 (line in Coconut source)
    CFInsertResult = _coconut_union_CFInsertResult  #72 (line in Coconut source)

_INSERTION: dict[_coconut.typing.Union[int, bytes], CFInsertResult] = {  #88 (line in Coconut source)
    1: CFInsertAdded(),  #89 (line in Coconut source)
    0: CFInsertAlreadyExists(),  #90 (line in Coconut source)
    -1: CFInsertFilterFull()}  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def _cfReserveOptsToArgs(opts: CFReserveOpts) -> T.List[T.Any]:  #95 (line in Coconut source)
    return [  #96 (line in Coconut source)
        *option(opts.cfReserveBucketSize, "BUCKETSIZE"),  #97 (line in Coconut source)
        *option(opts.cfReserveMaxIterations, "MAXITERATIONS"),  #98 (line in Coconut source)
        *option(opts.cfReserveExpansion, "EXPANSION")]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cfReserveOptsToArgs)  #95 (line in Coconut source)


def _cfInsertOptsToArgs(opts: CFInsertOpts) -> T.List[T.Any]:  #103 (line in Coconut source)
    return [  #104 (line in Coconut source)
        *option(opts.cfInsertCapacity, "CAPACITY"),  #105 (line in Coconut source)
        *flag(opts.cfInsertNoCreate, "NOCREATE")]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cfInsertOptsToArgs)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def cfadd(key: ByteString, item: ByteString) -> Returning[bool]:  #110 (line in Coconut source)
    """
    cfadd :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- adds an item to a Cuckoo filter
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.ADD", key, item])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfadd)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def cfaddnx(key: ByteString, item: ByteString) -> Returning[bool]:  #118 (line in Coconut source)
    """
    cfaddnx :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- adds an item to a Cuckoo filter only if it did not already exist
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.ADDNX", key, item])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfaddnx)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def cfcount(key: ByteString, item: ByteString) -> Returning[int]:  #126 (line in Coconut source)
    """
    cfcount :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- returns the number of times an item might appear in a Cuckoo filter
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["CF.COUNT", key, item])  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfcount)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def cfdel(key: ByteString, item: ByteString) -> Returning[bool]:  #134 (line in Coconut source)
    """
    cfdel :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- deletes an item from a Cuckoo filter
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.DEL", key, item])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfdel)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def cfexists(key: ByteString, item: ByteString) -> Returning[bool]:  #142 (line in Coconut source)
    """
    cfexists :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- checks whether an item may exist in a Cuckoo filter
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CF.EXISTS", key, item])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfexists)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def cfinfo(key: ByteString) -> Returning[CFInfo]:  #150 (line in Coconut source)
    """
    cfinfo :: RedisCtx m f => ByteString -> m (f CFInfo)
    -- returns information about a Cuckoo filter
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(CFInfo, ["CF.INFO", key])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinfo)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def cfinsertOpts(  #158 (line in Coconut source)
    key: ByteString,  #159 (line in Coconut source)
    items: _coconut.typing.Sequence[ByteString],  #160 (line in Coconut source)
    opts: CFInsertOpts  #161 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #162 (line in Coconut source)
    """
    cfinsertOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> CFInsertOpts -> m (f
        [CFInsertResult])
    -- adds one or more items to a Cuckoo filter, creating it when needed
    """  #167 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CFInsertResult]  #168 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[CFInsertResult]', _coconut_type_expr_0],  #168 (line in Coconut source)
        ["CF.INSERT", key, *_cfInsertOptsToArgs(opts), "ITEMS", *items])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertOpts)  #158 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def cfinsert(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #174 (line in Coconut source)
    """
    cfinsert :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [CFInsertResult])
    -- adds one or more items to a Cuckoo filter, creating it when needed
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(cfinsertOpts)(key, items, defaultCFInsertOpts)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsert)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def cfinsertnxOpts(  #182 (line in Coconut source)
    key: ByteString,  #183 (line in Coconut source)
    items: _coconut.typing.Sequence[ByteString],  #184 (line in Coconut source)
    opts: CFInsertOpts  #185 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #186 (line in Coconut source)
    """
    cfinsertnxOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> CFInsertOpts -> m (f
        [CFInsertResult])
    -- adds one or more items to a Cuckoo filter only if they did not already exist
    """  #191 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CFInsertResult]  #192 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[CFInsertResult]', _coconut_type_expr_1],  #192 (line in Coconut source)
        ["CF.INSERTNX", key, *_cfInsertOptsToArgs(opts), "ITEMS", *items])  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertnxOpts)  #182 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def cfinsertnx(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[CFInsertResult]]:  #198 (line in Coconut source)
    """
    cfinsertnx :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [CFInsertResult])
    -- adds one or more items to a Cuckoo filter only if they did not already exist
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(cfinsertnxOpts)(key, items, defaultCFInsertOpts)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinsertnx)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def cfmexists(key: ByteString, items: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #206 (line in Coconut source)
    """
    cfmexists :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- checks whether one or more items may exist in a Cuckoo filter
    """  #210 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #211 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_2], ["CF.MEXISTS", key, *items])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfmexists)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def cfreserveOpts(  #214 (line in Coconut source)
    key: ByteString,  #215 (line in Coconut source)
    capacity: int,  #216 (line in Coconut source)
    opts: CFReserveOpts  #217 (line in Coconut source)
    ) -> Returning[Status]:  #218 (line in Coconut source)
    """
    cfreserveOpts :: RedisCtx m f => ByteString -> Integer -> CFReserveOpts -> m (f Status)
    -- creates an empty Cuckoo filter
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CF.RESERVE", key, capacity, *_cfReserveOptsToArgs(opts)])  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfreserveOpts)  #214 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def cfreserve(key: ByteString, capacity: int) -> Returning[Status]:  #226 (line in Coconut source)
    """
    cfreserve :: RedisCtx m f => ByteString -> Integer -> m (f Status)
    -- creates an empty Cuckoo filter
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(cfreserveOpts)(key, capacity, defaultCFReserveOpts)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfreserve)  #226 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "CFInfo",  #235 (line in Coconut source)
    "CFReserveOpts",  #236 (line in Coconut source)
    "defaultCFReserveOpts",  #237 (line in Coconut source)
    "CFInsertOpts",  #238 (line in Coconut source)
    "defaultCFInsertOpts",  #239 (line in Coconut source)
    "CFInsertResult",  #240 (line in Coconut source)
    "CFInsertAdded",  #241 (line in Coconut source)
    "CFInsertAlreadyExists",  #242 (line in Coconut source)
    "CFInsertFilterFull",  #243 (line in Coconut source)
    "cfadd",  #244 (line in Coconut source)
    "cfaddnx",  #245 (line in Coconut source)
    "cfcount",  #246 (line in Coconut source)
    "cfdel",  #247 (line in Coconut source)
    "cfexists",  #248 (line in Coconut source)
    "cfinfo",  #249 (line in Coconut source)
    "cfinsertOpts",  #250 (line in Coconut source)
    "cfinsert",  #251 (line in Coconut source)
    "cfinsertnxOpts",  #252 (line in Coconut source)
    "cfinsertnx",  #253 (line in Coconut source)
    "cfmexists",  #254 (line in Coconut source)
    "cfreserveOpts",  #255 (line in Coconut source)
    "cfreserve"]  #256 (line in Coconut source)
