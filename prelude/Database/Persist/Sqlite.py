#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7bf9b46

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from prelude.Database.Persist.Sql import InsertSqlResult  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRSingle  # NOQA (re-exported)  #148 (line in Coconut source)
from prelude.Database.Persist.Sql import ISRInsertGet  # NOQA (re-exported)  #148 (line in Coconut source)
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
from prelude.Database.Persist import PersistText  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistByteString  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistInt64  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistDouble  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistRational  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistBool  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistDay  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistTimeOfDay  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistUTCTime  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistNull  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistList  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistMap  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistArray  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import PersistLiteral  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlString  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlInt32  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlInt64  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlReal  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlNumeric  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlBool  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlDay  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlTime  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlDayTime  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlBlob  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SqlOther  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Cascade  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Restrict  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SetNull  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import SetDefault  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Eq  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Ne  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Gt  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Lt  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Ge  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Le  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import In  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import NotIn  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import BackendSpecificFilter  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import FieldFilter  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import FilterAnd  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import FilterOr  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Assign  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Add  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Subtract  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Multiply  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Divide  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Asc  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import Desc  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import OffsetBy  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist import LimitTo  # NOQA (re-exported)  #198 (line in Coconut source)
from prelude.Database.Persist.Sql import Row  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import CautiousMigration  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import SqlPersistT  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadUncommitted  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import ReadCommitted  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import RepeatableRead  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import Serializable  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixTableName  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import PrefixExcluded  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import Migration  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  # NOQA (re-exported)  #250 (line in Coconut source)
from prelude.Database.Persist import fieldLens  # NOQA (re-exported)  #263 (line in Coconut source)
from prelude.Database.Persist import insertUnique_  # NOQA (re-exported)  #263 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _to_sqlite(x: PersistValue) -> T.Any:  #272 (line in Coconut source)
        """A value as sqlite3 takes them."""  #272 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut.isinstance(x, PersistBool):  #275 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(PersistBool)(x)[0]  #275 (line in Coconut source)
            return int(_coconut_case_x_0)  #275 (line in Coconut source)
        if _coconut.isinstance(x, PersistDay):  #276 (line in Coconut source)
            day = _coconut.fields_of(PersistDay)(x)[0]  #276 (line in Coconut source)
            return showGregorian(day)  #276 (line in Coconut source)
        if _coconut.isinstance(x, PersistTimeOfDay):  #277 (line in Coconut source)
            _coconut_case_time_0 = _coconut.fields_of(PersistTimeOfDay)(x)[0]  #277 (line in Coconut source)
            return show(_coconut_case_time_0)  #277 (line in Coconut source)
        if _coconut.isinstance(x, PersistUTCTime):  #278 (line in Coconut source)
            _coconut_case_time_1 = _coconut.fields_of(PersistUTCTime)(x)[0]  #278 (line in Coconut source)
            return _iso(_coconut_case_time_1)  #278 (line in Coconut source)
        if _coconut.isinstance(x, PersistRational):  #279 (line in Coconut source)
            r = _coconut.fields_of(PersistRational)(x)[0]  #279 (line in Coconut source)
            return show(r)  #279 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PersistNull, _coconut.typing.cast(PersistNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #280 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #280 (line in Coconut source)
            return None  #280 (line in Coconut source)
        if _coconut.bool():  #281 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #281 (line in Coconut source)
            return toPersistJSON(_coconut_case_x_1)  #281 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #282 (line in Coconut source)
        return _coconut_case_x_2[0]  #282 (line in Coconut source)


else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'PersistValue', "return": 'T.Any'})  #272 (line in Coconut source)
    def _to_sqlite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """A value as sqlite3 takes them."""  #272 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_0:  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PersistBool):  #275 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PersistBool, 'PersistBool', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)

                return int(x)  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PersistDay):  #276 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PersistDay, 'PersistDay', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_3[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                day = _coconut_match_set_name_day  #276 (line in Coconut source)

                return _coconut_tail_call_of(showGregorian)(day)  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            if _coconut_match_args_len == 1:  #277 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PersistTimeOfDay):  #277 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PersistTimeOfDay, 'PersistTimeOfDay', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_5[0]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                time = _coconut_match_set_name_time  #277 (line in Coconut source)

                return _coconut_tail_call_of(show)(time)  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PersistUTCTime):  #278 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PersistUTCTime, 'PersistUTCTime', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_7[0]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                time = _coconut_match_set_name_time  #278 (line in Coconut source)

                return _coconut_tail_call_of(_iso)(time)  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PersistRational):  #279 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #279 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[0]  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                r = _coconut_match_set_name_r  #279 (line in Coconut source)

                return _coconut_tail_call_of(show)(r)  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PersistNull):  #280 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)

                return None  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #281 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, (PersistList, PersistMap, PersistArray)):  #281 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                x = _coconut_match_set_name_x  #281 (line in Coconut source)

                return _coconut_tail_call_of(toPersistJSON)(x)  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #282 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                x = _coconut_match_set_name_x  #282 (line in Coconut source)

                return x[0]  #282 (line in Coconut source)



        if _coconut_match_check_0 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_sqlite', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




_from_sqlite = {  #285 (line in Coconut source)
    int: PersistInt64,  #286 (line in Coconut source)
    float: PersistDouble,  #287 (line in Coconut source)
    str: PersistText,  #288 (line in Coconut source)
    bytes: PersistByteString,  #289 (line in Coconut source)
    type(None): lambda _: PersistNull()}  #290 (line in Coconut source)


def _row(row: T.Tuple[T.Any, ...]) -> Row:  #294 (line in Coconut source)
    return [_from_sqlite[type(x)](x) for x in row]  #294 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #294 (line in Coconut source)


def _escape(name: str) -> str:  #300 (line in Coconut source)
    return '"' + name.replace('"', '""') + '"'  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #300 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    def showSqlType(tp: SqlType) -> str:  #303 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #303 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SqlString, _coconut.typing.cast(SqlString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #308 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #308 (line in Coconut source)
            return "VARCHAR"  #308 (line in Coconut source)
        if _coconut.bool():  #309 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #309 (line in Coconut source)
            return "INTEGER"  #309 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SqlReal, _coconut.typing.cast(SqlReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #310 (line in Coconut source)
            return "REAL"  #310 (line in Coconut source)
        if _coconut.isinstance(tp, SqlNumeric):  #311 (line in Coconut source)
            precision = _coconut.fields_of(SqlNumeric)(tp)[0]  #311 (line in Coconut source)
            scale = _coconut.fields_of(SqlNumeric)(tp)[1]  #311 (line in Coconut source)
            return f"NUMERIC({precision},{scale})"  #311 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SqlDay, _coconut.typing.cast(SqlDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #312 (line in Coconut source)
            return "DATE"  #312 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SqlTime, _coconut.typing.cast(SqlTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #313 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #313 (line in Coconut source)
            return "TIME"  #313 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SqlDayTime, _coconut.typing.cast(SqlDayTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #314 (line in Coconut source)
            return "TIMESTAMP"  #314 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SqlBlob, _coconut.typing.cast(SqlBlob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #315 (line in Coconut source)
            return "BLOB"  #315 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SqlBool, _coconut.typing.cast(SqlBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_7):  #316 (line in Coconut source)
            return "BOOLEAN"  #316 (line in Coconut source)
# (which would be numbers, if they look like them)
        if _coconut.isinstance(tp, SqlOther):  #318 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(SqlOther)(tp)[0]  #318 (line in Coconut source)
            if _coconut_case_name_0 in ("JSONB", "UUID"):  #318 (line in Coconut source)
                return "VARCHAR"  #318 (line in Coconut source)
        if _coconut.isinstance(tp, SqlOther):  #319 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #319 (line in Coconut source)
            return _coconut_case_name_1  #319 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #320 (line in Coconut source)
        return str(_coconut_case_tp_1)  #320 (line in Coconut source)


else:  #303 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'SqlType', "return": 'str'})  #303 (line in Coconut source)
    def showSqlType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #303 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #303 (line in Coconut source)
        if not _coconut_match_check_1:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, SqlString):  #308 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_1 = True  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)

                return "VARCHAR"  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #309 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, (SqlInt32, SqlInt64)):  #309 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_16  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #309 (line in Coconut source)

                return "INTEGER"  #309 (line in Coconut source)

        if not _coconut_match_check_1:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SqlReal):  #310 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)

                return "REAL"  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, SqlNumeric):  #311 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_precision = _coconut_match_temp_20[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_20[1]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_1 = True  #311 (line in Coconut source)
            if _coconut_match_check_1:  #311 (line in Coconut source)
                precision = _coconut_match_set_name_precision  #311 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #311 (line in Coconut source)

                return f"NUMERIC({precision},{scale})"  #311 (line in Coconut source)

        if not _coconut_match_check_1:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, SqlDay):  #312 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_1 = True  #312 (line in Coconut source)
            if _coconut_match_check_1:  #312 (line in Coconut source)

                return "DATE"  #312 (line in Coconut source)

        if not _coconut_match_check_1:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, SqlTime):  #313 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_match_check_1:  #313 (line in Coconut source)

                return "TIME"  #313 (line in Coconut source)

        if not _coconut_match_check_1:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, SqlDayTime):  #314 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_1 = True  #314 (line in Coconut source)
            if _coconut_match_check_1:  #314 (line in Coconut source)

                return "TIMESTAMP"  #314 (line in Coconut source)

        if not _coconut_match_check_1:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SqlBlob):  #315 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_1 = True  #315 (line in Coconut source)
            if _coconut_match_check_1:  #315 (line in Coconut source)

                return "BLOB"  #315 (line in Coconut source)

        if not _coconut_match_check_1:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, SqlBool):  #316 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_1 = True  #316 (line in Coconut source)
            if _coconut_match_check_1:  #316 (line in Coconut source)

                return "BOOLEAN"  #316 (line in Coconut source)


        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, SqlOther):  #318 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                name = _coconut_match_set_name_name  #318 (line in Coconut source)
                if name in ("JSONB", "UUID"):  #318 (line in Coconut source)

                    return "VARCHAR"  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_1 = False  #318 (line in Coconut source)

        if not _coconut_match_check_1:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, SqlOther):  #319 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_34[0]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_1 = True  #319 (line in Coconut source)
            if _coconut_match_check_1:  #319 (line in Coconut source)
                name = _coconut_match_set_name_name  #319 (line in Coconut source)

                return name  #319 (line in Coconut source)

        if not _coconut_match_check_1:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #320 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_35  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_1 = True  #320 (line in Coconut source)
            if _coconut_match_check_1:  #320 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #320 (line in Coconut source)

                return str(tp)  #320 (line in Coconut source)



        if _coconut_match_check_1 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlType', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)




if TYPE_CHECKING:  #323 (line in Coconut source)
    def _cascade_sql(event: str, action: Maybe[CascadeAction]) -> str:  #323 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #323 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #323 (line in Coconut source)
                pass  #323 (line in Coconut source)
            elif _coconut.isinstance(action, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #323 (line in Coconut source)
                _coconut.match_unhandled(action)  #323 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(action)[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Cascade, 0)[0] or Cascade) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Restrict, 0)[0] or Restrict) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetNull, 0)[0] or SetNull) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetDefault, 0)[0] or SetDefault):  #323 (line in Coconut source)
                    pass  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #323 (line in Coconut source)
            else:  #323 (line in Coconut source)
                _coconut.match_must_be_total(action)  #323 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #325 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_8):  #325 (line in Coconut source)
            return ""  #325 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Cascade, _coconut.typing.cast(Cascade, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #326 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #326 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(action)[0]  #326 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_9)  #326 (line in Coconut source)
            return f" ON {event} CASCADE"  #326 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Restrict, _coconut.typing.cast(Restrict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #327 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #327 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Just)(action)[0]  #327 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_10)  #327 (line in Coconut source)
            return f" ON {event} RESTRICT"  #327 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(SetNull, _coconut.typing.cast(SetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #328 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #328 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Just)(action)[0]  #328 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_11)  #328 (line in Coconut source)
            return f" ON {event} SET NULL"  #328 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(SetDefault, _coconut.typing.cast(SetDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #329 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Just)(action)[0]  #329 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_12)  #329 (line in Coconut source)
            return f" ON {event} SET DEFAULT"  #329 (line in Coconut source)


        raise _coconut.NotImplementedError  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    @_coconut_match_params('2 event, action', {"event": 'str', "action": 'Maybe[CascadeAction]', "return": 'str'})  #323 (line in Coconut source)
    def _cascade_sql(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not _coconut_match_check_2:  #325 (line in Coconut source)
            if _coconut_match_args_len == 2:  #325 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Nothing):  #325 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)

                return ""  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Just):  #326 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #326 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #326 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, Cascade):  #326 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #326 (line in Coconut source)
                                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                    _coconut_match_check_2 = True  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                event = _coconut_match_set_name_event  #326 (line in Coconut source)

                return f" ON {event} CASCADE"  #326 (line in Coconut source)

        if not _coconut_match_check_2:  #327 (line in Coconut source)
            if not TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just)) if _coconut_match_args_len == 2 else False  #327 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #327 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #327 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #327 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Just):  #327 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #327 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[0]  #327 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Restrict):  #327 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #327 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                        _coconut_match_check_2 = True  #327 (line in Coconut source)
                if _coconut_match_check_2:  #327 (line in Coconut source)
                    event = _coconut_match_set_name_event  #327 (line in Coconut source)

                    return f" ON {event} RESTRICT"  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #328 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Just):  #328 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #328 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[0]  #328 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, SetNull):  #328 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #328 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                        _coconut_match_check_2 = True  #328 (line in Coconut source)
                if _coconut_match_check_2:  #328 (line in Coconut source)
                    event = _coconut_match_set_name_event  #328 (line in Coconut source)

                    return f" ON {event} SET NULL"  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #329 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #329 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("event" not in _coconut_match_kwargs):  #329 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_args[0]  #329 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Just):  #329 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Just, 'Just', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #329 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51[0]  #329 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_52, SetDefault):  #329 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                                if _coconut_match_temp_53 is not None:  #329 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                        _coconut_match_check_2 = True  #329 (line in Coconut source)
                if _coconut_match_check_2:  #329 (line in Coconut source)
                    event = _coconut_match_set_name_event  #329 (line in Coconut source)

                    return f" ON {event} SET DEFAULT"  #329 (line in Coconut source)



        if _coconut_match_check_2 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cascade_sql', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




def _default_sql(field: FieldDef) -> str:  #332 (line in Coconut source)
    return (f" DEFAULT {field.fieldDefault.x}" if (isinstance)(field.fieldDefault, Just) else "")  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_sql)  #332 (line in Coconut source)


def _column_sql(field: FieldDef, temporary: bool) -> str:  #337 (line in Coconut source)
    reference = (  #338 (line in Coconut source)
        f" REFERENCES {_escape(entityDef(field.fieldReference.x).entityDB)}"  #339 (line in Coconut source)
        + _cascade_sql("DELETE", field.fieldOnDelete)  #340 (line in Coconut source)
        + _cascade_sql("UPDATE", field.fieldOnUpdate)  #341 (line in Coconut source)
        ) if (isinstance)(field.fieldReference, Just) and not temporary else ""  #342 (line in Coconut source)
    null = " NULL" if field.fieldNullable else " NOT NULL"  #343 (line in Coconut source)
    return f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)}{null}{_default_sql(field)}{reference}"  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_sql)  #337 (line in Coconut source)


def _unique_sql(found: UniqueDef) -> str:  #347 (line in Coconut source)
    columns = ",".join((_escape(name) for _, name in found.uniqueFields))  #348 (line in Coconut source)
    return f"CONSTRAINT {_escape(found.uniqueDBName)} UNIQUE ({columns})"  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_sql)  #347 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _create_table(definition: EntityDef, name: str, temporary: bool=False) -> str:  #352 (line in Coconut source)
    _coconut_where_columns_0 = [_column_sql(field, temporary) for field in definition.entityFields]  #357 (line in Coconut source)
    _coconut_where_keys_0 = ",".join((_escape(field.fieldDB) for field in definition.entityPrimary))  #358 (line in Coconut source)

    def _coconut_where__table_sql_0(parts: T.List[str]) -> str:  #360 (line in Coconut source)
        _coconut_where_rows_0 = ",".join(parts + list(map(_unique_sql, definition.entityUniques)))  #362 (line in Coconut source)


        return f"CREATE{' TEMP' if temporary else ''} TABLE {_escape(name)}({_coconut_where_rows_0})"  #361 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__table_sql_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #360 (line in Coconut source)


    _coconut_case_match_to_0 = definition.entityId  #353 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #354 (line in Coconut source)
    if TYPE_CHECKING:  #354 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #354 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #354 (line in Coconut source)
        field = _coconut_sentinel  #354 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #354 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #354 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_54[0]  #354 (line in Coconut source)
            _coconut_case_match_check_0 = True  #354 (line in Coconut source)
    if _coconut_case_match_check_0:  #354 (line in Coconut source)
        field = _coconut_match_set_name_field  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #354 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where__table_sql_0)([f"{_escape(field.fieldDB)} {showSqlType(field.fieldSqlType)} PRIMARY KEY{_default_sql(field)}", *_coconut_where_columns_0])  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #355 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #355 (line in Coconut source)
                _coconut_case_match_check_0 = True  #355 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #355 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where__table_sql_0)([*_coconut_where_columns_0, f"PRIMARY KEY ({_coconut_where_keys_0})"])  #355 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #353 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #353 (line in Coconut source)
                _coconut.match_already_handled()  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #353 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #353 (line in Coconut source)

    raise _coconut_MatchError('match definition.entityId:', _coconut_case_match_to_0)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_table)  #352 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _migration(conn: _sqlite3.Connection, definition: EntityDef) -> CautiousMigration:  #365 (line in Coconut source)
    """What makes a table be as its definition says, by comparing it with how it was made."""  #366 (line in Coconut source)
    table = definition.entityDB  #367 (line in Coconut source)
    new_sql = _create_table(definition, table)  #368 (line in Coconut source)
    _coconut_case_match_to_1 = conn.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()  #369 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #370 (line in Coconut source)
    if TYPE_CHECKING:  #370 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #370 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #370 (line in Coconut source)
        _coconut_case_match_check_1 = True  #370 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #370 (line in Coconut source)
        return [(False, new_sql),]  #370 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #371 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == new_sql):  #371 (line in Coconut source)
            _coconut_case_match_check_1 = True  #371 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #371 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==new_sql,) = []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #371 (line in Coconut source)
            return []  #371 (line in Coconut source)
    return _coconut_tail_call_of(_copy_table)(conn, definition, new_sql)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_migration)  #365 (line in Coconut source)


def _copy_table(  #375 (line in Coconut source)
    conn: _sqlite3.Connection,  #376 (line in Coconut source)
    definition: EntityDef,  #377 (line in Coconut source)
    new_sql: str  #378 (line in Coconut source)
    ) -> CautiousMigration:  #379 (line in Coconut source)
    """SQLite can't change most of a table, so this copies it, makes it again, and copies it back."""  #380 (line in Coconut source)
    table, backup = (  #381 (line in Coconut source)
        _escape(definition.entityDB), _escape(definition.entityDB + "_backup"))  #382 (line in Coconut source)
    old = [row[1] for row in conn.execute(f"PRAGMA table_info({table})")]  #384 (line in Coconut source)
    new = [field.fieldDB for field in keyAndEntityFields(definition)]  #385 (line in Coconut source)
    names = ",".join((_escape(name) for name in new if name in old))  #386 (line in Coconut source)
    all_names = ",".join(map(_escape, new))  #387 (line in Coconut source)
    lost = [  #388 (line in Coconut source)
        name  #389 (line in Coconut source)
        for name in old  #390 (line in Coconut source)
        if name not in new and name not in definition.entitySafeToRemove]  #391 (line in Coconut source)
    return [  #393 (line in Coconut source)
        (False, "PRAGMA defer_foreign_keys = ON"), (  #394 (line in Coconut source)
            False,  #396 (line in Coconut source)
            _create_table(  #397 (line in Coconut source)
                definition._replace(entityUniques=()),  #398 (line in Coconut source)
                definition.entityDB + "_backup",  #399 (line in Coconut source)
                True)),  #400 (line in Coconut source)
        (False, f"INSERT INTO {backup}({names}) SELECT {names} FROM {table}"),  #403 (line in Coconut source)
        (bool(lost) or _would_cascade(conn, definition.entityDB), f"DROP TABLE {table}"),  #404 (line in Coconut source)
        (False, new_sql),  #405 (line in Coconut source)
        (False, f"INSERT INTO {table}({all_names}) SELECT {all_names} FROM {backup}"),  #406 (line in Coconut source)
        (False, f"DROP TABLE {backup}")]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_table)  #375 (line in Coconut source)


def _would_cascade(conn: _sqlite3.Connection, table: str) -> bool:  #411 (line in Coconut source)
    """Whether dropping a table would change the rows of others that refer to it."""  #412 (line in Coconut source)
    return conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1 and any(  #413 (line in Coconut source)
        (reference[2] == table and reference[6] not in ("NO ACTION", "RESTRICT")  #414 (line in Coconut source)
        for (other,) in conn.execute(  #415 (line in Coconut source)
            "SELECT name FROM sqlite_master WHERE type='table'"  #416 (line in Coconut source)
        ).fetchall()  #417 (line in Coconut source)
        for reference in conn.execute(f"PRAGMA foreign_key_list({_escape(other)})")))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_would_cascade)  #411 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _insert_sql(definition: EntityDef, sql: str) -> InsertSqlResult:  #422 (line in Coconut source)
    names = ",".join((_escape(field.fieldDB) for field in getEntityKeyFields(definition)))  #423 (line in Coconut source)
    return _coconut_tail_call_of(ISRInsertGet)(  #424 (line in Coconut source)
        sql,  #425 (line in Coconut source)
        f"SELECT {names} FROM {_escape(definition.entityDB)} WHERE _ROWID_=last_insert_rowid()")  #426 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_sql)  #422 (line in Coconut source)


class SqliteConnectionInfo(_coconut.typing.NamedTuple("SqliteConnectionInfo", [("sqlConnectionStr", 'str'), ("walEnabled", 'bool'), ("fkEnabled", 'bool'), ("extraPragmas", 'T.Tuple[str, ...]')])):  #433 (line in Coconut source)
    """
    data SqliteConnectionInfo
      = SqliteConnectionInfo { _sqlConnectionStr :: Text, _walEnabled, _fkEnabled :: Bool, _extraPragmas :: [Text] }
    -- how to open a database: whether to use write-ahead logging, and to
    --  check foreign keys. A migration of a table that others refer to with
    --  onDelete is safe only if they're not checked
    """  #445 (line in Coconut source)


    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas')  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        sqlConnectionStr: str  #433 (line in Coconut source)
        walEnabled: bool  #433 (line in Coconut source)
        fkEnabled: bool  #433 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas,) = _coconut.data_field_getters(4)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)
    def __new__(cls,  #433 (line in Coconut source)
        sqlConnectionStr: str,  #434 (line in Coconut source)
        walEnabled: bool=True,  #435 (line in Coconut source)
        fkEnabled: bool=True,  #436 (line in Coconut source)
        extraPragmas: T.Tuple[str, ...]=()):  #437 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sqlConnectionStr, walEnabled, fkEnabled, extraPragmas))  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #433 (line in Coconut source)
        _field_defaults = {"walEnabled": __new__.__defaults__[0], "fkEnabled": __new__.__defaults__[1], "extraPragmas": __new__.__defaults__[2]}  #433 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sqlConnectionStr', 'walEnabled', 'fkEnabled', 'extraPragmas'))  #433 (line in Coconut source)

def mkSqliteConnectionInfo(path: str) -> SqliteConnectionInfo:  #448 (line in Coconut source)
    """
    mkSqliteConnectionInfo :: Text -> SqliteConnectionInfo
    """  #451 (line in Coconut source)
    return SqliteConnectionInfo(path)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSqliteConnectionInfo)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def wrapConnection(conn: _simple.Connection) -> SqlBackend:  #455 (line in Coconut source)
    """
    wrapConnection :: Connection -> LogFunc -> IO SqlBackend
    -- a connection of Database.SQLite.Simple's, which can also go on being used itself
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(SqlBackend)(  #460 (line in Coconut source)
        connExecute=lambda sql, values: _run(conn, sql, values).__fmap__(  #461 (line in Coconut source)
            lambda cursor: max(cursor.rowcount, 0)),  #462 (line in Coconut source)
        connQuery=lambda sql, values: _query(conn, sql, values),  #464 (line in Coconut source)
        connMigrateSql=lambda definition: IO(  #465 (line in Coconut source)
            lambda: _migration(conn.connectionHandle, definition)),  #466 (line in Coconut source)
        connBegin=lambda level: _begin(conn, level),  #468 (line in Coconut source)
        connCommit=_simple.execute_(conn, "COMMIT"),  #469 (line in Coconut source)
        connRollback=IO(lambda: conn.connectionHandle.rollback()).__fmap__(const(())),  #470 (line in Coconut source)
        connClose=_simple.close(conn),  #471 (line in Coconut source)
        connEscape=_escape,  #472 (line in Coconut source)
        connInsertSql=_insert_sql,  #473 (line in Coconut source)
        connOnConflict=_sqlite3.sqlite_version_info >= (3, 35),  #475 (line in Coconut source)
        connNoLimit="LIMIT -1",  #476 (line in Coconut source)
        connRDBMS="sqlite",  #477 (line in Coconut source)
        connMaxParams=999,  #478 (line in Coconut source)
        connLogFunc=nothing,  #479 (line in Coconut source)
        connUnderlying=conn)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapConnection)  #455 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _run(  #484 (line in Coconut source)
    conn: _simple.Connection,  #485 (line in Coconut source)
    sql: str,  #486 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #487 (line in Coconut source)
    ) -> IO[_sqlite3.Cursor]:  #488 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: conn.connectionHandle.execute(sql, list(map(_to_sqlite, values))))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #484 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def _query(  #492 (line in Coconut source)
    conn: _simple.Connection,  #493 (line in Coconut source)
    sql: str,  #494 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #495 (line in Coconut source)
    ) -> Acquire[T.Iterator[Row]]:  #496 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquire(  #497 (line in Coconut source)
        _run(conn, sql, values), lambda cursor: IO(lambda: cursor.close()).__fmap__(const(()))  #498 (line in Coconut source)
        ).__fmap__)(_coconut_builtin_partial(map, _row))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #492 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _begin(conn: _simple.Connection, level: Maybe[IsolationLevel]) -> IO[Unit]:  #502 (line in Coconut source)
    dirty = level == Just(ReadUncommitted())  #503 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_simple.execute_(conn, f"PRAGMA read_uncommitted = {int(dirty)}"), _simple.execute_(conn, "BEGIN"))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin)  #502 (line in Coconut source)


@do  #510 (line in Coconut source)
async def _open(info: SqliteConnectionInfo) -> IO[SqlBackend]:  #511 (line in Coconut source)
    conn = await _simple.open(info.sqlConnectionStr)  #512 (line in Coconut source)
    await mapM_(_coconut_partial(_simple.execute_, conn), [  #513 (line in Coconut source)
        f"PRAGMA foreign_keys = {'ON' if info.fkEnabled else 'OFF'}",  #514 (line in Coconut source)
        *(["PRAGMA journal_mode = WAL",] if info.walEnabled else []),  #515 (line in Coconut source)
        *info.extraPragmas])  #516 (line in Coconut source)
    return IO.__pure__(wrapConnection(conn))  #518 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #510 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def retryOnBusy(action: T.Any) -> T.Any:  #521 (line in Coconut source)
    """
    retryOnBusy :: (MonadUnliftIO m, MonadLoggerIO m) => m a -> m a
    -- does something again while another connection is using the database,
    --  waiting for longer each time, up to a second, and 20 times at most
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _retrying(run(action), 20, 1000))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnBusy)  #521 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def _retrying(io: IO[T.Any], left: int, delay: int) -> IO[T.Any]:  #530 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #531 (line in Coconut source)
        (lambda exc: Just(()) if left > 0 and _is_busy(exc) else nothing),  #532 (line in Coconut source)
        io,  #533 (line in Coconut source)
        lambda _: (seqM)(threadDelay(delay), _retrying(io, left - 1, min(2 * delay, 10**6))))  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retrying)  #530 (line in Coconut source)


def _is_busy(exc: BaseException) -> bool:  #538 (line in Coconut source)
    return ((isinstance)(exc, _sqlite3.OperationalError) and "is locked" in str(exc))  #539 (line in Coconut source)


#: waitForDatabase :: (MonadUnliftIO m, MonadLoggerIO m) => ReaderT backend m ()
#: -- waits until the database can be used
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_busy)  #538 (line in Coconut source)


waitForDatabase: SqlPersistT[Unit] = retryOnBusy(rawExecute("SELECT 42", []))  #545 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #545 (line in Coconut source)


class ForeignKeyViolation(_coconut.typing.NamedTuple("ForeignKeyViolation", [("foreignKeyTable", 'str'), ("foreignKeyColumn", 'str'), ("foreignKeyRowId", 'int')])):  #548 (line in Coconut source)
    """
    data ForeignKeyViolation = ForeignKeyViolation { foreignKeyTable, foreignKeyColumn :: Text, foreignKeyRowId :: Int64 }
    -- a row that refers to one that isn't there
    """  #556 (line in Coconut source)


#: checkForeignKeys :: MonadResource m => ConduitM () ForeignKeyViolation m ()
#: -- the rows that refer to ones that aren't there, which there can be if fkEnabled was False
    __slots__ = ()  #548 (line in Coconut source)
    _coconut_is_data = True  #548 (line in Coconut source)
    __match_args__ = ('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId')  #548 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #548 (line in Coconut source)
    def __eq__(self, other):  #548 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #548 (line in Coconut source)
    def __hash__(self):  #548 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #548 (line in Coconut source)
    if not TYPE_CHECKING:  #548 (line in Coconut source)
        foreignKeyTable: str  #548 (line in Coconut source)
        foreignKeyColumn: str  #548 (line in Coconut source)
        foreignKeyRowId: int  #548 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #548 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #548 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #548 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #548 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #548 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreignKeyTable, foreignKeyColumn, foreignKeyRowId,) = _coconut.data_field_getters(3)  #548 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #548 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreignKeyTable', 'foreignKeyColumn', 'foreignKeyRowId'))  #548 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def _coconut_lambda_0(row: T.Any):  #562 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ForeignKeyViolation(row[1][0], row[2][0], row[0][0]))  #562 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #561 (line in Coconut source)




checkForeignKeys: ConduitT[T.Any, ForeignKeyViolation, Unit] = conduitQuery(  #561 (line in Coconut source)
    (_coconut_lambda_0),  #562 (line in Coconut source)
    lambda _: (  #563 (line in Coconut source)
        'SELECT origin.rowid, origin."table", group_concat(foreignkeys."from") FROM pragma_foreign_key_check() AS origin '  #564 (line in Coconut source)
        + 'INNER JOIN pragma_foreign_key_list(origin."table") AS foreignkeys '  #565 (line in Coconut source)
        + 'ON origin.fkid = foreignkeys.id AND origin.parent = foreignkeys."table" GROUP BY origin."table", origin.rowid', []))  #566 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #561 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #576 (line in Coconut source)
def withSqliteConn(path: str, use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #572 (line in Coconut source)
    """
    withSqliteConn :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> (SqlBackend -> m a) -> m a
    -- ":memory:" is a new database that's only in memory
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(mkSqliteConnectionInfo(path), use)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConn)  #572 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #586 (line in Coconut source)
def withSqliteConnInfo(  #580 (line in Coconut source)
    info: SqliteConnectionInfo,  #581 (line in Coconut source)
    use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_1]]  #582 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #583 (line in Coconut source)
    """
    withSqliteConnInfo :: SqliteConnectionInfo -> (SqlBackend -> m a) -> m a
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(withSqlConn)(_open(info), use)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqliteConnInfo)  #580 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def createSqlitePool(path: str, size: int) -> IO[ConnectionPool]:  #590 (line in Coconut source)
    """
    createSqlitePool :: (MonadLoggerIO m, MonadUnliftIO m) => Text -> Int -> m (Pool SqlBackend)
    -- each connection to ":memory:" would have a database of its own, so use
    --  at most one for that
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(createSqlitePoolFromInfo)(mkSqliteConnectionInfo(path), size)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePool)  #590 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def createSqlitePoolFromInfo(  #599 (line in Coconut source)
    info: SqliteConnectionInfo,  #600 (line in Coconut source)
    size: int  #601 (line in Coconut source)
    ) -> IO[ConnectionPool]:  #602 (line in Coconut source)
    """
    createSqlitePoolFromInfo :: SqliteConnectionInfo -> Int -> m (Pool SqlBackend)
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(createSqlPool)(_open(info), size)  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlitePoolFromInfo)  #599 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #609 (line in Coconut source)

@_coconut_tco  #612 (line in Coconut source)
def withSqlitePool(path: str, size: int, use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #609 (line in Coconut source)
    """
    withSqlitePool :: (MonadUnliftIO m, MonadLoggerIO m) => Text -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(withSqlitePoolInfo)(mkSqliteConnectionInfo(path), size, use)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePool)  #609 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #616 (line in Coconut source)

@_coconut_tco  #623 (line in Coconut source)
def withSqlitePoolInfo(  #616 (line in Coconut source)
    info: SqliteConnectionInfo,  #617 (line in Coconut source)
    size: int,  #618 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_3]]  #619 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #620 (line in Coconut source)
    """
    withSqlitePoolInfo :: SqliteConnectionInfo -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(withSqlPool)(_open(info), size, use)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlitePoolInfo)  #616 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #627 (line in Coconut source)

@_coconut_tco  #631 (line in Coconut source)
def runSqlite(path: str, action: SqlPersistT[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #627 (line in Coconut source)
    """
    runSqlite :: MonadUnliftIO m => Text -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    -- opens a database, and runs an action in a transaction
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConn)(path, _coconut_partial(runSqlConn, action))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlite)  #627 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #635 (line in Coconut source)

@_coconut_tco  #638 (line in Coconut source)
def runSqliteInfo(info: SqliteConnectionInfo, action: SqlPersistT[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #635 (line in Coconut source)
    """
    runSqliteInfo :: SqliteConnectionInfo -> ReaderT SqlBackend (NoLoggingT (ResourceT m)) a -> m a
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(withSqliteConnInfo)(info, _coconut_partial(runSqlConn, action))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqliteInfo)  #635 (line in Coconut source)


__all__ = [  #642 (line in Coconut source)
    "retryOnBusy",  #643 (line in Coconut source)
    "waitForDatabase",  #644 (line in Coconut source)
    "ForeignKeyViolation",  #645 (line in Coconut source)
    "checkForeignKeys",  #646 (line in Coconut source)
    "showSqlType",  #647 (line in Coconut source)
    "SqliteConnectionInfo",  #648 (line in Coconut source)
    "mkSqliteConnectionInfo",  #649 (line in Coconut source)
    "wrapConnection",  #650 (line in Coconut source)
    "withSqliteConn",  #651 (line in Coconut source)
    "withSqliteConnInfo",  #652 (line in Coconut source)
    "createSqlitePool",  #653 (line in Coconut source)
    "createSqlitePoolFromInfo",  #654 (line in Coconut source)
    "withSqlitePool",  #655 (line in Coconut source)
    "withSqlitePoolInfo",  #656 (line in Coconut source)
    "runSqlite",  #657 (line in Coconut source)
    "runSqliteInfo",  #658 (line in Coconut source)
    "listToJSON",  #659 (line in Coconut source)
    "mapToJSON",  #660 (line in Coconut source)
    "derivePersistField",  #661 (line in Coconut source)
    "PersistValue",  #662 (line in Coconut source)
    "toPersistValue",  #663 (line in Coconut source)
    "fromPersistValueError",  #664 (line in Coconut source)
    "fromPersistValue",  #665 (line in Coconut source)
    "SqlType",  #666 (line in Coconut source)
    "sqlType",  #667 (line in Coconut source)
    "Key",  #668 (line in Coconut source)
    "toSqlKey",  #669 (line in Coconut source)
    "fromSqlKey",  #670 (line in Coconut source)
    "keyToValues",  #671 (line in Coconut source)
    "keyFromValues",  #672 (line in Coconut source)
    "Entity",  #673 (line in Coconut source)
    "EntityField",  #674 (line in Coconut source)
    "EntityFields",  #675 (line in Coconut source)
    "entityFields",  #676 (line in Coconut source)
    "persistIdField",  #677 (line in Coconut source)
    "CascadeAction",  #678 (line in Coconut source)
    "FieldDef",  #679 (line in Coconut source)
    "UniqueDef",  #680 (line in Coconut source)
    "EntityDef",  #681 (line in Coconut source)
    "entity",  #682 (line in Coconut source)
    "toDatabaseName",  #683 (line in Coconut source)
    "entityDef",  #684 (line in Coconut source)
    "getEntityKeyFields",  #685 (line in Coconut source)
    "keyAndEntityFields",  #686 (line in Coconut source)
    "persistFieldDef",  #687 (line in Coconut source)
    "toPersistFields",  #688 (line in Coconut source)
    "fromPersistValues",  #689 (line in Coconut source)
    "fromEntityValues",  #690 (line in Coconut source)
    "Unique",  #691 (line in Coconut source)
    "unique",  #692 (line in Coconut source)
    "persistUniqueKeys",  #693 (line in Coconut source)
    "persistUniqueToFieldNames",  #694 (line in Coconut source)
    "persistUniqueToValues",  #695 (line in Coconut source)
    "PersistFilter",  #696 (line in Coconut source)
    "Filter",  #697 (line in Coconut source)
    "PersistUpdate",  #698 (line in Coconut source)
    "Update",  #699 (line in Coconut source)
    "SelectOpt",  #700 (line in Coconut source)
    "limitOffsetOrder",  #701 (line in Coconut source)
    "PersistException",  #702 (line in Coconut source)
    "PersistError",  #703 (line in Coconut source)
    "PersistMarshalError",  #704 (line in Coconut source)
    "PersistInvalidField",  #705 (line in Coconut source)
    "PersistForeignConstraintUnmet",  #706 (line in Coconut source)
    "OnlyUniqueException",  #707 (line in Coconut source)
    "UpdateException",  #708 (line in Coconut source)
    "KeyNotFound",  #709 (line in Coconut source)
    "UpsertError",  #710 (line in Coconut source)
    "get",  #711 (line in Coconut source)
    "getEntity",  #712 (line in Coconut source)
    "getJust",  #713 (line in Coconut source)
    "getJustEntity",  #714 (line in Coconut source)
    "getMany",  #715 (line in Coconut source)
    "getBy",  #716 (line in Coconut source)
    "existsBy",  #717 (line in Coconut source)
    "getByValue",  #718 (line in Coconut source)
    "selectList",  #719 (line in Coconut source)
    "selectFirst",  #720 (line in Coconut source)
    "selectSource",  #721 (line in Coconut source)
    "selectKeysList",  #722 (line in Coconut source)
    "selectKeys",  #723 (line in Coconut source)
    "count",  #724 (line in Coconut source)
    "exists",  #725 (line in Coconut source)
    "belongsTo",  #726 (line in Coconut source)
    "belongsToJust",  #727 (line in Coconut source)
    "insert",  #728 (line in Coconut source)
    "insert_",  #729 (line in Coconut source)
    "insertMany",  #730 (line in Coconut source)
    "insertMany_",  #731 (line in Coconut source)
    "insertEntityMany",  #732 (line in Coconut source)
    "insertKey",  #733 (line in Coconut source)
    "insertEntity",  #734 (line in Coconut source)
    "insertRecord",  #735 (line in Coconut source)
    "insertUnique",  #736 (line in Coconut source)
    "insertUniqueEntity",  #737 (line in Coconut source)
    "insertBy",  #738 (line in Coconut source)
    "replace",  #739 (line in Coconut source)
    "update",  #740 (line in Coconut source)
    "updateGet",  #741 (line in Coconut source)
    "updateWhere",  #742 (line in Coconut source)
    "updateWhereCount",  #743 (line in Coconut source)
    "delete",  #744 (line in Coconut source)
    "deleteBy",  #745 (line in Coconut source)
    "deleteWhere",  #746 (line in Coconut source)
    "deleteWhereCount",  #747 (line in Coconut source)
    "repsert",  #748 (line in Coconut source)
    "repsertMany",  #749 (line in Coconut source)
    "upsert",  #750 (line in Coconut source)
    "upsertBy",  #751 (line in Coconut source)
    "putMany",  #752 (line in Coconut source)
    "onlyUnique",  #753 (line in Coconut source)
    "checkUnique",  #754 (line in Coconut source)
    "checkUniqueUpdateable",  #755 (line in Coconut source)
    "replaceUnique",  #756 (line in Coconut source)
    "IsolationLevel",  #757 (line in Coconut source)
    "SqlBackend",  #758 (line in Coconut source)
    "setConnLogFunc",  #759 (line in Coconut source)
    "withBackend",  #760 (line in Coconut source)
    "rawExecute",  #761 (line in Coconut source)
    "rawExecuteCount",  #762 (line in Coconut source)
    "rawQueryRes",  #763 (line in Coconut source)
    "rawQuery",  #764 (line in Coconut source)
    "Single",  #765 (line in Coconut source)
    "rawSql",  #766 (line in Coconut source)
    "FilterTablePrefix",  #767 (line in Coconut source)
    "filterClause",  #768 (line in Coconut source)
    "filterClauseWithVals",  #769 (line in Coconut source)
    "showSqlFilter",  #770 (line in Coconut source)
    "orderClause",  #771 (line in Coconut source)
    "decorateSQLWithLimitOffset",  #772 (line in Coconut source)
    "PersistUnsafeMigrationException",  #773 (line in Coconut source)
    "migrate",  #774 (line in Coconut source)
    "migrateModels",  #775 (line in Coconut source)
    "reportError",  #776 (line in Coconut source)
    "reportErrors",  #777 (line in Coconut source)
    "addMigration",  #778 (line in Coconut source)
    "addMigrations",  #779 (line in Coconut source)
    "runSqlCommand",  #780 (line in Coconut source)
    "parseMigration",  #781 (line in Coconut source)
    "getMigration",  #782 (line in Coconut source)
    "showMigration",  #783 (line in Coconut source)
    "printMigration",  #784 (line in Coconut source)
    "runMigration",  #785 (line in Coconut source)
    "runMigrationQuiet",  #786 (line in Coconut source)
    "runMigrationSilent",  #787 (line in Coconut source)
    "runMigrationUnsafe",  #788 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #789 (line in Coconut source)
    "runSqlConn",  #790 (line in Coconut source)
    "runSqlConnWithIsolation",  #791 (line in Coconut source)
    "runSqlPool",  #792 (line in Coconut source)
    "runSqlPoolWithIsolation",  #793 (line in Coconut source)
    "runSqlPoolNoTransaction",  #794 (line in Coconut source)
    "runSqlPersistMPool",  #795 (line in Coconut source)
    "runSqlPersistM",  #796 (line in Coconut source)
    "withSqlConn",  #797 (line in Coconut source)
    "createSqlPool",  #798 (line in Coconut source)
    "withSqlPool",  #799 (line in Coconut source)
    "transactionSave",  #800 (line in Coconut source)
    "transactionUndo", "_coconut_op_U3d_U3d_U2e", "_coconut_op_U21_U3d_U2e", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U3d_U2e", "_coconut_op_U3e_U2e", "_coconut_op_U3e_U3d_U2e", "_coconut_op_U3c_U2d_U2e", "_coconut_op_U2f_U3c_U2d_U2e", "_coconut_op_U7c_U7c_U2e", "_coconut_op_U3d_U2e", "_coconut_op_U2b_U3d_U2e", "_coconut_op_U2d_U3d_U2e", "_coconut_op_U2a_U3d_U2e", "_coconut_op_U2f_U3d_U2e",  #801 (line in Coconut source)
    "PersistText",  #816 (line in Coconut source)
    "PersistByteString",  #817 (line in Coconut source)
    "PersistInt64",  #818 (line in Coconut source)
    "PersistDouble",  #819 (line in Coconut source)
    "PersistRational",  #820 (line in Coconut source)
    "PersistBool",  #821 (line in Coconut source)
    "PersistDay",  #822 (line in Coconut source)
    "PersistTimeOfDay",  #823 (line in Coconut source)
    "PersistUTCTime",  #824 (line in Coconut source)
    "PersistNull",  #825 (line in Coconut source)
    "PersistList",  #826 (line in Coconut source)
    "PersistMap",  #827 (line in Coconut source)
    "PersistArray",  #828 (line in Coconut source)
    "PersistLiteral",  #829 (line in Coconut source)
    "SqlString",  #830 (line in Coconut source)
    "SqlInt32",  #831 (line in Coconut source)
    "SqlInt64",  #832 (line in Coconut source)
    "SqlReal",  #833 (line in Coconut source)
    "SqlNumeric",  #834 (line in Coconut source)
    "SqlBool",  #835 (line in Coconut source)
    "SqlDay",  #836 (line in Coconut source)
    "SqlTime",  #837 (line in Coconut source)
    "SqlDayTime",  #838 (line in Coconut source)
    "SqlBlob",  #839 (line in Coconut source)
    "SqlOther",  #840 (line in Coconut source)
    "Cascade",  #841 (line in Coconut source)
    "Restrict",  #842 (line in Coconut source)
    "SetNull",  #843 (line in Coconut source)
    "SetDefault",  #844 (line in Coconut source)
    "Eq",  #845 (line in Coconut source)
    "Ne",  #846 (line in Coconut source)
    "Gt",  #847 (line in Coconut source)
    "Lt",  #848 (line in Coconut source)
    "Ge",  #849 (line in Coconut source)
    "Le",  #850 (line in Coconut source)
    "In",  #851 (line in Coconut source)
    "NotIn",  #852 (line in Coconut source)
    "BackendSpecificFilter",  #853 (line in Coconut source)
    "FieldFilter",  #854 (line in Coconut source)
    "FilterAnd",  #855 (line in Coconut source)
    "FilterOr",  #856 (line in Coconut source)
    "Assign",  #857 (line in Coconut source)
    "Add",  #858 (line in Coconut source)
    "Subtract",  #859 (line in Coconut source)
    "Multiply",  #860 (line in Coconut source)
    "Divide",  #861 (line in Coconut source)
    "Asc",  #862 (line in Coconut source)
    "Desc",  #863 (line in Coconut source)
    "OffsetBy",  #864 (line in Coconut source)
    "LimitTo",  #865 (line in Coconut source)
    "Row",  #866 (line in Coconut source)
    "CautiousMigration",  #867 (line in Coconut source)
    "SqlPersistT",  #868 (line in Coconut source)
    "ReadUncommitted",  #869 (line in Coconut source)
    "ReadCommitted",  #870 (line in Coconut source)
    "RepeatableRead",  #871 (line in Coconut source)
    "Serializable",  #872 (line in Coconut source)
    "PrefixTableName",  #873 (line in Coconut source)
    "PrefixExcluded",  #874 (line in Coconut source)
    "Migration",  #875 (line in Coconut source)
    "ConnectionPool",  #876 (line in Coconut source)
    "fieldLens",  #877 (line in Coconut source)
    "insertUnique_"]  #878 (line in Coconut source)
