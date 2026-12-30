#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ff42eb4

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Database.Persist.Postgresql.Internal import PgInterval  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import PostgresArray  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Database.Persist.Postgresql.Internal import showSqlType  # NOQA (re-exported)  #60 (line in Coconut source)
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
from prelude.Database.Persist import listToJSON  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import mapToJSON  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import derivePersistField  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistValue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import toPersistValue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValueError  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import SqlType  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import sqlType  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import Key  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import toSqlKey  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import fromSqlKey  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import keyToValues  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import keyFromValues  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import Entity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import EntityField  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import EntityFields  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import entityFields  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import persistIdField  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import CascadeAction  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import FieldDef  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import UniqueDef  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import EntityDef  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import entity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import toDatabaseName  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import entityDef  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getEntityKeyFields  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import keyAndEntityFields  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import persistFieldDef  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import toPersistFields  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import fromPersistValues  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import fromEntityValues  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import Unique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import unique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueKeys  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToFieldNames  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToValues  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistFilter  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import Filter  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistUpdate  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import Update  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import SelectOpt  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import limitOffsetOrder  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistException  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistError  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistMarshalError  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistInvalidField  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import PersistForeignConstraintUnmet  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import OnlyUniqueException  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import UpdateException  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import KeyNotFound  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import UpsertError  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import get  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getJust  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getJustEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import existsBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import getByValue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import selectList  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import selectFirst  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import selectSource  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import selectKeysList  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import selectKeys  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import count  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import exists  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import belongsTo  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import belongsToJust  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insert_  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertMany_  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertEntityMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertKey  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertRecord  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertUniqueEntity  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import insertBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import replace  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import update  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import updateGet  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import updateWhere  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import updateWhereCount  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import delete  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import deleteBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import deleteWhere  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import deleteWhereCount  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import repsert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import repsertMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import upsert  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import upsertBy  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import putMany  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import onlyUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import checkUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import checkUniqueUpdateable  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import replaceUnique  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U21_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3c_U2d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U7c_U7c_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2b_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2d_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2a_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3d_U2e  # NOQA (re-exported)  #180 (line in Coconut source)
from prelude.Database.Persist.Sql import IsolationLevel  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import InsertSqlResult  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRSingle  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRInsertGet  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlBackend  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import setConnLogFunc  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import withBackend  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecute  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecuteCount  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQueryRes  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQuery  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import Single  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import rawSql  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import FilterTablePrefix  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClause  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClauseWithVals  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import showSqlFilter  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import orderClause  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import decorateSQLWithLimitOffset  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import PersistUnsafeMigrationException  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import migrateModels  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import reportError  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import reportErrors  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigrations  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlCommand  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import parseMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import getMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import showMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import printMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigration  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationQuiet  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafe  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafeQuiet  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConn  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConnWithIsolation  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolWithIsolation  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolNoTransaction  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistMPool  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistM  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlConn  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import createSqlPool  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlPool  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionSave  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionUndo  # NOQA (re-exported)  #181 (line in Coconut source)
from prelude.Database.Persist import PersistText  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistByteString  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistInt64  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistDouble  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistRational  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistBool  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistDay  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistTimeOfDay  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistUTCTime  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistNull  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistList  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistMap  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistArray  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import PersistLiteral  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlString  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlInt32  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlInt64  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlReal  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlNumeric  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlBool  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlDay  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlTime  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlDayTime  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlBlob  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SqlOther  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Cascade  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Restrict  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SetNull  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import SetDefault  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Eq  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Ne  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Gt  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Lt  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Ge  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Le  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import In  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import NotIn  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import BackendSpecificFilter  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import FieldFilter  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import FilterAnd  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import FilterOr  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Assign  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Add  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Subtract  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Multiply  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Divide  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Asc  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import Desc  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import OffsetBy  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist import LimitTo  # NOQA (re-exported)  #231 (line in Coconut source)
from prelude.Database.Persist.Sql import Row  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import CautiousMigration  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlPersistT  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadUncommitted  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadCommitted  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import RepeatableRead  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import Serializable  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixTableName  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixExcluded  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import Migration  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  # NOQA (re-exported)  #283 (line in Coconut source)
from prelude.Database.Persist import fieldLens  # NOQA (re-exported)  #296 (line in Coconut source)
from prelude.Database.Persist import insertUnique_  # NOQA (re-exported)  #296 (line in Coconut source)


# Connections:


@_coconut_tco  #305 (line in Coconut source)
def openSimpleConn(conn: _simple.Connection) -> SqlBackend:  #305 (line in Coconut source)
    """
    openSimpleConn :: LogFunc -> Connection -> IO SqlBackend
    -- a connection of Database.PostgreSQL.Simple's, which can also go on
    --  being used itself: in an action, that's
    --  withBackend(conn => ... getSimpleConn(conn) ...)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(SqlBackend)(  #312 (line in Coconut source)
        connExecute=lambda sql, values: _run(conn, sql, values).__bind__(  #313 (line in Coconut source)
            _coconut_partial(finishExecute, sql)),  #314 (line in Coconut source)
        connQuery=lambda sql, values: _query(conn, sql, values),  #316 (line in Coconut source)
        connMigrateSql=_coconut_partial(migration, conn),  #317 (line in Coconut source)
        connBegin=_coconut_partial(_begin, conn),  #318 (line in Coconut source)
        connCommit=_transaction.commit(conn),  #319 (line in Coconut source)
        connRollback=_transaction._undo(conn),  #320 (line in Coconut source)
        connClose=_simple.close(conn),  #321 (line in Coconut source)
        connEscape=escape,  #322 (line in Coconut source)
        connInsertSql=_insert_returning,  #323 (line in Coconut source)
        connOnConflict=True,  #324 (line in Coconut source)
        connNoLimit="LIMIT ALL",  #325 (line in Coconut source)
        connRDBMS="postgresql",  #326 (line in Coconut source)
        connMaxParams=2**15,  #327 (line in Coconut source)
        connLogFunc=nothing,  #328 (line in Coconut source)
        connUnderlying=conn)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openSimpleConn)  #305 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def getSimpleConn(backend: SqlBackend) -> Maybe[_simple.Connection]:  #333 (line in Coconut source)
    """
    getSimpleConn :: BackendCompatible SqlBackend backend => backend -> Maybe Connection
    """  #336 (line in Coconut source)
    conn = backend.connUnderlying  #337 (line in Coconut source)
    if (isinstance)(conn, _simple.Connection):  #338 (line in Coconut source)
        return _coconut_tail_call_of(Just)(conn)  #338 (line in Coconut source)
    return nothing  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSimpleConn)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _insert_returning(definition: EntityDef, sql: str) -> InsertSqlResult:  #341 (line in Coconut source)
    names = ",".join((escape(field.fieldDB) for field in getEntityKeyFields(definition)))  #342 (line in Coconut source)
    return _coconut_tail_call_of(ISRSingle)(f"{sql} RETURNING {names}")  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_returning)  #341 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _run(conn: _simple.Connection, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[_PQ.Result]:  #346 (line in Coconut source)
    return _coconut_tail_call_of(buildQuery(conn, sql, sql, [toParameter(x) for x in values]).__bind__)(_coconut_partial(exec, conn))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #346 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _query(  #350 (line in Coconut source)
    conn: _simple.Connection,  #351 (line in Coconut source)
    sql: str,  #352 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #353 (line in Coconut source)
    ) -> Acquire[T.Iterator[Row]]:  #354 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquire(_run(conn, sql, values), lambda _: IO.__pure__(())).__fmap__)(_coconut_partial(  #355 (line in Coconut source)
        _rows_of, conn, sql))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #350 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _rows_of(  #360 (line in Coconut source)
    conn: _simple.Connection,  #361 (line in Coconut source)
    sql: str,  #362 (line in Coconut source)
    result: _PQ.Result  #363 (line in Coconut source)
    ) -> T.Iterator[Row]:  #364 (line in Coconut source)
    _coconut_case_match_to_0 = result.status  #365 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #366 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _PQ.TuplesOk):  #366 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.TuplesOk, '_PQ.TuplesOk', 0)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #366 (line in Coconut source)
            _coconut_case_match_check_0 = True  #366 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #366 (line in Coconut source)
        fields = resultFields(conn, result)  #367 (line in Coconut source)
        return map(_coconut_partial(convertedRow, fields), result.rows)  #368 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #369 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _PQ.CommandOk):  #369 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.CommandOk, '_PQ.CommandOk', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #369 (line in Coconut source)
                _coconut_case_match_check_0 = True  #369 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #369 (line in Coconut source)
            # (which has no rows)
            return iter(())  #371 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #372 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _PQ.EmptyQuery):  #372 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, _PQ.EmptyQuery, '_PQ.EmptyQuery', 0)  # type: _coconut_matched_fields  #372 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #372 (line in Coconut source)
                _coconut_case_match_check_0 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #372 (line in Coconut source)
            raise _simple.QueryError("query: Empty query", sql)  #373 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #374 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(throwResultError(result))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_of)  #360 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    def _begin(conn: _simple.Connection, level: Maybe[IsolationLevel]) -> IO[Unit]:  #378 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RepeatableRead, 'RepeatableRead', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Serializable, 'Serializable', 0)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #380 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_0):  #380 (line in Coconut source)
            return _transaction.begin(conn)  #380 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RepeatableRead, _coconut.typing.cast(RepeatableRead, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #381 (line in Coconut source)
        if _coconut.isinstance(level, Just) and _coconut.bool():  #381 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(level))[0]  #381 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #381 (line in Coconut source)
            return _transaction.beginLevel(  #381 (line in Coconut source)
                _transaction.RepeatableRead(), conn)  #382 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Serializable, _coconut.typing.cast(Serializable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #384 (line in Coconut source)
        if _coconut.isinstance(level, Just) and _coconut.bool():  #384 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(level))[0]  #384 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #384 (line in Coconut source)
            return _transaction.beginLevel(  #384 (line in Coconut source)
                _transaction.Serializable(), conn)  #385 (line in Coconut source)
        # (there's no ReadUncommitted in PostgreSQL)
        return _transaction.beginLevel(_transaction.ReadCommitted(), conn)  #388 (line in Coconut source)


else:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    @_coconut_match_params('2 conn, level', {"conn": '_simple.Connection', "level": 'Maybe[IsolationLevel]', "return": 'IO[Unit]'})  #378 (line in Coconut source)
    def _begin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_0:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing):  #380 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_0 = True  #380 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #380 (line in Coconut source)
                        _coconut_match_check_0 = None  #380 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #380 (line in Coconut source)
            if _coconut_match_check_0:  #380 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #380 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.begin)(conn)  #380 (line in Coconut source)

        if not _coconut_match_check_0:  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just):  #381 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #381 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #381 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, RepeatableRead):  #381 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RepeatableRead, 'RepeatableRead', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #381 (line in Coconut source)
                                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                                    _coconut_match_check_0 = True  #381 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #381 (line in Coconut source)
                                _coconut_match_check_0 = None  #381 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_7, RepeatableRead, 'RepeatableRead', 0, ())  #381 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #381 (line in Coconut source)
                        _coconut_match_check_0 = None  #381 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #381 (line in Coconut source)
            if _coconut_match_check_0:  #381 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #381 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.beginLevel)(  #381 (line in Coconut source)
                    _transaction.RepeatableRead(), conn)  #382 (line in Coconut source)

        if not _coconut_match_check_0:  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #384 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #384 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #384 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Serializable):  #384 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Serializable, 'Serializable', 0)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #384 (line in Coconut source)
                                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                    _coconut_match_check_0 = True  #384 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #384 (line in Coconut source)
                                _coconut_match_check_0 = None  #384 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_11, Serializable, 'Serializable', 0, ())  #384 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #384 (line in Coconut source)
                        _coconut_match_check_0 = None  #384 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #384 (line in Coconut source)
            if _coconut_match_check_0:  #384 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #384 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.beginLevel)(  #384 (line in Coconut source)
                    _transaction.Serializable(), conn)  #385 (line in Coconut source)


        if not _coconut_match_check_0:  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_0 = True  #388 (line in Coconut source)
            if _coconut_match_check_0:  #388 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #388 (line in Coconut source)

                return _coconut_tail_call_of(_transaction.beginLevel)(_transaction.ReadCommitted(), conn)  #388 (line in Coconut source)



        if not _coconut_match_check_0:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _begin', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #378 (line in Coconut source)




@_coconut_tco  #391 (line in Coconut source)
def _open(  #391 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #392 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]]=const(IO.__pure__(()))  #393 (line in Coconut source)
    ) -> IO[SqlBackend]:  #394 (line in Coconut source)
    return _coconut_tail_call_of(_simple.connectPostgreSQL(connstr).__bind__)(lambda conn: (  #395 (line in Coconut source)
        onException(modify(conn), _simple.close(conn)).__fmap__(  #396 (line in Coconut source)
            lambda _: openSimpleConn(conn))))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #391 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def withPostgresqlConn(connstr: _coconut.typing.Union[str, bytes], use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #402 (line in Coconut source)
    """
    withPostgresqlConn :: (MonadUnliftIO m, MonadLoggerIO m) => ConnectionString -> (SqlBackend -> m a) -> m a
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(withSqlConn)(_open(connstr), use)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlConn)  #402 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def runPostgresql(connstr: _coconut.typing.Union[str, bytes], action: SqlPersistT[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #409 (line in Coconut source)
    """
    -- (not in Haskell) runs an action in a transaction, on a connection that's
    --  only for it, as runSqlite does
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(withPostgresqlConn)(connstr, _coconut_partial(runSqlConn, action))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPostgresql)  #409 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def createPostgresqlPool(connstr: _coconut.typing.Union[str, bytes], size: int) -> IO[ConnectionPool]:  #417 (line in Coconut source)
    """
    createPostgresqlPool :: (MonadUnliftIO m, MonadLoggerIO m) => ConnectionString -> Int -> m (Pool SqlBackend)
    -- of at most size connections, which don't close until destroyAllResources
    --  or ten minutes of not being used
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(connstr), size)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPool)  #417 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def createPostgresqlPoolModified(  #426 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]],  #427 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #428 (line in Coconut source)
    size: int  #429 (line in Coconut source)
    ) -> IO[ConnectionPool]:  #430 (line in Coconut source)
    """
    createPostgresqlPoolModified :: (Connection -> IO ()) -> ConnectionString -> Int -> m (Pool SqlBackend)
    -- does something with each new connection, such as setting its search_path
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(connstr, modify), size)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPoolModified)  #426 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def withPostgresqlPool(  #438 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #439 (line in Coconut source)
    size: int,  #440 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_2]]  #441 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #442 (line in Coconut source)
    """
    withPostgresqlPool :: (MonadLoggerIO m, MonadUnliftIO m) => ConnectionString -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(connstr), size, use)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPool)  #438 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def withPostgresqlPoolModified(  #449 (line in Coconut source)
    modify: _coconut.typing.Callable[[_simple.Connection], IO[Unit]],  #450 (line in Coconut source)
    connstr: _coconut.typing.Union[str, bytes],  #451 (line in Coconut source)
    size: int,  #452 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_3]]  #453 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #454 (line in Coconut source)
    """
    withPostgresqlPoolModified :: (Connection -> IO ()) -> ConnectionString -> Int -> (Pool SqlBackend -> m t) -> m t
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(connstr, modify), size, use)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPoolModified)  #449 (line in Coconut source)


class PostgresConf(_coconut.NamedTuple("PostgresConf", [("pgConnStr", 'str'), ("pgPoolStripes", 'int'), ("pgPoolIdleTimeout", 'int'), ("pgPoolSize", 'int')])):  #461 (line in Coconut source)
    """
    data PostgresConf
      = PostgresConf { pgConnStr :: ConnectionString, pgPoolStripes :: Int, pgPoolIdleTimeout :: Integer, pgPoolSize :: Int }
    -- settings for a pool, which can be read from JSON or YAML that has a
    --  database, host, user, and password, and maybe a port, poolsize,
    --  stripes, and idleTimeout
    """  #473 (line in Coconut source)

    __slots__ = ()  #461 (line in Coconut source)
    _coconut_is_data = True  #461 (line in Coconut source)
    __match_args__ = ('pgConnStr', 'pgPoolStripes', 'pgPoolIdleTimeout', 'pgPoolSize')  #461 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #461 (line in Coconut source)
    def __eq__(self, other):  #461 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #461 (line in Coconut source)
    def __hash__(self):  #461 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #461 (line in Coconut source)
    if not TYPE_CHECKING:  #461 (line in Coconut source)
        pgConnStr: str  #461 (line in Coconut source)
        pgPoolStripes: int  #461 (line in Coconut source)
        pgPoolIdleTimeout: int  #461 (line in Coconut source)
        pgPoolSize: int  #461 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #461 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #461 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #461 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #461 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #461 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pgConnStr, pgPoolStripes, pgPoolIdleTimeout, pgPoolSize,) = _coconut.data_field_getters(4)  #461 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #461 (line in Coconut source)
    def __new__(cls,  #461 (line in Coconut source)
        pgConnStr: str,  #462 (line in Coconut source)
        pgPoolStripes: int=1,  #463 (line in Coconut source)
        pgPoolIdleTimeout: int=600,  #464 (line in Coconut source)
        pgPoolSize: int=10):  #465 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pgConnStr, pgPoolStripes, pgPoolIdleTimeout, pgPoolSize))  #461 (line in Coconut source)
    if not TYPE_CHECKING:  #461 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #461 (line in Coconut source)
        _field_defaults = {"pgPoolStripes": __new__.__defaults__[0], "pgPoolIdleTimeout": __new__.__defaults__[1], "pgPoolSize": __new__.__defaults__[2]}  #461 (line in Coconut source)

    @staticmethod  #475 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, PostgresConf]:  #476 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #477 (line in Coconut source)
            lambda err: Left("Persistent: error loading PostgreSQL conf: " + err),  #478 (line in Coconut source)
            lambda conf: Right(conf.settings()),  #479 (line in Coconut source)
            parseJSON(_Settings, v))  #480 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pgConnStr', 'pgPoolStripes', 'pgPoolIdleTimeout', 'pgPoolSize'))  #477 (line in Coconut source)

class _Settings(_coconut.NamedTuple("_Settings", [("database", 'str'), ("host", 'str'), ("user", 'str'), ("password", 'str'), ("port", 'Maybe[int]'), ("poolsize", 'Maybe[int]'), ("stripes", 'Maybe[int]'), ("idleTimeout", 'Maybe[int]')])):  #484 (line in Coconut source)
    """PostgresConf, as it's in JSON."""  #494 (line in Coconut source)

    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('database', 'host', 'user', 'password', 'port', 'poolsize', 'stripes', 'idleTimeout')  #484 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        database: str  #484 (line in Coconut source)
        host: str  #484 (line in Coconut source)
        user: str  #484 (line in Coconut source)
        password: str  #484 (line in Coconut source)
        port: Maybe[int]  #484 (line in Coconut source)
        poolsize: Maybe[int]  #484 (line in Coconut source)
        stripes: Maybe[int]  #484 (line in Coconut source)
        idleTimeout: Maybe[int]  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (database, host, user, password, port, poolsize, stripes, idleTimeout,) = _coconut.data_field_getters(8)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)

    def settings(self) -> PostgresConf:  #496 (line in Coconut source)
        return PostgresConf(  #497 (line in Coconut source)
            _simple.postgreSQLConnectionString(_simple.ConnectInfo(  #498 (line in Coconut source)
                connectHost=self.host,  #499 (line in Coconut source)
                connectPort=fromMaybe(5432, self.port),  #500 (line in Coconut source)
                connectUser=self.user,  #501 (line in Coconut source)
                connectPassword=self.password,  #502 (line in Coconut source)
                connectDatabase=self.database)),  #503 (line in Coconut source)
            fromMaybe(1, self.stripes),  #505 (line in Coconut source)
            fromMaybe(600, self.idleTimeout),  #506 (line in Coconut source)
            fromMaybe(10, self.poolsize))  #507 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('database', 'host', 'user', 'password', 'port', 'poolsize', 'stripes', 'idleTimeout'))  #497 (line in Coconut source)

@_coconut_tco  #511 (line in Coconut source)
def createPostgresqlPoolWithConf(conf: PostgresConf) -> IO[ConnectionPool]:  #511 (line in Coconut source)
    """
    createPostgresqlPoolWithConf :: PostgresConf -> PostgresConfHooks -> m (Pool SqlBackend)
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(newPool)(setNumStripes(Just(conf.pgPoolStripes), defaultPoolConfig(  #515 (line in Coconut source)
        _open(conf.pgConnStr), ((lambda _coconut_obj: _coconut_obj.connClose) if TYPE_CHECKING else _coconut.operator.attrgetter("connClose")), conf.pgPoolIdleTimeout, conf.pgPoolSize)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createPostgresqlPoolWithConf)  #511 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def withPostgresqlPoolWithConf(  #520 (line in Coconut source)
    conf: PostgresConf,  #521 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_4]]  #522 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #523 (line in Coconut source)
    """
    withPostgresqlPoolWithConf :: PostgresConf -> PostgresConfHooks -> (Pool SqlBackend -> m a) -> m a
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createPostgresqlPoolWithConf(conf), destroyAllResources, use)  #527 (line in Coconut source)


# Migrations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgresqlPoolWithConf)  #520 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def mockMigration(wanted: Migration) -> IO[Unit]:  #533 (line in Coconut source)
    """
    mockMigration :: Migration -> IO ()
    -- writes what a migration would do to a database with nothing in it, without one
    """  #537 (line in Coconut source)
    backend = SqlBackend(  #538 (line in Coconut source)
        connExecute=lambda _sql, _values: IO.__pure__(0),  #539 (line in Coconut source)
        connQuery=lambda _sql, _values: mkAcquire(IO(lambda: iter(())), lambda _: IO.__pure__(())),  #540 (line in Coconut source)
        connMigrateSql=lambda definition: IO.__pure__(creation(definition)),  #541 (line in Coconut source)
        connBegin=lambda _: IO.__pure__(()),  #542 (line in Coconut source)
        connCommit=IO.__pure__(()),  #543 (line in Coconut source)
        connRollback=IO.__pure__(()),  #544 (line in Coconut source)
        connClose=IO.__pure__(()),  #545 (line in Coconut source)
        connEscape=escape,  #546 (line in Coconut source)
        connInsertSql=_insert_returning,  #547 (line in Coconut source)
        connOnConflict=True,  #548 (line in Coconut source)
        connNoLimit="LIMIT ALL",  #549 (line in Coconut source)
        connRDBMS="postgresql",  #550 (line in Coconut source)
        connMaxParams=2**15,  #551 (line in Coconut source)
        connLogFunc=nothing,  #552 (line in Coconut source)
        connUnderlying=None)  #553 (line in Coconut source)
    return _coconut_tail_call_of(_unwrapped)(printMigration(wanted), backend)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mockMigration)  #533 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def migrateEnableExtension(name: str) -> Migration:  #558 (line in Coconut source)
    """
    migrateEnableExtension :: Text -> Migration
    -- so that there's an extension that comes with PostgreSQL, such as pgcrypto
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(_in_database(rawSql(  #563 (line in Coconut source)
        Single[int],  #564 (line in Coconut source)
        "SELECT COUNT(*) FROM pg_catalog.pg_extension WHERE extname = ?",  #565 (line in Coconut source)
        [PersistText(name),]  #566 (line in Coconut source)
        )).__bind__)(lambda found: addMigrations(  #567 (line in Coconut source)
        [] if found[0].unSingle else [(False, f"CREATe EXTENSION {escape(name)}"),]))  #568 (line in Coconut source)


# Changing what's already there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrateEnableExtension)  #558 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #575 (line in Coconut source)
class _coconut_union_HandleUpdateCollision(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_R_0]):  #575 (line in Coconut source)
    """
    data HandleUpdateCollision record
    -- what to do with a field of a row that's already there
    """  #579 (line in Coconut source)
    __slots__ = ()  #575 (line in Coconut source)
    if TYPE_CHECKING:  #575 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HandleUpdateCollision[_coconut.typing.Any]], ...]]'  #575 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HandleUpdateCollision[_coconut.typing.Any]]]'  #575 (line in Coconut source)
    else:  #575 (line in Coconut source)
        _coconut_union_variants = ('CopyField', 'CopyUnlessEq')  #575 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HandleUpdateCollision = _coconut.class_named(_coconut_py_str('HandleUpdateCollision'))(_coconut_union_HandleUpdateCollision)  #575 (line in Coconut source)
if TYPE_CHECKING:  #580 (line in Coconut source)
    class _coconut_data_fields_CopyField(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_0, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #580 (line in Coconut source)
        __match_args__ = ('field',)  #580 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_0, T.Any]'):  #580 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #580 (line in Coconut source)
        @_coconut.property  #580 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_0, T.Any]':  #580 (line in Coconut source)
            raise _coconut.NotImplementedError()  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    class _coconut_data_fields_CopyField(_coconut.NamedTuple("CopyField", [("field", 'EntityField[_coconut_typevar_R_0, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #580 (line in Coconut source)
        __slots__ = ()  #580 (line in Coconut source)
class CopyField(_coconut_union_HandleUpdateCollision[_coconut_typevar_R_0], _coconut_data_fields_CopyField[_coconut_typevar_R_0], _coconut.union_variant):  #580 (line in Coconut source)
    __slots__ = ()  #580 (line in Coconut source)
    _coconut_is_data = True  #580 (line in Coconut source)
    __match_args__ = ('field',)  #580 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #580 (line in Coconut source)
    def __eq__(self, other):  #580 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #580 (line in Coconut source)
    def __hash__(self):  #580 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #580 (line in Coconut source)
    if not TYPE_CHECKING:  #580 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_0, T.Any]  #580 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #580 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #580 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #580 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #580 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #580 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #580 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #580 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #580 (line in Coconut source)
if TYPE_CHECKING:  #581 (line in Coconut source)
    class _coconut_data_fields_CopyUnlessEq(_coconut.typing.Tuple['EntityField[_coconut_typevar_R_0, T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #581 (line in Coconut source)
        __match_args__ = ('field', 'value')  #581 (line in Coconut source)
        def __new__(cls, field: 'EntityField[_coconut_typevar_R_0, T.Any]', value: 'T.Any'):  #581 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #581 (line in Coconut source)
        @_coconut.property  #581 (line in Coconut source)
        def field(self) -> 'EntityField[_coconut_typevar_R_0, T.Any]':  #581 (line in Coconut source)
            raise _coconut.NotImplementedError()  #581 (line in Coconut source)
        @_coconut.property  #581 (line in Coconut source)
        def value(self) -> 'T.Any':  #581 (line in Coconut source)
            raise _coconut.NotImplementedError()  #581 (line in Coconut source)
else:  #581 (line in Coconut source)
    class _coconut_data_fields_CopyUnlessEq(_coconut.NamedTuple("CopyUnlessEq", [("field", 'EntityField[_coconut_typevar_R_0, T.Any]'), ("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #581 (line in Coconut source)
        __slots__ = ()  #581 (line in Coconut source)
class CopyUnlessEq(_coconut_union_HandleUpdateCollision[_coconut_typevar_R_0], _coconut_data_fields_CopyUnlessEq[_coconut_typevar_R_0], _coconut.union_variant):  #581 (line in Coconut source)
    __slots__ = ()  #581 (line in Coconut source)
    _coconut_is_data = True  #581 (line in Coconut source)
    __match_args__ = ('field', 'value')  #581 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #581 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #581 (line in Coconut source)
    def __eq__(self, other):  #581 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #581 (line in Coconut source)
    def __hash__(self):  #581 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #581 (line in Coconut source)
    if not TYPE_CHECKING:  #581 (line in Coconut source)
        field: EntityField[_coconut_typevar_R_0, T.Any]  #581 (line in Coconut source)
        value: T.Any  #581 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #581 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #581 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #581 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #581 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #581 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field, value,) = _coconut.data_field_getters(2)  #581 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #581 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field', 'value'))  #581 (line in Coconut source)


if TYPE_CHECKING:  #575 (line in Coconut source)
    HandleUpdateCollision: _coconut.typing.TypeAlias = _coconut.typing.Union[CopyField[_coconut_typevar_R_0], CopyUnlessEq[_coconut_typevar_R_0]]  #575 (line in Coconut source)
else:  #575 (line in Coconut source)
    _coconut_union_HandleUpdateCollision.__union_variants__ = (CopyField, CopyUnlessEq)  #575 (line in Coconut source)
    _coconut_union_HandleUpdateCollision.__union__ = _coconut_union_HandleUpdateCollision  #575 (line in Coconut source)
    HandleUpdateCollision = _coconut_union_HandleUpdateCollision  #575 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #584 (line in Coconut source)

def copyField(field: EntityField[_coconut_typevar_R_1, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_1]:  #584 (line in Coconut source)
    """
    copyField :: PersistField typ => EntityField record typ -> HandleUpdateCollision record
    -- takes the new row's
    """  #588 (line in Coconut source)
    return CopyField(field)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyField)  #584 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #592 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #592 (line in Coconut source)

def copyUnlessEq(field: EntityField[_coconut_typevar_R_2, _coconut_typevar_A_5], x: _coconut_typevar_A_5) -> HandleUpdateCollision[_coconut_typevar_R_2]:  #592 (line in Coconut source)
    """
    copyUnlessEq :: PersistField typ => EntityField record typ -> typ -> HandleUpdateCollision record
    -- takes the new row's, unless it's x
    """  #596 (line in Coconut source)
    return CopyUnlessEq(field, x)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessEq)  #592 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #600 (line in Coconut source)

def copyUnlessNull(field: EntityField[_coconut_typevar_R_3, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_3]:  #600 (line in Coconut source)
    """
    copyUnlessNull :: PersistField typ => EntityField record (Maybe typ) -> HandleUpdateCollision record
    """  #603 (line in Coconut source)
    return CopyUnlessEq(field, nothing)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessNull)  #600 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #607 (line in Coconut source)

def copyUnlessEmpty(field: EntityField[_coconut_typevar_R_4, T.Any]) -> HandleUpdateCollision[_coconut_typevar_R_4]:  #607 (line in Coconut source)
    """
    copyUnlessEmpty :: (Monoid typ, PersistField typ) => EntityField record typ -> HandleUpdateCollision record
    """  #610 (line in Coconut source)
    tp = persistFieldDef(field).fieldType  #611 (line in Coconut source)
    return CopyUnlessEq(field, _empty_of(*type_parts(tp)))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyUnlessEmpty)  #607 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def _empty_of(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #615 (line in Coconut source)

        _coconut_case_origin_0 = origin  #617 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__mempty__"):  #617 (line in Coconut source)
            return method(_coconut_case_origin_0, "__mempty__")()  #617 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #618 (line in Coconut source)
        if _coconut_case_origin_1 is Maybe:  #618 (line in Coconut source)
            return nothing  #618 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #619 (line in Coconut source)
        return _coconut_case_origin_2()  #619 (line in Coconut source)


else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('2 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #615 (line in Coconut source)
    def _empty_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #615 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
        if not _coconut_match_check_1:  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #617 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #617 (line in Coconut source)
                if not _coconut_match_kwargs:  #617 (line in Coconut source)
                    _coconut_match_check_1 = True  #617 (line in Coconut source)
            if _coconut_match_check_1:  #617 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #617 (line in Coconut source)
                if (defines)(origin, "__mempty__"):  #617 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__mempty__"))()  #617 (line in Coconut source)
                else:  #617 (line in Coconut source)
                    _coconut_match_check_1 = False  #617 (line in Coconut source)

        if not _coconut_match_check_1:  #618 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #618 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #618 (line in Coconut source)
                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                    _coconut_match_check_1 = True  #618 (line in Coconut source)
            if _coconut_match_check_1:  #618 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #618 (line in Coconut source)
                if origin is Maybe:  #618 (line in Coconut source)

                    return nothing  #618 (line in Coconut source)
                else:  #618 (line in Coconut source)
                    _coconut_match_check_1 = False  #618 (line in Coconut source)

        if not _coconut_match_check_1:  #619 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #619 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #619 (line in Coconut source)
                if not _coconut_match_kwargs:  #619 (line in Coconut source)
                    _coconut_match_check_1 = True  #619 (line in Coconut source)
            if _coconut_match_check_1:  #619 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #619 (line in Coconut source)

                return _coconut_tail_call_of(origin)()  #619 (line in Coconut source)



        if _coconut_match_check_1 is False:  #615 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _empty_of', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)




_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #622 (line in Coconut source)

@_coconut_tco  #626 (line in Coconut source)
def excludeNotEqualToOriginal(field: EntityField[_coconut_typevar_R_5, T.Any]) -> Filter[_coconut_typevar_R_5]:  #622 (line in Coconut source)
    """
    excludeNotEqualToOriginal :: (PersistField typ, PersistEntity rec) => EntityField rec typ -> Filter rec
    -- a filter for upsertWhere: whether the new row's isn't what's there
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(FieldFilter)(field, PersistLiteral("EXCLUDED." + fieldName(field)), Ne())  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(excludeNotEqualToOriginal)  #622 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def tableName(record: T.Any) -> str:  #630 (line in Coconut source)
    """
    tableName :: PersistEntity record => record -> Text
    -- of a record, or an entity, in quotes
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(escape)(entityDef(record if (isinstance)(record, type) else type(record)).entityDB)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableName)  #630 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def fieldName(field: EntityField[T.Any, T.Any]) -> str:  #638 (line in Coconut source)
    """
    fieldName :: PersistEntity record => EntityField record typ -> Text
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(escape)(persistFieldDef(field).fieldDB)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldName)  #638 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #645 (line in Coconut source)

@_coconut_tco  #654 (line in Coconut source)
def upsertWhere(  #645 (line in Coconut source)
    record: _coconut_typevar_R_6,  #646 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_6]],  #647 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_6]]  #648 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #649 (line in Coconut source)
    """
    upsertWhere :: OnlyOneUniqueKey record => record -> [Update record] -> [Filter record] -> ReaderT backend m ()
    -- inserts a record, or updates the row that has its unique key, if that
    --  fits the filters
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(upsertManyWhere)([record,], [], updates, filters)  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertWhere)  #645 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #658 (line in Coconut source)

@_coconut_tco  #669 (line in Coconut source)
def upsertManyWhere(  #658 (line in Coconut source)
    records: _coconut.typing.Sequence[_coconut_typevar_R_7],  #659 (line in Coconut source)
    collisions: _coconut.typing.Sequence[HandleUpdateCollision[_coconut_typevar_R_7]],  #660 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[_coconut_typevar_R_7]],  #661 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_7]]  #662 (line in Coconut source)
    ) -> SqlPersistT[Unit]:  #663 (line in Coconut source)
    """
    upsertManyWhere ::
        OnlyOneUniqueKey record => [record] -> [HandleUpdateCollision record] -> [Update record] -> [Filter record] -> ReaderT backend m ()
    -- inserts records. For one whose unique key a row already has, the row's
    --  fields change as collisions and updates say, if it fits the filters
    """  #669 (line in Coconut source)
    if records:  #674 (line in Coconut source)
        return _coconut_tail_call_of(onlyUnique(records[0]).__bind__(lambda key: withBackend(lambda conn: _execute(  #671 (line in Coconut source)
                conn, *_upsert_sql(conn, key, records, collisions, updates, filters)  #672 (line in Coconut source)
            ))).__fmap__)(const(()))  #673 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda _: IO.__pure__(()))  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsertManyWhere)  #658 (line in Coconut source)


def _upsert_sql(  #679 (line in Coconut source)
    conn: SqlBackend,  #680 (line in Coconut source)
    key: Unique[T.Any],  #681 (line in Coconut source)
    records: _coconut.typing.Sequence[T.Any],  #682 (line in Coconut source)
    collisions: _coconut.typing.Sequence[HandleUpdateCollision[T.Any]],  #683 (line in Coconut source)
    updates: _coconut.typing.Sequence[Update[T.Any]],  #684 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[T.Any]]) -> (  #685 (line in Coconut source)
    _coconut.typing.Tuple[str, T.List[PersistValue]]):  #686 (line in Coconut source)
    definition = entityDef(key.entity)  #687 (line in Coconut source)
    fields = definition.entityFields  #688 (line in Coconut source)
    copied = [_copied(definition, collision) for collision in collisions]  #689 (line in Coconut source)
    changes, new_values = updateClause(Just(PrefixTableName()), conn, updates)  #690 (line in Coconut source)
    where_sql, where_values = filterClauseWithVals(  #691 (line in Coconut source)
        Just(PrefixTableName()), conn, filters)  #692 (line in Coconut source)
    first = escape(fields[0].fieldDB)  #694 (line in Coconut source)
    sets = [*([changes,] if updates else []), *(sql for sql, _ in copied)] or (  #695 (line in Coconut source)
        # (so that the row counts as changed)
        [f"{first}={escape(definition.entityDB)}.{first}",])  #697 (line in Coconut source)
    conflict = ",".join((escape(name) for _, name in persistUniqueToFieldNames(key)))  #699 (line in Coconut source)
    return (  #700 (line in Coconut source)
        _insert_sql(conn, definition, fields, len(records))  #701 (line in Coconut source)
        + f" ON CONFLICT ({conflict}) DO UPDATE SET {','.join(sets)}{where_sql}", [  #702 (line in Coconut source)
            *flatten(map(toPersistFields, records)),  #704 (line in Coconut source)
            *new_values,  #705 (line in Coconut source)
            *flatten((values for _, values in copied)),  #706 (line in Coconut source)
            *where_values])  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upsert_sql)  #679 (line in Coconut source)


if TYPE_CHECKING:  #712 (line in Coconut source)
    def _copied(definition: EntityDef, collision: HandleUpdateCollision[T.Any]) -> (_coconut.typing.Tuple[str, T.List[PersistValue]]):  #712 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #712 (line in Coconut source)
            if _coconut.isinstance(collision, CopyField) or _coconut.isinstance(collision, CopyUnlessEq):  #712 (line in Coconut source)
                pass  #712 (line in Coconut source)
            else:  #712 (line in Coconut source)
                _coconut.match_must_be_total(collision)  #712 (line in Coconut source)
        if _coconut.isinstance(collision, CopyField):  #717 (line in Coconut source)
            _coconut_case_field_0 = collision.field  #717 (line in Coconut source)
            return (f"{fieldName(_coconut_case_field_0)}=EXCLUDED.{fieldName(_coconut_case_field_0)}", [])  #717 (line in Coconut source)
        if _coconut.isinstance(collision, CopyUnlessEq):  #718 (line in Coconut source)
            _coconut_case_field_1 = collision.field  #718 (line in Coconut source)
            x = collision.value  #718 (line in Coconut source)
            name = fieldName(_coconut_case_field_1)  #719 (line in Coconut source)
            return (  #720 (line in Coconut source)
                f"{name}=COALESCE(NULLIF(EXCLUDED.{name},?),{escape(definition.entityDB)}.{name})",  #721 (line in Coconut source)
                [toPersistValue(x),])  #722 (line in Coconut source)


        raise _coconut.NotImplementedError  #712 (line in Coconut source)
else:  #712 (line in Coconut source)
    @_coconut_match_params('2 definition, collision', {"definition": 'EntityDef', "collision": 'HandleUpdateCollision[T.Any]', "return": '(_coconut.typing.Tuple[str, T.List[PersistValue]])'})  #712 (line in Coconut source)
    def _copied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #712 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #712 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #712 (line in Coconut source)
        if not _coconut_match_check_2:  #717 (line in Coconut source)
            if _coconut_match_args_len == 2:  #717 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #717 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CopyField):  #717 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CopyField and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CopyField, 'CopyField', 1)  #717 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #717 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_14[0]  #717 (line in Coconut source)
                        if not _coconut_match_kwargs:  #717 (line in Coconut source)
                            _coconut_match_check_2 = True  #717 (line in Coconut source)
            if _coconut_match_check_2:  #717 (line in Coconut source)
                field = _coconut_match_set_name_field  #717 (line in Coconut source)

                return (f"{fieldName(field)}=EXCLUDED.{fieldName(field)}", [])  #717 (line in Coconut source)

        if not _coconut_match_check_2:  #718 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("definition" not in _coconut_match_kwargs):  #718 (line in Coconut source)
                _coconut_match_set_name_definition = _coconut_match_args[0]  #718 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #718 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, CopyUnlessEq):  #718 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is CopyUnlessEq and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, CopyUnlessEq, 'CopyUnlessEq', 2)  #718 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #718 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_16[0]  #718 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #718 (line in Coconut source)
                        if not _coconut_match_kwargs:  #718 (line in Coconut source)
                            _coconut_match_check_2 = True  #718 (line in Coconut source)
            if _coconut_match_check_2:  #718 (line in Coconut source)
                definition = _coconut_match_set_name_definition  #718 (line in Coconut source)
                field = _coconut_match_set_name_field  #718 (line in Coconut source)
                x = _coconut_match_set_name_x  #718 (line in Coconut source)

                name = fieldName(field)  #719 (line in Coconut source)
                return (f"{name}=COALESCE(NULLIF(EXCLUDED.{name},?),{escape(definition.entityDB)}.{name})",  #721 (line in Coconut source)
                    [toPersistValue(x),])  #722 (line in Coconut source)



        if _coconut_match_check_2 is False:  #712 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _copied', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)




__all__ = [  #726 (line in Coconut source)
    "openSimpleConn",  #727 (line in Coconut source)
    "getSimpleConn",  #728 (line in Coconut source)
    "withPostgresqlConn",  #729 (line in Coconut source)
    "runPostgresql",  #730 (line in Coconut source)
    "createPostgresqlPool",  #731 (line in Coconut source)
    "createPostgresqlPoolModified",  #732 (line in Coconut source)
    "withPostgresqlPool",  #733 (line in Coconut source)
    "withPostgresqlPoolModified",  #734 (line in Coconut source)
    "PostgresConf",  #735 (line in Coconut source)
    "createPostgresqlPoolWithConf",  #736 (line in Coconut source)
    "withPostgresqlPoolWithConf",  #737 (line in Coconut source)
    "mockMigration",  #738 (line in Coconut source)
    "migrateEnableExtension",  #739 (line in Coconut source)
    "HandleUpdateCollision",  #740 (line in Coconut source)
    "copyField",  #741 (line in Coconut source)
    "copyUnlessEq",  #742 (line in Coconut source)
    "copyUnlessNull",  #743 (line in Coconut source)
    "copyUnlessEmpty",  #744 (line in Coconut source)
    "excludeNotEqualToOriginal",  #745 (line in Coconut source)
    "tableName",  #746 (line in Coconut source)
    "fieldName",  #747 (line in Coconut source)
    "upsertWhere",  #748 (line in Coconut source)
    "upsertManyWhere",  #749 (line in Coconut source)
    "PgInterval",  #750 (line in Coconut source)
    "PostgresArray",  #751 (line in Coconut source)
    "showSqlType",  #752 (line in Coconut source)
    "listToJSON",  #753 (line in Coconut source)
    "mapToJSON",  #754 (line in Coconut source)
    "derivePersistField",  #755 (line in Coconut source)
    "PersistValue",  #756 (line in Coconut source)
    "toPersistValue",  #757 (line in Coconut source)
    "fromPersistValueError",  #758 (line in Coconut source)
    "fromPersistValue",  #759 (line in Coconut source)
    "SqlType",  #760 (line in Coconut source)
    "sqlType",  #761 (line in Coconut source)
    "Key",  #762 (line in Coconut source)
    "toSqlKey",  #763 (line in Coconut source)
    "fromSqlKey",  #764 (line in Coconut source)
    "keyToValues",  #765 (line in Coconut source)
    "keyFromValues",  #766 (line in Coconut source)
    "Entity",  #767 (line in Coconut source)
    "EntityField",  #768 (line in Coconut source)
    "EntityFields",  #769 (line in Coconut source)
    "entityFields",  #770 (line in Coconut source)
    "persistIdField",  #771 (line in Coconut source)
    "CascadeAction",  #772 (line in Coconut source)
    "FieldDef",  #773 (line in Coconut source)
    "UniqueDef",  #774 (line in Coconut source)
    "EntityDef",  #775 (line in Coconut source)
    "entity",  #776 (line in Coconut source)
    "toDatabaseName",  #777 (line in Coconut source)
    "entityDef",  #778 (line in Coconut source)
    "getEntityKeyFields",  #779 (line in Coconut source)
    "keyAndEntityFields",  #780 (line in Coconut source)
    "persistFieldDef",  #781 (line in Coconut source)
    "toPersistFields",  #782 (line in Coconut source)
    "fromPersistValues",  #783 (line in Coconut source)
    "fromEntityValues",  #784 (line in Coconut source)
    "Unique",  #785 (line in Coconut source)
    "unique",  #786 (line in Coconut source)
    "persistUniqueKeys",  #787 (line in Coconut source)
    "persistUniqueToFieldNames",  #788 (line in Coconut source)
    "persistUniqueToValues",  #789 (line in Coconut source)
    "PersistFilter",  #790 (line in Coconut source)
    "Filter",  #791 (line in Coconut source)
    "PersistUpdate",  #792 (line in Coconut source)
    "Update",  #793 (line in Coconut source)
    "SelectOpt",  #794 (line in Coconut source)
    "limitOffsetOrder",  #795 (line in Coconut source)
    "PersistException",  #796 (line in Coconut source)
    "PersistError",  #797 (line in Coconut source)
    "PersistMarshalError",  #798 (line in Coconut source)
    "PersistInvalidField",  #799 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #800 (line in Coconut source)
    "OnlyUniqueException",  #801 (line in Coconut source)
    "UpdateException",  #802 (line in Coconut source)
    "KeyNotFound",  #803 (line in Coconut source)
    "UpsertError",  #804 (line in Coconut source)
    "get",  #805 (line in Coconut source)
    "getEntity",  #806 (line in Coconut source)
    "getJust",  #807 (line in Coconut source)
    "getJustEntity",  #808 (line in Coconut source)
    "getMany",  #809 (line in Coconut source)
    "getBy",  #810 (line in Coconut source)
    "existsBy",  #811 (line in Coconut source)
    "getByValue",  #812 (line in Coconut source)
    "selectList",  #813 (line in Coconut source)
    "selectFirst",  #814 (line in Coconut source)
    "selectSource",  #815 (line in Coconut source)
    "selectKeysList",  #816 (line in Coconut source)
    "selectKeys",  #817 (line in Coconut source)
    "count",  #818 (line in Coconut source)
    "exists",  #819 (line in Coconut source)
    "belongsTo",  #820 (line in Coconut source)
    "belongsToJust",  #821 (line in Coconut source)
    "insert",  #822 (line in Coconut source)
    "insert_",  #823 (line in Coconut source)
    "insertMany",  #824 (line in Coconut source)
    "insertMany_",  #825 (line in Coconut source)
    "insertEntityMany",  #826 (line in Coconut source)
    "insertKey",  #827 (line in Coconut source)
    "insertEntity",  #828 (line in Coconut source)
    "insertRecord",  #829 (line in Coconut source)
    "insertUnique",  #830 (line in Coconut source)
    "insertUniqueEntity",  #831 (line in Coconut source)
    "insertBy",  #832 (line in Coconut source)
    "replace",  #833 (line in Coconut source)
    "update",  #834 (line in Coconut source)
    "updateGet",  #835 (line in Coconut source)
    "updateWhere",  #836 (line in Coconut source)
    "updateWhereCount",  #837 (line in Coconut source)
    "delete",  #838 (line in Coconut source)
    "deleteBy",  #839 (line in Coconut source)
    "deleteWhere",  #840 (line in Coconut source)
    "deleteWhereCount",  #841 (line in Coconut source)
    "repsert",  #842 (line in Coconut source)
    "repsertMany",  #843 (line in Coconut source)
    "upsert",  #844 (line in Coconut source)
    "upsertBy",  #845 (line in Coconut source)
    "putMany",  #846 (line in Coconut source)
    "onlyUnique",  #847 (line in Coconut source)
    "checkUnique",  #848 (line in Coconut source)
    "checkUniqueUpdateable",  #849 (line in Coconut source)
    "replaceUnique",  #850 (line in Coconut source)
    "IsolationLevel",  #851 (line in Coconut source)
    "SqlBackend",  #852 (line in Coconut source)
    "setConnLogFunc",  #853 (line in Coconut source)
    "withBackend",  #854 (line in Coconut source)
    "rawExecute",  #855 (line in Coconut source)
    "rawExecuteCount",  #856 (line in Coconut source)
    "rawQueryRes",  #857 (line in Coconut source)
    "rawQuery",  #858 (line in Coconut source)
    "Single",  #859 (line in Coconut source)
    "rawSql",  #860 (line in Coconut source)
    "FilterTablePrefix",  #861 (line in Coconut source)
    "filterClause",  #862 (line in Coconut source)
    "filterClauseWithVals",  #863 (line in Coconut source)
    "showSqlFilter",  #864 (line in Coconut source)
    "orderClause",  #865 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #866 (line in Coconut source)
    "PersistUnsafeMigrationException",  #867 (line in Coconut source)
    "migrate",  #868 (line in Coconut source)
    "migrateModels",  #869 (line in Coconut source)
    "reportError",  #870 (line in Coconut source)
    "reportErrors",  #871 (line in Coconut source)
    "addMigration",  #872 (line in Coconut source)
    "addMigrations",  #873 (line in Coconut source)
    "runSqlCommand",  #874 (line in Coconut source)
    "parseMigration",  #875 (line in Coconut source)
    "getMigration",  #876 (line in Coconut source)
    "showMigration",  #877 (line in Coconut source)
    "printMigration",  #878 (line in Coconut source)
    "runMigration",  #879 (line in Coconut source)
    "runMigrationQuiet",  #880 (line in Coconut source)
    "runMigrationSilent",  #881 (line in Coconut source)
    "runMigrationUnsafe",  #882 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #883 (line in Coconut source)
    "runSqlConn",  #884 (line in Coconut source)
    "runSqlConnWithIsolation",  #885 (line in Coconut source)
    "runSqlPool",  #886 (line in Coconut source)
    "runSqlPoolWithIsolation",  #887 (line in Coconut source)
    "runSqlPoolNoTransaction",  #888 (line in Coconut source)
    "runSqlPersistMPool",  #889 (line in Coconut source)
    "runSqlPersistM",  #890 (line in Coconut source)
    "withSqlConn",  #891 (line in Coconut source)
    "createSqlPool",  #892 (line in Coconut source)
    "withSqlPool",  #893 (line in Coconut source)
    "transactionSave",  #894 (line in Coconut source)
    "transactionUndo", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #895 (line in Coconut source)
    "PersistText",  #910 (line in Coconut source)
    "PersistByteString",  #911 (line in Coconut source)
    "PersistInt64",  #912 (line in Coconut source)
    "PersistDouble",  #913 (line in Coconut source)
    "PersistRational",  #914 (line in Coconut source)
    "PersistBool",  #915 (line in Coconut source)
    "PersistDay",  #916 (line in Coconut source)
    "PersistTimeOfDay",  #917 (line in Coconut source)
    "PersistUTCTime",  #918 (line in Coconut source)
    "PersistNull",  #919 (line in Coconut source)
    "PersistList",  #920 (line in Coconut source)
    "PersistMap",  #921 (line in Coconut source)
    "PersistArray",  #922 (line in Coconut source)
    "PersistLiteral",  #923 (line in Coconut source)
    "SqlString",  #924 (line in Coconut source)
    "SqlInt32",  #925 (line in Coconut source)
    "SqlInt64",  #926 (line in Coconut source)
    "SqlReal",  #927 (line in Coconut source)
    "SqlNumeric",  #928 (line in Coconut source)
    "SqlBool",  #929 (line in Coconut source)
    "SqlDay",  #930 (line in Coconut source)
    "SqlTime",  #931 (line in Coconut source)
    "SqlDayTime",  #932 (line in Coconut source)
    "SqlBlob",  #933 (line in Coconut source)
    "SqlOther",  #934 (line in Coconut source)
    "Cascade",  #935 (line in Coconut source)
    "Restrict",  #936 (line in Coconut source)
    "SetNull",  #937 (line in Coconut source)
    "SetDefault",  #938 (line in Coconut source)
    "Eq",  #939 (line in Coconut source)
    "Ne",  #940 (line in Coconut source)
    "Gt",  #941 (line in Coconut source)
    "Lt",  #942 (line in Coconut source)
    "Ge",  #943 (line in Coconut source)
    "Le",  #944 (line in Coconut source)
    "In",  #945 (line in Coconut source)
    "NotIn",  #946 (line in Coconut source)
    "BackendSpecificFilter",  #947 (line in Coconut source)
    "FieldFilter",  #948 (line in Coconut source)
    "FilterAnd",  #949 (line in Coconut source)
    "FilterOr",  #950 (line in Coconut source)
    "Assign",  #951 (line in Coconut source)
    "Add",  #952 (line in Coconut source)
    "Subtract",  #953 (line in Coconut source)
    "Multiply",  #954 (line in Coconut source)
    "Divide",  #955 (line in Coconut source)
    "Asc",  #956 (line in Coconut source)
    "Desc",  #957 (line in Coconut source)
    "OffsetBy",  #958 (line in Coconut source)
    "LimitTo",  #959 (line in Coconut source)
    "Row",  #960 (line in Coconut source)
    "CautiousMigration",  #961 (line in Coconut source)
    "SqlPersistT",  #962 (line in Coconut source)
    "ReadUncommitted",  #963 (line in Coconut source)
    "ReadCommitted",  #964 (line in Coconut source)
    "RepeatableRead",  #965 (line in Coconut source)
    "Serializable",  #966 (line in Coconut source)
    "PrefixTableName",  #967 (line in Coconut source)
    "PrefixExcluded",  #968 (line in Coconut source)
    "Migration",  #969 (line in Coconut source)
    "ConnectionPool",  #970 (line in Coconut source)
    "fieldLens",  #971 (line in Coconut source)
    "insertUnique_"]  #972 (line in Coconut source)
