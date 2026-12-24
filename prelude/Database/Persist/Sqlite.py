#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43861715

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import sqlite3 as _sqlite3  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #30 (line in Coconut source)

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
from prelude.Database.Persist import listToJSON  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import mapToJSON  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import derivePersistField  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistValue  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import toPersistValue  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValueError  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValue  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import SqlType  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import sqlType  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import Key  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import toSqlKey  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import fromSqlKey  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import keyToValues  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import keyFromValues  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import Entity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import EntityField  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import EntityFields  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import entityFields  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import persistIdField  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import CascadeAction  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import FieldDef  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import UniqueDef  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import EntityDef  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import entity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import toDatabaseName  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import entityDef  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getEntityKeyFields  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import keyAndEntityFields  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import persistFieldDef  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import toPersistFields  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import fromPersistValues  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import fromEntityValues  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import Unique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import unique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueKeys  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToFieldNames  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToValues  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistFilter  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import Filter  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistUpdate  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import Update  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import SelectOpt  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import limitOffsetOrder  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistException  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistError  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistMarshalError  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistInvalidField  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import PersistForeignConstraintUnmet  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import OnlyUniqueException  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import UpdateException  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import KeyNotFound  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import UpsertError  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import get  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getEntity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getJust  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getJustEntity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getMany  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getBy  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import existsBy  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import getByValue  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import selectList  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import selectFirst  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import selectSource  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import selectKeysList  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import selectKeys  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import count  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import exists  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import belongsTo  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import belongsToJust  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insert  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insert_  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertMany  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertMany_  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertEntityMany  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertKey  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertEntity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertRecord  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertUnique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertUniqueEntity  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import insertBy  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import replace  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import update  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import updateGet  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import updateWhere  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import updateWhereCount  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import delete  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import deleteBy  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import deleteWhere  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import deleteWhereCount  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import repsert  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import repsertMany  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import upsert  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import upsertBy  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import putMany  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import onlyUnique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import checkUnique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import checkUniqueUpdateable  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import replaceUnique  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U21_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3e_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3c_U2d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3c_U2d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U7c_U7c_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2b_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2d_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2a_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U2f_U3d_U2e  # NOQA (re-exported)  #147 (line in Coconut source)
from prelude.Database.Persist.Sql import IsolationLevel  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlBackend  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import setConnLogFunc  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import withBackend  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecute  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import rawExecuteCount  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQueryRes  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import rawQuery  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import Single  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import rawSql  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import FilterTablePrefix  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClause  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import filterClauseWithVals  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import showSqlFilter  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import orderClause  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import decorateSQLWithLimitOffset  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import PersistUnsafeMigrationException  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import migrateModels  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import reportError  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import reportErrors  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import addMigrations  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlCommand  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import parseMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import getMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import showMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import printMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigration  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationQuiet  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafe  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationUnsafeQuiet  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConn  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlConnWithIsolation  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolWithIsolation  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPoolNoTransaction  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistMPool  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPersistM  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlConn  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import createSqlPool  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import withSqlPool  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionSave  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import transactionUndo  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist import PersistText  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistByteString  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistInt64  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistDouble  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistRational  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistBool  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistDay  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistTimeOfDay  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistUTCTime  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistNull  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistList  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import PersistMap  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlString  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlInt32  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlInt64  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlReal  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlNumeric  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlBool  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlDay  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlTime  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlDayTime  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlBlob  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SqlOther  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Cascade  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Restrict  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SetNull  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import SetDefault  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Eq  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Ne  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Gt  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Lt  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Ge  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Le  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import In  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import NotIn  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import BackendSpecificFilter  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import FieldFilter  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import FilterAnd  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import FilterOr  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Assign  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Add  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Subtract  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Multiply  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Divide  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Asc  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import Desc  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import OffsetBy  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist import LimitTo  # NOQA (re-exported)  #195 (line in Coconut source)
from prelude.Database.Persist.Sql import Row  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import CautiousMigration  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlPersistT  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadUncommitted  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadCommitted  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import RepeatableRead  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import Serializable  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixTableName  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixExcluded  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import Migration  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  # NOQA (re-exported)  #245 (line in Coconut source)
from prelude.Database.Persist import fieldLens  # NOQA (re-exported)  #258 (line in Coconut source)
from prelude.Database.Persist import insertUnique_  # NOQA (re-exported)  #258 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _to_sqlite(x: PersistValue) -> T.Any:  #267 (line in Coconut source)
        """A value as sqlite3 takes them."""  #267 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        if _coconut.isinstance(x, PersistBool):  #270 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(PersistBool)(x)[0]  #270 (line in Coconut source)
            return int(_coconut_case_x_0)  #270 (line in Coconut source)
        if _coconut.isinstance(x, PersistDay):  #271 (line in Coconut source)
            day = _coconut.fields_of(PersistDay)(x)[0]  #271 (line in Coconut source)
            return showGregorian(day)  #271 (line in Coconut source)
        if _coconut.isinstance(x, PersistTimeOfDay):  #272 (line in Coconut source)
            _coconut_case_time_0 = _coconut.fields_of(PersistTimeOfDay)(x)[0]  #272 (line in Coconut source)
            return show(_coconut_case_time_0)  #272 (line in Coconut source)
        if _coconut.isinstance(x, PersistUTCTime):  #273 (line in Coconut source)
            _coconut_case_time_1 = _coconut.fields_of(PersistUTCTime)(x)[0]  #273 (line in Coconut source)
            return _iso(_coconut_case_time_1)  #273 (line in Coconut source)
        if _coconut.isinstance(x, PersistRational):  #274 (line in Coconut source)
            r = _coconut.fields_of(PersistRational)(x)[0]  #274 (line in Coconut source)
            return show(r)  #274 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PersistNull, _coconut.typing.cast(PersistNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #275 (line in Coconut source)
            return None  #275 (line in Coconut source)
        if _coconut.bool():  #276 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #276 (line in Coconut source)
            return toPersistJSON(_coconut_case_x_1)  #276 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #277 (line in Coconut source)
        return _coconut_case_x_2[0]  #277 (line in Coconut source)


else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'PersistValue', "return": 'T.Any'})  #268 (line in Coconut source)
    def _to_sqlite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
        """A value as sqlite3 takes them."""  #267 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #267 (line in Coconut source)
        if not _coconut_match_check_0:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PersistBool):  #270 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)

                return int(x)  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PersistDay):  #271 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_3[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                day = _coconut_match_set_name_day  #271 (line in Coconut source)

                return _coconut_tail_call_of(showGregorian)(day)  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PersistTimeOfDay):  #272 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_5[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                time = _coconut_match_set_name_time  #272 (line in Coconut source)

                return _coconut_tail_call_of(show)(time)  #272 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PersistUTCTime):  #273 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_7[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                time = _coconut_match_set_name_time  #273 (line in Coconut source)

                return _coconut_tail_call_of(_iso)(time)  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PersistRational):  #274 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[0]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                r = _coconut_match_set_name_r  #274 (line in Coconut source)

                return _coconut_tail_call_of(show)(r)  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PersistNull):  #275 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)

                return None  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, (PersistList, PersistMap)):  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                return _coconut_tail_call_of(toPersistJSON)(x)  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)

                return x[0]  #277 (line in Coconut source)



        if _coconut_match_check_0 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_sqlite:', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




_from_sqlite = {  #280 (line in Coconut source)
    int: PersistInt64,  #281 (line in Coconut source)
    float: PersistDouble,  #282 (line in Coconut source)
    str: PersistText,  #283 (line in Coconut source)
    bytes: PersistByteString,  #284 (line in Coconut source)
    type(None): lambda _: PersistNull()}  #285 (line in Coconut source)


def _row(row: T.Tuple[T.Any, ...]) -> Row:  #289 (line in Coconut source)
    return [_from_sqlite[type(x)](x) for x in row]  #289 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #289 (line in Coconut source)


def _escape(name: str) -> str:  #295 (line in Coconut source)
    return '"' + name.replace('"', '""') + '"'  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #295 (line in Coconut source)


if TYPE_CHECKING:  #298 (line in Coconut source)
    def showSqlType(tp: SqlType) -> str:  #298 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #298 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SqlString, _coconut.typing.cast(SqlString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #303 (line in Coconut source)
            return "VARCHAR"  #303 (line in Coconut source)
        if _coconut.bool():  #304 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #304 (line in Coconut source)
            return "INTEGER"  #304 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SqlReal, _coconut.typing.cast(SqlReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #305 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #305 (line in Coconut source)
            return "REAL"  #305 (line in Coconut source)
        if _coconut.isinstance(tp, SqlNumeric):  #306 (line in Coconut source)
            precision = _coconut.fields_of(SqlNumeric)(tp)[0]  #306 (line in Coconut source)
            scale = _coconut.fields_of(SqlNumeric)(tp)[1]  #306 (line in Coconut source)
            return f"NUMERIC({precision},{scale})"  #306 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SqlDay, _coconut.typing.cast(SqlDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #307 (line in Coconut source)
            return "DATE"  #307 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SqlTime, _coconut.typing.cast(SqlTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #308 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #308 (line in Coconut source)
            return "TIME"  #308 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SqlDayTime, _coconut.typing.cast(SqlDayTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #309 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #309 (line in Coconut source)
            return "TIMESTAMP"  #309 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SqlBlob, _coconut.typing.cast(SqlBlob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #310 (line in Coconut source)
            return "BLOB"  #310 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SqlBool, _coconut.typing.cast(SqlBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #311 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_7):  #311 (line in Coconut source)
            return "BOOLEAN"  #311 (line in Coconut source)
        if _coconut.isinstance(tp, SqlOther):  #312 (line in Coconut source)
            name = _coconut.fields_of(SqlOther)(tp)[0]  #312 (line in Coconut source)
            return name  #312 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #313 (line in Coconut source)
        return str(_coconut_case_tp_1)  #313 (line in Coconut source)


else:  #298 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'SqlType', "return": 'str'})  #298 (line in Coconut source)
    def showSqlType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #298 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #298 (line in Coconut source)
        if not _coconut_match_check_1:  #303 (line in Coconut source)
            if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, SqlString):  #303 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)

                return "VARCHAR"  #303 (line in Coconut source)

        if not _coconut_match_check_1:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #304 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, (SqlInt32, SqlInt64)):  #304 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_16  #304 (line in Coconut source)
                    if not _coconut_match_kwargs:  #304 (line in Coconut source)
                        _coconut_match_check_1 = True  #304 (line in Coconut source)
            if _coconut_match_check_1:  #304 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #304 (line in Coconut source)

                return "INTEGER"  #304 (line in Coconut source)

        if not _coconut_match_check_1:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SqlReal):  #305 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_match_check_1:  #305 (line in Coconut source)

                return "REAL"  #305 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, SqlNumeric):  #306 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_precision = _coconut_match_temp_20[0]  #306 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_20[1]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                precision = _coconut_match_set_name_precision  #306 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #306 (line in Coconut source)

                return f"NUMERIC({precision},{scale})"  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, SqlDay):  #307 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)

                return "DATE"  #307 (line in Coconut source)

        if not _coconut_match_check_1:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, SqlTime):  #308 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_1 = True  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)

                return "TIME"  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, SqlDayTime):  #309 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)

                return "TIMESTAMP"  #309 (line in Coconut source)

        if not _coconut_match_check_1:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SqlBlob):  #310 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)

                return "BLOB"  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, SqlBool):  #311 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_1 = True  #311 (line in Coconut source)
            if _coconut_match_check_1:  #311 (line in Coconut source)

                return "BOOLEAN"  #311 (line in Coconut source)

        if not _coconut_match_check_1:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, SqlOther):  #312 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_1 = True  #312 (line in Coconut source)
            if _coconut_match_check_1:  #312 (line in Coconut source)
                name = _coconut_match_set_name_name  #312 (line in Coconut source)

                return name  #312 (line in Coconut source)

        if not _coconut_match_check_1:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #313 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_33  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_match_check_1:  #313 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #313 (line in Coconut source)

                return str(tp)  #313 (line in Coconut source)



        if _coconut_match_check_1 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlType:', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




if TYPE_CHECKING:  #316 (line in Coconut source)
    def _cascade_sql(event: str, action: Maybe[CascadeAction]) -> str:  #316 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #316 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #316 (line in Coconut source)
                pass  #316 (line in Coconut source)
            elif _coconut.isinstance(action, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #316 (line in Coconut source)
                _coconut.match_unhandled(action)  #316 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(action)[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Cascade, 0)[0] or Cascade) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Restrict, 0)[0] or Restrict) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetNull, 0)[0] or SetNull) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetDefault, 0)[0] or SetDefault):  #316 (line in Coconut source)
                    pass  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #316 (line in Coconut source)
            else:  #316 (line in Coconut source)
                _coconut.match_must_be_total(action)  #316 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #318 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_8):  #318 (line in Coconut source)
            return ""  #318 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Cascade, _coconut.typing.cast(Cascade, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #319 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #319 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(action)[0]  #319 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_9)  #319 (line in Coconut source)
            return f" ON {event} CASCADE"  #319 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Restrict, _coconut.typing.cast(Restrict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #320 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #320 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Just)(action)[0]  #320 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_10)  #320 (line in Coconut source)
            return f" ON {event} RESTRICT"  #320 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(SetNull, _coconut.typing.cast(SetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #321 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #321 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Just)(action)[0]  #321 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_11)  #321 (line in Coconut source)
            return f" ON {event} SET NULL"  #321 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(SetDefault, _coconut.typing.cast(SetDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #322 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #322 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Just)(action)[0]  #322 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_12)  #322 (line in Coconut source)
            return f" ON {event} SET DEFAULT"  #322 (line in Coconut source)


        raise _coconut.NotImplementedError  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    @_coconut_match_params('2 event, action', {"event": 'str', "action": 'Maybe[CascadeAction]', "return": 'str'})  #316 (line in Coconut source)
    def _cascade_sql(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_2:  #318 (line in Coconut source)
            if _coconut_match_args_len == 2:  #318 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Nothing):  #318 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_2 = True  #318 (line in Coconut source)
            if _coconut_match_check_2:  #318 (line in Coconut source)

                return ""  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Just):  #319 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #319 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[0]  #319 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Cascade):  #319 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #319 (line in Coconut source)
                                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                    _coconut_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_match_check_2:  #319 (line in Coconut source)
                event = _coconut_match_set_name_event  #319 (line in Coconut source)

                return f" ON {event} CASCADE"  #319 (line in Coconut source)

        if not _coconut_match_check_2:  #320 (line in Coconut source)
            if not TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just)) if _coconut_match_args_len == 2 else False  #320 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #320 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #320 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #320 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Just):  #320 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #320 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #320 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_42, Restrict):  #320 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                                if _coconut_match_temp_43 is not None:  #320 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #320 (line in Coconut source)
                                        _coconut_match_check_2 = True  #320 (line in Coconut source)
                if _coconut_match_check_2:  #320 (line in Coconut source)
                    event = _coconut_match_set_name_event  #320 (line in Coconut source)

                    return f" ON {event} RESTRICT"  #320 (line in Coconut source)

        if not _coconut_match_check_2:  #321 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #321 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, Just):  #321 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Just, 'Just', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #321 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[0]  #321 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_46, SetNull):  #321 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                                if _coconut_match_temp_47 is not None:  #321 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                        _coconut_match_check_2 = True  #321 (line in Coconut source)
                if _coconut_match_check_2:  #321 (line in Coconut source)
                    event = _coconut_match_set_name_event  #321 (line in Coconut source)

                    return f" ON {event} SET NULL"  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #322 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #322 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #322 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, Just):  #322 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Just, 'Just', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #322 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[0]  #322 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_50, SetDefault):  #322 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #322 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                                        _coconut_match_check_2 = True  #322 (line in Coconut source)
                if _coconut_match_check_2:  #322 (line in Coconut source)
                    event = _coconut_match_set_name_event  #322 (line in Coconut source)

                    return f" ON {event} SET DEFAULT"  #322 (line in Coconut source)



        if _coconut_match_check_2 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cascade_sql:', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




def _default_sql(field: FieldDef) -> str:  #325 (line in Coconut source)
    return (f" DEFAULT {field.fieldDefault.x}" if (isinstance)(field.fieldDefault, Just) else "")  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_sql)  #325 (line in Coconut source)


def _column_sql(field: FieldDef, temporary: bool) -> str:  #330 (line in Coconut source)
    reference = (  #331 (line in Coconut source)
        f" REFERENCES {_escape(entityDef(field.fieldReference.x).entityDB)}"  #332 (line in Coconut source)
        + _cascade_sql("DELETE", field.fieldOnDelete)  #333 (line in Coconut source)
        + _cascade_sql("UPDATE", field.fieldOnUpdate)  #334 (line in Coconut source)
        ) if (isinstance)(field.fieldReference, Just) and not temporary else ""  #335 (line in Coconut source)
    null = " NULL" if field.fieldNullable else " NOT NULL"  #336 (line in Coconut source)
    return f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)}{null}{_default_sql(field)}{reference}"  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_sql)  #330 (line in Coconut source)


def _unique_sql(found: UniqueDef) -> str:  #340 (line in Coconut source)
    columns = ",".join((_escape(name) for _, name in found.uniqueFields))  #341 (line in Coconut source)
    return f"CONSTRAINT {_escape(found.uniqueDBName)} UNIQUE ({columns})"  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_sql)  #340 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def _create_table(definition: EntityDef, name: str, temporary: bool=False) -> str:  #345 (line in Coconut source)
    _coconut_where_columns_0 = [_column_sql(field, temporary) for field in definition.entityFields]  #350 (line in Coconut source)
    _coconut_where_keys_0 = ",".join((_escape(field.fieldDB) for field in definition.entityPrimary))  #351 (line in Coconut source)

    def _coconut_where__table_sql_0(parts: T.List[str]) -> str:  #353 (line in Coconut source)
        _coconut_where_rows_0 = ",".join(parts + list(map(_unique_sql, definition.entityUniques)))  #355 (line in Coconut source)


        return f"CREATE{' TEMP' if temporary else ''} TABLE {_escape(name)}({_coconut_where_rows_0})"  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__table_sql_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #353 (line in Coconut source)


    _coconut_case_match_to_0 = definition.entityId  #346 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #347 (line in Coconut source)
    if TYPE_CHECKING:  #347 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #347 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #347 (line in Coconut source)
        field = _coconut_sentinel  #347 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #347 (line in Coconut source)
        _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        if _coconut_match_temp_52 is not None:  #347 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_52[0]  #347 (line in Coconut source)
            _coconut_case_match_check_0 = True  #347 (line in Coconut source)
    if _coconut_case_match_check_0:  #347 (line in Coconut source)
        field = _coconut_match_set_name_field  #347 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #347 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where__table_sql_0)([f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)} PRIMARY KEY{_default_sql(field)}", *_coconut_where_columns_0])  #347 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #348 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #348 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #348 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #348 (line in Coconut source)
                _coconut_case_match_check_0 = True  #348 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #348 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where__table_sql_0)([*_coconut_where_columns_0, f"PRIMARY KEY ({_coconut_where_keys_0})"])  #348 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #346 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #346 (line in Coconut source)
                _coconut.match_already_handled()  #346 (line in Coconut source)
            else:  #346 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #346 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #346 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_table)  #345 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _migration(conn: _sqlite3.Connection, definition: EntityDef) -> CautiousMigration:  #358 (line in Coconut source)
    """What makes a table be as its definition says, by comparing it with how it was made."""  #359 (line in Coconut source)
    table = definition.entityDB  #360 (line in Coconut source)
    new_sql = _create_table(definition, table)  #361 (line in Coconut source)
    _coconut_case_match_to_1 = conn.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()  #362 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #363 (line in Coconut source)
    if TYPE_CHECKING:  #363 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #363 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #363 (line in Coconut source)
        _coconut_case_match_check_1 = True  #363 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #363 (line in Coconut source)
        return [(False, new_sql),]  #363 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #364 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == new_sql):  #364 (line in Coconut source)
            _coconut_case_match_check_1 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #364 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==new_sql,) = []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #364 (line in Coconut source)
            return []  #364 (line in Coconut source)
    return _coconut_tail_call_of(_copy_table)(conn, definition, new_sql)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_migration)  #358 (line in Coconut source)


def _copy_table(  #368 (line in Coconut source)
    conn: _sqlite3.Connection,  #369 (line in Coconut source)
    definition: EntityDef,  #370 (line in Coconut source)
    new_sql: str  #371 (line in Coconut source)
    ) -> CautiousMigration:  #372 (line in Coconut source)
    """SQLite can't change most of a table, so this copies it, makes it again, and copies it back."""  #373 (line in Coconut source)
    table, backup = (  #374 (line in Coconut source)
        _escape(definition.entityDB), _escape(definition.entityDB + "_backup"))  #375 (line in Coconut source)
    old = [row[1] for row in conn.execute(f"PRAGMA table_info({table})")]  #377 (line in Coconut source)
    new = [field.fieldDB for field in keyAndEntityFields(definition)]  #378 (line in Coconut source)
    names = ",".join((_escape(name) for name in new if name in old))  #379 (line in Coconut source)
    all_names = ",".join(map(_escape, new))  #380 (line in Coconut source)
    lost = [  #381 (line in Coconut source)
        name  #382 (line in Coconut source)
        for name in old  #383 (line in Coconut source)
        if name not in new and name not in definition.entitySafeToRemove]  #384 (line in Coconut source)
    return [  #386 (line in Coconut source)
        (False, "PRAGMA defer_foreign_keys = ON"), (  #387 (line in Coconut source)
            False,  #389 (line in Coconut source)
            _create_table(  #390 (line in Coconut source)
                definition._replace(entityUniques=()),  #391 (line in Coconut source)
                definition.entityDB + "_backup",  #392 (line in Coconut source)
                True)),  #393 (line in Coconut source)
        (False, f"INSERT INTO {backup}({names}) SELECT {names} FROM {table}"),  #396 (line in Coconut source)
        (bool(lost) or _would_cascade(conn, definition.entityDB), f"DROP TABLE {table}"),  #397 (line in Coconut source)
        (False, new_sql),  #398 (line in Coconut source)
        (False, f"INSERT INTO {table}({all_names}) SELECT {all_names} FROM {backup}"),  #399 (line in Coconut source)
        (False, f"DROP TABLE {backup}")]  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_table)  #368 (line in Coconut source)


def _would_cascade(conn: _sqlite3.Connection, table: str) -> bool:  #404 (line in Coconut source)
    """Whether dropping a table would change the rows of others that refer to it."""  #405 (line in Coconut source)
    return conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1 and any(  #406 (line in Coconut source)
        (reference[2] == table and reference[6] not in ("NO ACTION", "RESTRICT")  #407 (line in Coconut source)
        for (other,) in conn.execute(  #408 (line in Coconut source)
            "SELECT name FROM sqlite_master WHERE type='table'"  #409 (line in Coconut source)
        ).fetchall()  #410 (line in Coconut source)
        for reference in conn.execute(f"PRAGMA foreign_key_list({_escape(other)})")))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_would_cascade)  #404 (line in Coconut source)


def _inserted_id(definition: EntityDef) -> str:  #415 (line in Coconut source)
    names = ",".join((_escape(field.fieldDB) for field in getEntityKeyFields(definition)))  #416 (line in Coconut source)
    return f"SELECT {names} FROM {_escape(definition.entityDB)} WHERE _ROWID_=last_insert_rowid()"  #417 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted_id)  #415 (line in Coconut source)


class SqliteConnectionInfo(_coconut.typing.NamedTuple("SqliteConnectionInfo", [("sqlConnectionStr", 'str'), ("walEnabled", 'bool'), ("fkEnabled", 'bool'), ("extraPragmas", 'T.Tuple[str, ...]')])):  #423 (line in Coconut source)
    """
    data SqliteConnectionInfo
      = SqliteConnectionInfo { _sqlConnectionStr :: Text, _walEnabled, _fkEnabled :: Bool, _extraPragmas :: [Text] }
    -- how to open a database: whether to use write-ahead logging, and to
    --  check foreign keys. A migration of a table that others refer to with
    --  onDelete is safe only if they're not checked
    """  #435 (line in Coconut source)


    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas')  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        sqlConnectionStr: str  #423 (line in Coconut source)
        walEnabled: bool  #423 (line in Coconut source)
        fkEnabled: bool  #423 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas,) = _coconut.data_field_getters(4)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    def __new__(cls,  #423 (line in Coconut source)
        sqlConnectionStr: str,  #424 (line in Coconut source)
        walEnabled: bool=True,  #425 (line in Coconut source)
        fkEnabled: bool=True,  #426 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]=()):  #427 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas))  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #423 (line in Coconut source)
        _field_defaults = {"walEnabled": __new__.__defaults__[0], "fkEnabled": __new__.__defaults__[1], "extraPragmas": __new__.__defaults__[2]}  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas'))  #423 (line in Coconut source)

def mkSqliteConnectionInfo(path: str) -> SqliteConnectionInfo:  #438 (line in Coconut source)
    """
    mkSqliteConnectionInfo :: Text -> SqliteConnectionInfo
    """  #441 (line in Coconut source)
    return SqliteConnectionInfo(path)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSqliteConnectionInfo)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def wrapConnection(conn: _simple.Connection) -> SqlBackend:  #445 (line in Coconut source)
    """
    wrapConnection :: Connection -> LogFunc -> IO SqlBackend
    -- a connection of Database.SQLite.Simple's, which can also go on being used itself
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(SqlBackend)(  #450 (line in Coconut source)
        connExecute=lambda sql, values: _run(conn, sql, values).__fmap__(  #451 (line in Coconut source)
            lambda cursor: max(cursor.rowcount, 0)),  #452 (line in Coconut source)
        connQuery=lambda sql, values: _query(conn, sql, values),  #454 (line in Coconut source)
        connMigrateSql=lambda definition: IO(  #455 (line in Coconut source)
            lambda: _migration(conn.connectionHandle, definition)),  #456 (line in Coconut source)
        connBegin=lambda level: _begin(conn, level),  #458 (line in Coconut source)
        connCommit=_simple.execute_(conn, "COMMIT"),  #459 (line in Coconut source)
        connRollback=IO(lambda: conn.connectionHandle.rollback()).__fmap__(const(())),  #460 (line in Coconut source)
        connClose=_simple.close(conn),  #461 (line in Coconut source)
        connEscape=_escape,  #462 (line in Coconut source)
        connInsertedId=_inserted_id,  #463 (line in Coconut source)
        connNoLimit="LIMIT -1",  #464 (line in Coconut source)
        connRDBMS="sqlite",  #465 (line in Coconut source)
        connMaxParams=999,  #466 (line in Coconut source)
        connLogFunc=nothing)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapConnection)  #445 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _run(  #471 (line in Coconut source)
    conn: _simple.Connection,  #472 (line in Coconut source)
    sql: str,  #473 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #474 (line in Coconut source)
    ) -> IO[_sqlite3.Cursor]:  #475 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: conn.connectionHandle.execute(sql, list(map(_to_sqlite, values))))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #471 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def _query(  #479 (line in Coconut source)
    conn: _simple.Connection,  #480 (line in Coconut source)
    sql: str,  #481 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #482 (line in Coconut source)
    ) -> Acquire[T.Iterator[Row]]:  #483 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquire(  #484 (line in Coconut source)
        _run(conn, sql, values), lambda cursor: IO(lambda: cursor.close()).__fmap__(const(()))  #485 (line in Coconut source)
        ).__fmap__)(_coconut_builtin_partial(map, _row))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #479 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _begin(conn: _simple.Connection, level: Maybe[IsolationLevel]) -> IO[Unit]:  #489 (line in Coconut source)
    dirty = level == Just(ReadUncommitted())  #490 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_simple.execute_(conn, f"PRAGMA read_uncommitted = {int(dirty)}"), _simple.execute_(conn, "BEGIN"))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin)  #489 (line in Coconut source)


@do  #497 (line in Coconut source)
async def _open(info: SqliteConnectionInfo) -> IO[SqlBackend]:  #498 (line in Coconut source)
    conn = await _simple.open(info.sqlConnectionStr)  #499 (line in Coconut source)
    await mapM_(_coconut_partial(_simple.execute_, conn), [  #500 (line in Coconut source)
        f"PRAGMA foreign_keys = {'ON' if info.fkEnabled else 'OFF'}",  #501 (line in Coconut source)
        *(["PRAGMA journal_mode = WAL",] if info.walEnabled else []),  #502 (line in Coconut source)
        *info.extraPragmas])  #503 (line in Coconut source)
    return IO.__pure__(wrapConnection(conn))  #505 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #497 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def retryOnBusy(action: T.Any) -> T.Any:  #508 (line in Coconut source)
    """
    retryOnBusy :: (MonadUnliftIO m, MonadLoggerIO m) => m a -> m a
    -- does something again while another connection is using the database,
    --  waiting for longer each time, up to a second, and 20 times at most
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _retrying(run(action), 20, 1000))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnBusy)  #508 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _retrying(io: IO[T.Any], left: int, delay: int) -> IO[T.Any]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #518 (line in Coconut source)
        (lambda exc: Just(()) if left > 0 and _is_busy(exc) else nothing),  #519 (line in Coconut source)
        io,  #520 (line in Coconut source)
        lambda _: (seqM)(threadDelay(delay), _retrying(io, left - 1, min(2 * delay, 10**6))))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retrying)  #517 (line in Coconut source)


def _is_busy(exc: BaseException) -> bool:  #525 (line in Coconut source)
    return ((isinstance)(exc, _sqlite3.OperationalError) and "is locked" in str(exc))  #526 (line in Coconut source)


#: waitForDatabase :: (MonadUnliftIO m, MonadLoggerIO m) => ReaderT backend m ()
#: -- waits until the database can be used
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_busy)  #525 (line in Coconut source)


waitForDatabase: SqlPersistT[Unit] = retryOnBusy(rawExecute("SELECT 42", []))  #532 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #532 (line in Coconut source)


class ForeignKeyViolation(_coconut.typing.NamedTuple("ForeignKeyViolation", [("foreignKeyTable", 'str'), ("foreignKeyColumn", 'str'), ("foreignKeyRowId", 'int')])):  #535 (line in Coconut source)
    """
    data ForeignKeyViolation = ForeignKeyViolation { foreignKeyTable, foreignKeyColumn :: Text, foreignKeyRowId :: Int64 }
    -- a row that refers to one that isn't there
    """  #543 (line in Coconut source)


#: checkForeignKeys :: MonadResource m => ConduitM () ForeignKeyViolation m ()
#: -- the rows that refer to ones that aren't there, which there can be if fkEnabled was False
    __slots__ = ()  #535 (line in Coconut source)
    _coconut_is_data = True  #535 (line in Coconut source)
    __match_args__ = ('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId')  #535 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #535 (line in Coconut source)
    def __eq__(self, other):  #535 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #535 (line in Coconut source)
    def __hash__(self):  #535 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #535 (line in Coconut source)
    if not TYPE_CHECKING:  #535 (line in Coconut source)
        foreignKeyTable: str  #535 (line in Coconut source)
        foreignKeyColumn: str  #535 (line in Coconut source)
        foreignKeyRowId: int  #535 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #535 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #535 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #535 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #535 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #535 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreignKeyTable, foreignKeyColumn, foreignKeyRowId,) = _coconut.data_field_getters(3)  #535 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #535 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId'))  #535 (line in Coconut source)

@_coconut_tco  #548 (line in Coconut source)
def _coconut_lambda_0(row: T.Any):  #549 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ForeignKeyViolation(row[1][0], row[2][0], row[0][0]))  #549 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #548 (line in Coconut source)



checkForeignKeys: ConduitT[T.Any, ForeignKeyViolation, Unit] = conduitQuery((_coconut_lambda_0), lambda _: ('SELECT origin.rowid, origin."table", group_concat(foreignkeys."from") FROM pragma_foreign_key_check() AS origin ' + 'INNER JOIN pragma_foreign_key_list(origin."table") AS foreignkeys ' + 'ON origin.fkid = foreignkeys.id AND origin.parent = foreignkeys."table" GROUP BY origin."table", origin.rowid', []))  #557 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #548 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def withSqliteConn(path: str, use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #559 (line in Coconut source)
    """
    withSqliteConn :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> (SqlBackend -> m a) -> m a
    -- ":memory:" is a new database that's only in memory
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(mkSqliteConnectionInfo(path), use)  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConn)  #559 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #567 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def withSqliteConnInfo(  #567 (line in Coconut source)
    info: SqliteConnectionInfo,  #568 (line in Coconut source)
    use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_1]]  #569 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #570 (line in Coconut source)
    """
    withSqliteConnInfo :: SqliteConnectionInfo -> (SqlBackend -> m a) -> m a
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(withSqlConn)(_open(info), use)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConnInfo)  #567 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def createSqlitePool(path: str, size: int) -> IO[ConnectionPool]:  #577 (line in Coconut source)
    """
    createSqlitePool :: (MonadLoggerIO m, MonadUnliftIO m) => Text -> Int -> m (Pool SqlBackend)
    -- each connection to ":memory:" would have a database of its own, so use
    --  at most one for that
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(createSqlitePoolFromInfo)(mkSqliteConnectionInfo(path), size)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePool)  #577 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def createSqlitePoolFromInfo(  #586 (line in Coconut source)
    info: SqliteConnectionInfo,  #587 (line in Coconut source)
    size: int  #588 (line in Coconut source)
    ) -> IO[ConnectionPool]:  #589 (line in Coconut source)
    """
    createSqlitePoolFromInfo :: SqliteConnectionInfo -> Int -> m (Pool SqlBackend)
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(info), size)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePoolFromInfo)  #586 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #596 (line in Coconut source)

@_coconut_tco  #596 (line in Coconut source)
def withSqlitePool(path: str, size: int, use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #596 (line in Coconut source)
    """
    withSqlitePool :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(withSqlitePoolInfo)(mkSqliteConnectionInfo(path), size, use)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePool)  #596 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #603 (line in Coconut source)

@_coconut_tco  #603 (line in Coconut source)
def withSqlitePoolInfo(  #603 (line in Coconut source)
    info: SqliteConnectionInfo,  #604 (line in Coconut source)
    size: int,  #605 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_3]]  #606 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #607 (line in Coconut source)
    """
    withSqlitePoolInfo :: SqliteConnectionInfo -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(info), size, use)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePoolInfo)  #603 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #614 (line in Coconut source)
def runSqlite(path: str, action: SqlPersistT[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #614 (line in Coconut source)
    """
    runSqlite :: MonadUnliftIO m => Text -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    -- opens a database, and runs an action in a transaction
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConn)(path, _coconut_partial(runSqlConn, action))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlite)  #614 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #622 (line in Coconut source)

@_coconut_tco  #622 (line in Coconut source)
def runSqliteInfo(info: SqliteConnectionInfo, action: SqlPersistT[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #622 (line in Coconut source)
    """
    runSqliteInfo :: SqliteConnectionInfo -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(info, _coconut_partial(runSqlConn, action))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqliteInfo)  #622 (line in Coconut source)


__all__ = [  #629 (line in Coconut source)
    "retryOnBusy",  #630 (line in Coconut source)
    "waitForDatabase",  #631 (line in Coconut source)
    "ForeignKeyViolation",  #632 (line in Coconut source)
    "checkForeignKeys",  #633 (line in Coconut source)
    "showSqlType",  #634 (line in Coconut source)
    "SqliteConnectionInfo",  #635 (line in Coconut source)
    "mkSqliteConnectionInfo",  #636 (line in Coconut source)
    "wrapConnection",  #637 (line in Coconut source)
    "withSqliteConn",  #638 (line in Coconut source)
    "withSqliteConnInfo",  #639 (line in Coconut source)
    "createSqlitePool",  #640 (line in Coconut source)
    "createSqlitePoolFromInfo",  #641 (line in Coconut source)
    "withSqlitePool",  #642 (line in Coconut source)
    "withSqlitePoolInfo",  #643 (line in Coconut source)
    "runSqlite",  #644 (line in Coconut source)
    "runSqliteInfo",  #645 (line in Coconut source)
    "listToJSON",  #646 (line in Coconut source)
    "mapToJSON",  #647 (line in Coconut source)
    "derivePersistField",  #648 (line in Coconut source)
    "PersistValue",  #649 (line in Coconut source)
    "toPersistValue",  #650 (line in Coconut source)
    "fromPersistValueError",  #651 (line in Coconut source)
    "fromPersistValue",  #652 (line in Coconut source)
    "SqlType",  #653 (line in Coconut source)
    "sqlType",  #654 (line in Coconut source)
    "Key",  #655 (line in Coconut source)
    "toSqlKey",  #656 (line in Coconut source)
    "fromSqlKey",  #657 (line in Coconut source)
    "keyToValues",  #658 (line in Coconut source)
    "keyFromValues",  #659 (line in Coconut source)
    "Entity",  #660 (line in Coconut source)
    "EntityField",  #661 (line in Coconut source)
    "EntityFields",  #662 (line in Coconut source)
    "entityFields",  #663 (line in Coconut source)
    "persistIdField",  #664 (line in Coconut source)
    "CascadeAction",  #665 (line in Coconut source)
    "FieldDef",  #666 (line in Coconut source)
    "UniqueDef",  #667 (line in Coconut source)
    "EntityDef",  #668 (line in Coconut source)
    "entity",  #669 (line in Coconut source)
    "toDatabaseName",  #670 (line in Coconut source)
    "entityDef",  #671 (line in Coconut source)
    "getEntityKeyFields",  #672 (line in Coconut source)
    "keyAndEntityFields",  #673 (line in Coconut source)
    "persistFieldDef",  #674 (line in Coconut source)
    "toPersistFields",  #675 (line in Coconut source)
    "fromPersistValues",  #676 (line in Coconut source)
    "fromEntityValues",  #677 (line in Coconut source)
    "Unique",  #678 (line in Coconut source)
    "unique",  #679 (line in Coconut source)
    "persistUniqueKeys",  #680 (line in Coconut source)
    "persistUniqueToFieldNames",  #681 (line in Coconut source)
    "persistUniqueToValues",  #682 (line in Coconut source)
    "PersistFilter",  #683 (line in Coconut source)
    "Filter",  #684 (line in Coconut source)
    "PersistUpdate",  #685 (line in Coconut source)
    "Update",  #686 (line in Coconut source)
    "SelectOpt",  #687 (line in Coconut source)
    "limitOffsetOrder",  #688 (line in Coconut source)
    "PersistException",  #689 (line in Coconut source)
    "PersistError",  #690 (line in Coconut source)
    "PersistMarshalError",  #691 (line in Coconut source)
    "PersistInvalidField",  #692 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #693 (line in Coconut source)
    "OnlyUniqueException",  #694 (line in Coconut source)
    "UpdateException",  #695 (line in Coconut source)
    "KeyNotFound",  #696 (line in Coconut source)
    "UpsertError",  #697 (line in Coconut source)
    "get",  #698 (line in Coconut source)
    "getEntity",  #699 (line in Coconut source)
    "getJust",  #700 (line in Coconut source)
    "getJustEntity",  #701 (line in Coconut source)
    "getMany",  #702 (line in Coconut source)
    "getBy",  #703 (line in Coconut source)
    "existsBy",  #704 (line in Coconut source)
    "getByValue",  #705 (line in Coconut source)
    "selectList",  #706 (line in Coconut source)
    "selectFirst",  #707 (line in Coconut source)
    "selectSource",  #708 (line in Coconut source)
    "selectKeysList",  #709 (line in Coconut source)
    "selectKeys",  #710 (line in Coconut source)
    "count",  #711 (line in Coconut source)
    "exists",  #712 (line in Coconut source)
    "belongsTo",  #713 (line in Coconut source)
    "belongsToJust",  #714 (line in Coconut source)
    "insert",  #715 (line in Coconut source)
    "insert_",  #716 (line in Coconut source)
    "insertMany",  #717 (line in Coconut source)
    "insertMany_",  #718 (line in Coconut source)
    "insertEntityMany",  #719 (line in Coconut source)
    "insertKey",  #720 (line in Coconut source)
    "insertEntity",  #721 (line in Coconut source)
    "insertRecord",  #722 (line in Coconut source)
    "insertUnique",  #723 (line in Coconut source)
    "insertUniqueEntity",  #724 (line in Coconut source)
    "insertBy",  #725 (line in Coconut source)
    "replace",  #726 (line in Coconut source)
    "update",  #727 (line in Coconut source)
    "updateGet",  #728 (line in Coconut source)
    "updateWhere",  #729 (line in Coconut source)
    "updateWhereCount",  #730 (line in Coconut source)
    "delete",  #731 (line in Coconut source)
    "deleteBy",  #732 (line in Coconut source)
    "deleteWhere",  #733 (line in Coconut source)
    "deleteWhereCount",  #734 (line in Coconut source)
    "repsert",  #735 (line in Coconut source)
    "repsertMany",  #736 (line in Coconut source)
    "upsert",  #737 (line in Coconut source)
    "upsertBy",  #738 (line in Coconut source)
    "putMany",  #739 (line in Coconut source)
    "onlyUnique",  #740 (line in Coconut source)
    "checkUnique",  #741 (line in Coconut source)
    "checkUniqueUpdateable",  #742 (line in Coconut source)
    "replaceUnique",  #743 (line in Coconut source)
    "IsolationLevel",  #744 (line in Coconut source)
    "SqlBackend",  #745 (line in Coconut source)
    "setConnLogFunc",  #746 (line in Coconut source)
    "withBackend",  #747 (line in Coconut source)
    "rawExecute",  #748 (line in Coconut source)
    "rawExecuteCount",  #749 (line in Coconut source)
    "rawQueryRes",  #750 (line in Coconut source)
    "rawQuery",  #751 (line in Coconut source)
    "Single",  #752 (line in Coconut source)
    "rawSql",  #753 (line in Coconut source)
    "FilterTablePrefix",  #754 (line in Coconut source)
    "filterClause",  #755 (line in Coconut source)
    "filterClauseWithVals",  #756 (line in Coconut source)
    "showSqlFilter",  #757 (line in Coconut source)
    "orderClause",  #758 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #759 (line in Coconut source)
    "PersistUnsafeMigrationException",  #760 (line in Coconut source)
    "migrate",  #761 (line in Coconut source)
    "migrateModels",  #762 (line in Coconut source)
    "reportError",  #763 (line in Coconut source)
    "reportErrors",  #764 (line in Coconut source)
    "addMigration",  #765 (line in Coconut source)
    "addMigrations",  #766 (line in Coconut source)
    "runSqlCommand",  #767 (line in Coconut source)
    "parseMigration",  #768 (line in Coconut source)
    "getMigration",  #769 (line in Coconut source)
    "showMigration",  #770 (line in Coconut source)
    "printMigration",  #771 (line in Coconut source)
    "runMigration",  #772 (line in Coconut source)
    "runMigrationQuiet",  #773 (line in Coconut source)
    "runMigrationSilent",  #774 (line in Coconut source)
    "runMigrationUnsafe",  #775 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #776 (line in Coconut source)
    "runSqlConn",  #777 (line in Coconut source)
    "runSqlConnWithIsolation",  #778 (line in Coconut source)
    "runSqlPool",  #779 (line in Coconut source)
    "runSqlPoolWithIsolation",  #780 (line in Coconut source)
    "runSqlPoolNoTransaction",  #781 (line in Coconut source)
    "runSqlPersistMPool",  #782 (line in Coconut source)
    "runSqlPersistM",  #783 (line in Coconut source)
    "withSqlConn",  #784 (line in Coconut source)
    "createSqlPool",  #785 (line in Coconut source)
    "withSqlPool",  #786 (line in Coconut source)
    "transactionSave",  #787 (line in Coconut source)
    "transactionUndo", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #788 (line in Coconut source)
    "PersistText",  #803 (line in Coconut source)
    "PersistByteString",  #804 (line in Coconut source)
    "PersistInt64",  #805 (line in Coconut source)
    "PersistDouble",  #806 (line in Coconut source)
    "PersistRational",  #807 (line in Coconut source)
    "PersistBool",  #808 (line in Coconut source)
    "PersistDay",  #809 (line in Coconut source)
    "PersistTimeOfDay",  #810 (line in Coconut source)
    "PersistUTCTime",  #811 (line in Coconut source)
    "PersistNull",  #812 (line in Coconut source)
    "PersistList",  #813 (line in Coconut source)
    "PersistMap",  #814 (line in Coconut source)
    "SqlString",  #815 (line in Coconut source)
    "SqlInt32",  #816 (line in Coconut source)
    "SqlInt64",  #817 (line in Coconut source)
    "SqlReal",  #818 (line in Coconut source)
    "SqlNumeric",  #819 (line in Coconut source)
    "SqlBool",  #820 (line in Coconut source)
    "SqlDay",  #821 (line in Coconut source)
    "SqlTime",  #822 (line in Coconut source)
    "SqlDayTime",  #823 (line in Coconut source)
    "SqlBlob",  #824 (line in Coconut source)
    "SqlOther",  #825 (line in Coconut source)
    "Cascade",  #826 (line in Coconut source)
    "Restrict",  #827 (line in Coconut source)
    "SetNull",  #828 (line in Coconut source)
    "SetDefault",  #829 (line in Coconut source)
    "Eq",  #830 (line in Coconut source)
    "Ne",  #831 (line in Coconut source)
    "Gt",  #832 (line in Coconut source)
    "Lt",  #833 (line in Coconut source)
    "Ge",  #834 (line in Coconut source)
    "Le",  #835 (line in Coconut source)
    "In",  #836 (line in Coconut source)
    "NotIn",  #837 (line in Coconut source)
    "BackendSpecificFilter",  #838 (line in Coconut source)
    "FieldFilter",  #839 (line in Coconut source)
    "FilterAnd",  #840 (line in Coconut source)
    "FilterOr",  #841 (line in Coconut source)
    "Assign",  #842 (line in Coconut source)
    "Add",  #843 (line in Coconut source)
    "Subtract",  #844 (line in Coconut source)
    "Multiply",  #845 (line in Coconut source)
    "Divide",  #846 (line in Coconut source)
    "Asc",  #847 (line in Coconut source)
    "Desc",  #848 (line in Coconut source)
    "OffsetBy",  #849 (line in Coconut source)
    "LimitTo",  #850 (line in Coconut source)
    "Row",  #851 (line in Coconut source)
    "CautiousMigration",  #852 (line in Coconut source)
    "SqlPersistT",  #853 (line in Coconut source)
    "ReadUncommitted",  #854 (line in Coconut source)
    "ReadCommitted",  #855 (line in Coconut source)
    "RepeatableRead",  #856 (line in Coconut source)
    "Serializable",  #857 (line in Coconut source)
    "PrefixTableName",  #858 (line in Coconut source)
    "PrefixExcluded",  #859 (line in Coconut source)
    "Migration",  #860 (line in Coconut source)
    "ConnectionPool",  #861 (line in Coconut source)
    "fieldLens",  #862 (line in Coconut source)
    "insertUnique_"]  #863 (line in Coconut source)
