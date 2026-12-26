#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6545a144

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple (the postgresql-simple package): PostgreSQL
databases, with queries whose parameters and results are Haskell values.

    data User(name: str, age: int, email: Maybe[str])

    @do
    async def example(conn: Connection) -> IO[Unit]:
        await execute_(conn, "CREATE TABLE users (name text, age int4, email text)")
        await execute(conn, "INSERT INTO users VALUES (?, ?, ?)", User("Ada", 36, nothing))
        adults = await query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))
        [n] = await query_(int, conn, "SELECT count(*) FROM users")
        return putStrLn(show((adults, n)))

    unIO(withPostgreSQL("dbname=app", example))

Nothing has to be installed for this: Database.PostgreSQL.LibPQ speaks
PostgreSQL's protocol by itself.

What Haskell infers a row's type to be is given first here, as for
Data.Aeson's decode: a data type, a tuple's alias (type Row = (int; str)), or
the type of a single column. T.Any is whatever the database has.

Parameters are always a row, so a single one is (x,) or Only(x), and a data
type gives one for each of its fields. Each replaces a ? in the query, with
quotes if it needs them; a ? of the query's own (as in PostgreSQL's operators
on JSON) is written ??. Text that isn't a query's own should always be a
parameter, and never made part of the query. A list is an array, and In([…])
is for after an IN.

As text is a str here, so are the names and messages that Haskell has as
ByteStrings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import re as _re  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

from prelude.base.classes import bind  #38 (line in Coconut source)
from prelude.base.classes import fmap  #38 (line in Coconut source)
from prelude.base.classes import pure  #38 (line in Coconut source)
from prelude.base.foldable import traverse  #39 (line in Coconut source)
from prelude.base.io import IO  #40 (line in Coconut source)
from prelude.base.rows import RowParser  #41 (line in Coconut source)
from prelude.base.types import Unit  #42 (line in Coconut source)
from prelude.base.types import either  #42 (line in Coconut source)
from prelude.Control.Exception import bracket  #43 (line in Coconut source)
from prelude.Control.Exception import throwIO  #43 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #44 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import Cursor  #45 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import closeCursor  #45 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import declareCursor  #45 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Cursor import foldForwardWithParser  #45 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ConversionFailed  #48 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Incompatible  #48 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ResultError  #48 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import UnexpectedNull  #48 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import fromRow  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import ConnectInfo  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import FormatError  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import QueryError  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SomePostgreSqlException  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SqlError  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import buildQuery  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import close  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import connect  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import connectPostgreSQL  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import defaultConnectInfo  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import exec as _exec  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import execute_  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import finishExecute  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import fmtError  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import postgreSQLConnectionString  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import withConnect  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import withConnection  #52 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal.PQResultUtils import finishQueryWith  #72 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.ToRow import toRow  #73 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import ReadCommitted  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import ReadOnly  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import TransactionMode  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import begin  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import commit  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import rollback  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withSavepoint  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withTransaction  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Transaction import withTransactionMode  #74 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Binary  #85 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import In  #85 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Only  #85 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Query  #85 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Values  #85 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import fromOnly  #85 (line in Coconut source)
from prelude.typevars import TypeForm  #88 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def withPostgreSQL(connstr: str, action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #91 (line in Coconut source)
    """
    -- connects as connectPostgreSQL does, and closes the connection in the
    --  end (Haskell only has withConnect, for a ConnectInfo)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(connectPostgreSQL(connstr), close, action)  #96 (line in Coconut source)


# Parameters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPostgreSQL)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def formatQuery(conn: Connection, sql: Query, params: T.Any) -> IO[bytes]:  #102 (line in Coconut source)
    """
    formatQuery :: ToRow q => Connection -> Query -> q -> IO ByteString
    -- the query with its parameters in it, to look at
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: toRow(params)), _coconut_partial(buildQuery, conn, sql, sql))  #107 (line in Coconut source)


# (before the parameters' own names can't be part of VALUES, and there's no other ? before or after)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatQuery)  #102 (line in Coconut source)


_TEMPLATE = _re.compile(  #111 (line in Coconut source)
    r"((?:[^?]*[^?\w$])?VALUES\s*)(\(\s*\?\s*(?:,\s*\?\s*)*\))([^?]*)", _re.IGNORECASE)  #112 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def formatMany(conn: Connection, sql: Query, rows: _coconut.typing.Iterable[T.Any]) -> IO[bytes]:  #116 (line in Coconut source)
    """
    formatMany :: ToRow q => Connection -> Query -> [q] -> IO ByteString
    -- of a query that has VALUES (?, ?), or as many as there are, and no other
    --  parameters
    """  #121 (line in Coconut source)
    all_rows = [*rows,]  #122 (line in Coconut source)
    if not all_rows:  #123 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(fmtError("no rows supplied", sql, []))  #124 (line in Coconut source)
    template = _TEMPLATE.fullmatch(sql)  #125 (line in Coconut source)
    if template is None:  #126 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(fmtError("syntax error in multi-row template", sql, []))  #127 (line in Coconut source)
    before, group, after = template.groups()  #128 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda built: before.encode() + b",".join(built) + after.encode(), traverse(  #129 (line in Coconut source)
        lambda row: (bind)(IO(lambda: toRow(row)), _coconut_partial(buildQuery, conn, sql, group)), all_rows))  #130 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatMany)  #116 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def query(  #137 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #138 (line in Coconut source)
    conn: Connection,  #139 (line in Coconut source)
    sql: Query,  #140 (line in Coconut source)
    params: T.Any  #141 (line in Coconut source)
    ) -> IO[T.List[_coconut_typevar_A_1]]:  #142 (line in Coconut source)
    """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(queryWith)(fromRow(tp), conn, sql, params)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #137 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def query_(tp: TypeForm[_coconut_typevar_A_2], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_2]]:  #150 (line in Coconut source)
    """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters, in which a ? is itself
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(queryWith_)(fromRow(tp), conn, sql)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query_)  #150 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def queryWith(  #158 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_3],  #159 (line in Coconut source)
    conn: Connection,  #160 (line in Coconut source)
    sql: Query,  #161 (line in Coconut source)
    params: T.Any  #162 (line in Coconut source)
    ) -> IO[T.List[_coconut_typevar_A_3]]:  #163 (line in Coconut source)
    """
    queryWith :: ToRow q => RowParser r -> Connection -> Query -> q -> IO [r]
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #167 (line in Coconut source)
        (bind)(  #169 (line in Coconut source)
        formatQuery(conn, sql, params),  #168 (line in Coconut source)
        _coconut_partial(_exec, conn)),  #169 (line in Coconut source)
        _coconut_partial(finishQueryWith, parser, conn, sql))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith)  #158 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def queryWith_(parser: RowParser[_coconut_typevar_A_4], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_4]]:  #174 (line in Coconut source)
    """
    queryWith_ :: RowParser r -> Connection -> Query -> IO [r]
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_exec(conn, sql), _coconut_partial(finishQueryWith, parser, conn, sql))  #178 (line in Coconut source)


# Queries that change something:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith_)  #174 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def execute(conn: Connection, sql: Query, params: T.Any) -> IO[int]:  #184 (line in Coconut source)
    """
    execute :: ToRow q => Connection -> Query -> q -> IO Int64
    -- gives the number of rows that it changed
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(formatQuery(conn, sql, params), _coconut_partial(_exec, conn)), _coconut_partial(finishExecute, sql))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def executeMany(conn: Connection, sql: Query, rows: _coconut.typing.Iterable[T.Any]) -> IO[int]:  #192 (line in Coconut source)
    """
    executeMany :: ToRow q => Connection -> Query -> [q] -> IO Int64
    -- one statement with all of rows, such as INSERT INTO users VALUES (?, ?),
    --  which there can be none of; or
    --
    --      UPDATE users SET age = new.age
    --          FROM (VALUES (?, ?)) AS new(name, age) WHERE users.name = new.name
    """  #200 (line in Coconut source)
    all_rows = [*rows,]  #201 (line in Coconut source)
    if all_rows:  #204 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(formatMany(conn, sql, all_rows), _coconut_partial(_exec, conn)), _coconut_partial(finishExecute, sql))  #203 (line in Coconut source)
    return _coconut_tail_call_of(pure)(0)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeMany)  #192 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def returning(  #209 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #210 (line in Coconut source)
    conn: Connection,  #211 (line in Coconut source)
    sql: Query,  #212 (line in Coconut source)
    rows: _coconut.typing.Iterable[T.Any]  #213 (line in Coconut source)
    ) -> IO[T.List[_coconut_typevar_A_5]]:  #214 (line in Coconut source)
    """
    returning :: (ToRow q, FromRow r) => Connection -> Query -> [q] -> IO [r]
    -- executeMany of a statement with a RETURNING
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(returningWith)(fromRow(tp), conn, sql, rows)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returning)  #209 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def returningWith(  #222 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_6],  #223 (line in Coconut source)
    conn: Connection,  #224 (line in Coconut source)
    sql: Query,  #225 (line in Coconut source)
    rows: _coconut.typing.Iterable[T.Any]  #226 (line in Coconut source)
    ) -> IO[T.List[_coconut_typevar_A_6]]:  #227 (line in Coconut source)
    """
    returningWith :: ToRow q => RowParser r -> Connection -> Query -> [q] -> IO [r]
    """  #230 (line in Coconut source)
    all_rows = [*rows,]  #231 (line in Coconut source)
    if all_rows:  #236 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(formatMany(conn, sql, all_rows), _coconut_partial(_exec, conn)), _coconut_partial(finishQueryWith,  #233 (line in Coconut source)
                parser, conn, sql))  #234 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #236 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returningWith)  #222 (line in Coconut source)


class _coconut_union_FetchQuantity(_coconut.union_base):  #243 (line in Coconut source)
    """
    data FetchQuantity = Automatic | Fixed Int
    -- how many rows to get at a time, which is 256 unless it's Fixed
    """  #247 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Automatic], _coconut.typing.Type[Fixed]], ...]]'  #243 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FetchQuantity]]'  #243 (line in Coconut source)
    else:  #243 (line in Coconut source)
        _coconut_union_variants = ('Automatic', 'Fixed')  #243 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FetchQuantity = _coconut.class_named(_coconut_py_str('FetchQuantity'))(_coconut_union_FetchQuantity)  #243 (line in Coconut source)
class Automatic(_coconut_union_FetchQuantity, _coconut.collections.namedtuple("Automatic", ()), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ()  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

class Fixed(_coconut_union_FetchQuantity, _coconut.NamedTuple("Fixed", [("rows", 'int')]), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('rows',)  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        rows: int  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows,) = _coconut.data_field_getters(1)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows',))  #249 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    FetchQuantity = Automatic | Fixed  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    _coconut_union_FetchQuantity.__union_variants__ = (Automatic, Fixed)  #243 (line in Coconut source)
    _coconut_union_FetchQuantity.__union__ = _coconut_union_FetchQuantity  #243 (line in Coconut source)
    FetchQuantity = _coconut_union_FetchQuantity  #243 (line in Coconut source)

class FoldOptions(_coconut.NamedTuple("FoldOptions", [("fetchQuantity", 'FetchQuantity'), ("transactionMode", 'TransactionMode')])):  #252 (line in Coconut source)
    """
    data FoldOptions = FoldOptions { fetchQuantity :: FetchQuantity, transactionMode :: TransactionMode }
    """  #258 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('fetchQuantity', 'transactionMode')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        fetchQuantity: FetchQuantity  #252 (line in Coconut source)
        transactionMode: TransactionMode  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchQuantity, transactionMode,) = _coconut.data_field_getters(2)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    def __new__(cls,  #252 (line in Coconut source)
        fetchQuantity: FetchQuantity=Automatic(),  #253 (line in Coconut source)
        transactionMode: TransactionMode=TransactionMode(ReadCommitted(), ReadOnly())):  #254 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fetchQuantity, transactionMode))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #252 (line in Coconut source)
        _field_defaults = {"fetchQuantity": __new__.__defaults__[0], "transactionMode": __new__.__defaults__[1]}  #252 (line in Coconut source)
    __record_syntax__ = True  #259 (line in Coconut source)


    #: defaultFoldOptions :: FoldOptions
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchQuantity', 'transactionMode'))  #259 (line in Coconut source)

defaultFoldOptions: FoldOptions = FoldOptions()  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def fold(  #266 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #267 (line in Coconut source)
    conn: Connection,  #268 (line in Coconut source)
    sql: Query,  #269 (line in Coconut source)
    params: T.Any,  #270 (line in Coconut source)
    initial: _coconut_typevar_B_0,  #271 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_7], IO[_coconut_typevar_B_0]]  #272 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_0]:  #273 (line in Coconut source)
    """
    fold :: (FromRow row, ToRow params) => Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    -- a few rows at a time, for when there are too many to have at once. It
    --  needs a transaction, so it makes one if there isn't any
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptions)(tp, defaultFoldOptions, conn, sql, params, initial, func)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #266 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def foldWith(  #282 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_8],  #283 (line in Coconut source)
    conn: Connection,  #284 (line in Coconut source)
    sql: Query,  #285 (line in Coconut source)
    params: T.Any,  #286 (line in Coconut source)
    initial: _coconut_typevar_B_1,  #287 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_8], IO[_coconut_typevar_B_1]]  #288 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_1]:  #289 (line in Coconut source)
    """
    foldWith :: ToRow params => RowParser row -> Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptionsAndParser)(  #293 (line in Coconut source)
        defaultFoldOptions, parser, conn, sql, params, initial, func)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWith)  #282 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def foldWithOptions(  #298 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #299 (line in Coconut source)
    opts: FoldOptions,  #300 (line in Coconut source)
    conn: Connection,  #301 (line in Coconut source)
    sql: Query,  #302 (line in Coconut source)
    params: T.Any,  #303 (line in Coconut source)
    initial: _coconut_typevar_B_2,  #304 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_2, _coconut_typevar_A_9], IO[_coconut_typevar_B_2]]  #305 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_2]:  #306 (line in Coconut source)
    """
    foldWithOptions :: (FromRow row, ToRow params) =>
                       FoldOptions -> Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptionsAndParser)(opts, fromRow(tp), conn, sql, params, initial, func)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithOptions)  #298 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #314 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def foldWithOptionsAndParser(  #314 (line in Coconut source)
    opts: FoldOptions,  #315 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_10],  #316 (line in Coconut source)
    conn: Connection,  #317 (line in Coconut source)
    sql: Query,  #318 (line in Coconut source)
    params: T.Any,  #319 (line in Coconut source)
    initial: _coconut_typevar_B_3,  #320 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_3, _coconut_typevar_A_10], IO[_coconut_typevar_B_3]]  #321 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_3]:  #322 (line in Coconut source)
    """
    foldWithOptionsAndParser :: ToRow params =>
        FoldOptions -> RowParser row -> Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of((bind))(formatQuery(conn, sql, params),  #327 (line in Coconut source)
        (lambda built: _folded(opts, parser, conn, built, initial, func)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithOptionsAndParser)  #314 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def fold_(  #332 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11],  #333 (line in Coconut source)
    conn: Connection,  #334 (line in Coconut source)
    sql: Query,  #335 (line in Coconut source)
    initial: _coconut_typevar_B_4,  #336 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_11], IO[_coconut_typevar_B_4]]  #337 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_4]:  #338 (line in Coconut source)
    """
    fold_ :: FromRow r => Connection -> Query -> a -> (a -> r -> IO a) -> IO a
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptions_)(tp, defaultFoldOptions, conn, sql, initial, func)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #332 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #345 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def foldWith_(  #345 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_12],  #346 (line in Coconut source)
    conn: Connection,  #347 (line in Coconut source)
    sql: Query,  #348 (line in Coconut source)
    initial: _coconut_typevar_B_5,  #349 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_5, _coconut_typevar_A_12], IO[_coconut_typevar_B_5]]  #350 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_5]:  #351 (line in Coconut source)
    """
    foldWith_ :: RowParser r -> Connection -> Query -> a -> (a -> r -> IO a) -> IO a
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptionsAndParser_)(defaultFoldOptions, parser, conn, sql, initial, func)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWith_)  #345 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def foldWithOptions_(  #358 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13],  #359 (line in Coconut source)
    opts: FoldOptions,  #360 (line in Coconut source)
    conn: Connection,  #361 (line in Coconut source)
    sql: Query,  #362 (line in Coconut source)
    initial: _coconut_typevar_B_6,  #363 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_6, _coconut_typevar_A_13], IO[_coconut_typevar_B_6]]  #364 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_6]:  #365 (line in Coconut source)
    """
    foldWithOptions_ :: FromRow r => FoldOptions -> Connection -> Query -> a -> (a -> r -> IO a) -> IO a
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(foldWithOptionsAndParser_)(opts, fromRow(tp), conn, sql, initial, func)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithOptions_)  #358 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def foldWithOptionsAndParser_(  #372 (line in Coconut source)
    opts: FoldOptions,  #373 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_14],  #374 (line in Coconut source)
    conn: Connection,  #375 (line in Coconut source)
    sql: Query,  #376 (line in Coconut source)
    initial: _coconut_typevar_B_7,  #377 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_7, _coconut_typevar_A_14], IO[_coconut_typevar_B_7]]  #378 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_7]:  #379 (line in Coconut source)
    """
    foldWithOptionsAndParser_ :: FoldOptions -> RowParser r -> Connection -> Query -> a -> (a -> r -> IO a) -> IO a
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_folded)(opts, parser, conn, sql, initial, func)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithOptionsAndParser_)  #372 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _folded(  #386 (line in Coconut source)
    opts: FoldOptions,  #387 (line in Coconut source)
    parser: RowParser[T.Any],  #388 (line in Coconut source)
    conn: Connection,  #389 (line in Coconut source)
    sql: _coconut.typing.Union[Query, bytes],  #390 (line in Coconut source)
    initial: T.Any,  #391 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]  #392 (line in Coconut source)
    ) -> IO[T.Any]:  #393 (line in Coconut source)
    chunk = opts.fetchQuantity.rows if (isinstance)(opts.fetchQuantity, Fixed) else 256  #394 (line in Coconut source)
    going = bracket(  #395 (line in Coconut source)
        declareCursor(conn, sql),  #396 (line in Coconut source)
        closeCursor,  #397 (line in Coconut source)
        lambda cursor: _chunks(cursor, parser, chunk, func, initial))  #398 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withConnection(conn, PQ.transactionStatus), (lambda status: (  #400 (line in Coconut source)
        withTransactionMode(opts.transactionMode, conn, going)  #401 (line in Coconut source)
        if status == PQ.TransIdle()  #402 (line in Coconut source)
        # (if the transaction has failed, this says so)
        else going)))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #386 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _chunks(  #408 (line in Coconut source)
    cursor: Cursor,  #409 (line in Coconut source)
    parser: RowParser[T.Any],  #410 (line in Coconut source)
    chunk: int,  #411 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]],  #412 (line in Coconut source)
    acc: T.Any  #413 (line in Coconut source)
    ) -> IO[T.Any]:  #414 (line in Coconut source)
    return _coconut_tail_call_of((bind))(foldForwardWithParser(cursor, parser, chunk, func, acc), _coconut_lambda_partial(either,  #415 (line in Coconut source)
        pure, lambda new: _chunks(cursor, parser, chunk, func, new)))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #408 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def forEach(  #420 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_15],  #421 (line in Coconut source)
    conn: Connection,  #422 (line in Coconut source)
    sql: Query,  #423 (line in Coconut source)
    params: T.Any,  #424 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_15], IO[T.Any]]  #425 (line in Coconut source)
    ) -> IO[Unit]:  #426 (line in Coconut source)
    """
    forEach :: (ToRow q, FromRow r) => Connection -> Query -> q -> (r -> IO ()) -> IO ()
    -- fold, without anything that's kept
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(forEachWith)(fromRow(tp), conn, sql, params, func)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forEach)  #420 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def forEachWith(  #434 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_16],  #435 (line in Coconut source)
    conn: Connection,  #436 (line in Coconut source)
    sql: Query,  #437 (line in Coconut source)
    params: T.Any,  #438 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_16], IO[T.Any]]  #439 (line in Coconut source)
    ) -> IO[Unit]:  #440 (line in Coconut source)
    """
    forEachWith :: ToRow q => RowParser r -> Connection -> Query -> q -> (r -> IO ()) -> IO ()
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(foldWith)(parser, conn, sql, params, (), lambda _, row: (fmap)(const(()), func(row)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forEachWith)  #434 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #455 (line in Coconut source)
def forEach_(  #447 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_17],  #448 (line in Coconut source)
    conn: Connection,  #449 (line in Coconut source)
    sql: Query,  #450 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_17], IO[T.Any]]  #451 (line in Coconut source)
    ) -> IO[Unit]:  #452 (line in Coconut source)
    """
    forEach_ :: FromRow r => Connection -> Query -> (r -> IO ()) -> IO ()
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(forEachWith_)(fromRow(tp), conn, sql, func)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forEach_)  #447 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #467 (line in Coconut source)
def forEachWith_(  #459 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_18],  #460 (line in Coconut source)
    conn: Connection,  #461 (line in Coconut source)
    sql: Query,  #462 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_18], IO[T.Any]]  #463 (line in Coconut source)
    ) -> IO[Unit]:  #464 (line in Coconut source)
    """
    forEachWith_ :: RowParser r -> Connection -> Query -> (r -> IO ()) -> IO ()
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(foldWith_)(parser, conn, sql, (), lambda _, row: (fmap)(const(()), func(row)))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forEachWith_)  #459 (line in Coconut source)


__all__ = [  #471 (line in Coconut source)
    "Connection",  #472 (line in Coconut source)
    "ConnectInfo",  #473 (line in Coconut source)
    "defaultConnectInfo",  #474 (line in Coconut source)
    "connect",  #475 (line in Coconut source)
    "withConnect",  #476 (line in Coconut source)
    "connectPostgreSQL",  #477 (line in Coconut source)
    "postgreSQLConnectionString",  #478 (line in Coconut source)
    "close",  #479 (line in Coconut source)
    "Query",  #480 (line in Coconut source)
    "Only",  #481 (line in Coconut source)
    "fromOnly",  #482 (line in Coconut source)
    "In",  #483 (line in Coconut source)
    "Binary",  #484 (line in Coconut source)
    "Values",  #485 (line in Coconut source)
    "SomePostgreSqlException",  #486 (line in Coconut source)
    "SqlError",  #487 (line in Coconut source)
    "FormatError",  #488 (line in Coconut source)
    "QueryError",  #489 (line in Coconut source)
    "ResultError",  #490 (line in Coconut source)
    "Incompatible",  #491 (line in Coconut source)
    "UnexpectedNull",  #492 (line in Coconut source)
    "ConversionFailed",  #493 (line in Coconut source)
    "RowParser",  #494 (line in Coconut source)
    "fromRow",  #495 (line in Coconut source)
    "toRow",  #496 (line in Coconut source)
    "execute_",  #497 (line in Coconut source)
    "withTransaction",  #498 (line in Coconut source)
    "withSavepoint",  #499 (line in Coconut source)
    "begin",  #500 (line in Coconut source)
    "commit",  #501 (line in Coconut source)
    "rollback",  #502 (line in Coconut source)
    "withPostgreSQL",  #503 (line in Coconut source)
    "formatQuery",  #504 (line in Coconut source)
    "formatMany",  #505 (line in Coconut source)
    "query",  #506 (line in Coconut source)
    "query_",  #507 (line in Coconut source)
    "queryWith",  #508 (line in Coconut source)
    "queryWith_",  #509 (line in Coconut source)
    "execute",  #510 (line in Coconut source)
    "executeMany",  #511 (line in Coconut source)
    "returning",  #512 (line in Coconut source)
    "returningWith",  #513 (line in Coconut source)
    "FetchQuantity",  #514 (line in Coconut source)
    "Automatic",  #515 (line in Coconut source)
    "Fixed",  #516 (line in Coconut source)
    "FoldOptions",  #517 (line in Coconut source)
    "defaultFoldOptions",  #518 (line in Coconut source)
    "fold",  #519 (line in Coconut source)
    "foldWith",  #520 (line in Coconut source)
    "foldWithOptions",  #521 (line in Coconut source)
    "foldWithOptionsAndParser",  #522 (line in Coconut source)
    "fold_",  #523 (line in Coconut source)
    "foldWith_",  #524 (line in Coconut source)
    "foldWithOptions_",  #525 (line in Coconut source)
    "foldWithOptionsAndParser_",  #526 (line in Coconut source)
    "forEach",  #527 (line in Coconut source)
    "forEachWith",  #528 (line in Coconut source)
    "forEach_",  #529 (line in Coconut source)
    "forEachWith_"]  #530 (line in Coconut source)
