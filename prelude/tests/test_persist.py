#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffb41714

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_persist.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Persist and Database.Persist.Sqlite."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import sqlite3  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from fractions import Fraction  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import sequence  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Conduit import runConduit  #13 (line in Coconut source)
from prelude.Conduit import sinkList  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #15 (line in Coconut source)
from prelude.Control.Lens import set_  #16 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #17 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #18 (line in Coconut source)
from prelude.Data.Aeson import encode  #18 (line in Coconut source)
from prelude.Data.Monoid import Sum  #19 (line in Coconut source)
from prelude.Data.Time import Day  #20 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #20 (line in Coconut source)
from prelude.Data.Time import UTCTime  #20 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #20 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #20 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDouble  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  #21 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #21 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3d_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U21_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3e_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3e_U3d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3c_U2d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2f_U3c_U2d_U2e  #28 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U7c_U7c_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2b_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2d_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2a_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import _coconut_op_U2f_U3d_U2e  #38 (line in Coconut source)
from prelude.Database.Persist.Types import Asc  #46 (line in Coconut source)
from prelude.Database.Persist.Types import Cascade  #46 (line in Coconut source)
from prelude.Database.Persist.Types import Desc  #46 (line in Coconut source)
from prelude.Database.Persist.Types import LimitTo  #46 (line in Coconut source)
from prelude.Database.Persist.Types import OffsetBy  #46 (line in Coconut source)
from prelude.Database.Persist.Types import SetNull  #46 (line in Coconut source)
from prelude.Text.Show import show  #47 (line in Coconut source)
from prelude.tests.databases import on_new_database  # NOQA (a fixture)  #48 (line in Coconut source)
from prelude.tests.helpers import raised  #49 (line in Coconut source)
from prelude.Database.Persist.Sqlite import count  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import belongsTo  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import belongsToJust  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkForeignKeys  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkUnique  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import checkUniqueUpdateable  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import ConnectionPool  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import delete  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import deleteBy  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import deleteWhereCount  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import derivePersistField  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Entity  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entity  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entityDef  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import entityFields  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import exists  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import existsBy  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import fieldLens  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import ForeignKeyViolation  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import fromPersistValue  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import get  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getBy  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getJust  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import getMany  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insert  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insert_  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertBy  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertEntity  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertEntityMany  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertKey  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertMany  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertMany_  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertRecord  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import insertUnique  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Key  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import migrate  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import migrateModels  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import mkSqliteConnectionInfo  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import onlyUnique  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import OnlyUniqueException  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import PersistForeignConstraintUnmet  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import PersistUnsafeMigrationException  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import putMany  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawExecute  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawExecuteCount  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawQuery  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import rawSql  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import replace  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import replaceUnique  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import repsert  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import repsertMany  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import retryOnBusy  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runMigrationSilent  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runMigrationUnsafeQuiet  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlConn  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqliteInfo  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlPool  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlPoolWithIsolation  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectFirst  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectKeysList  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectList  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import selectSource  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Serializable  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import setConnLogFunc  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import Single  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import SqlPersistT  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import sqlType  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import toDatabaseName  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import toPersistValue  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import transactionSave  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import transactionUndo  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import unique  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import updateGet  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import updateWhereCount  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import upsert  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import waitForDatabase  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import withSqliteConnInfo  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import withSqlitePool  #50 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green]], ...]]'  #133 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #133 (line in Coconut source)
    else:  #133 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green')  #133 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #133 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ()  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ()  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)



if TYPE_CHECKING:  #133 (line in Coconut source)
    Color = Red | Green  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green)  #133 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #133 (line in Coconut source)
    Color = _coconut_union_Color  #133 (line in Coconut source)

class Address(_coconut.NamedTuple("Address", [("street", 'str'), ("number", 'int')])):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('street', 'number')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        street: str  #138 (line in Coconut source)
        number: int  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, number,) = _coconut.data_field_getters(2)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'number'))  #138 (line in Coconut source)


@entity(unique=[("name",),])  #141 (line in Coconut source)
class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'Maybe[int]'), ("score", 'float')])):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('name', 'age', 'score')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        name: str  #142 (line in Coconut source)
        age: Maybe[int]  #142 (line in Coconut source)
        score: float  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, score,) = _coconut.data_field_getters(3)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    def __new__(cls, name: str, age: Maybe[int], score: float=0.0):  #142 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, age, score))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #142 (line in Coconut source)
        _field_defaults = {"score": __new__.__defaults__[0]}  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'score'))  #142 (line in Coconut source)


@entity(onDelete={"author": Cascade(), "editor": SetNull()})  #145 (line in Coconut source)
class BlogPost(_coconut.NamedTuple("BlogPost", [("title", 'str'), ("author", 'Key[Person]'), ("editor", 'Maybe[Key[Person]]')])):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('title', 'author', 'editor')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        title: str  #146 (line in Coconut source)
        author: Key[Person]  #146 (line in Coconut source)
        editor: Maybe[Key[Person]]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, author, editor,) = _coconut.data_field_getters(3)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    def __new__(cls, title: str, author: Key[Person], editor: Maybe[Key[Person]]=nothing):  #146 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, author, editor))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #146 (line in Coconut source)
        _field_defaults = {"editor": __new__.__defaults__[0]}  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'author', 'editor'))  #146 (line in Coconut source)


@entity(primary=["course", "student"])  #149 (line in Coconut source)
class Grade(_coconut.NamedTuple("Grade", [("course", 'str'), ("student", 'int'), ("mark", 'float')])):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('course', 'student', 'mark')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        course: str  #150 (line in Coconut source)
        student: int  #150 (line in Coconut source)
        mark: float  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (course, student, mark,) = _coconut.data_field_getters(3)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('course', 'student', 'mark'))  #150 (line in Coconut source)


@entity(primary=["code",], table="countries", columns={"code": "iso"})  #153 (line in Coconut source)
class Country(_coconut.NamedTuple("Country", [("code", 'str'), ("title", 'str')])):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('code', 'title')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        code: str  #154 (line in Coconut source)
        title: str  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, title,) = _coconut.data_field_getters(2)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'title'))  #154 (line in Coconut source)


class Everything(_coconut.NamedTuple("Everything", [("flag", 'bool'), ("day", 'Day'), ("color", 'Color'), ("home", 'Address'), ("tags", 'T.List[str]'), ("counts", 'T.Dict[str, int]'), ("total", 'Sum[int]'), ("raw", 'bytes'), ("text", '_coconut.typing.Optional[str]')])):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('flag', 'day', 'color', 'home', 'tags', 'counts', 'total', 'raw', 'text')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        flag: bool  #157 (line in Coconut source)
        day: Day  #157 (line in Coconut source)
        color: Color  #157 (line in Coconut source)
        home: Address  #157 (line in Coconut source)
        tags: T.List[str]  #157 (line in Coconut source)
        counts: T.Dict[str, int]  #157 (line in Coconut source)
        total: Sum[int]  #157 (line in Coconut source)
        raw: bytes  #157 (line in Coconut source)
        text: _coconut.typing.Optional[str]  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flag, day, color, home, tags, counts, total, raw, text,) = _coconut.data_field_getters(9)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flag', 'day', 'color', 'home', 'tags', 'counts', 'total', 'raw', 'text'))  #157 (line in Coconut source)


P = entityFields(Person)  #170 (line in Coconut source)
B = entityFields(BlogPost)  #171 (line in Coconut source)
G = entityFields(Grade)  #172 (line in Coconut source)
MODELS = [Person, BlogPost, Grade, Country, Everything]  #173 (line in Coconut source)
ann, bob, cy = (  #174 (line in Coconut source)
    Person("Ann", Just(30), 1.5),  #175 (line in Coconut source)
    Person("Bob", nothing, 2.5),  #176 (line in Coconut source)
    Person("Cy", Just(10), 3.5))  #177 (line in Coconut source)


@pytest.fixture  #181 (line in Coconut source)
def run(on_new_database: T.Any) -> T.Any:  #182 (line in Coconut source)
    """What runs an action on a new database that has all of the tables."""  #183 (line in Coconut source)

    @_coconut_tco  #185 (line in Coconut source)
    def running(action: SqlPersistT[T.Any], *setup: SqlPersistT[T.Any]) -> T.Any:  #185 (line in Coconut source)
        migration: SqlPersistT[T.Any] = runMigrationSilent(migrateModels(MODELS))  #186 (line in Coconut source)
        before: SqlPersistT[T.Any] = reduce(  #187 (line in Coconut source)
            lambda m, step: m.__bind__(lambda _: step), setup, migration)  #188 (line in Coconut source)
        return _coconut_tail_call_of(on_new_database)(before.__bind__(lambda _: action))  #190 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(running, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #185 (line in Coconut source)


    return running  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #181 (line in Coconut source)


people: SqlPersistT[Unit] = insertMany_([ann, bob, cy])  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #201 (line in Coconut source)
    MaybeInt = _coconut.TypeAliasType("MaybeInt", 'Maybe[int]')  # type: _coconut.typing.TypeAlias  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    MaybeInt = _coconut_type_alias('MaybeInt', 'Maybe[int]', _coconut.globals())  #201 (line in Coconut source)

if TYPE_CHECKING:  #202 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #202 (line in Coconut source)

if TYPE_CHECKING:  #203 (line in Coconut source)
    Ints = _coconut.TypeAliasType("Ints", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    Ints = _coconut_type_alias('Ints', 'T.List[int]', _coconut.globals())  #203 (line in Coconut source)



_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #206 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #206 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #206 (line in Coconut source)
_coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #206 (line in Coconut source)
@pytest.mark.parametrize("tp, x", [  #206 (line in Coconut source)
    (int, 3),  #207 (line in Coconut source)
    (float, 2.5),  #208 (line in Coconut source)
    (str, "é"),  #209 (line in Coconut source)
    (bytes, b"\x00\xff"),  #210 (line in Coconut source)
    (bool, True),  #211 (line in Coconut source)
    (Fraction, Fraction(2, 3)),  #212 (line in Coconut source)
    (Color, Green()), (Address, Address("Main St", 3)), (Sum[int], Sum(4)),  #213 (line in Coconut source)
    (MaybeInt, Just(3)),  #214 (line in Coconut source)
    (MaybeInt, nothing),  #215 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_0], None), (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_1]  #216 (line in Coconut source)
    , 3),  #217 (line in Coconut source)
    (Pair, (1, "a")),  #218 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_2], 3), (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_3]  #219 (line in Coconut source)
    , "b"),  #220 (line in Coconut source)
    (Ints, [1, 2]),  #221 (line in Coconut source)
    (T.Dict[str, int], {"a": 1}),  #222 (line in Coconut source)
    (TimeOfDay, TimeOfDay(12, 30, 15)),  #223 (line in Coconut source)
    (UTCTime, UTCTime(fromGregorian(2024, 2, 29), secondsToDiffTime(3600))),  #224 (line in Coconut source)
    (Key[Person], Key(Person, 3)), (Key[Grade], Key(Grade, ("math", 2)))])  #225 (line in Coconut source)
def test_values(tp: T.Any, x: T.Any) -> None:  #227 (line in Coconut source)
    assert fromPersistValue(tp, toPersistValue(x)) == Right(x)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #206 (line in Coconut source)


def test_wrong_values() -> None:  #231 (line in Coconut source)
    assert [(isinstance)(fromPersistValue(tp, x), Left) for tp, x in [  #232 (line in Coconut source)
        (int, PersistText("a")),  #233 (line in Coconut source)
        (int, PersistNull()),  #234 (line in Coconut source)
        (int, PersistDouble(1.5)),  #235 (line in Coconut source)
        (str, PersistNull()),  #236 (line in Coconut source)
        (Color, PersistText("Blue")),  #237 (line in Coconut source)
        (Ints, PersistText("[")),  #238 (line in Coconut source)
        (Key[Grade], PersistInt64(1))]] == [True,  #239 (line in Coconut source)
        ] * 7  #240 (line in Coconut source)
    assert (  #241 (line in Coconut source)
        "expected integer from database"  #242 (line in Coconut source)
        in T.cast(T.Any, fromPersistValue(int, PersistText("a"))).x)  #243 (line in Coconut source)
    # what SQLite gives for a bool or a float
    assert [fromPersistValue(bool, PersistInt64(1)), fromPersistValue(float, PersistInt64(1))] == [  #246 (line in Coconut source)
        Right(True), Right(1.0)]  #247 (line in Coconut source)
    parse = persistParser(MaybeInt)  #249 (line in Coconut source)
    assert [parse(PersistNull()), parse(PersistInt64(1))] == [  #250 (line in Coconut source)
        Right(nothing), Right(Just(1))]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_values)  #231 (line in Coconut source)


def test_sql_types() -> None:  #255 (line in Coconut source)
    assert [str(show(sqlType(tp))) for tp in (int, str, bool, float, bytes, MaybeInt, Key[Person], Ints)] == [  #256 (line in Coconut source)
        "SqlInt64",  #257 (line in Coconut source)
        "SqlString",  #258 (line in Coconut source)
        "SqlBool",  #259 (line in Coconut source)
        "SqlReal",  #260 (line in Coconut source)
        "SqlBlob",  #261 (line in Coconut source)
        "SqlInt64",  #262 (line in Coconut source)
        "SqlInt64",  #263 (line in Coconut source)
        "SqlString"]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sql_types)  #255 (line in Coconut source)


@derivePersistField  #268 (line in Coconut source)
class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('x', 'y')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        x: int  #269 (line in Coconut source)
        y: int  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #269 (line in Coconut source)


def test_derived() -> None:  #272 (line in Coconut source)
    assert toPersistValue(Point(1, 2)) == PersistText("Point 1 2")  #273 (line in Coconut source)
    assert fromPersistValue(Point, PersistText("Point 1 2")) == Right(Point(1, 2))  #274 (line in Coconut source)
    assert (isinstance)(fromPersistValue(Point, PersistText("Point 1")), Left)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derived)  #272 (line in Coconut source)


def test_every_kind_of_column(run: T.Any) -> None:  #278 (line in Coconut source)
    row = Everything(  #279 (line in Coconut source)
        True,  #280 (line in Coconut source)
        fromGregorian(2024, 2, 29),  #281 (line in Coconut source)
        Red(),  #282 (line in Coconut source)
        Address("A", 1),  #283 (line in Coconut source)
        ["x", "y"],  #284 (line in Coconut source)
        {"a": 1},  #285 (line in Coconut source)
        Sum(3),  #286 (line in Coconut source)
        b"\x01",  #287 (line in Coconut source)
        None)  #288 (line in Coconut source)
    assert run(insert(row).__bind__(get)) == Just(row)  #290 (line in Coconut source)


# Entities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_every_kind_of_column)  #278 (line in Coconut source)


def test_definitions() -> None:  #296 (line in Coconut source)
    definition = entityDef(BlogPost)  #297 (line in Coconut source)
    assert (definition.entityDB, [field.fieldDB for field in definition.entityFields]) == (  #298 (line in Coconut source)
        "blog_post", ["title", "author", "editor"])  #299 (line in Coconut source)
    assert [field.fieldReference for field in definition.entityFields] == [  #301 (line in Coconut source)
        nothing, Just(Person), Just(Person)]  #302 (line in Coconut source)
    assert [show(P.age), show(P.Id), show(Key(Person, 1)), show(Just(Key(Grade, ("a", 1))))] == [  #304 (line in Coconut source)
        "PersonAge", "PersonId", "PersonKey 1", 'Just (GradeKey ("a",1))']  #305 (line in Coconut source)
    assert (isinstance)(raised(lambda: P.height), AttributeError)  #307 (line in Coconut source)
    assert (isinstance)(raised(lambda: entity(unique=[("nme",),])(Person)), TypeError)  #308 (line in Coconut source)
    assert toDatabaseName("BlogPostID") == "blog_post_i_d"  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definitions)  #296 (line in Coconut source)


def test_entity_json() -> None:  #312 (line in Coconut source)
    row = Entity(Key(Person, 1), ann)  #313 (line in Coconut source)
    assert encode(row) == b'{"id":1,"name":"Ann","age":30,"score":1.5}'  #314 (line in Coconut source)
    assert eitherDecode(Entity[Person], encode(row)) == Right(row)  #315 (line in Coconut source)
    assert (isinstance)(eitherDecode(Entity[Person], b'{"name":"Ann"}'), Left)  #316 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_entity_json)  #312 (line in Coconut source)


@pytest.mark.parametrize("filters, names", [  #322 (line in Coconut source)
    ([], ["Ann", "Bob", "Cy"]),  #323 (line in Coconut source)
    ([(_coconut_op_U3d_U3d_U2e)(P.age, Just(30)),], ["Ann",]), ([(_coconut_op_U3d_U3d_U2e)(  #324 (line in Coconut source)
    P.age, nothing),], ["Bob",]), ([(_coconut_op_U21_U3d_U2e)(  #325 (line in Coconut source)
    P.age, nothing),], ["Ann", "Cy"]),  #326 (line in Coconut source)
    ([(_coconut_op_U21_U3d_U2e)(P.age, Just(30)),], ["Bob", "Cy"]),  #327 (line in Coconut source)
    ([(_coconut_op_U3e_U2e)(P.age, Just(10)),], ["Ann",]), ([(_coconut_op_U3e_U3d_U2e)(  #328 (line in Coconut source)
    P.age, Just(10)), (_coconut_op_U3c_U2e)(P.age, Just(30))], ["Cy",]), ([(_coconut_op_U3c_U3d_U2e)(  #329 (line in Coconut source)
    P.age, Just(30)),], ["Ann", "Cy"]),  #330 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.name, ["Ann", "Cy", "Di"]),], ["Ann", "Cy"]),  #331 (line in Coconut source)
    ([(_coconut_op_U2f_U3c_U2d_U2e)(P.name, ["Ann", "Cy"]),], ["Bob",]), ([(_coconut_op_U3c_U2d_U2e)(  #332 (line in Coconut source)
    P.name, []),], []), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #333 (line in Coconut source)
    P.name, []),], ["Ann", "Bob", "Cy"]),  #334 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.age, [Just(30), nothing]),], ["Ann", "Bob"]),  #335 (line in Coconut source)
    ([(_coconut_op_U2f_U3c_U2d_U2e)(P.age, [Just(30), nothing]),], ["Cy",]), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #336 (line in Coconut source)
    P.age, [Just(30),]),], ["Bob", "Cy"]),  #337 (line in Coconut source)
    ([(_coconut_op_U3c_U2d_U2e)(P.age, [nothing,]),], ["Bob",]), ([(_coconut_op_U2f_U3c_U2d_U2e)(  #338 (line in Coconut source)
    P.age, [nothing,]),], ["Ann", "Cy"]),  #339 (line in Coconut source)
    ((_coconut_op_U7c_U7c_U2e)([(_coconut_op_U3d_U3d_U2e)(P.name, "Ann"),], [(_coconut_op_U3d_U3d_U2e)(P.name, "Bob"),]), ["Ann", "Bob"]),  #340 (line in Coconut source)
    ((_coconut_op_U7c_U7c_U2e)([(_coconut_op_U3d_U3d_U2e)(P.name, "Ann"),], [(_coconut_op_U3d_U3d_U2e)(P.age, nothing), (_coconut_op_U3e_U2e)(P.score, 5.0)]), ["Ann",]), ([(_coconut_op_U3e_U2e)(  #341 (line in Coconut source)
    P.Id, Key(Person, 1)),], ["Bob", "Cy"])])  #342 (line in Coconut source)
def test_filters(run: T.Any, filters: T.Any, names: T.List[str]) -> None:  #344 (line in Coconut source)
    rows, n, there = run(_query(filters), people)  #345 (line in Coconut source)
    assert ([row.entityVal.name for row in rows], n, there) == (  #346 (line in Coconut source)
        names, len(names), bool(names))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #322 (line in Coconut source)


@do  #351 (line in Coconut source)
async def _query(filters: T.Any) -> SqlPersistT[(_coconut.typing.Tuple[T.List[Entity[Person]], int, bool])]:  #352 (line in Coconut source)
    rows = await selectList(Person, filters, [Asc(P.name),])  #353 (line in Coconut source)
    n = await count(Person, filters)  #354 (line in Coconut source)
    there = await exists(Person, filters)  #355 (line in Coconut source)
    return pure((rows, n, there))  #356 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #351 (line in Coconut source)


@pytest.mark.parametrize("opts, names", [  #359 (line in Coconut source)
    ([Desc(P.name),], ["Cy", "Bob", "Ann"]),  #360 (line in Coconut source)
    ([Asc(P.score),], ["Ann", "Bob", "Cy"]),  #361 (line in Coconut source)
    ([Desc(P.name), LimitTo(2)], ["Cy", "Bob"]),  #362 (line in Coconut source)
    ([Asc(P.name), OffsetBy(1)], ["Bob", "Cy"]),  #363 (line in Coconut source)
    ([Asc(P.name), LimitTo(1), OffsetBy(1)], ["Bob",])])  #364 (line in Coconut source)
def test_options(run: T.Any, opts: T.Any, names: T.List[str]) -> None:  #366 (line in Coconut source)
    assert (  #367 (line in Coconut source)
        [row.entityVal.name for row in run(selectList(Person, [], opts), people)]  #368 (line in Coconut source)
        == names)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #359 (line in Coconut source)


def test_other_selects(run: T.Any) -> None:  #373 (line in Coconut source)
    assert run(selectFirst(Person, [(_coconut_op_U3d_U3d_U2e)(P.name, "Bob"),], []), people) == Just(  #374 (line in Coconut source)
        Entity(Key(Person, 2), bob))  #375 (line in Coconut source)
    assert run(selectFirst(Person, [(_coconut_op_U3d_U3d_U2e)(P.name, "Di"),], []), people) == nothing  #377 (line in Coconut source)
    assert run(selectKeysList(Person, [], [Desc(P.Id),]), people) == [  #378 (line in Coconut source)
        Key(Person, 3), Key(Person, 2), Key(Person, 1)]  #379 (line in Coconut source)
    streamed = runConduit((_coconut_op_U2e_U7c)(selectSource(Person, [], [Asc(P.name),]), sinkList))  #381 (line in Coconut source)
    assert [row.entityVal for row in run(streamed, people)] == [ann, bob, cy]  #382 (line in Coconut source)
    assert run(getBy(unique(Person, name="Cy")), people) == Just(  #383 (line in Coconut source)
        Entity(Key(Person, 3), cy))  #384 (line in Coconut source)
    assert run(existsBy(unique(Person, name="Di")), people) is False  #386 (line in Coconut source)
    assert run(getMany([Key(Person, 1), Key(Person, 9)]), people) == {  #387 (line in Coconut source)
        Key(Person, 1): ann}  #388 (line in Coconut source)
    assert run(getMany([]), people) == {}  #390 (line in Coconut source)
    assert run(get(Key(Person, 9))) == nothing  #391 (line in Coconut source)
    assert (  #392 (line in Coconut source)
        (isinstance)(  #394 (line in Coconut source)
        raised(lambda: run(getJust(Key(Person, 9)))),  #393 (line in Coconut source)
        PersistForeignConstraintUnmet))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_selects)  #373 (line in Coconut source)


def test_updates(run: T.Any) -> None:  #398 (line in Coconut source)
    first = Key(Person, 1)  #399 (line in Coconut source)
    changed = [  #400 (line in Coconut source)
        updateGet(first, [(_coconut_op_U3d_U2e)(P.age, Just(5)), (_coconut_op_U2b_U3d_U2e)(P.score, 1.0)]),  #401 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2d_U3d_U2e)(P.score, 0.5),]),  #402 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2a_U3d_U2e)(P.score, 3.0),]),  #403 (line in Coconut source)
        updateGet(first, [(_coconut_op_U2f_U3d_U2e)(P.score, 2.0),]),  #404 (line in Coconut source)
        updateGet(first, [])]  #405 (line in Coconut source)
    assert [(x.age, x.score) for x in run(sequence(changed), people)] == [  #407 (line in Coconut source)
        (Just(5), 2.5), (Just(5), 2.0), (Just(5), 6.0), (Just(5), 3.0), (Just(5), 3.0)]  #408 (line in Coconut source)
    assert (  #410 (line in Coconut source)
        run(updateWhereCount(Person, [(_coconut_op_U21_U3d_U2e)(P.age, nothing),], [(_coconut_op_U2b_U3d_U2e)(P.age, Just(1)),]), people)  #411 (line in Coconut source)
        == 2)  #412 (line in Coconut source)
    assert run(deleteWhereCount(Person, [(_coconut_op_U21_U3d_U2e)(P.age, nothing),]), people) == 2  #414 (line in Coconut source)
    assert run(selectKeysList(Person, [], []), people, delete(first)) == [  #415 (line in Coconut source)
        Key(Person, 2), Key(Person, 3)]  #416 (line in Coconut source)
    assert run(get(first), people, replace(first, Person("Al", nothing))) == Just(  #418 (line in Coconut source)
        Person("Al", nothing))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_updates)  #398 (line in Coconut source)


def test_insertions(run: T.Any) -> None:  #423 (line in Coconut source)
    di = Person("Di", Just(1))  #424 (line in Coconut source)
    assert run(insertUnique(ann), people) == nothing  #425 (line in Coconut source)
    assert run(insertUnique(di), people) == Just(Key(Person, 4))  #426 (line in Coconut source)
    assert run(insertBy(ann), people) == Left(Entity(Key(Person, 1), ann))  #427 (line in Coconut source)
    assert run(insertBy(di), people) == Right(Key(Person, 4))  #428 (line in Coconut source)
    assert run(insertMany([ann, bob])) == [Key(Person, 1), Key(Person, 2)]  #429 (line in Coconut source)
    assert run(insertEntity(ann)) == Entity(Key(Person, 1), ann)  #430 (line in Coconut source)
    assert run(insertRecord(ann)) == ann  #431 (line in Coconut source)
    assert run(get(Key(Person, 7)), insertKey(Key(Person, 7), ann)) == Just(ann)  #432 (line in Coconut source)
    assert (  #433 (line in Coconut source)
        run(  #434 (line in Coconut source)
            count(Person, []),  #435 (line in Coconut source)
            insertEntityMany(  #436 (line in Coconut source)
                [Entity(Key(Person, n), Person(str(n), nothing)) for n in range(1, 4)]))  #437 (line in Coconut source)
        == 3)  #440 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(insert(ann), people)), Exception)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insertions)  #423 (line in Coconut source)


def test_many_rows(run: T.Any) -> None:  #445 (line in Coconut source)
    """More than fit in one statement's parameters."""  #446 (line in Coconut source)
    rows = [Person(str(n), Just(n)) for n in range(2000)]  #447 (line in Coconut source)
    assert run(count(Person, []), insertMany_(rows)) == 2000  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_rows)  #445 (line in Coconut source)


def test_unique_keys(run: T.Any) -> None:  #451 (line in Coconut source)
    older = Person("Ann", Just(31))  #452 (line in Coconut source)
    assert run(upsert(older, [(_coconut_op_U2b_U3d_U2e)(P.age, Just(5)),]), people).entityVal.age == Just(35)  #453 (line in Coconut source)
    assert run(upsert(older, []), people).entityVal == older  #454 (line in Coconut source)
    assert run(upsert(Person("Di", nothing), [(_coconut_op_U3d_U2e)(P.age, Just(5)),]), people) == Entity(  #455 (line in Coconut source)
        Key(Person, 4), Person("Di", nothing))  #456 (line in Coconut source)
    assert run(getBy(unique(Person, name="Ann")), people, putMany([older, Person("Di", nothing)])) == Just(  #458 (line in Coconut source)
        Entity(Key(Person, 1), older))  #459 (line in Coconut source)
    assert run(count(Person, []), people, putMany([older, Person("Di", nothing)])) == 4  #461 (line in Coconut source)
    assert run(checkUnique(ann), people) == Just(unique(Person, name="Ann"))  #462 (line in Coconut source)
    assert run(checkUniqueUpdateable(Entity(Key(Person, 1), ann)), people) == nothing  #463 (line in Coconut source)
    assert run(replaceUnique(Key(Person, 1), bob), people) == Just(  #464 (line in Coconut source)
        unique(Person, name="Bob"))  #465 (line in Coconut source)
    assert run(replaceUnique(Key(Person, 1), older), people) == nothing  #467 (line in Coconut source)
    assert run(onlyUnique(ann)) == unique(Person, name="Ann")  #468 (line in Coconut source)
    assert (  #469 (line in Coconut source)
        (isinstance)(  #471 (line in Coconut source)
        raised(lambda: run(onlyUnique(BlogPost("a", Key(Person, 1))))),  #470 (line in Coconut source)
        OnlyUniqueException))  #471 (line in Coconut source)
    assert run(count(Person, []), people, deleteBy(unique(Person, name="Ann"))) == 2  #473 (line in Coconut source)
    assert (isinstance)(raised(lambda: unique(Person, nme="a")), Exception)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unique_keys)  #451 (line in Coconut source)


def test_repsert(run: T.Any) -> None:  #477 (line in Coconut source)
    key = Key(Person, 5)  #478 (line in Coconut source)
    assert run(get(key), repsert(key, ann)) == Just(ann)  #479 (line in Coconut source)
    assert run(get(key), repsert(key, ann), repsert(key, bob)) == Just(bob)  #480 (line in Coconut source)
    assert (  #481 (line in Coconut source)
        run(  #482 (line in Coconut source)
            count(Person, []),  #483 (line in Coconut source)
            people,  #484 (line in Coconut source)
            repsertMany(  #485 (line in Coconut source)
                [(Key(Person, 1), Person("A", nothing)), (key, Person("E", nothing))]))  #486 (line in Coconut source)
        == 4)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repsert)  #477 (line in Coconut source)


def test_primary_keys(run: T.Any) -> None:  #493 (line in Coconut source)
    grade = Grade("math", 1, 5.0)  #494 (line in Coconut source)
    key = Key(Grade, ("math", 1))  #495 (line in Coconut source)
    assert run(insert(grade)) == key  #496 (line in Coconut source)
    assert run(get(key), insert(grade)) == Just(grade)  #497 (line in Coconut source)
    assert run(updateGet(key, [(_coconut_op_U2d_U3d_U2e)(G.mark, 1.0),]), insert(grade)) == Grade("math", 1, 4.0)  #498 (line in Coconut source)
    assert run(selectList(Grade, [(_coconut_op_U3d_U3d_U2e)(G.student, 1),], []), insert(grade)) == [  #499 (line in Coconut source)
        Entity(key, grade),]  #500 (line in Coconut source)
    assert run(getMany([key, Key(Grade, ("math", 2))]), insert(grade)) == {key: grade}  #502 (line in Coconut source)
    assert run(count(Grade, []), insert(grade), delete(key)) == 0  #503 (line in Coconut source)
    france = Country("FR", "France")  #504 (line in Coconut source)
    assert run(insert(france)) == Key(Country, "FR")  #505 (line in Coconut source)
    assert run(rawSql(Entity[Country], "SELECT ?? FROM countries WHERE iso = ?", [PersistText("FR"),]), insert(france)) == [  #506 (line in Coconut source)
        Entity(Key(Country, "FR"), france),]  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_primary_keys)  #493 (line in Coconut source)


def test_references(run: T.Any) -> None:  #511 (line in Coconut source)
    post = BlogPost("Hi", Key(Person, 1), Just(Key(Person, 2)))  #512 (line in Coconut source)
    assert run(belongsTo(((lambda _coconut_obj: _coconut_obj.editor) if TYPE_CHECKING else _coconut.operator.attrgetter("editor")), post), people) == Just(bob)  #513 (line in Coconut source)
    assert run(belongsToJust(((lambda _coconut_obj: _coconut_obj.author) if TYPE_CHECKING else _coconut.operator.attrgetter("author")), post), people) == ann  #514 (line in Coconut source)
    assert run(count(BlogPost, []), people, insert(post), delete(Key(Person, 1))) == 0  #515 (line in Coconut source)
    assert run(selectFirst(BlogPost, [], []), people, insert(post), delete(Key(Person, 2))) == (  #516 (line in Coconut source)
        Just(Entity(Key(BlogPost, 1), post._replace(editor=nothing))))  #517 (line in Coconut source)
    assert "foreign key" in str(  #519 (line in Coconut source)
        raised(lambda: run(insert(BlogPost("Hi", Key(Person, 9))), people))  #520 (line in Coconut source)
        ).lower()  #521 (line in Coconut source)


# SQL:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_references)  #511 (line in Coconut source)


if TYPE_CHECKING:  #527 (line in Coconut source)
    Joined = _coconut.TypeAliasType("Joined", '(_coconut.typing.Tuple[Entity[Person], Single[str]])')  # type: _coconut.typing.TypeAlias  #527 (line in Coconut source)
else:  #527 (line in Coconut source)
    Joined = _coconut_type_alias('Joined', '(_coconut.typing.Tuple[Entity[Person], Single[str]])', _coconut.globals())  #527 (line in Coconut source)



def test_raw_sql(run: T.Any) -> None:  #530 (line in Coconut source)
    post = insert(BlogPost("Hi", Key(Person, 1)))  #531 (line in Coconut source)
    assert run(rawSql(Single[int], "SELECT count(*) FROM person", []), people) == [  #532 (line in Coconut source)
        Single(3),]  #533 (line in Coconut source)
    joined = "SELECT ??, blog_post.title FROM person, blog_post WHERE person.id = blog_post.author"  #535 (line in Coconut source)
    assert run(rawSql(Joined, joined, []), people, post) == [  #536 (line in Coconut source)
        (Entity(Key(Person, 1), ann), Single("Hi")),]  #537 (line in Coconut source)
    outer = "SELECT ?? FROM person LEFT JOIN blog_post ON person.id = blog_post.author ORDER BY person.id"  #539 (line in Coconut source)
    assert run(rawSql(Maybe[Entity[BlogPost]], outer, []), people, post) == [  #540 (line in Coconut source)
        Just(Entity(Key(BlogPost, 1), BlogPost("Hi", Key(Person, 1)))), nothing, nothing]  #541 (line in Coconut source)
    assert (  #543 (line in Coconut source)
        run(rawExecuteCount("UPDATE person SET score = ?", [PersistInt64(1),]), people)  #544 (line in Coconut source)
        == 3)  #545 (line in Coconut source)
    rows = runConduit((_coconut_op_U2e_U7c)(rawQuery("SELECT id FROM person ORDER BY id", []), sinkList))  #547 (line in Coconut source)
    assert run(rows, people) == [[PersistInt64(1),], [PersistInt64(2),], [PersistInt64(3),]]  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_raw_sql)  #530 (line in Coconut source)


def test_logging() -> None:  #551 (line in Coconut source)
    logged: T.List[str] = []  #552 (line in Coconut source)
    info = mkSqliteConnectionInfo(":memory:")  #553 (line in Coconut source)
    log: T.Any = lambda loc, src, level, msg: IO(lambda: logged.append(str(msg)))  #554 (line in Coconut source)
    unIO(withSqliteConnInfo(info, lambda conn: (  #555 (line in Coconut source)
        runSqlConn(rawExecute("CREATE TABLE a(x)", []), setConnLogFunc(log, conn)))))  #556 (line in Coconut source)
    assert any(("CREATE TABLE a(x)" in msg for msg in logged))  #558 (line in Coconut source)


# Migrations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging)  #551 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def versions(*models: _coconut.typing.Sequence[type]) -> T.List[T.Any]:  #564 (line in Coconut source)
    """Migrates one database to each version of its models, and gives the statements for each."""  #565 (line in Coconut source)
    steps = [runMigrationUnsafeQuiet(migrateModels(version)) for version in models]  #566 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSqlite(":memory:", sequence(steps)))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versions)  #564 (line in Coconut source)


def test_migrations() -> None:  #570 (line in Coconut source)
    @entity(table="thing")  #571 (line in Coconut source)
    class V1(_coconut.NamedTuple("V1", [("name", 'str')])):  #572 (line in Coconut source)
        __slots__ = ()  #572 (line in Coconut source)
        _coconut_is_data = True  #572 (line in Coconut source)
        __match_args__ = ('name',)  #572 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #572 (line in Coconut source)
        def __eq__(self, other):  #572 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #572 (line in Coconut source)
        def __hash__(self):  #572 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #572 (line in Coconut source)
        if not TYPE_CHECKING:  #572 (line in Coconut source)
            name: str  #572 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #572 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #572 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #572 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #572 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #572 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #572 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #572 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #572 (line in Coconut source)

    @entity(table="thing", defaults={"size": "3"}, unique={"UniqueName": ("name",)})  #574 (line in Coconut source)
    class V2(_coconut.NamedTuple("V2", [("name", 'str'), ("size", 'int')])):  #575 (line in Coconut source)
        __slots__ = ()  #575 (line in Coconut source)
        _coconut_is_data = True  #575 (line in Coconut source)
        __match_args__ = ('name', 'size')  #575 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #575 (line in Coconut source)
        def __eq__(self, other):  #575 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #575 (line in Coconut source)
        def __hash__(self):  #575 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #575 (line in Coconut source)
        if not TYPE_CHECKING:  #575 (line in Coconut source)
            name: str  #575 (line in Coconut source)
            size: int  #575 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #575 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #575 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #575 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #575 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #575 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, size,) = _coconut.data_field_getters(2)  #575 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #575 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'size'))  #575 (line in Coconut source)

    first, again, changed, after = versions([V1,], [V1,], [V2,], [V2,])  #577 (line in Coconut source)
    assert first == [  #578 (line in Coconut source)
        'CREATE TABLE "thing"("id" INTEGER PRIMARY KEY,"name" VARCHAR NOT NULL)',]  #579 (line in Coconut source)
    assert (again, after) == ([], [])  #581 (line in Coconut source)
    assert len(changed) == 7 and "CREATE TEMP TABLE" in changed[1]  #582 (line in Coconut source)

    @do  #584 (line in Coconut source)
    async def keeps_rows() -> SqlPersistT[T.Any]:  #585 (line in Coconut source)
        await runMigrationSilent(migrate(V1))  #586 (line in Coconut source)
        await insert_(V1("a"))  #587 (line in Coconut source)
        await runMigrationSilent(migrate(V2))  #588 (line in Coconut source)
        return selectList(V2, [], [])  #589 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(keeps_rows, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #584 (line in Coconut source)


    assert unIO(runSqlite(":memory:", keeps_rows())) == [Entity(Key(V2, 1), V2("a", 3)),]  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_migrations)  #570 (line in Coconut source)


def test_unsafe_migrations() -> None:  #594 (line in Coconut source)
    @entity(table="thing")  #595 (line in Coconut source)
    class V1(_coconut.NamedTuple("V1", [("name", 'str'), ("size", 'int')])):  #596 (line in Coconut source)
        __slots__ = ()  #596 (line in Coconut source)
        _coconut_is_data = True  #596 (line in Coconut source)
        __match_args__ = ('name', 'size')  #596 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #596 (line in Coconut source)
        def __eq__(self, other):  #596 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #596 (line in Coconut source)
        def __hash__(self):  #596 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #596 (line in Coconut source)
        if not TYPE_CHECKING:  #596 (line in Coconut source)
            name: str  #596 (line in Coconut source)
            size: int  #596 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #596 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #596 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #596 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #596 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #596 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, size,) = _coconut.data_field_getters(2)  #596 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #596 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'size'))  #596 (line in Coconut source)

    @entity(table="thing")  #598 (line in Coconut source)
    class V2(_coconut.NamedTuple("V2", [("name", 'str')])):  #599 (line in Coconut source)
        __slots__ = ()  #599 (line in Coconut source)
        _coconut_is_data = True  #599 (line in Coconut source)
        __match_args__ = ('name',)  #599 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #599 (line in Coconut source)
        def __eq__(self, other):  #599 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #599 (line in Coconut source)
        def __hash__(self):  #599 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #599 (line in Coconut source)
        if not TYPE_CHECKING:  #599 (line in Coconut source)
            name: str  #599 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #599 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #599 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #599 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #599 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #599 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #599 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #599 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #599 (line in Coconut source)

    @entity(table="thing", safeToRemove=["size",])  #601 (line in Coconut source)
    class V3(_coconut.NamedTuple("V3", [("name", 'str')])):  #602 (line in Coconut source)
        __slots__ = ()  #602 (line in Coconut source)
        _coconut_is_data = True  #602 (line in Coconut source)
        __match_args__ = ('name',)  #602 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #602 (line in Coconut source)
        def __eq__(self, other):  #602 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #602 (line in Coconut source)
        def __hash__(self):  #602 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #602 (line in Coconut source)
        if not TYPE_CHECKING:  #602 (line in Coconut source)
            name: str  #602 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #602 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #602 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #602 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #602 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #602 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #602 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #602 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('name',))  #602 (line in Coconut source)

    @_coconut_tco  #604 (line in Coconut source)
    def migrating(model: type) -> SqlPersistT[T.Any]:  #604 (line in Coconut source)
        return _coconut_tail_call_of(runMigrationSilent(migrate(V1)).__bind__(lambda _: insert_(V1("a", 1))).__bind__)(lambda _: (  #605 (line in Coconut source)
            runMigrationSilent(migrate(model)).__bind__(lambda _: selectList(model, [], []))))  #606 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrating, None, lambda: {"type": lambda: type, "SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #604 (line in Coconut source)


    assert (  #609 (line in Coconut source)
        (isinstance)(  #611 (line in Coconut source)
        raised(lambda: unIO(runSqlite(":memory:", migrating(V2)))),  #610 (line in Coconut source)
        PersistUnsafeMigrationException))  #611 (line in Coconut source)
    assert [row.entityVal for row in unIO(runSqlite(":memory:", migrating(V3)))] == [  #613 (line in Coconut source)
        V3("a"),]  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unsafe_migrations)  #594 (line in Coconut source)


@entity(table="owner")  #618 (line in Coconut source)
class Owner1(_coconut.NamedTuple("Owner1", [("name", 'str')])):  #619 (line in Coconut source)
    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ('name',)  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        name: str  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #619 (line in Coconut source)


@entity(table="owner")  #622 (line in Coconut source)
class Owner2(_coconut.NamedTuple("Owner2", [("name", 'str'), ("age", 'Maybe[int]')])):  #623 (line in Coconut source)
    __slots__ = ()  #623 (line in Coconut source)
    _coconut_is_data = True  #623 (line in Coconut source)
    __match_args__ = ('name', 'age')  #623 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #623 (line in Coconut source)
    def __eq__(self, other):  #623 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #623 (line in Coconut source)
    def __hash__(self):  #623 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #623 (line in Coconut source)
    if not TYPE_CHECKING:  #623 (line in Coconut source)
        name: str  #623 (line in Coconut source)
        age: Maybe[int]  #623 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #623 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #623 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #623 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #623 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #623 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #623 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #623 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #623 (line in Coconut source)


@entity(table="pet")  #626 (line in Coconut source)
class Pet(_coconut.NamedTuple("Pet", [("name", 'str'), ("owner", 'Key[Owner1]')])):  #627 (line in Coconut source)
    __slots__ = ()  #627 (line in Coconut source)
    _coconut_is_data = True  #627 (line in Coconut source)
    __match_args__ = ('name', 'owner')  #627 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #627 (line in Coconut source)
    def __eq__(self, other):  #627 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #627 (line in Coconut source)
    def __hash__(self):  #627 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #627 (line in Coconut source)
    if not TYPE_CHECKING:  #627 (line in Coconut source)
        name: str  #627 (line in Coconut source)
        owner: Key[Owner1]  #627 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #627 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #627 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #627 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #627 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #627 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, owner,) = _coconut.data_field_getters(2)  #627 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #627 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'owner'))  #627 (line in Coconut source)


def test_migration_keeps_references() -> None:  #630 (line in Coconut source)
    @do  #631 (line in Coconut source)
    async def both() -> SqlPersistT[T.Any]:  #632 (line in Coconut source)
        await runMigrationSilent(migrateModels([Owner1, Pet]))  #633 (line in Coconut source)
        key = await insert(Owner1("a"))  #634 (line in Coconut source)
        await insert_(Pet("b", key))  #635 (line in Coconut source)
        await runMigrationSilent(migrate(Owner2))  #636 (line in Coconut source)
        pets = await selectList(Pet, [], [])  #637 (line in Coconut source)
        owners = await selectList(Owner2, [], [])  #638 (line in Coconut source)
        return pure((len(pets), owners))  #639 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #631 (line in Coconut source)


    assert unIO(runSqlite(":memory:", both())) == (  #641 (line in Coconut source)
        1, [Entity(Key(Owner2, 1), Owner2("a", nothing)),])  #642 (line in Coconut source)


# Transactions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_migration_keeps_references)  #630 (line in Coconut source)


def test_transactions(tmp_path: T.Any) -> None:  #649 (line in Coconut source)
    path = str(tmp_path / "test.db")  #650 (line in Coconut source)
    fail: SqlPersistT[T.Any] = liftIO(throwIO(ValueError("no")))  #651 (line in Coconut source)
    unIO(runSqlite(path, runMigrationSilent(migrateModels(MODELS))))  #652 (line in Coconut source)
    assert (  #653 (line in Coconut source)
        (isinstance)(  #655 (line in Coconut source)
        raised(lambda: unIO(runSqlite(path, (seqM)(insert(ann), fail)))),  #654 (line in Coconut source)
        ValueError))  #655 (line in Coconut source)
    total = lambda: unIO(runSqlite(path, count(Person, [])))  #657 (line in Coconut source)
    assert total() == 0  #658 (line in Coconut source)
    assert raised(  #659 (line in Coconut source)
        lambda: unIO(  #660 (line in Coconut source)
            runSqlite(  #661 (line in Coconut source)
                path, (seqM)((seqM)((seqM)(insert(ann), transactionSave()), insert(bob)), fail))))  #662 (line in Coconut source)
    assert total() == 1  #666 (line in Coconut source)
    unIO(runSqlite(path, (seqM)((seqM)(insert(bob), transactionUndo()), insert(cy))))  #667 (line in Coconut source)
    assert total() == 2  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transactions)  #649 (line in Coconut source)


def test_pools(tmp_path: T.Any) -> None:  #671 (line in Coconut source)
    path = str(tmp_path / "test.db")  #672 (line in Coconut source)

    @_coconut_tco  #674 (line in Coconut source)
    def using(pool: ConnectionPool) -> IO[T.List[int]]:  #674 (line in Coconut source)
        setup = runSqlPool((seqM)(runMigrationSilent(migrateModels(MODELS)), people), pool)  #675 (line in Coconut source)
        return _coconut_tail_call_of(setup.__bind__)(  #676 (line in Coconut source)
            lambda _: sequence([runSqlPool(count(Person, []), pool) for _ in range(5)]))  #677 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"ConnectionPool": lambda: ConnectionPool, "IO": lambda: IO, "T": lambda: T, "int": lambda: int})  #674 (line in Coconut source)


    assert unIO(withSqlitePool(path, 2, using)) == [3,] * 5  #680 (line in Coconut source)
    serializable = withSqlitePool(  #681 (line in Coconut source)
        path, 1, lambda pool: runSqlPoolWithIsolation(count(Person, []), pool, Serializable()))  #682 (line in Coconut source)
    assert unIO(serializable) == 3  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pools)  #671 (line in Coconut source)


def test_lenses() -> None:  #687 (line in Coconut source)
    row = Entity(Key(Person, 1), ann)  #688 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(row, fieldLens(P.age)), (_coconut_op_U5e_U2e)(row, fieldLens(P.Id))) == (  #689 (line in Coconut source)
        Just(30), Key(Person, 1))  #690 (line in Coconut source)
    assert set_(fieldLens(P.name), "Al", row) == Entity(  #692 (line in Coconut source)
        Key(Person, 1), ann._replace(name="Al"))  #693 (line in Coconut source)
    assert set_(fieldLens(P.Id), Key(Person, 2), row) == Entity(Key(Person, 2), ann)  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #687 (line in Coconut source)


def test_checking_foreign_keys() -> None:  #698 (line in Coconut source)
    unchecked = mkSqliteConnectionInfo(":memory:")._replace(fkEnabled=False)  #699 (line in Coconut source)
    lost = (seqM)(runMigrationSilent(migrateModels(MODELS)), insert_(  #700 (line in Coconut source)
        BlogPost("a", Key(Person, 9))))  #701 (line in Coconut source)
    violations = runConduit((_coconut_op_U2e_U7c)(checkForeignKeys, sinkList))  #703 (line in Coconut source)
    assert unIO(runSqliteInfo(unchecked, (seqM)(lost, violations))) == [  #704 (line in Coconut source)
        ForeignKeyViolation("blog_post", "author", 1),]  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking_foreign_keys)  #698 (line in Coconut source)


def test_retrying() -> None:  #709 (line in Coconut source)
    tries: T.List[int] = []  #710 (line in Coconut source)

    def attempt() -> int:  #712 (line in Coconut source)
        tries.append(1)  #713 (line in Coconut source)
        if len(tries) < 4:  #714 (line in Coconut source)
            raise sqlite3.OperationalError("database is locked")  #715 (line in Coconut source)
        return len(tries)  #716 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"int": lambda: int})  #712 (line in Coconut source)


    assert unIO(retryOnBusy(IO(attempt))) == 4  #718 (line in Coconut source)
    assert (  #719 (line in Coconut source)
        (isinstance)(  #723 (line in Coconut source)
        raised(  #720 (line in Coconut source)
            lambda: unIO(retryOnBusy(throwIO(sqlite3.OperationalError("no such table"))))),  #721 (line in Coconut source)
        sqlite3.OperationalError))  #723 (line in Coconut source)
    assert unIO(runSqlite(":memory:", waitForDatabase)) == ()  #725 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_retrying)  #709 (line in Coconut source)
