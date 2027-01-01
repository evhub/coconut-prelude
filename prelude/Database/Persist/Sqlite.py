#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4b44d65

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Database/Persist/Sqlite.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Sqlite (the persistent-sqlite package): Persistent, on
SQLite. This has everything that Database.Persist and Database.Persist.Sql do.

    @entity(unique=[("name",)])
    data Person(name: str, age: Maybe[int])

    @entity()
    data BlogPost(title: str, authorId: Key[Person])

    P = entityFields(Person)

    @do
    async def example() -> SqlPersistT[Unit]:
        await runMigration(migrateModels([Person, BlogPost]))
        john = await insert(Person("John Doe", Just(35)))
        await insert_(Person("Jane Doe", nothing))
        await insert_(BlogPost("My fr1st p0st", john))
        await update(john, [P.age =. Just(36)])
        adults = await selectList(Person, [P.age >=. Just(18)], [Asc(P.name), LimitTo(10)])
        return liftIO(putStrLn(show(adults)))

    unIO(runSqlite(":memory:", example()))

What a table has in it is up to its type: a Key is a foreign key, and a Maybe
can be NULL. The keys of rows are integers, unless entity says otherwise.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import sqlite3 as _sqlite3  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)

from prelude.base.classes import seqM  #32 (line in Coconut source)
from prelude.base.do_notation import do  #33 (line in Coconut source)
from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.base.show import show  #35 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import Maybe  #36 (line in Coconut source)
from prelude.base.types import Nothing  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #37 (line in Coconut source)
from prelude.Control.Exception import catchJust  #38 (line in Coconut source)
from prelude.Control.Monad import mapM_  #39 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #40 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #41 (line in Coconut source)
from prelude.Data.Acquire import mkAcquire  #41 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #42 (line in Coconut source)
from prelude.Data.Time import showGregorian  #43 (line in Coconut source)
import prelude.Database.SQLite.Simple as _simple  #44 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import conduitQuery  #45 (line in Coconut source)
from prelude.Database.Persist.PersistValue import _iso  #46 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistJSON  #46 (line in Coconut source)
from prelude.Database.Persist import listToJSON  #47 (line in Coconut source)
from prelude.Database.Persist import mapToJSON  #47 (line in Coconut source)
from prelude.Database.Persist import derivePersistField  #47 (line in Coconut source)
from prelude.Database.Persist import PersistValue  #47 (line in Coconut source)
from prelude.Database.Persist import toPersistValue  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValueError  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValue  #47 (line in Coconut source)
from prelude.Database.Persist import SqlType  #47 (line in Coconut source)
from prelude.Database.Persist import sqlType  #47 (line in Coconut source)
from prelude.Database.Persist import Key  #47 (line in Coconut source)
from prelude.Database.Persist import toSqlKey  #47 (line in Coconut source)
from prelude.Database.Persist import fromSqlKey  #47 (line in Coconut source)
from prelude.Database.Persist import keyToValues  #47 (line in Coconut source)
from prelude.Database.Persist import keyFromValues  #47 (line in Coconut source)
from prelude.Database.Persist import Entity  #47 (line in Coconut source)
from prelude.Database.Persist import EntityField  #47 (line in Coconut source)
from prelude.Database.Persist import EntityFields  #47 (line in Coconut source)
from prelude.Database.Persist import entityFields  #47 (line in Coconut source)
from prelude.Database.Persist import persistIdField  #47 (line in Coconut source)
from prelude.Database.Persist import CascadeAction  #47 (line in Coconut source)
from prelude.Database.Persist import FieldDef  #47 (line in Coconut source)
from prelude.Database.Persist import UniqueDef  #47 (line in Coconut source)
from prelude.Database.Persist import EntityDef  #47 (line in Coconut source)
from prelude.Database.Persist import entity  #47 (line in Coconut source)
from prelude.Database.Persist import toDatabaseName  #47 (line in Coconut source)
from prelude.Database.Persist import entityDef  #47 (line in Coconut source)
from prelude.Database.Persist import getEntityKeyFields  #47 (line in Coconut source)
from prelude.Database.Persist import keyAndEntityFields  #47 (line in Coconut source)
from prelude.Database.Persist import persistFieldDef  #47 (line in Coconut source)
from prelude.Database.Persist import toPersistFields  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValues  #47 (line in Coconut source)
from prelude.Database.Persist import fromEntityValues  #47 (line in Coconut source)
from prelude.Database.Persist import Unique  #47 (line in Coconut source)
from prelude.Database.Persist import unique  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueKeys  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToFieldNames  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToValues  #47 (line in Coconut source)
from prelude.Database.Persist import PersistFilter  #47 (line in Coconut source)
from prelude.Database.Persist import Filter  #47 (line in Coconut source)
from prelude.Database.Persist import PersistUpdate  #47 (line in Coconut source)
from prelude.Database.Persist import Update  #47 (line in Coconut source)
from prelude.Database.Persist import SelectOpt  #47 (line in Coconut source)
from prelude.Database.Persist import limitOffsetOrder  #47 (line in Coconut source)
from prelude.Database.Persist import PersistException  #47 (line in Coconut source)
from prelude.Database.Persist import PersistError  #47 (line in Coconut source)
from prelude.Database.Persist import PersistMarshalError  #47 (line in Coconut source)
from prelude.Database.Persist import PersistInvalidField  #47 (line in Coconut source)
from prelude.Database.Persist import PersistForeignConstraintUnmet  #47 (line in Coconut source)
from prelude.Database.Persist import OnlyUniqueException  #47 (line in Coconut source)
from prelude.Database.Persist import UpdateException  #47 (line in Coconut source)
from prelude.Database.Persist import KeyNotFound  #47 (line in Coconut source)
from prelude.Database.Persist import UpsertError  #47 (line in Coconut source)
from prelude.Database.Persist import get  #47 (line in Coconut source)
from prelude.Database.Persist import getEntity  #47 (line in Coconut source)
from prelude.Database.Persist import getJust  #47 (line in Coconut source)
from prelude.Database.Persist import getJustEntity  #47 (line in Coconut source)
from prelude.Database.Persist import getMany  #47 (line in Coconut source)
from prelude.Database.Persist import getBy  #47 (line in Coconut source)
from prelude.Database.Persist import existsBy  #47 (line in Coconut source)
from prelude.Database.Persist import getByValue  #47 (line in Coconut source)
from prelude.Database.Persist import selectList  #47 (line in Coconut source)
from prelude.Database.Persist import selectFirst  #47 (line in Coconut source)
from prelude.Database.Persist import selectSource  #47 (line in Coconut source)
from prelude.Database.Persist import selectKeysList  #47 (line in Coconut source)
from prelude.Database.Persist import selectKeys  #47 (line in Coconut source)
from prelude.Database.Persist import count  #47 (line in Coconut source)
from prelude.Database.Persist import exists  #47 (line in Coconut source)
from prelude.Database.Persist import belongsTo  #47 (line in Coconut source)
from prelude.Database.Persist import belongsToJust  #47 (line in Coconut source)
from prelude.Database.Persist import insert  #47 (line in Coconut source)
from prelude.Database.Persist import insert_  #47 (line in Coconut source)
from prelude.Database.Persist import insertMany  #47 (line in Coconut source)
from prelude.Database.Persist import insertMany_  #47 (line in Coconut source)
from prelude.Database.Persist import insertEntityMany  #47 (line in Coconut source)
from prelude.Database.Persist import insertKey  #47 (line in Coconut source)
from prelude.Database.Persist import insertEntity  #47 (line in Coconut source)
from prelude.Database.Persist import insertRecord  #47 (line in Coconut source)
from prelude.Database.Persist import insertUnique  #47 (line in Coconut source)
from prelude.Database.Persist import insertUniqueEntity  #47 (line in Coconut source)
from prelude.Database.Persist import insertBy  #47 (line in Coconut source)
from prelude.Database.Persist import replace  #47 (line in Coconut source)
from prelude.Database.Persist import update  #47 (line in Coconut source)
from prelude.Database.Persist import updateGet  #47 (line in Coconut source)
from prelude.Database.Persist import updateWhere  #47 (line in Coconut source)
from prelude.Database.Persist import updateWhereCount  #47 (line in Coconut source)
from prelude.Database.Persist import delete  #47 (line in Coconut source)
from prelude.Database.Persist import deleteBy  #47 (line in Coconut source)
from prelude.Database.Persist import deleteWhere  #47 (line in Coconut source)
from prelude.Database.Persist import deleteWhereCount  #47 (line in Coconut source)
from prelude.Database.Persist import repsert  #47 (line in Coconut source)
from prelude.Database.Persist import repsertMany  #47 (line in Coconut source)
from prelude.Database.Persist import upsert  #47 (line in Coconut source)
from prelude.Database.Persist import upsertBy  #47 (line in Coconut source)
from prelude.Database.Persist import putMany  #47 (line in Coconut source)
from prelude.Database.Persist import onlyUnique  #47 (line in Coconut source)
from prelude.Database.Persist import checkUnique  #47 (line in Coconut source)
from prelude.Database.Persist import checkUniqueUpdateable  #47 (line in Coconut source)
from prelude.Database.Persist import replaceUnique  #47 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U21_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3c_U2d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U7c_U7c_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2b_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2d_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2a_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3d_U2e  #147 (line in Coconut source)
from prelude.Database.Persist.Sql import IsolationLevel  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import InsertSqlResult  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRInsertGet  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlBackend  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import setConnLogFunc  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import withBackend  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecute  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecuteCount  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQueryRes  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQuery  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import Single  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import rawSql  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import FilterTablePrefix  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClause  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClauseWithVals  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import showSqlFilter  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import orderClause  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import decorateSQLWithLimitOffset  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import PersistUnsafeMigrationException  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import migrateModels  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import reportError  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import reportErrors  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigrations  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlCommand  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import parseMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import getMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import showMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import printMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigration  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationQuiet  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafe  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafeQuiet  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConn  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConnWithIsolation  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolWithIsolation  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolNoTransaction  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistMPool  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistM  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlConn  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import createSqlPool  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlPool  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionSave  #163 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionUndo  #163 (line in Coconut source)
from prelude.Database.Persist import PersistText  #212 (line in Coconut source)
from prelude.Database.Persist import PersistByteString  #212 (line in Coconut source)
from prelude.Database.Persist import PersistInt64  #212 (line in Coconut source)
from prelude.Database.Persist import PersistDouble  #212 (line in Coconut source)
from prelude.Database.Persist import PersistRational  #212 (line in Coconut source)
from prelude.Database.Persist import PersistBool  #212 (line in Coconut source)
from prelude.Database.Persist import PersistDay  #212 (line in Coconut source)
from prelude.Database.Persist import PersistTimeOfDay  #212 (line in Coconut source)
from prelude.Database.Persist import PersistUTCTime  #212 (line in Coconut source)
from prelude.Database.Persist import PersistNull  #212 (line in Coconut source)
from prelude.Database.Persist import PersistList  #212 (line in Coconut source)
from prelude.Database.Persist import PersistMap  #212 (line in Coconut source)
from prelude.Database.Persist import PersistArray  #212 (line in Coconut source)
from prelude.Database.Persist import PersistLiteral  #212 (line in Coconut source)
from prelude.Database.Persist import SqlString  #212 (line in Coconut source)
from prelude.Database.Persist import SqlInt32  #212 (line in Coconut source)
from prelude.Database.Persist import SqlInt64  #212 (line in Coconut source)
from prelude.Database.Persist import SqlReal  #212 (line in Coconut source)
from prelude.Database.Persist import SqlNumeric  #212 (line in Coconut source)
from prelude.Database.Persist import SqlBool  #212 (line in Coconut source)
from prelude.Database.Persist import SqlDay  #212 (line in Coconut source)
from prelude.Database.Persist import SqlTime  #212 (line in Coconut source)
from prelude.Database.Persist import SqlDayTime  #212 (line in Coconut source)
from prelude.Database.Persist import SqlBlob  #212 (line in Coconut source)
from prelude.Database.Persist import SqlOther  #212 (line in Coconut source)
from prelude.Database.Persist import Cascade  #212 (line in Coconut source)
from prelude.Database.Persist import Restrict  #212 (line in Coconut source)
from prelude.Database.Persist import SetNull  #212 (line in Coconut source)
from prelude.Database.Persist import SetDefault  #212 (line in Coconut source)
from prelude.Database.Persist import Eq  #212 (line in Coconut source)
from prelude.Database.Persist import Ne  #212 (line in Coconut source)
from prelude.Database.Persist import Gt  #212 (line in Coconut source)
from prelude.Database.Persist import Lt  #212 (line in Coconut source)
from prelude.Database.Persist import Ge  #212 (line in Coconut source)
from prelude.Database.Persist import Le  #212 (line in Coconut source)
from prelude.Database.Persist import In  #212 (line in Coconut source)
from prelude.Database.Persist import NotIn  #212 (line in Coconut source)
from prelude.Database.Persist import BackendSpecificFilter  #212 (line in Coconut source)
from prelude.Database.Persist import FieldFilter  #212 (line in Coconut source)
from prelude.Database.Persist import FilterAnd  #212 (line in Coconut source)
from prelude.Database.Persist import FilterOr  #212 (line in Coconut source)
from prelude.Database.Persist import Assign  #212 (line in Coconut source)
from prelude.Database.Persist import Add  #212 (line in Coconut source)
from prelude.Database.Persist import Subtract  #212 (line in Coconut source)
from prelude.Database.Persist import Multiply  #212 (line in Coconut source)
from prelude.Database.Persist import Divide  #212 (line in Coconut source)
from prelude.Database.Persist import Asc  #212 (line in Coconut source)
from prelude.Database.Persist import Desc  #212 (line in Coconut source)
from prelude.Database.Persist import OffsetBy  #212 (line in Coconut source)
from prelude.Database.Persist import LimitTo  #212 (line in Coconut source)
from prelude.Database.Persist.Sql import Row  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import CautiousMigration  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlPersistT  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadUncommitted  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadCommitted  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import RepeatableRead  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import Serializable  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixTableName  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixExcluded  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import Migration  #264 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  #264 (line in Coconut source)
from prelude.Database.Persist import fieldLens  #277 (line in Coconut source)
from prelude.Database.Persist import insertUnique_  #277 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def _to_sqlite(x: PersistValue) -> T.Any:  #286 (line in Coconut source)
        """A value as sqlite3 takes them."""  #286 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(x, PersistBool):  #289 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(PersistBool)(x))[0]  #289 (line in Coconut source)
            return int(_coconut_case_x_0)  #289 (line in Coconut source)
        if _coconut.isinstance(x, PersistDay):  #290 (line in Coconut source)
            day = _coconut.data_fields_tuple(_coconut.fields_of(PersistDay)(x))[0]  #290 (line in Coconut source)
            return showGregorian(day)  #290 (line in Coconut source)
        if _coconut.isinstance(x, PersistTimeOfDay):  #291 (line in Coconut source)
            _coconut_case_time_0 = _coconut.data_fields_tuple(_coconut.fields_of(PersistTimeOfDay)(x))[0]  #291 (line in Coconut source)
            return show(_coconut_case_time_0)  #291 (line in Coconut source)
        if _coconut.isinstance(x, PersistUTCTime):  #292 (line in Coconut source)
            _coconut_case_time_1 = _coconut.data_fields_tuple(_coconut.fields_of(PersistUTCTime)(x))[0]  #292 (line in Coconut source)
            return _iso(_coconut_case_time_1)  #292 (line in Coconut source)
        if _coconut.isinstance(x, PersistRational):  #293 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(PersistRational)(x))[0]  #293 (line in Coconut source)
            return show(r)  #293 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PersistNull, _coconut.typing.cast(PersistNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #294 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #294 (line in Coconut source)
            return None  #294 (line in Coconut source)
        if _coconut.bool():  #295 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #295 (line in Coconut source)
            return toPersistJSON(_coconut_case_x_1)  #295 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #296 (line in Coconut source)
        return _coconut_case_x_2[0]  #296 (line in Coconut source)


else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'PersistValue', "return": 'T.Any'})  #286 (line in Coconut source)
    def _to_sqlite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
        """A value as sqlite3 takes them."""  #286 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #286 (line in Coconut source)
        if not _coconut_match_check_0:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PersistBool if TYPE_CHECKING or _coconut_type(PersistBool) is _coconut_type else _coconut_checkable(PersistBool)):  #289 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_0 = True  #289 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #289 (line in Coconut source)
                        _coconut_match_check_0 = None  #289 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, PersistBool, 'PersistBool', 1, ())  #289 (line in Coconut source)
            if _coconut_match_check_0:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)

                return int(x)  #289 (line in Coconut source)

        if not _coconut_match_check_0:  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PersistDay if TYPE_CHECKING or _coconut_type(PersistDay) is _coconut_type else _coconut_checkable(PersistDay)):  #290 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #290 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_3[0]  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #290 (line in Coconut source)
                        _coconut_match_check_0 = None  #290 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, PersistDay, 'PersistDay', 1, ())  #290 (line in Coconut source)
            if _coconut_match_check_0:  #290 (line in Coconut source)
                day = _coconut_match_set_name_day  #290 (line in Coconut source)

                return _coconut_tail_call_of(showGregorian)(day)  #290 (line in Coconut source)

        if not _coconut_match_check_0:  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PersistTimeOfDay if TYPE_CHECKING or _coconut_type(PersistTimeOfDay) is _coconut_type else _coconut_checkable(PersistTimeOfDay)):  #291 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_5[0]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_0 = True  #291 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #291 (line in Coconut source)
                        _coconut_match_check_0 = None  #291 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, PersistTimeOfDay, 'PersistTimeOfDay', 1, ())  #291 (line in Coconut source)
            if _coconut_match_check_0:  #291 (line in Coconut source)
                time = _coconut_match_set_name_time  #291 (line in Coconut source)

                return _coconut_tail_call_of(show)(time)  #291 (line in Coconut source)

        if not _coconut_match_check_0:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PersistUTCTime if TYPE_CHECKING or _coconut_type(PersistUTCTime) is _coconut_type else _coconut_checkable(PersistUTCTime)):  #292 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_7[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_0 = True  #292 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #292 (line in Coconut source)
                        _coconut_match_check_0 = None  #292 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, PersistUTCTime, 'PersistUTCTime', 1, ())  #292 (line in Coconut source)
            if _coconut_match_check_0:  #292 (line in Coconut source)
                time = _coconut_match_set_name_time  #292 (line in Coconut source)

                return _coconut_tail_call_of(_iso)(time)  #292 (line in Coconut source)

        if not _coconut_match_check_0:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PersistRational if TYPE_CHECKING or _coconut_type(PersistRational) is _coconut_type else _coconut_checkable(PersistRational)):  #293 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_0 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #293 (line in Coconut source)
                        _coconut_match_check_0 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, PersistRational, 'PersistRational', 1, ())  #293 (line in Coconut source)
            if _coconut_match_check_0:  #293 (line in Coconut source)
                r = _coconut_match_set_name_r  #293 (line in Coconut source)

                return _coconut_tail_call_of(show)(r)  #293 (line in Coconut source)

        if not _coconut_match_check_0:  #294 (line in Coconut source)
            if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PersistNull if TYPE_CHECKING or _coconut_type(PersistNull) is _coconut_type else _coconut_checkable(PersistNull)):  #294 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_0 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #294 (line in Coconut source)
                        _coconut_match_check_0 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, PersistNull, 'PersistNull', 0, ())  #294 (line in Coconut source)
            if _coconut_match_check_0:  #294 (line in Coconut source)

                return None  #294 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, (PersistList, PersistMap, PersistArray)):  #295 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                x = _coconut_match_set_name_x  #295 (line in Coconut source)

                return _coconut_tail_call_of(toPersistJSON)(x)  #295 (line in Coconut source)

        if not _coconut_match_check_0:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_0 = True  #296 (line in Coconut source)
            if _coconut_match_check_0:  #296 (line in Coconut source)
                x = _coconut_match_set_name_x  #296 (line in Coconut source)

                return x[0]  #296 (line in Coconut source)



        if not _coconut_match_check_0:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_sqlite', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #286 (line in Coconut source)




_from_sqlite = {  #299 (line in Coconut source)
    int: PersistInt64,  #300 (line in Coconut source)
    float: PersistDouble,  #301 (line in Coconut source)
    str: PersistText,  #302 (line in Coconut source)
    bytes: PersistByteString,  #303 (line in Coconut source)
    type(None): lambda _: PersistNull()}  #304 (line in Coconut source)


def _row(row: T.Tuple[T.Any, ...]) -> Row:  #308 (line in Coconut source)
    return [_from_sqlite[type(x)](x) for x in row]  #308 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #308 (line in Coconut source)


def _escape(name: str) -> str:  #314 (line in Coconut source)
    return '"' + name.replace('"', '""') + '"'  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #314 (line in Coconut source)


if TYPE_CHECKING:  #317 (line in Coconut source)
    def showSqlType(tp: SqlType) -> str:  #317 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #317 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SqlString, _coconut.typing.cast(SqlString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #322 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #322 (line in Coconut source)
            return "VARCHAR"  #322 (line in Coconut source)
        if _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #323 (line in Coconut source)
            return "INTEGER"  #323 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SqlReal, _coconut.typing.cast(SqlReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #324 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #324 (line in Coconut source)
            return "REAL"  #324 (line in Coconut source)
        if _coconut.isinstance(tp, SqlNumeric):  #325 (line in Coconut source)
            precision = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumeric)(tp))[0]  #325 (line in Coconut source)
            scale = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumeric)(tp))[1]  #325 (line in Coconut source)
            return f"NUMERIC({precision},{scale})"  #325 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SqlDay, _coconut.typing.cast(SqlDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #326 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #326 (line in Coconut source)
            return "DATE"  #326 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SqlTime, _coconut.typing.cast(SqlTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #327 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #327 (line in Coconut source)
            return "TIME"  #327 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SqlDayTime, _coconut.typing.cast(SqlDayTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #328 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #328 (line in Coconut source)
            return "TIMESTAMP"  #328 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SqlBlob, _coconut.typing.cast(SqlBlob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #329 (line in Coconut source)
            return "BLOB"  #329 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SqlBool, _coconut.typing.cast(SqlBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #330 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_7):  #330 (line in Coconut source)
            return "BOOLEAN"  #330 (line in Coconut source)
        # (which would be numbers, if they look like them)
        if _coconut.isinstance(tp, SqlOther):  #332 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(SqlOther)(tp))[0]  #332 (line in Coconut source)
            if _coconut_case_name_0 in ("JSONB", "UUID"):  #332 (line in Coconut source)
                return "VARCHAR"  #332 (line in Coconut source)
        if _coconut.isinstance(tp, SqlOther):  #333 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #333 (line in Coconut source)
            return _coconut_case_name_1  #333 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #334 (line in Coconut source)
        return str(_coconut_case_tp_1)  #334 (line in Coconut source)


else:  #317 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'SqlType', "return": 'str'})  #317 (line in Coconut source)
    def showSqlType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #317 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #317 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #317 (line in Coconut source)
        if not TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #317 (line in Coconut source)
        if not _coconut_match_check_1:  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SqlString if TYPE_CHECKING or _coconut_type(SqlString) is _coconut_type else _coconut_checkable(SqlString)):  #322 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_1 = True  #322 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #322 (line in Coconut source)
                        _coconut_match_check_1 = None  #322 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, SqlString, 'SqlString', 0, ())  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)

                return "VARCHAR"  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #323 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, (SqlInt32, SqlInt64)):  #323 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_17  #323 (line in Coconut source)
                    if not _coconut_match_kwargs:  #323 (line in Coconut source)
                        _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #323 (line in Coconut source)

                return "INTEGER"  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, SqlReal if TYPE_CHECKING or _coconut_type(SqlReal) is _coconut_type else _coconut_checkable(SqlReal)):  #324 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_1 = True  #324 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #324 (line in Coconut source)
                        _coconut_match_check_1 = None  #324 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, SqlReal, 'SqlReal', 0, ())  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)

                return "REAL"  #324 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, SqlNumeric if TYPE_CHECKING or _coconut_type(SqlNumeric) is _coconut_type else _coconut_checkable(SqlNumeric)):  #325 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_precision = _coconut_match_temp_21[0]  #325 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_21[1]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_1 = True  #325 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #325 (line in Coconut source)
                        _coconut_match_check_1 = None  #325 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, SqlNumeric, 'SqlNumeric', 2, ())  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                precision = _coconut_match_set_name_precision  #325 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #325 (line in Coconut source)

                return f"NUMERIC({precision},{scale})"  #325 (line in Coconut source)

        if not _coconut_match_check_1:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, SqlDay if TYPE_CHECKING or _coconut_type(SqlDay) is _coconut_type else _coconut_checkable(SqlDay)):  #326 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_1 = True  #326 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #326 (line in Coconut source)
                        _coconut_match_check_1 = None  #326 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, SqlDay, 'SqlDay', 0, ())  #326 (line in Coconut source)
            if _coconut_match_check_1:  #326 (line in Coconut source)

                return "DATE"  #326 (line in Coconut source)

        if not _coconut_match_check_1:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, SqlTime if TYPE_CHECKING or _coconut_type(SqlTime) is _coconut_type else _coconut_checkable(SqlTime)):  #327 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_1 = True  #327 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #327 (line in Coconut source)
                        _coconut_match_check_1 = None  #327 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, SqlTime, 'SqlTime', 0, ())  #327 (line in Coconut source)
            if _coconut_match_check_1:  #327 (line in Coconut source)

                return "TIME"  #327 (line in Coconut source)

        if not _coconut_match_check_1:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, SqlDayTime if TYPE_CHECKING or _coconut_type(SqlDayTime) is _coconut_type else _coconut_checkable(SqlDayTime)):  #328 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_1 = True  #328 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #328 (line in Coconut source)
                        _coconut_match_check_1 = None  #328 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, SqlDayTime, 'SqlDayTime', 0, ())  #328 (line in Coconut source)
            if _coconut_match_check_1:  #328 (line in Coconut source)

                return "TIMESTAMP"  #328 (line in Coconut source)

        if not _coconut_match_check_1:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, SqlBlob if TYPE_CHECKING or _coconut_type(SqlBlob) is _coconut_type else _coconut_checkable(SqlBlob)):  #329 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_1 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #329 (line in Coconut source)
                        _coconut_match_check_1 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, SqlBlob, 'SqlBlob', 0, ())  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)

                return "BLOB"  #329 (line in Coconut source)

        if not _coconut_match_check_1:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SqlBool if TYPE_CHECKING or _coconut_type(SqlBool) is _coconut_type else _coconut_checkable(SqlBool)):  #330 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_1 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #330 (line in Coconut source)
                        _coconut_match_check_1 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, SqlBool, 'SqlBool', 0, ())  #330 (line in Coconut source)
            if _coconut_match_check_1:  #330 (line in Coconut source)

                return "BOOLEAN"  #330 (line in Coconut source)


        if not _coconut_match_check_1:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SqlOther if TYPE_CHECKING or _coconut_type(SqlOther) is _coconut_type else _coconut_checkable(SqlOther)):  #332 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_32, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_1 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #332 (line in Coconut source)
                        _coconut_match_check_1 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, SqlOther, 'SqlOther', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)
                name = _coconut_match_set_name_name  #332 (line in Coconut source)
                if name in ("JSONB", "UUID"):  #332 (line in Coconut source)

                    return "VARCHAR"  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_1 = False  #332 (line in Coconut source)

        if not _coconut_match_check_1:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #333 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_14 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, SqlOther if TYPE_CHECKING or _coconut_type(SqlOther) is _coconut_type else _coconut_checkable(SqlOther))):  #333 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, SqlOther, 'SqlOther', 1) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #333 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_34[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_1 = True  #333 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #333 (line in Coconut source)
                        _coconut_match_check_1 = None  #333 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, SqlOther, 'SqlOther', 1, ())  #333 (line in Coconut source)
            if _coconut_match_check_1:  #333 (line in Coconut source)
                name = _coconut_match_set_name_name  #333 (line in Coconut source)

                return name  #333 (line in Coconut source)

        if not _coconut_match_check_1:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #334 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_35  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_match_check_1:  #334 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #334 (line in Coconut source)

                return str(tp)  #334 (line in Coconut source)



        if not _coconut_match_check_1:  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlType', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #317 (line in Coconut source)




if TYPE_CHECKING:  #337 (line in Coconut source)
    def _cascade_sql(event: str, action: Maybe[CascadeAction]) -> str:  #337 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #337 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #337 (line in Coconut source)
                pass  #337 (line in Coconut source)
            elif _coconut.isinstance(action, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #337 (line in Coconut source)
                _coconut.match_unhandled(action)  #337 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Cascade, 0)[0] or Cascade) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Restrict, 0)[0] or Restrict) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetNull, 0)[0] or SetNull) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetDefault, 0)[0] or SetDefault):  #337 (line in Coconut source)
                    pass  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #337 (line in Coconut source)
            else:  #337 (line in Coconut source)
                _coconut.match_must_be_total(action)  #337 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #339 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_8):  #339 (line in Coconut source)
            return ""  #339 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Cascade, _coconut.typing.cast(Cascade, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #340 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #340 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #340 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_9)  #340 (line in Coconut source)
            return f" ON {event} CASCADE"  #340 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Restrict, _coconut.typing.cast(Restrict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #341 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #341 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #341 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_10)  #341 (line in Coconut source)
            return f" ON {event} RESTRICT"  #341 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(SetNull, _coconut.typing.cast(SetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #342 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #342 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #342 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_11)  #342 (line in Coconut source)
            return f" ON {event} SET NULL"  #342 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(SetDefault, _coconut.typing.cast(SetDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #343 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #343 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #343 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_12)  #343 (line in Coconut source)
            return f" ON {event} SET DEFAULT"  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    @_coconut_match_params('2 event, action', {"event": 'str', "action": 'Maybe[CascadeAction]', "return": 'str'})  #337 (line in Coconut source)
    def _cascade_sql(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        if not TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_sentinel  #337 (line in Coconut source)
        if not _coconut_match_check_2:  #339 (line in Coconut source)
            if _coconut_match_args_len == 2:  #339 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #339 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_2 = True  #339 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #339 (line in Coconut source)
                        _coconut_match_check_2 = None  #339 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_37, Nothing, 'Nothing', 0, ())  #339 (line in Coconut source)
            if _coconut_match_check_2:  #339 (line in Coconut source)

                return ""  #339 (line in Coconut source)

        if not _coconut_match_check_2:  #340 (line in Coconut source)
            if not TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #340 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #340 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #340 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #340 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #340 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #340 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_36[0]  #340 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_40, Cascade if TYPE_CHECKING or _coconut_type(Cascade) is _coconut_type else _coconut_checkable(Cascade)):  #340 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                                if _coconut_match_temp_41 is not None:  #340 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                                        _coconut_match_check_2 = True  #340 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #340 (line in Coconut source)
                                    _coconut_match_check_2 = None  #340 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_40, Cascade, 'Cascade', 0, ())  #340 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #340 (line in Coconut source)
                            _coconut_match_check_2 = None  #340 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #340 (line in Coconut source)
                if _coconut_match_check_2:  #340 (line in Coconut source)
                    event = _coconut_match_set_name_event  #340 (line in Coconut source)

                    return f" ON {event} CASCADE"  #340 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #341 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #341 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #341 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #341 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #341 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #341 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[0]  #341 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Restrict if TYPE_CHECKING or _coconut_type(Restrict) is _coconut_type else _coconut_checkable(Restrict)):  #341 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #341 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                        _coconut_match_check_2 = True  #341 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #341 (line in Coconut source)
                                    _coconut_match_check_2 = None  #341 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_44, Restrict, 'Restrict', 0, ())  #341 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #341 (line in Coconut source)
                            _coconut_match_check_2 = None  #341 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_42, Just, 'Just', 1, ())  #341 (line in Coconut source)
                if _coconut_match_check_2:  #341 (line in Coconut source)
                    event = _coconut_match_set_name_event  #341 (line in Coconut source)

                    return f" ON {event} RESTRICT"  #341 (line in Coconut source)

        if not _coconut_match_check_2:  #342 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #342 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #342 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #342 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_46, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #342 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #342 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #342 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[0]  #342 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, SetNull if TYPE_CHECKING or _coconut_type(SetNull) is _coconut_type else _coconut_checkable(SetNull)):  #342 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #342 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                        _coconut_match_check_2 = True  #342 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #342 (line in Coconut source)
                                    _coconut_match_check_2 = None  #342 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_48, SetNull, 'SetNull', 0, ())  #342 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #342 (line in Coconut source)
                            _coconut_match_check_2 = None  #342 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_46, Just, 'Just', 1, ())  #342 (line in Coconut source)
                if _coconut_match_check_2:  #342 (line in Coconut source)
                    event = _coconut_match_set_name_event  #342 (line in Coconut source)

                    return f" ON {event} SET NULL"  #342 (line in Coconut source)

        if not _coconut_match_check_2:  #343 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #343 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #343 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #343 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #343 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #343 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #343 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51[0]  #343 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_52, SetDefault if TYPE_CHECKING or _coconut_type(SetDefault) is _coconut_type else _coconut_checkable(SetDefault)):  #343 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                                if _coconut_match_temp_53 is not None:  #343 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                        _coconut_match_check_2 = True  #343 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #343 (line in Coconut source)
                                    _coconut_match_check_2 = None  #343 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_52, SetDefault, 'SetDefault', 0, ())  #343 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #343 (line in Coconut source)
                            _coconut_match_check_2 = None  #343 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_50, Just, 'Just', 1, ())  #343 (line in Coconut source)
                if _coconut_match_check_2:  #343 (line in Coconut source)
                    event = _coconut_match_set_name_event  #343 (line in Coconut source)

                    return f" ON {event} SET DEFAULT"  #343 (line in Coconut source)



        if not _coconut_match_check_2:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cascade_sql', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #337 (line in Coconut source)




def _default_sql(field: FieldDef) -> str:  #346 (line in Coconut source)
    return (f" DEFAULT {field.fieldDefault.x}" if (isinstance)(field.fieldDefault, Just) else "")  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_sql)  #346 (line in Coconut source)


def _column_sql(field: FieldDef, temporary: bool) -> str:  #351 (line in Coconut source)
    reference = (  #352 (line in Coconut source)
        f" REFERENCES {_escape(entityDef(field.fieldReference.x).entityDB)}"  #353 (line in Coconut source)
        + _cascade_sql("DELETE", field.fieldOnDelete)  #354 (line in Coconut source)
        + _cascade_sql("UPDATE", field.fieldOnUpdate)  #355 (line in Coconut source)
        ) if (isinstance)(field.fieldReference, Just) and not temporary else ""  #356 (line in Coconut source)
    null = " NULL" if field.fieldNullable else " NOT NULL"  #357 (line in Coconut source)
    return f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)}{null}{_default_sql(field)}{reference}"  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_sql)  #351 (line in Coconut source)


def _unique_sql(found: UniqueDef) -> str:  #361 (line in Coconut source)
    columns = ",".join([_escape(name) for _, name in found.uniqueFields])  #362 (line in Coconut source)
    return f"CONSTRAINT {_escape(found.uniqueDBName)} UNIQUE ({columns})"  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_sql)  #361 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _create_table(definition: EntityDef, name: str, temporary: bool=False) -> str:  #366 (line in Coconut source)
    _coconut_where_columns_0 = [_column_sql(field, temporary) for field in definition.entityFields]  #376 (line in Coconut source)
    _coconut_where_keys_0 = ",".join([_escape(field.fieldDB) for field in definition.entityPrimary])  #377 (line in Coconut source)

    def _coconut_where__table_sql_0(parts: T.List[str]) -> str:  #379 (line in Coconut source)
        _coconut_where_rows_0 = ",".join(parts + list(map(_unique_sql, definition.entityUniques)))  #381 (line in Coconut source)


        return f"CREATE{' TEMP' if temporary else ''} TABLE {_escape(name)}({_coconut_where_rows_0})"  #380 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__table_sql_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #379 (line in Coconut source)


    _coconut_case_match_to_0 = definition.entityId  #367 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #368 (line in Coconut source)
    if TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #368 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #368 (line in Coconut source)
        field = _coconut.unmatched  #368 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #368 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #368 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_54[0]  #368 (line in Coconut source)
            _coconut_case_match_check_0 = True  #368 (line in Coconut source)
    if _coconut_case_match_check_0:  #368 (line in Coconut source)
        field = _coconut_match_set_name_field  #368 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #368 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where__table_sql_0)([f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)} PRIMARY KEY{_default_sql(field)}",  #370 (line in Coconut source)
                *_coconut_where_columns_0])  #371 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #374 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #374 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #374 (line in Coconut source)
                _coconut_case_match_check_0 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #374 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where__table_sql_0)([*_coconut_where_columns_0, f"PRIMARY KEY ({_coconut_where_keys_0})"])  #374 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #367 (line in Coconut source)
                _coconut.match_already_handled()  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #367 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #367 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_table)  #366 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _migration(conn: _sqlite3.Connection, definition: EntityDef) -> CautiousMigration:  #384 (line in Coconut source)
    """What makes a table be as its definition says, by comparing it with how it was made."""  #385 (line in Coconut source)
    table = definition.entityDB  #386 (line in Coconut source)
    new_sql = _create_table(definition, table)  #387 (line in Coconut source)
    _coconut_case_match_to_1 = conn.execute(  #388 (line in Coconut source)
        "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)  #389 (line in Coconut source)
        ).fetchone()  #390 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #391 (line in Coconut source)
    if TYPE_CHECKING:  #391 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #391 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #391 (line in Coconut source)
        _coconut_case_match_check_1 = True  #391 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #391 (line in Coconut source)
        return [(False, new_sql),]  #391 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #392 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #392 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == new_sql):  #392 (line in Coconut source)
            _coconut_case_match_check_1 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #392 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==new_sql,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #392 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #392 (line in Coconut source)
            return []  #392 (line in Coconut source)
    return _coconut_tail_call_of(_copy_table)(conn, definition, new_sql)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_migration)  #384 (line in Coconut source)


def _copy_table(  #396 (line in Coconut source)
    conn: _sqlite3.Connection,  #397 (line in Coconut source)
    definition: EntityDef,  #398 (line in Coconut source)
    new_sql: str  #399 (line in Coconut source)
    ) -> CautiousMigration:  #400 (line in Coconut source)
    """SQLite can't change most of a table, so this copies it, makes it again, and copies it back."""  #401 (line in Coconut source)
    table, backup = (  #402 (line in Coconut source)
        _escape(definition.entityDB), _escape(definition.entityDB + "_backup"))  #403 (line in Coconut source)
    old = [row[1] for row in conn.execute(f"PRAGMA table_info({table})")]  #405 (line in Coconut source)
    new = [field.fieldDB for field in keyAndEntityFields(definition)]  #406 (line in Coconut source)
    names = ",".join([_escape(name) for name in new if name in old])  #407 (line in Coconut source)
    all_names = ",".join(map(_escape, new))  #408 (line in Coconut source)
    lost = [  #409 (line in Coconut source)
        name  #410 (line in Coconut source)
        for name in old  #411 (line in Coconut source)
        if name not in new and name not in definition.entitySafeToRemove]  #412 (line in Coconut source)
    return [  #414 (line in Coconut source)
        (False, "PRAGMA defer_foreign_keys = ON"), (  #415 (line in Coconut source)
            False,  #417 (line in Coconut source)
            _create_table(  #418 (line in Coconut source)
                definition._replace(entityUniques=()),  #419 (line in Coconut source)
                definition.entityDB + "_backup",  #420 (line in Coconut source)
                True)),  #421 (line in Coconut source)
        (False, f"INSERT INTO {backup}({names}) SELECT {names} FROM {table}"),  #424 (line in Coconut source)
        (bool(lost) or _would_cascade(conn, definition.entityDB), f"DROP TABLE {table}"),  #425 (line in Coconut source)
        (False, new_sql),  #426 (line in Coconut source)
        (False, f"INSERT INTO {table}({all_names}) SELECT {all_names} FROM {backup}"),  #427 (line in Coconut source)
        (False, f"DROP TABLE {backup}")]  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_table)  #396 (line in Coconut source)


def _would_cascade(conn: _sqlite3.Connection, table: str) -> bool:  #432 (line in Coconut source)
    """Whether dropping a table would change the rows of others that refer to it."""  #433 (line in Coconut source)
    return conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1 and any(  #434 (line in Coconut source)
        (reference[2] == table and reference[6] not in ("NO ACTION", "RESTRICT")  #435 (line in Coconut source)
        for (other,) in conn.execute(  #436 (line in Coconut source)
            "SELECT name FROM sqlite_master WHERE type='table'"  #437 (line in Coconut source)
        ).fetchall()  #438 (line in Coconut source)
        for reference in conn.execute(f"PRAGMA foreign_key_list({_escape(other)})")))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_would_cascade)  #432 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _insert_sql(definition: EntityDef, sql: str) -> InsertSqlResult:  #443 (line in Coconut source)
    names = ",".join([_escape(field.fieldDB) for field in getEntityKeyFields(definition)])  #444 (line in Coconut source)
    return _coconut_tail_call_of(ISRInsertGet)(  #445 (line in Coconut source)
        sql,  #446 (line in Coconut source)
        f"SELECT {names} FROM {_escape(definition.entityDB)} WHERE _ROWID_=last_insert_rowid()")  #447 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #443 (line in Coconut source)


class SqliteConnectionInfo(_coconut.NamedTuple("SqliteConnectionInfo", [("sqlConnectionStr", 'str'), ("walEnabled", 'bool'), ("fkEnabled", 'bool'), ("extraPragmas", 'T.Tuple[str, ...]')])):  #454 (line in Coconut source)
    """
    data SqliteConnectionInfo
      = SqliteConnectionInfo { _sqlConnectionStr :: Text, _walEnabled, _fkEnabled :: Bool, _extraPragmas :: [Text] }
    -- how to open a database: whether to use write-ahead logging, and to
    --  check foreign keys. A migration of a table that others refer to with
    --  onDelete is safe only if they're not checked
    """  #466 (line in Coconut source)


    __slots__ = ()  #454 (line in Coconut source)
    _coconut_is_data = True  #454 (line in Coconut source)
    __match_args__ = ('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas')  #454 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #454 (line in Coconut source)
    def __eq__(self, other):  #454 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #454 (line in Coconut source)
    def __hash__(self):  #454 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        sqlConnectionStr: str  #454 (line in Coconut source)
        walEnabled: bool  #454 (line in Coconut source)
        fkEnabled: bool  #454 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]  #454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #454 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas,) = _coconut.data_field_getters(4)  #454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #454 (line in Coconut source)
    def __new__(cls,  #454 (line in Coconut source)
        sqlConnectionStr: str,  #455 (line in Coconut source)
        walEnabled: bool=True,  #456 (line in Coconut source)
        fkEnabled: bool=True,  #457 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]=()):  #458 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas))  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #454 (line in Coconut source)
        _field_defaults = {"walEnabled": __new__.__defaults__[0], "fkEnabled": __new__.__defaults__[1], "extraPragmas": __new__.__defaults__[2]}  #454 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas'))  #454 (line in Coconut source)

def mkSqliteConnectionInfo(path: str) -> SqliteConnectionInfo:  #469 (line in Coconut source)
    """
    mkSqliteConnectionInfo :: Text -> SqliteConnectionInfo
    """  #472 (line in Coconut source)
    return SqliteConnectionInfo(path)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSqliteConnectionInfo)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def wrapConnection(conn: _simple.Connection) -> SqlBackend:  #476 (line in Coconut source)
    """
    wrapConnection :: Connection -> LogFunc -> IO SqlBackend
    -- a connection of Database.SQLite.Simple's, which can also go on being used itself
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(SqlBackend)(  #481 (line in Coconut source)
        connExecute=lambda sql, values: _run(conn, sql, values).__fmap__(  #482 (line in Coconut source)
            lambda cursor: max(cursor.rowcount, 0)),  #483 (line in Coconut source)
        connQuery=lambda sql, values: _query(conn, sql, values),  #485 (line in Coconut source)
        connMigrateSql=lambda definition: IO(  #486 (line in Coconut source)
            lambda: _migration(conn.connectionHandle, definition)),  #487 (line in Coconut source)
        connBegin=lambda level: _begin(conn, level),  #489 (line in Coconut source)
        connCommit=_simple.execute_(conn, "COMMIT"),  #490 (line in Coconut source)
        connRollback=IO(lambda: conn.connectionHandle.rollback()).__fmap__(const(())),  #491 (line in Coconut source)
        connClose=_simple.close(conn),  #492 (line in Coconut source)
        connEscape=_escape,  #493 (line in Coconut source)
        connInsertSql=_insert_sql,  #494 (line in Coconut source)
        # (and RETURNING, which is newer)
        connOnConflict=_sqlite3.sqlite_version_info >= (3, 35),  #496 (line in Coconut source)
        connNoLimit="LIMIT -1",  #497 (line in Coconut source)
        connRDBMS="sqlite",  #498 (line in Coconut source)
        connMaxParams=999,  #499 (line in Coconut source)
        connLogFunc=nothing,  #500 (line in Coconut source)
        connUnderlying=conn)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapConnection)  #476 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _run(  #505 (line in Coconut source)
    conn: _simple.Connection,  #506 (line in Coconut source)
    sql: str,  #507 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #508 (line in Coconut source)
    ) -> IO[_sqlite3.Cursor]:  #509 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: conn.connectionHandle.execute(sql, list(map(_to_sqlite, values))))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #505 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def _query(  #513 (line in Coconut source)
    conn: _simple.Connection,  #514 (line in Coconut source)
    sql: str,  #515 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #516 (line in Coconut source)
    ) -> Acquire[T.Iterator[Row]]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquire(  #518 (line in Coconut source)
        _run(conn, sql, values), lambda cursor: IO(lambda: cursor.close()).__fmap__(const(()))  #519 (line in Coconut source)
        ).__fmap__)(_coconut_builtin_partial(map, _row))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #513 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _begin(conn: _simple.Connection, level: Maybe[IsolationLevel]) -> IO[Unit]:  #523 (line in Coconut source)
    dirty = level == Just(ReadUncommitted())  #524 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_simple.execute_(conn, f"PRAGMA read_uncommitted = {int(dirty)}"), _simple.execute_(conn, "BEGIN"))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin)  #523 (line in Coconut source)


@do  #531 (line in Coconut source)
@_coconut_lazy_annotated  #532 (line in Coconut source)
async def _open(info: SqliteConnectionInfo) -> IO[SqlBackend]:  #532 (line in Coconut source)
    conn = await _simple.open(info.sqlConnectionStr)  #533 (line in Coconut source)
    await mapM_(_coconut_partial(_simple.execute_, conn), [  #534 (line in Coconut source)
        f"PRAGMA foreign_keys = {'ON' if info.fkEnabled else 'OFF'}",  #535 (line in Coconut source)
        *(["PRAGMA journal_mode = WAL",] if info.walEnabled else []),  #536 (line in Coconut source)
        *info.extraPragmas])  #537 (line in Coconut source)
    return IO.__pure__(wrapConnection(conn))  #539 (line in Coconut source)



@_coconut_tco  #542 (line in Coconut source)
def retryOnBusy(action: T.Any) -> T.Any:  #542 (line in Coconut source)
    """
    retryOnBusy :: (MonadUnliftIO m, MonadLoggerIO m) => m a -> m a
    -- does something again while another connection is using the database,
    --  waiting for longer each time, up to a second, and 20 times at most
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _retrying(run(action), 20, 1000))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnBusy)  #542 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _retrying(io: IO[T.Any], left: int, delay: int) -> IO[T.Any]:  #551 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #552 (line in Coconut source)
        (lambda exc: Just(()) if left > 0 and _is_busy(exc) else nothing),  #553 (line in Coconut source)
        io,  #554 (line in Coconut source)
        lambda _: (seqM)(threadDelay(delay), _retrying(io, left - 1, min(2 * delay, 10**6))))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retrying)  #551 (line in Coconut source)


def _is_busy(exc: BaseException) -> bool:  #559 (line in Coconut source)
    return ((isinstance)(exc, _sqlite3.OperationalError) and "is locked" in str(exc))  #560 (line in Coconut source)


#: waitForDatabase :: (MonadUnliftIO m, MonadLoggerIO m) => ReaderT backend m ()
#: -- waits until the database can be used
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_busy)  #559 (line in Coconut source)


waitForDatabase: SqlPersistT[Unit] = retryOnBusy(rawExecute("SELECT 42", []))  #566 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #566 (line in Coconut source)


class ForeignKeyViolation(_coconut.NamedTuple("ForeignKeyViolation", [("foreignKeyTable", 'str'), ("foreignKeyColumn", 'str'), ("foreignKeyRowId", 'int')])):  #569 (line in Coconut source)
    """
    data ForeignKeyViolation = ForeignKeyViolation { foreignKeyTable, foreignKeyColumn :: Text, foreignKeyRowId :: Int64 }
    -- a row that refers to one that isn't there
    """  #577 (line in Coconut source)


    #: checkForeignKeys :: MonadResource m => ConduitM () ForeignKeyViolation m ()
    #: -- the rows that refer to ones that aren't there, which there can be if fkEnabled was False
    __slots__ = ()  #569 (line in Coconut source)
    _coconut_is_data = True  #569 (line in Coconut source)
    __match_args__ = ('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId')  #569 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #569 (line in Coconut source)
    def __eq__(self, other):  #569 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #569 (line in Coconut source)
    def __hash__(self):  #569 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #569 (line in Coconut source)
    if not TYPE_CHECKING:  #569 (line in Coconut source)
        foreignKeyTable: str  #569 (line in Coconut source)
        foreignKeyColumn: str  #569 (line in Coconut source)
        foreignKeyRowId: int  #569 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #569 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #569 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #569 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #569 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #569 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreignKeyTable, foreignKeyColumn, foreignKeyRowId,) = _coconut.data_field_getters(3)  #569 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #569 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId'))  #569 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def _coconut_lambda_0(row: T.Any):  #583 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ForeignKeyViolation(row[1][0], row[2][0], row[0][0]))  #583 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #582 (line in Coconut source)




checkForeignKeys: ConduitT[T.Any, ForeignKeyViolation, Unit] = conduitQuery(  #582 (line in Coconut source)
    (_coconut_lambda_0),  #583 (line in Coconut source)
    lambda _: (  #584 (line in Coconut source)
        'SELECT origin.rowid, origin."table", group_concat(foreignkeys."from") FROM pragma_foreign_key_check() AS origin '  #585 (line in Coconut source)
        + 'INNER JOIN pragma_foreign_key_list(origin."table") AS foreignkeys '  #586 (line in Coconut source)
        + 'ON origin.fkid = foreignkeys.id AND origin.parent = foreignkeys."table" GROUP BY origin."table", origin.rowid', []))  #587 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #582 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #593 (line in Coconut source)

@_coconut_tco  #597 (line in Coconut source)
def withSqliteConn(path: str, use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #593 (line in Coconut source)
    """
    withSqliteConn :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> (SqlBackend -> m a) -> m a
    -- ":memory:" is a new database that's only in memory
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(mkSqliteConnectionInfo(path), use)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConn)  #593 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #601 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def withSqliteConnInfo(  #601 (line in Coconut source)
    info: SqliteConnectionInfo,  #602 (line in Coconut source)
    use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_1]]  #603 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #604 (line in Coconut source)
    """
    withSqliteConnInfo :: SqliteConnectionInfo -> (SqlBackend -> m a) -> m a
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(withSqlConn)(_open(info), use)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConnInfo)  #601 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def createSqlitePool(path: str, size: int) -> IO[ConnectionPool]:  #611 (line in Coconut source)
    """
    createSqlitePool :: (MonadLoggerIO m, MonadUnliftIO m) => Text -> Int -> m (Pool SqlBackend)
    -- each connection to ":memory:" would have a database of its own, so use
    --  at most one for that
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(createSqlitePoolFromInfo)(mkSqliteConnectionInfo(path), size)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePool)  #611 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def createSqlitePoolFromInfo(  #620 (line in Coconut source)
    info: SqliteConnectionInfo,  #621 (line in Coconut source)
    size: int  #622 (line in Coconut source)
    ) -> IO[ConnectionPool]:  #623 (line in Coconut source)
    """
    createSqlitePoolFromInfo :: SqliteConnectionInfo -> Int -> m (Pool SqlBackend)
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(info), size)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePoolFromInfo)  #620 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #630 (line in Coconut source)

@_coconut_tco  #633 (line in Coconut source)
def withSqlitePool(path: str, size: int, use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #630 (line in Coconut source)
    """
    withSqlitePool :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(withSqlitePoolInfo)(mkSqliteConnectionInfo(path), size, use)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePool)  #630 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #637 (line in Coconut source)

@_coconut_tco  #644 (line in Coconut source)
def withSqlitePoolInfo(  #637 (line in Coconut source)
    info: SqliteConnectionInfo,  #638 (line in Coconut source)
    size: int,  #639 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_3]]  #640 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #641 (line in Coconut source)
    """
    withSqlitePoolInfo :: SqliteConnectionInfo -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(info), size, use)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePoolInfo)  #637 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #652 (line in Coconut source)
def runSqlite(path: str, action: SqlPersistT[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #648 (line in Coconut source)
    """
    runSqlite :: MonadUnliftIO m => Text -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    -- opens a database, and runs an action in a transaction
    """  #652 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConn)(path, _coconut_partial(runSqlConn, action))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlite)  #648 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #656 (line in Coconut source)

@_coconut_tco  #659 (line in Coconut source)
def runSqliteInfo(info: SqliteConnectionInfo, action: SqlPersistT[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #656 (line in Coconut source)
    """
    runSqliteInfo :: SqliteConnectionInfo -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(info, _coconut_partial(runSqlConn, action))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqliteInfo)  #656 (line in Coconut source)


__all__ = [  #663 (line in Coconut source)
    "retryOnBusy",  #664 (line in Coconut source)
    "waitForDatabase",  #665 (line in Coconut source)
    "ForeignKeyViolation",  #666 (line in Coconut source)
    "checkForeignKeys",  #667 (line in Coconut source)
    "showSqlType",  #668 (line in Coconut source)
    "SqliteConnectionInfo",  #669 (line in Coconut source)
    "mkSqliteConnectionInfo",  #670 (line in Coconut source)
    "wrapConnection",  #671 (line in Coconut source)
    "withSqliteConn",  #672 (line in Coconut source)
    "withSqliteConnInfo",  #673 (line in Coconut source)
    "createSqlitePool",  #674 (line in Coconut source)
    "createSqlitePoolFromInfo",  #675 (line in Coconut source)
    "withSqlitePool",  #676 (line in Coconut source)
    "withSqlitePoolInfo",  #677 (line in Coconut source)
    "runSqlite",  #678 (line in Coconut source)
    "runSqliteInfo",  #679 (line in Coconut source)
    "listToJSON",  #680 (line in Coconut source)
    "mapToJSON",  #681 (line in Coconut source)
    "derivePersistField",  #682 (line in Coconut source)
    "PersistValue",  #683 (line in Coconut source)
    "toPersistValue",  #684 (line in Coconut source)
    "fromPersistValueError",  #685 (line in Coconut source)
    "fromPersistValue",  #686 (line in Coconut source)
    "SqlType",  #687 (line in Coconut source)
    "sqlType",  #688 (line in Coconut source)
    "Key",  #689 (line in Coconut source)
    "toSqlKey",  #690 (line in Coconut source)
    "fromSqlKey",  #691 (line in Coconut source)
    "keyToValues",  #692 (line in Coconut source)
    "keyFromValues",  #693 (line in Coconut source)
    "Entity",  #694 (line in Coconut source)
    "EntityField",  #695 (line in Coconut source)
    "EntityFields",  #696 (line in Coconut source)
    "entityFields",  #697 (line in Coconut source)
    "persistIdField",  #698 (line in Coconut source)
    "CascadeAction",  #699 (line in Coconut source)
    "FieldDef",  #700 (line in Coconut source)
    "UniqueDef",  #701 (line in Coconut source)
    "EntityDef",  #702 (line in Coconut source)
    "entity",  #703 (line in Coconut source)
    "toDatabaseName",  #704 (line in Coconut source)
    "entityDef",  #705 (line in Coconut source)
    "getEntityKeyFields",  #706 (line in Coconut source)
    "keyAndEntityFields",  #707 (line in Coconut source)
    "persistFieldDef",  #708 (line in Coconut source)
    "toPersistFields",  #709 (line in Coconut source)
    "fromPersistValues",  #710 (line in Coconut source)
    "fromEntityValues",  #711 (line in Coconut source)
    "Unique",  #712 (line in Coconut source)
    "unique",  #713 (line in Coconut source)
    "persistUniqueKeys",  #714 (line in Coconut source)
    "persistUniqueToFieldNames",  #715 (line in Coconut source)
    "persistUniqueToValues",  #716 (line in Coconut source)
    "PersistFilter",  #717 (line in Coconut source)
    "Filter",  #718 (line in Coconut source)
    "PersistUpdate",  #719 (line in Coconut source)
    "Update",  #720 (line in Coconut source)
    "SelectOpt",  #721 (line in Coconut source)
    "limitOffsetOrder",  #722 (line in Coconut source)
    "PersistException",  #723 (line in Coconut source)
    "PersistError",  #724 (line in Coconut source)
    "PersistMarshalError",  #725 (line in Coconut source)
    "PersistInvalidField",  #726 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #727 (line in Coconut source)
    "OnlyUniqueException",  #728 (line in Coconut source)
    "UpdateException",  #729 (line in Coconut source)
    "KeyNotFound",  #730 (line in Coconut source)
    "UpsertError",  #731 (line in Coconut source)
    "get",  #732 (line in Coconut source)
    "getEntity",  #733 (line in Coconut source)
    "getJust",  #734 (line in Coconut source)
    "getJustEntity",  #735 (line in Coconut source)
    "getMany",  #736 (line in Coconut source)
    "getBy",  #737 (line in Coconut source)
    "existsBy",  #738 (line in Coconut source)
    "getByValue",  #739 (line in Coconut source)
    "selectList",  #740 (line in Coconut source)
    "selectFirst",  #741 (line in Coconut source)
    "selectSource",  #742 (line in Coconut source)
    "selectKeysList",  #743 (line in Coconut source)
    "selectKeys",  #744 (line in Coconut source)
    "count",  #745 (line in Coconut source)
    "exists",  #746 (line in Coconut source)
    "belongsTo",  #747 (line in Coconut source)
    "belongsToJust",  #748 (line in Coconut source)
    "insert",  #749 (line in Coconut source)
    "insert_",  #750 (line in Coconut source)
    "insertMany",  #751 (line in Coconut source)
    "insertMany_",  #752 (line in Coconut source)
    "insertEntityMany",  #753 (line in Coconut source)
    "insertKey",  #754 (line in Coconut source)
    "insertEntity",  #755 (line in Coconut source)
    "insertRecord",  #756 (line in Coconut source)
    "insertUnique",  #757 (line in Coconut source)
    "insertUniqueEntity",  #758 (line in Coconut source)
    "insertBy",  #759 (line in Coconut source)
    "replace",  #760 (line in Coconut source)
    "update",  #761 (line in Coconut source)
    "updateGet",  #762 (line in Coconut source)
    "updateWhere",  #763 (line in Coconut source)
    "updateWhereCount",  #764 (line in Coconut source)
    "delete",  #765 (line in Coconut source)
    "deleteBy",  #766 (line in Coconut source)
    "deleteWhere",  #767 (line in Coconut source)
    "deleteWhereCount",  #768 (line in Coconut source)
    "repsert",  #769 (line in Coconut source)
    "repsertMany",  #770 (line in Coconut source)
    "upsert",  #771 (line in Coconut source)
    "upsertBy",  #772 (line in Coconut source)
    "putMany",  #773 (line in Coconut source)
    "onlyUnique",  #774 (line in Coconut source)
    "checkUnique",  #775 (line in Coconut source)
    "checkUniqueUpdateable",  #776 (line in Coconut source)
    "replaceUnique",  #777 (line in Coconut source)
    "IsolationLevel",  #778 (line in Coconut source)
    "SqlBackend",  #779 (line in Coconut source)
    "setConnLogFunc",  #780 (line in Coconut source)
    "withBackend",  #781 (line in Coconut source)
    "rawExecute",  #782 (line in Coconut source)
    "rawExecuteCount",  #783 (line in Coconut source)
    "rawQueryRes",  #784 (line in Coconut source)
    "rawQuery",  #785 (line in Coconut source)
    "Single",  #786 (line in Coconut source)
    "rawSql",  #787 (line in Coconut source)
    "FilterTablePrefix",  #788 (line in Coconut source)
    "filterClause",  #789 (line in Coconut source)
    "filterClauseWithVals",  #790 (line in Coconut source)
    "showSqlFilter",  #791 (line in Coconut source)
    "orderClause",  #792 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #793 (line in Coconut source)
    "PersistUnsafeMigrationException",  #794 (line in Coconut source)
    "migrate",  #795 (line in Coconut source)
    "migrateModels",  #796 (line in Coconut source)
    "reportError",  #797 (line in Coconut source)
    "reportErrors",  #798 (line in Coconut source)
    "addMigration",  #799 (line in Coconut source)
    "addMigrations",  #800 (line in Coconut source)
    "runSqlCommand",  #801 (line in Coconut source)
    "parseMigration",  #802 (line in Coconut source)
    "getMigration",  #803 (line in Coconut source)
    "showMigration",  #804 (line in Coconut source)
    "printMigration",  #805 (line in Coconut source)
    "runMigration",  #806 (line in Coconut source)
    "runMigrationQuiet",  #807 (line in Coconut source)
    "runMigrationSilent",  #808 (line in Coconut source)
    "runMigrationUnsafe",  #809 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #810 (line in Coconut source)
    "runSqlConn",  #811 (line in Coconut source)
    "runSqlConnWithIsolation",  #812 (line in Coconut source)
    "runSqlPool",  #813 (line in Coconut source)
    "runSqlPoolWithIsolation",  #814 (line in Coconut source)
    "runSqlPoolNoTransaction",  #815 (line in Coconut source)
    "runSqlPersistMPool",  #816 (line in Coconut source)
    "runSqlPersistM",  #817 (line in Coconut source)
    "withSqlConn",  #818 (line in Coconut source)
    "createSqlPool",  #819 (line in Coconut source)
    "withSqlPool",  #820 (line in Coconut source)
    "transactionSave",  #821 (line in Coconut source)
    "transactionUndo", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #822 (line in Coconut source)
    "PersistText",  #837 (line in Coconut source)
    "PersistByteString",  #838 (line in Coconut source)
    "PersistInt64",  #839 (line in Coconut source)
    "PersistDouble",  #840 (line in Coconut source)
    "PersistRational",  #841 (line in Coconut source)
    "PersistBool",  #842 (line in Coconut source)
    "PersistDay",  #843 (line in Coconut source)
    "PersistTimeOfDay",  #844 (line in Coconut source)
    "PersistUTCTime",  #845 (line in Coconut source)
    "PersistNull",  #846 (line in Coconut source)
    "PersistList",  #847 (line in Coconut source)
    "PersistMap",  #848 (line in Coconut source)
    "PersistArray",  #849 (line in Coconut source)
    "PersistLiteral",  #850 (line in Coconut source)
    "SqlString",  #851 (line in Coconut source)
    "SqlInt32",  #852 (line in Coconut source)
    "SqlInt64",  #853 (line in Coconut source)
    "SqlReal",  #854 (line in Coconut source)
    "SqlNumeric",  #855 (line in Coconut source)
    "SqlBool",  #856 (line in Coconut source)
    "SqlDay",  #857 (line in Coconut source)
    "SqlTime",  #858 (line in Coconut source)
    "SqlDayTime",  #859 (line in Coconut source)
    "SqlBlob",  #860 (line in Coconut source)
    "SqlOther",  #861 (line in Coconut source)
    "Cascade",  #862 (line in Coconut source)
    "Restrict",  #863 (line in Coconut source)
    "SetNull",  #864 (line in Coconut source)
    "SetDefault",  #865 (line in Coconut source)
    "Eq",  #866 (line in Coconut source)
    "Ne",  #867 (line in Coconut source)
    "Gt",  #868 (line in Coconut source)
    "Lt",  #869 (line in Coconut source)
    "Ge",  #870 (line in Coconut source)
    "Le",  #871 (line in Coconut source)
    "In",  #872 (line in Coconut source)
    "NotIn",  #873 (line in Coconut source)
    "BackendSpecificFilter",  #874 (line in Coconut source)
    "FieldFilter",  #875 (line in Coconut source)
    "FilterAnd",  #876 (line in Coconut source)
    "FilterOr",  #877 (line in Coconut source)
    "Assign",  #878 (line in Coconut source)
    "Add",  #879 (line in Coconut source)
    "Subtract",  #880 (line in Coconut source)
    "Multiply",  #881 (line in Coconut source)
    "Divide",  #882 (line in Coconut source)
    "Asc",  #883 (line in Coconut source)
    "Desc",  #884 (line in Coconut source)
    "OffsetBy",  #885 (line in Coconut source)
    "LimitTo",  #886 (line in Coconut source)
    "Row",  #887 (line in Coconut source)
    "CautiousMigration",  #888 (line in Coconut source)
    "SqlPersistT",  #889 (line in Coconut source)
    "ReadUncommitted",  #890 (line in Coconut source)
    "ReadCommitted",  #891 (line in Coconut source)
    "RepeatableRead",  #892 (line in Coconut source)
    "Serializable",  #893 (line in Coconut source)
    "PrefixTableName",  #894 (line in Coconut source)
    "PrefixExcluded",  #895 (line in Coconut source)
    "Migration",  #896 (line in Coconut source)
    "ConnectionPool",  #897 (line in Coconut source)
    "fieldLens",  #898 (line in Coconut source)
    "insertUnique_"]  #899 (line in Coconut source)
