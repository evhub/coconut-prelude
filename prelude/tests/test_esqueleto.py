#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8b75431

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_esqueleto.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Esqueleto."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.Conduit import runConduit  #10 (line in Coconut source)
from prelude.Conduit import sinkList  #10 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #11 (line in Coconut source)
import prelude.Database.Esqueleto.Experimental as Experimental  #12 (line in Coconut source)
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
from prelude.Database.Esqueleto import _coconut_op_U26_U26_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2d_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2a_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2f_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U2b_U2e  #114 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U5e_U2e  #114 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #123 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  #123 (line in Coconut source)
from prelude.tests.databases import on_new_database  # NOQA (a fixture)  #124 (line in Coconut source)
from prelude.tests.helpers import raised  #125 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'Maybe[int]')])):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('name', 'age')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        name: str  #128 (line in Coconut source)
        age: Maybe[int]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #128 (line in Coconut source)


class BlogPost(_coconut.NamedTuple("BlogPost", [("title", 'str'), ("authorId", 'Key[Person]'), ("score", 'int')])):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('title', 'authorId', 'score')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        title: str  #131 (line in Coconut source)
        authorId: Key[Person]  #131 (line in Coconut source)
        score: int  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, authorId, score,) = _coconut.data_field_getters(3)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'authorId', 'score'))  #131 (line in Coconut source)


@entity(primary=["follower", "followed"])  #134 (line in Coconut source)
class Follow(_coconut.NamedTuple("Follow", [("follower", 'Key[Person]'), ("followed", 'Key[Person]')])):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('follower', 'followed')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        follower: Key[Person]  #135 (line in Coconut source)
        followed: Key[Person]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (follower, followed,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('follower', 'followed'))  #135 (line in Coconut source)


P, B = entityFields(Person), entityFields(BlogPost)  #138 (line in Coconut source)
ann, bob, cy = Key(Person, 1), Key(Person, 2), Key(Person, 3)  #139 (line in Coconut source)
people = [Person("Ann", Just(30)), Person("Bob", nothing), Person("Cy", Just(10))]  #140 (line in Coconut source)
posts = [BlogPost("One", ann, 1), BlogPost("Two", ann, 5), BlogPost("Three", cy, 3)]  #141 (line in Coconut source)


@pytest.fixture  #144 (line in Coconut source)
@_coconut_lazy_annotated  #145 (line in Coconut source)
def run(on_new_database: T.Any) -> T.Any:  #145 (line in Coconut source)
    """What runs an action on a new database, with some people and posts."""  #146 (line in Coconut source)
    ready = (  #147 (line in Coconut source)
        (seqM)(  #151 (line in Coconut source)
        (seqM)(  #150 (line in Coconut source)
        (seqM)(  #149 (line in Coconut source)
        runMigrationSilent(migrateModels([Person, BlogPost, Follow])),  #148 (line in Coconut source)
        insertMany_(people)),  #149 (line in Coconut source)
        insertMany_(posts)),  #150 (line in Coconut source)
        insertMany_([Follow(ann, bob), Follow(cy, bob)])))  #151 (line in Coconut source)
    return lambda action: on_new_database((seqM)(ready, action))  #153 (line in Coconut source)



@_coconut_tco  #156 (line in Coconut source)
def sql_of(  #156 (line in Coconut source)
    run: T.Any,  #157 (line in Coconut source)
    query: SqlQuery[T.Any]  #158 (line in Coconut source)
    ) -> str:  #159 (line in Coconut source)
    return _coconut_tail_call_of(run(renderQuerySelect(query))[0].replace)(  #159 (line in Coconut source)
        '"', "")  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql_of)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def of_people(run: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #164 (line in Coconut source)
    """What a function of a person's row gives, for each of them in order."""  #165 (line in Coconut source)

    @do  #167 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #168 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #168 (line in Coconut source)
        p = await from_(table(Person))  #169 (line in Coconut source)
        await orderBy([asc(p.Id),])  #170 (line in Coconut source)
        return pure(func(p))  #171 (line in Coconut source)


    return _coconut_tail_call_of(run)(select(query()))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_people)  #164 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def where_names(run: T.Any, cond: _coconut.typing.Callable[[T.Any], SqlExpr[bool]]) -> T.List[str]:  #176 (line in Coconut source)
    """The names of the people that something is true of."""  #177 (line in Coconut source)

    @do  #179 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #180 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #180 (line in Coconut source)
        p = await from_(table(Person))  #181 (line in Coconut source)
        await where_(cond(p))  #182 (line in Coconut source)
        await orderBy([asc(p.name),])  #183 (line in Coconut source)
        return pure(p.name)  #184 (line in Coconut source)


    return _coconut_tail_call_of(run)(select(query()))  #186 (line in Coconut source)


# Expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where_names)  #176 (line in Coconut source)


@pytest.mark.parametrize("cond, names", [  #192 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.name, "Ann"), ["Ann",]),  #193 (line in Coconut source)
    (lambda p: (_coconut_op_U21_U3d_U2e)(p.name, "Ann"), ["Bob", "Cy"]),  #194 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.age, nothing), ["Bob",]),  #195 (line in Coconut source)
    (lambda p: (_coconut_op_U21_U3d_U2e)(p.age, nothing), ["Ann", "Cy"]),  #196 (line in Coconut source)
    (lambda p: isNothing(p.age), ["Bob",]),  #197 (line in Coconut source)
    (lambda p: not_(isNothing(p.age)), ["Ann", "Cy"]),  #198 (line in Coconut source)
    (lambda p: (_coconut_op_U3e_U2e)(p.age, 10), ["Ann",]),  #199 (line in Coconut source)
    (lambda p: (_coconut_op_U26_U26_U2e)(((_coconut_op_U3e_U3d_U2e)(p.age, 10)), ((_coconut_op_U3c_U2e)(p.name, "B"))), ["Ann",]), (lambda p: (_coconut_op_U7c_U7c_U2e)(((_coconut_op_U3d_U3d_U2e)(p.  #200 (line in Coconut source)
    name, "Ann")), ((_coconut_op_U3d_U3d_U2e)(p.name, "Bob"))), ["Ann", "Bob"]),  #201 (line in Coconut source)
    (lambda p: (between)(p.age, (5, 20)), ["Cy",]),  #202 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.name, ["Ann", "Cy"]), ["Ann", "Cy"]),  #203 (line in Coconut source)
    (lambda p: (_coconut_op_U2f_U3c_U2d_U2e)(p.name, ["Ann", "Cy"]), ["Bob",]),  #204 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.name, []), []), (lambda p:  #205 (line in Coconut source)
    (notIn)(p.name, valList([])), ["Ann", "Bob", "Cy"]),  #206 (line in Coconut source)
    (lambda p: (_coconut_op_U3c_U2d_U2e)(p.Id, from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId")))), ["Ann", "Cy"]),  #207 (line in Coconut source)
    (lambda p: (in_)(p.Id, subList_select(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId"))))), ["Ann", "Cy"]),  #208 (line in Coconut source)
    (lambda p: (like)(p.name, "%n%"), ["Ann",]), (lambda p:  #209 (line in Coconut source)
    (like)(p.name, ((_coconut_op_U2b_U2b_U2e)(wild, "b"))), ["Bob",]), (lambda p:  #210 (line in Coconut source)
    (ilike)(p.name, "a%"), ["Ann",]),  #211 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.Id, bob), ["Bob",]),  #212 (line in Coconut source)
    (lambda p: (_coconut_op_U3d_U3d_U2e)(p.Id, valkey(Person, 3)), ["Cy",]), (lambda p: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U5e_U2e)(p,  #213 (line in Coconut source)
    P.name)), "Cy"), ["Cy",])])  #214 (line in Coconut source)
@_coconut_lazy_annotated  #216 (line in Coconut source)
def test_conditions(run: T.Any, cond: T.Any, names: T.List[str]) -> None:  #216 (line in Coconut source)
    assert where_names(run, cond) == names  #217 (line in Coconut source)



@pytest.mark.parametrize("func, results", [  #220 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), [Just(30), nothing, Just(10)]),  #221 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.Id) if TYPE_CHECKING else _coconut.operator.attrgetter("Id")), [ann, bob, cy]),  #222 (line in Coconut source)
    (lambda p: (_coconut_op_U2b_U2e)(p.age, 1), [Just(31), nothing, Just(11)]),  #223 (line in Coconut source)
    (lambda p: ((_coconut_op_U2a_U2e)(((_coconut_op_U2d_U2e)(p.  #224 (line in Coconut source)
        age, 1)), 2), (_coconut_op_U2f_U2e)(p.age, 4)),  #225 (line in Coconut source)
        [(Just(58), Just(7)), (nothing, nothing), (Just(18), Just(2))]),  #226 (line in Coconut source)
    (lambda p: (_coconut_op_U2b_U2b_U2e)(p.name, "!"), ["Ann!", "Bob!", "Cy!"]),  #228 (line in Coconut source)
    (lambda p: concat_([p.name, "-", p.name]), ["Ann-Ann", "Bob-Bob", "Cy-Cy"]), (  #229 (line in Coconut source)
        lambda p: (upper_(p.name), lower_(p.name), length_(p.name)),  #231 (line in Coconut source)
        [("ANN", "ann", 3), ("BOB", "bob", 3), ("CY", "cy", 2)]),  #232 (line in Coconut source)
    (lambda p: coalesceDefault([p.age,], 0), [30, 0, 10]),  #234 (line in Coconut source)
    (lambda p: coalesce([p.age, p.age]), [Just(30), nothing, Just(10)]), (  #235 (line in Coconut source)
        lambda p: case_([((_coconut_op_U3e_U3d_U2e)(p.age, 18), "adult"), ((_coconut_op_U3c_U2e)(p.age, 18), "child")], "?"),  #237 (line in Coconut source)
        ["adult", "?", "child"]),  #238 (line in Coconut source)
    (lambda p: case_([when_(isNothing(p.age), 0),], else_(1)), [1, 0, 1]),  #240 (line in Coconut source)
    (lambda p: just(p.name), [Just("Ann"), Just("Bob"), Just("Cy")]),  #241 (line in Coconut source)
    (lambda p: val(Just(3)), [Just(3),] * 3),  #242 (line in Coconut source)
    (lambda p: unsafeSqlFunction("substr", p.name, 1, 1, tp=str), ["A", "B", "C"]),  #243 (line in Coconut source)
    (lambda p: unsafeSqlCastAs("TEXT", p.Id, str), ["1", "2", "3"]),  #244 (line in Coconut source)
    (lambda _: (1, "a"), [(1, "a"),] * 3),  #245 (line in Coconut source)
    (lambda _: (), [(),] * 3),  #246 (line in Coconut source)
        (lambda p: ((p.name, 1), p),  #248 (line in Coconut source)
        [((x.name, 1), Entity(k, x)) for k, x in zip([ann, bob, cy], people)])])  #249 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
def test_results(run: T.Any, func: T.Any, results: T.List[T.Any]) -> None:  #252 (line in Coconut source)
    assert of_people(run, func) == results  #253 (line in Coconut source)



def test_expressions_are_not_bools(run: T.Any) -> None:  #256 (line in Coconut source)
    p_age: T.Any = val(3)  #257 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: bool((_coconut_op_U3e_U2e)(p_age, 2))), TypeError)  #258 (line in Coconut source)
    assert ((_coconut.isinstance)(  #259 (line in Coconut source)
        raised(lambda: run(select(from_(Person).__bind__(lambda p: where_(p.name == "Ann"))))),  #260 (line in Coconut source)
        TypeError))  #261 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: of_people(run, ((lambda _coconut_obj: _coconut_obj.height) if TYPE_CHECKING else _coconut.operator.attrgetter("height")))), AttributeError)  #263 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: of_people(run, lambda p: (_coconut_op_U3d_U3d_U2e)(p, 1))), Exception)  #264 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions_are_not_bools)  #256 (line in Coconut source)


@do  #270 (line in Coconut source)
@_coconut_lazy_annotated  #271 (line in Coconut source)
async def with_posts(join: T.Any) -> SqlQuery[T.Any]:  #271 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #272 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        if TYPE_CHECKING:  #272 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #272 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #272 (line in Coconut source)
            p = _coconut.unmatched  #272 (line in Coconut source)
            b = _coconut.unmatched  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #272 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_match_temp_0[0]  #272 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_0[1]  #272 (line in Coconut source)
        if _coconut_match_kwargs:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
        p = _coconut_match_set_name_p  #272 (line in Coconut source)
        b = _coconut_match_set_name_b  #272 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #272 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, b.authorId)  #273 (line in Coconut source)

    p, b = await from_(  #272 (line in Coconut source)
        (on)((join)(table(Person), table(BlogPost)), (_coconut_lambda_0)))  #273 (line in Coconut source)
    await orderBy([asc(p.name), asc(b.title)])  #275 (line in Coconut source)
    return pure((p.name, b.title))  #276 (line in Coconut source)



def test_joins(run: T.Any) -> None:  #279 (line in Coconut source)
    assert run(select(with_posts(innerJoin))) == [  #280 (line in Coconut source)
        ("Ann", "One"), ("Ann", "Two"), ("Cy", "Three")]  #281 (line in Coconut source)
    assert run(select(with_posts(leftJoin))) == [  #283 (line in Coconut source)
        ("Ann", Just("One")),  #284 (line in Coconut source)
        ("Ann", Just("Two")),  #285 (line in Coconut source)
        ("Bob", nothing),  #286 (line in Coconut source)
        ("Cy", Just("Three"))]  #287 (line in Coconut source)
    assert " RIGHT OUTER JOIN " in sql_of(run, with_posts(rightJoin)) and " FULL OUTER JOIN " in sql_of(run,  #289 (line in Coconut source)
        with_posts(fullOuterJoin))  #290 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((p.name, b.title)) for [p, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #293 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #292 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #292 (line in Coconut source)
                p = _coconut.unmatched  #293 (line in Coconut source)
                b = _coconut.unmatched  #293 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #292 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #292 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #292 (line in Coconut source)
            if _coconut_match_kwargs:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            p = _coconut_match_set_name_p  #292 (line in Coconut source)
            b = _coconut_match_set_name_b  #292 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
            return (p.name, b.title)  #293 (line in Coconut source)

    crossed = from_((crossJoin)(table(Person), table(BlogPost))).__fmap__(  #292 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((p.name, b.title)) for [p, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #293 (line in Coconut source)
    assert len(run(select(crossed))) == 9  #295 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(select(from_((innerJoin)(table(Person), table(BlogPost)))))), (  #296 (line in Coconut source)
        OnClauseWithoutMatchingJoinException))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joins)  #279 (line in Coconut source)


@do  #301 (line in Coconut source)
@_coconut_lazy_annotated  #302 (line in Coconut source)
async def followers() -> SqlQuery[T.Any]:  #302 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #303 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #303 (line in Coconut source)
            _coconut_match_set_name_f = _coconut.unmatched  #303 (line in Coconut source)
            p = _coconut.unmatched  #303 (line in Coconut source)
            f = _coconut.unmatched  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, f))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #303 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, f))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_match_temp_2[0]  #303 (line in Coconut source)
        _coconut_match_set_name_f = _coconut_match_temp_2[1]  #303 (line in Coconut source)
        if _coconut_match_kwargs:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, f))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        p = _coconut_match_set_name_p  #303 (line in Coconut source)
        f = _coconut_match_set_name_f  #303 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #303 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, f))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, f.follower)  #305 (line in Coconut source)

    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #303 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_set_name_f = _coconut.unmatched  #303 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #303 (line in Coconut source)
            f = _coconut.unmatched  #303 (line in Coconut source)
            q = _coconut.unmatched  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, f, q))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #303 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3)):  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, f, q))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        _coconut_match_set_name_f = _coconut_match_temp_3[1]  #303 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_match_temp_3[2]  #303 (line in Coconut source)
        if _coconut_match_kwargs:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, f, q))', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)
        f = _coconut_match_set_name_f  #303 (line in Coconut source)
        q = _coconut_match_set_name_q  #303 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #303 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, f, q))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(q.Id, f.followed)  #306 (line in Coconut source)

    p, f, q = await from_(  #303 (line in Coconut source)
        (on)((leftJoin)(  #306 (line in Coconut source)
        (on)((innerJoin)(table(Person), table(Follow)), (_coconut_lambda_2)),  #305 (line in Coconut source)
        table(Person)), (_coconut_lambda_3)))  #306 (line in Coconut source)
    await orderBy([asc(p.name),])  #308 (line in Coconut source)
    return pure((p.name, q))  #309 (line in Coconut source)



def test_three_tables(run: T.Any) -> None:  #312 (line in Coconut source)
    followed = Just(Entity(bob, people[1]))  #313 (line in Coconut source)
    assert run(select(followers())) == [("Ann", followed), ("Cy", followed)]  #314 (line in Coconut source)
    assert "JOIN person AS person2 ON person2.id = follow.followed" in sql_of(run,  #315 (line in Coconut source)
        followers())  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_three_tables)  #312 (line in Coconut source)


def test_several_froms(run: T.Any) -> None:  #320 (line in Coconut source)
    @do  #321 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #322 (line in Coconut source)
    async def pairs() -> SqlQuery[T.Any]:  #322 (line in Coconut source)
        p, q = await from_(Person), await from_(Person)  #323 (line in Coconut source)
        await where_((_coconut_op_U3c_U2e)(p.Id, q.Id))  #324 (line in Coconut source)
        return pure((p.name, q.name))  #325 (line in Coconut source)


    assert sorted(run(select(pairs()))) == [("Ann", "Bob"), ("Ann", "Cy"), ("Bob", "Cy")]  #327 (line in Coconut source)
    assert sql_of(run, pairs()) == (  #328 (line in Coconut source)
        "SELECT person.name, person2.name FROM person, person AS person2 WHERE person.id < person2.id")  #329 (line in Coconut source)


# Aggregates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_froms)  #320 (line in Coconut source)


@do  #336 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
async def scores(at_least: int) -> SqlQuery[T.Any]:  #337 (line in Coconut source)
    b = await from_(BlogPost)  #338 (line in Coconut source)
    await groupBy(b.authorId)  #339 (line in Coconut source)
    await having((_coconut_op_U3e_U3d_U2e)(countRows, at_least))  #340 (line in Coconut source)
    await orderBy([desc(b.authorId),])  #341 (line in Coconut source)
    return pure((  #342 (line in Coconut source)
            b.authorId,  #344 (line in Coconut source)
            countRows,  #345 (line in Coconut source)
            sum_(b.score),  #346 (line in Coconut source)
            min_(b.score),  #347 (line in Coconut source)
            max_(b.score),  #348 (line in Coconut source)
            avg_(b.score)))  #349 (line in Coconut source)



def test_aggregates(run: T.Any) -> None:  #354 (line in Coconut source)
    assert run(select(scores(1))) == [  #355 (line in Coconut source)
        (cy, 1, Just(3), Just(3), Just(3), Just(3.0)),  #356 (line in Coconut source)
        (ann, 2, Just(6), Just(1), Just(5), Just(3.0))]  #357 (line in Coconut source)
    assert [row[0] for row in run(select(scores(2)))] == [ann,]  #359 (line in Coconut source)
    totals = from_(BlogPost).__fmap__(lambda b: (count(b.Id), countDistinct(b.authorId)))  #360 (line in Coconut source)
    assert run(select(totals)) == [(3, 2),]  #361 (line in Coconut source)
    none = from_(BlogPost).__bind__(  #362 (line in Coconut source)
        lambda b: where_((_coconut_op_U3e_U2e)(b.score, 100)).__fmap__(const(sum_(b.score))))  #363 (line in Coconut source)
    assert run(selectOne(none)) == Just(nothing)  #365 (line in Coconut source)
    by_row = from_(Person).__bind__(lambda p: groupBy(p).__fmap__(const(p.name)))  #366 (line in Coconut source)
    assert "GROUP BY person.id" in sql_of(run, by_row)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aggregates)  #354 (line in Coconut source)


def test_limits(run: T.Any) -> None:  #370 (line in Coconut source)
    ordered = from_(Person).__bind__(  #371 (line in Coconut source)
        lambda p: orderBy([desc(p.name),]).__fmap__(const(p.name)))  #372 (line in Coconut source)
    page = ordered.__bind__(lambda name: ((seqM)(limit(1), offset(1))).__fmap__(const(name)))  #374 (line in Coconut source)
    assert (run(select(page)), run(selectOne(ordered))) == (["Bob",], Just("Cy"))  #375 (line in Coconut source)
    authors = distinct(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId"))))  #376 (line in Coconut source)
    assert sorted(run(select(authors))) == [ann, cy]  #377 (line in Coconut source)


# Subqueries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_limits)  #370 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def posts_of(p: T.Any) -> SqlQuery[T.Any]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(from_(BlogPost).__bind__)(  #383 (line in Coconut source)
        lambda b: where_((_coconut_op_U3d_U3d_U2e)(b.authorId, p.Id)).__fmap__(const(b)))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posts_of)  #383 (line in Coconut source)


def test_subqueries(run: T.Any) -> None:  #388 (line in Coconut source)
    assert of_people(run, lambda p: subSelectCount(posts_of(p))) == [2, 0, 1]  #389 (line in Coconut source)
    best = lambda p: posts_of(p).__bind__(  #390 (line in Coconut source)
        lambda b: orderBy([desc(b.score),]).__fmap__(const(b.title)))  #391 (line in Coconut source)
    assert of_people(run, lambda p: subSelect(best(p))) == [  #393 (line in Coconut source)
        Just("Two"), nothing, Just("Three")]  #394 (line in Coconut source)
    assert of_people(run, lambda p: subSelectUnsafe(posts_of(p).__fmap__(const(countRows)))) == [  #396 (line in Coconut source)
        2, 0, 1]  #397 (line in Coconut source)
    assert where_names(run, lambda p: exists(posts_of(p))) == ["Ann", "Cy"]  #399 (line in Coconut source)
    assert where_names(run, lambda p: notExists(posts_of(p))) == ["Bob",]  #400 (line in Coconut source)
    # a subquery of the same table has another name for it
    same_age = lambda p: exists(  #402 (line in Coconut source)
        from_(Person).__bind__(lambda q: where_((_coconut_op_U3e_U2e)(q.Id, p.Id), isNothing(q.age))))  #403 (line in Coconut source)
    assert where_names(run, same_age) == ["Ann",]  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_subqueries)  #388 (line in Coconut source)


def test_queries_as_tables(run: T.Any) -> None:  #408 (line in Coconut source)
    @do  #409 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #410 (line in Coconut source)
    async def busy() -> SqlQuery[T.Any]:  #410 (line in Coconut source)
        author, n, *_ = await from_(scores(1))  #411 (line in Coconut source)
        p = await from_(Person)  #412 (line in Coconut source)
        await where_((_coconut_op_U3d_U3d_U2e)(p.Id, author), (_coconut_op_U3e_U2e)(n, 1))  #413 (line in Coconut source)
        return pure((p, (_coconut_op_U2a_U2e)(n, 10)))  #414 (line in Coconut source)


    assert run(select(busy())) == [(Entity(ann, people[0]), 20),]  #416 (line in Coconut source)

    @do  #418 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #419 (line in Coconut source)
    async def whole_rows() -> SqlQuery[T.Any]:  #419 (line in Coconut source)
        p, (b, one) = await from_(with_rows())  #420 (line in Coconut source)
        await where_((_coconut_op_U3e_U2e)(b.score, 1))  #421 (line in Coconut source)
        return pure((p.name, b, one))  #422 (line in Coconut source)


    assert run(select(whole_rows())) == [  #424 (line in Coconut source)
        ("Cy", Just(Entity(Key(BlogPost, 3), posts[2])), 1),]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries_as_tables)  #408 (line in Coconut source)


@do  #429 (line in Coconut source)
@_coconut_lazy_annotated  #430 (line in Coconut source)
async def with_rows() -> SqlQuery[T.Any]:  #430 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #431 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #431 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #431 (line in Coconut source)
            p = _coconut.unmatched  #431 (line in Coconut source)
            b = _coconut.unmatched  #431 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #431 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_match_temp_4[0]  #431 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #431 (line in Coconut source)
        if _coconut_match_kwargs:  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, b))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
        p = _coconut_match_set_name_p  #431 (line in Coconut source)
        b = _coconut_match_set_name_b  #431 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #431 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #431 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(p.Id, b.authorId)  #434 (line in Coconut source)

    p, b = await from_(  #431 (line in Coconut source)
        (on)(  #434 (line in Coconut source)
        (leftJoin)(table(Person), table(BlogPost)), (_coconut_lambda_4)))  #433 (line in Coconut source)
    await where_((_coconut_op_U21_U3d_U2e)(p.name, "Ann"))  #436 (line in Coconut source)
    return pure((p, (b, val(1))))  #437 (line in Coconut source)



def test_set_operations(run: T.Any) -> None:  #440 (line in Coconut source)
    names, titles = from_(Person).__fmap__(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))), from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.title) if TYPE_CHECKING else _coconut.operator.attrgetter("title")))  #441 (line in Coconut source)
    first = names.__bind__(  #442 (line in Coconut source)
        lambda name: orderBy([asc(name),]).__bind__(lambda _: limit(1)).__fmap__(const(name)))  #443 (line in Coconut source)
    rows = lambda q: sorted(run(select(from_(q))))  #445 (line in Coconut source)
    assert rows((union_)(names, titles)) == ["Ann", "Bob", "Cy", "One", "Three", "Two"]  #446 (line in Coconut source)
    assert rows((unionAll_)(names, first)) == ["Ann", "Ann", "Bob", "Cy"]  #447 (line in Coconut source)
    assert rows((except_)(names, first)) == ["Bob", "Cy"]  #448 (line in Coconut source)
    assert rows((intersect_)(names, first)) == ["Ann",]  #449 (line in Coconut source)
    assert rows((except_)(((unionAll_)(names, names)), first)) == ["Bob", "Cy"]  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_operations)  #440 (line in Coconut source)


def test_with(run: T.Any) -> None:  #453 (line in Coconut source)
    @do  #454 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #455 (line in Coconut source)
    async def twice() -> SqlQuery[T.Any]:  #455 (line in Coconut source)
        writers = await with_(distinct(from_(BlogPost).__fmap__(((lambda _coconut_obj: _coconut_obj.authorId) if TYPE_CHECKING else _coconut.operator.attrgetter("authorId")))))  #456 (line in Coconut source)
        a, b = await from_((crossJoin)(writers, writers))  #457 (line in Coconut source)
        await where_((_coconut_op_U3c_U2e)(a, b))  #458 (line in Coconut source)
        return pure((a, b))  #459 (line in Coconut source)


    assert run(select(twice())) == [(ann, cy),]  #461 (line in Coconut source)

    @do  #463 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SqlQuery": lambda: not TYPE_CHECKING and SqlQuery, "T": lambda: not TYPE_CHECKING and T})  #464 (line in Coconut source)
    async def countdown() -> SqlQuery[T.Any]:  #464 (line in Coconut source)
        numbers = await withRecursive(  #465 (line in Coconut source)
            pure(val(3)),  #466 (line in Coconut source)
            unionAll_,  #467 (line in Coconut source)
            lambda xs: from_(xs).__bind__(lambda x: where_((_coconut_op_U3e_U2e)(x, 0)).__fmap__(const((_coconut_op_U2d_U2e)(x, 1)))))  #468 (line in Coconut source)
        return from_(numbers)  #470 (line in Coconut source)


    assert run(select(countdown())) == [3, 2, 1, 0]  #472 (line in Coconut source)


# Changes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with)  #453 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def all_of(model: type) -> SqlPersistT[T.Any]:  #478 (line in Coconut source)
    in_order = from_(model).__bind__(lambda x: orderBy([asc(x.Id),]).__fmap__(const(x)))  #479 (line in Coconut source)
    return _coconut_tail_call_of(select(in_order).__fmap__)(lambda rows: [row.entityVal for row in rows])  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_of)  #478 (line in Coconut source)


def test_update(run: T.Any) -> None:  #483 (line in Coconut source)
    changes = lambda p: (seqM)(set_(p, [(_coconut_op_U3d_U2e)(P.name, ((_coconut_op_U2b_U2b_U2e)(p.name, "a"))), (_coconut_op_U2b_U3d_U2e)(P.age, 1)]), where_((_coconut_op_U3e_U2e)(  #484 (line in Coconut source)
        p.age, 10)))  #485 (line in Coconut source)
    assert run((seqM)(update(Person, changes), all_of(Person))) == [  #487 (line in Coconut source)
        Person("Anna", Just(31)), *people[1:]]  #488 (line in Coconut source)
    assert run(updateCount(Person, lambda p: set_(p, [(_coconut_op_U2d_U3d_U2e)(P.age, 1),]))) == 3  #490 (line in Coconut source)
    from_posts = lambda b: set_(  #491 (line in Coconut source)
        b, [(_coconut_op_U3d_U2e)(B.score, subSelectUnsafe(from_(Person).__fmap__(const(countRows)))),])  #492 (line in Coconut source)
    assert ({  #494 (line in Coconut source)
            post.score  #496 (line in Coconut source)
            for post in run((seqM)(update(BlogPost, from_posts), all_of(BlogPost)))}  #497 (line in Coconut source)
        == {3})  #499 (line in Coconut source)
    assert ((_coconut.isinstance)(  #501 (line in Coconut source)
        raised(lambda: run(update(Person, lambda p: where_((_coconut_op_U3e_U2e)(p.age, 1))))),  #502 (line in Coconut source)
        ValueError))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_update)  #483 (line in Coconut source)


def test_delete(run: T.Any) -> None:  #507 (line in Coconut source)
    low = from_(BlogPost).__bind__(lambda b: where_((_coconut_op_U3c_U2e)(b.score, 4)))  #508 (line in Coconut source)
    assert run((seqM)(delete(low), all_of(BlogPost))) == [posts[1],]  #509 (line in Coconut source)
    assert run(deleteCount(low)) == 2  #510 (line in Coconut source)
    assert run(deleteCount(from_(BlogPost))) == 3  #511 (line in Coconut source)
    unread = from_(BlogPost).__bind__(  #512 (line in Coconut source)
        lambda b: where_(  #513 (line in Coconut source)
            notExists(from_(Follow).__bind__(lambda f: where_((_coconut_op_U3d_U3d_U2e)(f.follower, b.authorId))))))  #514 (line in Coconut source)
    assert run(deleteCount(unread)) == 0  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_delete)  #507 (line in Coconut source)


def test_insert_select(run: T.Any) -> None:  #520 (line in Coconut source)
    new = from_(Person).__bind__(  #521 (line in Coconut source)
        lambda p: where_((_coconut_op_U21_U3d_U2e)(p.name, "Bob")).__fmap__(const((p.name, p.Id, 0))))  #522 (line in Coconut source)
    assert run((seqM)(insertSelect(BlogPost, new), all_of(BlogPost)))[3:] == [  #524 (line in Coconut source)
        BlogPost("Ann", ann, 0), BlogPost("Cy", cy, 0)]  #525 (line in Coconut source)
    assert run(insertSelectCount(BlogPost, new)) == 2  #527 (line in Coconut source)
    assert ((_coconut.isinstance)(  #528 (line in Coconut source)
        raised(lambda: run(insertSelect(BlogPost, from_(Follow)))), ValueError))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insert_select)  #520 (line in Coconut source)


def test_rendering(run: T.Any) -> None:  #533 (line in Coconut source)
    query = from_(Person).__bind__(  #534 (line in Coconut source)
        lambda p: where_((_coconut_op_U3d_U3d_U2e)(p.name, "Ann"), (_coconut_op_U7c_U7c_U2e)(((_coconut_op_U3e_U2e)(p.age, 1)), isNothing(p.age))))  #535 (line in Coconut source)
    assert run(renderQuerySelect(query)) == (  #537 (line in Coconut source)
        'SELECT NULL FROM "person" WHERE ("person"."name" = ?) AND (("person"."age" > ?) OR ("person"."age" IS NULL))',  #538 (line in Coconut source)
        [PersistText("Ann"), PersistInt64(1)])  #539 (line in Coconut source)
    assert run(renderQueryDelete(query))[0].startswith(  #541 (line in Coconut source)
        'DELETE FROM "person" WHERE ("person"."name" = ?) AND ')  #542 (line in Coconut source)
    assert run(renderQueryUpdate(Person, lambda p: set_(p, [(_coconut_op_U2b_U3d_U2e)(P.age, 1),]))) == (  #544 (line in Coconut source)
        'UPDATE "person" SET "age" = "age" + ?', [PersistInt64(1),])  #545 (line in Coconut source)
    inserted = run(  #547 (line in Coconut source)
        renderQueryInsertInto(BlogPost, from_(Person).__fmap__(lambda p: (p.name, p.Id, 0)))  #548 (line in Coconut source)
        )[0]  #549 (line in Coconut source)
    assert inserted.startswith(  #550 (line in Coconut source)
        'INSERT INTO "blog_post"("title", "author_id", "score") SELECT "person"."name"')  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering)  #533 (line in Coconut source)


def test_source(run: T.Any) -> None:  #555 (line in Coconut source)
    assert run(runConduit((_coconut_op_U2e_U7c)(selectSource(from_(Person).__fmap__(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")))), sinkList))) == [  #556 (line in Coconut source)
        "Ann", "Bob", "Cy"]  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_source)  #555 (line in Coconut source)


def test_experimental() -> None:  #561 (line in Coconut source)
    assert Experimental.select is select, TYPE_CHECKING or _coconut_assert_msg('Experimental.select is select', 'Experimental.select', Experimental.select, 'select', select)  #562 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_experimental)  #561 (line in Coconut source)
