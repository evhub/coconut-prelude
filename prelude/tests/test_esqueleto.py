#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c4ccbac

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_esqueleto.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Esqueleto."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Conduit import runConduit  #10 (line in Coconut source)
from prelude.Conduit import sinkList  #10 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #11 (line in Coconut source)
from prelude.Database.Esqueleto import Experimental  #12 (line in Coconut source)
from prelude.Database.Esqueleto import Entity  #13 (line in Coconut source)
from prelude.Database.Esqueleto import Key  #13 (line in Coconut source)
from prelude.Database.Esqueleto import OnClauseWithoutMatchingJoinException  #13 (line in Coconut source)
from prelude.Database.Esqueleto import SqlExpr  #13 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #13 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #13 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #13 (line in Coconut source)
from prelude.Database.Esqueleto import avg_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import between  #13 (line in Coconut source)
from prelude.Database.Esqueleto import case_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import coalesce  #13 (line in Coconut source)
from prelude.Database.Esqueleto import coalesceDefault  #13 (line in Coconut source)
from prelude.Database.Esqueleto import concat_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import count  #13 (line in Coconut source)
from prelude.Database.Esqueleto import countDistinct  #13 (line in Coconut source)
from prelude.Database.Esqueleto import countRows  #13 (line in Coconut source)
from prelude.Database.Esqueleto import crossJoin  #13 (line in Coconut source)
from prelude.Database.Esqueleto import delete  #13 (line in Coconut source)
from prelude.Database.Esqueleto import deleteCount  #13 (line in Coconut source)
from prelude.Database.Esqueleto import desc  #13 (line in Coconut source)
from prelude.Database.Esqueleto import distinct  #13 (line in Coconut source)
from prelude.Database.Esqueleto import else_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import entity  #13 (line in Coconut source)
from prelude.Database.Esqueleto import entityFields  #13 (line in Coconut source)
from prelude.Database.Esqueleto import except_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import exists  #13 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import fullOuterJoin  #13 (line in Coconut source)
from prelude.Database.Esqueleto import groupBy  #13 (line in Coconut source)
from prelude.Database.Esqueleto import having  #13 (line in Coconut source)
from prelude.Database.Esqueleto import ilike  #13 (line in Coconut source)
from prelude.Database.Esqueleto import in_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import innerJoin  #13 (line in Coconut source)
from prelude.Database.Esqueleto import insertMany_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import insertSelect  #13 (line in Coconut source)
from prelude.Database.Esqueleto import insertSelectCount  #13 (line in Coconut source)
from prelude.Database.Esqueleto import intersect_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import isNothing  #13 (line in Coconut source)
from prelude.Database.Esqueleto import just  #13 (line in Coconut source)
from prelude.Database.Esqueleto import leftJoin  #13 (line in Coconut source)
from prelude.Database.Esqueleto import length_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import like  #13 (line in Coconut source)
from prelude.Database.Esqueleto import limit  #13 (line in Coconut source)
from prelude.Database.Esqueleto import lower_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import max_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #13 (line in Coconut source)
from prelude.Database.Esqueleto import min_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import notExists  #13 (line in Coconut source)
from prelude.Database.Esqueleto import notIn  #13 (line in Coconut source)
from prelude.Database.Esqueleto import not_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import offset  #13 (line in Coconut source)
from prelude.Database.Esqueleto import on  #13 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #13 (line in Coconut source)
from prelude.Database.Esqueleto import renderQueryDelete  #13 (line in Coconut source)
from prelude.Database.Esqueleto import renderQueryInsertInto  #13 (line in Coconut source)
from prelude.Database.Esqueleto import renderQuerySelect  #13 (line in Coconut source)
from prelude.Database.Esqueleto import renderQueryUpdate  #13 (line in Coconut source)
from prelude.Database.Esqueleto import rightJoin  #13 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #13 (line in Coconut source)
from prelude.Database.Esqueleto import select  #13 (line in Coconut source)
from prelude.Database.Esqueleto import selectOne  #13 (line in Coconut source)
from prelude.Database.Esqueleto import selectSource  #13 (line in Coconut source)
from prelude.Database.Esqueleto import set_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import subList_select  #13 (line in Coconut source)
from prelude.Database.Esqueleto import subSelect  #13 (line in Coconut source)
from prelude.Database.Esqueleto import subSelectCount  #13 (line in Coconut source)
from prelude.Database.Esqueleto import subSelectUnsafe  #13 (line in Coconut source)
from prelude.Database.Esqueleto import sum_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import table  #13 (line in Coconut source)
from prelude.Database.Esqueleto import unionAll_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import union_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import unsafeSqlCastAs  #13 (line in Coconut source)
from prelude.Database.Esqueleto import unsafeSqlFunction  #13 (line in Coconut source)
from prelude.Database.Esqueleto import update  #13 (line in Coconut source)
from prelude.Database.Esqueleto import updateCount  #13 (line in Coconut source)
from prelude.Database.Esqueleto import upper_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import val  #13 (line in Coconut source)
from prelude.Database.Esqueleto import valList  #13 (line in Coconut source)
from prelude.Database.Esqueleto import valkey  #13 (line in Coconut source)
from prelude.Database.Esqueleto import when_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import wild  #13 (line in Coconut source)
from prelude.Database.Esqueleto import withRecursive  #13 (line in Coconut source)
from prelude.Database.Esqueleto import with_  #13 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U21_U3d_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3e_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3e_U3d_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2d_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2f_U3c_U2d_U2e  #99 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U7c_U7c_U2e  #108 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U2e  #108 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U3d_U2e  #108 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2d_U3d_U2e  #108 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U26_U26_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2d_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2a_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2f_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U2b_U2e  #109 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U5e_U2e  #109 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #118 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  #118 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #119 (line in Coconut source)
from prelude.tests.helpers import raised  #120 (line in Coconut source)


class Person(_coconut.typing.NamedTuple("Person", [("name", 'str'), ("age", 'Maybe[int]')])):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('name', 'age')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        name: str  #123 (line in Coconut source)
        age: Maybe[int]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #123 (line in Coconut source)


class BlogPost(_coconut.typing.NamedTuple("BlogPost", [("title", 'str'), ("authorId", 'Key[Person]'), ("score", 'int')])):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('title', 'authorId', 'score')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        title: str  #126 (line in Coconut source)
        authorId: Key[Person]  #126 (line in Coconut source)
        score: int  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, authorId, score,) = _coconut.data_field_getters(3)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'authorId', 'score'))  #126 (line in Coconut source)


@entity(primary=["follower", "followed"])  #129 (line in Coconut source)
class Follow(_coconut.typing.NamedTuple("Follow", [("follower", 'Key[Person]'), ("followed", 'Key[Person]')])):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('follower', 'followed')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        follower: Key[Person]  #130 (line in Coconut source)
        followed: Key[Person]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (follower, followed,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('follower', 'followed'))  #130 (line in Coconut source)


P, B = entityFields(Person), entityFields(BlogPost)  #133 (line in Coconut source)
ann, bob, cy = Key(Person, 1), Key(Person, 2), Key(Person, 3)  #134 (line in Coconut source)
people = [Person("Ann", Just(30)), Person("Bob", nothing), Person("Cy", Just(10))]  #135 (line in Coconut source)
posts = [BlogPost("One", ann, 1), BlogPost("Two", ann, 5), BlogPost("Three", cy, 3)]  #136 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def run(action: SqlPersistT[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #139 (line in Coconut source)
    """Runs an action on a new database in memory, with some people and posts."""  #140 (line in Coconut source)
    ready = (  #141 (line in Coconut source)
        (seqM)(  #145 (line in Coconut source)
        (seqM)(  #144 (line in Coconut source)
        (seqM)(  #143 (line in Coconut source)
        runMigrationSilent(migrateModels([Person, BlogPost, Follow])),  #142 (line in Coconut source)
        insertMany_(people)),  #143 (line in Coconut source)
        insertMany_(posts)),  #144 (line in Coconut source)
        insertMany_([Follow(ann, bob), Follow(cy, bob)])))  #145 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSqlite(":memory:", (seqM)(ready, action)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #139 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def sql_of(query: SqlQuery[T.Any]) -> str:  #150 (line in Coconut source)
    return _coconut_tail_call_of(run(renderQuerySelect(query))[0].replace)('"', "")  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql_of)  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def of_people(func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #153 (line in Coconut source)
    """What a function of a person's row gives, for each of them in order."""  #154 (line in Coconut source)

    @do  #156 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #157 (line in Coconut source)
        p = await from_(table(Person))  #158 (line in Coconut source)
        await orderBy([asc(p.Id),])  #159 (line in Coconut source)
        return pure(func(p))  #160 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(query, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #156 (line in Coconut source)


    return _coconut_tail_call_of(run)(select(query()))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_people)  #153 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def where_names(cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> T.List[str]:  #165 (line in Coconut source)
    """The names of the people that something is true of."""  #166 (line in Coconut source)

    @do  #168 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #169 (line in Coconut source)
        p = await from_(table(Person))  #170 (line in Coconut source)
        await where_(cond(p))  #171 (line in Coconut source)
        await orderBy([asc(p.name),])  #172 (line in Coconut source)
        return pure(p.name)  #173 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(query, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #168 (line in Coconut source)


    return _coconut_tail_call_of(run)(select(query()))  #175 (line in Coconut source)


# Expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_names)  #165 (line in Coconut source)


@pytest.mark.parametrize("cond, names", [  #181 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.name, "Ann"), ["Ann",]),  #182 (line in Coconut source)
    (lambda p: (_coconut_op_U21_U3d_U2e)(p.name, "Ann"), ["Bob", "Cy"]),  #183 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.age, nothing), ["Bob",]),  #184 (line in Coconut source)
    (lambda p: (_coconut_op_U21_U3d_U2e)(p.age, nothing), ["Ann", "Cy"]),  #185 (line in Coconut source)
    (lambda p: isNothing(p.age), ["Bob",]),  #186 (line in Coconut source)
    (lambda p: not_(isNothing(p.age)), ["Ann", "Cy"]),  #187 (line in Coconut source)
    (lambda p: (_coconut_op_U3e_U2e)(p.age, 10), ["Ann",]),  #188 (line in Coconut source)
    (lambda p: (_coconut_op_U26_U26_U2e)(((_coconut_op_U3e_U3d_U2e)(p.age, 10)), ((_coconut_op_U3c_U2e)(p.name, "B"))), ["Ann",]), (lambda p: (_coconut_op_U7c_U7c_U2e)(((_coconut_op_U3d_U3d_U2e)(p.  #189 (line in Coconut source)
    name, "Ann")), ((_coconut_op_U3d_U3d_U2e)(p.name, "Bob"))), ["Ann", "Bob"]),  #190 (line in Coconut source)
    (lambda p: (between)(p.age, (5, 20)), ["Cy",]),  #191 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.name, ["Ann", "Cy"]), ["Ann", "Cy"]),  #192 (line in Coconut source)
    (lambda p: (_coconut_op_U2f_U3c_U2d_U2e)(p.name, ["Ann", "Cy"]), ["Bob",]),  #193 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.name, []), []), (lambda p:  #194 (line in Coconut source)
    (notIn)(p.name, valList([])), ["Ann", "Bob", "Cy"]),  #195 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.Id, from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId")))), ["Ann", "Cy"]),  #196 (line in Coconut source)
    (lambda p: (in_)(p.Id, subList_select(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId"))))), ["Ann", "Cy"]),  #197 (line in Coconut source)
    (lambda p: (like)(p.name, "%n%"), ["Ann",]), (lambda p:  #198 (line in Coconut source)
    (like)(p.name, ((_coconut_op_U2b_U2b_U2e)(wild, "b"))), ["Bob",]), (lambda p:  #199 (line in Coconut source)
    (ilike)(p.name, "a%"), ["Ann",]),  #200 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.Id, bob), ["Bob",]),  #201 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.Id, valkey(Person, 3)), ["Cy",]), (lambda p: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U5e_U2e)(p,  #202 (line in Coconut source)
    P.name)), "Cy"), ["Cy",])])  #203 (line in Coconut source)
def test_conditions(cond: T.Any, names: T.List[str]) -> None:  #205 (line in Coconut source)
    assert where_names(cond) == names  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conditions)  #181 (line in Coconut source)


@pytest.mark.parametrize("func, results", [  #209 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), [Just(30), nothing, Just(10)]),  #210 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.Id) if TYPE_CHECKING else _coconut.operator.attrgetter("Id")), [ann, bob, cy]),  #211 (line in Coconut source)
    (lambda p: (_coconut_op_U2b_U2e)(p.age, 1), [Just(31), nothing, Just(11)]),  #212 (line in Coconut source)
    (lambda p: ((_coconut_op_U2a_U2e)(((_coconut_op_U2d_U2e)(p.age, 1)), 2), (_coconut_op_U2f_U2e)(p.age, 4)), [(Just(58), Just(7)), (nothing, nothing), (Just(18), Just(2))]),  #213 (line in Coconut source)
    (lambda p: (_coconut_op_U2b_U2b_U2e)(p.name, "!"), ["Ann!", "Bob!", "Cy!"]),  #214 (line in Coconut source)
    (lambda p: concat_([p.name, "-", p.name]), ["Ann-Ann", "Bob-Bob", "Cy-Cy"]),  #215 (line in Coconut source)
    (lambda p: (upper_(p.name), lower_(p.name), length_(p.name)), [("ANN", "ann", 3), ("BOB", "bob", 3), ("CY", "cy", 2)]),  #216 (line in Coconut source)
    (lambda p: coalesceDefault([p.age,], 0), [30, 0, 10]),  #217 (line in Coconut source)
    (lambda p: coalesce([p.age, p.age]), [Just(30), nothing, Just(10)]),  #218 (line in Coconut source)
    (lambda p: case_([((_coconut_op_U3e_U3d_U2e)(p.age, 18), "adult"), ((_coconut_op_U3c_U2e)(p.age, 18), "child")], "?"), ["adult", "?", "child"]),  #219 (line in Coconut source)
    (lambda p: case_([when_(isNothing(p.age), 0),], else_(1)), [1, 0, 1]),  #220 (line in Coconut source)
    (lambda p: just(p.name), [Just("Ann"), Just("Bob"), Just("Cy")]),  #221 (line in Coconut source)
    (lambda p: val(Just(3)), [Just(3),] * 3),  #222 (line in Coconut source)
    (lambda p: unsafeSqlFunction("substr", p.name, 1, 1, tp=str), ["A", "B", "C"]),  #223 (line in Coconut source)
    (lambda p: unsafeSqlCastAs("TEXT", p.Id, str), ["1", "2", "3"]),  #224 (line in Coconut source)
    (lambda _: (1, "a"), [(1, "a"),] * 3),  #225 (line in Coconut source)
    (lambda _: (), [(),] * 3),  #226 (line in Coconut source)
    (lambda p: ((p.name, 1), p), [((x.name, 1), Entity(k, x)) for k, x in zip([ann, bob, cy], people)])])  #227 (line in Coconut source)
def test_results(func: T.Any, results: T.List[T.Any]) -> None:  #229 (line in Coconut source)
    assert of_people(func) == results  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #209 (line in Coconut source)


def test_expressions_are_not_bools() -> None:  #233 (line in Coconut source)
    p_age: T.Any = val(3)  #234 (line in Coconut source)
    assert (isinstance)(raised(lambda: bool((_coconut_op_U3e_U2e)(p_age, 2))), TypeError)  #235 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(select(from_(Person).__bind__(lambda p: where_(p.name == "Ann"))))), TypeError)  #236 (line in Coconut source)
    assert (isinstance)(raised(lambda: of_people(((lambda _coconut_obj: _coconut_obj.height) if TYPE_CHECKING else _coconut.operator.attrgetter("height")))), AttributeError)  #237 (line in Coconut source)
    assert (isinstance)(raised(lambda: of_people(lambda p: (_coconut_op_U3d_U3d_U2e)(p, 1))), Exception)  #238 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions_are_not_bools)  #233 (line in Coconut source)


@do  #244 (line in Coconut source)
async def with_posts(join: T.Any) -> SqlQuery[T.Any]:  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #246 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        _coconut_match_check_0 = False  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #246 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #246 (line in Coconut source)
            p = _coconut_sentinel  #246 (line in Coconut source)
            b = _coconut_sentinel  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        if _coconut_match_args_len == 1:  #246 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #246 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #246 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_0[0]  #246 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0[1]  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_0 = True  #246 (line in Coconut source)
        if _coconut_match_check_0:  #246 (line in Coconut source)
            p = _coconut_match_set_name_p  #246 (line in Coconut source)
            b = _coconut_match_set_name_b  #246 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #246 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'p, b = await from_(table(Person) `join` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
        if _coconut_match_check_0 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('p, b = await from_(table(Person) `join` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId))', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, b.authorId)  #246 (line in Coconut source)

    p, b = await from_((on)((join)(table(Person), table(BlogPost)), (_coconut_lambda_0)))  #246 (line in Coconut source)
    await orderBy([asc(p.name), asc(b.title)])  #247 (line in Coconut source)
    return pure((p.name, b.title))  #248 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_posts)  #244 (line in Coconut source)


def test_joins() -> None:  #251 (line in Coconut source)
    assert run(select(with_posts(innerJoin))) == [("Ann", "One"), ("Ann", "Two"), ("Cy", "Three")]  #252 (line in Coconut source)
    assert run(select(with_posts(leftJoin))) == [  #253 (line in Coconut source)
        ("Ann", Just("One")), ("Ann", Just("Two")), ("Bob", nothing), ("Cy", Just("Three"))]  #254 (line in Coconut source)
    assert " RIGHT OUTER JOIN " in sql_of(with_posts(rightJoin)) and " FULL OUTER JOIN " in sql_of(  #256 (line in Coconut source)
        with_posts(fullOuterJoin))  #257 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((p.name, b.title)) for [p, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #259 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
            _coconut_match_check_1 = False  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #259 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #259 (line in Coconut source)
                p = _coconut_sentinel  #259 (line in Coconut source)
                b = _coconut_sentinel  #259 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #259 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #259 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1[0]  #259 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_1[1]  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)
                p = _coconut_match_set_name_p  #259 (line in Coconut source)
                b = _coconut_match_set_name_b  #259 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #259 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'crossed = from_(table(Person) `crossJoin` table(BlogPost)).__fmap__(def ((p, b)) => (p.name, b.title))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
            if _coconut_match_check_1 is False:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('crossed = from_(table(Person) `crossJoin` table(BlogPost)).__fmap__(def ((p, b)) => (p.name, b.title))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            return (p.name, b.title)  #259 (line in Coconut source)

    crossed = from_((crossJoin)(table(Person), table(BlogPost))).__fmap__(((lambda _coconut_lambda_arg_0: ([((p.name, b.title)) for [p, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #259 (line in Coconut source)
    assert len(run(select(crossed))) == 9  #260 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(select(from_((innerJoin)(table(Person), table(BlogPost)))))), (  #261 (line in Coconut source)
        OnClauseWithoutMatchingJoinException))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joins)  #251 (line in Coconut source)


@do  #266 (line in Coconut source)
async def followers() -> SqlQuery[T.Any]:  #267 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #268 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        _coconut_match_check_2 = False  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #268 (line in Coconut source)
            p = _coconut_sentinel  #268 (line in Coconut source)
            f = _coconut_sentinel  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if _coconut_match_args_len == 1:  #268 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #268 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #268 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2[0]  #268 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_2[1]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_2 = True  #268 (line in Coconut source)
        if _coconut_match_check_2:  #268 (line in Coconut source)
            p = _coconut_match_set_name_p  #268 (line in Coconut source)
            f = _coconut_match_set_name_f  #268 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #268 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`innerJoin` table(Follow) `on` (def ((p, f)) => p.Id ==. f.follower)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
        if _coconut_match_check_2 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('`innerJoin` table(Follow) `on` (def ((p, f)) => p.Id ==. f.follower)', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, f.follower)  #270 (line in Coconut source)

    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #268 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        _coconut_match_check_3 = False  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #268 (line in Coconut source)
            f = _coconut_sentinel  #268 (line in Coconut source)
            q = _coconut_sentinel  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if _coconut_match_args_len == 1:  #268 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #268 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3):  #268 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3[1]  #268 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_3[2]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_3 = True  #268 (line in Coconut source)
        if _coconut_match_check_3:  #268 (line in Coconut source)
            f = _coconut_match_set_name_f  #268 (line in Coconut source)
            q = _coconut_match_set_name_q  #268 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #268 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`leftJoin` table(Person) `on` (def ((_, f, q)) => q.Id ==. f.followed)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
        if _coconut_match_check_3 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('`leftJoin` table(Person) `on` (def ((_, f, q)) => q.Id ==. f.followed)', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(q.Id, f.followed)  #271 (line in Coconut source)

    p, f, q = await from_(  #268 (line in Coconut source)
        (on)((leftJoin)(  #271 (line in Coconut source)
        (on)((innerJoin)(table(Person), table(Follow)), (_coconut_lambda_2)),  #270 (line in Coconut source)
        table(Person)), (_coconut_lambda_3)))  #271 (line in Coconut source)
    await orderBy([asc(p.name),])  #273 (line in Coconut source)
    return pure((p.name, q))  #274 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(followers)  #266 (line in Coconut source)


def test_three_tables() -> None:  #277 (line in Coconut source)
    followed = Just(Entity(bob, people[1]))  #278 (line in Coconut source)
    assert run(select(followers())) == [("Ann", followed), ("Cy", followed)]  #279 (line in Coconut source)
    assert "JOIN person AS person2 ON person2.id = follow.followed" in sql_of(followers())  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_three_tables)  #277 (line in Coconut source)


def test_several_froms() -> None:  #283 (line in Coconut source)
    @do  #284 (line in Coconut source)
    async def pairs() -> SqlQuery[T.Any]:  #285 (line in Coconut source)
        p, q = await from_(Person), await from_(Person)  #286 (line in Coconut source)
        await where_((_coconut_op_U3c_U2e)(p.Id, q.Id))  #287 (line in Coconut source)
        return pure((p.name, q.name))  #288 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #284 (line in Coconut source)


    assert sorted(run(select(pairs()))) == [("Ann", "Bob"), ("Ann", "Cy"), ("Bob", "Cy")]  #290 (line in Coconut source)
    assert sql_of(pairs()) == (  #291 (line in Coconut source)
        "SELECT person.name, person2.name FROM person, person AS person2 WHERE person.id < person2.id")  #292 (line in Coconut source)


# Aggregates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_froms)  #283 (line in Coconut source)


@do  #299 (line in Coconut source)
async def scores(at_least: int) -> SqlQuery[T.Any]:  #300 (line in Coconut source)
    b = await from_(BlogPost)  #301 (line in Coconut source)
    await groupBy(b.authorId)  #302 (line in Coconut source)
    await having((_coconut_op_U3e_U3d_U2e)(countRows, at_least))  #303 (line in Coconut source)
    await orderBy([desc(b.authorId),])  #304 (line in Coconut source)
    return pure((b.authorId, countRows, sum_(b.score), min_(b.score), max_(b.score), avg_(b.score)))  #305 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scores)  #299 (line in Coconut source)


def test_aggregates() -> None:  #308 (line in Coconut source)
    assert run(select(scores(1))) == [  #309 (line in Coconut source)
        (cy, 1, Just(3), Just(3), Just(3), Just(3.0)), (ann, 2, Just(6), Just(1), Just(5), Just(3.0))]  #310 (line in Coconut source)
    assert [row[0] for row in run(select(scores(2)))] == [ann,]  #312 (line in Coconut source)
    totals = from_(BlogPost).__fmap__(lambda b: (count(b.Id), countDistinct(b.authorId)))  #313 (line in Coconut source)
    assert run(select(totals)) == [(3, 2),]  #314 (line in Coconut source)
    none = from_(BlogPost).__bind__(lambda b: where_((_coconut_op_U3e_U2e)(b.score, 100)).__fmap__(const(sum_(b.score))))  #315 (line in Coconut source)
    assert run(selectOne(none)) == Just(nothing)  #316 (line in Coconut source)
    by_row = from_(Person).__bind__(lambda p: groupBy(p).__fmap__(const(p.name)))  #317 (line in Coconut source)
    assert "GROUP BY person.id" in sql_of(by_row)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aggregates)  #308 (line in Coconut source)


def test_limits() -> None:  #321 (line in Coconut source)
    ordered = from_(Person).__bind__(lambda p: orderBy([desc(p.name),]).__fmap__(const(p.name)))  #322 (line in Coconut source)
    page = ordered.__bind__(lambda name: ((seqM)(limit(1), offset(1))).__fmap__(const(name)))  #323 (line in Coconut source)
    assert (run(select(page)), run(selectOne(ordered))) == (["Bob",], Just("Cy"))  #324 (line in Coconut source)
    authors = distinct(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId"))))  #325 (line in Coconut source)
    assert sorted(run(select(authors))) == [ann, cy]  #326 (line in Coconut source)


# Subqueries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_limits)  #321 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def posts_of(p: T.Any) -> SqlQuery[T.Any]:  #332 (line in Coconut source)
    return _coconut_tail_call_of(from_(BlogPost).__bind__)(  #332 (line in Coconut source)
        lambda b: where_((_coconut_op_U3d_U3d_U2e)(b.authorId, p.Id)).__fmap__(const(b)))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posts_of)  #332 (line in Coconut source)


def test_subqueries() -> None:  #337 (line in Coconut source)
    assert of_people(lambda p: subSelectCount(posts_of(p))) == [2, 0, 1]  #338 (line in Coconut source)
    best = lambda p: posts_of(p).__bind__(lambda b: orderBy([desc(b.score),]).__fmap__(const(b.title)))  #339 (line in Coconut source)
    assert of_people(lambda p: subSelect(best(p))) == [Just("Two"), nothing, Just("Three")]  #340 (line in Coconut source)
    assert of_people(lambda p: subSelectUnsafe(posts_of(p).__fmap__(const(countRows)))) == [2, 0, 1]  #341 (line in Coconut source)
    assert where_names(lambda p: exists(posts_of(p))) == ["Ann", "Cy"]  #342 (line in Coconut source)
    assert where_names(lambda p: notExists(posts_of(p))) == ["Bob",]  #343 (line in Coconut source)
# a subquery of the same table has another name for it
    same_age = lambda p: exists(from_(Person).__bind__(lambda q: where_((_coconut_op_U3e_U2e)(q.Id, p.Id), isNothing(q.age))))  #345 (line in Coconut source)
    assert where_names(same_age) == ["Ann",]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_subqueries)  #337 (line in Coconut source)


def test_queries_as_tables() -> None:  #349 (line in Coconut source)
    @do  #350 (line in Coconut source)
    async def busy() -> SqlQuery[T.Any]:  #351 (line in Coconut source)
        author, n, *_ = await from_(scores(1))  #352 (line in Coconut source)
        p = await from_(Person)  #353 (line in Coconut source)
        await where_((_coconut_op_U3d_U3d_U2e)(p.Id, author), (_coconut_op_U3e_U2e)(n, 1))  #354 (line in Coconut source)
        return pure((p, (_coconut_op_U2a_U2e)(n, 10)))  #355 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(busy, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #350 (line in Coconut source)


    assert run(select(busy())) == [(Entity(ann, people[0]), 20),]  #357 (line in Coconut source)

    @do  #359 (line in Coconut source)
    async def whole_rows() -> SqlQuery[T.Any]:  #360 (line in Coconut source)
        p, (b, one) = await from_(with_rows())  #361 (line in Coconut source)
        await where_((_coconut_op_U3e_U2e)(b.score, 1))  #362 (line in Coconut source)
        return pure((p.name, b, one))  #363 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(whole_rows, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #359 (line in Coconut source)


    assert run(select(whole_rows())) == [("Cy", Just(Entity(Key(BlogPost, 3), posts[2])), 1),]  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries_as_tables)  #349 (line in Coconut source)


@do  #368 (line in Coconut source)
async def with_rows() -> SqlQuery[T.Any]:  #369 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #370 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
        _coconut_match_check_4 = False  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #370 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #370 (line in Coconut source)
            p = _coconut_sentinel  #370 (line in Coconut source)
            b = _coconut_sentinel  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        if _coconut_match_args_len == 1:  #370 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #370 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #370 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_4[0]  #370 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4[1]  #370 (line in Coconut source)
                if not _coconut_match_kwargs:  #370 (line in Coconut source)
                    _coconut_match_check_4 = True  #370 (line in Coconut source)
        if _coconut_match_check_4:  #370 (line in Coconut source)
            p = _coconut_match_set_name_p  #370 (line in Coconut source)
            b = _coconut_match_set_name_b  #370 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #370 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'p, b = await from_(table(Person) `leftJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #370 (line in Coconut source)
        if _coconut_match_check_4 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('p, b = await from_(table(Person) `leftJoin` table(BlogPost) `on` (def ((p, b)) => p.Id ==. b.authorId))', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, b.authorId)  #370 (line in Coconut source)

    p, b = await from_((on)((leftJoin)(table(Person), table(BlogPost)), (_coconut_lambda_4)))  #370 (line in Coconut source)
    await where_((_coconut_op_U21_U3d_U2e)(p.name, "Ann"))  #371 (line in Coconut source)
    return pure((p, (b, val(1))))  #372 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_rows)  #368 (line in Coconut source)


def test_set_operations() -> None:  #375 (line in Coconut source)
    names, titles = from_(Person).__fmap__(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))), from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.title) if TYPE_CHECKING else _coconut.operator.attrgetter("title")))  #376 (line in Coconut source)
    first = names.__bind__(lambda name: orderBy([asc(name),]).__bind__(lambda _: limit(1)).__fmap__(const(name)))  #377 (line in Coconut source)
    rows = lambda q: sorted(run(select(from_(q))))  #378 (line in Coconut source)
    assert rows((union_)(names, titles)) == ["Ann", "Bob", "Cy", "One", "Three", "Two"]  #379 (line in Coconut source)
    assert rows((unionAll_)(names, first)) == ["Ann", "Ann", "Bob", "Cy"]  #380 (line in Coconut source)
    assert rows((except_)(names, first)) == ["Bob", "Cy"]  #381 (line in Coconut source)
    assert rows((intersect_)(names, first)) == ["Ann",]  #382 (line in Coconut source)
    assert rows((except_)(((unionAll_)(names, names)), first)) == ["Bob", "Cy"]  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_operations)  #375 (line in Coconut source)


def test_with() -> None:  #386 (line in Coconut source)
    @do  #387 (line in Coconut source)
    async def twice() -> SqlQuery[T.Any]:  #388 (line in Coconut source)
        writers = await with_(distinct(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId")))))  #389 (line in Coconut source)
        a, b = await from_((crossJoin)(writers, writers))  #390 (line in Coconut source)
        await where_((_coconut_op_U3c_U2e)(a, b))  #391 (line in Coconut source)
        return pure((a, b))  #392 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(twice, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #387 (line in Coconut source)


    assert run(select(twice())) == [(ann, cy),]  #394 (line in Coconut source)

    @do  #396 (line in Coconut source)
    async def countdown() -> SqlQuery[T.Any]:  #397 (line in Coconut source)
        numbers = await withRecursive(  #398 (line in Coconut source)
            pure(val(3)), unionAll_, lambda xs: from_(xs).__bind__(lambda x: where_((_coconut_op_U3e_U2e)(x, 0)).__fmap__(const((_coconut_op_U2d_U2e)(x, 1)))))  #399 (line in Coconut source)
        return from_(numbers)  #401 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(countdown, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #396 (line in Coconut source)


    assert run(select(countdown())) == [3, 2, 1, 0]  #403 (line in Coconut source)


# Changes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with)  #386 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def all_of(model: type) -> SqlPersistT[T.Any]:  #409 (line in Coconut source)
    return _coconut_tail_call_of(select(from_(model)).__fmap__)(lambda rows: [row.entityVal for row in rows])  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_of)  #409 (line in Coconut source)


def test_update() -> None:  #412 (line in Coconut source)
    changes = lambda p: (seqM)(set_(p, [(_coconut_op_U3d_U2e)(P.name, ((_coconut_op_U2b_U2b_U2e)(p.name, "a"))), (_coconut_op_U2b_U3d_U2e)(P.age, 1)]), where_((_coconut_op_U3e_U2e)(p.age, 10)))  #413 (line in Coconut source)
    assert run((seqM)(update(Person, changes), all_of(Person))) == [Person("Anna", Just(31)), *people[1:]]  #414 (line in Coconut source)
    assert run(updateCount(Person, lambda p: set_(p, [(_coconut_op_U2d_U3d_U2e)(P.age, 1),]))) == 3  #415 (line in Coconut source)
    from_posts = lambda b: set_(b, [(_coconut_op_U3d_U2e)(B.score, subSelectUnsafe(from_(Person).__fmap__(const(countRows)))),])  #416 (line in Coconut source)
    assert {post.score for post in run((seqM)(update(BlogPost, from_posts), all_of(BlogPost)))} == {3}  #417 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(update(Person, lambda p: where_((_coconut_op_U3e_U2e)(p.age, 1))))), ValueError)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_update)  #412 (line in Coconut source)


def test_delete() -> None:  #421 (line in Coconut source)
    low = from_(BlogPost).__bind__(lambda b: where_((_coconut_op_U3c_U2e)(b.score, 4)))  #422 (line in Coconut source)
    assert run((seqM)(delete(low), all_of(BlogPost))) == [posts[1],]  #423 (line in Coconut source)
    assert run(deleteCount(low)) == 2  #424 (line in Coconut source)
    assert run(deleteCount(from_(BlogPost))) == 3  #425 (line in Coconut source)
    unread = from_(BlogPost).__bind__(  #426 (line in Coconut source)
        lambda b: where_(notExists(from_(Follow).__bind__(lambda f: where_((_coconut_op_U3d_U3d_U2e)(f.follower, b.authorId))))))  #427 (line in Coconut source)
    assert run(deleteCount(unread)) == 0  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_delete)  #421 (line in Coconut source)


def test_insert_select() -> None:  #432 (line in Coconut source)
    new = from_(Person).__bind__(lambda p: where_((_coconut_op_U21_U3d_U2e)(p.name, "Bob")).__fmap__(const((p.name, p.Id, 0))))  #433 (line in Coconut source)
    assert run((seqM)(insertSelect(BlogPost, new), all_of(BlogPost)))[3:] == [  #434 (line in Coconut source)
        BlogPost("Ann", ann, 0), BlogPost("Cy", cy, 0)]  #435 (line in Coconut source)
    assert run(insertSelectCount(BlogPost, new)) == 2  #437 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(insertSelect(BlogPost, from_(Follow)))), ValueError)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insert_select)  #432 (line in Coconut source)


def test_rendering() -> None:  #441 (line in Coconut source)
    query = from_(Person).__bind__(lambda p: where_((_coconut_op_U3d_U3d_U2e)(p.name, "Ann"), (_coconut_op_U7c_U7c_U2e)(((_coconut_op_U3e_U2e)(p.age, 1)), isNothing(p.age))))  #442 (line in Coconut source)
    assert run(renderQuerySelect(query)) == (  #443 (line in Coconut source)
        'SELECT NULL FROM "person" WHERE ("person"."name" = ?) AND (("person"."age" > ?) OR ("person"."age" IS NULL))',  #444 (line in Coconut source)
        [PersistText("Ann"), PersistInt64(1)])  #445 (line in Coconut source)
    assert run(renderQueryDelete(query))[0].startswith('DELETE FROM "person" WHERE ("person"."name" = ?) AND ')  #447 (line in Coconut source)
    assert run(renderQueryUpdate(Person, lambda p: set_(p, [(_coconut_op_U2b_U3d_U2e)(P.age, 1),]))) == (  #448 (line in Coconut source)
        'UPDATE "person" SET "age" = "age" + ?', [PersistInt64(1),])  #449 (line in Coconut source)
    inserted = run(renderQueryInsertInto(BlogPost, from_(Person).__fmap__(lambda p: (p.name, p.Id, 0))))[0]  #451 (line in Coconut source)
    assert inserted.startswith('INSERT INTO "blog_post"("title", "author_id", "score") SELECT "person"."name"')  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering)  #441 (line in Coconut source)


def test_source() -> None:  #455 (line in Coconut source)
    assert run(runConduit((_coconut_op_U2e_U7c)(selectSource(from_(Person).__fmap__(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")))), sinkList))) == ["Ann", "Bob", "Cy"]  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_source)  #455 (line in Coconut source)


def test_experimental() -> None:  #459 (line in Coconut source)
    assert Experimental.select is select, _coconut_assert_msg('Experimental.select is select', 'Experimental.select', Experimental.select, 'select', select)  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_experimental)  #459 (line in Coconut source)
