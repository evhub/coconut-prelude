#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x82d172e6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_hasql.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Hasql: those of hasql, hasql-interpolate, hasql-pool, and
hasql-transaction, and more, on a PostgreSQL server that's started for them
(without one, only those that don't need any are run).
"""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import threading  #7 (line in Coconut source)
import time  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import Maybe  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import Unit  #13 (line in Coconut source)
from prelude import do  #13 (line in Coconut source)
from prelude import liftA2  #13 (line in Coconut source)
from prelude import mapM_  #13 (line in Coconut source)
from prelude import mconcat  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import show  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #28 (line in Coconut source)
from prelude.base.io import unIO  #29 (line in Coconut source)
from prelude.base.foldable import traverse  #30 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #31 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #31 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #32 (line in Coconut source)
from prelude.Control.Exception import throwIO  #33 (line in Coconut source)
from prelude.Control.Foldl import Fold  #34 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #35 (line in Coconut source)
from prelude.Data.Aeson import String  #36 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #36 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #37 (line in Coconut source)
from prelude.Data.Int import Int16  #38 (line in Coconut source)
from prelude.Data.Int import Int32  #38 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #39 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #40 (line in Coconut source)
from prelude.Hasql import Connection  #41 (line in Coconut source)
from prelude.Hasql import Decoders as D  #41 (line in Coconut source)
from prelude.Hasql import Encoders as E  #41 (line in Coconut source)
from prelude.Hasql import Errors  #41 (line in Coconut source)
from prelude.Hasql import Notifications  #41 (line in Coconut source)
from prelude.Hasql import Pipeline  #41 (line in Coconut source)
from prelude.Hasql import Pool  #41 (line in Coconut source)
from prelude.Hasql import Session  #41 (line in Coconut source)
from prelude.Hasql import Statement  #41 (line in Coconut source)
from prelude.Hasql import TH  #41 (line in Coconut source)
from prelude.Hasql import Transaction  #41 (line in Coconut source)
from prelude.Hasql.Connection import Settings  #54 (line in Coconut source)
from prelude.Hasql.DynamicStatements import Snippet  #55 (line in Coconut source)
from prelude.Hasql.Errors import CellRowError  #56 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionUseError  #56 (line in Coconut source)
from prelude.Hasql.Errors import DeserializationCellError  #56 (line in Coconut source)
from prelude.Hasql.Errors import LocalConnectionError  #56 (line in Coconut source)
from prelude.Hasql.Errors import MissingTypesSessionError  #56 (line in Coconut source)
from prelude.Hasql.Errors import RefinementRowError  #56 (line in Coconut source)
from prelude.Hasql.Errors import RowStatementError  #56 (line in Coconut source)
from prelude.Hasql.Errors import ScriptSessionError  #56 (line in Coconut source)
from prelude.Hasql.Errors import ServerConnectionError  #56 (line in Coconut source)
from prelude.Hasql.Errors import ServerError  #56 (line in Coconut source)
from prelude.Hasql.Errors import ServerStatementError  #56 (line in Coconut source)
from prelude.Hasql.Errors import SessionUseError  #56 (line in Coconut source)
from prelude.Hasql.Errors import StatementSessionError  #56 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedColumnCountStatementError  #56 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedColumnTypeStatementError  #56 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedNullCellError  #56 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedRowCountStatementError  #56 (line in Coconut source)
from prelude.Hasql.Errors import VersionTooOldAcquireError  #56 (line in Coconut source)
from prelude.Hasql.Errors import toDetailedText  #56 (line in Coconut source)
from prelude.Hasql.Errors import toDetails  #56 (line in Coconut source)
from prelude.Hasql.Errors import toMessage  #56 (line in Coconut source)
from prelude.Hasql.Errors import toSqlState  #56 (line in Coconut source)
from prelude.Hasql.Interpolate import AsJsonb  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import CompositeValue  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import Json  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import OneColumn  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import OneRow  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import RowsAffected  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import decodeComposite  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import interp  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import interpFoldl  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import sql  #80 (line in Coconut source)
from prelude.Hasql.Interpolate import toTable  #80 (line in Coconut source)
from prelude.Hasql.Pool import Config  #93 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import Read_  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import ReadCommitted  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import RepeatableRead  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import Serializable  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import Write  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import transaction  #94 (line in Coconut source)
from prelude.Hasql.Transaction.Sessions import transactionNoRetry  #94 (line in Coconut source)
from prelude.System.Timeout import timeout  #103 (line in Coconut source)
from prelude.tests.helpers import raised  #104 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #105 (line in Coconut source)
from prelude.tests.postgres_server import needs_postgres  #105 (line in Coconut source)


# Errors:


_SERVER = ServerError("42P01", "relation does not exist", nothing, nothing, nothing)  #111 (line in Coconut source)

_NO_ROW = UnexpectedRowCountStatementError(1, 1, 0)  #113 (line in Coconut source)


def test_errors():  #116 (line in Coconut source)
    full = ServerError(  #117 (line in Coconut source)
        "42P01",  #118 (line in Coconut source)
        'relation "users" does not exist',  #119 (line in Coconut source)
        Just("The relation users does not exist."),  #120 (line in Coconut source)
        Just("Check your table name."),  #121 (line in Coconut source)
        Just(15))  #122 (line in Coconut source)
    failed = StatementSessionError(  #124 (line in Coconut source)
        3, 1, "SELECT $1, $2", ["42", "x"], True, ServerStatementError(_SERVER))  #125 (line in Coconut source)
    cell = CellRowError(3, 1043, DeserializationCellError("invalid format"))  #127 (line in Coconut source)
    cases: T.List[T.Any] = [(  #128 (line in Coconut source)
            Errors.ConnectionAcquireError("timeout"),  #130 (line in Coconut source)
            "Failed to establish a connection to the database",  #131 (line in Coconut source)
            [("reason", "timeout"),]), (  #132 (line in Coconut source)
            Errors.ConnectionPasswordRequiredAcquireError("none"),  #135 (line in Coconut source)
            "The server demanded a password and none was available",  #136 (line in Coconut source)
            [("reason", "none"),]), (  #137 (line in Coconut source)
            VersionTooOldAcquireError(8, 1, 5),  #140 (line in Coconut source)
            "Server version is too old",  #141 (line in Coconut source)
            [("version", "8.1.5"), ("minimumVersion", "9.0.0")]),  #142 (line in Coconut source)
        (full, "Server error", [  #144 (line in Coconut source)
            ("code", "42P01"),  #145 (line in Coconut source)
            ("message", 'relation "users" does not exist'),  #146 (line in Coconut source)
            ("detail", "The relation users does not exist."),  #147 (line in Coconut source)
            ("hint", "Check your table name."),  #148 (line in Coconut source)
            ("position", "15")]),  #149 (line in Coconut source)
        (UnexpectedNullCellError(), "Unexpected null value", []), (  #151 (line in Coconut source)
            cell,  #153 (line in Coconut source)
            "Failed to deserialize cell",  #154 (line in Coconut source)
            [("columnIndex", "3"), ("oid", "1043"), ("reason", "invalid format")]), (  #155 (line in Coconut source)
            RefinementRowError("age must be positive"),  #158 (line in Coconut source)
            "Refinement error",  #159 (line in Coconut source)
            [("reason", "age must be positive"),]), (  #160 (line in Coconut source)
            _NO_ROW,  #163 (line in Coconut source)
            "Unexpected number of rows",  #164 (line in Coconut source)
            [("expectedMin", "1"), ("expectedMax", "1"), ("actual", "0")]),  #165 (line in Coconut source)
        (UnexpectedColumnTypeStatementError(2, 23, 1043), "Unexpected column type", [  #167 (line in Coconut source)
            ("columnIndex", "2"), ("expectedOid", "23"), ("actualOid", "1043")]),  #168 (line in Coconut source)
        (failed, "Server error", [  #170 (line in Coconut source)
            ("totalStatements", "3"),  #171 (line in Coconut source)
            ("statementIndex", "1"),  #172 (line in Coconut source)
            ("sql", "SELECT $1, $2"),  #173 (line in Coconut source)
            ("parameters", "42, x"),  #174 (line in Coconut source)
            ("prepared", "true"),  #175 (line in Coconut source)
            ("code", "42P01"),  #176 (line in Coconut source)
            ("message", "relation does not exist")]),  #177 (line in Coconut source)
        (LocalConnectionError("lost"), "Connection error", [("reason", "lost"),]), (  #179 (line in Coconut source)
            ConnectionUseError(ServerConnectionError(_SERVER)),  #181 (line in Coconut source)
            "Server error",  #182 (line in Coconut source)
            [("code", "42P01"), ("message", "relation does not exist")])]  #183 (line in Coconut source)
    assert [(toMessage(err), list(toDetails(err))) for err, _, _ in cases] == [  #186 (line in Coconut source)
        (message, details) for _, message, details in cases]  #187 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        toMessage(MissingTypesSessionError(_coconut.frozenset([(Just("public"), "a"), (nothing, "b")])))  #190 (line in Coconut source)
        == "Types not found in database")  #191 (line in Coconut source)



def test_error_codes():  #195 (line in Coconut source)
    with_code: T.List[T.Any] = [  #196 (line in Coconut source)
        _SERVER,  #197 (line in Coconut source)
        ServerStatementError(_SERVER),  #198 (line in Coconut source)
        ScriptSessionError("drop table users", _SERVER),  #199 (line in Coconut source)
        SessionUseError(ScriptSessionError("drop table users", _SERVER)),  #200 (line in Coconut source)
        ConnectionUseError(ServerConnectionError(_SERVER)),  #201 (line in Coconut source)
        Errors.InitializationServerErrorAcquireError(_SERVER)]  #202 (line in Coconut source)
    without: T.List[T.Any] = [  #204 (line in Coconut source)
        _NO_ROW,  #205 (line in Coconut source)
        StatementSessionError(1, 0, "SELECT 1", [], True, _NO_ROW),  #206 (line in Coconut source)
        RowStatementError(3, CellRowError(1, 23, UnexpectedNullCellError())),  #207 (line in Coconut source)
        ConnectionUseError(LocalConnectionError("lost")),  #208 (line in Coconut source)
        MissingTypesSessionError(_coconut.frozenset([(nothing, "b")]))]  #209 (line in Coconut source)
    assert [*map(toSqlState, with_code),] == [Just("42P01") for _ in with_code]  #211 (line in Coconut source)
    assert [*map(toSqlState, without),] == [nothing for _ in without]  #212 (line in Coconut source)



def test_detailed_text():  #215 (line in Coconut source)
    assert toDetailedText(StatementSessionError(1, 0, "SELECT * FROM users", [], True, _NO_ROW)) == (  #216 (line in Coconut source)
        "Unexpected number of rows\n"  #217 (line in Coconut source)
        + "  totalStatements: 1\n"  #218 (line in Coconut source)
        + "  statementIndex: 0\n"  #219 (line in Coconut source)
        + "  sql: SELECT * FROM users\n"  #220 (line in Coconut source)
        + "  parameters:\n"  #221 (line in Coconut source)
        + "  prepared: true\n"  #222 (line in Coconut source)
        + "  expectedMin: 1\n"  #223 (line in Coconut source)
        + "  expectedMax: 1\n"  #224 (line in Coconut source)
        + "  actual: 0")  #225 (line in Coconut source)
    assert toDetailedText(  #227 (line in Coconut source)
        ServerError(  #228 (line in Coconut source)
            "42601",  #229 (line in Coconut source)
            "syntax error",  #230 (line in Coconut source)
            Just("Line 1: syntax error\nLine 2: near x"),  #231 (line in Coconut source)
            nothing,  #232 (line in Coconut source)
            nothing)  #233 (line in Coconut source)
        ) == (  #235 (line in Coconut source)
        "Server error\n  code: 42601\n  message: syntax error\n  detail:\n"  #236 (line in Coconut source)
        + "    Line 1: syntax error\n    Line 2: near x")  #237 (line in Coconut source)


# Without a server:



def test_settings():  #244 (line in Coconut source)
    settings = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #245 (line in Coconut source)
        Settings.connectionString("postgresql://me:secret@one:1/app?sslmode=disable"),  #246 (line in Coconut source)
        Settings.hostAndPort("two", 2)),  #247 (line in Coconut source)
        Settings.dbname("it's")),  #248 (line in Coconut source)
        Settings.noPreparedStatements(True)))  #249 (line in Coconut source)
    assert settings == Settings.Settings(  #251 (line in Coconut source)
        (("one", "1"), ("two", "2")),  #252 (line in Coconut source)
            _coconut_frozendict({"user": "me", "password": "secret", "sslmode": "disable", "dbname": "it's",  #254 (line in Coconut source)
            "no_prepared_statements": "true"}))  #255 (line in Coconut source)
    assert Settings._conninfo(settings) == (  #258 (line in Coconut source)
        r"user='me' password='secret' dbname='it\'s' sslmode='disable' host='one,two' port='1,2'")  #259 (line in Coconut source)
    assert not Settings._prepares(settings)  #261 (line in Coconut source)
    assert Settings._prepares(Settings.host("a"))  #262 (line in Coconut source)
    assert Settings.connectionString("nonsense") == Settings.Settings()  #263 (line in Coconut source)



def test_snippets():  #266 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def substring(text: str, start: Maybe[int], size: Maybe[int]) -> Snippet.Snippet:  #267 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([  #268 (line in Coconut source)
            Snippet.sql("select substring("),  #269 (line in Coconut source)
            Snippet.param(text),  #270 (line in Coconut source)
            *((_coconut_op_U3c_U3e)(Snippet.sql(" from "), Snippet.param(Int32(x))) for x in start),  #271 (line in Coconut source)
            *((_coconut_op_U3c_U3e)(Snippet.sql(" for "), Snippet.param(Int32(x))) for x in size),  #272 (line in Coconut source)
            Snippet.sql(")")])  #273 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(substring, None, lambda: {"str": lambda: str, "Maybe": lambda: Maybe, "int": lambda: int, "Snippet": lambda: Snippet})  #267 (line in Coconut source)


    assert [  #276 (line in Coconut source)
        Snippet.toSql(substring("x", start, size)) for start, size in [  #277 (line in Coconut source)
            (Just(1), Just(2)), (nothing, Just(2)), (nothing, nothing)]  #278 (line in Coconut source)
        ] == [  #280 (line in Coconut source)
        "select substring($1 from $2 for $3)",  #281 (line in Coconut source)
        "select substring($1 for $2)",  #282 (line in Coconut source)
        "select substring($1)"]  #283 (line in Coconut source)



def test_interpolated_sql():  #287 (line in Coconut source)
    cases = [  #288 (line in Coconut source)
        ("""
      content -- trailing comment
      hello /* / comment * */ world
      /* comment
      blerg /* nested comment */
      */ end
    """, " content hello world end "),  #295 (line in Coconut source)
        ("select 1 \n -- comment\n\n\n", "select 1 "),  #296 (line in Coconut source)
        ("\n      select 1\n      /* comment\n      blerg\n      */\n\n    ", " select 1 "),  #297 (line in Coconut source)
        ("select 1   ", "select 1 "),  #298 (line in Coconut source)
        ("   select  1", " select 1"),  #299 (line in Coconut source)
        ("'#{bonk}' '^{z''onk}' \"#{k\"\"onk}\" $tag$#{k}  $tag$ E'a  \\' -- '", None),  #300 (line in Coconut source)
        ("$$ ' $$ a$1", None),  #301 (line in Coconut source)
        ("#{x} + #{2}::int8[] >= #{x}", "$1 + $2::int8[] >= $3"),  #302 (line in Coconut source)
        ("x ^{piece} ^{piece} #{x}", "x a = $1 a = $2 $3")]  #303 (line in Coconut source)
    piece = sql("a = #{y}", y="why")  #305 (line in Coconut source)
    assert [Snippet.toSql(sql(text, x=5, piece=piece)) for text, _ in cases] == [  #306 (line in Coconut source)
        (text if expected is None else expected) for text, expected in cases]  #307 (line in Coconut source)
    assert Snippet.toSql((_coconut_op_U3c_U3e)(sql("  select  "), sql("  1  "))) == " select  1 "  #309 (line in Coconut source)
    assert "in scope" in str(raised(lambda: sql("#{nothing_like_it}")))  #310 (line in Coconut source)
    assert "end" in str(raised(lambda: sql("/* /* */")))  #311 (line in Coconut source)


# With one:



@pytest.fixture(scope="module")  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
def server() -> T.Any:  #318 (line in Coconut source)
    with PostgresServer() as running:  #319 (line in Coconut source)
        yield running  #320 (line in Coconut source)



@_coconut_tco  #323 (line in Coconut source)
def _settings(server: T.Any) -> Settings.Settings:  #323 (line in Coconut source)
    return _coconut_tail_call_of(Settings.connectionString)(  #323 (line in Coconut source)
        server.connstr)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #323 (line in Coconut source)


@pytest.fixture  #328 (line in Coconut source)
@_coconut_lazy_annotated  #329 (line in Coconut source)
def conn(server: T.Any) -> T.Any:  #329 (line in Coconut source)
    connection = unIO(Connection.acquire(_settings(server)))  #330 (line in Coconut source)
    assert (isinstance)(connection, Right), connection  #331 (line in Coconut source)
    yield connection.x  #332 (line in Coconut source)
    unIO(Connection.release(connection.x))  #333 (line in Coconut source)



@pytest.fixture  #336 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
def unprepared(server: T.Any) -> T.Any:  #337 (line in Coconut source)
    """A connection that prepares nothing."""  #338 (line in Coconut source)
    connection = unIO(  #339 (line in Coconut source)
        Connection.acquire((_coconut_op_U3c_U3e)(_settings(server), Settings.noPreparedStatements(True))))  #340 (line in Coconut source)
    yield T.cast(T.Any, connection).x  #342 (line in Coconut source)
    unIO(Connection.release(T.cast(T.Any, connection).x))  #343 (line in Coconut source)



@_coconut_tco  #346 (line in Coconut source)
def _use(conn: T.Any, session: T.Any) -> T.Any:  #346 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Connection.use(conn, session))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_use)  #346 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _required(value: T.Any) -> T.Any:  #349 (line in Coconut source)
    return _coconut_tail_call_of(D.column)(D.nonNullable(value))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #349 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _one(value: T.Any) -> T.Any:  #352 (line in Coconut source)
    return _coconut_tail_call_of(D.singleRow)(_required(value))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #352 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _param(value: T.Any) -> T.Any:  #355 (line in Coconut source)
    return _coconut_tail_call_of(E.param)(E.nonNullable(value))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #355 (line in Coconut source)


_add = Statement.preparable(  #358 (line in Coconut source)
    "select $1 + $2", (_coconut_op_U3c_U3e)(  #359 (line in Coconut source)
    contramap(_coconut.operator.itemgetter((0)), _param(E.int8)), contramap(_coconut.operator.itemgetter((1)), _param(E.int8))),  #360 (line in Coconut source)
    _one(D.int8))  #361 (line in Coconut source)

_series = Statement.preparable(  #364 (line in Coconut source)
    "select generate_series($1, $2)", (_coconut_op_U3c_U3e)(  #365 (line in Coconut source)
    contramap(_coconut.operator.itemgetter((0)), _param(E.int8)), contramap(_coconut.operator.itemgetter((1)), _param(E.int8))),  #366 (line in Coconut source)
    D.rowList(_required(D.int8)))  #367 (line in Coconut source)

_broken = Statement.preparable("selec $1", _param(E.int8), D.noResult)  #370 (line in Coconut source)

_wrong_decoder = Statement.preparable("select $1", _param(E.int8), _one(D.uuid))  #372 (line in Coconut source)

_one_int = Statement.preparable("select 1 :: int8", E.noParams, _one(D.int8))  #374 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def _with_sql(statement: T.Any, text: str) -> T.Any:  #377 (line in Coconut source)
    return _coconut_tail_call_of(statement._replace)(sql=text)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_sql)  #377 (line in Coconut source)


def _statement_problem(result: T.Any) -> T.Any:  #380 (line in Coconut source)
    """What went wrong with a statement."""  #381 (line in Coconut source)
    return result.x.err.err  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statement_problem)  #380 (line in Coconut source)


@needs_postgres  #385 (line in Coconut source)
@_coconut_lazy_annotated  #386 (line in Coconut source)
def test_statements(conn: T.Any):  #386 (line in Coconut source)
    assert _use(conn, Session.statement((1, 2), _add)) == Right(3)  #387 (line in Coconut source)
    assert _use(conn, Session.statement((0, 2), _series)) == Right([0, 1, 2])  #388 (line in Coconut source)
    fold = D.foldlRows((_coconut_minus), 10, _required(D.int8))  #389 (line in Coconut source)
    right = D.foldrRows((_coconut_minus), 10, _required(D.int8))  #390 (line in Coconut source)
    assert (  #391 (line in Coconut source)
        _use(conn, Session.statement((1, 3), _series._replace(decoder=fold))) == Right(4))  #392 (line in Coconut source)
    assert (  #394 (line in Coconut source)
        _use(conn, Session.statement((1, 3), _series._replace(decoder=right)))  #395 (line in Coconut source)
        == Right(1 - (2 - (3 - 10))))  #396 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        _use(  #399 (line in Coconut source)
            conn,  #400 (line in Coconut source)
            Session.statement(  #401 (line in Coconut source)
                (1, 0), _series._replace(decoder=D.rowMaybe(_required(D.int8)))))  #402 (line in Coconut source)
        == Right(nothing))  #405 (line in Coconut source)
    assert _use(conn, Session.statement((), Statement.preparable(  #407 (line in Coconut source)
        "create table affected as select * from generate_series(1, 7)",  #408 (line in Coconut source)
        E.noParams,  #409 (line in Coconut source)
        D.rowsAffected  #410 (line in Coconut source)
        ))) == Right(7)  #411 (line in Coconut source)



@needs_postgres  #414 (line in Coconut source)
@_coconut_lazy_annotated  #415 (line in Coconut source)
def test_errors_of_statements(conn: T.Any, unprepared: T.Any):  #415 (line in Coconut source)
    both = liftA2((_coconut_comma_op), _required(D.int8), _required(D.int8))  #416 (line in Coconut source)
    cases: T.List[T.Any] = [  #417 (line in Coconut source)
        ("select 1, 2", _one(D.int8), UnexpectedColumnCountStatementError(1, 2)),  #418 (line in Coconut source)
        ("select 1", D.singleRow(both), UnexpectedColumnCountStatementError(2, 1)), (  #419 (line in Coconut source)
            "select 1::int8, 'text'::text",  #421 (line in Coconut source)
            D.singleRow(both),  #422 (line in Coconut source)
            UnexpectedColumnTypeStatementError(1, 20, 25)), (  #423 (line in Coconut source)
            "select 1::int8, 'text'::text",  #426 (line in Coconut source)
            D.rowMaybe(both),  #427 (line in Coconut source)
            UnexpectedColumnTypeStatementError(1, 20, 25)), (  #428 (line in Coconut source)
            "select int8 '1', text 'text'",  #431 (line in Coconut source)
            D.rowVector(both),  #432 (line in Coconut source)
            UnexpectedColumnTypeStatementError(1, 20, 25)), (  #433 (line in Coconut source)
            "select 1::int8",  #436 (line in Coconut source)
            _one(D.vectorArray(D.nonNullable(D.int8))),  #437 (line in Coconut source)
            UnexpectedColumnTypeStatementError(0, 1016, 20)), (  #438 (line in Coconut source)
            "select array[1::int8]",  #441 (line in Coconut source)
            _one(D.int8),  #442 (line in Coconut source)
            UnexpectedColumnTypeStatementError(0, 20, 1016)), (  #443 (line in Coconut source)
            "select null::int8",  #446 (line in Coconut source)
            _one(D.int8),  #447 (line in Coconut source)
            RowStatementError(0, CellRowError(0, 20, UnexpectedNullCellError()))), (  #448 (line in Coconut source)
            "select 1::int8 where false",  #451 (line in Coconut source)
            _one(D.int8),  #452 (line in Coconut source)
            UnexpectedRowCountStatementError(1, 1, 0)), (  #453 (line in Coconut source)
            "select generate_series(1, 3)::int8",  #456 (line in Coconut source)
            D.rowMaybe(_required(D.int8)),  #457 (line in Coconut source)
            UnexpectedRowCountStatementError(1, 1, 3)),  #458 (line in Coconut source)
        ("select 1::int8", _one(D.refine(lambda _: Left("no"), D.int8)), RowStatementError(  #460 (line in Coconut source)
            0, CellRowError(0, 20, DeserializationCellError("no")))),  #461 (line in Coconut source)
        ("-", D.noResult, ServerStatementError(  #463 (line in Coconut source)
            ServerError(  #464 (line in Coconut source)
                "42601", 'syntax error at or near "-"', nothing, nothing, Just(1))))]  #465 (line in Coconut source)

    def check(connection: T.Any, prepared: bool, run: T.Any) -> None:  #470 (line in Coconut source)
        results = [  #471 (line in Coconut source)
            _use(connection, run(Statement.Statement(text, E.noParams, decoder, True)))  #472 (line in Coconut source)
            for text, decoder, _ in cases]  #473 (line in Coconut source)
        assert results == [  #475 (line in Coconut source)
            Left(SessionUseError(StatementSessionError(1, 0, text, [], prepared, err)))  #476 (line in Coconut source)
            for text, _, err in cases]  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #470 (line in Coconut source)


    check(conn, True, _coconut_partial(Session.statement, ()))  #480 (line in Coconut source)
    check(conn, True, _coconut_base_compose(_coconut_partial(Pipeline.statement, ()), (Session.pipeline, 0, False)))  #481 (line in Coconut source)
    check(unprepared, False, _coconut_partial(Session.statement, ()))  #482 (line in Coconut source)
    # the connection still works
    assert _use(conn, Session.statement((1, 2), _add)) == Right(3)  #484 (line in Coconut source)



@needs_postgres  #487 (line in Coconut source)
@_coconut_lazy_annotated  #488 (line in Coconut source)
def test_catching(conn: T.Any):  #488 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    def then_one(session: T.Any) -> T.Any:  #489 (line in Coconut source)
        return _coconut_tail_call_of(catchError(session, lambda _: pure(nothing)).__bind__)(  #490 (line in Coconut source)
            lambda _: Session.statement((), _one_int))  #491 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(then_one, None, lambda: {"T": lambda: T})  #489 (line in Coconut source)


    assert _use(conn, then_one(Session.statement(0, _broken))) == Right(1)  #494 (line in Coconut source)
    assert _use(conn, then_one(Session.script("select 1/0"))) == Right(1)  #495 (line in Coconut source)
    assert (  #496 (line in Coconut source)
        _use(  #497 (line in Coconut source)
            conn,  #498 (line in Coconut source)
            then_one(Session.Session.__throwError__(ScriptSessionError("", _SERVER))))  #499 (line in Coconut source)
        == Right(1))  #501 (line in Coconut source)
    assert (  #503 (line in Coconut source)
        _use(  #504 (line in Coconut source)
            conn, catchError(Session.script("select 1/0"), lambda err: pure(toSqlState(err))))  #505 (line in Coconut source)
        == Right(Just("22012")))  #507 (line in Coconut source)
    # …but not an error of the connection
    too_many = Statement.unpreparable(  #510 (line in Coconut source)
        "select 1",  #511 (line in Coconut source)
        mconcat([contramap(const(0), _param(E.int8)) for _ in range(65536)]),  #512 (line in Coconut source)
        D.noResult)  #513 (line in Coconut source)
    assert (  #515 (line in Coconut source)
        (isinstance)(  #517 (line in Coconut source)
        _use(conn, then_one(Session.statement((), too_many))).x,  #516 (line in Coconut source)
        ConnectionUseError))  #517 (line in Coconut source)
    assert (isinstance)(_use(conn, Session.script("select 1")).x, ConnectionUseError)  #519 (line in Coconut source)



@_coconut_tco  #522 (line in Coconut source)
def _pipeline_of(*parts: T.Any) -> T.Any:  #522 (line in Coconut source)
    if TYPE_CHECKING:  #523 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Pipeline.statement(params, statement)) for [params, statement] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #524 (line in Coconut source)
    else:  #523 (line in Coconut source)
        @_coconut_tco  #523 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #523 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_match_set_name_params = _coconut.unmatched  #523 (line in Coconut source)
                _coconut_match_set_name_statement = _coconut.unmatched  #523 (line in Coconut source)
                params = _coconut.unmatched  #524 (line in Coconut source)
                statement = _coconut.unmatched  #524 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #523 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, statement))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #523 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #523 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, statement))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_match_temp_0[0]  #523 (line in Coconut source)
            _coconut_match_set_name_statement = _coconut_match_temp_0[1]  #523 (line in Coconut source)
            if _coconut_match_kwargs:  #523 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((params, statement))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
            params = _coconut_match_set_name_params  #523 (line in Coconut source)
            statement = _coconut_match_set_name_statement  #523 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #523 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((params, statement))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #523 (line in Coconut source)
            return _coconut_tail_call_of(Pipeline.statement)(params, statement)  #524 (line in Coconut source)

    return _coconut_tail_call_of(Session.pipeline)(traverse(  #523 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(Pipeline.statement(params, statement)) for [params, statement] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(parts)))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pipeline_of)  #522 (line in Coconut source)


@needs_postgres  #528 (line in Coconut source)
@_coconut_lazy_annotated  #529 (line in Coconut source)
def test_pipelines(conn: T.Any, unprepared: T.Any):  #529 (line in Coconut source)
    series = ((0, 2), _series)  #530 (line in Coconut source)
    setting = Statement.preparable(  #531 (line in Coconut source)
        "select set_config('hasql.test', $1, false)",  #532 (line in Coconut source)
        _param(E.text),  #533 (line in Coconut source)
        D.singleRow(_required(D.text)))  #534 (line in Coconut source)
    current = Statement.preparable(  #536 (line in Coconut source)
        "select current_setting('hasql.test', true)",  #537 (line in Coconut source)
        E.noParams,  #538 (line in Coconut source)
        D.singleRow(D.column(D.nullable(D.text))))  #539 (line in Coconut source)

    def check(connection: T.Any) -> None:  #542 (line in Coconut source)
        assert _use(connection, _pipeline_of(series, series)) == Right(  #543 (line in Coconut source)
            [[0, 1, 2], [0, 1, 2]])  #544 (line in Coconut source)
        failed = _use(  #546 (line in Coconut source)
            connection,  #547 (line in Coconut source)
            _pipeline_of(("before", setting), (0, _broken), ("after", setting)))  #548 (line in Coconut source)
        assert failed.x.err[:2] == (3, 1)  #550 (line in Coconut source)
        assert (isinstance)(_statement_problem(failed), ServerStatementError)  #551 (line in Coconut source)
        # (the server takes back what was before it)
        assert _use(connection, Session.statement((), current)).x in (nothing, Just(""))  #553 (line in Coconut source)
        misread = _use(  #554 (line in Coconut source)
            connection,  #555 (line in Coconut source)
            _pipeline_of(("before", setting), (0, _wrong_decoder), ("after", setting)))  #556 (line in Coconut source)
        assert _statement_problem(misread) == UnexpectedColumnTypeStatementError(  #558 (line in Coconut source)
            0, 2950, 20)  #559 (line in Coconut source)
        assert _use(connection, Session.statement((), current)) == Right(Just("after"))  #561 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"T": lambda: T})  #542 (line in Coconut source)


    check(conn)  #563 (line in Coconut source)
    check(unprepared)  #564 (line in Coconut source)
    assert _use(conn, Session.pipeline(pure(5))) == Right(5)  #565 (line in Coconut source)



@needs_postgres  #568 (line in Coconut source)
@_coconut_lazy_annotated  #569 (line in Coconut source)
def test_long_pipelines(conn: T.Any):  #569 (line in Coconut source)
    assert _use(conn, _pipeline_of(*(((n, n), _add) for n in range(2000)))) == Right(  #570 (line in Coconut source)
        [2 * n for n in range(2000)])  #571 (line in Coconut source)
    # more in both directions than any buffer has room for
    echo = Statement.preparable("select $1", _param(E.text), _one(D.text))  #574 (line in Coconut source)
    texts = [str(n) * 50000 for n in range(200)]  #575 (line in Coconut source)
    assert _use(conn, _pipeline_of(*((text, echo) for text in texts))) == Right(texts)  #576 (line in Coconut source)



@needs_postgres  #579 (line in Coconut source)
@_coconut_lazy_annotated  #580 (line in Coconut source)
def test_prepared_statements(conn: T.Any, unprepared: T.Any):  #580 (line in Coconut source)
    names = Statement.unpreparable(  #581 (line in Coconut source)
        "select name from pg_prepared_statements where statement like '%+%' and not statement like '%name%'",  #582 (line in Coconut source)
        E.noParams,  #583 (line in Coconut source)
        D.rowList(_required(D._named(nothing, "name", D._Binary.text_strict))))  #584 (line in Coconut source)

    @_coconut_tco  #587 (line in Coconut source)
    def session() -> T.Any:  #587 (line in Coconut source)
        return _coconut_tail_call_of(mapM_(lambda _: Session.statement((1, 2), _add), range(3)).__bind__)(  #587 (line in Coconut source)
            lambda _: Session.statement((), names._replace(  #588 (line in Coconut source)
                decoder=D.rowList(_required(D.text)),  #589 (line in Coconut source)
                sql=names.sql.replace("select name", "select name::text"))))  #590 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(session, None, lambda: {"T": lambda: T})  #587 (line in Coconut source)


    prepared = _use(conn, session()).x  #594 (line in Coconut source)
    assert len(prepared) == 1  #595 (line in Coconut source)
    assert prepared[0].startswith("hasql_")  #596 (line in Coconut source)
    assert _use(unprepared, session()) == Right([])  #597 (line in Coconut source)



@needs_postgres  #600 (line in Coconut source)
@_coconut_lazy_annotated  #601 (line in Coconut source)
def test_using_connections(server: T.Any):  #601 (line in Coconut source)
    conn = T.cast(T.Any, unIO(Connection.acquire(_settings(server)))).x  #602 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: _use(conn, Session.script("select 1").__bind__(  #603 (line in Coconut source)
        lambda _: Session.Session.__liftIO__(throwIO(ValueError("mine")))))),  #604 (line in Coconut source)
        ValueError)  #605 (line in Coconut source)
    gone = Left(  #606 (line in Coconut source)
        ConnectionUseError(LocalConnectionError("The connection is no longer available")))  #607 (line in Coconut source)
    assert [_use(conn, Session.script("select 1")) for _ in range(3)] == [  #609 (line in Coconut source)
        gone,  #610 (line in Coconut source)
        gone,  #611 (line in Coconut source)
        gone]  #612 (line in Coconut source)
    unIO(Connection.release(conn))  #614 (line in Coconut source)
    unIO(Connection.release(conn))  #615 (line in Coconut source)
    # a session that takes too long
    slow = T.cast(T.Any, unIO(Connection.acquire(_settings(server)))).x  #617 (line in Coconut source)
    sleep = Statement.preparable("select pg_sleep($1)", _param(E.float8), D.noResult)  #618 (line in Coconut source)
    assert (  #619 (line in Coconut source)
        unIO(timeout(50000, Connection.use(slow, Session.statement(20, sleep))))  #620 (line in Coconut source)
        == nothing)  #621 (line in Coconut source)
    assert _use(slow, Session.script("select 1")) == gone  #623 (line in Coconut source)
    nobody = unIO(  #624 (line in Coconut source)
        Connection.acquire((_coconut_op_U3c_U3e)(  #625 (line in Coconut source)
            Settings.hostAndPort("127.0.0.1", server.port), Settings.user("scram"))))  #626 (line in Coconut source)
    assert (isinstance)(nobody.x, Errors.ConnectionPasswordRequiredAcquireError)  #629 (line in Coconut source)
    nowhere = unIO(Connection.acquire(Settings.hostAndPort("127.0.0.1", 1)))  #630 (line in Coconut source)
    assert (isinstance)(nowhere.x, Errors.ConnectionAcquireError)  #631 (line in Coconut source)



@needs_postgres  #634 (line in Coconut source)
@_coconut_lazy_annotated  #635 (line in Coconut source)
def test_lost_connections(conn: T.Any):  #635 (line in Coconut source)
    lost = _use(conn, Session.script("select pg_terminate_backend(pg_backend_pid())"))  #636 (line in Coconut source)
    assert toSqlState(lost.x) == Just("57P01")  #637 (line in Coconut source)
    assert (isinstance)(lost.x, ConnectionUseError)  #638 (line in Coconut source)



@needs_postgres  #641 (line in Coconut source)
@_coconut_lazy_annotated  #642 (line in Coconut source)
def test_custom_types(conn: T.Any):  #642 (line in Coconut source)
    _use(conn, Session.script("""
        create extension if not exists citext;
        create extension if not exists hstore;
        create schema if not exists other;
        create type mood as enum ('sad', 'ok');
        create type other.mood as enum ('fine');
        create type point3 as (x int4, y int4, mood mood);
        create domain positive as int4 check (value > 0);
    """))  #651 (line in Coconut source)

    def check(encoder: T.Any, decoder: T.Any, text: str, x: T.Any) -> None:  #653 (line in Coconut source)
        assert _use(conn, Session.statement(x, Statement.preparable(  #654 (line in Coconut source)
            f"select $1, {text}, $1 = {text}", _param(encoder),  #655 (line in Coconut source)
            D.singleRow(  #656 (line in Coconut source)
                liftA2(  #657 (line in Coconut source)
                    (_coconut_comma_op),  #658 (line in Coconut source)
                    liftA2((_coconut_comma_op), _required(decoder), _required(decoder)),  #659 (line in Coconut source)
                    _required(D.bool)))  #660 (line in Coconut source)
            ))) == Right(((x, x), True))  #663 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"T": lambda: T, "str": lambda: str})  #653 (line in Coconut source)


    mood = (E.enum(nothing, "mood", str), D.enum(nothing, "mood", Just))  #665 (line in Coconut source)
    check(*mood, "'ok'::mood", "ok")  #666 (line in Coconut source)
    check(  #667 (line in Coconut source)
        E.enum(Just("other"), "mood", str),  #668 (line in Coconut source)
        D.enum(Just("other"), "mood", Just),  #669 (line in Coconut source)
        "'fine'::other.mood",  #670 (line in Coconut source)
        "fine")  #671 (line in Coconut source)
    check(  #673 (line in Coconut source)
        E.foldableArray(E.nonNullable(mood[0])),  #674 (line in Coconut source)
        D.listArray(D.nonNullable(mood[1])),  #675 (line in Coconut source)
        "'{ok,sad}'::mood[]",  #676 (line in Coconut source)
        ["ok", "sad"])  #677 (line in Coconut source)
    check(E.citext, D.citext, "'aBc'::citext", "aBc")  #679 (line in Coconut source)
    check(  #680 (line in Coconut source)
        E.hstore,  #681 (line in Coconut source)
        D.hstore(dict),  #682 (line in Coconut source)
        "'a=>1,b=>NULL'::hstore",  #683 (line in Coconut source)
        {"a": Just("1"), "b": nothing})  #684 (line in Coconut source)
    fields = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #686 (line in Coconut source)
        contramap(((lambda _coconut_obj: _coconut_obj[0][0]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (0)))), E.field(E.nonNullable(E.int4))),  #687 (line in Coconut source)
        contramap(((lambda _coconut_obj: _coconut_obj[0][1]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (1)))), E.field(E.nullable(E.int4)))),  #688 (line in Coconut source)
        contramap(_coconut.operator.itemgetter((1)), E.field(E.nonNullable(mood[0])))))  #689 (line in Coconut source)
    reading = liftA2(  #691 (line in Coconut source)
        (_coconut_comma_op),  #692 (line in Coconut source)
        liftA2((_coconut_comma_op), D.field(D.nonNullable(D.int4)), D.field(D.nullable(D.int4))),  #693 (line in Coconut source)
        D.field(D.nonNullable(mood[1])))  #694 (line in Coconut source)
    check(  #696 (line in Coconut source)
        E.composite(nothing, "point3", fields),  #697 (line in Coconut source)
        D.composite(nothing, "point3", reading),  #698 (line in Coconut source)
        "row(1, null, 'ok')::point3",  #699 (line in Coconut source)
        ((1, nothing), "ok"))  #700 (line in Coconut source)
    missing = _use(conn, Session.statement("x", Statement.preparable(  #702 (line in Coconut source)
        "select $1", _param(E.enum(nothing, "nope", str)), D.noResult)))  #703 (line in Coconut source)
    assert missing == Left(  #705 (line in Coconut source)
        SessionUseError(MissingTypesSessionError(_coconut.frozenset([(nothing, "nope")]))))  #706 (line in Coconut source)
    unread = _use(conn, Session.statement((), Statement.preparable(  #708 (line in Coconut source)
        "select 'sad'::mood", E.noParams, _one(D.enum(nothing, "mood", lambda x: nothing)))))  #709 (line in Coconut source)
    assert (isinstance)(unread, Left)  #711 (line in Coconut source)
    assert _use(conn, Session.statement((), Statement.preparable(  #712 (line in Coconut source)
        "select row(1, 'a'::text)", E.noParams,  #713 (line in Coconut source)
        _one(  #714 (line in Coconut source)
            D.record(  #715 (line in Coconut source)
                liftA2(  #716 (line in Coconut source)
                    (_coconut_comma_op), D.field(D.nonNullable(D.int4)), D.field(D.nonNullable(D.text)))))  #717 (line in Coconut source)
        ))) == Right((1, "a"))  #721 (line in Coconut source)



@needs_postgres  #724 (line in Coconut source)
@_coconut_lazy_annotated  #725 (line in Coconut source)
def test_values(conn: T.Any):  #725 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    def back(x: T.Any, tp: T.Any) -> T.Any:  #726 (line in Coconut source)
        return _coconut_tail_call_of(_use)(  #727 (line in Coconut source)
            conn,  #728 (line in Coconut source)
            Session.statement(  #729 (line in Coconut source)
                (), interp(False, sql("select #{x}", x=x), T.cast(T.Any, OneRow)[tp])))  #730 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(back, None, lambda: {"T": lambda: T})  #726 (line in Coconut source)


    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and int  #734 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Int16  #734 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and float  #734 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and str  #734 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and bytes  #734 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and bool  #734 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and Scientific  #734 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and Maybe[str]  #734 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #734 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #734 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[str]]  #734 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and Json  #734 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and AsJsonb[_coconut.typing.Sequence[int]]  #734 (line in Coconut source)
    cases: T.List[T.Any] = [  #734 (line in Coconut source)
        (5, _coconut.Annotated['int', _coconut_type_expr_0]),  #735 (line in Coconut source)
        (Int16(5), _coconut.Annotated['Int16', _coconut_type_expr_1]), (1.5, _coconut.Annotated['float', _coconut_type_expr_2]),  #736 (line in Coconut source)
        ("héllo", _coconut.Annotated['str', _coconut_type_expr_3]),  #738 (line in Coconut source)
        (b"\0\1", _coconut.Annotated['bytes', _coconut_type_expr_4]), (True, _coconut.Annotated['bool', _coconut_type_expr_5]),  #739 (line in Coconut source)
        (Scientific(-12345, -3), _coconut.Annotated['Scientific', _coconut_type_expr_6]),  #741 (line in Coconut source)
        (fromGregorian(2024, 2, 29), T.cast(T.Any, type(fromGregorian(2024, 2, 29)))),  #742 (line in Coconut source)
        (Just("x"), _coconut.Annotated['Maybe[str]', _coconut_type_expr_7]),  #743 (line in Coconut source)
        ([1, 2, 3], _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_8]),  #744 (line in Coconut source)
        ([[1, 2], [3, 4]], _coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', _coconut_type_expr_9]),  #745 (line in Coconut source)
        ([Just("a"), nothing], _coconut.Annotated['_coconut.typing.Sequence[Maybe[str]]', _coconut_type_expr_10]),  #746 (line in Coconut source)
        (toJSON({"a": [1, None]}), T.cast(T.Any, toJSON(1).__class__.__mro__[1])),  #747 (line in Coconut source)
        (Json(String("x")), _coconut.Annotated['Json', _coconut_type_expr_11]),  #748 (line in Coconut source)
        (AsJsonb([1, 2]), _coconut.Annotated['AsJsonb[_coconut.typing.Sequence[int]]', _coconut_type_expr_12])]  #749 (line in Coconut source)
    assert [back(x, tp) for x, tp in cases] == [Right(OneRow(x)) for x, _ in cases]  #751 (line in Coconut source)
    # (values that don't say what they are)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and OneRow[  #753 (line in Coconut source)
        (_coconut.typing.Tuple[Maybe[int], _coconut.typing.Sequence[int], _coconut.typing.Sequence[Maybe[str]]])]  #758 (line in Coconut source)
    assert _use(conn, Session.statement((), interp(  #753 (line in Coconut source)
        True,  #754 (line in Coconut source)
        sql(  #755 (line in Coconut source)
            "select #{x}::int8, #{y}::int8[], #{z}::text[]", x=nothing, y=[], z=[nothing,]), _coconut.Annotated['OneRow[(_coconut.tuple[Maybe[int], _coconut.typing.Sequence[int], _coconut.typing.Sequence[Maybe[str]]])]', _coconut_type_expr_13]  #756 (line in Coconut source)
        ))) == Right(OneRow((nothing, [], [nothing,])))  #759 (line in Coconut source)


# hasql-interpolate:



class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #765 (line in Coconut source)
    __slots__ = ()  #765 (line in Coconut source)
    _coconut_is_data = True  #765 (line in Coconut source)
    __match_args__ = ('x', 'y')  #765 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #765 (line in Coconut source)
    def __eq__(self, other):  #765 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #765 (line in Coconut source)
    def __hash__(self):  #765 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #765 (line in Coconut source)
    if not TYPE_CHECKING:  #765 (line in Coconut source)
        x: int  #765 (line in Coconut source)
        y: int  #765 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #765 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #765 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #765 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #765 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #765 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #765 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #765 (line in Coconut source)

    @staticmethod  #766 (line in Coconut source)
    @_coconut_tco  #767 (line in Coconut source)
    def __decodeValue__() -> D.Value[T.Any]:  #767 (line in Coconut source)
        return _coconut_tail_call_of(decodeComposite(  #767 (line in Coconut source)
            T.Tuple[int, int]  #768 (line in Coconut source)
            ).__fmap__)(lambda xs: Point(*xs))  #769 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #767 (line in Coconut source)

class Three(_coconut.NamedTuple("Three", [("number", 'int'), ("flag", 'bool'), ("text", 'Maybe[str]')])):  #772 (line in Coconut source)
    __slots__ = ()  #772 (line in Coconut source)
    _coconut_is_data = True  #772 (line in Coconut source)
    __match_args__ = ('number', 'flag', 'text')  #772 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #772 (line in Coconut source)
    def __eq__(self, other):  #772 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #772 (line in Coconut source)
    def __hash__(self):  #772 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #772 (line in Coconut source)
    if not TYPE_CHECKING:  #772 (line in Coconut source)
        number: int  #772 (line in Coconut source)
        flag: bool  #772 (line in Coconut source)
        text: Maybe[str]  #772 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #772 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #772 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #772 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #772 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #772 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, flag, text,) = _coconut.data_field_getters(3)  #772 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #772 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'flag', 'text'))  #772 (line in Coconut source)


@needs_postgres  #775 (line in Coconut source)
@_coconut_lazy_annotated  #776 (line in Coconut source)
def test_interpolate(conn: T.Any):  #776 (line in Coconut source)
    @_coconut_tco  #777 (line in Coconut source)
    def run(prepared: bool, query: T.Any, tp: T.Any) -> T.Any:  #777 (line in Coconut source)
        return _coconut_tail_call_of(_use)(conn, Session.statement((), interp(prepared, query, tp)))  #778 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bool": lambda: bool, "T": lambda: T})  #777 (line in Coconut source)


    relation = [(0, True, 5), (1, True, 6), (2, False, 7)]  #780 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[()])  #781 (line in Coconut source)
    assert (  #781 (line in Coconut source)
        run(False, sql("create table interpolated(x int8, y boolean, z int8)"), _coconut.Annotated['(_coconut.tuple[()])', _coconut_type_expr_14])  #782 (line in Coconut source)
        == Right(()))  #783 (line in Coconut source)
    assert run(False, sql(  #785 (line in Coconut source)
        "insert into interpolated (x,y,z) select * from ^{rows}", rows=toTable(relation))  #786 (line in Coconut source)
        , RowsAffected) == Right(RowsAffected(3))  #787 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and (  #788 (line in Coconut source)
        _coconut.typing.Tuple[int, bool, int])  #790 (line in Coconut source)
    assert run(False, sql(  #788 (line in Coconut source)
        "insert into interpolated select * from ^{rows}",  #789 (line in Coconut source)
        rows=toTable([], _coconut.Annotated['(_coconut.tuple[int, bool, int])', _coconut_type_expr_15]))  #790 (line in Coconut source)
        , RowsAffected) == Right(RowsAffected(0))  #791 (line in Coconut source)
    chosen = sql(  #792 (line in Coconut source)
        "select x, y, z from interpolated where x > #{least} order by x", least=0)  #793 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[int, bool, int])]  #795 (line in Coconut source)
    assert run(True, chosen, _coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[int, bool, int])]', _coconut_type_expr_16]) == Right(relation[1:])  #795 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and T.Tuple[(_coconut.typing.Tuple[int, bool, int]), ...]  #796 (line in Coconut source)
    assert run(True, chosen, _coconut.Annotated['T.Tuple[(_coconut.tuple[int, bool, int]), ...]', _coconut_type_expr_17]) == Right(  #796 (line in Coconut source)
        tuple(relation[1:]))  #797 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and Maybe[int]  #799 (line in Coconut source)
    assert (  #799 (line in Coconut source)
        run(True, sql("select x from interpolated where x = #{x}", x=2), _coconut.Annotated['Maybe[int]', _coconut_type_expr_18])  #800 (line in Coconut source)
        == Right(Just(2)))  #801 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and Maybe[int]  #803 (line in Coconut source)
    assert (  #803 (line in Coconut source)
        run(True, sql("select x from interpolated where x = #{x}", x=7), _coconut.Annotated['Maybe[int]', _coconut_type_expr_19])  #804 (line in Coconut source)
        == Right(nothing))  #805 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[OneColumn[Point]]  #807 (line in Coconut source)
    assert run(False, sql("select * from (values (row(0,0)), (row(1,1))) as t"), _coconut.Annotated['_coconut.typing.Sequence[OneColumn[Point]]', _coconut_type_expr_20]) == Right(  #807 (line in Coconut source)
        [OneColumn(Point(0, 0)), OneColumn(Point(1, 1))])  #808 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and OneRow[CompositeValue[(_coconut.typing.Tuple[int, str])]]  #810 (line in Coconut source)
    assert run(False, sql("select row(1, 'a'::text)"), _coconut.Annotated['OneRow[CompositeValue[(_coconut.tuple[int, str])]]', _coconut_type_expr_21]) == Right(  #810 (line in Coconut source)
        OneRow(CompositeValue((1, "a"))))  #811 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Three]  #813 (line in Coconut source)
    assert run(False, sql(  #813 (line in Coconut source)
        "select * from (values (0,true,'foo'), (1,false,null)) as t")  #814 (line in Coconut source)
        , _coconut.Annotated['_coconut.typing.Sequence[Three]', _coconut_type_expr_22]) == Right([Three(0, True, Just("foo")), Three(1, False, nothing)])  #815 (line in Coconut source)
    places = toTable([Three(0, True, Just("foo")), Three(1, False, nothing)])  #816 (line in Coconut source)
    _coconut_type_expr_23 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Three]  #817 (line in Coconut source)
    assert run(False, sql("select * from ^{places}", places=places), _coconut.Annotated['_coconut.typing.Sequence[Three]', _coconut_type_expr_23]) == Right(  #817 (line in Coconut source)
        [Three(0, True, Just("foo")), Three(1, False, nothing)])  #818 (line in Coconut source)
    assert _use(conn, Session.statement((), interpFoldl(  #820 (line in Coconut source)
        True, (_coconut.operator.add), 0, sql("select x from interpolated"), int  #821 (line in Coconut source)
        ))) == Right(3)  #822 (line in Coconut source)
    _coconut_type_expr_24 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[set]  #823 (line in Coconut source)
    assert "no decoder" in str(raised(lambda: interp(True, sql("select 1"), _coconut.Annotated['_coconut.typing.Sequence[set]', _coconut_type_expr_24])))  #823 (line in Coconut source)


# hasql-th:



@needs_postgres  #829 (line in Coconut source)
@_coconut_lazy_annotated  #830 (line in Coconut source)
def test_typed_statements(conn: T.Any):  #830 (line in Coconut source)
    @_coconut_tco  #831 (line in Coconut source)
    def run(params: T.Any, statement: T.Any) -> T.Any:  #831 (line in Coconut source)
        return _coconut_tail_call_of(_use)(  #831 (line in Coconut source)
            conn, Session.statement(params, statement))  #832 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T})  #831 (line in Coconut source)


    assert run((), TH.singletonStatement("select 1 :: int2")) == Right(1)  #835 (line in Coconut source)
    assert run((), TH.maybeStatement("select 1 :: int2 where false")) == Right(nothing)  #836 (line in Coconut source)
    assert run((2, "b"), TH.vectorStatement("""
        select (x + $1 :: int4) :: int4 as x, cast($2 as text), null :: text?, 'a::b' :: varchar,
            array[1, null] :: int4?[], null :: int8[]?
        from generate_series(1, 2) as x -- a comment, $3
        order by x
    """)) == Right(tuple(  #842 (line in Coconut source)
        ((x + 2, "b", nothing, "a::b", (Just(1), nothing), nothing) for x in (1, 2))))  #843 (line in Coconut source)
    assert run(4, TH.foldStatement("select x :: int8 from generate_series(1, $1 :: int4) as x")(  #845 (line in Coconut source)
        Fold((_coconut.operator.add), 0, lambda x: x * 10)  #846 (line in Coconut source)
        )) == Right(100)  #847 (line in Coconut source)
    assert (  #848 (line in Coconut source)
        run((), TH.resultlessStatement("create table typed (name text, email text)"))  #849 (line in Coconut source)
        == Right(()))  #850 (line in Coconut source)
    assert run(("a", Just("b")), TH.singletonStatement("""
        insert into typed (name, email) values ($1 :: text, $2 :: text?)
        returning name :: text, email :: text?
    """)) == Right(("a", Just("b")))  #855 (line in Coconut source)
    assert (  #856 (line in Coconut source)
        run((), TH.rowsAffectedStatement("delete from typed where email is not null"))  #857 (line in Coconut source)
        == Right(1))  #858 (line in Coconut source)



def test_typed_sql():  #862 (line in Coconut source)
    cases = [  #863 (line in Coconut source)
        ("select distinct on (a) a :: timestamp(3) with time zone, (b) :: numeric(10, 2) b from t",  #864 (line in Coconut source)
            "select distinct on (a) a :: timestamp(3) with time zone, (b) :: numeric(10, 2) b from t"), (  #865 (line in Coconut source)
            "with x as (select 1 :: nothing) select y :: int4?[][]? from x",  #867 (line in Coconut source)
            "with x as (select 1 :: nothing) select y :: int4[][] from x"),  #868 (line in Coconut source)
        ("select (a ::jsonb ? 'key') :: bool", "select (a ::jsonb ? 'key') :: bool"), (  #870 (line in Coconut source)
            "(select cast(a as double precision) as z)",  #872 (line in Coconut source)
            "(select cast(a as double precision) as z)"),  #873 (line in Coconut source)
        ("values (1 :: int4, 'a' :: text)", "values (1 :: int4, 'a' :: text)")]  #875 (line in Coconut source)
    assert [Statement.toSql(TH.vectorStatement(text)) for text, _ in cases] == [  #877 (line in Coconut source)
        expected for _, expected in cases]  #878 (line in Coconut source)
    problems = [  #880 (line in Coconut source)
        ("select a from t", "needs its type"),  #881 (line in Coconut source)
        ("select a :: int4 + 1 from t", "needs its type"),  #882 (line in Coconut source)
        ("select a :: nonsense from t", "No codec exists for type: nonsense"),  #883 (line in Coconut source)
        ("select 1 :: int4 where $1 = 2", "$1 needs its type"),  #884 (line in Coconut source)
        ("select $2 :: int4", "$1 is missing"),  #885 (line in Coconut source)
        ("select $1 :: int4, $1 :: text", "$1 has different types"),  #886 (line in Coconut source)
        ("elect 1", "not a statement")]  #887 (line in Coconut source)
    assert [  #889 (line in Coconut source)
        part in str(raised(lambda: TH.vectorStatement(text))) for text, part in problems  #890 (line in Coconut source)
        ] == [True for _ in problems]  #891 (line in Coconut source)


# hasql-transaction:



_get = Statement.preparable("select n from counter", E.noParams, _one(D.int8))  #897 (line in Coconut source)

_set = Statement.preparable("update counter set n = $1", _param(E.int8), D.noResult)  #899 (line in Coconut source)


@do  #902 (line in Coconut source)
@_coconut_lazy_annotated  #903 (line in Coconut source)
async def _bump() -> Transaction.Transaction[int]:  #903 (line in Coconut source)
    n = await Transaction.statement((), _get)  #904 (line in Coconut source)
    await Transaction.statement(n + 1, _set)  #905 (line in Coconut source)
    return pure(n + 1)  #906 (line in Coconut source)



@pytest.fixture  #909 (line in Coconut source)
@_coconut_lazy_annotated  #910 (line in Coconut source)
def pool(server: T.Any) -> T.Any:  #910 (line in Coconut source)
    made = unIO(Pool.acquire(Config.settings([  #911 (line in Coconut source)
        Config.size(4), Config.staticConnectionSettings(_settings(server))])))  #912 (line in Coconut source)
    assert unIO(Pool.use(made, Session.script(  #914 (line in Coconut source)
        "drop table if exists counter; create table counter (n int8); insert into counter values (0)"  #915 (line in Coconut source)
        ))) == Right(())  #916 (line in Coconut source)
    yield made  #917 (line in Coconut source)
    unIO(Pool.release(made))  #918 (line in Coconut source)



@_coconut_tco  #921 (line in Coconut source)
def _pooled(pool: T.Any, session: T.Any) -> T.Any:  #921 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Pool.use(pool, session))  #921 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pooled)  #921 (line in Coconut source)


@needs_postgres  #924 (line in Coconut source)
@_coconut_lazy_annotated  #925 (line in Coconut source)
def test_transactions(pool: T.Any):  #925 (line in Coconut source)
    results = unIO(mapConcurrently(  #926 (line in Coconut source)
        lambda _: Pool.use(pool, transaction(Serializable(), Write(), _bump())),  #927 (line in Coconut source)
        list(range(20))))  #928 (line in Coconut source)
    assert sorted((result.x for result in results)) == list(range(1, 21))  #930 (line in Coconut source)
    condemned = transaction(ReadCommitted(), Write(), _bump().__bind__(  #931 (line in Coconut source)
        lambda n: Transaction.condemn.__fmap__(const(n))))  #932 (line in Coconut source)
    assert _pooled(pool, condemned) == Right(21)  #934 (line in Coconut source)
    assert _pooled(pool, Session.statement((), _get)) == Right(20)  #935 (line in Coconut source)
    refused = _pooled(pool, transaction(RepeatableRead(), Read_(), _bump()))  #936 (line in Coconut source)
    assert toSqlState(refused.x.err) == Just("25006")  #937 (line in Coconut source)
    failed = transactionNoRetry(ReadCommitted(), Write(), _bump().__bind__(  #938 (line in Coconut source)
        lambda _: Transaction.sql("select 1/0")))  #939 (line in Coconut source)
    assert toSqlState(_pooled(pool, failed).x.err) == Just("22012")  #941 (line in Coconut source)
    assert _pooled(pool, Session.statement((), _get)) == Right(20)  #942 (line in Coconut source)
    assert "IO" in str(raised(lambda: Transaction.Transaction.__liftIO__(pure(()))))  #943 (line in Coconut source)



def test_kinds_of_transactions():  #946 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ReadCommitted(), Serializable()), RepeatableRead()) == Serializable()  #947 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Read_(), Write()) == Write()  #948 (line in Coconut source)


# hasql-pool:



@needs_postgres  #954 (line in Coconut source)
@_coconut_lazy_annotated  #955 (line in Coconut source)
def test_pool(server: T.Any):  #955 (line in Coconut source)
    seen: T.List[str] = []  #956 (line in Coconut source)

    @_coconut_tco  #958 (line in Coconut source)
    def made(*settings: T.Any) -> T.Any:  #958 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(Pool.acquire(Config.settings([  #958 (line in Coconut source)
            Config.staticConnectionSettings(_settings(server)),  #959 (line in Coconut source)
            Config.observationHandler(  #960 (line in Coconut source)
                lambda o: IO(lambda: seen.append(show(o.status).replace("ConnectionStatus", "")))),  #961 (line in Coconut source)
            *settings])))  #963 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"T": lambda: T})  #958 (line in Coconut source)


    small = made(  #966 (line in Coconut source)
        Config.size(1),  #967 (line in Coconut source)
        Config.acquisitionTimeout(0.05),  #968 (line in Coconut source)
        Config.initSession(Session.script("set search_path to nowhere")))  #969 (line in Coconut source)
    sleep = Session.script("select pg_sleep(0.4)")  #971 (line in Coconut source)
    path = Statement.preparable(  #972 (line in Coconut source)
        "select current_setting('search_path')", E.noParams, _one(D.text))  #973 (line in Coconut source)
    assert _pooled(small, Session.statement((), path)) == Right("nowhere")  #975 (line in Coconut source)
    thread = threading.Thread(target=lambda: _pooled(small, sleep))  #976 (line in Coconut source)
    thread.start()  #977 (line in Coconut source)
    time.sleep(0.1)  #978 (line in Coconut source)
    assert _pooled(small, sleep) == Left(Pool.AcquisitionTimeoutUsageError())  #979 (line in Coconut source)
    thread.join()  #980 (line in Coconut source)
    assert _pooled(small, Session.statement((), path)) == Right("nowhere")  #981 (line in Coconut source)
    unIO(Pool.release(small))  #982 (line in Coconut source)
    assert seen[:4] == [  #983 (line in Coconut source)
        "Connecting",  #984 (line in Coconut source)
        "ReadyForUse EstablishedConnectionReadyForUseReason",  #985 (line in Coconut source)
        "InUse",  #986 (line in Coconut source)
        "ReadyForUse SessionSucceededConnectionReadyForUseReason"]  #987 (line in Coconut source)
    assert seen[-1] == "Terminated ReleaseConnectionTerminationReason", TYPE_CHECKING or _coconut_assert_msg('seen[-1] == "Terminated ReleaseConnectionTerminationReason"', 'seen[-1]', seen[-1])  #989 (line in Coconut source)
    assert seen.count("Connecting") == 1  #990 (line in Coconut source)
    # a pool goes on after a connection is lost, or after it's released
    lost = _pooled(  #992 (line in Coconut source)
        small, Session.script("select pg_terminate_backend(pg_backend_pid())"))  #993 (line in Coconut source)
    assert (isinstance)(lost.x.err, ConnectionUseError)  #995 (line in Coconut source)
    assert _pooled(small, Session.statement((), _one_int)) == Right(1)  #996 (line in Coconut source)
    unIO(Pool.release(small))  #997 (line in Coconut source)
    assert ((_coconut.isinstance)(  #998 (line in Coconut source)
        raised(lambda: _pooled(small, Session.Session.__liftIO__(throwIO(ValueError())))),  #999 (line in Coconut source)
        ValueError))  #1000 (line in Coconut source)
    assert _pooled(small, Session.statement((), _one_int)) == Right(1)  #1002 (line in Coconut source)
    unIO(Pool.release(small))  #1003 (line in Coconut source)
    nowhere = made(Config.staticConnectionSettings(Settings.hostAndPort("127.0.0.1", 1)))  #1004 (line in Coconut source)
    assert all(  #1005 (line in Coconut source)
        ((isinstance)(_pooled(nowhere, sleep).x, Pool.ConnectionUsageError)  #1006 (line in Coconut source)
        for _ in range(5)))  #1007 (line in Coconut source)



@needs_postgres  #1011 (line in Coconut source)
@_coconut_lazy_annotated  #1012 (line in Coconut source)
def test_idle_connections(server: T.Any):  #1012 (line in Coconut source)
    pool = unIO(Pool.acquire(Config.settings([  #1013 (line in Coconut source)
        Config.staticConnectionSettings(_settings(server)), Config.idlenessTimeout(0.2)])))  #1014 (line in Coconut source)
    backend = Statement.preparable("select pg_backend_pid()", E.noParams, _one(D.int4))  #1016 (line in Coconut source)
    first = _pooled(pool, Session.statement((), backend))  #1017 (line in Coconut source)
    assert _pooled(pool, Session.statement((), backend)) == first  #1018 (line in Coconut source)
    time.sleep(1)  #1019 (line in Coconut source)
    assert _pooled(pool, Session.statement((), backend)) != first  #1020 (line in Coconut source)
    unIO(Pool.release(pool))  #1021 (line in Coconut source)


# hasql-notifications:



@needs_postgres  #1027 (line in Coconut source)
@_coconut_lazy_annotated  #1028 (line in Coconut source)
def test_notifications(conn: T.Any, pool: T.Any):  #1028 (line in Coconut source)
    channel = Notifications.toPgIdentifier('the "news"')  #1029 (line in Coconut source)
    assert Notifications.fromPgIdentifier(channel) == '"the ""news"""'  #1030 (line in Coconut source)
    got: T.List[T.Any] = []  #1031 (line in Coconut source)
    unIO(Notifications.listen(conn, channel))  #1032 (line in Coconut source)
    unIO(forkIO(  #1033 (line in Coconut source)
        threadDelay(100000)  #1034 (line in Coconut source)
        .__bind__(lambda _: Notifications.notifyPool(pool, 'the "news"', "it's"))  #1035 (line in Coconut source)
        .__bind__(lambda _: Notifications.notifyPool(pool, "another", "nobody"))  #1036 (line in Coconut source)
        .__bind__(lambda _: Notifications.notifyPool(pool, 'the "news"', "done"))))  #1037 (line in Coconut source)

    @_coconut_tco  #1040 (line in Coconut source)
    def handler(name: str, text: str) -> IO[Unit]:  #1040 (line in Coconut source)
        got.append((name, text))  # NOQA (what the handler got)  #1041 (line in Coconut source)
        if text == "done":  #1042 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(KeyError("enough"))  #1042 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #1042 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #1040 (line in Coconut source)


    assert (_coconut.isinstance)(raised(lambda: unIO(timeout(10000000  #1044 (line in Coconut source)
        , Notifications.waitForNotifications(handler, conn)))),  #1045 (line in Coconut source)
        KeyError)  #1046 (line in Coconut source)
    assert got == [('the "news"', "it's"), ('the "news"', "done")]  #1047 (line in Coconut source)
