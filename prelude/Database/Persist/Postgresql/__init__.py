#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x426ee378

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Persist/Postgresql/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Postgresql (the persistent-postgresql package): Persistent,
on PostgreSQL. This has everything that Database.Persist and
Database.Persist.Sql do.

    @entity(unique=[("name",)])
    data Person(name: str, age: Maybe[int])

    P = entityFields(Person)

    @do
    async def example() -> SqlPersistT[Unit]:
        await runMigration(migrateModels([Person]))
        await insertMany_([Person("John Doe", Just(35)), Person("Jane Doe", nothing)])
        # what's already there is changed instead, in one statement
        await upsertWhere(Person("John Doe", Just(1)), [P.age +=. Just(1)], [])
        adults = await selectList(Person, [P.age >=. Just(18)], [Asc(P.name)])
        return liftIO(putStrLn(show(adults)))

    unIO(runPostgresql("host=localhost dbname=example user=example", example()))

A connection string is as in Database.PostgreSQL.Simple. Lists and maps are
JSON in a VARCHAR, one of Aeson's Values is a JSONB (which
Database.Persist.Postgresql.JSON can look into), and PostgresArray is an array.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.io import IO  #29 (line in Coconut source)
from prelude.base.io import unIO  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.base.types import either  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Control.Exception import bracket  #41 (line in Coconut source)
from prelude.Control.Exception import onException  #41 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #42 (line in Coconut source)
from prelude.Data.Acquire import mkAcquire  #42 (line in Coconut source)
from prelude.Data.Aeson import Value  #43 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #44 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #45 (line in Coconut source)
from prelude.Data.Pool import defaultPoolConfig  #45 (line in Coconut source)
from prelude.Data.Pool import newPool  #45 (line in Coconut source)
from prelude.Data.Pool import setNumStripes  #45 (line in Coconut source)
from prelude.Database.Persist.Class import _insert_sql  #51 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import convertedRow  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import creation  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import escape  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import migration  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import resultFields  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import toParameter  #52 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import PgInterval  #60 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import PostgresArray  #60 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import showSqlType  #60 (line in Coconut source)
from prelude.base.instances import defines  #65 (line in Coconut source)
from prelude.base.instances import method  #65 (line in Coconut source)
from prelude.util import type_parts  #66 (line in Coconut source)
from prelude.Database.Persist.Sql.Filter import updateClause  #67 (line in Coconut source)
from prelude.Database.Persist.Sql.Migration import _in_database  #68 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import _execute  #69 (line in Coconut source)
from prelude.Database.Persist.Sql.Run import _unwrapped  #70 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as _PQ  #71 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple as _simple  #72 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import buildQuery  #73 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import exec  #73 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import finishExecute  #73 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import throwResultError  #73 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple.Transaction as _transaction  #79 (line in Coconut source)
from prelude.Database.Persist import listToJSON  #80 (line in Coconut source)
from prelude.Database.Persist import mapToJSON  #80 (line in Coconut source)
from prelude.Database.Persist import derivePersistField  #80 (line in Coconut source)
from prelude.Database.Persist import PersistValue  #80 (line in Coconut source)
from prelude.Database.Persist import toPersistValue  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValueError  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValue  #80 (line in Coconut source)
from prelude.Database.Persist import SqlType  #80 (line in Coconut source)
from prelude.Database.Persist import sqlType  #80 (line in Coconut source)
from prelude.Database.Persist import Key  #80 (line in Coconut source)
from prelude.Database.Persist import toSqlKey  #80 (line in Coconut source)
from prelude.Database.Persist import fromSqlKey  #80 (line in Coconut source)
from prelude.Database.Persist import keyToValues  #80 (line in Coconut source)
from prelude.Database.Persist import keyFromValues  #80 (line in Coconut source)
from prelude.Database.Persist import Entity  #80 (line in Coconut source)
from prelude.Database.Persist import EntityField  #80 (line in Coconut source)
from prelude.Database.Persist import EntityFields  #80 (line in Coconut source)
from prelude.Database.Persist import entityFields  #80 (line in Coconut source)
from prelude.Database.Persist import persistIdField  #80 (line in Coconut source)
from prelude.Database.Persist import CascadeAction  #80 (line in Coconut source)
from prelude.Database.Persist import FieldDef  #80 (line in Coconut source)
from prelude.Database.Persist import UniqueDef  #80 (line in Coconut source)
from prelude.Database.Persist import EntityDef  #80 (line in Coconut source)
from prelude.Database.Persist import entity  #80 (line in Coconut source)
from prelude.Database.Persist import toDatabaseName  #80 (line in Coconut source)
from prelude.Database.Persist import entityDef  #80 (line in Coconut source)
from prelude.Database.Persist import getEntityKeyFields  #80 (line in Coconut source)
from prelude.Database.Persist import keyAndEntityFields  #80 (line in Coconut source)
from prelude.Database.Persist import persistFieldDef  #80 (line in Coconut source)
from prelude.Database.Persist import toPersistFields  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValues  #80 (line in Coconut source)
from prelude.Database.Persist import fromEntityValues  #80 (line in Coconut source)
from prelude.Database.Persist import Unique  #80 (line in Coconut source)
from prelude.Database.Persist import unique  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueKeys  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToFieldNames  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToValues  #80 (line in Coconut source)
from prelude.Database.Persist import PersistFilter  #80 (line in Coconut source)
from prelude.Database.Persist import Filter  #80 (line in Coconut source)
from prelude.Database.Persist import PersistUpdate  #80 (line in Coconut source)
from prelude.Database.Persist import Update  #80 (line in Coconut source)
from prelude.Database.Persist import SelectOpt  #80 (line in Coconut source)
from prelude.Database.Persist import limitOffsetOrder  #80 (line in Coconut source)
from prelude.Database.Persist import PersistException  #80 (line in Coconut source)
from prelude.Database.Persist import PersistError  #80 (line in Coconut source)
from prelude.Database.Persist import PersistMarshalError  #80 (line in Coconut source)
from prelude.Database.Persist import PersistInvalidField  #80 (line in Coconut source)
from prelude.Database.Persist import PersistForeignConstraintUnmet  #80 (line in Coconut source)
from prelude.Database.Persist import OnlyUniqueException  #80 (line in Coconut source)
from prelude.Database.Persist import UpdateException  #80 (line in Coconut source)
from prelude.Database.Persist import KeyNotFound  #80 (line in Coconut source)
from prelude.Database.Persist import UpsertError  #80 (line in Coconut source)
from prelude.Database.Persist import get  #80 (line in Coconut source)
from prelude.Database.Persist import getEntity  #80 (line in Coconut source)
from prelude.Database.Persist import getJust  #80 (line in Coconut source)
from prelude.Database.Persist import getJustEntity  #80 (line in Coconut source)
from prelude.Database.Persist import getMany  #80 (line in Coconut source)
from prelude.Database.Persist import getBy  #80 (line in Coconut source)
from prelude.Database.Persist import existsBy  #80 (line in Coconut source)
from prelude.Database.Persist import getByValue  #80 (line in Coconut source)
from prelude.Database.Persist import selectList  #80 (line in Coconut source)
from prelude.Database.Persist import selectFirst  #80 (line in Coconut source)
from prelude.Database.Persist import selectSource  #80 (line in Coconut source)
from prelude.Database.Persist import selectKeysList  #80 (line in Coconut source)
from prelude.Database.Persist import selectKeys  #80 (line in Coconut source)
from prelude.Database.Persist import count  #80 (line in Coconut source)
from prelude.Database.Persist import exists  #80 (line in Coconut source)
from prelude.Database.Persist import belongsTo  #80 (line in Coconut source)
from prelude.Database.Persist import belongsToJust  #80 (line in Coconut source)
from prelude.Database.Persist import insert  #80 (line in Coconut source)
from prelude.Database.Persist import insert_  #80 (line in Coconut source)
from prelude.Database.Persist import insertMany  #80 (line in Coconut source)
from prelude.Database.Persist import insertMany_  #80 (line in Coconut source)
from prelude.Database.Persist import insertEntityMany  #80 (line in Coconut source)
from prelude.Database.Persist import insertKey  #80 (line in Coconut source)
from prelude.Database.Persist import insertEntity  #80 (line in Coconut source)
from prelude.Database.Persist import insertRecord  #80 (line in Coconut source)
from prelude.Database.Persist import insertUnique  #80 (line in Coconut source)
from prelude.Database.Persist import insertUniqueEntity  #80 (line in Coconut source)
from prelude.Database.Persist import insertBy  #80 (line in Coconut source)
from prelude.Database.Persist import replace  #80 (line in Coconut source)
from prelude.Database.Persist import update  #80 (line in Coconut source)
from prelude.Database.Persist import updateGet  #80 (line in Coconut source)
from prelude.Database.Persist import updateWhere  #80 (line in Coconut source)
from prelude.Database.Persist import updateWhereCount  #80 (line in Coconut source)
from prelude.Database.Persist import delete  #80 (line in Coconut source)
from prelude.Database.Persist import deleteBy  #80 (line in Coconut source)
from prelude.Database.Persist import deleteWhere  #80 (line in Coconut source)
from prelude.Database.Persist import deleteWhereCount  #80 (line in Coconut source)
from prelude.Database.Persist import repsert  #80 (line in Coconut source)
from prelude.Database.Persist import repsertMany  #80 (line in Coconut source)
from prelude.Database.Persist import upsert  #80 (line in Coconut source)
from prelude.Database.Persist import upsertBy  #80 (line in Coconut source)
from prelude.Database.Persist import putMany  #80 (line in Coconut source)
from prelude.Database.Persist import onlyUnique  #80 (line in Coconut source)
from prelude.Database.Persist import checkUnique  #80 (line in Coconut source)
from prelude.Database.Persist import checkUniqueUpdateable  #80 (line in Coconut source)
from prelude.Database.Persist import replaceUnique  #80 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U21_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3c_U2d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U7c_U7c_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2b_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2d_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2a_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3d_U2e  #180 (line in Coconut source)
from prelude.Database.Persist.Sql import IsolationLevel  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import InsertSqlResult  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRSingle  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlBackend  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import setConnLogFunc  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import withBackend  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecute  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecuteCount  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQueryRes  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQuery  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import Single  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import rawSql  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import FilterTablePrefix  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClause  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClauseWithVals  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import showSqlFilter  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import orderClause  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import decorateSQLWithLimitOffset  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import PersistUnsafeMigrationException  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import migrateModels  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import reportError  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import reportErrors  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigrations  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlCommand  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import parseMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import getMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import showMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import printMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigration  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationQuiet  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafe  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafeQuiet  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConn  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConnWithIsolation  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolWithIsolation  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolNoTransaction  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistMPool  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistM  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlConn  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import createSqlPool  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlPool  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionSave  #196 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionUndo  #196 (line in Coconut source)
from prelude.Database.Persist import PersistText  #245 (line in Coconut source)
from prelude.Database.Persist import PersistByteString  #245 (line in Coconut source)
from prelude.Database.Persist import PersistInt64  #245 (line in Coconut source)
from prelude.Database.Persist import PersistDouble  #245 (line in Coconut source)
from prelude.Database.Persist import PersistRational  #245 (line in Coconut source)
from prelude.Database.Persist import PersistBool  #245 (line in Coconut source)
from prelude.Database.Persist import PersistDay  #245 (line in Coconut source)
from prelude.Database.Persist import PersistTimeOfDay  #245 (line in Coconut source)
from prelude.Database.Persist import PersistUTCTime  #245 (line in Coconut source)
from prelude.Database.Persist import PersistNull  #245 (line in Coconut source)
from prelude.Database.Persist import PersistList  #245 (line in Coconut source)
from prelude.Database.Persist import PersistMap  #245 (line in Coconut source)
from prelude.Database.Persist import PersistArray  #245 (line in Coconut source)
from prelude.Database.Persist import PersistLiteral  #245 (line in Coconut source)
from prelude.Database.Persist import SqlString  #245 (line in Coconut source)
from prelude.Database.Persist import SqlInt32  #245 (line in Coconut source)
from prelude.Database.Persist import SqlInt64  #245 (line in Coconut source)
from prelude.Database.Persist import SqlReal  #245 (line in Coconut source)
from prelude.Database.Persist import SqlNumeric  #245 (line in Coconut source)
from prelude.Database.Persist import SqlBool  #245 (line in Coconut source)
from prelude.Database.Persist import SqlDay  #245 (line in Coconut source)
from prelude.Database.Persist import SqlTime  #245 (line in Coconut source)
from prelude.Database.Persist import SqlDayTime  #245 (line in Coconut source)
from prelude.Database.Persist import SqlBlob  #245 (line in Coconut source)
from prelude.Database.Persist import SqlOther  #245 (line in Coconut source)
from prelude.Database.Persist import Cascade  #245 (line in Coconut source)
from prelude.Database.Persist import Restrict  #245 (line in Coconut source)
from prelude.Database.Persist import SetNull  #245 (line in Coconut source)
from prelude.Database.Persist import SetDefault  #245 (line in Coconut source)
from prelude.Database.Persist import Eq  #245 (line in Coconut source)
from prelude.Database.Persist import Ne  #245 (line in Coconut source)
from prelude.Database.Persist import Gt  #245 (line in Coconut source)
from prelude.Database.Persist import Lt  #245 (line in Coconut source)
from prelude.Database.Persist import Ge  #245 (line in Coconut source)
from prelude.Database.Persist import Le  #245 (line in Coconut source)
from prelude.Database.Persist import In  #245 (line in Coconut source)
from prelude.Database.Persist import NotIn  #245 (line in Coconut source)
from prelude.Database.Persist import BackendSpecificFilter  #245 (line in Coconut source)
from prelude.Database.Persist import FieldFilter  #245 (line in Coconut source)
from prelude.Database.Persist import FilterAnd  #245 (line in Coconut source)
from prelude.Database.Persist import FilterOr  #245 (line in Coconut source)
from prelude.Database.Persist import Assign  #245 (line in Coconut source)
from prelude.Database.Persist import Add  #245 (line in Coconut source)
from prelude.Database.Persist import Subtract  #245 (line in Coconut source)
from prelude.Database.Persist import Multiply  #245 (line in Coconut source)
from prelude.Database.Persist import Divide  #245 (line in Coconut source)
from prelude.Database.Persist import Asc  #245 (line in Coconut source)
from prelude.Database.Persist import Desc  #245 (line in Coconut source)
from prelude.Database.Persist import OffsetBy  #245 (line in Coconut source)
from prelude.Database.Persist import LimitTo  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import Row  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import CautiousMigration  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlPersistT  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadUncommitted  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadCommitted  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import RepeatableRead  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import Serializable  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixTableName  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixExcluded  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import Migration  #297 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  #297 (line in Coconut source)
from prelude.Database.Persist import fieldLens  #310 (line in Coconut source)
from prelude.Database.Persist import insertUnique_  #310 (line in Coconut source)


# Connections:


@_coconut_tco  #319 (line in Coconut source)
def openSimpleConn(conn: _simple.Connection) -> SqlBackend:  #319 (line in Coconut source)
    """
    openSimpleConn :: LogFunc -> Connection -> IO SqlBackend
    -- a connection of Database.PostgreSQL.Simple's, which can also go on
    --  being used itself: in an action, that's
    --  withBackend(conn => ... getSimpleConn(conn) ...)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(SqlBackend)(  #326 (line in Coconut source)
        connExecute=lambda sql, values: _run(conn, sql, values).__bind__(  #327 (line in Coconut source)
            _coconut_partial(finishExecute, sql)),  #328 (line in Coconut source)
        connQuery=lambda sql, values: _query(conn, sql, values),  #330 (line in Coconut source)
        connMigrateSql=_coconut_partial(migration, conn),  #331 (line in Coconut source)
        connBegin=_coconut_partial(_begin, conn),  #332 (line in Coconut source)
        connCommit=_transaction.commit(conn),  #333 (line in Coconut source)
        connRollback=_transaction._undo(conn),  #334 (line in Coconut source)
        connClose=_simple.close(conn),  #335 (line in Coconut source)
        connEscape=escape,  #336 (line in Coconut source)
        connInsertSql=_insert_returning,  #337 (line in Coconut source)
        connOnConflict=True,  #338 (line in Coconut source)
        connNoLimit="LIMIT ALL",  #339 (line in Coconut source)
        connRDBMS="postgresql",  #340 (line in Coconut source)
        connMaxParams=2**15,  #341 (line in Coconut source)
        connLogFunc=nothing,  #342 (line in Coconut source)
        connUnderlying=conn)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openSimpleConn)  #319 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def getSimpleConn(backend: SqlBackend) -> Maybe[_simple.Connection]:  #347 (line in Coconut source)
    """
    getSimpleConn :: BackendCompatible SqlBackend backend => backend -> Maybe Connection
    """  #350 (line in Coconut source)
    conn = backend.connUnderlying  #351 (line in Coconut source)
    if (isinstance)(conn, _simple.Connection):  #352 (line in Coconut source)
        return _coconut_tail_call_of(Just)(conn)  #352 (line in Coconut source)
    return nothing  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSimpleConn)  #347 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _insert_returning(definition: EntityDef, sql: str) -> InsertSqlResult:  #355 (line in Coconut source)
    names = ",".join([escape(field.fieldDB) for field in getEntityKeyFields(definition)])  #356 (line in Coconut source)
    return _coconut_tail_call_of(ISRSingle)(f"{sql} RETURNING {names}")  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_returning)  #355 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _run(conn: _simple.Connection, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[_PQ.Result]:  #360 (line in Coconut source)
    return _coconut_tail_call_of(buildQuery(conn, sql, sql, [toParameter(x) for x in values]).__bind__)(_coconut_partial(exec, conn))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #360 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _query(  #364 (line in Coconut source)
    conn: _simple.Connection,  #365 (line in Coconut source)
    sql: str,  #366 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #367 (line in Coconut source)
    ) -> Acquire[T.Iterator[Row]]:  #368 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquire(_run(conn, sql, values), lambda _: IO.__pure__(())).__fmap__)(_coconut_partial(  #369 (line in Coconut source)
        _rows_of, conn, sql))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #364 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _rows_of(  #374 (line in Coconut source)
    conn: _simple.Connection,  #375 (line in Coconut source)
    sql: str,  #376 (line in Coconut source)
    result: _PQ.Result  #377 (line in Coconut source)
    ) -> T.Iterator[Row]:  #378 (line in Coconut source)
    _coconut_case_match_to_0 = result.status  #379 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #380 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_0, _PQ.TuplesOk):  #380 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.TuplesOk, '_PQ.TuplesOk', 0)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #380 (line in Coconut source)
            _coconut_case_match_check_0 = True  #380 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #380 (line in Coconut source)
        fields = resultFields(conn, result)  #381 (line in Coconut source)
        return map(_coconut_partial(convertedRow, fields), result.rows)  #382 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #383 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _PQ.CommandOk):  #383 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.CommandOk, '_PQ.CommandOk', 0)  # type: _coconut_matched_fields  #383 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #383 (line in Coconut source)
                _coconut_case_match_check_0 = True  #383 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #383 (line in Coconut source)
            # (which has no rows)
            return iter(())  #385 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #386 (line in Coconut source)
        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #386 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _PQ.EmptyQuery):  #386 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.EmptyQuery, '_PQ.EmptyQuery', 0)  # type: _coconut_matched_fields  #386 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #386 (line in Coconut source)
                _coconut_case_match_check_0 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #386 (line in Coconut source)
            raise _simple.QueryError("query: Empty query", sql)  #387 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #388 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(throwResultError(result))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_of)  #374 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _begin(conn: _simple.Connection, level: Maybe[IsolationLevel]) -> IO[Unit]:  #392 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RepeatableRead, 'RepeatableRead', 0)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Serializable, 'Serializable', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #394 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_0):  #394 (line in Coconut source)
            return _transaction.begin(conn)  #394 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RepeatableRead, _coconut.typing.cast(RepeatableRead, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #395 (line in Coconut source)
        if _coconut.isinstance(level, Just) and _coconut.bool():  #395 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(level))[0]  #395 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #395 (line in Coconut source)
            return _transaction.beginLevel(  #395 (line in Coconut source)
                _transaction.RepeatableRead(), conn)  #396 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Serializable, _coconut.typing.cast(Serializable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #398 (line in Coconut source)
        if _coconut.isinstance(level, Just) and _coconut.bool():  #398 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(level))[0]  #398 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #398 (line in Coconut source)
            return _transaction.beginLevel(  #398 (line in Coconut source)
                _transaction.Serializable(), conn)  #399 (line in Coconut source)
        # (there's no ReadUncommitted in PostgreSQL)
        return _transaction.beginLevel(_transaction.ReadCommitted(), conn)  #402 (line in Coconut source)


else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('2 conn, level', {"conn": '_simple.Connection', "level": 'Maybe[IsolationLevel]', "return": 'IO[Unit]'})  #392 (line in Coconut source)
    def _begin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        if not TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_sentinel  #392 (line in Coconut source)
        if not _coconut_match_check_0:  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #394 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_0 = True  #394 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #394 (line in Coconut source)
                        _coconut_match_check_0 = None  #394 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #394 (line in Coconut source)
            if _coconut_match_check_0:  #394 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #394 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.begin)(conn)  #394 (line in Coconut source)

        if not _coconut_match_check_0:  #395 (line in Coconut source)
            if not TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #395 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #395 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #395 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #395 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #395 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #395 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_3[0]  #395 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_7, RepeatableRead if TYPE_CHECKING or _coconut_type(RepeatableRead) is _coconut_type else _coconut_checkable(RepeatableRead)):  #395 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RepeatableRead, 'RepeatableRead', 0)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #395 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #395 (line in Coconut source)
                                        _coconut_match_check_0 = True  #395 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #395 (line in Coconut source)
                                    _coconut_match_check_0 = None  #395 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_7, RepeatableRead, 'RepeatableRead', 0, ())  #395 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #395 (line in Coconut source)
                            _coconut_match_check_0 = None  #395 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #395 (line in Coconut source)
                if _coconut_match_check_0:  #395 (line in Coconut source)
                    conn = _coconut_match_set_name_conn  #395 (line in Coconut source)

                    return _coconut_tail_call_of(_transaction.beginLevel)(  #395 (line in Coconut source)
                        _transaction.RepeatableRead(), conn)  #396 (line in Coconut source)

        if not _coconut_match_check_0:  #398 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #398 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #398 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #398 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #398 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #398 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #398 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #398 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_11, Serializable if TYPE_CHECKING or _coconut_type(Serializable) is _coconut_type else _coconut_checkable(Serializable)):  #398 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Serializable, 'Serializable', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                                if _coconut_match_temp_12 is not None:  #398 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                                        _coconut_match_check_0 = True  #398 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #398 (line in Coconut source)
                                    _coconut_match_check_0 = None  #398 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_11, Serializable, 'Serializable', 0, ())  #398 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #398 (line in Coconut source)
                            _coconut_match_check_0 = None  #398 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #398 (line in Coconut source)
                if _coconut_match_check_0:  #398 (line in Coconut source)
                    conn = _coconut_match_set_name_conn  #398 (line in Coconut source)

                    return _coconut_tail_call_of(_transaction.beginLevel)(  #398 (line in Coconut source)
                        _transaction.Serializable(), conn)  #399 (line in Coconut source)


        if not _coconut_match_check_0:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_0 = True  #402 (line in Coconut source)
            if _coconut_match_check_0:  #402 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #402 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.beginLevel)(_transaction.ReadCommitted(), conn)  #402 (line in Coconut source)



        if not _coconut_match_check_0:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _begin', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #392 (line in Coconut source)




@_coconut_tco  #405 (line in Coconut source)
def _open(  #405 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #406 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]]=const(IO.__pure__(()))  #407 (line in Coconut source)
    ) -> IO[SqlBackend]:  #408 (line in Coconut source)
    return _coconut_tail_call_of(_simple.connectPostgreSQL(connstr).__bind__)(lambda conn: (  #409 (line in Coconut source)
        onException(modify(conn), _simple.close(conn)).__fmap__(  #410 (line in Coconut source)
            lambda _: openSimpleConn(conn))))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #405 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def withPostgresqlConn(connstr: _coconut.typing.Union[str, bytes], use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #416 (line in Coconut source)
    """
    withPostgresqlConn :: (MonadUnliftIO m, MonadLoggerIO m) => ConnectionString -> (SqlBackend -> m a) -> m a
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(withSqlConn)(_open(connstr), use)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlConn)  #416 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def runPostgresql(connstr: _coconut.typing.Union[str, bytes], action: SqlPersistT[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #423 (line in Coconut source)
    """
    -- (not in Haskell) runs an action in a transaction, on a connection that's
    --  only for it, as runSqlite does
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(withPostgresqlConn)(connstr, _coconut_partial(runSqlConn, action))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPostgresql)  #423 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def createPostgresqlPool(connstr: _coconut.typing.Union[str, bytes], size: int) -> IO[ConnectionPool]:  #431 (line in Coconut source)
    """
    createPostgresqlPool :: (MonadUnliftIO m, MonadLoggerIO m) => ConnectionString -> Int -> m (Pool SqlBackend)
    -- of at most size connections, which don't close until destroyAllResources
    --  or ten minutes of not being used
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(connstr), size)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPool)  #431 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def createPostgresqlPoolModified(  #440 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]],  #441 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #442 (line in Coconut source)
    size: int  #443 (line in Coconut source)
    ) -> IO[ConnectionPool]:  #444 (line in Coconut source)
    """
    createPostgresqlPoolModified :: (Connection -> IO ()) -> ConnectionString -> Int -> m (Pool SqlBackend)
    -- does something with each new connection, such as setting its search_path
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(connstr, modify), size)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPoolModified)  #440 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def withPostgresqlPool(  #452 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #453 (line in Coconut source)
    size: int,  #454 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_2]]  #455 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #456 (line in Coconut source)
    """
    withPostgresqlPool :: (MonadLoggerIO m, MonadUnliftIO m) => ConnectionString -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(connstr), size, use)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPool)  #452 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def withPostgresqlPoolModified(  #463 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]],  #464 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #465 (line in Coconut source)
    size: int,  #466 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_3]]  #467 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #468 (line in Coconut source)
    """
    withPostgresqlPoolModified :: (Connection -> IO ()) -> ConnectionString -> Int -> (Pool SqlBackend -> m t) -> m t
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(connstr, modify), size, use)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPoolModified)  #463 (line in Coconut source)


class PostgresConf(_coconut.NamedTuple("PostgresConf", [("pgConnStr", 'str'), ("pgPoolStripes", 'int'), ("pgPoolIdleTimeout", 'int'), ("pgPoolSize", 'int')])):  #475 (line in Coconut source)
    """
    data PostgresConf
      = PostgresConf { pgConnStr :: ConnectionString, pgPoolStripes :: Int, pgPoolIdleTimeout :: Integer, pgPoolSize :: Int }
    -- settings for a pool, which can be read from JSON or YAML that has a
    --  database, host, user, and password, and maybe a port, poolsize,
    --  stripes, and idleTimeout
    """  #487 (line in Coconut source)

    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('pgConnStr', 'pgPoolStripes', 'pgPoolIdleTimeout', 'pgPoolSize')  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        pgConnStr: str  #475 (line in Coconut source)
        pgPoolStripes: int  #475 (line in Coconut source)
        pgPoolIdleTimeout: int  #475 (line in Coconut source)
        pgPoolSize: int  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pgConnStr, pgPoolStripes, pgPoolIdleTimeout, pgPoolSize,) = _coconut.data_field_getters(4)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)
    def __new__(cls,  #475 (line in Coconut source)
        pgConnStr: str,  #476 (line in Coconut source)
        pgPoolStripes: int=1,  #477 (line in Coconut source)
        pgPoolIdleTimeout: int=600,  #478 (line in Coconut source)
        pgPoolSize: int=10):  #479 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pgConnStr, pgPoolStripes, pgPoolIdleTimeout, pgPoolSize))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #475 (line in Coconut source)
        _field_defaults = {"pgPoolStripes": __new__.__defaults__[0], "pgPoolIdleTimeout": __new__.__defaults__[1], "pgPoolSize": __new__.__defaults__[2]}  #475 (line in Coconut source)

    @staticmethod  #489 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, PostgresConf]:  #490 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #491 (line in Coconut source)
            lambda err: Left("Persistent: error loading PostgreSQL conf: " + err),  #492 (line in Coconut source)
            lambda conf: Right(conf.settings()),  #493 (line in Coconut source)
            parseJSON(_Settings, v))  #494 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pgConnStr', 'pgPoolStripes', 'pgPoolIdleTimeout', 'pgPoolSize'))  #491 (line in Coconut source)

class _Settings(_coconut.NamedTuple("_Settings", [("database", 'str'), ("host", 'str'), ("user", 'str'), ("password", 'str'), ("port", 'Maybe[int]'), ("poolsize", 'Maybe[int]'), ("stripes", 'Maybe[int]'), ("idleTimeout", 'Maybe[int]')])):  #498 (line in Coconut source)
    """PostgresConf, as it's in JSON."""  #508 (line in Coconut source)

    __slots__ = ()  #498 (line in Coconut source)
    _coconut_is_data = True  #498 (line in Coconut source)
    __match_args__ = ('database', 'host', 'user', 'password', 'port', 'poolsize', 'stripes', 'idleTimeout')  #498 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #498 (line in Coconut source)
    def __eq__(self, other):  #498 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #498 (line in Coconut source)
    def __hash__(self):  #498 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        database: str  #498 (line in Coconut source)
        host: str  #498 (line in Coconut source)
        user: str  #498 (line in Coconut source)
        password: str  #498 (line in Coconut source)
        port: Maybe[int]  #498 (line in Coconut source)
        poolsize: Maybe[int]  #498 (line in Coconut source)
        stripes: Maybe[int]  #498 (line in Coconut source)
        idleTimeout: Maybe[int]  #498 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #498 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #498 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #498 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #498 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #498 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (database, host, user, password, port, poolsize, stripes, idleTimeout,) = _coconut.data_field_getters(8)  #498 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #498 (line in Coconut source)

    def settings(self) -> PostgresConf:  #510 (line in Coconut source)
        return PostgresConf(  #511 (line in Coconut source)
            _simple.postgreSQLConnectionString(_simple.ConnectInfo(  #512 (line in Coconut source)
                connectHost=self.host,  #513 (line in Coconut source)
                connectPort=fromMaybe(5432, self.port),  #514 (line in Coconut source)
                connectUser=self.user,  #515 (line in Coconut source)
                connectPassword=self.password,  #516 (line in Coconut source)
                connectDatabase=self.database)),  #517 (line in Coconut source)
            fromMaybe(1, self.stripes),  #519 (line in Coconut source)
            fromMaybe(600, self.idleTimeout),  #520 (line in Coconut source)
            fromMaybe(10, self.poolsize))  #521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('database', 'host', 'user', 'password', 'port', 'poolsize', 'stripes', 'idleTimeout'))  #511 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def createPostgresqlPoolWithConf(conf: PostgresConf) -> IO[ConnectionPool]:  #525 (line in Coconut source)
    """
    createPostgresqlPoolWithConf :: PostgresConf -> PostgresConfHooks -> m (Pool SqlBackend)
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(newPool)(setNumStripes(Just(conf.pgPoolStripes), defaultPoolConfig(  #529 (line in Coconut source)
        _open(conf.pgConnStr), ((lambda _coconut_obj: _coconut_obj.connClose) if TYPE_CHECKING else _coconut.operator.attrgetter("connClose")), conf.pgPoolIdleTimeout, conf.pgPoolSize)))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPoolWithConf)  #525 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #534 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def withPostgresqlPoolWithConf(  #534 (line in Coconut source)
    conf: PostgresConf,  #535 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_4]]  #536 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #537 (line in Coconut source)
    """
    withPostgresqlPoolWithConf :: PostgresConf -> PostgresConfHooks -> (Pool SqlBackend -> m a) -> m a
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createPostgresqlPoolWithConf(conf), destroyAllResources, use)  #541 (line in Coconut source)


# Migrations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPoolWithConf)  #534 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def mockMigration(wanted: Migration) -> IO[Unit]:  #547 (line in Coconut source)
    """
    mockMigration :: Migration -> IO ()
    -- writes what a migration would do to a database with nothing in it, without one
    """  #551 (line in Coconut source)
    backend = SqlBackend(  #552 (line in Coconut source)
        connExecute=lambda _sql, _values: IO.__pure__(0),  #553 (line in Coconut source)
        connQuery=lambda _sql, _values: mkAcquire(IO(lambda: iter(())), lambda _: IO.__pure__(())),  #554 (line in Coconut source)
        connMigrateSql=lambda definition: IO.__pure__(creation(definition)),  #555 (line in Coconut source)
        connBegin=lambda _: IO.__pure__(()),  #556 (line in Coconut source)
        connCommit=IO.__pure__(()),  #557 (line in Coconut source)
        connRollback=IO.__pure__(()),  #558 (line in Coconut source)
        connClose=IO.__pure__(()),  #559 (line in Coconut source)
        connEscape=escape,  #560 (line in Coconut source)
        connInsertSql=_insert_returning,  #561 (line in Coconut source)
        connOnConflict=True,  #562 (line in Coconut source)
        connNoLimit="LIMIT ALL",  #563 (line in Coconut source)
        connRDBMS="postgresql",  #564 (line in Coconut source)
        connMaxParams=2**15,  #565 (line in Coconut source)
        connLogFunc=nothing,  #566 (line in Coconut source)
        connUnderlying=None)  #567 (line in Coconut source)
    return _coconut_tail_call_of(_unwrapped)(printMigration(wanted), backend)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mockMigration)  #547 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def migrateEnableExtension(name: str) -> Migration:  #572 (line in Coconut source)
    """
    migrateEnableExtension :: Text -> Migration
    -- so that there's an extension that comes with PostgreSQL, such as pgcrypto
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(_in_database(rawSql(  #577 (line in Coconut source)
        Single[int],  #578 (line in Coconut source)
        "SELECT COUNT(*) FROM pg_catalog.pg_extension WHERE extname = ?",  #579 (line in Coconut source)
        [PersistText(name),]  #580 (line in Coconut source)
        )).__bind__)(lambda found: addMigrations(  #581 (line in Coconut source)
        [] if found[0].unSingle else [(False, f"CREATe EXTENSION {escape(name)}"),]))  #582 (line in Coconut source)


# Changing what's already there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrateEnableExtension)  #572 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #589 (line in Coconut source)
class _coconut_union_HandleUpdateCollision(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_0]):  #589 (line in Coconut source)
    """
    data HandleUpdateCollision record
    -- what to do with a field of a row that's already there
    """  #593 (line in Coconut source)
    __slots__ = ()  #589 (line in Coconut source)
    if TYPE_CHECKING:  #589 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HandleUpdateCollision[_coconut.typing.Any]], ...]]'  #589 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HandleUpdateCollision[_coconut.typing.Any]]]'  #589 (line in Coconut source)
    else:  #589 (line in Coconut source)
        _coconut_union_variants = ('CopyField', 'CopyUnlessEq')  #589 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HandleUpdateCollision = _coconut.class_named(_coconut_py_str('HandleUpdateCollision'))(_coconut_union_HandleUpdateCollision)  #589 (line in Coconut source)
if TYPE_CHECKING:  #594 (line in Coconut source)
    class _coconut_data_fields_CopyField(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_0, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #594 (line in Coconut source)
        __match_args__ = ('field',)  #594 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_0, T.Any]'):  #594 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #594 (line in Coconut source)
        @_coconut.property  #594 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_0, T.Any]':  #594 (line in Coconut source)
            raise _coconut.NotImplementedError()  #594 (line in Coconut source)
else:  #594 (line in Coconut source)
    class _coconut_data_fields_CopyField(_coconut.NamedTuple("CopyField", [("field", 'EntityField[_coconut_typevar_R_0, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #594 (line in Coconut source)
        __slots__ = ()  #594 (line in Coconut source)
class CopyField(_coconut_union_HandleUpdateCollision[_coconut_typevar_R_0], _coconut_data_fields_CopyField[_coconut_typevar_R_0], _coconut.union_variant):  #594 (line in Coconut source)
    __slots__ = ()  #594 (line in Coconut source)
    _coconut_is_data = True  #594 (line in Coconut source)
    __match_args__ = ('field',)  #594 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #594 (line in Coconut source)
    def __eq__(self, other):  #594 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #594 (line in Coconut source)
    def __hash__(self):  #594 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #594 (line in Coconut source)
    if not TYPE_CHECKING:  #594 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_0, T.Any]  #594 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #594 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #594 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #594 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #594 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #594 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #594 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #594 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #594 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #594 (line in Coconut source)
if TYPE_CHECKING:  #595 (line in Coconut source)
    class _coconut_data_fields_CopyUnlessEq(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_0, T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #595 (line in Coconut source)
        __match_args__ = ('field', 'value')  #595 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_0, T.Any]', value: 'T.Any'):  #595 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #595 (line in Coconut source)
        @_coconut.property  #595 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_0, T.Any]':  #595 (line in Coconut source)
            raise _coconut.NotImplementedError()  #595 (line in Coconut source)
        @_coconut.property  #595 (line in Coconut source)
        def value(self) -> 'T.Any':  #595 (line in Coconut source)
            raise _coconut.NotImplementedError()  #595 (line in Coconut source)
else:  #595 (line in Coconut source)
    class _coconut_data_fields_CopyUnlessEq(_coconut.NamedTuple("CopyUnlessEq", [("field", 'EntityField[_coconut_typevar_R_0, T.Any]'), ("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #595 (line in Coconut source)
        __slots__ = ()  #595 (line in Coconut source)
class CopyUnlessEq(_coconut_union_HandleUpdateCollision[_coconut_typevar_R_0], _coconut_data_fields_CopyUnlessEq[_coconut_typevar_R_0], _coconut.union_variant):  #595 (line in Coconut source)
    __slots__ = ()  #595 (line in Coconut source)
    _coconut_is_data = True  #595 (line in Coconut source)
    __match_args__ = ('field', 'value')  #595 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #595 (line in Coconut source)
    def __eq__(self, other):  #595 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #595 (line in Coconut source)
    def __hash__(self):  #595 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #595 (line in Coconut source)
    if not TYPE_CHECKING:  #595 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_0, T.Any]  #595 (line in Coconut source)
        value: T.Any  #595 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #595 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #595 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #595 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #595 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #595 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #595 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field, value,) = _coconut.data_field_getters(2)  #595 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #595 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field', 'value'))  #595 (line in Coconut source)


if TYPE_CHECKING:  #589 (line in Coconut source)
    HandleUpdateCollision: _coconut.typing.TypeAlias = _coconut.typing.Union[CopyField[_coconut_typevar_R_0], CopyUnlessEq[_coconut_typevar_R_0]]  #589 (line in Coconut source)
else:  #589 (line in Coconut source)
    _coconut_union_HandleUpdateCollision.__union_variants__ = (CopyField, CopyUnlessEq)  #589 (line in Coconut source)
    _coconut_union_HandleUpdateCollision.__union__ = _coconut_union_HandleUpdateCollision  #589 (line in Coconut source)
    HandleUpdateCollision = _coconut_union_HandleUpdateCollision  #589 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #598 (line in Coconut source)

def copyField(field: EntityField[_coconut_typevar_R_1, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_1]:  #598 (line in Coconut source)
    """
    copyField :: PersistField typ => EntityField record typ -> HandleUpdateCollision record
    -- takes the new row's
    """  #602 (line in Coconut source)
    return CopyField(field)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyField)  #598 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #606 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #606 (line in Coconut source)

def copyUnlessEq(field: EntityField[_coconut_typevar_R_2, _coconut_typevar_A_5], x: _coconut_typevar_A_5) -> HandleUpdateCollision[_coconut_typevar_R_2]:  #606 (line in Coconut source)
    """
    copyUnlessEq :: PersistField typ => EntityField record typ -> typ -> HandleUpdateCollision record
    -- takes the new row's, unless it's x
    """  #610 (line in Coconut source)
    return CopyUnlessEq(field, x)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessEq)  #606 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #614 (line in Coconut source)

def copyUnlessNull(field: EntityField[_coconut_typevar_R_3, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_3]:  #614 (line in Coconut source)
    """
    copyUnlessNull :: PersistField typ => EntityField record (Maybe typ) -> HandleUpdateCollision record
    """  #617 (line in Coconut source)
    return CopyUnlessEq(field, nothing)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessNull)  #614 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #621 (line in Coconut source)

def copyUnlessEmpty(field: EntityField[_coconut_typevar_R_4, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_4]:  #621 (line in Coconut source)
    """
    copyUnlessEmpty :: (Monoid typ, PersistField typ) => EntityField record typ -> HandleUpdateCollision record
    """  #624 (line in Coconut source)
    tp = persistFieldDef(field).fieldType  #625 (line in Coconut source)
    return CopyUnlessEq(field, _empty_of(*type_parts(tp)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessEmpty)  #621 (line in Coconut source)


if TYPE_CHECKING:  #629 (line in Coconut source)
    @_coconut_tco  #629 (line in Coconut source)
    def _empty_of(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #629 (line in Coconut source)

        _coconut_case_origin_0 = origin  #631 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__mempty__"):  #631 (line in Coconut source)
            return method(_coconut_case_origin_0, "__mempty__")()  #631 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #632 (line in Coconut source)
        if _coconut_case_origin_1 is Maybe:  #632 (line in Coconut source)
            return nothing  #632 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #633 (line in Coconut source)
        return _coconut_case_origin_2()  #633 (line in Coconut source)


else:  #629 (line in Coconut source)
    @_coconut_tco  #629 (line in Coconut source)
    @_coconut_match_params('2 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #629 (line in Coconut source)
    def _empty_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #629 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #629 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #629 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #629 (line in Coconut source)
        if not _coconut_match_check_1:  #631 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #631 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #631 (line in Coconut source)
                if not _coconut_match_kwargs:  #631 (line in Coconut source)
                    _coconut_match_check_1 = True  #631 (line in Coconut source)
            if _coconut_match_check_1:  #631 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #631 (line in Coconut source)
                if (defines)(origin, "__mempty__"):  #631 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__mempty__"))()  #631 (line in Coconut source)
                else:  #631 (line in Coconut source)
                    _coconut_match_check_1 = False  #631 (line in Coconut source)

        if not _coconut_match_check_1:  #632 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #632 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #632 (line in Coconut source)
                if not _coconut_match_kwargs:  #632 (line in Coconut source)
                    _coconut_match_check_1 = True  #632 (line in Coconut source)
            if _coconut_match_check_1:  #632 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #632 (line in Coconut source)
                if origin is Maybe:  #632 (line in Coconut source)

                    return nothing  #632 (line in Coconut source)
                else:  #632 (line in Coconut source)
                    _coconut_match_check_1 = False  #632 (line in Coconut source)

        if not _coconut_match_check_1:  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #633 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #633 (line in Coconut source)
                if not _coconut_match_kwargs:  #633 (line in Coconut source)
                    _coconut_match_check_1 = True  #633 (line in Coconut source)
            if _coconut_match_check_1:  #633 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #633 (line in Coconut source)

                return _coconut_tail_call_of(origin)()  #633 (line in Coconut source)



        if _coconut_match_check_1 is False:  #629 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _empty_of', _coconut_match_args, _coconut_match_kwargs)  #629 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #636 (line in Coconut source)

@_coconut_tco  #640 (line in Coconut source)
def excludeNotEqualToOriginal(field: EntityField[_coconut_typevar_R_5, T.Any]) -> Filter[_coconut_typevar_R_5]:  #636 (line in Coconut source)
    """
    excludeNotEqualToOriginal :: (PersistField typ, PersistEntity rec) => EntityField rec typ -> Filter rec
    -- a filter for upsertWhere: whether the new row's isn't what's there
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(FieldFilter)(field, PersistLiteral("EXCLUDED." + fieldName(field)), Ne())  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(excludeNotEqualToOriginal)  #636 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def tableName(record: T.Any) -> str:  #644 (line in Coconut source)
    """
    tableName :: PersistEntity record => record -> Text
    -- of a record, or an entity, in quotes
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(escape)(entityDef(record if (_coconut.isinstance)(record, type) else type(record)).entityDB)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableName)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def fieldName(field: EntityField[T.Any, T.Any]) -> str:  #652 (line in Coconut source)
    """
    fieldName :: PersistEntity record => EntityField record typ -> Text
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(escape)(persistFieldDef(field).fieldDB)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldName)  #652 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #659 (line in Coconut source)

@_coconut_tco  #668 (line in Coconut source)
def upsertWhere(  #659 (line in Coconut source)
    record: _coconut_typevar_R_6,  #660 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_6]],  #661 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_6]]  #662 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #663 (line in Coconut source)
    """
    upsertWhere :: OnlyOneUniqueKey record => record -> [Update record] -> [Filter record] -> ReaderT backend m ()
    -- inserts a record, or updates the row that has its unique key, if that
    --  fits the filters
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(upsertManyWhere)([record,], [], updates, filters)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertWhere)  #659 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #672 (line in Coconut source)

@_coconut_tco  #683 (line in Coconut source)
def upsertManyWhere(  #672 (line in Coconut source)
    records: _coconut.typing.Sequence[_coconut_typevar_R_7],  #673 (line in Coconut source)
    collisions: _coconut.typing.Sequence[HandleUpdateCollision[_coconut_typevar_R_7]],  #674 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_7]],  #675 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_7]]  #676 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #677 (line in Coconut source)
    """
    upsertManyWhere ::
        OnlyOneUniqueKey record => [record] -> [HandleUpdateCollision record] -> [Update record] -> [Filter record] -> ReaderT backend m ()
    -- inserts records. For one whose unique key a row already has, the row's
    --  fields change as collisions and updates say, if it fits the filters
    """  #683 (line in Coconut source)
    if records:  #688 (line in Coconut source)
        return _coconut_tail_call_of(onlyUnique(records[0]).__bind__(lambda key: withBackend(lambda conn: _execute(  #685 (line in Coconut source)
                conn, *_upsert_sql(conn, key, records, collisions, updates, filters)  #686 (line in Coconut source)
            ))).__fmap__)(const(()))  #687 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertManyWhere)  #672 (line in Coconut source)


def _upsert_sql(  #693 (line in Coconut source)
    conn: SqlBackend,  #694 (line in Coconut source)
    key: Unique[T.Any],  #695 (line in Coconut source)
    records: _coconut.typing.Sequence[T.Any],  #696 (line in Coconut source)
    collisions: _coconut.typing.Sequence[HandleUpdateCollision[T.Any]],  #697 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[T.Any]],  #698 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[T.Any]]) -> (  #699 (line in Coconut source)
    _coconut.typing.Tuple[str, T.List[PersistValue]]):  #700 (line in Coconut source)
    definition = entityDef(key.entity)  #701 (line in Coconut source)
    fields = definition.entityFields  #702 (line in Coconut source)
    copied = [_copied(definition, collision) for collision in collisions]  #703 (line in Coconut source)
    changes, new_values = updateClause(Just(PrefixTableName()), conn, updates)  #704 (line in Coconut source)
    where_sql, where_values = filterClauseWithVals(  #705 (line in Coconut source)
        Just(PrefixTableName()), conn, filters)  #706 (line in Coconut source)
    first = escape(fields[0].fieldDB)  #708 (line in Coconut source)
    sets = [*([changes,] if updates else []), *(sql for sql, _ in copied)] or (  #709 (line in Coconut source)
        # (so that the row counts as changed)
        [f"{first}={escape(definition.entityDB)}.{first}",])  #711 (line in Coconut source)
    conflict = ",".join([escape(name) for _, name in persistUniqueToFieldNames(key)])  #713 (line in Coconut source)
    return (  #714 (line in Coconut source)
        _insert_sql(conn, definition, fields, len(records))  #715 (line in Coconut source)
        + f" ON CONFLICT ({conflict}) DO UPDATE SET {','.join(sets)}{where_sql}", [  #716 (line in Coconut source)
            *flatten(map(toPersistFields, records)),  #718 (line in Coconut source)
            *new_values,  #719 (line in Coconut source)
            *flatten((values for _, values in copied)),  #720 (line in Coconut source)
            *where_values])  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upsert_sql)  #693 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    def _copied(definition: EntityDef, collision: HandleUpdateCollision[T.Any]) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #726 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #726 (line in Coconut source)
            if _coconut.isinstance(collision, CopyField) or _coconut.isinstance(collision, CopyUnlessEq):  #726 (line in Coconut source)
                pass  #726 (line in Coconut source)
            else:  #726 (line in Coconut source)
                _coconut.match_must_be_total(collision)  #726 (line in Coconut source)
        if _coconut.isinstance(collision, CopyField):  #731 (line in Coconut source)
            _coconut_case_field_0 = collision.field  #731 (line in Coconut source)
            return (f"{fieldName(_coconut_case_field_0)}=EXCLUDED.{fieldName(_coconut_case_field_0)}", [])  #731 (line in Coconut source)
        if _coconut.isinstance(collision, CopyUnlessEq):  #732 (line in Coconut source)
            _coconut_case_field_1 = collision.field  #732 (line in Coconut source)
            x = collision.value  #732 (line in Coconut source)
            name = fieldName(_coconut_case_field_1)  #733 (line in Coconut source)
            return (  #734 (line in Coconut source)
                f"{name}=COALESCE(NULLIF(EXCLUDED.{name},?),{escape(definition.entityDB)}.{name})",  #735 (line in Coconut source)
                [toPersistValue(x),])  #736 (line in Coconut source)


        raise _coconut.NotImplementedError  #726 (line in Coconut source)
else:  #726 (line in Coconut source)
    @_coconut_match_params('2 definition, collision', {"definition": 'EntityDef', "collision": 'HandleUpdateCollision[T.Any]', "return": '(_coconut.typing.Tuple[str, T.List[PersistValue]])'})  #726 (line in Coconut source)
    def _copied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        if not _coconut_match_check_2:  #731 (line in Coconut source)
            if _coconut_match_args_len == 2:  #731 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #731 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CopyField):  #731 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CopyField and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CopyField, 'CopyField', 1)  #731 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #731 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_14[0]  #731 (line in Coconut source)
                        if not _coconut_match_kwargs:  #731 (line in Coconut source)
                            _coconut_match_check_2 = True  #731 (line in Coconut source)
            if _coconut_match_check_2:  #731 (line in Coconut source)
                field = _coconut_match_set_name_field  #731 (line in Coconut source)

                return (f"{fieldName(field)}=EXCLUDED.{fieldName(field)}", [])  #731 (line in Coconut source)

        if not _coconut_match_check_2:  #732 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("definition" not in _coconut_match_kwargs):  #732 (line in Coconut source)
                _coconut_match_set_name_definition = _coconut_match_args[0]  #732 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #732 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, CopyUnlessEq):  #732 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is CopyUnlessEq and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, CopyUnlessEq, 'CopyUnlessEq', 2)  #732 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #732 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_16[0]  #732 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #732 (line in Coconut source)
                        if not _coconut_match_kwargs:  #732 (line in Coconut source)
                            _coconut_match_check_2 = True  #732 (line in Coconut source)
            if _coconut_match_check_2:  #732 (line in Coconut source)
                definition = _coconut_match_set_name_definition  #732 (line in Coconut source)
                field = _coconut_match_set_name_field  #732 (line in Coconut source)
                x = _coconut_match_set_name_x  #732 (line in Coconut source)

                name = fieldName(field)  #733 (line in Coconut source)
                return (f"{name}=COALESCE(NULLIF(EXCLUDED.{name},?),{escape(definition.entityDB)}.{name})",  #735 (line in Coconut source)
                    [toPersistValue(x),])  #736 (line in Coconut source)



        if _coconut_match_check_2 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _copied', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




__all__ = [  #740 (line in Coconut source)
    "openSimpleConn",  #741 (line in Coconut source)
    "getSimpleConn",  #742 (line in Coconut source)
    "withPostgresqlConn",  #743 (line in Coconut source)
    "runPostgresql",  #744 (line in Coconut source)
    "createPostgresqlPool",  #745 (line in Coconut source)
    "createPostgresqlPoolModified",  #746 (line in Coconut source)
    "withPostgresqlPool",  #747 (line in Coconut source)
    "withPostgresqlPoolModified",  #748 (line in Coconut source)
    "PostgresConf",  #749 (line in Coconut source)
    "createPostgresqlPoolWithConf",  #750 (line in Coconut source)
    "withPostgresqlPoolWithConf",  #751 (line in Coconut source)
    "mockMigration",  #752 (line in Coconut source)
    "migrateEnableExtension",  #753 (line in Coconut source)
    "HandleUpdateCollision",  #754 (line in Coconut source)
    "copyField",  #755 (line in Coconut source)
    "copyUnlessEq",  #756 (line in Coconut source)
    "copyUnlessNull",  #757 (line in Coconut source)
    "copyUnlessEmpty",  #758 (line in Coconut source)
    "excludeNotEqualToOriginal",  #759 (line in Coconut source)
    "tableName",  #760 (line in Coconut source)
    "fieldName",  #761 (line in Coconut source)
    "upsertWhere",  #762 (line in Coconut source)
    "upsertManyWhere",  #763 (line in Coconut source)
    "PgInterval",  #764 (line in Coconut source)
    "PostgresArray",  #765 (line in Coconut source)
    "showSqlType",  #766 (line in Coconut source)
    "listToJSON",  #767 (line in Coconut source)
    "mapToJSON",  #768 (line in Coconut source)
    "derivePersistField",  #769 (line in Coconut source)
    "PersistValue",  #770 (line in Coconut source)
    "toPersistValue",  #771 (line in Coconut source)
    "fromPersistValueError",  #772 (line in Coconut source)
    "fromPersistValue",  #773 (line in Coconut source)
    "SqlType",  #774 (line in Coconut source)
    "sqlType",  #775 (line in Coconut source)
    "Key",  #776 (line in Coconut source)
    "toSqlKey",  #777 (line in Coconut source)
    "fromSqlKey",  #778 (line in Coconut source)
    "keyToValues",  #779 (line in Coconut source)
    "keyFromValues",  #780 (line in Coconut source)
    "Entity",  #781 (line in Coconut source)
    "EntityField",  #782 (line in Coconut source)
    "EntityFields",  #783 (line in Coconut source)
    "entityFields",  #784 (line in Coconut source)
    "persistIdField",  #785 (line in Coconut source)
    "CascadeAction",  #786 (line in Coconut source)
    "FieldDef",  #787 (line in Coconut source)
    "UniqueDef",  #788 (line in Coconut source)
    "EntityDef",  #789 (line in Coconut source)
    "entity",  #790 (line in Coconut source)
    "toDatabaseName",  #791 (line in Coconut source)
    "entityDef",  #792 (line in Coconut source)
    "getEntityKeyFields",  #793 (line in Coconut source)
    "keyAndEntityFields",  #794 (line in Coconut source)
    "persistFieldDef",  #795 (line in Coconut source)
    "toPersistFields",  #796 (line in Coconut source)
    "fromPersistValues",  #797 (line in Coconut source)
    "fromEntityValues",  #798 (line in Coconut source)
    "Unique",  #799 (line in Coconut source)
    "unique",  #800 (line in Coconut source)
    "persistUniqueKeys",  #801 (line in Coconut source)
    "persistUniqueToFieldNames",  #802 (line in Coconut source)
    "persistUniqueToValues",  #803 (line in Coconut source)
    "PersistFilter",  #804 (line in Coconut source)
    "Filter",  #805 (line in Coconut source)
    "PersistUpdate",  #806 (line in Coconut source)
    "Update",  #807 (line in Coconut source)
    "SelectOpt",  #808 (line in Coconut source)
    "limitOffsetOrder",  #809 (line in Coconut source)
    "PersistException",  #810 (line in Coconut source)
    "PersistError",  #811 (line in Coconut source)
    "PersistMarshalError",  #812 (line in Coconut source)
    "PersistInvalidField",  #813 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #814 (line in Coconut source)
    "OnlyUniqueException",  #815 (line in Coconut source)
    "UpdateException",  #816 (line in Coconut source)
    "KeyNotFound",  #817 (line in Coconut source)
    "UpsertError",  #818 (line in Coconut source)
    "get",  #819 (line in Coconut source)
    "getEntity",  #820 (line in Coconut source)
    "getJust",  #821 (line in Coconut source)
    "getJustEntity",  #822 (line in Coconut source)
    "getMany",  #823 (line in Coconut source)
    "getBy",  #824 (line in Coconut source)
    "existsBy",  #825 (line in Coconut source)
    "getByValue",  #826 (line in Coconut source)
    "selectList",  #827 (line in Coconut source)
    "selectFirst",  #828 (line in Coconut source)
    "selectSource",  #829 (line in Coconut source)
    "selectKeysList",  #830 (line in Coconut source)
    "selectKeys",  #831 (line in Coconut source)
    "count",  #832 (line in Coconut source)
    "exists",  #833 (line in Coconut source)
    "belongsTo",  #834 (line in Coconut source)
    "belongsToJust",  #835 (line in Coconut source)
    "insert",  #836 (line in Coconut source)
    "insert_",  #837 (line in Coconut source)
    "insertMany",  #838 (line in Coconut source)
    "insertMany_",  #839 (line in Coconut source)
    "insertEntityMany",  #840 (line in Coconut source)
    "insertKey",  #841 (line in Coconut source)
    "insertEntity",  #842 (line in Coconut source)
    "insertRecord",  #843 (line in Coconut source)
    "insertUnique",  #844 (line in Coconut source)
    "insertUniqueEntity",  #845 (line in Coconut source)
    "insertBy",  #846 (line in Coconut source)
    "replace",  #847 (line in Coconut source)
    "update",  #848 (line in Coconut source)
    "updateGet",  #849 (line in Coconut source)
    "updateWhere",  #850 (line in Coconut source)
    "updateWhereCount",  #851 (line in Coconut source)
    "delete",  #852 (line in Coconut source)
    "deleteBy",  #853 (line in Coconut source)
    "deleteWhere",  #854 (line in Coconut source)
    "deleteWhereCount",  #855 (line in Coconut source)
    "repsert",  #856 (line in Coconut source)
    "repsertMany",  #857 (line in Coconut source)
    "upsert",  #858 (line in Coconut source)
    "upsertBy",  #859 (line in Coconut source)
    "putMany",  #860 (line in Coconut source)
    "onlyUnique",  #861 (line in Coconut source)
    "checkUnique",  #862 (line in Coconut source)
    "checkUniqueUpdateable",  #863 (line in Coconut source)
    "replaceUnique",  #864 (line in Coconut source)
    "IsolationLevel",  #865 (line in Coconut source)
    "SqlBackend",  #866 (line in Coconut source)
    "setConnLogFunc",  #867 (line in Coconut source)
    "withBackend",  #868 (line in Coconut source)
    "rawExecute",  #869 (line in Coconut source)
    "rawExecuteCount",  #870 (line in Coconut source)
    "rawQueryRes",  #871 (line in Coconut source)
    "rawQuery",  #872 (line in Coconut source)
    "Single",  #873 (line in Coconut source)
    "rawSql",  #874 (line in Coconut source)
    "FilterTablePrefix",  #875 (line in Coconut source)
    "filterClause",  #876 (line in Coconut source)
    "filterClauseWithVals",  #877 (line in Coconut source)
    "showSqlFilter",  #878 (line in Coconut source)
    "orderClause",  #879 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #880 (line in Coconut source)
    "PersistUnsafeMigrationException",  #881 (line in Coconut source)
    "migrate",  #882 (line in Coconut source)
    "migrateModels",  #883 (line in Coconut source)
    "reportError",  #884 (line in Coconut source)
    "reportErrors",  #885 (line in Coconut source)
    "addMigration",  #886 (line in Coconut source)
    "addMigrations",  #887 (line in Coconut source)
    "runSqlCommand",  #888 (line in Coconut source)
    "parseMigration",  #889 (line in Coconut source)
    "getMigration",  #890 (line in Coconut source)
    "showMigration",  #891 (line in Coconut source)
    "printMigration",  #892 (line in Coconut source)
    "runMigration",  #893 (line in Coconut source)
    "runMigrationQuiet",  #894 (line in Coconut source)
    "runMigrationSilent",  #895 (line in Coconut source)
    "runMigrationUnsafe",  #896 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #897 (line in Coconut source)
    "runSqlConn",  #898 (line in Coconut source)
    "runSqlConnWithIsolation",  #899 (line in Coconut source)
    "runSqlPool",  #900 (line in Coconut source)
    "runSqlPoolWithIsolation",  #901 (line in Coconut source)
    "runSqlPoolNoTransaction",  #902 (line in Coconut source)
    "runSqlPersistMPool",  #903 (line in Coconut source)
    "runSqlPersistM",  #904 (line in Coconut source)
    "withSqlConn",  #905 (line in Coconut source)
    "createSqlPool",  #906 (line in Coconut source)
    "withSqlPool",  #907 (line in Coconut source)
    "transactionSave",  #908 (line in Coconut source)
    "transactionUndo", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #909 (line in Coconut source)
    "PersistText",  #924 (line in Coconut source)
    "PersistByteString",  #925 (line in Coconut source)
    "PersistInt64",  #926 (line in Coconut source)
    "PersistDouble",  #927 (line in Coconut source)
    "PersistRational",  #928 (line in Coconut source)
    "PersistBool",  #929 (line in Coconut source)
    "PersistDay",  #930 (line in Coconut source)
    "PersistTimeOfDay",  #931 (line in Coconut source)
    "PersistUTCTime",  #932 (line in Coconut source)
    "PersistNull",  #933 (line in Coconut source)
    "PersistList",  #934 (line in Coconut source)
    "PersistMap",  #935 (line in Coconut source)
    "PersistArray",  #936 (line in Coconut source)
    "PersistLiteral",  #937 (line in Coconut source)
    "SqlString",  #938 (line in Coconut source)
    "SqlInt32",  #939 (line in Coconut source)
    "SqlInt64",  #940 (line in Coconut source)
    "SqlReal",  #941 (line in Coconut source)
    "SqlNumeric",  #942 (line in Coconut source)
    "SqlBool",  #943 (line in Coconut source)
    "SqlDay",  #944 (line in Coconut source)
    "SqlTime",  #945 (line in Coconut source)
    "SqlDayTime",  #946 (line in Coconut source)
    "SqlBlob",  #947 (line in Coconut source)
    "SqlOther",  #948 (line in Coconut source)
    "Cascade",  #949 (line in Coconut source)
    "Restrict",  #950 (line in Coconut source)
    "SetNull",  #951 (line in Coconut source)
    "SetDefault",  #952 (line in Coconut source)
    "Eq",  #953 (line in Coconut source)
    "Ne",  #954 (line in Coconut source)
    "Gt",  #955 (line in Coconut source)
    "Lt",  #956 (line in Coconut source)
    "Ge",  #957 (line in Coconut source)
    "Le",  #958 (line in Coconut source)
    "In",  #959 (line in Coconut source)
    "NotIn",  #960 (line in Coconut source)
    "BackendSpecificFilter",  #961 (line in Coconut source)
    "FieldFilter",  #962 (line in Coconut source)
    "FilterAnd",  #963 (line in Coconut source)
    "FilterOr",  #964 (line in Coconut source)
    "Assign",  #965 (line in Coconut source)
    "Add",  #966 (line in Coconut source)
    "Subtract",  #967 (line in Coconut source)
    "Multiply",  #968 (line in Coconut source)
    "Divide",  #969 (line in Coconut source)
    "Asc",  #970 (line in Coconut source)
    "Desc",  #971 (line in Coconut source)
    "OffsetBy",  #972 (line in Coconut source)
    "LimitTo",  #973 (line in Coconut source)
    "Row",  #974 (line in Coconut source)
    "CautiousMigration",  #975 (line in Coconut source)
    "SqlPersistT",  #976 (line in Coconut source)
    "ReadUncommitted",  #977 (line in Coconut source)
    "ReadCommitted",  #978 (line in Coconut source)
    "RepeatableRead",  #979 (line in Coconut source)
    "Serializable",  #980 (line in Coconut source)
    "PrefixTableName",  #981 (line in Coconut source)
    "PrefixExcluded",  #982 (line in Coconut source)
    "Migration",  #983 (line in Coconut source)
    "ConnectionPool",  #984 (line in Coconut source)
    "fieldLens",  #985 (line in Coconut source)
    "insertUnique_"]  #986 (line in Coconut source)
