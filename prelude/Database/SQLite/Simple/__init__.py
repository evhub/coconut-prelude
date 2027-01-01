#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5503b17f

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple (the sqlite-simple package): SQLite databases, with
queries whose parameters and results are Haskell values.

    data User(name: str, age: int, email: Maybe[str])

    @do
    async def example(conn: Connection) -> IO[Unit]:
        await execute_(conn, "CREATE TABLE users (name TEXT, age INTEGER, email TEXT)")
        await execute(conn, "INSERT INTO users VALUES (?, ?, ?)", User("Ada", 36, nothing))
        adults = await query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))
        n = await query_(int, conn, "SELECT count(*) FROM users")
        return putStrLn(show((adults, n)))

    unIO(withConnection("app.db", example))

What Haskell infers a row's type to be is given first here, as for
Data.Aeson's decode: a data type, a tuple's alias (type Row = (int; str)), or
the type of a single column. SQLData can be anything, and T.Any is Python's
own value.

Parameters are always a row, so a single one is (x,) or Only(x), and a data
type gives one for each of its fields. With queryNamed, they're
{":name": value}, or a list of NamedParams.

Text that isn't a query's own should always be a parameter, and never made
part of the query.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)
import re as _re  #31 (line in Coconut source)
import sqlite3 as _sqlite3  #32 (line in Coconut source)
from collections import abc as _abc  #33 (line in Coconut source)

from prelude.base.classes import bind  #35 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.classes import seqM  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import maybe  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.Control.Exception import bracket  #38 (line in Coconut source)
from prelude.Control.Exception import finally_  #38 (line in Coconut source)
from prelude.Control.Exception import mask  #38 (line in Coconut source)
from prelude.Control.Exception import onException  #38 (line in Coconut source)
from prelude.Control.Monad import mapM_  #39 (line in Coconut source)
from prelude.Data.IORef import IORef  #40 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #40 (line in Coconut source)
from prelude.Data.IORef import newIORef  #40 (line in Coconut source)
from prelude.Data.IORef import readIORef  #40 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #40 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import ConversionFailed  #41 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Incompatible  #41 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import ResultError  #41 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import UnexpectedNull  #41 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import RowParser  #47 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import _convert  #47 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import field  #47 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import fromRow  #47 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import Connection  #48 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import SQLError  #48 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #49 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToRow import toRow  #50 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import NamedParam  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Only  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Query  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLBlob  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLFloat  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLInteger  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLText  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _sql_data  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromOnly  #51 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromSQLData  #51 (line in Coconut source)
from prelude.typevars import TypeForm  #65 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    NamedParams = _coconut.TypeAliasType("NamedParams", '_coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Iterable[NamedParam]]')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    NamedParams = _coconut_type_alias('NamedParams', '_coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Iterable[NamedParam]]', _coconut.globals())  #68 (line in Coconut source)



class FormatError(Exception):  #71 (line in Coconut source)
    """
    data FormatError = FormatError { fmtMessage :: String, fmtQuery :: Query, fmtParams :: [String] }
    -- the parameters aren't those of the query
    """  #75 (line in Coconut source)

    def __init__(self, fmtMessage: str, fmtQuery: str="", fmtParams: _coconut.typing.Sequence[str]=()):  #77 (line in Coconut source)
        super().__init__(fmtMessage, fmtQuery, fmtParams)  #78 (line in Coconut source)
        self.fmtMessage = fmtMessage  # NOQA (an exception's fields)  #79 (line in Coconut source)
        self.fmtQuery = fmtQuery  # NOQA (an exception's fields)  #80 (line in Coconut source)
        self.fmtParams = fmtParams  # NOQA (an exception's fields)  #81 (line in Coconut source)


    def __str__(self) -> str:  #83 (line in Coconut source)
        return (f"{self.fmtMessage} (in {self.fmtQuery!r}, with [{', '.join(self.fmtParams)}])")  #84 (line in Coconut source)


    # Connections:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def open(path: str) -> IO[Connection]:  #91 (line in Coconut source)
    """
    open :: String -> IO Connection
    -- ":memory:" is a new database that's only in memory; every statement is
    --  committed at once, unless it's in one of the transactions below
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(0), (lambda counter: (bind)(newIORef(frozendict()), (lambda functions: IO(lambda: Connection(  #97 (line in Coconut source)
        _sqlite3.connect(path, isolation_level=None, check_same_thread=False),  #98 (line in Coconut source)
        counter,  #99 (line in Coconut source)
        functions))))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open)  #91 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def close(conn: Connection) -> IO[Unit]:  #104 (line in Coconut source)
    """
    close :: Connection -> IO ()
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: conn.connectionHandle.close()))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #104 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def withConnection(path: str, action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #111 (line in Coconut source)
    """
    withConnection :: String -> (Connection -> IO a) -> IO a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(open(path), close, action)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnection)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def setTrace(conn: Connection, logger: Maybe[_coconut.typing.Callable[[str], IO[T.Any]]]) -> IO[Unit]:  #118 (line in Coconut source)
    """
    setTrace :: Connection -> Maybe (Text -> IO ()) -> IO ()
    -- runs logger on each statement as it's run
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #123 (line in Coconut source)
        const(()),  #124 (line in Coconut source)
        IO(lambda: conn.connectionHandle.set_trace_callback(maybe(None, lambda func: (lambda sql: unIO(func(sql))), logger))))  #123 (line in Coconut source)


# Statements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTrace)  #118 (line in Coconut source)


class Statement(_coconut.NamedTuple("Statement", [("statementConnection", 'Connection'), ("statementQuery", 'str'), ("statementParams", 'IORef[T.Any]'), ("statementCursor", 'IORef[T.Any]')])):  #131 (line in Coconut source)
    """
    data Statement
    -- a query that can be run with several sets of parameters
    """  #140 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('statementConnection', 'statementQuery', 'statementParams', 'statementCursor')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        statementConnection: Connection  #131 (line in Coconut source)
        statementQuery: str  #131 (line in Coconut source)
        statementParams: IORef[T.Any]  #131 (line in Coconut source)
        statementCursor: IORef[T.Any]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statementConnection, statementQuery, statementParams, statementCursor,) = _coconut.data_field_getters(4)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

    def __repr__(self) -> str:  #141 (line in Coconut source)
        return f"<Statement {self.statementQuery!r}>"  #141 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statementConnection', 'statementQuery', 'statementParams', 'statementCursor'))  #141 (line in Coconut source)

if TYPE_CHECKING:  #144 (line in Coconut source)
    ColumnIndex = _coconut.TypeAliasType("ColumnIndex", 'int')  # type: _coconut.typing.TypeAlias  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    ColumnIndex = _coconut_type_alias('ColumnIndex', 'int', _coconut.globals())  #144 (line in Coconut source)


# (strings, quoted names, comments, and names, none of which have parameters in them, and then parameters)
_PARAMS = _re.compile(  #147 (line in Coconut source)
    r"""'(?:[^']|'')*'|"(?:[^"]|"")*"|`(?:[^`]|``)*`|\[[^\]]*\]|--[^\n]*|/\*.*?(?:\*/|\Z)|[^\W\d][\w$]*"""  #148 (line in Coconut source)
    + r"|(\?\d*|[:@$]\w+)",  #149 (line in Coconut source)
    _re.DOTALL)  #150 (line in Coconut source)


def _params_of(sql: str) -> T.List[str]:  #154 (line in Coconut source)
    """The parameters of a query: each ? in it, and each name once."""  #155 (line in Coconut source)
    _coconut_where_found_0 = [m.group(1) for m in _PARAMS.finditer(sql) if m.group(1)]  #157 (line in Coconut source)


    return [name for i, name in enumerate(_coconut_where_found_0) if name == "?" or name not in _coconut_where_found_0[:i]]  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params_of)  #154 (line in Coconut source)


def _wrong_number(sql: str, wanted: T.List[str], shown: T.List[str]) -> FormatError:  #160 (line in Coconut source)
    return FormatError(  #161 (line in Coconut source)
        f"SQL query contains {len(wanted)} params, but {len(shown)} arguments given",  #162 (line in Coconut source)
        sql,  #163 (line in Coconut source)
        shown)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong_number)  #160 (line in Coconut source)


def _positional(sql: str, params: T.Any) -> T.List[T.Any]:  #168 (line in Coconut source)
    """The values of sql's parameters, for sqlite3."""  #169 (line in Coconut source)
    row = toRow(params)  #170 (line in Coconut source)
    wanted = _params_of(sql)  #171 (line in Coconut source)
    if len(row) != len(wanted):  #172 (line in Coconut source)
        raise _wrong_number(sql, wanted, list(_coconut.map(repr, row)))  #173 (line in Coconut source)
    named = [name for name in wanted if name != "?"]  #174 (line in Coconut source)
    if named:  #175 (line in Coconut source)
        raise FormatError(  #176 (line in Coconut source)
            f"Only unnamed '?' query parameters are accepted, {named[0]!r} given",  #177 (line in Coconut source)
            sql,  #178 (line in Coconut source)
            list(_coconut.map(repr, row)))  #179 (line in Coconut source)
    return [fromSQLData(x) for x in row]  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positional)  #168 (line in Coconut source)


def _named(sql: str, params: T.Any) -> T.Dict[str, T.Any]:  #184 (line in Coconut source)
    pairs = [  #185 (line in Coconut source)
        (name, toField(x))  #186 (line in Coconut source)
        for name, x in (params.items() if (isinstance)(params, _abc.Mapping) else params)]  #187 (line in Coconut source)
    shown = [f"({name!r},{x!r})" for name, x in pairs]  #189 (line in Coconut source)
    wanted = _params_of(sql)  #190 (line in Coconut source)
    if len(pairs) != len(wanted):  #191 (line in Coconut source)
        raise _wrong_number(sql, wanted, shown)  #192 (line in Coconut source)
    unknown = [name for name, _ in pairs if name not in wanted]  #193 (line in Coconut source)
    if unknown:  #194 (line in Coconut source)
        raise FormatError(f"Unknown named parameter {unknown[0]!r}", sql, shown)  #195 (line in Coconut source)
    return {name[1:]: fromSQLData(x) for name, x in pairs}  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #184 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def openStatement(conn: Connection, sql: Query) -> IO[Statement]:  #199 (line in Coconut source)
    """
    openStatement :: Connection -> Query -> IO Statement
    -- (what's wrong with a query is only found once it's run, here)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(None),  #204 (line in Coconut source)
        (lambda params: (fmap)(_coconut_partial(Statement, conn, sql, params), newIORef(None))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openStatement)  #199 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def closeStatement(stmt: Statement) -> IO[Unit]:  #209 (line in Coconut source)
    """
    closeStatement :: Statement -> IO ()
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(reset)(stmt)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeStatement)  #209 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def withStatement(conn: Connection, sql: Query, action: _coconut.typing.Callable[[Statement], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #216 (line in Coconut source)
    """
    withStatement :: Connection -> Query -> (Statement -> IO a) -> IO a
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openStatement(conn, sql), closeStatement, action)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStatement)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def bindParams(stmt: Statement, params: T.Any) -> IO[Unit]:  #223 (line in Coconut source)
    """
    bind :: ToRow params => Statement -> params -> IO ()
    -- gives a statement its parameters (called bind in Haskell, which is
    --  (>>=) here)
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_bound)(stmt, _coconut_complex_partial(_positional, {1: params}, 2, ()))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindParams)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def bindNamed(stmt: Statement, params: NamedParams) -> IO[Unit]:  #232 (line in Coconut source)
    """
    bindNamed :: Statement -> [NamedParam] -> IO ()
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_bound)(stmt, _coconut_complex_partial(_named, {1: params}, 2, ()))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindNamed)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _bound(stmt: Statement, params_for: _coconut.typing.Callable[[str], T.Any]) -> IO[Unit]:  #239 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: params_for(stmt.statementQuery)),  #240 (line in Coconut source)
        (lambda params: (seqM)(reset(stmt), writeIORef(stmt.statementParams, params))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #239 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def reset(stmt: Statement) -> IO[Unit]:  #245 (line in Coconut source)
    """
    reset :: Statement -> IO ()
    -- to run it again from the start, with the same parameters unless others
    --  are given
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(stmt.statementCursor),  #251 (line in Coconut source)
        (lambda cursor: IO.__pure__(()) if cursor is None else (seqM)(IO(lambda: cursor.close()), writeIORef(  #252 (line in Coconut source)
            stmt.statementCursor, None))))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #245 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def withBind(stmt: Statement, params: T.Any, action: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #258 (line in Coconut source)
    """
    withBind :: ToRow params => Statement -> params -> IO a -> IO a
    -- resets the statement afterwards
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(bindParams(stmt, params), ((finally_)(action, reset(stmt))))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBind)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _started(stmt: Statement) -> IO[_sqlite3.Cursor]:  #266 (line in Coconut source)
    """The cursor of a statement, which runs it if it hasn't been."""  #267 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(stmt.statementCursor), (lambda cursor: (  #268 (line in Coconut source)
        IO.__pure__(cursor) if cursor is not None  #269 (line in Coconut source)
        else (bind)((bind)(readIORef(stmt.statementParams), (lambda params: _run(stmt, params)))  #270 (line in Coconut source)
            , (lambda new: (seqM)(writeIORef(stmt.statementCursor, new), IO.__pure__(new)))))))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #266 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _run(stmt: Statement, params: T.Any) -> IO[_sqlite3.Cursor]:  #276 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: stmt.statementConnection.connectionHandle.execute(  #277 (line in Coconut source)
        stmt.statementQuery,  #278 (line in Coconut source)
        _positional(stmt.statementQuery, ()) if params is None else params))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def columnCount(stmt: Statement) -> IO[ColumnIndex]:  #283 (line in Coconut source)
    """
    columnCount :: Statement -> IO ColumnIndex
    -- (here, this and columnName start running the statement)
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cursor: len(((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := cursor.description) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := cursor.description) is None else __coconut_none_coalesce_0__)), _started(stmt))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnCount)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def columnName(stmt: Statement, i: ColumnIndex) -> IO[str]:  #291 (line in Coconut source)
    """
    columnName :: Statement -> ColumnIndex -> IO Text
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt), (lambda cursor: IO(lambda: _name_at(((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := cursor.description) else () if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else () if (__coconut_none_coalesce_1__ := cursor.description) is None else __coconut_none_coalesce_1__), i))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnName)  #291 (line in Coconut source)


def _name_at(columns: T.Any, i: int) -> str:  #298 (line in Coconut source)
    if not 0 <= i < len(columns):  #299 (line in Coconut source)
        raise IndexError(f"Column index {i} out of bounds")  #300 (line in Coconut source)
    return columns[i][0]  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_at)  #298 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def nextRow(tp: TypeForm[_coconut_typevar_A_3], stmt: Statement) -> IO[Maybe[_coconut_typevar_A_3]]:  #304 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #304 (line in Coconut source)

        return nextRowWith(fromRow(tp), stmt)  #310 (line in Coconut source)


else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('0 tp, stmt', {"stmt": 'Statement'})  #304 (line in Coconut source)
    def nextRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #304 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not _coconut_match_check_0:  #310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stmt" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #310 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stmt")  #310 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #310 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_match_temp_1  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                    _coconut_match_check_0 = True  #310 (line in Coconut source)
            if _coconut_match_check_0:  #310 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #310 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #310 (line in Coconut source)

                return _coconut_tail_call_of(nextRowWith)(fromRow(tp), stmt)  #310 (line in Coconut source)



        if _coconut_match_check_0 is False:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nextRow[A]', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def nextRowWith(parser: RowParser[_coconut_typevar_A_4], stmt: Statement) -> IO[Maybe[_coconut_typevar_A_4]]:  #313 (line in Coconut source)
    """
    nextRowWith :: RowParser r -> Statement -> IO (Maybe r)
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt), (lambda cursor: IO(lambda: _next_from(cursor, parser))))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextRowWith)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _next_from(cursor: _sqlite3.Cursor, parser: RowParser[T.Any]) -> Maybe[T.Any]:  #320 (line in Coconut source)
    _coconut_where_row_0 = cursor.fetchone()  #322 (line in Coconut source)


    # Queries:


    if _coconut_where_row_0 is None:  #321 (line in Coconut source)
        return nothing  #321 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_convert(parser, tuple(map(_sql_data, _coconut_where_row_0))))  #321 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_from)  #320 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def _with_params(  #328 (line in Coconut source)
    conn: Connection,  #329 (line in Coconut source)
    sql: str,  #330 (line in Coconut source)
    set_params: _coconut.typing.Callable[[Statement], IO[Unit]],  #331 (line in Coconut source)
    action: _coconut.typing.Callable[[Statement], IO[_coconut_typevar_A_5]]  #332 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #333 (line in Coconut source)
    return _coconut_tail_call_of(withStatement)(conn, sql, lambda stmt: (seqM)(set_params(stmt), action(stmt)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_params)  #328 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def _all_rows(parser: RowParser[_coconut_typevar_A_6], stmt: Statement) -> IO[T.List[_coconut_typevar_A_6]]:  #337 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt),  #338 (line in Coconut source)
        (lambda cursor: IO(  #339 (line in Coconut source)
            lambda: [_convert(parser, tuple(map(_sql_data, row))) for row in cursor])))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_rows)  #337 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    def query(tp: TypeForm[_coconut_typevar_A_7], conn: Connection, sql: Query, params: T.Any) -> IO[T.List[_coconut_typevar_A_7]]:  #345 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #345 (line in Coconut source)

        return queryWith(fromRow(tp), conn, sql, params)  #351 (line in Coconut source)


else:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql, params', {"conn": 'Connection', "sql": 'Query', "params": 'T.Any'})  #345 (line in Coconut source)
    def query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #345 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        if not _coconut_match_check_1:  #351 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("params" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #351 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #351 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #351 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("params")  #351 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #351 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_3  #351 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_4  #351 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_5  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_1 = True  #351 (line in Coconut source)
            if _coconut_match_check_1:  #351 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #351 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #351 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #351 (line in Coconut source)
                params = _coconut_match_set_name_params  #351 (line in Coconut source)

                return _coconut_tail_call_of(queryWith)(fromRow(tp), conn, sql, params)  #351 (line in Coconut source)



        if _coconut_match_check_1 is False:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def query[A]', _coconut_match_args, _coconut_match_kwargs)  #345 (line in Coconut source)




if TYPE_CHECKING:  #354 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def query_(tp: TypeForm[_coconut_typevar_A_8], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_8]]:  #354 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #354 (line in Coconut source)

        return queryWith(fromRow(tp), conn, sql, ())  #360 (line in Coconut source)


else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql', {"conn": 'Connection', "sql": 'Query'})  #354 (line in Coconut source)
    def query_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #354 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_2:  #360 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #360 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #360 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #360 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #360 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_7  #360 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_8  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_2 = True  #360 (line in Coconut source)
            if _coconut_match_check_2:  #360 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #360 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #360 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #360 (line in Coconut source)

                return _coconut_tail_call_of(queryWith)(fromRow(tp), conn, sql, ())  #360 (line in Coconut source)



        if _coconut_match_check_2 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def query_[A]', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




if TYPE_CHECKING:  #363 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def queryNamed(tp: TypeForm[_coconut_typevar_A_9], conn: Connection, sql: Query, params: NamedParams) -> IO[T.List[_coconut_typevar_A_9]]:  #363 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #363 (line in Coconut source)

        return _with_params(  #373 (line in Coconut source)
            conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _coconut_partial(_all_rows, fromRow(tp)))  #374 (line in Coconut source)


else:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql, params', {"conn": 'Connection', "sql": 'Query', "params": 'NamedParams'})  #363 (line in Coconut source)
    def queryNamed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #363 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not _coconut_match_check_3:  #373 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("params" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #373 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #373 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #373 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("params")  #373 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #373 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_10  #373 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_11  #373 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_12  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_3 = True  #373 (line in Coconut source)
            if _coconut_match_check_3:  #373 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #373 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #373 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #373 (line in Coconut source)
                params = _coconut_match_set_name_params  #373 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(  #373 (line in Coconut source)
                    conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _coconut_partial(_all_rows, fromRow(tp)))  #374 (line in Coconut source)



        if _coconut_match_check_3 is False:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryNamed[A]', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def queryWith(  #378 (line in Coconut source)
    parser: RowParser[_coconut_typevar_A_10],  #379 (line in Coconut source)
    conn: Connection,  #380 (line in Coconut source)
    sql: Query,  #381 (line in Coconut source)
    params: T.Any  #382 (line in Coconut source)
    ) -> IO[T.List[_coconut_typevar_A_10]]:  #383 (line in Coconut source)
    """
    queryWith :: ToRow q => RowParser r -> Connection -> Query -> q -> IO [r]
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _coconut_partial(_all_rows, parser))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith)  #378 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def queryWith_(parser: RowParser[_coconut_typevar_A_11], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_11]]:  #390 (line in Coconut source)
    """
    queryWith_ :: RowParser r -> Connection -> Query -> IO [r]
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(queryWith)(parser, conn, sql, ())  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith_)  #390 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #397 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def fold(  #397 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12],  #398 (line in Coconut source)
    conn: Connection,  #399 (line in Coconut source)
    sql: Query,  #400 (line in Coconut source)
    params: T.Any,  #401 (line in Coconut source)
    initial: _coconut_typevar_B_0,  #402 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_12], IO[_coconut_typevar_B_0]]  #403 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_0]:  #404 (line in Coconut source)
    """
    fold :: (FromRow row, ToRow params) => Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    -- one row at a time, for when there are too many to have at once
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _coconut_partial(_folded, fromRow(tp), func, initial))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #397 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #412 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def fold_(  #412 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13],  #413 (line in Coconut source)
    conn: Connection,  #414 (line in Coconut source)
    sql: Query,  #415 (line in Coconut source)
    initial: _coconut_typevar_B_1,  #416 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_13], IO[_coconut_typevar_B_1]]  #417 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_1]:  #418 (line in Coconut source)
    """
    fold_ :: FromRow row => Connection -> Query -> a -> (a -> row -> IO a) -> IO a
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(fold)(tp, conn, sql, (), initial, func)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #412 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def foldNamed(  #425 (line in Coconut source)
    tp: T.Any,  #426 (line in Coconut source)
    conn: Connection,  #427 (line in Coconut source)
    sql: Query,  #428 (line in Coconut source)
    params: NamedParams,  #429 (line in Coconut source)
    initial: _coconut_typevar_B_2,  #430 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_2, T.Any], IO[_coconut_typevar_B_2]]  #431 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_2]:  #432 (line in Coconut source)
    """
    foldNamed :: FromRow row => Connection -> Query -> [NamedParam] -> a -> (a -> row -> IO a) -> IO a
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _coconut_partial(_folded, fromRow(tp), func, initial))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldNamed)  #425 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def _folded(  #439 (line in Coconut source)
    parser: RowParser[T.Any],  #440 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]],  #441 (line in Coconut source)
    acc: T.Any,  #442 (line in Coconut source)
    stmt: Statement  #443 (line in Coconut source)
    ) -> IO[T.Any]:  #444 (line in Coconut source)
    return _coconut_tail_call_of((bind))(nextRowWith(parser, stmt), _coconut_lambda_partial(maybe,  #445 (line in Coconut source)
        IO.__pure__(acc),  #446 (line in Coconut source)
        lambda row: (bind)(func(acc, row), (lambda new: _folded(parser, func, new, stmt)))))  #447 (line in Coconut source)


# Statements that don't return results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #439 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def execute(conn: Connection, sql: Query, params: T.Any) -> IO[Unit]:  #454 (line in Coconut source)
    """
    execute :: ToRow q => Connection -> Query -> q -> IO ()
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _with_params(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _started))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute)  #454 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def execute_(conn: Connection, sql: Query) -> IO[Unit]:  #461 (line in Coconut source)
    """
    execute_ :: Connection -> Query -> IO ()
    -- of a query without parameters
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(execute)(conn, sql, ())  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute_)  #461 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def executeMany(conn: Connection, sql: Query, rows: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #469 (line in Coconut source)
    """
    executeMany :: ToRow q => Connection -> Query -> [q] -> IO ()
    -- runs sql with each of rows (which is much faster in a transaction)
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()),  #474 (line in Coconut source)
        IO(  #475 (line in Coconut source)
            lambda: conn.connectionHandle.executemany(  #476 (line in Coconut source)
                sql, map(_coconut_partial(_positional, sql), rows)  #477 (line in Coconut source)
            ).close()))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeMany)  #469 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def executeNamed(conn: Connection, sql: Query, params: NamedParams) -> IO[Unit]:  #484 (line in Coconut source)
    """
    executeNamed :: Connection -> Query -> [NamedParam] -> IO ()
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _with_params(conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _started))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeNamed)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def lastInsertRowId(conn: Connection) -> IO[int]:  #491 (line in Coconut source)
    """
    lastInsertRowId :: Connection -> IO Int64
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT last_insert_rowid()")  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastInsertRowId)  #491 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def changes(conn: Connection) -> IO[int]:  #498 (line in Coconut source)
    """
    changes :: Connection -> IO Int
    -- how many rows the last INSERT, UPDATE, or DELETE changed
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT changes()")  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes)  #498 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def totalChanges(conn: Connection) -> IO[int]:  #506 (line in Coconut source)
    """
    totalChanges :: Connection -> IO Int
    -- how many rows have been changed since the connection was opened
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT total_changes()")  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalChanges)  #506 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _number(conn: Connection, sql: str) -> IO[int]:  #514 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), query_(int, conn, sql))  #514 (line in Coconut source)


# Transactions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #514 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def _transaction(  #522 (line in Coconut source)
    conn: Connection,  #523 (line in Coconut source)
    begin: str,  #524 (line in Coconut source)
    commit: str,  #525 (line in Coconut source)
    rollback: _coconut.typing.Sequence[str],  #526 (line in Coconut source)
    action: IO[_coconut_typevar_A_14]  #527 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_14]:  #528 (line in Coconut source)
    # (some errors have already rolled everything back)
    _coconut_where_undo_0 = (bind)(IO(lambda: conn.connectionHandle.in_transaction),  #534 (line in Coconut source)
        (lambda still_open: mapM_(_coconut_partial(execute_, conn), rollback if still_open else [])))  #535 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: (seqM)(execute_(conn, begin),  #529 (line in Coconut source)
        ((onException)(  #531 (line in Coconut source)
        ((bind)(restore(action), (lambda x: (fmap)(const(x), execute_(conn, commit))))), _coconut_where_undo_0))))  #530 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transaction)  #522 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #544 (line in Coconut source)
def withTransaction(conn: Connection, action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #539 (line in Coconut source)
    """
    withTransaction :: Connection -> IO a -> IO a
    -- does all of action or, if it raises an exception, none of it; for one
    --  inside of another, use withSavepoint
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(  #545 (line in Coconut source)
        conn, "BEGIN TRANSACTION", "COMMIT TRANSACTION", ["ROLLBACK TRANSACTION",], action)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransaction)  #539 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #550 (line in Coconut source)

@_coconut_tco  #554 (line in Coconut source)
def withImmediateTransaction(conn: Connection, action: IO[_coconut_typevar_A_16]) -> IO[_coconut_typevar_A_16]:  #550 (line in Coconut source)
    """
    withImmediateTransaction :: Connection -> IO a -> IO a
    -- nothing else can write to the database from the start
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(  #555 (line in Coconut source)
        conn,  #556 (line in Coconut source)
        "BEGIN IMMEDIATE TRANSACTION",  #557 (line in Coconut source)
        "COMMIT TRANSACTION",  #558 (line in Coconut source)
        ["ROLLBACK TRANSACTION",],  #559 (line in Coconut source)
        action)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImmediateTransaction)  #550 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #568 (line in Coconut source)
def withExclusiveTransaction(conn: Connection, action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #564 (line in Coconut source)
    """
    withExclusiveTransaction :: Connection -> IO a -> IO a
    -- nor read from it
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(  #569 (line in Coconut source)
        conn,  #570 (line in Coconut source)
        "BEGIN EXCLUSIVE TRANSACTION",  #571 (line in Coconut source)
        "COMMIT TRANSACTION",  #572 (line in Coconut source)
        ["ROLLBACK TRANSACTION",],  #573 (line in Coconut source)
        action)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExclusiveTransaction)  #564 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def withSavepoint(conn: Connection, action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #578 (line in Coconut source)
    """
    withSavepoint :: Connection -> IO a -> IO a
    -- like withTransaction, but can be nested
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef(conn.connectionTempNameCounter, lambda n: (n + 1, n)).__bind__)(_coconut_partial(  #583 (line in Coconut source)
        _savepoint, conn, action))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSavepoint)  #578 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #589 (line in Coconut source)
def _savepoint(conn: Connection, action: IO[_coconut_typevar_A_19], n: int) -> IO[_coconut_typevar_A_19]:  #588 (line in Coconut source)
    _coconut_where_name_0 = f"sqlite_simple_savepoint_{n}"  #596 (line in Coconut source)


    return _coconut_tail_call_of(_transaction)(  #589 (line in Coconut source)
        conn,  #590 (line in Coconut source)
        f"SAVEPOINT {_coconut_where_name_0}",  #591 (line in Coconut source)
        f"RELEASE {_coconut_where_name_0}",  #592 (line in Coconut source)
        [f"ROLLBACK TO {_coconut_where_name_0}", f"RELEASE {_coconut_where_name_0}"],  #593 (line in Coconut source)
        action)  #594 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_savepoint)  #588 (line in Coconut source)


__all__ = [  #599 (line in Coconut source)
    "Connection",  #600 (line in Coconut source)
    "NamedParam",  #601 (line in Coconut source)
    "Only",  #602 (line in Coconut source)
    "fromOnly",  #603 (line in Coconut source)
    "Query",  #604 (line in Coconut source)
    "SQLData",  #605 (line in Coconut source)
    "SQLInteger",  #606 (line in Coconut source)
    "SQLFloat",  #607 (line in Coconut source)
    "SQLText",  #608 (line in Coconut source)
    "SQLBlob",  #609 (line in Coconut source)
    "SQLNull",  #610 (line in Coconut source)
    "ResultError",  #611 (line in Coconut source)
    "Incompatible",  #612 (line in Coconut source)
    "UnexpectedNull",  #613 (line in Coconut source)
    "ConversionFailed",  #614 (line in Coconut source)
    "RowParser",  #615 (line in Coconut source)
    "field",  #616 (line in Coconut source)
    "fromRow",  #617 (line in Coconut source)
    "toRow",  #618 (line in Coconut source)
    "SQLError",  #619 (line in Coconut source)
    "ColumnIndex",  #620 (line in Coconut source)
    "NamedParams",  #621 (line in Coconut source)
    "FormatError",  #622 (line in Coconut source)
    "open",  #623 (line in Coconut source)
    "close",  #624 (line in Coconut source)
    "withConnection",  #625 (line in Coconut source)
    "setTrace",  #626 (line in Coconut source)
    "Statement",  #627 (line in Coconut source)
    "openStatement",  #628 (line in Coconut source)
    "closeStatement",  #629 (line in Coconut source)
    "withStatement",  #630 (line in Coconut source)
    "bindParams",  #631 (line in Coconut source)
    "bindNamed",  #632 (line in Coconut source)
    "reset",  #633 (line in Coconut source)
    "withBind",  #634 (line in Coconut source)
    "columnCount",  #635 (line in Coconut source)
    "columnName",  #636 (line in Coconut source)
    "nextRow",  #637 (line in Coconut source)
    "nextRowWith",  #638 (line in Coconut source)
    "query",  #639 (line in Coconut source)
    "query_",  #640 (line in Coconut source)
    "queryNamed",  #641 (line in Coconut source)
    "queryWith",  #642 (line in Coconut source)
    "queryWith_",  #643 (line in Coconut source)
    "fold",  #644 (line in Coconut source)
    "fold_",  #645 (line in Coconut source)
    "foldNamed",  #646 (line in Coconut source)
    "execute",  #647 (line in Coconut source)
    "execute_",  #648 (line in Coconut source)
    "executeMany",  #649 (line in Coconut source)
    "executeNamed",  #650 (line in Coconut source)
    "lastInsertRowId",  #651 (line in Coconut source)
    "changes",  #652 (line in Coconut source)
    "totalChanges",  #653 (line in Coconut source)
    "withTransaction",  #654 (line in Coconut source)
    "withImmediateTransaction",  #655 (line in Coconut source)
    "withExclusiveTransaction",  #656 (line in Coconut source)
    "withSavepoint"]  #657 (line in Coconut source)
