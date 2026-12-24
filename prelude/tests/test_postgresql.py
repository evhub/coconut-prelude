#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c273dea

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_postgresql.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Database.PostgreSQL.Simple: postgresql-simple's own, and more, on a
PostgreSQL server that's started for them (without one, only the tests that
don't need any are run).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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



import hashlib  #7 (line in Coconut source)
import time  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
from decimal import Decimal  #10 (line in Coconut source)
from fractions import Fraction  #11 (line in Coconut source)

import pytest  #13 (line in Coconut source)

from prelude import IO  #15 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Left  #15 (line in Coconut source)
from prelude import Maybe  #15 (line in Coconut source)
from prelude import Ord  #15 (line in Coconut source)
from prelude import Right  #15 (line in Coconut source)
from prelude import Unit  #15 (line in Coconut source)
from prelude import deriving  #15 (line in Coconut source)
from prelude import do  #15 (line in Coconut source)
from prelude import fmap  #15 (line in Coconut source)
from prelude import liftA2  #15 (line in Coconut source)
from prelude import mapM_  #15 (line in Coconut source)
from prelude import nothing  #15 (line in Coconut source)
from prelude import pure  #15 (line in Coconut source)
from prelude import read  #15 (line in Coconut source)
from prelude import seqM  #15 (line in Coconut source)
from prelude import show  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #34 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #34 (line in Coconut source)
from prelude.base.io import unIO  #35 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #36 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #37 (line in Coconut source)
from prelude.Control.Exception import throwIO  #40 (line in Coconut source)
from prelude.Control.Exception import try_  #40 (line in Coconut source)
from prelude.Control.Monad import replicateM  #41 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #41 (line in Coconut source)
from prelude.Control.Monad import void  #41 (line in Coconut source)
from prelude.Control.Monad import when  #41 (line in Coconut source)
from prelude.Data.Aeson import String  #42 (line in Coconut source)
from prelude.Data.Aeson import Value  #42 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #42 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #43 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #43 (line in Coconut source)
from prelude.Data.Int import Int16  #44 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #45 (line in Coconut source)
from prelude.Data.IORef import newIORef  #45 (line in Coconut source)
from prelude.Data.IORef import readIORef  #45 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #46 (line in Coconut source)
from prelude.Data.Scientific import scientific  #46 (line in Coconut source)
from prelude.Data.Time import Day  #47 (line in Coconut source)
from prelude.Data.Time import LocalTime  #47 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #47 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #47 (line in Coconut source)
from prelude.Data.Time import UTCTime  #47 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #47 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #47 (line in Coconut source)
from prelude.Data.Time import picosecondsToDiffTime  #47 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #57 (line in Coconut source)
from prelude.Data.Tuple.Only import Only  #58 (line in Coconut source)
from prelude.Data.UUID import UUID  #59 (line in Coconut source)
from prelude.Data.Vector import Vector  #60 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import FatalError  #61 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Newtypes import Aeson  #62 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import CopyOutDone  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import CopyOutRow  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import copy  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import copy_  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import foldCopyData  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import getCopyData  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import putCopyData  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import putCopyEnd  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Copy import putCopyError  #63 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import closeCursor  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import declareCursor  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import foldForward  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import CheckViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import ConstraintViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import ExclusionViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import ForeignKeyViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import NotNullViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import UniqueViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import catchViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import constraintViolation  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ConversionFailed  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Incompatible  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ResultError  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import UnexpectedNull  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import fromField  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import name  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import returnError  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import tableColumn  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import typename  #89 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import field  #100 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import fieldWith  #100 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import numFieldsRemaining  #100 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.HStore import HStoreList  #105 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.HStore import HStoreMap  #105 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.HStore import hstore  #105 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.HStore import parseHStoreList  #105 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import breakOnSingleQuestionMark  #108 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loCreat  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loExport  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loImport  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loOpen  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loRead  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loUnlink  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import loWrite  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import ReadMode  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.LargeObjects import WriteMode  #109 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Notification import Notification  #112 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Notification import getBackendPID  #112 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Notification import getNotification  #112 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Notification import getNotificationNonBlocking  #112 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import Exclusive  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import Inclusive  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import NegInfinity  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import PGRange  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import PosInfinity  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import contains  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import empty  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Range import isEmpty  #115 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.SqlQQ import sql  #118 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import Finite  #119 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import NegInfinity as Never  #119 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import Unbounded  #119 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.ToField import toField  #124 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import IsolationLevel  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import ReadOnly  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import Serializable  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import TransactionMode  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import isFailedTransactionError  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import isNoActiveTransactionError  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withSavepoint  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withTransactionMode  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withTransactionSerializable  #125 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Binary  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Default  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Identifier  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import In  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Null  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Oid  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import PGArray  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import QualifiedIdentifier  #134 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Values  #134 (line in Coconut source)
from prelude.System.Timeout import timeout  #137 (line in Coconut source)
from prelude.tests.helpers import raised  #138 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #139 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #139 (line in Coconut source)
from prelude.tests.postgres_server import needs_postgres  #139 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple as PG  #140 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple.Vector as Vectors  #141 (line in Coconut source)


@pytest.fixture(scope="module")  #144 (line in Coconut source)
def server() -> _coconut.typing.Iterable[T.Any]:  #145 (line in Coconut source)
    if not can_run:  #146 (line in Coconut source)
        pytest.skip("there's no PostgreSQL server")  #147 (line in Coconut source)
    with PostgresServer() as running:  #148 (line in Coconut source)
        yield running  #149 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #144 (line in Coconut source)


@pytest.fixture  #152 (line in Coconut source)
def conn(server: T.Any) -> _coconut.typing.Iterable[T.Any]:  #153 (line in Coconut source)
    opened = unIO(PG.connectPostgreSQL(server.connstr))  #154 (line in Coconut source)
    yield opened  #155 (line in Coconut source)
    unIO(PG.close(opened))  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(conn)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def rows(conn: PG.Connection, tp: T.Any, text: str, *params: T.Any) -> T.List[T.Any]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(PG.query(tp, conn, text, params))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #159 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def column(conn: PG.Connection, tp: T.Any, text: str, *params: T.Any) -> T.List[T.Any]:  #163 (line in Coconut source)
    """The same for a single column, which can be an array (while a row that's a list is of any length)."""  #164 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(PG.queryWith(field(tp), conn, text, params))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def ran(  #168 (line in Coconut source)
    conn: PG.Connection,  #169 (line in Coconut source)
    text: str,  #170 (line in Coconut source)
    *params: T.Any  #171 (line in Coconut source)
    ) -> int:  #172 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(PG.execute(conn, text, params))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ran)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def failure(io: IO[T.Any]) -> T.Any:  #175 (line in Coconut source)
    return _coconut_tail_call_of(raised)(lambda: unIO(io))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #175 (line in Coconut source)


def state(io: IO[T.Any]) -> str:  #178 (line in Coconut source)
    """The code of the SqlError that something raises."""  #179 (line in Coconut source)
    err = failure(io)  #180 (line in Coconut source)
    assert (isinstance)(err, PG.SqlError)  #181 (line in Coconut source)
    return err.sqlState  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #178 (line in Coconut source)


class Broken(Exception):  #185 (line in Coconut source)
    pass  #186 (line in Coconut source)


# postgresql-simple's own tests:


@needs_postgres  #192 (line in Coconut source)
def test_bytea(conn: PG.Connection) -> None:  #193 (line in Coconut source)
    ascending = bytes(range(256))  #194 (line in Coconut source)
    doubled = bytes(flatten(((x, x) for x in ascending)))  #195 (line in Coconut source)
    texts = [b"", b"hello", ascending, ascending[::-1], doubled, doubled[::-1]]  #196 (line in Coconut source)
    assert [rows(conn, str, "SELECT md5(?::bytea)", Binary(text)) for text in texts] == [  #197 (line in Coconut source)
        [hashlib.md5(text).hexdigest(),] for text in texts]  #198 (line in Coconut source)
    assert [rows(conn, Binary, "SELECT ?::bytea", Binary(text)) for text in texts] == [  #200 (line in Coconut source)
        [Binary(text),] for text in texts]  #201 (line in Coconut source)
# (bytes are the same, which in Haskell are text)
    assert rows(conn, bytes, "SELECT ?::bytea", ascending) == [ascending,]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytea)  #192 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    Many = _coconut.TypeAliasType("Many", '(_coconut.typing.Tuple[int, str, Binary])')  # type: _coconut.typing.TypeAlias  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    Many = _coconut_type_alias('Many', '(_coconut.typing.Tuple[int, str, Binary])', _coconut.globals())  #207 (line in Coconut source)



@needs_postgres  #210 (line in Coconut source)
def test_execute_many(conn: PG.Connection) -> None:  #211 (line in Coconut source)
    ran(conn, "CREATE TEMPORARY TABLE tmp_executeMany (i INT, t TEXT, b BYTEA)")  #212 (line in Coconut source)
    given = [  #213 (line in Coconut source)
        (1, "hello", Binary(b"bye")),  #214 (line in Coconut source)
        (2, "world", Binary(b"\0\r\t\n")),  #215 (line in Coconut source)
        (3, "?", Binary(b""))]  #216 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        unIO(PG.executeMany(conn, "INSERT INTO tmp_executeMany VALUES (?, ?, ?)", given))  #219 (line in Coconut source)
        == 3)  #220 (line in Coconut source)
    assert unIO(PG.query_(Many, conn, "SELECT * FROM tmp_executeMany")) == given  #222 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        unIO(PG.executeMany(conn, "INSERT INTO tmp_executeMany VALUES (?, ?, ?)", []))  #224 (line in Coconut source)
        == 0)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_execute_many)  #210 (line in Coconut source)


@needs_postgres  #229 (line in Coconut source)
def test_many_parameters(conn: PG.Connection) -> None:  #230 (line in Coconut source)
    marks = ", ".join(["?",] * 5000)  #231 (line in Coconut source)
    assert column(conn, int, f"SELECT cardinality(ARRAY[{marks}])", *range(5000)) == [  #232 (line in Coconut source)
        5000,]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_parameters)  #229 (line in Coconut source)


def test_fold(conn: PG.Connection) -> None:  #237 (line in Coconut source)
    @do  #238 (line in Coconut source)
    async def everything() -> IO[Unit]:  #239 (line in Coconut source)
        total = await PG.fold_(  #240 (line in Coconut source)
            int, conn, "SELECT generate_series(1,10000)", [], lambda xs, x: pure([xs, x]))  #241 (line in Coconut source)
        assert total[1] == 10000, _coconut_assert_msg('total[1] == 10000', 'total[1]', total[1])  #243 (line in Coconut source)
        seen = await newIORef([])  #244 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (  #245 (line in Coconut source)
            _coconut.typing.Tuple[int, int])  #246 (line in Coconut source)
        await PG.forEach(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_0],  #245 (line in Coconut source)
            conn,  #247 (line in Coconut source)
            "SELECT * FROM generate_series(1,?) a, generate_series(1,?) b",  #248 (line in Coconut source)
            (100, 50),  #249 (line in Coconut source)
            lambda pair: modifyIORef(seen, lambda xs: [*xs, pair]))  #250 (line in Coconut source)
        pairs = await readIORef(seen)  #252 (line in Coconut source)
        assert sorted(pairs) == [(a, b) for a in range(1, 101) for b in range(1, 51)]  #253 (line in Coconut source)
        few = await newIORef([])  #254 (line in Coconut source)
        failed = await try_(PG.forEach_(int, conn, "SELECT generate_series(1,10)", lambda x: (  #255 (line in Coconut source)
            _breaking(conn) if x == 5 else modifyIORef(few, lambda xs: [*xs, x])))  #256 (line in Coconut source)
            , Broken)  #257 (line in Coconut source)
        assert (isinstance)(failed, Left)  #258 (line in Coconut source)
        assert await readIORef(few) == [1, 2, 3, 4]  #259 (line in Coconut source)
# within a transaction, and in one another
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_lambda_0 = (lambda n: (when(n != 12345, throwIO(Broken()))))  #263 (line in Coconut source)
        else:  #261 (line in Coconut source)
            @_coconut_tco  #261 (line in Coconut source)
            def _coconut_lambda_0(n):  #263 (line in Coconut source)
                return _coconut_tail_call_of(when)(n != 12345, throwIO(Broken()))  #263 (line in Coconut source)

        await PG.withTransaction(conn, replicateM_(2,  #261 (line in Coconut source)
            (fmap)(((lambda n: (when(n != 12345, throwIO(Broken())))) if TYPE_CHECKING else _coconut_lambda_0)  #263 (line in Coconut source)
            , PG.fold_(  #261 (line in Coconut source)
            int, conn, "VALUES (1), (2), (3), (4), (5)", 0, lambda n, x: pure(n * 10 + x)))))  #262 (line in Coconut source)
        nested: T.Any = await newIORef([])  #264 (line in Coconut source)
        await PG.forEach_(int, conn, "SELECT generate_series(1,101)", lambda a: (  #265 (line in Coconut source)
            PG.forEach_(  #266 (line in Coconut source)
                int,  #267 (line in Coconut source)
                conn,  #268 (line in Coconut source)
                "SELECT generate_series(1,55)",  #269 (line in Coconut source)
                lambda b: modifyIORef(nested, lambda xs: (xs, (a, b))))))  #270 (line in Coconut source)
        assert (await readIORef(nested))[1] == (101, 55)  #273 (line in Coconut source)
        return (fmap)(  #274 (line in Coconut source)
            lambda xs: ident((), side_effect=lambda _: _equal(xs, [])),  #275 (line in Coconut source)
            PG.fold_(int, conn, "SELECT 1 WHERE FALSE", [], lambda xs, x: pure([*xs, x])))  #274 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #238 (line in Coconut source)


    unIO(everything())  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold)  #237 (line in Coconut source)


def _equal(x: T.Any, y: T.Any) -> None:  #281 (line in Coconut source)
    assert x == y, _coconut_assert_msg('x == y', 'x', x, 'y', y)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equal)  #281 (line in Coconut source)


@do  #285 (line in Coconut source)
async def _breaking(conn: PG.Connection) -> IO[Unit]:  #286 (line in Coconut source)
    assert state(PG.execute_(conn, "asdf")) == "42601"  #287 (line in Coconut source)
    err = failure(PG.query_(int, conn, "SELECT 1"))  #288 (line in Coconut source)
    assert isFailedTransactionError(err)  #289 (line in Coconut source)
    return throwIO(Broken())  #290 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_breaking)  #285 (line in Coconut source)


@needs_postgres  #293 (line in Coconut source)
def test_notify(server: T.Any, conn: PG.Connection) -> None:  #294 (line in Coconut source)
    @do  #295 (line in Coconut source)
    async def everything(other: PG.Connection) -> IO[Unit]:  #296 (line in Coconut source)
        await PG.execute_(conn, "LISTEN foo")  #297 (line in Coconut source)
        await PG.execute_(conn, "LISTEN bar")  #298 (line in Coconut source)
        results = await newEmptyMVar  #299 (line in Coconut source)
        await forkIO((_coconut_op_U3e_U3e_U3e_U3d)(replicateM(2, getNotification(conn)), _coconut_partial(putMVar, results)))  #300 (line in Coconut source)
        await threadDelay(100000)  #301 (line in Coconut source)
# (the connection can be used while a thread waits)
        assert await PG.query_(int, conn, "SELECT 1") == [1,]  #303 (line in Coconut source)
        await PG.execute_(other, "NOTIFY foo")  #304 (line in Coconut source)
        await PG.execute_(other, "NOTIFY bar, 'x'")  #305 (line in Coconut source)
        noted = await takeMVar(results)  #306 (line in Coconut source)
        process = await getBackendPID(other)  #307 (line in Coconut source)
        assert noted == [  #308 (line in Coconut source)
            Notification(process, "foo", ""), Notification(process, "bar", "x")]  #309 (line in Coconut source)
        assert await getNotificationNonBlocking(conn) == nothing  #311 (line in Coconut source)
        return pure(())  #312 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"PG": lambda: PG, "IO": lambda: IO, "Unit": lambda: Unit})  #295 (line in Coconut source)


    unIO(PG.withPostgreSQL(server.connstr, everything))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_notify)  #293 (line in Coconut source)


@needs_postgres  #317 (line in Coconut source)
def test_serializable(server: T.Any, conn: PG.Connection) -> None:  #318 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def counter(conn: PG.Connection) -> IO[int]:  #319 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), PG.query_(int, conn, "SELECT n FROM testSerializableCounter"))  #320 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counter, None, lambda: {"PG": lambda: PG, "IO": lambda: IO, "int": lambda: int})  #319 (line in Coconut source)


    @_coconut_tco  #322 (line in Coconut source)
    def put_counter(conn: PG.Connection, n: int) -> IO[Unit]:  #322 (line in Coconut source)
        return _coconut_tail_call_of((void))(PG.execute(conn, "UPDATE testSerializableCounter SET n=?", (n,)))  #323 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(put_counter, None, lambda: {"PG": lambda: PG, "int": lambda: int, "IO": lambda: IO, "Unit": lambda: Unit})  #322 (line in Coconut source)


    @do  #325 (line in Coconut source)
    async def everything(other: PG.Connection) -> IO[Unit]:  #326 (line in Coconut source)
        assert (  #327 (line in Coconut source)
            await PG.execute_(conn, "CREATE TABLE testSerializableCounter (n INT)") == 0)  #328 (line in Coconut source)
        assert (  #330 (line in Coconut source)
            await PG.execute_(conn, "INSERT INTO testSerializableCounter VALUES (0)")  #331 (line in Coconut source)
            == 1)  #332 (line in Coconut source)
        attempts = await newIORef(0)  #334 (line in Coconut source)
        ready = await newEmptyMVar  #335 (line in Coconut source)
        bothered = await newEmptyMVar  #336 (line in Coconut source)
        finished = await newEmptyMVar  #337 (line in Coconut source)

        @do  #339 (line in Coconut source)
        async def attempt() -> IO[Unit]:  #340 (line in Coconut source)
            await modifyIORef(attempts, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #341 (line in Coconut source)
            n = await counter(other)  #342 (line in Coconut source)
            await tryPutMVar(ready, ())  #343 (line in Coconut source)
            await readMVar(bothered)  #344 (line in Coconut source)
            return put_counter(other, n + 1)  #345 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #339 (line in Coconut source)


        await forkIO(  #347 (line in Coconut source)
            (seqM)(withTransactionSerializable(other, attempt()), putMVar(finished, ())))  #348 (line in Coconut source)
        await takeMVar(ready)  #350 (line in Coconut source)
        await withTransactionSerializable(  #351 (line in Coconut source)
            conn, (_coconut_op_U3e_U3e_U3e_U3d)(counter(conn), (lambda n: put_counter(conn, n + 1))))  #352 (line in Coconut source)
        await putMVar(bothered, ())  #354 (line in Coconut source)
        await takeMVar(finished)  #355 (line in Coconut source)
        assert await readIORef(attempts) == 2 and await counter(conn) == 2  #356 (line in Coconut source)
# other exceptions aren't a reason to try again
        assert (  #358 (line in Coconut source)
            (isinstance)(  #360 (line in Coconut source)
            await try_(withTransactionSerializable(conn, throwIO(Broken())), Broken),  #359 (line in Coconut source)
            Left))  #360 (line in Coconut source)
# and there's no transaction any more
        assert await PG.execute_(conn, "UPDATE testSerializableCounter SET n=12345") == 1  #363 (line in Coconut source)
        assert await PG.execute_(conn, "ROLLBACK") == 0  #364 (line in Coconut source)
        assert await counter(conn) == 12345  #365 (line in Coconut source)
        return pure(())  #366 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"PG": lambda: PG, "IO": lambda: IO, "Unit": lambda: Unit})  #325 (line in Coconut source)


    unIO(PG.withPostgreSQL(server.connstr, everything))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_serializable)  #317 (line in Coconut source)


_MOMENTS = [  #371 (line in Coconut source)
    "1883-11-18 11:59:59-05:50:36",  #372 (line in Coconut source)
    "1883-11-18 12:09:23-05:50:36",  #373 (line in Coconut source)
    "1883-11-18 12:00:00-06",  #374 (line in Coconut source)
    "1887-12-31 23:59:59+09:18:59",  #375 (line in Coconut source)
    "1888-01-01 00:18:58+09:18:59",  #376 (line in Coconut source)
    "1888-01-01 00:00:00+09",  #377 (line in Coconut source)
    "1919-12-31 23:59:59+05:41:16",  #378 (line in Coconut source)
    "1919-12-31 23:48:44+05:30",  #379 (line in Coconut source)
    "1985-12-31 23:59:59+05:30",  #380 (line in Coconut source)
    "1986-01-01 00:15:00+05:45",  #381 (line in Coconut source)
    "1935-03-29 23:59:59-03:30:52",  #382 (line in Coconut source)
    "1935-03-30 00:00:52-03:30"]  #383 (line in Coconut source)


@needs_postgres  #387 (line in Coconut source)
@pytest.mark.parametrize("zone, limit", [  #388 (line in Coconut source)
    ("UTC", "1860-01-01 00:00:00+00"),  #389 (line in Coconut source)
    ("America/Chicago", "1883-11-18 12:00:00-06"),  #390 (line in Coconut source)
    ("Asia/Tokyo", "1888-01-01 00:00:00+09"),  #391 (line in Coconut source)
    ("Asia/Kathmandu", "1919-12-31 23:48:44+05:30"),  #392 (line in Coconut source)
    ("America/St_Johns", "1935-03-30 00:00:52-03:30")])  #393 (line in Coconut source)
def test_time(conn: PG.Connection, zone: str, limit: str) -> None:  #395 (line in Coconut source)
    ran(  #396 (line in Coconut source)
        conn, "CREATE TEMPORARY TABLE testtime (x serial, y timestamptz, PRIMARY KEY(x))")  #397 (line in Coconut source)
    unIO(  #399 (line in Coconut source)
        PG.executeMany(  #400 (line in Coconut source)
            conn, "INSERT INTO testtime (y) VALUES (?)", [*map(Only, _MOMENTS),]))  #401 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def populate(unit: str, most: float) -> int:  #404 (line in Coconut source)
        return _coconut_tail_call_of(ran)(  #404 (line in Coconut source)
            conn,  #405 (line in Coconut source)
            """
            INSERT INTO testtime (y)
            SELECT '1860-01-01 00:00:00+00'::timestamptz + ?::interval * ROUND(RANDOM() * ?)
            FROM generate_series(1, 30)
        """,  #410 (line in Coconut source)
            unit,  #411 (line in Coconut source)
            most)  #412 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(populate, None, lambda: {"str": lambda: str, "float": lambda: float, "int": lambda: int})  #404 (line in Coconut source)


    units = [  #414 (line in Coconut source)
        "1 microsecond",  #415 (line in Coconut source)
        "10 microseconds",  #416 (line in Coconut source)
        "100 microseconds",  #417 (line in Coconut source)
        "1 millisecond",  #418 (line in Coconut source)
        "10 milliseconds",  #419 (line in Coconut source)
        "100 milliseconds", "1 second"]  #420 (line in Coconut source)
    assert (  #422 (line in Coconut source)
        [*map(populate, units, [6.3113904 * 10.0**n for n in range(15, 8, -1)]),] == [30,  #423 (line in Coconut source)
        ] * 7)  #424 (line in Coconut source)
    ran(conn, "SET timezone TO ?", Identifier(zone))  #426 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def wrong(pairs: T.List[T.Any]) -> T.List[str]:  #427 (line in Coconut source)
        return _coconut_tail_call_of(rows)(  #427 (line in Coconut source)
            conn,  #428 (line in Coconut source)
            str,  #429 (line in Coconut source)
            "SELECT given.y::text FROM ? AS given (y, x) JOIN testtime USING (x) WHERE given.y <> testtime.y",  #430 (line in Coconut source)
            Values(["timestamptz", "int4"], pairs))  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrong, None, lambda: {"T": lambda: T, "str": lambda: str})  #427 (line in Coconut source)


    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[UTCTime, int])  #433 (line in Coconut source)
    moments = rows(conn, _coconut.Annotated['(_coconut.tuple[UTCTime, int])', _coconut_type_expr_1], "SELECT y, x FROM testtime")  #433 (line in Coconut source)
    assert len(moments) == 12 + 7 * 30 and wrong(moments) == []  #434 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #435 (line in Coconut source)
        _coconut.typing.Tuple[ZonedTime, int])  #436 (line in Coconut source)
    zoned = rows(  #435 (line in Coconut source)
        conn, _coconut.Annotated['(_coconut.tuple[ZonedTime, int])', _coconut_type_expr_2], "SELECT y, x FROM testtime WHERE y > ?", limit)  #436 (line in Coconut source)
    assert zoned and wrong(zoned) == []  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time)  #387 (line in Coconut source)


_SECOND = 10**12  #441 (line in Coconut source)
_DAY = 24 * 60 * 60 * _SECOND  #442 (line in Coconut source)


@needs_postgres  #445 (line in Coconut source)
@pytest.mark.parametrize("style", ["postgres", "iso_8601"])  #446 (line in Coconut source)
def test_interval(conn: PG.Connection, style: str) -> None:  #447 (line in Coconut source)
    ran(conn, f"SET intervalstyle TO '{style}'")  #448 (line in Coconut source)
    all_parts = 18 * 3600 * _SECOND + 56 * 60 * _SECOND + 23563 * 10**9  #449 (line in Coconut source)
    cases = [  #450 (line in Coconut source)
        (0, 0, "PT0"), (12, 0, "P1Y"), (2, 0, "P2M"), (0, 21 * _DAY, "P3W"), (0, 4 * _DAY, "P4D"),  #451 (line in Coconut source)
        (0, 5 * 3600 * _SECOND, "PT5H"), (0, 360 * _SECOND, "PT6M"), (0, 7 * _SECOND, "PT7S"),  #452 (line in Coconut source)
        (0, 8 * 10**9, "PT0.008S"), (28, 26 * _DAY, "P2Y4M3W5D"), (0, all_parts, "PT18H56M23.563S"),  #453 (line in Coconut source)
        (28, 26 * _DAY + all_parts, "P2Y4M3W5DT18H56M23.563S"),  #454 (line in Coconut source)
        (-3, -8 * 10**9, "P-3MT-0.008S"), (1, -_DAY - 90 * _SECOND, "P1M-1DT-1M-30S")]  #455 (line in Coconut source)
    given = [CalendarDiffTime(months, NominalDiffTime(picoseconds)) for months, picoseconds, _ in cases]  #457 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and (  #458 (line in Coconut source)
        _coconut.typing.Tuple[CalendarDiffTime, bool])  #459 (line in Coconut source)
    assert (list)(flatten(  #458 (line in Coconut source)
        (rows(conn, _coconut.Annotated['(_coconut.tuple[CalendarDiffTime, bool])', _coconut_type_expr_3], "SELECT ?::interval, ?::interval = ?::interval", x, x, text)  #459 (line in Coconut source)
        for x, (_, _, text) in zip(given, cases)))) == [  #460 (line in Coconut source)
        (x, True) for x in given]  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interval)  #445 (line in Coconut source)


@needs_postgres  #464 (line in Coconut source)
def test_arrays(conn: PG.Connection) -> None:  #465 (line in Coconut source)
    assert column(conn, Vector[int], "SELECT '{1,2,3,4}'::_int4") == [(1, 2, 3, 4),]  #466 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #467 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', _coconut_type_expr_4], "SELECT '{{1,2},{3,4}}'::_int4") == [  #467 (line in Coconut source)
        [[1, 2], [3, 4]],]  #468 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #470 (line in Coconut source)
    assert (  #470 (line in Coconut source)
        (isinstance)(  #472 (line in Coconut source)
        failure(PG.queryWith_(field(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_5]), conn, "SELECT '{1,2,3,4}'::_int4")),  #471 (line in Coconut source)
        ResultError))  #472 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #474 (line in Coconut source)
    assert (  #474 (line in Coconut source)
        (isinstance)(  #476 (line in Coconut source)
        failure(PG.queryWith_(field(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_6]), conn, "SELECT '{{1,2},{3,4}}'::_int4")),  #475 (line in Coconut source)
        ResultError))  #476 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #478 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_7], """SELECT '{sometext, "NULL"}'::_text""") == [  #478 (line in Coconut source)
        ["sometext", "NULL"],]  #479 (line in Coconut source)
    assert column(conn, T.Sequence[Maybe[str]], "SELECT '{sometext, NULL}'::_text") == [  #481 (line in Coconut source)
        [Just("sometext"), nothing],]  #482 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #484 (line in Coconut source)
    assert (  #484 (line in Coconut source)
        (isinstance)(  #488 (line in Coconut source)
        failure(  #485 (line in Coconut source)
            PG.queryWith_(field(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_8]), conn, "SELECT '{sometext, NULL}'::_text")),  #486 (line in Coconut source)
        UnexpectedNull))  #488 (line in Coconut source)
    awkward = ['a"b', "c\\d", "e,f", "{g}", " h ", "", "null", "é", "'"]  #490 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #491 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_9], "SELECT ?::text[]", awkward) == [awkward,]  #491 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #492 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_10], "SELECT ?::text[]", []) == [[],]  #492 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #493 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', _coconut_type_expr_11], "SELECT ?", [[1, -2], [3, 4]]) == [  #493 (line in Coconut source)
        [[1, -2], [3, 4]],]  #494 (line in Coconut source)
# boxes have ; between them
    assert column(conn, T.Any, "SELECT '{(3,4),(1,2);(1,1),(0,0)}'::box[]") == [  #497 (line in Coconut source)
        ["(3,4),(1,2)", "(1,1),(0,0)"],]  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrays)  #464 (line in Coconut source)


@needs_postgres  #502 (line in Coconut source)
def test_hstore(conn: PG.Connection) -> None:  #503 (line in Coconut source)
    ran(conn, "CREATE EXTENSION IF NOT EXISTS hstore")  #504 (line in Coconut source)
    maps = [frozendict(pairs) for pairs in (  #505 (line in Coconut source)
        {}, {"foo": "bar", "bar": "baz", "baz": "hello"},  #506 (line in Coconut source)
        {'fo"o': "bar", "b\\ar": "baz", "baz": "\"value\\with\"escapes"})]  #507 (line in Coconut source)
    assert [rows(conn, HStoreMap, "SELECT ?::hstore", HStoreMap(m)) for m in maps] == [  #509 (line in Coconut source)
        [HStoreMap(m),] for m in maps]  #510 (line in Coconut source)
    assert rows(conn, HStoreList, "SELECT ?::hstore", (_coconut_op_U3c_U3e)(hstore("a", "1"), hstore("b", "2"))) == [  #512 (line in Coconut source)
        HStoreList([("a", "1"), ("b", "2")]),]  #513 (line in Coconut source)
    assert (  #515 (line in Coconut source)
        (isinstance)(  #517 (line in Coconut source)
        failure(PG.query_(HStoreMap, conn, "SELECT 'a=>1'::text")),  #516 (line in Coconut source)
        Incompatible))  #517 (line in Coconut source)
    assert (  #519 (line in Coconut source)
        (isinstance)(  #521 (line in Coconut source)
        failure(PG.query_(HStoreMap, conn, "SELECT 'a=>NULL'::hstore")),  #520 (line in Coconut source)
        ConversionFailed))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hstore)  #502 (line in Coconut source)


def test_hstore_syntax() -> None:  #525 (line in Coconut source)
    assert parseHStoreList(b'"a"=>"1", "b\\"c" => "\\\\"') == Right(  #526 (line in Coconut source)
        HStoreList([("a", "1"), ('b"c', "\\")]))  #527 (line in Coconut source)
    assert parseHStoreList(b"") == Right(HStoreList([]))  #529 (line in Coconut source)
    assert (  #530 (line in Coconut source)
        (isinstance)(parseHStoreList(b'"a"=>NULL'), Left) and  #531 (line in Coconut source)
        (isinstance)(parseHStoreList(b'"a"=>"1",'), Left))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hstore_syntax)  #525 (line in Coconut source)


@needs_postgres  #536 (line in Coconut source)
def test_citext(conn: PG.Connection) -> None:  #537 (line in Coconut source)
    ran(conn, "CREATE EXTENSION IF NOT EXISTS citext")  #538 (line in Coconut source)
    texts = [*map(mk, ["", "UPPERCASE", "lowercase"]),]  #539 (line in Coconut source)
    assert [rows(conn, CI[str], "SELECT ?::citext", text) for text in texts] == [  #540 (line in Coconut source)
        [text,] for text in texts]  #541 (line in Coconut source)
    assert (isinstance)(failure(PG.query_(CI, conn, "SELECT 'a'::text")), Incompatible)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_citext)  #536 (line in Coconut source)


_JSON = [{},  #546 (line in Coconut source)
    {"foo": "bar", "bar": "baz", "baz": "hello"},  #548 (line in Coconut source)
    {'fo"o': "bar", "b\\ar": "baz", "baz": "\"value\\with\"escapes"},  #549 (line in Coconut source)
    [1, 2, 3, 4, 5], "foo", 42]  #550 (line in Coconut source)


@deriving(Ord)  #554 (line in Coconut source)
class Meaning(_coconut.typing.NamedTuple("Meaning", [("n", 'int'), ("of", 'str')])):  #555 (line in Coconut source)
    __slots__ = ()  #555 (line in Coconut source)
    _coconut_is_data = True  #555 (line in Coconut source)
    __match_args__ = ('n', 'of')  #555 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #555 (line in Coconut source)
    def __eq__(self, other):  #555 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #555 (line in Coconut source)
    def __hash__(self):  #555 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #555 (line in Coconut source)
    if not TYPE_CHECKING:  #555 (line in Coconut source)
        n: int  #555 (line in Coconut source)
        of: str  #555 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #555 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #555 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #555 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #555 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #555 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, of,) = _coconut.data_field_getters(2)  #555 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #555 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'of'))  #555 (line in Coconut source)


@needs_postgres  #558 (line in Coconut source)
def test_json(conn: PG.Connection) -> None:  #559 (line in Coconut source)
    values = [*map(toJSON, _JSON),]  #560 (line in Coconut source)
    assert [rows(conn, Value, "SELECT ?::json", value) for value in values] == [  #561 (line in Coconut source)
        [value,] for value in values]  #562 (line in Coconut source)
    assert rows(conn, Aeson[Meaning], "SELECT ?::jsonb", Aeson(Meaning(42, "life"))) == [  #564 (line in Coconut source)
        Aeson(Meaning(42, "life")),]  #565 (line in Coconut source)
    assert rows(conn, Aeson[dict[str, int]], "SELECT ?::json", Aeson({"a": 1})) == [  #567 (line in Coconut source)
        Aeson({"a": 1}),]  #568 (line in Coconut source)
    assert (  #570 (line in Coconut source)
        (isinstance)(  #572 (line in Coconut source)
        failure(PG.query_(Aeson[int], conn, "SELECT '\"x\"'::json")),  #571 (line in Coconut source)
        ConversionFailed))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #558 (line in Coconut source)


@needs_postgres  #576 (line in Coconut source)
def test_question_marks(conn: PG.Connection) -> None:  #577 (line in Coconut source)
    assert breakOnSingleQuestionMark("testing for ??? and making sure ? is substituted") == (  #578 (line in Coconut source)
        "testing for ?", "? and making sure ? is substituted"  #579 (line in Coconut source)
        ) or breakOnSingleQuestionMark("a ?? b ? c") == ("a ? b ", "? c")  #580 (line in Coconut source)
    value = toJSON({"foo": 1, "bar": String("baz"), "quux": [1, 2, 3, 4, 5]})  #581 (line in Coconut source)
    numbers = toJSON([1, 2, 3, 4, 5])  #582 (line in Coconut source)
    cases = [  #583 (line in Coconut source)
        ("??", value, "foo", True), ("??", value, "baz", False), ("??", numbers, "1", False),  #584 (line in Coconut source)
        ("??|", value, ["nope", "bar", "6"], True), ("??|", value, ["nope", "6"], False),  #585 (line in Coconut source)
        ("??|", numbers, ["1", "2", "6"], False),  #586 (line in Coconut source)
        ("??&", value, ["foo", "bar", "quux"], True), ("??&", value, ["foo", "bar"], True),  #587 (line in Coconut source)
        ("??&", value, ["foo", "bar", "baz"], False), ("??&", numbers, ["1", "2", "3", "4", "5"], False)]  #588 (line in Coconut source)
    assert [rows(conn, bool, f"SELECT ?::jsonb {op} ?", x, y) for op, x, y, _ in cases] == [  #590 (line in Coconut source)
        [expected,] for _, _, _, expected in cases]  #591 (line in Coconut source)
    err = failure(PG.query(bool, conn, "SELECT ?::jsonb ?? ?", (value,)))  #593 (line in Coconut source)
    assert (  #594 (line in Coconut source)
        (isinstance)(err, PG.FormatError)  #595 (line in Coconut source)
        and err.fmtMessage == "2 single '?' characters, but 1 parameters")  #596 (line in Coconut source)
# without parameters, there's nothing to escape
    assert unIO(PG.query_(bool, conn, """SELECT '{"a": 1}'::jsonb ? 'a'""")) == [True,]  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_question_marks)  #576 (line in Coconut source)


@needs_postgres  #602 (line in Coconut source)
def test_savepoints(conn: PG.Connection) -> None:  #603 (line in Coconut source)
    assert isNoActiveTransactionError(failure(withSavepoint(conn, pure(()))))  #604 (line in Coconut source)
    found = PG.query_(int, conn, "SELECT a FROM tmp_savepoint ORDER BY a")  #605 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    def insert(n: int) -> IO[int]:  #606 (line in Coconut source)
        return _coconut_tail_call_of(PG.execute)(  #606 (line in Coconut source)
            conn, "INSERT INTO tmp_savepoint VALUES (?)", (n,))  #607 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert, None, lambda: {"int": lambda: int, "IO": lambda: IO})  #606 (line in Coconut source)


    seen: T.List[T.Any] = []  #609 (line in Coconut source)
    look = (fmap)(lambda xs: ident((), side_effect=lambda _: seen.append(xs)), found)  # NOQA  #610 (line in Coconut source)

    @do  #612 (line in Coconut source)
    async def transaction() -> IO[Unit]:  #613 (line in Coconut source)
        await PG.execute_(conn, "CREATE TEMPORARY TABLE tmp_savepoint (a INT UNIQUE)")  #614 (line in Coconut source)
        await ((seqM)(insert(1), withSavepoint(conn, (seqM)(insert(2), look))))  #615 (line in Coconut source)

# an error that's caught still undoes the savepoint
        @do  #618 (line in Coconut source)
        async def caught() -> IO[Unit]:  #619 (line in Coconut source)
            await ((seqM)(insert(3), look))  #620 (line in Coconut source)
            assert state(insert(2)) == "23505"  #621 (line in Coconut source)
            assert isFailedTransactionError(failure(found))  #622 (line in Coconut source)
            return pure(())  #623 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(caught, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #618 (line in Coconut source)


        await ((seqM)(withSavepoint(conn, caught()), look))  #625 (line in Coconut source)
        failed = await try_(  #626 (line in Coconut source)
            withSavepoint(conn, (seqM)((seqM)(insert(3), look), throwIO(Broken()))), Broken)  #627 (line in Coconut source)
        assert (isinstance)(failed, Left)  #629 (line in Coconut source)
        await look  #630 (line in Coconut source)

        @do  #632 (line in Coconut source)
        async def nested() -> IO[Unit]:  #633 (line in Coconut source)
            await insert(3)  #634 (line in Coconut source)
            inner = await try_(  #635 (line in Coconut source)
                withSavepoint(conn, (seqM)((seqM)(insert(4), look), insert(4))), PG.SqlError)  #636 (line in Coconut source)
            assert (isinstance)(inner, Left)  #638 (line in Coconut source)
            return look  #639 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #632 (line in Coconut source)


        return withSavepoint(conn, nested())  #641 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(transaction, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #612 (line in Coconut source)


    unIO(PG.withTransaction(conn, transaction()))  #643 (line in Coconut source)
    assert seen == [  #644 (line in Coconut source)
        [1, 2], [1, 2, 3], [1, 2], [1, 2, 3], [1, 2], [1, 2, 3, 4], [1, 2, 3]]  #645 (line in Coconut source)
    assert unIO(found) == [1, 2, 3]  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_savepoints)  #602 (line in Coconut source)


@needs_postgres  #650 (line in Coconut source)
def test_unicode(conn: PG.Connection) -> None:  #651 (line in Coconut source)
    ran(conn, "CREATE TEMPORARY TABLE ру́сский (сообщение TEXT)")  #652 (line in Coconut source)
    unIO(  #653 (line in Coconut source)
        PG.executeMany(  #654 (line in Coconut source)
            conn,  #655 (line in Coconut source)
            "INSERT INTO ру́сский (сообщение) VALUES (?)",  #656 (line in Coconut source)
            [Only("привет"), Only("мир")]))  #657 (line in Coconut source)
    assert unIO(PG.query_(str, conn, "SELECT сообщение FROM ру́сский")) == [  #660 (line in Coconut source)
        "привет", "мир"]  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unicode)  #650 (line in Coconut source)


@needs_postgres  #665 (line in Coconut source)
def test_values(conn: PG.Connection) -> None:  #666 (line in Coconut source)
    ran(conn, "CREATE TEMPORARY TABLE values_test (x int, y text)")  #667 (line in Coconut source)
    pairs = [(1, "hello"), (2, "world"), (3, "goodbye")]  #668 (line in Coconut source)
    tables = [Values(["int4", "text"], pairs[:n]) for n in range(4)] + [  #669 (line in Coconut source)
        Values([], pairs[:n]) for n in range(1, 4)]  #670 (line in Coconut source)

    @_coconut_tco  #673 (line in Coconut source)
    def kept(table: Values[T.Any]) -> T.List[T.Any]:  #673 (line in Coconut source)
        ran(conn, "INSERT INTO values_test ?", table)  #674 (line in Coconut source)
        _coconut_type_expr_12 = lambda: not TYPE_CHECKING and (  #675 (line in Coconut source)
            _coconut.typing.Tuple[int, str])  #676 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(  #675 (line in Coconut source)
            PG.query_(_coconut.Annotated['(_coconut.tuple[int, str])', _coconut_type_expr_12], conn, "DELETE FROM values_test RETURNING *"))  #676 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"Values": lambda: Values, "T": lambda: T})  #673 (line in Coconut source)


    assert [*map(kept, tables),] == [table.rows for table in tables]  #679 (line in Coconut source)
    assert (isinstance)(raised(lambda: toField(Values([], []))), ValueError)  #680 (line in Coconut source)
    assert (isinstance)(raised(lambda: toField(Values(["int4",], [(1, 2),]))), ValueError)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #665 (line in Coconut source)


@needs_postgres  #684 (line in Coconut source)
def test_copy(conn: PG.Connection) -> None:  #685 (line in Coconut source)
    ran(conn, "CREATE TEMPORARY TABLE copy_test (x int, y text)")  #686 (line in Coconut source)

    @do  #688 (line in Coconut source)
    async def everything() -> IO[Unit]:  #689 (line in Coconut source)
        await copy_(conn, "COPY copy_test FROM STDIN (FORMAT CSV)")  #690 (line in Coconut source)
        await mapM_(_coconut_partial(putCopyData, conn), ["1,foo\n", b"2,bar\n"])  #691 (line in Coconut source)
        assert await putCopyEnd(conn) == 2  #692 (line in Coconut source)
        await copy_(conn, "COPY copy_test FROM STDIN (FORMAT CSV)")  #693 (line in Coconut source)
        await putCopyData(conn, "3,baz\n")  #694 (line in Coconut source)
        await putCopyError(conn, "aborted")  #695 (line in Coconut source)
        await copy(  #696 (line in Coconut source)
            conn,  #697 (line in Coconut source)
            "COPY (SELECT * FROM copy_test WHERE x < ?) TO STDOUT (FORMAT CSV)",  #698 (line in Coconut source)
            (10,))  #699 (line in Coconut source)
        assert await replicateM(3, getCopyData(conn)) == [  #701 (line in Coconut source)
            CopyOutRow(b"1,foo\n"), CopyOutRow(b"2,bar\n"), CopyOutDone(2)]  #702 (line in Coconut source)
        assert await PG.query_(int, conn, "SELECT 2 + 2") == [4,]  #704 (line in Coconut source)
        await copy_(conn, "COPY copy_test TO STDOUT (FORMAT CSV)")  #705 (line in Coconut source)
        assert await foldCopyData(conn, lambda acc, row: pure([*acc, row]), lambda acc, n: pure((acc, n)), []) == (  #706 (line in Coconut source)
            [b"1,foo\n", b"2,bar\n"], 2)  #707 (line in Coconut source)
        return pure(())  #709 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #688 (line in Coconut source)


    unIO(everything())  #711 (line in Coconut source)
    ran(conn, "CREATE TEMPORARY TABLE copy_keyed (x int PRIMARY KEY, y text)")  #712 (line in Coconut source)

    @_coconut_tco  #714 (line in Coconut source)
    def copied(text: str) -> IO[int]:  #714 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(  #715 (line in Coconut source)
            (seqM)(  #717 (line in Coconut source)
            copy_(conn, "COPY copy_keyed FROM STDIN (FORMAT CSV)"),  #716 (line in Coconut source)
            putCopyData(conn, text)),  #717 (line in Coconut source)
            putCopyEnd(conn))  #718 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(copied, None, lambda: {"str": lambda: str, "IO": lambda: IO, "int": lambda: int})  #714 (line in Coconut source)


    assert (  #721 (line in Coconut source)
        state(copied("1,foo\n2,bar\n1,baz\n")) == "23505"  #722 (line in Coconut source)
        and state(copied("1,foo\nz,baz\n")) == "22P02")  #723 (line in Coconut source)
    assert (isinstance)(failure(copy_(conn, "SELECT 1")), PG.QueryError)  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_copy)  #684 (line in Coconut source)


@needs_postgres  #728 (line in Coconut source)
def test_timeout(conn: PG.Connection) -> None:  #729 (line in Coconut source)
    start = time.monotonic()  #730 (line in Coconut source)
    sleeping = PG.query_(T.Tuple[()], conn, "SELECT pg_sleep(1)")  #731 (line in Coconut source)
    assert unIO(timeout(200000, PG.withTransaction(conn, sleeping))) == nothing  #732 (line in Coconut source)
    assert time.monotonic() - start < 0.9  #733 (line in Coconut source)
    assert rows(conn, int, "SELECT 1") == [1,]  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #728 (line in Coconut source)


@needs_postgres  #737 (line in Coconut source)
def test_doubles(conn: PG.Connection) -> None:  #738 (line in Coconut source)
    [nan, inf, minus_inf] = unIO(PG.query_(  #739 (line in Coconut source)
        float, conn, "SELECT unnest('{NaN,Infinity,-Infinity}'::float8[])"))  #740 (line in Coconut source)
    assert nan != nan and (inf, minus_inf) == (float("inf"), float("-inf"))  #742 (line in Coconut source)
    given = [1.5, -0.0, 1e300, 5e-324, float("inf"), float("-inf"), 0.1]  #743 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #744 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_13], "SELECT ?::float8[]", given) == [given,]  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_doubles)  #737 (line in Coconut source)


class One(_coconut.typing.NamedTuple("One", [("n", 'int')])):  #747 (line in Coconut source)
    __slots__ = ()  #747 (line in Coconut source)
    _coconut_is_data = True  #747 (line in Coconut source)
    __match_args__ = ('n',)  #747 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #747 (line in Coconut source)
    def __eq__(self, other):  #747 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #747 (line in Coconut source)
    def __hash__(self):  #747 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #747 (line in Coconut source)
    if not TYPE_CHECKING:  #747 (line in Coconut source)
        n: int  #747 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #747 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #747 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #747 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #747 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #747 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #747 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #747 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #747 (line in Coconut source)
class Two(_coconut.typing.NamedTuple("Two", [("n", 'int'), ("text", 'str')])):  #748 (line in Coconut source)
    __slots__ = ()  #748 (line in Coconut source)
    _coconut_is_data = True  #748 (line in Coconut source)
    __match_args__ = ('n', 'text')  #748 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #748 (line in Coconut source)
    def __eq__(self, other):  #748 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #748 (line in Coconut source)
    def __hash__(self):  #748 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #748 (line in Coconut source)
    if not TYPE_CHECKING:  #748 (line in Coconut source)
        n: int  #748 (line in Coconut source)
        text: str  #748 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #748 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #748 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #748 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #748 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #748 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, text,) = _coconut.data_field_getters(2)  #748 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #748 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'text'))  #748 (line in Coconut source)
class Three(_coconut.typing.NamedTuple("Three", [("n", 'int'), ("text", 'str'), ("flag", 'bool')])):  #749 (line in Coconut source)
    __slots__ = ()  #749 (line in Coconut source)
    _coconut_is_data = True  #749 (line in Coconut source)
    __match_args__ = ('n', 'text', 'flag')  #749 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #749 (line in Coconut source)
    def __eq__(self, other):  #749 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #749 (line in Coconut source)
    def __hash__(self):  #749 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #749 (line in Coconut source)
    if not TYPE_CHECKING:  #749 (line in Coconut source)
        n: int  #749 (line in Coconut source)
        text: str  #749 (line in Coconut source)
        flag: bool  #749 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #749 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #749 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #749 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #749 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #749 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, text, flag,) = _coconut.data_field_getters(3)  #749 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #749 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'text', 'flag'))  #749 (line in Coconut source)


@needs_postgres  #752 (line in Coconut source)
def test_data_types(conn: PG.Connection) -> None:  #753 (line in Coconut source)
    given = [  #754 (line in Coconut source)
        ("SELECT ?::int", One(123)), ("SELECT ?::int, ?::text", Two(123, "asdf")),  #755 (line in Coconut source)
        ("SELECT ?::int, ?::text, ?::bool", Three(123, "asdf", True))]  #756 (line in Coconut source)
    assert [unIO(PG.query(type(x), conn, q, x)) for q, x in given] == [  #758 (line in Coconut source)
        [x,] for _, x in given]  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_types)  #752 (line in Coconut source)


def test_exceptions() -> None:  #763 (line in Coconut source)
    raises = [  #764 (line in Coconut source)
        PG.SqlError("", FatalError(), "", "", ""),  #765 (line in Coconut source)
        PG.FormatError("", "", []),  #766 (line in Coconut source)
        PG.QueryError("", ""),  #767 (line in Coconut source)
        Incompatible("", nothing, "", "", "")]  #768 (line in Coconut source)
    assert [  #770 (line in Coconut source)
        (isinstance)(failure(throwIO(err)), PG.SomePostgreSqlException) for err in raises  #771 (line in Coconut source)
        ] == [True,] * 4  #772 (line in Coconut source)


# More:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #763 (line in Coconut source)


@needs_postgres  #778 (line in Coconut source)
def test_types(conn: PG.Connection) -> None:  #779 (line in Coconut source)
    day = fromGregorian(2024, 2, 29)  #780 (line in Coconut source)
    now = UTCTime(day, picosecondsToDiffTime(3661500000000000))  #781 (line in Coconut source)
    uuid = UUID(0x5b0e0d5c4f8b4d8b8a5c3b6e8c1d2f3a)  #782 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[str]  #783 (line in Coconut source)
    given = [  #783 (line in Coconut source)
        (day, Day, "date"), (now, UTCTime, "timestamptz"),  #784 (line in Coconut source)
        (LocalTime(day, TimeOfDay(1, 2, Fraction(7, 2))), LocalTime, "timestamp"),  #785 (line in Coconut source)
        (TimeOfDay(23, 59, Fraction(1, 4)), TimeOfDay, "time"), (uuid, UUID, "uuid"),  #786 (line in Coconut source)
        (scientific(-15, -1), Scientific, "numeric"),  #787 (line in Coconut source)
        (Decimal("1.50"), Decimal, "numeric"),  #788 (line in Coconut source)
        (Int16(-3), Int16, "int2"),  #789 (line in Coconut source)
        (Oid(5), Oid, "oid"),  #790 (line in Coconut source)
        (True, bool, "bool"),  #791 (line in Coconut source)
        (Null(), Null, "text"),  #792 (line in Coconut source)
        (Just("x"), Maybe[str], "text"),  #793 (line in Coconut source)
        (nothing, Maybe[str], "text"),  #794 (line in Coconut source)
        (None, _coconut.Annotated['_coconut.typing.Optional[str]', _coconut_type_expr_14], "text"),  #795 (line in Coconut source)
        (Finite(day), Unbounded[Day], "date"),  #796 (line in Coconut source)
        (Never(), Unbounded[UTCTime], "timestamptz")]  #797 (line in Coconut source)
    found = [rows(conn, tp, f"SELECT ?::{column}", x) for x, tp, column in given]  #799 (line in Coconut source)
    assert found == [[x,] for x, _, _ in given]  #800 (line in Coconut source)
    assert rows(conn, Fraction, "SELECT 1.25") == [Fraction(5, 4),]  #801 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Union[int, str])]  #802 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[(_coconut.typing.Union[int, str])]', _coconut_type_expr_15], "SELECT '{1,2}'::text[]") == [["1", "2"],]  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #778 (line in Coconut source)


@needs_postgres  #805 (line in Coconut source)
def test_strictness(conn: PG.Connection) -> None:  #806 (line in Coconut source)
    def problem(tp: T.Any, text: str) -> T.Any:  #807 (line in Coconut source)
        return type(failure(PG.query_(tp, conn, text)))  #807 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"T": lambda: T, "str": lambda: str})  #807 (line in Coconut source)


    assert [problem(tp, text) for tp, text in [  #808 (line in Coconut source)
        (int, "SELECT 1.5"),  #809 (line in Coconut source)
        (int, "SELECT 'a'::text"),  #810 (line in Coconut source)
        (float, "SELECT 1::int8"),  #811 (line in Coconut source)
        (Int16, "SELECT 1::int4"),  #812 (line in Coconut source)
        (str, "SELECT 1"),  #813 (line in Coconut source)
        (bool, "SELECT 1"),  #814 (line in Coconut source)
        (UTCTime, "SELECT now()::timestamp"),  #815 (line in Coconut source)
        (LocalTime, "SELECT now()")  #816 (line in Coconut source)
        ]] == [Incompatible,] * 8  #817 (line in Coconut source)
    assert [problem(tp, text) for tp, text in [  #818 (line in Coconut source)
        (Day, "SELECT 'infinity'::date"),  #819 (line in Coconut source)
        (Scientific, "SELECT 'NaN'::numeric"),  #820 (line in Coconut source)
        (Null, "SELECT 1")  #821 (line in Coconut source)
        ]] == [ConversionFailed,] * 3  #822 (line in Coconut source)
    assert problem(int, "SELECT NULL::int") is UnexpectedNull  #823 (line in Coconut source)
    err = failure(PG.query_(int, conn, "SELECT relname FROM pg_class LIMIT 1"))  #824 (line in Coconut source)
    assert (err.errSQLType, err.errSQLField, err.errHaskellType) == (  #825 (line in Coconut source)
        "name", "relname", "int")  #826 (line in Coconut source)
    assert err.errSQLTableOid == Just(Oid(1259))  #828 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and (  #829 (line in Coconut source)
        _coconut.typing.Tuple[int, int])  #830 (line in Coconut source)
    assert (  #829 (line in Coconut source)
        (isinstance)(  #831 (line in Coconut source)
        failure(PG.query_(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_16], conn, "SELECT 1")),  #830 (line in Coconut source)
        ConversionFailed))  #831 (line in Coconut source)
    assert (isinstance)(failure(PG.query_(int, conn, "SELECT 1, 2")), ConversionFailed)  #833 (line in Coconut source)
    assert (  #834 (line in Coconut source)
        (isinstance)(  #836 (line in Coconut source)
        failure(PG.query_(int, conn, "CREATE TEMP TABLE z ()")),  #835 (line in Coconut source)
        PG.QueryError))  #836 (line in Coconut source)
    assert (isinstance)(failure(PG.execute_(conn, "SELECT 1")), PG.QueryError)  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strictness)  #805 (line in Coconut source)


@deriving(Ord)  #841 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Mood'))  #842 (line in Coconut source)
class _coconut_union_Mood(_coconut.union_base):  #842 (line in Coconut source)
    __slots__ = ()  #842 (line in Coconut source)
    if TYPE_CHECKING:  #842 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Happy], _coconut.typing.Type[Sad]], ...]]'  #842 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mood]]'  #842 (line in Coconut source)
    else:  #842 (line in Coconut source)
        _coconut_union_variants = ('Happy', 'Sad')  #842 (line in Coconut source)
class Happy(_coconut_union_Mood, _coconut.collections.namedtuple("Happy", ()), _coconut.union_variant):  #843 (line in Coconut source)
    __slots__ = ()  #843 (line in Coconut source)
    _coconut_is_data = True  #843 (line in Coconut source)
    __match_args__ = ()  #843 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #843 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #843 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #843 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #843 (line in Coconut source)
    def __eq__(self, other):  #843 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #843 (line in Coconut source)
    def __hash__(self):  #843 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #843 (line in Coconut source)
    if not TYPE_CHECKING:  #843 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #843 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #843 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #843 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #843 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #843 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #843 (line in Coconut source)

class Sad(_coconut_union_Mood, _coconut.collections.namedtuple("Sad", ()), _coconut.union_variant):  #844 (line in Coconut source)
    __slots__ = ()  #844 (line in Coconut source)
    _coconut_is_data = True  #844 (line in Coconut source)
    __match_args__ = ()  #844 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #844 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #844 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #844 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #844 (line in Coconut source)
    def __eq__(self, other):  #844 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #844 (line in Coconut source)
    def __hash__(self):  #844 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #844 (line in Coconut source)
    if not TYPE_CHECKING:  #844 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #844 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #844 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #844 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #844 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #844 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #844 (line in Coconut source)



if TYPE_CHECKING:  #842 (line in Coconut source)
    Mood = Happy | Sad  #842 (line in Coconut source)
else:  #842 (line in Coconut source)
    _coconut_union_Mood.__union_variants__ = (Happy, Sad)  #842 (line in Coconut source)
    _coconut_union_Mood.__union__ = _coconut_union_Mood  #842 (line in Coconut source)
    Mood = _coconut_union_Mood  #842 (line in Coconut source)

class Color(_coconut.typing.NamedTuple("Color", [("name", 'str')])):  #847 (line in Coconut source)
    __slots__ = ()  #847 (line in Coconut source)
    _coconut_is_data = True  #847 (line in Coconut source)
    __match_args__ = ('name',)  #847 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #847 (line in Coconut source)
    def __eq__(self, other):  #847 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #847 (line in Coconut source)
    def __hash__(self):  #847 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #847 (line in Coconut source)
    if not TYPE_CHECKING:  #847 (line in Coconut source)
        name: str  #847 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #847 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #847 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #847 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #847 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #847 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #847 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #847 (line in Coconut source)

    @_coconut_tco  #848 (line in Coconut source)
    def __toPGField__(self) -> T.Any:  #848 (line in Coconut source)
        return _coconut_tail_call_of(toField)(self.name.lower())  #848 (line in Coconut source)


    @staticmethod  #850 (line in Coconut source)
    @_coconut_tco  #851 (line in Coconut source)
    def __fromPGField__(  #851 (line in Coconut source)
        f: T.Any,  #852 (line in Coconut source)
        value: Maybe[bytes]  #853 (line in Coconut source)
        ) -> T.Any:  #854 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(fromField(str)(f, value), (lambda text: (  #854 (line in Coconut source)
            returnError(ConversionFailed, f, "not a color", Color) if text == "loud"  #855 (line in Coconut source)
            else (fmap)(Color, fromField(str)(f, value)))))  #856 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #851 (line in Coconut source)

class Labeled(_coconut.typing.NamedTuple("Labeled", [("label", 'str'), ("position", '(_coconut.typing.Tuple[int, int])')])):  #860 (line in Coconut source)
    __slots__ = ()  #860 (line in Coconut source)
    _coconut_is_data = True  #860 (line in Coconut source)
    __match_args__ = ('label', 'position')  #860 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #860 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #860 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #860 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #860 (line in Coconut source)
    def __eq__(self, other):  #860 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #860 (line in Coconut source)
    def __hash__(self):  #860 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #860 (line in Coconut source)
    if not TYPE_CHECKING:  #860 (line in Coconut source)
        label: str  #860 (line in Coconut source)
        position: (_coconut.typing.Tuple[int, int])  #860 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #860 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #860 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #860 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #860 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #860 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, position,) = _coconut.data_field_getters(2)  #860 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #860 (line in Coconut source)

    @staticmethod  #861 (line in Coconut source)
    @_coconut_tco  #862 (line in Coconut source)
    def __fromPGRow__() -> T.Any:  #862 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #862 (line in Coconut source)
            Labeled, field(str), liftA2((_coconut_comma_op), field(int), field(int)))  #863 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'position'))  #862 (line in Coconut source)

@needs_postgres  #867 (line in Coconut source)
def test_own_types(conn: PG.Connection) -> None:  #868 (line in Coconut source)
    ran(conn, "CREATE TYPE pg_temp.mood AS ENUM ('Happy', 'Sad')")  #869 (line in Coconut source)
    assert rows(conn, Mood, "SELECT ?::pg_temp.mood", Sad()) == [Sad(),]  #870 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Mood]  #871 (line in Coconut source)
    assert column(conn, _coconut.Annotated['_coconut.typing.Sequence[Mood]', _coconut_type_expr_17], "SELECT ?::pg_temp.mood[]", [Sad(), Happy()]) == [  #871 (line in Coconut source)
        [Sad(), Happy()],]  #872 (line in Coconut source)
    assert rows(conn, Mood, "SELECT ?::text", Happy()) == [Happy(),]  #874 (line in Coconut source)
    assert (  #875 (line in Coconut source)
        (isinstance)(  #877 (line in Coconut source)
        failure(PG.query_(Mood, conn, "SELECT 'Angry'::text")),  #876 (line in Coconut source)
        ConversionFailed))  #877 (line in Coconut source)
    assert rows(conn, Color, "SELECT ?::text", Color("Red")) == [Color("red"),]  #879 (line in Coconut source)
    assert (  #880 (line in Coconut source)
        (isinstance)(  #882 (line in Coconut source)
        failure(PG.query_(Color, conn, "SELECT 'loud'::text")),  #881 (line in Coconut source)
        ConversionFailed))  #882 (line in Coconut source)
    assert rows(conn, Labeled, "SELECT 'a'::text, 1, 2") == [Labeled("a", (1, 2)),]  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_types)  #867 (line in Coconut source)


class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #887 (line in Coconut source)
    __slots__ = ()  #887 (line in Coconut source)
    _coconut_is_data = True  #887 (line in Coconut source)
    __match_args__ = ('name', 'age')  #887 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #887 (line in Coconut source)
    def __eq__(self, other):  #887 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #887 (line in Coconut source)
    def __hash__(self):  #887 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #887 (line in Coconut source)
    if not TYPE_CHECKING:  #887 (line in Coconut source)
        name: str  #887 (line in Coconut source)
        age: int  #887 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #887 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #887 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #887 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #887 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #887 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #887 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #887 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #887 (line in Coconut source)
class Post(_coconut.typing.NamedTuple("Post", [("title", 'str'), ("tags", '_coconut.typing.Sequence[str]')])):  #888 (line in Coconut source)
    __slots__ = ()  #888 (line in Coconut source)
    _coconut_is_data = True  #888 (line in Coconut source)
    __match_args__ = ('title', 'tags')  #888 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #888 (line in Coconut source)
    def __eq__(self, other):  #888 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #888 (line in Coconut source)
    def __hash__(self):  #888 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #888 (line in Coconut source)
    if not TYPE_CHECKING:  #888 (line in Coconut source)
        title: str  #888 (line in Coconut source)
        tags: _coconut.typing.Sequence[str]  #888 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #888 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #888 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #888 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #888 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #888 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, tags,) = _coconut.data_field_getters(2)  #888 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #888 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'tags'))  #888 (line in Coconut source)


@needs_postgres  #891 (line in Coconut source)
def test_rows(conn: PG.Connection) -> None:  #892 (line in Coconut source)
    ran(conn, "CREATE TEMP TABLE users (name text, age int4)")  #893 (line in Coconut source)
    ran(conn, "CREATE TEMP TABLE posts (author text, title text, tags text[])")  #894 (line in Coconut source)
    ada, bob = User("Ada", 36), User("Bob", -1)  #895 (line in Coconut source)
    unIO(PG.executeMany(conn, "INSERT INTO users VALUES (?, ?)", [ada, bob]))  #896 (line in Coconut source)
    assert (  #897 (line in Coconut source)
        ran(conn, "INSERT INTO posts VALUES (?, ?, ?)", "Ada", Post("Notes", ["a", "b"]))  #898 (line in Coconut source)
        == 1)  #899 (line in Coconut source)
    joined = """
        SELECT users.*, posts.title, posts.tags FROM users LEFT JOIN posts ON author = name ORDER BY name
    """  #903 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[User, Maybe[Post]])  #904 (line in Coconut source)
    assert rows(conn, _coconut.Annotated['(_coconut.tuple[User, Maybe[Post]])', _coconut_type_expr_18], joined) == [  #904 (line in Coconut source)
        (ada, Just(Post("Notes", ["a", "b"]))), (bob, nothing)]  #905 (line in Coconut source)
    assert rows(conn, T.Any, "SELECT 1, 'x'::text, NULL, 1.5::float8") == [  #907 (line in Coconut source)
        (1, "x", None, 1.5),]  #908 (line in Coconut source)
    assert rows(conn, User, "SELECT * FROM users WHERE age IN ?", In([36, 37])) == [ada,]  #910 (line in Coconut source)
    assert rows(conn, User, "SELECT * FROM users WHERE age IN ?", In([])) == []  #911 (line in Coconut source)
    assert unIO(PG.returning(  #912 (line in Coconut source)
        User,  #913 (line in Coconut source)
        conn,  #914 (line in Coconut source)
        "INSERT INTO users VALUES (?, ?) ON CONFLICT DO NOTHING RETURNING *",  #915 (line in Coconut source)
        [User("C", 1), User("D", 2)]  #916 (line in Coconut source)
        )) == [User("C", 1), User("D", 2)]  #917 (line in Coconut source)
# a statement with VALUES that isn't an INSERT
    assert unIO(PG.executeMany(  #919 (line in Coconut source)
        conn,  #920 (line in Coconut source)
        "UPDATE users SET age = new.age FROM (VALUES (?, ?)) AS new (name, age) WHERE users.name = new.name",  #921 (line in Coconut source)
        [User("C", 10), User("D", 20)]  #922 (line in Coconut source)
        )) == 2  #923 (line in Coconut source)
    assert (  #924 (line in Coconut source)
        unIO(  #925 (line in Coconut source)
            Vectors.query(  #926 (line in Coconut source)
                int, conn, "SELECT age FROM users WHERE age >= ? ORDER BY age", (10,)))  #927 (line in Coconut source)
        == (10, 20, 36))  #930 (line in Coconut source)
    ran(conn, "CREATE TEMP TABLE counted (id serial, n int DEFAULT 7)")  #932 (line in Coconut source)
    ran(conn, "INSERT INTO counted VALUES (?, ?)", Default(), Default())  #933 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and (  #934 (line in Coconut source)
            _coconut.typing.Tuple[int, int])  #937 (line in Coconut source)
    assert (  #934 (line in Coconut source)
        rows(  #935 (line in Coconut source)
            conn, _coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_19],  #936 (line in Coconut source)
            "SELECT * FROM ?",  #938 (line in Coconut source)
            QualifiedIdentifier(nothing, "counted"))  #939 (line in Coconut source)
        == [(1, 7),])  #941 (line in Coconut source)
    with_rest = liftA2((_coconut_comma_op), field(int), numFieldsRemaining)  #943 (line in Coconut source)
    assert unIO(PG.queryWith_(with_rest, conn, "SELECT 1")) == [(1, 0),]  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rows)  #891 (line in Coconut source)


@needs_postgres  #947 (line in Coconut source)
def test_columns(conn: PG.Connection) -> None:  #948 (line in Coconut source)
    ran(conn, "CREATE TEMP TABLE users (name text, age int4)")  #949 (line in Coconut source)
    ran(conn, "INSERT INTO users VALUES ('Ada', 36)")  #950 (line in Coconut source)
    about = fieldWith(lambda f, value: pure((name(f), typename(f), tableColumn(f), value)))  #951 (line in Coconut source)
    assert unIO(PG.queryWith_(liftA2((_coconut_comma_op), about, about), conn, "SELECT age, 1 AS one FROM users")) == [  #952 (line in Coconut source)
        ((Just("age"), "int4", 2, Just(b"36")), (Just("one"), "int4", 0, Just(b"1"))),]  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_columns)  #947 (line in Coconut source)


@needs_postgres  #957 (line in Coconut source)
def test_formatting(conn: PG.Connection) -> None:  #958 (line in Coconut source)
    @_coconut_tco  #959 (line in Coconut source)
    def shown(text: str, *params: T.Any) -> str:  #959 (line in Coconut source)
        return _coconut_tail_call_of(unIO(  #959 (line in Coconut source)
            PG.formatQuery(conn, text, params)  #960 (line in Coconut source)
            ).decode)()  #961 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"str": lambda: str, "T": lambda: T})  #959 (line in Coconut source)


    assert shown("SELECT ?, ?, ?", "it's", -1, True) == "SELECT 'it''s',  -1, true"  #962 (line in Coconut source)
    assert shown("SELECT 1 -?", -1) == "SELECT 1 - -1"  #963 (line in Coconut source)
    assert shown("?", Identifier('a"b')) == '"a""b"'  #964 (line in Coconut source)
    assert shown("?", QualifiedIdentifier(Just("s"), "t")) == '"s"."t"'  #965 (line in Coconut source)
    assert shown("??") == "??" or shown("a ?? ?", 1) == "a ? 1"  #966 (line in Coconut source)
    assert shown("?", PGArray([1, 2])) == "ARRAY[1,2]" and shown("?", []) == "'{}'"  #967 (line in Coconut source)
    many = "INSERT INTO t values ( ? ,?) ON CONFLICT DO NOTHING"  #968 (line in Coconut source)
    assert unIO(PG.formatMany(conn, many, [(1, "a"), (2, "b")])) == (  #969 (line in Coconut source)
        b"INSERT INTO t values ( 1 ,'a'),( 2 ,'b') ON CONFLICT DO NOTHING")  #970 (line in Coconut source)
    assert (  #972 (line in Coconut source)
        (isinstance)(  #974 (line in Coconut source)
        failure(PG.formatMany(conn, "INSERT INTO t VALUES (?, 1)", [Only(1),])),  #973 (line in Coconut source)
        PG.FormatError))  #974 (line in Coconut source)
    assert (  #976 (line in Coconut source)
        (isinstance)(  #978 (line in Coconut source)
        failure(PG.formatMany(conn, "INSERT INTO t VALUES (?)", [])),  #977 (line in Coconut source)
        PG.FormatError))  #978 (line in Coconut source)
    assert (isinstance)(raised(lambda: shown("?", object())), TypeError)  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_formatting)  #957 (line in Coconut source)


def test_sql() -> None:  #983 (line in Coconut source)
    assert sql("""
        SELECT  a, 'two  spaces -- here'  -- a comment
        FROM    "odd  name"
    """) == "SELECT a, 'two  spaces -- here' FROM \"odd  name\""  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sql)  #983 (line in Coconut source)


@needs_postgres  #990 (line in Coconut source)
def test_violations(conn: PG.Connection) -> None:  #991 (line in Coconut source)
    ran(conn, """
        CREATE TEMP TABLE parents (id int CONSTRAINT parents_key PRIMARY KEY);
        CREATE TEMP TABLE children (
            id int CONSTRAINT children_key UNIQUE, parent int NOT NULL CONSTRAINT has_parent REFERENCES parents,
            age int CONSTRAINT not_negative CHECK (age >= 0), span int4range,
            CONSTRAINT no_overlap EXCLUDE USING gist (span WITH &&)
        );
    """)  #999 (line in Coconut source)
    ran(conn, "INSERT INTO parents VALUES (1)")  #1000 (line in Coconut source)
    ran(conn, "INSERT INTO children VALUES (1, 1, 1, '[1,5)')")  #1001 (line in Coconut source)

    @_coconut_tco  #1003 (line in Coconut source)
    def violation(values: str) -> T.Any:  #1003 (line in Coconut source)
        return _coconut_tail_call_of(constraintViolation)(  #1004 (line in Coconut source)
            failure(PG.execute_(conn, f"INSERT INTO children VALUES ({values})")))  #1005 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(violation, None, lambda: {"str": lambda: str, "T": lambda: T})  #1003 (line in Coconut source)


    assert [*map(violation, [  #1008 (line in Coconut source)
        "1, 1", "2, NULL", "2, 2", "2, 1, -1", "2, 1, 1, '[3,6)'"]),  #1009 (line in Coconut source)
        ] == [  #1010 (line in Coconut source)
        Just(UniqueViolation("children_key")), Just(NotNullViolation("parent")),  #1011 (line in Coconut source)
        Just(ForeignKeyViolation("children", "has_parent")),  #1012 (line in Coconut source)
        Just(CheckViolation("children", "not_negative")),  #1013 (line in Coconut source)
        Just(ExclusionViolation("no_overlap"))]  #1014 (line in Coconut source)
    assert constraintViolation(failure(PG.execute_(conn, "SELEC"))) == nothing  #1016 (line in Coconut source)
    @_coconut_tco  #1017 (line in Coconut source)
    def again(  #1017 (line in Coconut source)
        _: PG.SqlError,  #1018 (line in Coconut source)
        violation: ConstraintViolation  #1019 (line in Coconut source)
        ) -> IO[T.Any]:  #1020 (line in Coconut source)
        return _coconut_tail_call_of(pure)(violation)  #1020 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(again, None,  #1017 (line in Coconut source)
        lambda: {"PG": lambda: PG,  #1018 (line in Coconut source)
        "ConstraintViolation": lambda: ConstraintViolation,  #1019 (line in Coconut source)
        "IO": lambda: IO, "T": lambda: T})  #1020 (line in Coconut source)


    assert unIO(catchViolation(again, PG.execute_(conn, "INSERT INTO parents VALUES (1)"))) == (  #1021 (line in Coconut source)
        UniqueViolation("parents_key"))  #1022 (line in Coconut source)
    assert state(catchViolation(again, PG.execute_(conn, "SELEC"))) == "42601"  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_violations)  #990 (line in Coconut source)


@needs_postgres  #1027 (line in Coconut source)
def test_transactions(conn: PG.Connection) -> None:  #1028 (line in Coconut source)
    ran(conn, "CREATE TEMP TABLE t (a int)")  #1029 (line in Coconut source)
    insert = PG.execute_(conn, "INSERT INTO t VALUES (1)")  #1030 (line in Coconut source)
    assert (  #1031 (line in Coconut source)
        (isinstance)(  #1033 (line in Coconut source)
        failure(PG.withTransaction(conn, (seqM)(insert, throwIO(Broken())))),  #1032 (line in Coconut source)
        Broken))  #1033 (line in Coconut source)
    assert rows(conn, int, "SELECT count(*) FROM t") == [0,]  #1035 (line in Coconut source)
    unIO(PG.withTransaction(conn, insert))  #1036 (line in Coconut source)
    assert rows(conn, int, "SELECT count(*) FROM t") == [1,]  #1037 (line in Coconut source)
    reading = TransactionMode(Serializable(), ReadOnly())  #1038 (line in Coconut source)
    level = PG.query_(str, conn, "SHOW transaction_isolation")  #1039 (line in Coconut source)
    assert unIO(withTransactionMode(reading, conn, level)) == ["serializable",]  #1040 (line in Coconut source)
    ran(conn, "CREATE TABLE not_temporary (a int)")  #1041 (line in Coconut source)
    writing = withTransactionMode(  #1042 (line in Coconut source)
        reading, conn, PG.execute_(conn, "INSERT INTO not_temporary VALUES (1)"))  #1043 (line in Coconut source)
    assert state(writing) == "25006"  #1045 (line in Coconut source)
    ran(conn, "DROP TABLE not_temporary")  #1046 (line in Coconut source)
    assert (  #1047 (line in Coconut source)
        read(  #1048 (line in Coconut source)
            "TransactionMode {isolationLevel = Serializable, readWriteMode = ReadOnly}",  #1049 (line in Coconut source)
            TransactionMode)  #1050 (line in Coconut source)
        == reading)  #1052 (line in Coconut source)
    assert T.cast(T.Any, IsolationLevel).__maxBound__() == Serializable()  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transactions)  #1027 (line in Coconut source)


@needs_postgres  #1057 (line in Coconut source)
def test_cursors(conn: PG.Connection) -> None:  #1058 (line in Coconut source)
    @do  #1059 (line in Coconut source)
    async def everything() -> IO[Unit]:  #1060 (line in Coconut source)
        cursor = await declareCursor(conn, "SELECT generate_series(1, 5)")  #1061 (line in Coconut source)
        @_coconut_tco  #1062 (line in Coconut source)
        def step(acc: T.List[int], x: int) -> IO[T.List[int]]:  #1062 (line in Coconut source)
            return _coconut_tail_call_of(pure)([*acc, x])  #1062 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "int": lambda: int, "IO": lambda: IO})  #1062 (line in Coconut source)


        assert await foldForward(int, cursor, 3, step, []) == Right([1, 2, 3])  #1063 (line in Coconut source)
        assert await foldForward(int, cursor, 3, step, []) == Right([4, 5])  #1064 (line in Coconut source)
        assert await foldForward(int, cursor, 3, step, []) == Left([])  #1065 (line in Coconut source)
        return closeCursor(cursor)  #1066 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #1059 (line in Coconut source)


    unIO(PG.withTransaction(conn, everything()))  #1068 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cursors)  #1057 (line in Coconut source)


@needs_postgres  #1071 (line in Coconut source)
def test_large_objects(conn: PG.Connection, tmp_path: T.Any) -> None:  #1072 (line in Coconut source)
    source, target = tmp_path / "source", tmp_path / "target"  #1073 (line in Coconut source)
    data_ = bytes(range(256)) * 3000  #1074 (line in Coconut source)
    source.write_bytes(data_)  #1075 (line in Coconut source)

    @do  #1077 (line in Coconut source)
    async def everything() -> IO[Unit]:  #1078 (line in Coconut source)
        oid = await loImport(conn, str(source))  #1079 (line in Coconut source)
        await loExport(conn, oid, str(target))  #1080 (line in Coconut source)
        fd = await loOpen(conn, oid, ReadMode())  #1081 (line in Coconut source)
        assert await loRead(conn, fd, 4) == b"\0\x01\x02\x03"  #1082 (line in Coconut source)
        await loUnlink(conn, oid)  #1083 (line in Coconut source)
        new = await loCreat(conn)  #1084 (line in Coconut source)
        writing = await loOpen(conn, new, WriteMode())  #1085 (line in Coconut source)
        assert await loWrite(conn, writing, b"abc") == 3  #1086 (line in Coconut source)
        await loUnlink(conn, new)  #1087 (line in Coconut source)
        return pure(())  #1088 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #1077 (line in Coconut source)


    unIO(PG.withTransaction(conn, everything()))  #1090 (line in Coconut source)
    assert target.read_bytes() == data_  #1091 (line in Coconut source)
    assert state(PG.withTransaction(conn, loOpen(conn, Oid(1), ReadMode()))) == "42704"  #1092 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large_objects)  #1071 (line in Coconut source)


@needs_postgres  #1095 (line in Coconut source)
def test_ranges(conn: PG.Connection) -> None:  #1096 (line in Coconut source)
    below_five = PGRange(Inclusive(1), Exclusive(5))  #1097 (line in Coconut source)
    assert rows(conn, PGRange[int], "SELECT ?::int4range", below_five) == [below_five,]  #1098 (line in Coconut source)
    assert rows(conn, PGRange[int], "SELECT ?::int4range", PGRange(Exclusive(-5), PosInfinity())) == [  #1099 (line in Coconut source)
        PGRange(Inclusive(-4), PosInfinity()),]  #1100 (line in Coconut source)
    assert rows(conn, PGRange[int], "SELECT 'empty'::int8range") == [empty,]  #1102 (line in Coconut source)
    days = PGRange(  #1103 (line in Coconut source)
        Inclusive(fromGregorian(2024, 1, 1)), Exclusive(fromGregorian(2024, 2, 1)))  #1104 (line in Coconut source)
    assert rows(conn, PGRange[Day], "SELECT ?::daterange", days) == [days,]  #1106 (line in Coconut source)
    times = PGRange(  #1107 (line in Coconut source)
        NegInfinity(),  #1108 (line in Coconut source)
        Exclusive(UTCTime(Day(60000), picosecondsToDiffTime(500000000000))))  #1109 (line in Coconut source)
    assert rows(conn, PGRange[UTCTime], "SELECT ?::tstzrange", times) == [times,]  #1111 (line in Coconut source)
    ran(conn, "CREATE TYPE pg_temp.textrange AS RANGE (subtype = text)")  #1112 (line in Coconut source)
    texts = PGRange(Inclusive('a"b'), Inclusive("c\\, d"))  #1113 (line in Coconut source)
    assert rows(conn, PGRange[str], "SELECT ?::pg_temp.textrange", texts) == [texts,]  #1114 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[PGRange[int]]  #1115 (line in Coconut source)
    assert (  #1115 (line in Coconut source)
        column(conn, _coconut.Annotated['_coconut.typing.Sequence[PGRange[int]]', _coconut_type_expr_20], "SELECT ?::int4range[]", [below_five, empty])  #1116 (line in Coconut source)
        == [[below_five, empty],])  #1117 (line in Coconut source)
    assert (isinstance)(failure(PG.query_(PGRange[int], conn, "SELECT 1")), Incompatible)  #1119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges)  #1095 (line in Coconut source)


def test_range_functions() -> None:  #1122 (line in Coconut source)
    below_five = PGRange(Inclusive(1), Exclusive(5))  #1123 (line in Coconut source)
    assert [contains(below_five, n) for n in (0, 1, 4, 5)] == [False, True, True, False]  #1124 (line in Coconut source)
    assert contains(PGRange(NegInfinity(), Inclusive(3)), 3) and not contains(empty, 1)  #1125 (line in Coconut source)
    assert isEmpty(PGRange(Exclusive(1), Inclusive(1))) and not isEmpty(  #1126 (line in Coconut source)
        PGRange(Inclusive(1), Inclusive(1)))  #1127 (line in Coconut source)
    assert PGRange(Inclusive(5), Inclusive(1)) == empty != below_five  #1129 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), below_five)) == PGRange(Inclusive(2), Exclusive(6))  #1130 (line in Coconut source)
    assert show(below_five) == "PGRange (Inclusive 1) (Exclusive 5)"  #1131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_range_functions)  #1122 (line in Coconut source)


@needs_postgres  #1134 (line in Coconut source)
def test_connections(server: T.Any) -> None:  #1135 (line in Coconut source)
    info = PG.defaultConnectInfo._replace(  #1136 (line in Coconut source)
        connectHost=server.folder, connectPort=server.port, connectUser="postgres")  #1137 (line in Coconut source)
    assert (  #1139 (line in Coconut source)
        unIO(  #1140 (line in Coconut source)
            PG.withConnect(  #1141 (line in Coconut source)
                info._replace(connectDatabase="postgres"), _coconut_complex_partial(PG.query_, {0: int, 2: "SELECT 1"}, 3, ()))) == [1,])  #1142 (line in Coconut source)
    opened = unIO(PG.connect(info._replace(connectDatabase="postgres")))  #1147 (line in Coconut source)
    unIO(PG.close(opened))  #1148 (line in Coconut source)
    assert (isinstance)(failure(PG.query_(int, opened, "SELECT 1")), PG.SqlError)  #1149 (line in Coconut source)
    assert state(PG.connectPostgreSQL(f"{server.connstr} dbname=nowhere")) == "3D000"  #1150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connections)  #1134 (line in Coconut source)
