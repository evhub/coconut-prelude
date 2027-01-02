#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3aca80f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_esqueleto_postgresql.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Esqueleto.PostgreSQL, with those of esqueleto."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Time import UTCTime  #10 (line in Coconut source)
from prelude.Database.Esqueleto import Entity  #11 (line in Coconut source)
from prelude.Database.Esqueleto import Key  #11 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #11 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #11 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #11 (line in Coconut source)
from prelude.Database.Esqueleto import coalesce  #11 (line in Coconut source)
from prelude.Database.Esqueleto import count  #11 (line in Coconut source)
from prelude.Database.Esqueleto import countRows  #11 (line in Coconut source)
from prelude.Database.Esqueleto import crossJoinLateral  #11 (line in Coconut source)
from prelude.Database.Esqueleto import desc  #11 (line in Coconut source)
from prelude.Database.Esqueleto import entity  #11 (line in Coconut source)
from prelude.Database.Esqueleto import entityFields  #11 (line in Coconut source)
from prelude.Database.Esqueleto import forUpdate  #11 (line in Coconut source)
from prelude.Database.Esqueleto import forUpdateSkipLocked  #11 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import groupBy  #11 (line in Coconut source)
from prelude.Database.Esqueleto import innerJoin  #11 (line in Coconut source)
from prelude.Database.Esqueleto import innerJoinLateral  #11 (line in Coconut source)
from prelude.Database.Esqueleto import insertMany_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import insert_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import just  #11 (line in Coconut source)
from prelude.Database.Esqueleto import leftJoinLateral  #11 (line in Coconut source)
from prelude.Database.Esqueleto import limit  #11 (line in Coconut source)
from prelude.Database.Esqueleto import locking  #11 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #11 (line in Coconut source)
from prelude.Database.Esqueleto import on  #11 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #11 (line in Coconut source)
from prelude.Database.Esqueleto import renderQuerySelect  #11 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #11 (line in Coconut source)
from prelude.Database.Esqueleto import select  #11 (line in Coconut source)
from prelude.Database.Esqueleto import sum_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import table  #11 (line in Coconut source)
from prelude.Database.Esqueleto import union_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import unsafeSqlFunction  #11 (line in Coconut source)
from prelude.Database.Esqueleto import val  #11 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import with_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3e_U3d_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import AggModeAll  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import AggModeDistinct  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import arrayAgg  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import arrayAggDistinct  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import arrayAggWith  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import arrayRemove  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import arrayRemoveNull  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import ascNullsFirst  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import ascNullsLast  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import chr  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import descNullsFirst  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import descNullsLast  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import distinctOn  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import distinctOnOrderBy  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import filterWhere  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forKeyShareOf  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forNoKeyUpdateOf  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forShare  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forShareOf  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forUpdateOf  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import insertSelectWithConflict  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import insertSelectWithConflictCount  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import maybeArray  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import noWait  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import now_  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import random_  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import skipLocked  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import stringAgg  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import stringAggWith  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import upsert  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import upsertBy  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import upsertMaybe  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import values  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import wait  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import withMaterialized  #57 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import withNotMaterialized  #57 (line in Coconut source)
from prelude.Database.Persist import unique  #95 (line in Coconut source)
from prelude.tests.databases import on_new_postgres  # NOQA (a fixture)  #96 (line in Coconut source)
from prelude.tests.helpers import raised  #97 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'Maybe[int]'), ("weight", 'Maybe[int]'), ("favNum", 'int')])):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('name', 'age', 'weight', 'favNum')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        name: str  #100 (line in Coconut source)
        age: Maybe[int]  #100 (line in Coconut source)
        weight: Maybe[int]  #100 (line in Coconut source)
        favNum: int  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, weight, favNum,) = _coconut.data_field_getters(4)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'weight', 'favNum'))  #100 (line in Coconut source)


class BlogPost(_coconut.NamedTuple("BlogPost", [("title", 'str'), ("authorId", 'Key[Person]')])):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('title', 'authorId')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        title: str  #103 (line in Coconut source)
        authorId: Key[Person]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, authorId,) = _coconut.data_field_getters(2)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'authorId'))  #103 (line in Coconut source)


@entity(unique=[("value",),])  #106 (line in Coconut source)
class OneUnique(_coconut.NamedTuple("OneUnique", [("name", 'str'), ("value", 'int')])):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('name', 'value')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        name: str  #107 (line in Coconut source)
        value: int  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #107 (line in Coconut source)


U = entityFields(OneUnique)  #110 (line in Coconut source)
p1 = Person("John", Just(36), nothing, 1)  #111 (line in Coconut source)
p2 = Person("Rachel", nothing, Just(37), 2)  #112 (line in Coconut source)
p3 = Person("Mike", Just(17), nothing, 3)  #113 (line in Coconut source)
p4 = Person("Livia", Just(17), Just(18), 4)  #114 (line in Coconut source)
p5 = Person("Mitch", nothing, nothing, 5)  #115 (line in Coconut source)
people = [p1, p2, p3, p4, p5]  #116 (line in Coconut source)
keys = [Key(Person, n) for n in range(1, 6)]  #117 (line in Coconut source)
entities = [Entity(key, person) for key, person in zip(keys, people)]  #118 (line in Coconut source)
posts = [  #119 (line in Coconut source)
    BlogPost("A", keys[0]), BlogPost("B", keys[0]), BlogPost("C", keys[3])]  #120 (line in Coconut source)


@pytest.fixture  #124 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
def run(on_new_postgres: T.Any) -> T.Any:  #125 (line in Coconut source)
    """What runs an action on a new database, with some people and posts."""  #126 (line in Coconut source)
    ready = (  #127 (line in Coconut source)
        (seqM)(  #130 (line in Coconut source)
        (seqM)(  #129 (line in Coconut source)
        runMigrationSilent(migrateModels([Person, BlogPost, OneUnique])),  #128 (line in Coconut source)
        insertMany_(people)),  #129 (line in Coconut source)
        insertMany_(posts)))  #130 (line in Coconut source)
    return lambda action: on_new_postgres((seqM)(ready, action))  #132 (line in Coconut source)



def of_all(run: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #135 (line in Coconut source)
    """The one result of a query of everyone."""  #136 (line in Coconut source)
    results = run(select(from_(Person).__fmap__(func)))  #137 (line in Coconut source)
    assert len(results) == 1  #138 (line in Coconut source)
    return results[0]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_all)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def sql_of(  #142 (line in Coconut source)
    run: T.Any,  #143 (line in Coconut source)
    query: SqlQuery[T.Any]  #144 (line in Coconut source)
    ) -> str:  #145 (line in Coconut source)
    return _coconut_tail_call_of(run(renderQuerySelect(query))[0].replace)(  #145 (line in Coconut source)
        '"', "")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql_of)  #142 (line in Coconut source)


names = [person.name for person in people]  #150 (line in Coconut source)
all_words = lambda text: sorted(text.x.split(" "))  #151 (line in Coconut source)


# Functions and aggregates:


def test_functions(run: T.Any) -> None:  #157 (line in Coconut source)
    @do  #158 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #159 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #159 (line in Coconut source)
        return pure((chr(65), now_(), random_(), unsafeSqlFunction("now", tp=UTCTime)))  #160 (line in Coconut source)


    [(letter, now, number, again)] = run(select(query()))  #162 (line in Coconut source)
    assert letter == "A", TYPE_CHECKING or _coconut_assert_msg('letter == "A"', 'letter', letter)  #163 (line in Coconut source)
    assert (isinstance)(now, UTCTime) and now == again  #164 (line in Coconut source)
    assert 0 <= number < 1  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #157 (line in Coconut source)


def test_arrayAgg(run: T.Any) -> None:  #168 (line in Coconut source)
    assert sorted(of_all(run, lambda p: arrayAgg(p.name)).x) == sorted(names)  #169 (line in Coconut source)
    ages = of_all(run, lambda p: arrayAgg(p.age)).x  #170 (line in Coconut source)
    assert ages.count(nothing) == 2 and len(ages) == 5  #171 (line in Coconut source)
    distinct_ages = of_all(run, lambda p: arrayAggDistinct(p.age)).x  #172 (line in Coconut source)
    assert len(distinct_ages) == 3  #173 (line in Coconut source)
    in_order = lambda p: arrayAggWith(AggModeDistinct(), p.age, [asc(p.age),])  #174 (line in Coconut source)
    assert of_all(run, in_order) == Just([Just(17), Just(36), nothing])  #175 (line in Coconut source)
    by_number = lambda p: arrayAggWith(AggModeAll(), p.name, [desc(p.favNum),])  #176 (line in Coconut source)
    assert of_all(run, by_number) == Just(names[::-1])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrayAgg)  #168 (line in Coconut source)


def test_no_rows(run: T.Any) -> None:  #180 (line in Coconut source)
    @do  #181 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #182 (line in Coconut source)
    async def nobody() -> SqlQuery[T.Any]:  #182 (line in Coconut source)
        p = await from_(Person)  #183 (line in Coconut source)
        await where_((_coconut_op_U3d_U3d_U2e)(p.favNum, 0))  #184 (line in Coconut source)
        return pure(  #185 (line in Coconut source)
            (arrayAgg(p.name), maybeArray(arrayAgg(p.name)), stringAgg(p.name, " ")))  #186 (line in Coconut source)


    assert run(select(nobody())) == [(nothing, [], nothing),]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_rows)  #180 (line in Coconut source)


def test_stringAgg(run: T.Any) -> None:  #192 (line in Coconut source)
    assert all_words(of_all(run, lambda p: stringAgg(p.name, " "))) == sorted(names)  #193 (line in Coconut source)
    in_order = lambda p: stringAggWith(AggModeAll(), p.name, " ", [desc(p.name),])  #194 (line in Coconut source)
    assert of_all(run, in_order) == Just(" ".join(sorted(names, reverse=True)))  #195 (line in Coconut source)
    run2 = lambda action: run((seqM)(insert_(p3), action))  #196 (line in Coconut source)
    once = lambda p: stringAggWith(AggModeDistinct(), p.name, "", [])  #197 (line in Coconut source)
    assert len(of_all(run2, once).x) == len("".join(names))  #198 (line in Coconut source)
    assert sql_of(run, from_(Person).__fmap__(in_order)) == (  #199 (line in Coconut source)
        "SELECT string_agg(person.name, ? ORDER BY person.name DESC) FROM person")  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stringAgg)  #192 (line in Coconut source)


def test_removing_from_arrays(run: T.Any) -> None:  #204 (line in Coconut source)
    @do  #205 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #206 (line in Coconut source)
    async def ages(change: T.Any) -> SqlQuery[T.Any]:  #206 (line in Coconut source)
        p = await from_(Person)  #207 (line in Coconut source)
        await groupBy(isEven(p.favNum))  #208 (line in Coconut source)
        await orderBy([asc(isEven(p.favNum)),])  #209 (line in Coconut source)
        return pure(  #210 (line in Coconut source)
            change(maybeArray(arrayAggWith(AggModeAll(), p.age, [asc(p.favNum),]))))  #211 (line in Coconut source)


    isEven = lambda x: unsafeSqlFunction("mod", x, 2, tp=int)  #214 (line in Coconut source)
    assert run(select(ages(arrayRemoveNull))) == [[17,], [36, 17]]  #215 (line in Coconut source)
    assert run(select(ages(lambda xs: arrayRemove(xs, 17)))) == [  #216 (line in Coconut source)
        [nothing,], [Just(36), nothing]]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_removing_from_arrays)  #204 (line in Coconut source)


def test_filterWhere(run: T.Any) -> None:  #221 (line in Coconut source)
    @do  #222 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #223 (line in Coconut source)
    async def by_age(aggregate: T.Any) -> SqlQuery[T.Any]:  #223 (line in Coconut source)
        p = await from_(Person)  #224 (line in Coconut source)
        await groupBy(p.age)  #225 (line in Coconut source)
        await orderBy([asc(p.age),])  #226 (line in Coconut source)
        return pure((  #227 (line in Coconut source)
            p.age,  #228 (line in Coconut source)
            (filterWhere)(aggregate(p.favNum), ((_coconut_op_U3e_U3d_U2e)(p.favNum, 2))),  #229 (line in Coconut source)
            (filterWhere)(aggregate(p.favNum), ((_coconut_op_U3c_U2e)(p.favNum, 2)))))  #230 (line in Coconut source)


    assert run(select(by_age(count))) == [  #233 (line in Coconut source)
        (Just(17), 2, 0), (Just(36), 0, 1), (nothing, 2, 0)]  #234 (line in Coconut source)
    assert run(select(by_age(sum_))) == [  #236 (line in Coconut source)
        (Just(17), Just(7), nothing),  #237 (line in Coconut source)
        (Just(36), nothing, Just(1)),  #238 (line in Coconut source)
        (nothing, Just(7), nothing)]  #239 (line in Coconut source)


# Orders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filterWhere)  #221 (line in Coconut source)


@pytest.mark.parametrize("order, expected", [  #246 (line in Coconut source)
    (ascNullsFirst, [p2, p5, p3, p4, p1]),  #247 (line in Coconut source)
    (ascNullsLast, [p3, p4, p1, p2, p5]),  #248 (line in Coconut source)
    (descNullsFirst, [p2, p5, p1, p3, p4]),  #249 (line in Coconut source)
    (descNullsLast, [p1, p3, p4, p2, p5])])  #250 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
def test_nulls(run: T.Any, order: T.Any, expected: T.List[Person]) -> None:  #252 (line in Coconut source)
    @do  #253 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #254 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #254 (line in Coconut source)
        p = await from_(Person)  #255 (line in Coconut source)
        await orderBy([order(p.age), asc(p.favNum)])  #256 (line in Coconut source)
        return pure(p)  #257 (line in Coconut source)


    assert [row.entityVal for row in run(select(query()))] == expected  #259 (line in Coconut source)



def test_distinctOn(run: T.Any) -> None:  #262 (line in Coconut source)
    @do  #263 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #264 (line in Coconut source)
    async def first(ask: T.Any) -> SqlQuery[T.Any]:  #264 (line in Coconut source)
        p = await from_(Person)  #265 (line in Coconut source)
        await ask(p)  #266 (line in Coconut source)
        return pure(p.name)  #267 (line in Coconut source)


    both = lambda p: (seqM)(distinctOn([p.age,]), orderBy([asc(p.age), desc(p.favNum)]))  #269 (line in Coconut source)
    assert run(select(first(both))) == ["Livia", "John", "Mitch"]  #270 (line in Coconut source)
    in_one = lambda p: distinctOnOrderBy([(asc, p.age), (desc, p.favNum)])  #271 (line in Coconut source)
    assert sql_of(run, first(in_one)) == (  #272 (line in Coconut source)
        "SELECT DISTINCT ON (person.age, person.favnum) person.name FROM person"  #273 (line in Coconut source)
        + " ORDER BY person.age ASC, person.favnum DESC"  #274 (line in Coconut source)
        ).replace("favnum", "fav_num")  #275 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_distinctOn)  #262 (line in Coconut source)


def test_values(run: T.Any) -> None:  #281 (line in Coconut source)
    @do  #282 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #283 (line in Coconut source)
    async def older_than() -> SqlQuery[T.Any]:  #283 (line in Coconut source)
        @_coconut_tco  #284 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #284 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_set_name_bound = _coconut.unmatched  #284 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #284 (line in Coconut source)
                bound = _coconut.unmatched  #285 (line in Coconut source)
                p = _coconut.unmatched  #285 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((bound, _), p))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #284 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((bound, _), p))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #284 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[1]  #284 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((bound, _), p))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
            _coconut_match_set_name_bound = _coconut_match_temp_1[0]  #284 (line in Coconut source)
            if _coconut_match_kwargs:  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((bound, _), p))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
            bound = _coconut_match_set_name_bound  #284 (line in Coconut source)
            p = _coconut_match_set_name_p  #284 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #284 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((bound, _), p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3e_U3d_U2e))(p.age, just(bound))  #285 (line in Coconut source)

        source = (on)((innerJoin)(values([(10, "ten"), (20, "twenty"), (30, val("thirty"))]), table(Person)), (_coconut_lambda_0))  #284 (line in Coconut source)
        (bound, _), p = await from_(source)  #287 (line in Coconut source)
        await groupBy(bound)  #288 (line in Coconut source)
        await orderBy([asc(bound),])  #289 (line in Coconut source)
        return pure((bound, count(p.name)))  #290 (line in Coconut source)


    assert run(select(older_than())) == [(10, 3), (20, 1), (30, 1)]  #292 (line in Coconut source)
    assert run(select(from_(values([1, 2, 3])))) == [1, 2, 3]  #293 (line in Coconut source)
    rows = [  #294 (line in Coconut source)
        (1, "str1", coalesce([Just(1.0), nothing])),  #295 (line in Coconut source)
        (2, "str2", Just(2.5)),  #296 (line in Coconut source)
        (3, "str3", nothing)]  #297 (line in Coconut source)
    assert run(select(from_(values(rows)))) == [  #299 (line in Coconut source)
        (1, "str1", Just(1.0)), (2, "str2", Just(2.5)), (3, "str3", nothing)]  #300 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: values([])), ValueError)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #281 (line in Coconut source)


@pytest.mark.parametrize("define, sql", [  #305 (line in Coconut source)
    (withMaterialized, "MATERIALIZED "),  #306 (line in Coconut source)
    (withNotMaterialized, "NOT MATERIALIZED "),  #307 (line in Coconut source)
    (with_, "")])  #308 (line in Coconut source)
@_coconut_lazy_annotated  #310 (line in Coconut source)
def test_materialized(run: T.Any, define: T.Any, sql: str) -> None:  #310 (line in Coconut source)
    @do  #311 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #312 (line in Coconut source)
    async def few() -> SqlQuery[T.Any]:  #312 (line in Coconut source)
        p = await from_(Person)  #313 (line in Coconut source)
        await limit(3)  #314 (line in Coconut source)
        return pure(p)  #315 (line in Coconut source)


    @do  #317 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #318 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #318 (line in Coconut source)
        cte = await define(few())  #319 (line in Coconut source)
        p = await from_(cte)  #320 (line in Coconut source)
        await orderBy([asc(p.name),])  #321 (line in Coconut source)
        return pure(p)  #322 (line in Coconut source)


    assert f"WITH cte AS {sql}(SELECT" in sql_of(run, query())  #324 (line in Coconut source)
    assert run(select(query())) == [entities[0], entities[2], entities[1]]  #325 (line in Coconut source)



@do  #328 (line in Coconut source)
@_coconut_lazy_annotated  #329 (line in Coconut source)
async def posts_of(p: T.Any) -> SqlQuery[T.Any]:  #329 (line in Coconut source)
    b = await from_(BlogPost)  #330 (line in Coconut source)
    await where_((_coconut_op_U3d_U3d_U2e)(b.authorId, p.Id))  #331 (line in Coconut source)
    return pure(countRows)  #332 (line in Coconut source)



def test_lateral_joins(run: T.Any) -> None:  #335 (line in Coconut source)
    @do  #336 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #337 (line in Coconut source)
    async def counts(source: T.Any) -> SqlQuery[T.Any]:  #337 (line in Coconut source)
        p, n = await from_(source)  #338 (line in Coconut source)
        await orderBy([asc(p.Id),])  #339 (line in Coconut source)
        return pure((p.name, n))  #340 (line in Coconut source)


    number = {"John": 2, "Livia": 1}  #342 (line in Coconut source)
    expected = [(name, number.get(name, 0)) for name in names]  #343 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _coconut_lambda_1(_):  #344 (line in Coconut source)
        return _coconut_tail_call_of(val)(True)  #344 (line in Coconut source)

    always = _coconut_lambda_1  #344 (line in Coconut source)
    assert run(select(counts((crossJoinLateral)(table(Person), posts_of)))) == expected  #345 (line in Coconut source)
    assert (  #346 (line in Coconut source)
        run(select(counts((on)(((innerJoinLateral)(table(Person), posts_of)), always))))  #347 (line in Coconut source)
        == expected)  #348 (line in Coconut source)
    assert run(select(counts((on)(((leftJoinLateral)(table(Person), posts_of)), always)))) == [  #350 (line in Coconut source)
        (name, Just(n)) for name, n in expected]  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lateral_joins)  #335 (line in Coconut source)


def test_lateral_join_after_a_union(run: T.Any) -> None:  #355 (line in Coconut source)
    @do  #356 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #357 (line in Coconut source)
    async def ages() -> SqlQuery[T.Any]:  #357 (line in Coconut source)
        p = await from_(Person)  #358 (line in Coconut source)
        return pure((p.Id, p.age))  #359 (line in Coconut source)


    @do  #361 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #362 (line in Coconut source)
    async def age_of(row: T.Any) -> SqlQuery[T.Any]:  #362 (line in Coconut source)
        key, _ = row  #363 (line in Coconut source)
        p = await from_(Person)  #364 (line in Coconut source)
        await where_((_coconut_op_U3d_U3d_U2e)(p.Id, key))  #365 (line in Coconut source)
        return pure(p.age)  #366 (line in Coconut source)


    @do  #368 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #369 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #369 (line in Coconut source)
        cte = await with_(ages())  #370 (line in Coconut source)
        (key, age), again = await from_(  #371 (line in Coconut source)
            (crossJoinLateral)(((union_)(from_(cte), ages())), age_of))  #372 (line in Coconut source)
        await orderBy([asc(key),])  #374 (line in Coconut source)
        return pure((key, age, again))  #375 (line in Coconut source)


    assert run(select(query())) == [(key, p.age, p.age) for key, p in zip(keys, people)]  #377 (line in Coconut source)


# Changing what's there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lateral_join_after_a_union)  #355 (line in Coconut source)


def test_upsert(run: T.Any) -> None:  #383 (line in Coconut source)
    u1, u2, u3 = OneUnique("First", 0), OneUnique("Second", 1), OneUnique("Third", 0)  #384 (line in Coconut source)

    @do  #386 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlPersistT": lambda: not TYPE_CHECKING and SqlPersistT, "T": lambda: not TYPE_CHECKING and T})  #387 (line in Coconut source)
    async def changes() -> SqlPersistT[T.Any]:  #387 (line in Coconut source)
        a = await upsert(u1, [(_coconut_op_U3d_U2e)(U.name, "fifth"),])  #388 (line in Coconut source)
        b = await upsert(u2, [(_coconut_op_U3d_U2e)(U.name, "fifth"),])  #389 (line in Coconut source)
        c = await upsert(u3, [(_coconut_op_U3d_U2e)(U.name, "fifth"),])  #390 (line in Coconut source)
        d = await upsertBy(  #391 (line in Coconut source)
            unique(OneUnique, value=1), u2, lambda old: [(_coconut_op_U3d_U2e)(U.value, ((_coconut_op_U2b_U2e)(old.value, 10))),])  #392 (line in Coconut source)
        e = await upsertMaybe(u1, [])  #394 (line in Coconut source)
        f = await upsertMaybe(OneUnique("New", 5), [])  #395 (line in Coconut source)
        return pure((a, b, c, d, e, f))  #396 (line in Coconut source)


    a, b, c, d, e, f = run(changes())  #398 (line in Coconut source)
    assert [x.entityVal for x in (a, b, c, d)] == [  #399 (line in Coconut source)
        u1, u2, OneUnique("fifth", 0), OneUnique("Second", 11)]  #400 (line in Coconut source)
    assert e == nothing, TYPE_CHECKING or _coconut_assert_msg('e == nothing', 'e', e, 'nothing', nothing)  #402 (line in Coconut source)
    assert f.x.entityVal == OneUnique("New", 5)  #403 (line in Coconut source)
    assert ((_coconut.isinstance)(  #404 (line in Coconut source)
        raised(lambda: run((seqM)(upsert(u1, []), upsert(u1, [])))), ValueError))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_upsert)  #383 (line in Coconut source)


def test_insertSelectWithConflict(run: T.Any) -> None:  #409 (line in Coconut source)
    query = from_(Person).__fmap__(lambda p: ("test", p.favNum))  #410 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_lambda_2 = (lambda found: (sorted((row.entityVal for row in found))))  #412 (line in Coconut source)
    else:  #412 (line in Coconut source)
        def _coconut_lambda_2(found):  #412 (line in Coconut source)
            return sorted((row.entityVal for row in found))  #412 (line in Coconut source)

    rows = select(from_(OneUnique)).__fmap__(  #411 (line in Coconut source)
        ((lambda found: (sorted((row.entityVal for row in found)))) if TYPE_CHECKING else _coconut_lambda_2))  #412 (line in Coconut source)

    @do  #415 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlPersistT": lambda: not TYPE_CHECKING and SqlPersistT})  #416 (line in Coconut source)
    async def twice(changes: T.Any) -> SqlPersistT[T.Any]:  #416 (line in Coconut source)
        n1 = await insertSelectWithConflictCount(OneUnique, ["value",], query, changes)  #417 (line in Coconut source)
        first = await rows  #418 (line in Coconut source)
        n2 = await insertSelectWithConflictCount(OneUnique, ["value",], query, changes)  #419 (line in Coconut source)
        second = await rows  #420 (line in Coconut source)
        return pure((n1, first, n2, second))  #421 (line in Coconut source)


    expected = [OneUnique("test", n) for n in range(1, 6)]  #423 (line in Coconut source)
    assert run(twice(lambda _old, _new: [])) == (5, expected, 0, expected)  #424 (line in Coconut source)
    # (5 more, so that the new values aren't those of other rows)
    add = lambda old, new: [(_coconut_op_U3d_U2e)(U.value, ((_coconut_op_U2b_U2e)((_coconut_op_U2b_U2e)(old.value, new.value), 5))),]  #426 (line in Coconut source)
    doubled = [OneUnique("test", 2 * n + 5) for n in range(1, 6)]  #427 (line in Coconut source)
    assert run(twice(add)) == (5, expected, 5, doubled)  #428 (line in Coconut source)
    assert run(insertSelectWithConflict(OneUnique, ["value",], query, add)) == ()  #429 (line in Coconut source)


# Locks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insertSelectWithConflict)  #409 (line in Coconut source)


def test_locks(run: T.Any) -> None:  #435 (line in Coconut source)
    @do  #436 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "SqlQuery": lambda: not TYPE_CHECKING and SqlQuery})  #437 (line in Coconut source)
    async def locked(*locks: T.Any) -> SqlQuery[T.Any]:  #437 (line in Coconut source)
        p = await from_(Person)  #438 (line in Coconut source)
        await reduce((seqM), [lock(p) for lock in locks])  #439 (line in Coconut source)
        return pure(p.name)  #440 (line in Coconut source)


    locks = [  #442 (line in Coconut source)
        lambda p: forUpdateOf(p, skipLocked),  #443 (line in Coconut source)
        lambda p: forNoKeyUpdateOf(p, noWait),  #444 (line in Coconut source)
        lambda p: forShareOf(p, wait),  #445 (line in Coconut source)
        lambda p: forKeyShareOf((p,), skipLocked)]  #446 (line in Coconut source)
    assert sql_of(run, locked(*locks)) == (  #448 (line in Coconut source)
        "SELECT person.name FROM person FOR UPDATE OF person SKIP LOCKED"  #449 (line in Coconut source)
        + " FOR NO KEY UPDATE OF person NOWAIT FOR SHARE OF person FOR KEY SHARE OF person SKIP LOCKED")  #450 (line in Coconut source)
    assert sorted(run(select(locked(locks[0])))) == sorted(names)  #452 (line in Coconut source)
    kinds = [  #453 (line in Coconut source)
        (forUpdate, "FOR UPDATE"),  #454 (line in Coconut source)
        (forUpdateSkipLocked, "FOR UPDATE SKIP LOCKED"),  #455 (line in Coconut source)
        (forShare, "FOR SHARE")]  #456 (line in Coconut source)
    assert [sql_of(run, locked(lambda _: locking(kind))) for kind, _ in kinds] == [  #458 (line in Coconut source)
        "SELECT person.name FROM person " + sql for _, sql in kinds]  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locks)  #435 (line in Coconut source)
