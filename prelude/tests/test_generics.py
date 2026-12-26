#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffb223fb

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_generics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Data and Data.Generics."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import Nothing  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude.Data.Data import Infix  #6 (line in Coconut source)
from prelude.Data.Data import Prefix  #6 (line in Coconut source)
from prelude.Data.Data import constrFields  #6 (line in Coconut source)
from prelude.Data.Data import constrFixity  #6 (line in Coconut source)
from prelude.Data.Data import constrIndex  #6 (line in Coconut source)
from prelude.Data.Data import dataTypeConstrs  #6 (line in Coconut source)
from prelude.Data.Data import dataTypeOf  #6 (line in Coconut source)
from prelude.Data.Data import fromConstr  #6 (line in Coconut source)
from prelude.Data.Data import fromConstrB  #6 (line in Coconut source)
from prelude.Data.Data import glength  #6 (line in Coconut source)
from prelude.Data.Data import gmapM  #6 (line in Coconut source)
from prelude.Data.Data import gmapQ  #6 (line in Coconut source)
from prelude.Data.Data import gmapQi  #6 (line in Coconut source)
from prelude.Data.Data import gmapQr  #6 (line in Coconut source)
from prelude.Data.Data import gmapT  #6 (line in Coconut source)
from prelude.Data.Data import indexConstr  #6 (line in Coconut source)
from prelude.Data.Data import isAlgType  #6 (line in Coconut source)
from prelude.Data.Data import readConstr  #6 (line in Coconut source)
from prelude.Data.Data import toConstr  #6 (line in Coconut source)
from prelude.Data.Generics import everything  #27 (line in Coconut source)
from prelude.Data.Generics import everythingBut  #27 (line in Coconut source)
from prelude.Data.Generics import everywhere  #27 (line in Coconut source)
from prelude.Data.Generics import everywhere_  #27 (line in Coconut source)
from prelude.Data.Generics import everywhereBut  #27 (line in Coconut source)
from prelude.Data.Generics import everywhereM  #27 (line in Coconut source)
from prelude.Data.Generics import extQ  #27 (line in Coconut source)
from prelude.Data.Generics import extT  #27 (line in Coconut source)
from prelude.Data.Generics import gcount  #27 (line in Coconut source)
from prelude.Data.Generics import gdepth  #27 (line in Coconut source)
from prelude.Data.Generics import geq  #27 (line in Coconut source)
from prelude.Data.Generics import gshow  #27 (line in Coconut source)
from prelude.Data.Generics import gsize  #27 (line in Coconut source)
from prelude.Data.Generics import listify  #27 (line in Coconut source)
from prelude.Data.Generics import mkM  #27 (line in Coconut source)
from prelude.Data.Generics import mkQ  #27 (line in Coconut source)
from prelude.Data.Generics import mkT  #27 (line in Coconut source)
from prelude.Data.Generics import something  #27 (line in Coconut source)
from prelude.Data.Generics import somewhere  #27 (line in Coconut source)
from prelude.Data.Generics import synthesize  #27 (line in Coconut source)
from prelude.Data.Tree import Node  #49 (line in Coconut source)


# The company from the "Scrap your boilerplate" paper:
class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("address", 'str')])):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('name', 'address')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        name: str  #53 (line in Coconut source)
        address: str  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, address,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'address'))  #53 (line in Coconut source)
class Salary(_coconut.NamedTuple("Salary", [("amount", 'float')])):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('amount',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        amount: float  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #54 (line in Coconut source)
class Employee(_coconut.NamedTuple("Employee", [("person", 'Person'), ("salary", 'Salary')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('person', 'salary')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        person: Person  #55 (line in Coconut source)
        salary: Salary  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (person, salary,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('person', 'salary'))  #55 (line in Coconut source)


class _coconut_union_SubUnit(_coconut.union_base):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PersonUnit], _coconut.typing.Type[DeptUnit]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SubUnit]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('PersonUnit', 'DeptUnit')  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SubUnit = _coconut.class_named(_coconut_py_str('SubUnit'))(_coconut_union_SubUnit)  #58 (line in Coconut source)
class PersonUnit(_coconut_union_SubUnit, _coconut.NamedTuple("PersonUnit", [("employee", 'Employee')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('employee',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        employee: Employee  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (employee,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('employee',))  #59 (line in Coconut source)
class DeptUnit(_coconut_union_SubUnit, _coconut.NamedTuple("DeptUnit", [("dept", 'Dept')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('dept',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        dept: Dept  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dept,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dept',))  #60 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    SubUnit = PersonUnit | DeptUnit  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_SubUnit.__union_variants__ = (PersonUnit, DeptUnit)  #58 (line in Coconut source)
    _coconut_union_SubUnit.__union__ = _coconut_union_SubUnit  #58 (line in Coconut source)
    SubUnit = _coconut_union_SubUnit  #58 (line in Coconut source)

class Dept(_coconut.NamedTuple("Dept", [("name", 'str'), ("manager", 'Employee'), ("units", 'T.List[SubUnit]')])):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('name', 'manager', 'units')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        name: str  #63 (line in Coconut source)
        manager: Employee  #63 (line in Coconut source)
        units: T.List[SubUnit]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, manager, units,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'manager', 'units'))  #63 (line in Coconut source)
class Company(_coconut.NamedTuple("Company", [("depts", 'T.List[Dept]')])):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('depts',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        depts: T.List[Dept]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depts,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depts',))  #64 (line in Coconut source)


ralf = Employee(Person("Ralf", "Amsterdam"), Salary(8000.0))  #67 (line in Coconut source)
joost = Employee(Person("Joost", "Amsterdam"), Salary(1000.0))  #68 (line in Coconut source)
marlow = Employee(Person("Marlow", "Cambridge"), Salary(2000.0))  #69 (line in Coconut source)
blair = Employee(Person("Blair", "London"), Salary(100000.0))  #70 (line in Coconut source)
company = Company([  #71 (line in Coconut source)
        Dept("Research", ralf, [PersonUnit(joost), PersonUnit(marlow)]),  #73 (line in Coconut source)
        Dept("Strategy", blair, [])])  #74 (line in Coconut source)


def double_salary(s: Salary) -> Salary:  #79 (line in Coconut source)
    return Salary(s.amount * 2)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double_salary)  #79 (line in Coconut source)


def salary_amount(s: Salary) -> float:  #82 (line in Coconut source)
    return s.amount  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(salary_amount)  #82 (line in Coconut source)


def bill(s: Salary) -> float:  #85 (line in Coconut source)
    return s.amount  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bill)  #85 (line in Coconut source)


def test_company() -> None:  #88 (line in Coconut source)
    doubled = everywhere(mkT(double_salary), company)  #89 (line in Coconut source)
    assert everything((_coconut.operator.add), mkQ(0.0, bill), company) == 111000  #90 (line in Coconut source)
    assert everything((_coconut.operator.add), mkQ(0.0, bill), doubled) == 222000  #91 (line in Coconut source)
    assert doubled.depts[0].units[1].employee == Employee(  #92 (line in Coconut source)
        Person("Marlow", "Cambridge"), Salary(4000.0))  #93 (line in Coconut source)
    # what didn't change is shared, and types are kept
    assert doubled.depts[0].manager.person is ralf.person, TYPE_CHECKING or _coconut_assert_msg('doubled.depts[0].manager.person is ralf.person', 'doubled.depts[0].manager.person', doubled.depts[0].manager.person, 'ralf.person', ralf.person)  #96 (line in Coconut source)
    assert everywhere(mkT(ident), company) is company  #97 (line in Coconut source)
    # raising everyone's salary except the strategists'
    def _coconut_lambda_0(d: Dept):  #99 (line in Coconut source)
        return d.name == "Strategy"  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Dept": lambda: Dept})  #99 (line in Coconut source)



    in_strategy = mkQ(False, _coconut_lambda_0)  #99 (line in Coconut source)
    some = everywhereBut(in_strategy, mkT(double_salary), company)  #100 (line in Coconut source)
    assert everything((_coconut.operator.add), mkQ(0.0, bill), some) == 122000  #101 (line in Coconut source)
    def _coconut_lambda_1(p: Person) -> bool:  #102 (line in Coconut source)
        return p.address == "Amsterdam"  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Person": lambda: Person, "bool": lambda: bool})  #102 (line in Coconut source)



    names = listify((_coconut_lambda_1), company)  #102 (line in Coconut source)
    assert [p.name for p in names] == ["Ralf", "Joost"]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_company)  #88 (line in Coconut source)


def test_constructors() -> None:  #106 (line in Coconut source)
    assert show(toConstr(Just(1))) == "Just"  #107 (line in Coconut source)
    assert toConstr(Just(1)) == toConstr(Just("a")) != toConstr(nothing)  #108 (line in Coconut source)
    assert constrFields(toConstr(ralf)) == ["person", "salary"]  #109 (line in Coconut source)
    maybe = dataTypeOf(Just(1))  #110 (line in Coconut source)
    assert maybe.dataTypeName == "Maybe" and maybe == dataTypeOf(nothing)  #111 (line in Coconut source)
    assert sorted(map(show, dataTypeConstrs(maybe))) == ["Just", "Nothing"]  #112 (line in Coconut source)
    assert [constrIndex(indexConstr(maybe, n)) for n in (1, 2)] == [1, 2]  #113 (line in Coconut source)
    assert (fromConstr)(readConstr(maybe, "Nothing").x) == nothing  # type: ignore  #114 (line in Coconut source)
    assert readConstr(maybe, "Other") == nothing  #115 (line in Coconut source)
    assert fromConstrB(lambda: 3, toConstr(Just(1))) == Just(3)  #116 (line in Coconut source)
    assert [fromConstr(toConstr(x)) for x in (True, 5, "hi", None, [])] == [  #117 (line in Coconut source)
        True, 5, "hi", None, []]  #118 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        constrFixity(toConstr([1,])) == Infix() and constrFixity(toConstr([])) == Prefix())  #121 (line in Coconut source)
    assert show(toConstr((1, 2, 3))) == "(,,)"  #123 (line in Coconut source)
    assert isAlgType(maybe) and not isAlgType(dataTypeOf(5))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constructors)  #106 (line in Coconut source)


def test_children() -> None:  #127 (line in Coconut source)
    assert gmapQ(show, Just([1, 2])) == ["[1,2]",]  #128 (line in Coconut source)
    assert gmapQ(ident, (1, "a")) == [1, "a"]  #129 (line in Coconut source)
    assert gmapT(lambda x: x + 1, [1, 2]) == [2, 3]  #130 (line in Coconut source)
    assert gmapT(lambda x: x + 1, frozendict({"a": 1})) == frozendict({"a": 2})  #131 (line in Coconut source)
    assert gmapT(lambda x: x + 1, 5) == 5 and gmapQ(ident, "abc") == []  #132 (line in Coconut source)
    assert gmapQi(1, show, (1, 2)) == "2"  #133 (line in Coconut source)
    assert gmapQr(lambda x, acc: [x,] + acc, [], show, (1, 2)) == ["1", "2"]  #134 (line in Coconut source)
    assert glength(ralf) == 2  #135 (line in Coconut source)
    assert gmapM(lambda x: Just(x + 1), (1, 2)) == Just((2, 3))  #136 (line in Coconut source)
    assert gmapM(lambda _: nothing, (1, 2)) == nothing  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_children)  #127 (line in Coconut source)


def test_transformations() -> None:  #140 (line in Coconut source)
    def _coconut_lambda_2(n: int) -> int:  #141 (line in Coconut source)
        return n + 1  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #141 (line in Coconut source)



    inc = mkT(_coconut_lambda_2)  #141 (line in Coconut source)
    assert everywhere(inc, [Just(1), nothing, (2, "a", 3.0)]) == [  #142 (line in Coconut source)
        Just(2), nothing, (3, "a", 3.0)]  #143 (line in Coconut source)
    # Bools aren't Ints
    assert everywhere(inc, (True, 1)) == (True, 2)  #146 (line in Coconut source)
    # bottom up, a function sees what's already been transformed; top down, it's applied inside its result
    def _coconut_lambda_3(m: Maybe):  #149 (line in Coconut source)
        return m.x if (isinstance)(m, Just) and (isinstance)(m.x, (  #149 (line in Coconut source)
                Just, Nothing)) else m  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #148 (line in Coconut source)
        lambda: {"Maybe": lambda: Maybe})  #149 (line in Coconut source)



    unwrap = mkT(_coconut_lambda_3)  #148 (line in Coconut source)
    assert everywhere(unwrap, Just(Just(Just(1)))) == Just(1)  #153 (line in Coconut source)
    def _coconut_lambda_4(xs: list):  #154 (line in Coconut source)
        return xs[:1]  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"list": lambda: list})  #154 (line in Coconut source)



    assert everywhere_(mkT(_coconut_lambda_4), [[1, 2], [3,]]) == [[1,],]  #154 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _coconut_lambda_5(s: str):  #155 (line in Coconut source)
        return _coconut_tail_call_of(s.upper)()  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"str": lambda: str})  #155 (line in Coconut source)



    both = extT(inc, _coconut_lambda_5)  #155 (line in Coconut source)
    assert everywhere(both, {"k": (1, "a")}) == {"k": (2, "A")}  #156 (line in Coconut source)
    seen: T.List[int] = []  #157 (line in Coconut source)
    @_coconut_tco  # NOQA (recording the order of effects)  #158 (line in Coconut source)
    def _coconut_lambda_6(n: int):  # NOQA (recording the order of effects)  #158 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (n * 10 if (__coconut_none_coalesce_0__ := seen.append(n)) is None else __coconut_none_coalesce_0__))  # NOQA (recording the order of effects)  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"int": lambda: int})  # NOQA (recording the order of effects)  #158 (line in Coconut source)



    visit = _coconut_lambda_6  # NOQA (recording the order of effects)  #158 (line in Coconut source)
    assert unIO(everywhereM(mkM(visit), (1, [2, 3]))) == (10, [20, 30])  #159 (line in Coconut source)
    assert seen == [1, 2, 3]  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _coconut_lambda_7(n: int):  #161 (line in Coconut source)
        if n % 2 == 0:  #161 (line in Coconut source)
            return _coconut_tail_call_of(Just)(n // 2)  #161 (line in Coconut source)
        return nothing  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"int": lambda: int})  #161 (line in Coconut source)



    halve = _coconut_lambda_7  #161 (line in Coconut source)
    assert somewhere(mkQ(nothing, halve), [1, 2, (4, 5)]) == Just([1, 1, (2, 5)])  #162 (line in Coconut source)
    assert somewhere(mkQ(nothing, halve), [1, 3]) == nothing  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformations)  #140 (line in Coconut source)


def test_queries() -> None:  #166 (line in Coconut source)
    tree = Node(1, [Node(2, []), Node(3, [Node(4, []),])])  #167 (line in Coconut source)
    def _coconut_lambda_8(n: int) -> bool:  #168 (line in Coconut source)
        return n > 1  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #168 (line in Coconut source)



    assert listify((_coconut_lambda_8), tree) == [2, 3, 4]  #168 (line in Coconut source)
    assert gsize(tree) == 12 and gsize("abc") == 1  #169 (line in Coconut source)
    assert gdepth([[1,], 2]) == 3  #170 (line in Coconut source)
    def _coconut_lambda_9(n: int) -> bool:  #171 (line in Coconut source)
        return n % 2 == 0  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #171 (line in Coconut source)



    assert gcount(mkQ(False, _coconut_lambda_9), tree) == 2  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _coconut_lambda_10(n: int):  #172 (line in Coconut source)
        if n % 2 == 0:  #172 (line in Coconut source)
            return _coconut_tail_call_of(Just)(n)  #172 (line in Coconut source)
        return nothing  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"int": lambda: int})  #172 (line in Coconut source)



    first_even = mkQ(nothing, _coconut_lambda_10)  #172 (line in Coconut source)
    assert something(first_even, tree) == Just(2)  #173 (line in Coconut source)
    assert something(first_even, [1, 3]) == nothing  #174 (line in Coconut source)
    # stopping at tuples
    def _coconut_lambda_11(n: int):  #176 (line in Coconut source)
        return (n, False)  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"int": lambda: int})  #176 (line in Coconut source)



    def _coconut_lambda_12(_: tuple):  #177 (line in Coconut source)
        return (0, True)  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None,  #176 (line in Coconut source)
        lambda: {"tuple": lambda: tuple})  #177 (line in Coconut source)



    outside = (extQ)(extQ(lambda x: (0, False), _coconut_lambda_11), (_coconut_lambda_12))  #176 (line in Coconut source)
    assert everythingBut((_coconut.operator.add), outside, [1, (2, 3), [4,]]) == 5  #179 (line in Coconut source)
    size = _coconut_lambda_partial(synthesize, 0, (_coconut.operator.add), lambda _, below: below + 1)  #180 (line in Coconut source)
    assert size([1, [2,]]) == 4  #181 (line in Coconut source)
    assert gshow(Just((1, nothing))) == "(Just ((,) (1) (Nothing)))"  #182 (line in Coconut source)
    assert (  #183 (line in Coconut source)
        geq(Left([1,]), Left([1,])) and not geq(Left(1), Right(1)) and not geq([1,], [1, 2]))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries)  #166 (line in Coconut source)
