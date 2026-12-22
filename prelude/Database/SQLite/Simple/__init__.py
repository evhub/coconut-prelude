#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa08fe0a

# Compiled with Coconut version 3.4.0-post_dev17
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
        return print_((adults, n))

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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #30 (line in Coconut source)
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
from prelude.Database.SQLite.Simple.FromRow import RowParser  #42 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import _convert  #42 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import field  #42 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromRow import fromRow  #42 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import Connection  #43 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import SQLError  #43 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #44 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToRow import toRow  #45 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import NamedParam  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Only  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Query  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLBlob  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLFloat  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLInteger  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLText  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _sql_data  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromOnly  #46 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromSQLData  #46 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    NamedParams: _coconut.typing.TypeAlias = '_coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Iterable[NamedParam]]'  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    NamedParams = _coconut_type_alias('NamedParams', '_coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Iterable[NamedParam]]', _coconut.globals())  #62 (line in Coconut source)



class FormatError(Exception):  #65 (line in Coconut source)
    """
    data FormatError = FormatError { fmtMessage :: String, fmtQuery :: Query, fmtParams :: [String] }
    -- the parameters aren't those of the query
    """  #69 (line in Coconut source)

    def __init__(self, fmtMessage: str, fmtQuery: str="", fmtParams: _coconut.typing.Sequence[str]=()):  #71 (line in Coconut source)
        super().__init__(fmtMessage, fmtQuery, fmtParams)  #72 (line in Coconut source)
        self.fmtMessage = fmtMessage  # NOQA (an exception's fields)  #73 (line in Coconut source)
        self.fmtQuery = fmtQuery  # NOQA (an exception's fields)  #74 (line in Coconut source)
        self.fmtParams = fmtParams  # NOQA (an exception's fields)  #75 (line in Coconut source)


    def __str__(self) -> str:  #77 (line in Coconut source)
        return "{_coconut_format_0} (in {_coconut_format_1!r}, with [{_coconut_format_2}])".format(_coconut_format_0=(self.fmtMessage), _coconut_format_1=(self.fmtQuery), _coconut_format_2=(', '.join(self.fmtParams)))  #77 (line in Coconut source)


# Connections:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #77 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def open(path: str) -> IO[Connection]:  #83 (line in Coconut source)
    """
    open :: String -> IO Connection
    -- ":memory:" is a new database that's only in memory; every statement is
    --  committed at once, unless it's in one of the transactions below
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(0), (lambda counter: (bind)(newIORef(frozendict()), (lambda functions: IO(lambda: Connection(  #89 (line in Coconut source)
        _sqlite3.connect(path, isolation_level=None, check_same_thread=False), counter, functions))))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open)  #83 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def close(conn: Connection) -> IO[Unit]:  #94 (line in Coconut source)
    """
    close :: Connection -> IO ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: conn.connectionHandle.close()))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def withConnection(path: str, action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #101 (line in Coconut source)
    """
    withConnection :: String -> (Connection -> IO a) -> IO a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(open(path), close, action)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnection)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def setTrace(conn: Connection, logger: Maybe[_coconut.typing.Callable[[str], IO[T.Any]]]) -> IO[Unit]:  #108 (line in Coconut source)
    """
    setTrace :: Connection -> Maybe (Text -> IO ()) -> IO ()
    -- runs logger on each statement as it's run
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #113 (line in Coconut source)
        const(()),  #114 (line in Coconut source)
        IO(lambda: conn.connectionHandle.set_trace_callback(maybe(None, lambda func: (lambda sql: unIO(func(sql))), logger))))  #113 (line in Coconut source)


# Statements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTrace)  #108 (line in Coconut source)


class Statement(_coconut.typing.NamedTuple("Statement", [("statementConnection", 'Connection'), ("statementQuery", 'str'), ("statementParams", 'IORef[T.Any]'), ("statementCursor", 'IORef[T.Any]')])):  #121 (line in Coconut source)
    """
    data Statement
    -- a query that can be run with several sets of parameters
    """  #127 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('statementConnection', 'statementQuery', 'statementParams', 'statementCursor')  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        statementConnection: Connection  #121 (line in Coconut source)
        statementQuery: str  #121 (line in Coconut source)
        statementParams: IORef[T.Any]  #121 (line in Coconut source)
        statementCursor: IORef[T.Any]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statementConnection, statementQuery, statementParams, statementCursor,) = _coconut.data_field_getters(4)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

    def __repr__(self) -> str:  #128 (line in Coconut source)
        return "<Statement {_coconut_format_0!r}>".format(_coconut_format_0=(self.statementQuery))  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statementConnection', 'statementQuery', 'statementParams', 'statementCursor'))  #128 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    ColumnIndex: _coconut.typing.TypeAlias = 'int'  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    ColumnIndex = _coconut_type_alias('ColumnIndex', 'int', _coconut.globals())  #131 (line in Coconut source)


# (strings, quoted names, comments, and names, none of which have parameters in them, and then parameters)
_PARAMS = _re.compile(  #134 (line in Coconut source)
    r"""'(?:[^']|'')*'|"(?:[^"]|"")*"|`(?:[^`]|``)*`|\[[^\]]*\]|--[^\n]*|/\*.*?(?:\*/|\Z)|[^\W\d][\w$]*"""  #135 (line in Coconut source)
    + r"|(\?\d*|[:@$]\w+)",  #136 (line in Coconut source)
    _re.DOTALL)  #137 (line in Coconut source)


def _params_of(sql: str) -> T.List[str]:  #141 (line in Coconut source)
    """The parameters of a query: each ? in it, and each name once."""  #142 (line in Coconut source)
    _coconut_where_found_0 = [m.group(1) for m in _PARAMS.finditer(sql) if m.group(1)]  #144 (line in Coconut source)


    return [name for i, name in enumerate(_coconut_where_found_0) if name == "?" or name not in _coconut_where_found_0[:i]]  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params_of)  #141 (line in Coconut source)


def _wrong_number(sql: str, wanted: T.List[str], shown: T.List[str]) -> FormatError:  #147 (line in Coconut source)
    return FormatError("SQL query contains {_coconut_format_0} params, but {_coconut_format_1} arguments given".format(_coconut_format_0=(len(wanted)), _coconut_format_1=(len(shown))), sql, shown)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong_number)  #147 (line in Coconut source)


def _positional(sql: str, params: T.Any) -> T.List[T.Any]:  #151 (line in Coconut source)
    """The values of sql's parameters, for sqlite3."""  #152 (line in Coconut source)
    row = toRow(params)  #153 (line in Coconut source)
    wanted = _params_of(sql)  #154 (line in Coconut source)
    if len(row) != len(wanted):  #155 (line in Coconut source)
        raise _wrong_number(sql, wanted, list(map(repr, row)))  #156 (line in Coconut source)
    named = [name for name in wanted if name != "?"]  #157 (line in Coconut source)
    if named:  #158 (line in Coconut source)
        raise FormatError(  #159 (line in Coconut source)
            "Only unnamed '?' query parameters are accepted, {_coconut_format_0!r} given".format(_coconut_format_0=(named[0])), sql, list(map(repr, row)))  #160 (line in Coconut source)
    return [fromSQLData(x) for x in row]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positional)  #151 (line in Coconut source)


def _named(sql: str, params: T.Any) -> T.Dict[str, T.Any]:  #165 (line in Coconut source)
    pairs = [  #166 (line in Coconut source)
        (name, toField(x)) for name, x in (params.items() if (isinstance)(params, _abc.Mapping) else params)]  #167 (line in Coconut source)
    shown = ["({_coconut_format_0!r},{_coconut_format_1!r})".format(_coconut_format_0=(name), _coconut_format_1=(x)) for name, x in pairs]  #169 (line in Coconut source)
    wanted = _params_of(sql)  #170 (line in Coconut source)
    if len(pairs) != len(wanted):  #171 (line in Coconut source)
        raise _wrong_number(sql, wanted, shown)  #172 (line in Coconut source)
    unknown = [name for name, _ in pairs if name not in wanted]  #173 (line in Coconut source)
    if unknown:  #174 (line in Coconut source)
        raise FormatError("Unknown named parameter {_coconut_format_0!r}".format(_coconut_format_0=(unknown[0])), sql, shown)  #175 (line in Coconut source)
    return {name[1:]: fromSQLData(x) for name, x in pairs}  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #165 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def openStatement(conn: Connection, sql: Query) -> IO[Statement]:  #179 (line in Coconut source)
    """
    openStatement :: Connection -> Query -> IO Statement
    -- (what's wrong with a query is only found once it's run, here)
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(None), (lambda params: (fmap)(_coconut_partial(Statement, conn, sql, params), newIORef(None))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openStatement)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def closeStatement(stmt: Statement) -> IO[Unit]:  #187 (line in Coconut source)
    """
    closeStatement :: Statement -> IO ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(reset)(stmt)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeStatement)  #187 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def withStatement(conn: Connection, sql: Query, action: _coconut.typing.Callable[[Statement], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #194 (line in Coconut source)
    """
    withStatement :: Connection -> Query -> (Statement -> IO a) -> IO a
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openStatement(conn, sql), closeStatement, action)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStatement)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def bindParams(stmt: Statement, params: T.Any) -> IO[Unit]:  #201 (line in Coconut source)
    """
    bind :: ToRow params => Statement -> params -> IO ()
    -- gives a statement its parameters (called bind in Haskell, which is
    --  (>>=) here)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_bound)(stmt, _coconut_complex_partial(_positional, {1: params}, 2, ()))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindParams)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def bindNamed(stmt: Statement, params: NamedParams) -> IO[Unit]:  #210 (line in Coconut source)
    """
    bindNamed :: Statement -> [NamedParam] -> IO ()
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_bound)(stmt, _coconut_complex_partial(_named, {1: params}, 2, ()))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindNamed)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _bound(stmt: Statement, params_for: _coconut.typing.Callable[[str], T.Any]) -> IO[Unit]:  #217 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: params_for(stmt.statementQuery)),  #218 (line in Coconut source)
        (lambda params: (seqM)(reset(stmt), writeIORef(stmt.statementParams, params))))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #217 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def reset(stmt: Statement) -> IO[Unit]:  #223 (line in Coconut source)
    """
    reset :: Statement -> IO ()
    -- to run it again from the start, with the same parameters unless others
    --  are given
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(stmt.statementCursor),  #229 (line in Coconut source)
        (lambda cursor: IO.__pure__(()) if cursor is None else (seqM)(IO(lambda: cursor.close()), writeIORef(  #230 (line in Coconut source)
            stmt.statementCursor, None))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #223 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def withBind(stmt: Statement, params: T.Any, action: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #236 (line in Coconut source)
    """
    withBind :: ToRow params => Statement -> params -> IO a -> IO a
    -- resets the statement afterwards
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(bindParams(stmt, params), ((finally_)(action, reset(stmt))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBind)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _started(stmt: Statement) -> IO[_sqlite3.Cursor]:  #244 (line in Coconut source)
    """The cursor of a statement, which runs it if it hasn't been."""  #245 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(stmt.statementCursor), (lambda cursor: (  #246 (line in Coconut source)
        IO.__pure__(cursor) if cursor is not None  #247 (line in Coconut source)
        else (bind)((bind)(readIORef(stmt.statementParams), (lambda params: _run(stmt, params)))  #248 (line in Coconut source)
            , (lambda new: (seqM)(writeIORef(stmt.statementCursor, new), IO.__pure__(new)))))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #244 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _run(stmt: Statement, params: T.Any) -> IO[_sqlite3.Cursor]:  #254 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: stmt.statementConnection.connectionHandle.execute(  #255 (line in Coconut source)
        stmt.statementQuery, _positional(stmt.statementQuery, ()) if params is None else params))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #254 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def columnCount(stmt: Statement) -> IO[ColumnIndex]:  #260 (line in Coconut source)
    """
    columnCount :: Statement -> IO ColumnIndex
    -- (here, this and columnName start running the statement)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cursor: len((() if (__coconut_none_coalesce_0__ := cursor.description) is None else __coconut_none_coalesce_0__)), _started(stmt))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnCount)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def columnName(stmt: Statement, i: ColumnIndex) -> IO[str]:  #268 (line in Coconut source)
    """
    columnName :: Statement -> ColumnIndex -> IO Text
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt), (lambda cursor: IO(lambda: _name_at((() if (__coconut_none_coalesce_1__ := cursor.description) is None else __coconut_none_coalesce_1__), i))))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnName)  #268 (line in Coconut source)


def _name_at(columns: T.Any, i: int) -> str:  #275 (line in Coconut source)
    if not 0 <= i < len(columns):  #276 (line in Coconut source)
        raise IndexError("Column index {_coconut_format_0} out of bounds".format(_coconut_format_0=(i)))  #277 (line in Coconut source)
    return columns[i][0]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_at)  #275 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #281 (line in Coconut source)
    @_coconut.typing.overload  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def nextRow(tp: type[_coconut_typevar_A_3], stmt: Statement) -> IO[Maybe[_coconut_typevar_A_3]]:  #281 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
    @_coconut.typing.overload  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def nextRow(tp: T.Any, stmt: Statement) -> IO[Maybe[T.Any]]:  #281 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def nextRow(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('0 tp, stmt')  #285 (line in Coconut source)
    def nextRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    nextRow :: FromRow r => Statement -> IO (Maybe r)
    -- the next row as a tp, or Nothing if there are no more
    """  #281 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_0:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_sentinel  #288 (line in Coconut source)
                tp = _coconut_sentinel  #288 (line in Coconut source)
                stmt = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stmt" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #288 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stmt")  #288 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #288 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_match_temp_1  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_0 = True  #288 (line in Coconut source)
            if _coconut_match_check_0:  #288 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #288 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #288 (line in Coconut source)

                return _coconut_tail_call_of(nextRowWith)(fromRow(tp), stmt)  #288 (line in Coconut source)



        if _coconut_match_check_0 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nextRow[A]:', _coconut_match_args)  #281 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def nextRowWith(parser: RowParser[_coconut_typevar_A_4], stmt: Statement) -> IO[Maybe[_coconut_typevar_A_4]]:  #291 (line in Coconut source)
    """
    nextRowWith :: RowParser r -> Statement -> IO (Maybe r)
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt), (lambda cursor: IO(lambda: _next_from(cursor, parser))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextRowWith)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _next_from(cursor: _sqlite3.Cursor, parser: RowParser[T.Any]) -> Maybe[T.Any]:  #298 (line in Coconut source)
    _coconut_where_row_0 = cursor.fetchone()  #300 (line in Coconut source)


# Queries:


    if _coconut_where_row_0 is None:  #299 (line in Coconut source)
        return nothing  #299 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_convert(parser, tuple(map(_sql_data, _coconut_where_row_0))))  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_from)  #298 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def _with_params(  #306 (line in Coconut source)
    conn: Connection, sql: str, set_params: _coconut.typing.Callable[[Statement], IO[Unit]], action: _coconut.typing.Callable[[Statement], IO[_coconut_typevar_A_5]]  #307 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #308 (line in Coconut source)
    return _coconut_tail_call_of(withStatement)(conn, sql, lambda stmt: (seqM)(set_params(stmt), action(stmt)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_params)  #306 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def _all_rows(parser: RowParser[_coconut_typevar_A_6], stmt: Statement) -> IO[T.List[_coconut_typevar_A_6]]:  #312 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_started(stmt), (lambda cursor: IO(lambda: [_convert(parser, tuple(map(_sql_data, row))) for row in cursor])))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_rows)  #312 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #316 (line in Coconut source)
    @_coconut.typing.overload  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def query(tp: type[_coconut_typevar_A_7], conn: Connection, sql: Query, params: T.Any) -> IO[T.List[_coconut_typevar_A_7]]:  #316 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
    @_coconut.typing.overload  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def query(tp: T.Any, conn: Connection, sql: Query, params: T.Any) -> IO[T.List[T.Any]]:  #316 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def query(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql, params')  #320 (line in Coconut source)
    def query(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """
    query :: (ToRow q, FromRow r) => Connection -> Query -> q -> IO [r]
    -- every row, each as a tp
    """  #316 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_1:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #323 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_sentinel  #323 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_sentinel  #323 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #323 (line in Coconut source)
                tp = _coconut_sentinel  #323 (line in Coconut source)
                conn = _coconut_sentinel  #323 (line in Coconut source)
                sql = _coconut_sentinel  #323 (line in Coconut source)
                params = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("params" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #323 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #323 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #323 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("params")  #323 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #323 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_3  #323 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_4  #323 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_5  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #323 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #323 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #323 (line in Coconut source)
                params = _coconut_match_set_name_params  #323 (line in Coconut source)

                return _coconut_tail_call_of(queryWith)(fromRow(tp), conn, sql, params)  #323 (line in Coconut source)



        if _coconut_match_check_1 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def query[A]:', _coconut_match_args)  #316 (line in Coconut source)




if TYPE_CHECKING:  #326 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #326 (line in Coconut source)
    @_coconut.typing.overload  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def query_(tp: type[_coconut_typevar_A_8], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_8]]:  #326 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #326 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #326 (line in Coconut source)
    @_coconut.typing.overload  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def query_(tp: T.Any, conn: Connection, sql: Query) -> IO[T.List[T.Any]]:  #326 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #326 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def query_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #326 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #326 (line in Coconut source)
else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql')  #330 (line in Coconut source)
    def query_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """
    query_ :: FromRow r => Connection -> Query -> IO [r]
    -- of a query without parameters
    """  #326 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #333 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_sentinel  #333 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_sentinel  #333 (line in Coconut source)
                tp = _coconut_sentinel  #333 (line in Coconut source)
                conn = _coconut_sentinel  #333 (line in Coconut source)
                sql = _coconut_sentinel  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #333 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #333 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #333 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #333 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_7  #333 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_8  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #333 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #333 (line in Coconut source)

                return _coconut_tail_call_of(queryWith)(fromRow(tp), conn, sql, ())  #333 (line in Coconut source)



        if _coconut_match_check_2 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def query_[A]:', _coconut_match_args)  #326 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #336 (line in Coconut source)
    @_coconut.typing.overload  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def queryNamed(tp: type[_coconut_typevar_A_9], conn: Connection, sql: Query, params: NamedParams) -> IO[T.List[_coconut_typevar_A_9]]:  #336 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #336 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #336 (line in Coconut source)
    @_coconut.typing.overload  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def queryNamed(tp: T.Any, conn: Connection, sql: Query, params: NamedParams) -> IO[T.List[T.Any]]:  #336 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #336 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def queryNamed(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #336 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 tp, conn, sql, params')  #339 (line in Coconut source)
    def queryNamed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    queryNamed :: FromRow r => Connection -> Query -> [NamedParam] -> IO [r]
    """  #336 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        if not _coconut_match_check_3:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #342 (line in Coconut source)
                tp = _coconut_sentinel  #342 (line in Coconut source)
                conn = _coconut_sentinel  #342 (line in Coconut source)
                sql = _coconut_sentinel  #342 (line in Coconut source)
                params = _coconut_sentinel  #342 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sql" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("params" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #342 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conn")  #342 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sql")  #342 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("params")  #342 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #342 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_10  #342 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_11  #342 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_12  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_3 = True  #342 (line in Coconut source)
            if _coconut_match_check_3:  #342 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #342 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #342 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #342 (line in Coconut source)
                params = _coconut_match_set_name_params  #342 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _coconut_partial(_all_rows, fromRow(tp)))  #342 (line in Coconut source)



        if _coconut_match_check_3 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryNamed[A]:', _coconut_match_args)  #336 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def queryWith(parser: RowParser[_coconut_typevar_A_10], conn: Connection, sql: Query, params: T.Any) -> IO[T.List[_coconut_typevar_A_10]]:  #345 (line in Coconut source)
    """
    queryWith :: ToRow q => RowParser r -> Connection -> Query -> q -> IO [r]
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _coconut_partial(_all_rows, parser))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith)  #345 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def queryWith_(parser: RowParser[_coconut_typevar_A_11], conn: Connection, sql: Query) -> IO[T.List[_coconut_typevar_A_11]]:  #352 (line in Coconut source)
    """
    queryWith_ :: RowParser r -> Connection -> Query -> IO [r]
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(queryWith)(parser, conn, sql, ())  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryWith_)  #352 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def fold(  #359 (line in Coconut source)
    tp: T.Any, conn: Connection, sql: Query, params: T.Any, initial: _coconut_typevar_B_0, func: _coconut.typing.Callable[[_coconut_typevar_B_0, T.Any], IO[_coconut_typevar_B_0]],  #360 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_0]:  #361 (line in Coconut source)
    """
    fold :: (FromRow row, ToRow params) => Connection -> Query -> params -> a -> (a -> row -> IO a) -> IO a
    -- one row at a time, for when there are too many to have at once
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _coconut_partial(_folded, fromRow(tp), func, initial))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #359 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def fold_(tp: T.Any, conn: Connection, sql: Query, initial: _coconut_typevar_B_1, func: _coconut.typing.Callable[[_coconut_typevar_B_1, T.Any], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #369 (line in Coconut source)
    """
    fold_ :: FromRow row => Connection -> Query -> a -> (a -> row -> IO a) -> IO a
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(fold)(tp, conn, sql, (), initial, func)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #369 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def foldNamed(  #376 (line in Coconut source)
    tp: T.Any, conn: Connection, sql: Query, params: NamedParams, initial: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_B_2, T.Any], IO[_coconut_typevar_B_2]],  #377 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_2]:  #378 (line in Coconut source)
    """
    foldNamed :: FromRow row => Connection -> Query -> [NamedParam] -> a -> (a -> row -> IO a) -> IO a
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_with_params)(conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _coconut_partial(_folded, fromRow(tp), func, initial))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldNamed)  #376 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _folded(parser: RowParser[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]], acc: T.Any, stmt: Statement) -> IO[T.Any]:  #385 (line in Coconut source)
    return _coconut_tail_call_of((bind))(nextRowWith(parser, stmt), _coconut_lambda_partial(maybe,  #386 (line in Coconut source)
        IO.__pure__(acc), lambda row: (bind)(func(acc, row), (lambda new: _folded(parser, func, new, stmt)))))  #387 (line in Coconut source)


# Statements that don't return results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #385 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def execute(conn: Connection, sql: Query, params: T.Any) -> IO[Unit]:  #394 (line in Coconut source)
    """
    execute :: ToRow q => Connection -> Query -> q -> IO ()
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _with_params(conn, sql, _coconut_complex_partial(bindParams, {1: params}, 2, ()), _started))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def execute_(conn: Connection, sql: Query) -> IO[Unit]:  #401 (line in Coconut source)
    """
    execute_ :: Connection -> Query -> IO ()
    -- of a query without parameters
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(execute)(conn, sql, ())  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute_)  #401 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def executeMany(conn: Connection, sql: Query, rows: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #409 (line in Coconut source)
    """
    executeMany :: ToRow q => Connection -> Query -> [q] -> IO ()
    -- runs sql with each of rows (which is much faster in a transaction)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), IO(lambda: conn.connectionHandle.executemany(sql, map(_coconut_partial(_positional, sql), rows)).close()))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeMany)  #409 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def executeNamed(conn: Connection, sql: Query, params: NamedParams) -> IO[Unit]:  #417 (line in Coconut source)
    """
    executeNamed :: Connection -> Query -> [NamedParam] -> IO ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _with_params(conn, sql, _coconut_complex_partial(bindNamed, {1: params}, 2, ()), _started))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeNamed)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def lastInsertRowId(conn: Connection) -> IO[int]:  #424 (line in Coconut source)
    """
    lastInsertRowId :: Connection -> IO Int64
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT last_insert_rowid()")  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastInsertRowId)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def changes(conn: Connection) -> IO[int]:  #431 (line in Coconut source)
    """
    changes :: Connection -> IO Int
    -- how many rows the last INSERT, UPDATE, or DELETE changed
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT changes()")  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes)  #431 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def totalChanges(conn: Connection) -> IO[int]:  #439 (line in Coconut source)
    """
    totalChanges :: Connection -> IO Int
    -- how many rows have been changed since the connection was opened
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_number)(conn, "SELECT total_changes()")  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalChanges)  #439 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _number(conn: Connection, sql: str) -> IO[int]:  #447 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), query_(int, conn, sql))  #447 (line in Coconut source)


# Transactions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #447 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def _transaction(conn: Connection, begin: str, commit: str, rollback: _coconut.typing.Sequence[str], action: IO[_coconut_typevar_A_12]) -> IO[_coconut_typevar_A_12]:  #453 (line in Coconut source)
    _coconut_where_undo_0 = (bind)(IO(lambda: conn.connectionHandle.in_transaction),  #458 (line in Coconut source)
        (lambda still_open: mapM_(_coconut_partial(execute_, conn), rollback if still_open else [])))  #459 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: (seqM)(execute_(conn, begin),  #454 (line in Coconut source)
        ((onException)(((bind)(restore(action), (lambda x: (fmap)(const(x), execute_(conn, commit))))), _coconut_where_undo_0))))  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transaction)  #453 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def withTransaction(conn: Connection, action: IO[_coconut_typevar_A_13]) -> IO[_coconut_typevar_A_13]:  #463 (line in Coconut source)
    """
    withTransaction :: Connection -> IO a -> IO a
    -- does all of action or, if it raises an exception, none of it; for one
    --  inside of another, use withSavepoint
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(conn, "BEGIN TRANSACTION", "COMMIT TRANSACTION", ["ROLLBACK TRANSACTION",], action)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransaction)  #463 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def withImmediateTransaction(conn: Connection, action: IO[_coconut_typevar_A_14]) -> IO[_coconut_typevar_A_14]:  #472 (line in Coconut source)
    """
    withImmediateTransaction :: Connection -> IO a -> IO a
    -- nothing else can write to the database from the start
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(conn, "BEGIN IMMEDIATE TRANSACTION", "COMMIT TRANSACTION", ["ROLLBACK TRANSACTION",], action)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImmediateTransaction)  #472 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def withExclusiveTransaction(conn: Connection, action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #480 (line in Coconut source)
    """
    withExclusiveTransaction :: Connection -> IO a -> IO a
    -- nor read from it
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_transaction)(conn, "BEGIN EXCLUSIVE TRANSACTION", "COMMIT TRANSACTION", ["ROLLBACK TRANSACTION",], action)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExclusiveTransaction)  #480 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #488 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def withSavepoint(conn: Connection, action: IO[_coconut_typevar_A_16]) -> IO[_coconut_typevar_A_16]:  #488 (line in Coconut source)
    """
    withSavepoint :: Connection -> IO a -> IO a
    -- like withTransaction, but can be nested
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef(conn.connectionTempNameCounter, lambda n: (n + 1, n)).__bind__)(_coconut_partial(_savepoint, conn, action))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSavepoint)  #488 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def _savepoint(conn: Connection, action: IO[_coconut_typevar_A_17], n: int) -> IO[_coconut_typevar_A_17]:  #496 (line in Coconut source)
    _coconut_where_name_0 = "sqlite_simple_savepoint_{_coconut_format_0}".format(_coconut_format_0=(n))  #498 (line in Coconut source)


    return _coconut_tail_call_of(_transaction)(conn, "SAVEPOINT {_coconut_format_0}".format(_coconut_format_0=(_coconut_where_name_0)), "RELEASE {_coconut_format_0}".format(_coconut_format_0=(_coconut_where_name_0)), ["ROLLBACK TO {_coconut_format_0}".format(_coconut_format_0=(_coconut_where_name_0)), "RELEASE {_coconut_format_0}".format(_coconut_format_0=(_coconut_where_name_0))], action)  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_savepoint)  #496 (line in Coconut source)


__all__ = [  #501 (line in Coconut source)
    "Connection",  #502 (line in Coconut source)
    "NamedParam",  #503 (line in Coconut source)
    "Only",  #504 (line in Coconut source)
    "fromOnly",  #505 (line in Coconut source)
    "Query",  #506 (line in Coconut source)
    "SQLData",  #507 (line in Coconut source)
    "SQLInteger",  #508 (line in Coconut source)
    "SQLFloat",  #509 (line in Coconut source)
    "SQLText",  #510 (line in Coconut source)
    "SQLBlob",  #511 (line in Coconut source)
    "SQLNull",  #512 (line in Coconut source)
    "ResultError",  #513 (line in Coconut source)
    "Incompatible",  #514 (line in Coconut source)
    "UnexpectedNull",  #515 (line in Coconut source)
    "ConversionFailed",  #516 (line in Coconut source)
    "RowParser",  #517 (line in Coconut source)
    "field",  #518 (line in Coconut source)
    "fromRow",  #519 (line in Coconut source)
    "toRow",  #520 (line in Coconut source)
    "SQLError",  #521 (line in Coconut source)
    "ColumnIndex",  #522 (line in Coconut source)
    "NamedParams",  #523 (line in Coconut source)
    "FormatError",  #524 (line in Coconut source)
    "open",  #525 (line in Coconut source)
    "close",  #526 (line in Coconut source)
    "withConnection",  #527 (line in Coconut source)
    "setTrace",  #528 (line in Coconut source)
    "Statement",  #529 (line in Coconut source)
    "openStatement",  #530 (line in Coconut source)
    "closeStatement",  #531 (line in Coconut source)
    "withStatement",  #532 (line in Coconut source)
    "bindParams",  #533 (line in Coconut source)
    "bindNamed",  #534 (line in Coconut source)
    "reset",  #535 (line in Coconut source)
    "withBind",  #536 (line in Coconut source)
    "columnCount",  #537 (line in Coconut source)
    "columnName",  #538 (line in Coconut source)
    "nextRow",  #539 (line in Coconut source)
    "nextRowWith",  #540 (line in Coconut source)
    "query",  #541 (line in Coconut source)
    "query_",  #542 (line in Coconut source)
    "queryNamed",  #543 (line in Coconut source)
    "queryWith",  #544 (line in Coconut source)
    "queryWith_",  #545 (line in Coconut source)
    "fold",  #546 (line in Coconut source)
    "fold_",  #547 (line in Coconut source)
    "foldNamed",  #548 (line in Coconut source)
    "execute",  #549 (line in Coconut source)
    "execute_",  #550 (line in Coconut source)
    "executeMany",  #551 (line in Coconut source)
    "executeNamed",  #552 (line in Coconut source)
    "lastInsertRowId",  #553 (line in Coconut source)
    "changes",  #554 (line in Coconut source)
    "totalChanges",  #555 (line in Coconut source)
    "withTransaction",  #556 (line in Coconut source)
    "withImmediateTransaction",  #557 (line in Coconut source)
    "withExclusiveTransaction",  #558 (line in Coconut source)
    "withSavepoint"]  #559 (line in Coconut source)
