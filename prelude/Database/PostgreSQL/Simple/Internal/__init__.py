#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7541de6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Database/PostgreSQL/Simple/Internal/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Internal: connections, what can go wrong with
them, and putting parameters into queries.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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


import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.ok import Errors  #11 (line in Coconut source)
from prelude.base.ok import Ok  #11 (line in Coconut source)
from prelude.base.ok import Result  #11 (line in Coconut source)
from prelude.base.rows import RowParser  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.rows import numFieldsRemaining  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #14 (line in Coconut source)
from prelude.Control.Exception import bracket  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #16 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import AuthenticationError  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import ConninfoError  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Diagnostics  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import LibPQError  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Oid  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import connectdb  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import escapeByteaConn  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import escapeIdentifier  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import escapeStringConn  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import exec_  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import finish  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import isConnected  #17 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Query  #32 (line in Coconut source)


# Exceptions:


class SomePostgreSqlException(Exception):  #38 (line in Coconut source)
    """
    data SomePostgreSqlException
    -- any of this package's own exceptions; one about the connection itself
    --  (which has been lost, for example) is LibPQ's LibPQError, an IOError
    """  #43 (line in Coconut source)


class SqlError(SomePostgreSqlException):  #46 (line in Coconut source)
    """
    data SqlError = SqlError { sqlState, sqlExecStatus, sqlErrorMsg, sqlErrorDetail, sqlErrorHint }
    -- what the database said was wrong: sqlState is one of the codes in
    --  PostgreSQL's documentation, such as "23505", and diagnostics has
    --  whatever else it said (see LibPQ's DiagField)
    """  #52 (line in Coconut source)

    def __init__(  #54 (line in Coconut source)
        self,  #55 (line in Coconut source)
        sqlState: str="",  #56 (line in Coconut source)
        sqlExecStatus: PQ.ExecStatus=PQ.FatalError(),  #57 (line in Coconut source)
        sqlErrorMsg: str="",  #58 (line in Coconut source)
        sqlErrorDetail: str="",  #59 (line in Coconut source)
        sqlErrorHint: str="",  #60 (line in Coconut source)
        diagnostics: Diagnostics=frozendict()  #61 (line in Coconut source)
        ) -> None:  #62 (line in Coconut source)
        super().__init__(  #63 (line in Coconut source)
            sqlState,  #64 (line in Coconut source)
            sqlExecStatus,  #65 (line in Coconut source)
            sqlErrorMsg,  #66 (line in Coconut source)
            sqlErrorDetail,  #67 (line in Coconut source)
            sqlErrorHint,  #68 (line in Coconut source)
            diagnostics)  #69 (line in Coconut source)
        self.sqlState = sqlState  # NOQA (an exception's fields)  #71 (line in Coconut source)
        self.sqlExecStatus = sqlExecStatus  # NOQA (an exception's fields)  #72 (line in Coconut source)
        self.sqlErrorMsg = sqlErrorMsg  # NOQA (an exception's fields)  #73 (line in Coconut source)
        self.sqlErrorDetail = sqlErrorDetail  # NOQA (an exception's fields)  #74 (line in Coconut source)
        self.sqlErrorHint = sqlErrorHint  # NOQA (an exception's fields)  #75 (line in Coconut source)
        self.diagnostics = diagnostics  # NOQA (an exception's fields)  #76 (line in Coconut source)


    def __str__(self) -> str:  #78 (line in Coconut source)
        return "\n".join([  #78 (line in Coconut source)
            self.sqlErrorMsg + (f" [{self.sqlState}]" if self.sqlState else ""), *(  #79 (line in Coconut source)
                f"{label}: {said}"  #81 (line in Coconut source)
                for label,  #82 (line in Coconut source)
                said in (("DETAIL", self.sqlErrorDetail), ("HINT", self.sqlErrorHint))  #83 (line in Coconut source)
                if said)])  #84 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

class QueryError(SomePostgreSqlException):  #89 (line in Coconut source)
    """
    data QueryError = QueryError { qeMessage :: String, qeQuery :: Query }
    -- a query that isn't the kind that a function is for
    """  #93 (line in Coconut source)

    def __init__(self, qeMessage: str, qeQuery: Query="") -> None:  #95 (line in Coconut source)
        super().__init__(qeMessage, qeQuery)  #96 (line in Coconut source)
        self.qeMessage = qeMessage  # NOQA (an exception's fields)  #97 (line in Coconut source)
        self.qeQuery = qeQuery  # NOQA (an exception's fields)  #98 (line in Coconut source)


    def __str__(self) -> str:  #100 (line in Coconut source)
        return f"{self.qeMessage} (in {self.qeQuery!r})"  #100 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #100 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)

class FormatError(SomePostgreSqlException):  #103 (line in Coconut source)
    """
    data FormatError = FormatError { fmtMessage :: String, fmtQuery :: Query, fmtParams :: [ByteString] }
    -- the parameters aren't those of the query
    """  #107 (line in Coconut source)

    def __init__(  #109 (line in Coconut source)
        self,  #110 (line in Coconut source)
        fmtMessage: str,  #111 (line in Coconut source)
        fmtQuery: Query="",  #112 (line in Coconut source)
        fmtParams: _coconut.typing.Sequence[bytes]=()  #113 (line in Coconut source)
        ) -> None:  #114 (line in Coconut source)
        super().__init__(fmtMessage, fmtQuery, fmtParams)  #115 (line in Coconut source)
        self.fmtMessage = fmtMessage  # NOQA (an exception's fields)  #116 (line in Coconut source)
        self.fmtQuery = fmtQuery  # NOQA (an exception's fields)  #117 (line in Coconut source)
        self.fmtParams = fmtParams  # NOQA (an exception's fields)  #118 (line in Coconut source)


    def __str__(self) -> str:  #120 (line in Coconut source)
        return (f"{self.fmtMessage} (in {self.fmtQuery!r}, with {list(self.fmtParams)!r})")  #121 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #120 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #120 (line in Coconut source)

def fatalError(msg: str) -> SqlError:  #125 (line in Coconut source)
    """
    fatalError :: ByteString -> SqlError
    """  #128 (line in Coconut source)
    return SqlError("", PQ.FatalError(), msg)  #129 (line in Coconut source)


#: disconnectedError :: SqlError
#: -- of a connection that was closed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fatalError)  #125 (line in Coconut source)


disconnectedError = _coconut_partial(fatalError, "connection disconnected")  #134 (line in Coconut source)


def _error_of(  #137 (line in Coconut source)
    diagnostics: Diagnostics,  #138 (line in Coconut source)
    status: PQ.ExecStatus=PQ.FatalError()  #139 (line in Coconut source)
    ) -> SqlError:  #140 (line in Coconut source)
    _coconut_where_part_0 = lambda code: diagnostics.get(code, b"").decode("utf-8", "replace")  #142 (line in Coconut source)


    return SqlError(_coconut_where_part_0(b"C"), status, _coconut_where_part_0(b"M"), _coconut_where_part_0(b"D"), _coconut_where_part_0(b"H"), diagnostics)  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_of)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def throwResultError(result: PQ.Result) -> IO[T.Any]:  #145 (line in Coconut source)
    """
    throwResultError :: ByteString -> Result -> ExecStatus -> IO a
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(_error_of(result.diagnostics, result.status))  #149 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwResultError)  #145 (line in Coconut source)


class ConnectInfo(_coconut.NamedTuple("ConnectInfo", [("connectHost", 'str'), ("connectPort", 'int'), ("connectUser", 'str'), ("connectPassword", 'str'), ("connectDatabase", 'str')])):  #155 (line in Coconut source)
    """
    data ConnectInfo = ConnectInfo { connectHost, connectPort, connectUser, connectPassword, connectDatabase }
    """  #164 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('connectHost', 'connectPort', 'connectUser', 'connectPassword', 'connectDatabase')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        connectHost: str  #155 (line in Coconut source)
        connectPort: int  #155 (line in Coconut source)
        connectUser: str  #155 (line in Coconut source)
        connectPassword: str  #155 (line in Coconut source)
        connectDatabase: str  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectHost, connectPort, connectUser, connectPassword, connectDatabase,) = _coconut.data_field_getters(5)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    def __new__(cls,  #155 (line in Coconut source)
        connectHost: str="127.0.0.1",  #156 (line in Coconut source)
        connectPort: int=5432,  #157 (line in Coconut source)
        connectUser: str="postgres",  #158 (line in Coconut source)
        connectPassword: str="",  #159 (line in Coconut source)
        connectDatabase: str=""):  #160 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectHost, connectPort, connectUser, connectPassword, connectDatabase))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #155 (line in Coconut source)
        _field_defaults = {"connectHost": __new__.__defaults__[0], "connectPort": __new__.__defaults__[1], "connectUser": __new__.__defaults__[2], "connectPassword": __new__.__defaults__[3], "connectDatabase": __new__.__defaults__[4]}  #155 (line in Coconut source)
    __record_syntax__ = True  #165 (line in Coconut source)


    #: defaultConnectInfo :: ConnectInfo
    #: -- postgres, without a password, on this machine
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectHost', 'connectPort', 'connectUser', 'connectPassword', 'connectDatabase'))  #165 (line in Coconut source)

defaultConnectInfo: ConnectInfo = ConnectInfo()  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


class Connection():  #173 (line in Coconut source)
    """
    data Connection
    -- a connection, which any number of threads can use, one after the other;
    --  a transaction is the whole connection's, though, so threads that need
    --  their own should have a connection each, from a Data.Pool
    """  #179 (line in Coconut source)
    __slots__ = ("connectionHandle", "connectionObjects", "connectionTempNameCounter")  #180 (line in Coconut source)

    def __init__(self, handle: MVar[PQ.Connection], counter: IORef[int]) -> None:  #182 (line in Coconut source)
        self.connectionHandle = handle  # NOQA (a connection's fields)  #183 (line in Coconut source)
        #: the types that aren't in every database, by their Oids
        self.connectionObjects: dict[Oid, T.Any] = {}  # NOQA (a connection's fields)  #185 (line in Coconut source)
        self.connectionTempNameCounter = counter  # NOQA (a connection's fields)  #186 (line in Coconut source)


    def __repr__(self) -> str:  #188 (line in Coconut source)
        return "<Connection>"  #188 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #188 (line in Coconut source)

def _setting(name: str, value: str) -> str:  #191 (line in Coconut source)
    escaped = value.replace("\\", "\\\\").replace("'", "\\'")  #192 (line in Coconut source)
    return f"{name}='{escaped}'"  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #191 (line in Coconut source)


def postgreSQLConnectionString(info: ConnectInfo) -> str:  #196 (line in Coconut source)
    """
    postgreSQLConnectionString :: ConnectInfo -> ByteString
    """  #199 (line in Coconut source)
    return " ".join((_setting(name, value) for name, value in [  #200 (line in Coconut source)
        ("host", info.connectHost),  #201 (line in Coconut source)
        ("port", str(info.connectPort) if info.connectPort > 0 else ""),  #202 (line in Coconut source)
        ("user", info.connectUser),  #203 (line in Coconut source)
        ("password", info.connectPassword),  #204 (line in Coconut source)
        ("dbname", info.connectDatabase)  #205 (line in Coconut source)
        ] if value))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postgreSQLConnectionString)  #196 (line in Coconut source)


def _connected(connstr: _coconut.typing.Union[str, bytes]) -> PQ.Connection:  #209 (line in Coconut source)
    try:  #210 (line in Coconut source)
        return unIO(connectdb(connstr))  #211 (line in Coconut source)
    except (LibPQError, AuthenticationError, ConninfoError) as err:  #212 (line in Coconut source)
        error = _error_of(getattr(err, "diagnostics", frozendict()))  #213 (line in Coconut source)
        # (which says where it was connecting to)
        error.sqlErrorMsg = str(err)  # NOQA (an exception's fields)  #215 (line in Coconut source)
        raise error from err  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def connectPostgreSQL(connstr: _coconut.typing.Union[str, bytes]) -> IO[Connection]:  #219 (line in Coconut source)
    """
    connectPostgreSQL :: ByteString -> IO Connection
    -- given as "host=localhost dbname=app user=me password=secret" or
    --  "postgresql://me:secret@localhost/app"; what's left out comes from the
    --  environment (PGHOST, PGUSER, PGPASSWORD, …), or is the usual: a socket
    --  on this machine, and the user's own name
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)((bind)(IO(lambda: _connected(connstr)), newMVar),  #227 (line in Coconut source)
        (lambda handle: (fmap)(_coconut_partial(Connection, handle), newIORef(0)))),  #228 (line in Coconut source)
        (lambda conn: (fmap)(const(conn), execute_(conn, _SETTINGS))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectPostgreSQL)  #219 (line in Coconut source)


_SETTINGS = "SET datestyle TO ISO;SET client_encoding TO UTF8;SET standard_conforming_strings TO on"  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def connect(info: ConnectInfo) -> IO[Connection]:  #235 (line in Coconut source)
    """
    connect :: ConnectInfo -> IO Connection
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(connectPostgreSQL)(postgreSQLConnectionString(info))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #235 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def withConnect(info: ConnectInfo, action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #242 (line in Coconut source)
    """
    withConnect :: ConnectInfo -> (Connection -> IO c) -> IO c
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(connect(info), close, action)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnect)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def close(conn: Connection) -> IO[Unit]:  #249 (line in Coconut source)
    """
    close :: Connection -> IO ()
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(conn.connectionHandle, finish)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #249 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def withConnection(conn: Connection, action: _coconut.typing.Callable[[PQ.Connection], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #256 (line in Coconut source)
    """
    withConnection :: Connection -> (PQ.Connection -> IO a) -> IO a
    -- while no other thread uses it
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(  #261 (line in Coconut source)
        conn.connectionHandle,  #262 (line in Coconut source)
        lambda handle: action(handle) if isConnected(handle) else throwIO(  #263 (line in Coconut source)
            disconnectedError()))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnection)  #256 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def newTempName(conn: Connection) -> IO[Query]:  #269 (line in Coconut source)
    """
    newTempName :: Connection -> IO Query
    -- a name that the connection hasn't used
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #274 (line in Coconut source)
        lambda n: f"temp{n}",  #275 (line in Coconut source)
        atomicModifyIORef(conn.connectionTempNameCounter, lambda n: (n + 1, n + 1)))  #274 (line in Coconut source)


# Running queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTempName)  #269 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def exec(conn: Connection, sql: _coconut.typing.Union[str, bytes]) -> IO[PQ.Result]:  #282 (line in Coconut source)
    """
    exec :: Connection -> ByteString -> IO Result
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(withConnection)(conn, _coconut_complex_partial(exec_, {1: sql}, 2, ()))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def execute_(conn: Connection, sql: _coconut.typing.Union[Query, bytes]) -> IO[int]:  #289 (line in Coconut source)
    """
    execute_ :: Connection -> Query -> IO Int64
    -- runs a statement without parameters or results, and says how many rows
    --  it changed. It can also be several, with semicolons between them, which
    --  are then done together or not at all
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of((bind))(exec(conn, sql), _coconut_partial(finishExecute, _shown_query(sql)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute_)  #289 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _shown_query(sql: _coconut.typing.Union[str, bytes]) -> str:  #299 (line in Coconut source)
    if (isinstance)(sql, str):  #300 (line in Coconut source)
        return sql  #300 (line in Coconut source)
    return _coconut_tail_call_of(sql.decode)("utf-8", "replace")  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_query)  #299 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def finishExecute(sql: Query, result: PQ.Result) -> IO[int]:  #304 (line in Coconut source)
    """
    finishExecute :: Connection -> Query -> Result -> IO Int64
    """  #307 (line in Coconut source)
    _coconut_case_match_to_0 = result.status  #308 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #309 (line in Coconut source)
    if TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #309 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, PQ.CommandOk):  #309 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, PQ.CommandOk, 'PQ.CommandOk', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #309 (line in Coconut source)
            _coconut_case_match_check_0 = True  #309 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #309 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(maybe(0, ident, PQ.cmdTuples(result)))  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PQ.TuplesOk):  #311 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, PQ.TuplesOk, 'PQ.TuplesOk', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #311 (line in Coconut source)
                _coconut_case_match_check_0 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(  #312 (line in Coconut source)
                QueryError(  #313 (line in Coconut source)
                    f"execute resulted in {len(result.columns)}-column result", sql))  #314 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #317 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #317 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PQ.EmptyQuery):  #317 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, PQ.EmptyQuery, 'PQ.EmptyQuery', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #317 (line in Coconut source)
                _coconut_case_match_check_0 = True  #317 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #317 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(QueryError("execute: Empty query", sql))  #318 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #319 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PQ.CopyOut):  #319 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, PQ.CopyOut, 'PQ.CopyOut', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #319 (line in Coconut source)
                _coconut_case_match_check_0 = True  #319 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #319 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(QueryError("execute: COPY TO is not supported", sql))  #320 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PQ.CopyIn):  #321 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, PQ.CopyIn, 'PQ.CopyIn', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #321 (line in Coconut source)
                _coconut_case_match_check_0 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #321 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(QueryError("execute: COPY FROM is not supported", sql))  #322 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #323 (line in Coconut source)
        return _coconut_tail_call_of(throwResultError)(result)  #324 (line in Coconut source)


# Columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishExecute)  #304 (line in Coconut source)


class Field(_coconut.NamedTuple("Field", [("result", 'PQ.Result'), ("column", 'int'), ("typeOid", 'Oid'), ("connection", 'Connection')])):  #330 (line in Coconut source)
    """
    data Field
    -- a column of a result
    """  #334 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    _coconut_is_data = True  #330 (line in Coconut source)
    __match_args__ = ('result', 'column', 'typeOid', 'connection')  #330 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #330 (line in Coconut source)
    def __eq__(self, other):  #330 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #330 (line in Coconut source)
    def __hash__(self):  #330 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #330 (line in Coconut source)
        result: PQ.Result  #330 (line in Coconut source)
        column: int  #330 (line in Coconut source)
        typeOid: Oid  #330 (line in Coconut source)
        connection: Connection  #330 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #330 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #330 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #330 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #330 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, column, typeOid, connection,) = _coconut.data_field_getters(4)  #330 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #330 (line in Coconut source)

    def __repr__(self) -> str:  #335 (line in Coconut source)
        return f"<Field {self.column}, of type {self.typeOid.unwrap()}>"  #335 (line in Coconut source)


    #: newtype Conversion a
    #: -- since a Field knows its connection here, the conversion of one is an Ok

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'column', 'typeOid', 'connection'))  #335 (line in Coconut source)

Conversion = Result  #340 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Field, Maybe[bytes]])]')  # type: _coconut.typing.TypeAlias  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    Row = _coconut_type_alias('Row', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Field, Maybe[bytes]])]', _coconut.globals())  #343 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def liftConversion(io: IO[_coconut_typevar_A_2]) -> Result[_coconut_typevar_A_2]:  #346 (line in Coconut source)
    """
    liftConversion :: IO a -> Conversion a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(Ok)(unIO(io))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftConversion)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def conversionError(err: Exception) -> Result[T.Any]:  #353 (line in Coconut source)
    """
    conversionError :: Exception err => err -> Conversion a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(Errors)([err,])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conversionError)  #353 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def liftRowParser(io: IO[_coconut_typevar_A_3]) -> RowParser[_coconut_typevar_A_3]:  #360 (line in Coconut source)
    """
    liftRowParser :: IO a -> RowParser a
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(RowParser)(lambda _, i: Ok((unIO(io), i)))  #364 (line in Coconut source)


# Parameters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRowParser)  #360 (line in Coconut source)


class _coconut_union_Action(_coconut.union_base):  #370 (line in Coconut source)
    """
    data Action = Plain Builder | Escape ByteString | EscapeByteA ByteString
                | EscapeIdentifier ByteString | Many [Action]
    -- how a parameter is put into a query: as it is (which has to be SQL
    --  that's fine anywhere), or as text, a bytea, or a name, with its quotes
    """  #376 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    if TYPE_CHECKING:  #370 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Plain], _coconut.typing.Type[Escape], _coconut.typing.Type[EscapeByteA], _coconut.typing.Type[EscapeIdentifier], _coconut.typing.Type[Many]], ...]]'  #370 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Action]]'  #370 (line in Coconut source)
    else:  #370 (line in Coconut source)
        _coconut_union_variants = ('Plain', 'Escape', 'EscapeByteA', 'EscapeIdentifier', 'Many')  #370 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Action = _coconut.class_named(_coconut_py_str('Action'))(_coconut_union_Action)  #370 (line in Coconut source)
class Plain(_coconut_union_Action, _coconut.NamedTuple("Plain", [("sql", 'bytes')]), _coconut.union_variant):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('sql',)  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        sql: bytes  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sql,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sql',))  #377 (line in Coconut source)
class Escape(_coconut_union_Action, _coconut.NamedTuple("Escape", [("text", 'bytes')]), _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('text',)  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        text: bytes  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #378 (line in Coconut source)
class EscapeByteA(_coconut_union_Action, _coconut.NamedTuple("EscapeByteA", [("data_", 'bytes')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('data_',)  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        data_: bytes  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (data_,) = _coconut.data_field_getters(1)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('data_',))  #379 (line in Coconut source)
class EscapeIdentifier(_coconut_union_Action, _coconut.NamedTuple("EscapeIdentifier", [("name", 'bytes')]), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ('name',)  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        name: bytes  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #380 (line in Coconut source)
class Many(_coconut_union_Action, _coconut.NamedTuple("Many", [("actions", '_coconut.typing.Sequence[Action]')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('actions',)  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        actions: _coconut.typing.Sequence[Action]  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actions,) = _coconut.data_field_getters(1)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actions',))  #381 (line in Coconut source)


if TYPE_CHECKING:  #370 (line in Coconut source)
    Action = Plain | Escape | EscapeByteA | EscapeIdentifier | Many  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    _coconut_union_Action.__union_variants__ = (Plain, Escape, EscapeByteA, EscapeIdentifier, Many)  #370 (line in Coconut source)
    _coconut_union_Action.__union__ = _coconut_union_Action  #370 (line in Coconut source)
    Action = _coconut_union_Action  #370 (line in Coconut source)

if TYPE_CHECKING:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def _twiddled(action: Action) -> bytes:  #384 (line in Coconut source)
        """An action as it's shown in an error."""  #384 (line in Coconut source)

        if _coconut.isinstance(action, Many):  #387 (line in Coconut source)
            actions = action.actions  #387 (line in Coconut source)
            return b"".join(map(_twiddled, actions))  #387 (line in Coconut source)
        return tuple.__getitem__(action, 0)  #388 (line in Coconut source)


else:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    @_coconut_match_params('0 action', {"action": 'Action', "return": 'bytes'})  #384 (line in Coconut source)
    def _twiddled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)
        """An action as it's shown in an error."""  #384 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #384 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #384 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
        if not _coconut_match_check_0:  #387 (line in Coconut source)
            if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Many):  #387 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Many and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Many, 'Many', 1)  #387 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_actions = _coconut_match_temp_6[0]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_0 = True  #387 (line in Coconut source)
            if _coconut_match_check_0:  #387 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #387 (line in Coconut source)

                return b"".join(map(_twiddled, actions))  #387 (line in Coconut source)

        if not _coconut_match_check_0:  #388 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #388 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_7  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_0 = True  #388 (line in Coconut source)
            if _coconut_match_check_0:  #388 (line in Coconut source)
                action = _coconut_match_set_name_action  #388 (line in Coconut source)

                return _coconut_tail_call_of(tuple.__getitem__)(action, 0)  #388 (line in Coconut source)



        if _coconut_match_check_0 is False:  #384 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _twiddled', _coconut_match_args, _coconut_match_kwargs)  #384 (line in Coconut source)




def fmtError(msg: str, sql: Query, params: _coconut.typing.Sequence[Action]) -> FormatError:  #391 (line in Coconut source)
    """
    fmtError :: String -> Query -> [Action] -> a
    -- (the exception, rather than raising it)
    """  #395 (line in Coconut source)
    return FormatError(msg, sql, [*map(_twiddled, params),])  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmtError)  #391 (line in Coconut source)


if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def buildAction(handle: PQ.Connection, action: Action) -> bytes:  #399 (line in Coconut source)
        """
    buildAction :: Connection -> Query -> [Action] -> Action -> IO Builder
    -- (whose query and actions are for the error if there's text that the
    --  database can't have, which is a ValueError here)
    """  #399 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #399 (line in Coconut source)
            if _coconut.isinstance(action, Plain) or _coconut.isinstance(action, Escape) or _coconut.isinstance(action, EscapeByteA) or _coconut.isinstance(action, EscapeIdentifier) or _coconut.isinstance(action, Many):  #399 (line in Coconut source)
                pass  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                _coconut.match_must_be_total(action)  #399 (line in Coconut source)
        if _coconut.isinstance(action, Plain):  #406 (line in Coconut source)
            sql = action.sql  #406 (line in Coconut source)
            return sql  #406 (line in Coconut source)
        if _coconut.isinstance(action, Escape):  #407 (line in Coconut source)
            text = action.text  #407 (line in Coconut source)
            return b"'" + escapeStringConn(handle, text) + b"'"  #407 (line in Coconut source)
        if _coconut.isinstance(action, EscapeByteA):  #408 (line in Coconut source)
            data_ = action.data_  #408 (line in Coconut source)
            return b"'" + escapeByteaConn(handle, data_) + b"'"  #408 (line in Coconut source)
        if _coconut.isinstance(action, EscapeIdentifier):  #409 (line in Coconut source)
            name = action.name  #409 (line in Coconut source)
            return escapeIdentifier(handle, name)  #409 (line in Coconut source)
        if _coconut.isinstance(action, Many):  #410 (line in Coconut source)
            actions = action.actions  #410 (line in Coconut source)
            return b"".join(map(_coconut_partial(buildAction, handle), actions))  #410 (line in Coconut source)


        raise _coconut.NotImplementedError  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('2 handle, action', {"handle": 'PQ.Connection', "action": 'Action', "return": 'bytes'})  #399 (line in Coconut source)
    def buildAction(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
        """
    buildAction :: Connection -> Query -> [Action] -> Action -> IO Builder
    -- (whose query and actions are for the error if there's text that the
    --  database can't have, which is a ValueError here)
    """  #399 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        if not _coconut_match_check_1:  #406 (line in Coconut source)
            if _coconut_match_args_len == 2:  #406 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Plain):  #406 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Plain and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Plain, 'Plain', 1)  #406 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #406 (line in Coconut source)
                        _coconut_match_set_name_sql = _coconut_match_temp_9[0]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_1 = True  #406 (line in Coconut source)
            if _coconut_match_check_1:  #406 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #406 (line in Coconut source)

                return sql  #406 (line in Coconut source)

        if not _coconut_match_check_1:  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #407 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Escape):  #407 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Escape and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Escape, 'Escape', 1)  #407 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_11[0]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_1 = True  #407 (line in Coconut source)
            if _coconut_match_check_1:  #407 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #407 (line in Coconut source)
                text = _coconut_match_set_name_text  #407 (line in Coconut source)

                return b"'" + escapeStringConn(handle, text) + b"'"  #407 (line in Coconut source)

        if not _coconut_match_check_1:  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #408 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, EscapeByteA):  #408 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is EscapeByteA and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, EscapeByteA, 'EscapeByteA', 1)  #408 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_data_ = _coconut_match_temp_13[0]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_1 = True  #408 (line in Coconut source)
            if _coconut_match_check_1:  #408 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #408 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #408 (line in Coconut source)

                return b"'" + escapeByteaConn(handle, data_) + b"'"  #408 (line in Coconut source)

        if not _coconut_match_check_1:  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #409 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #409 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, EscapeIdentifier):  #409 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is EscapeIdentifier and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, EscapeIdentifier, 'EscapeIdentifier', 1)  #409 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_1 = True  #409 (line in Coconut source)
            if _coconut_match_check_1:  #409 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #409 (line in Coconut source)
                name = _coconut_match_set_name_name  #409 (line in Coconut source)

                return _coconut_tail_call_of(escapeIdentifier)(handle, name)  #409 (line in Coconut source)

        if not _coconut_match_check_1:  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #410 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Many):  #410 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Many and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Many, 'Many', 1)  #410 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_actions = _coconut_match_temp_17[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_1 = True  #410 (line in Coconut source)
            if _coconut_match_check_1:  #410 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #410 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #410 (line in Coconut source)

                return b"".join(map(_coconut_partial(buildAction, handle), actions))  #410 (line in Coconut source)



        if _coconut_match_check_1 is False:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def buildAction', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)




@_coconut_tco  #413 (line in Coconut source)
def _pieces(sql: Query) -> T.List[str]:  #413 (line in Coconut source)
    """What's between the parameters of a query, in which ?? is a question mark."""  #414 (line in Coconut source)
    # (a query can't have a NUL in it)
    marked = _re.sub(r"\?\??", lambda found: "?" if found[0] == "??" else "\0", sql)  #416 (line in Coconut source)
    return _coconut_tail_call_of(marked.split)("\0")  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #413 (line in Coconut source)


def breakOnSingleQuestionMark(sql: Query) -> (_coconut.typing.Tuple[Query, Query]):  #420 (line in Coconut source)
    """
    breakOnSingleQuestionMark :: ByteString -> (ByteString, ByteString)
    -- a query up to its first parameter, with each ?? before that as one ?,
    --  and the rest of it
    """  #425 (line in Coconut source)
    before, mark, after = sql.partition("?")  #426 (line in Coconut source)
    if not after.startswith("?"):  #427 (line in Coconut source)
        return (before, mark + after)  #428 (line in Coconut source)
    more, rest = breakOnSingleQuestionMark(after[1:])  #429 (line in Coconut source)
    return (before + "?" + more, rest)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnSingleQuestionMark)  #420 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def buildQuery(  #433 (line in Coconut source)
    conn: Connection,  #434 (line in Coconut source)
    sql: Query,  #435 (line in Coconut source)
    template: Query,  #436 (line in Coconut source)
    params: _coconut.typing.Sequence[Action]  #437 (line in Coconut source)
    ) -> IO[bytes]:  #438 (line in Coconut source)
    """
    buildQuery :: Connection -> Query -> ByteString -> [Action] -> IO Builder
    -- puts parameters into template, a part of sql
    """  #442 (line in Coconut source)
    first, *others = _pieces(template)  #443 (line in Coconut source)
    if len(others) != len(params):  #444 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(fmtError(  #445 (line in Coconut source)
            f"{len(others)} single '?' characters, but {len(params)} parameters",  #446 (line in Coconut source)
            sql,  #447 (line in Coconut source)
            params))  #448 (line in Coconut source)
    return _coconut_tail_call_of(withConnection)(  #450 (line in Coconut source)
        conn, lambda handle: IO(lambda: _built(handle, sql, params, first, others)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildQuery)  #433 (line in Coconut source)


def _built(  #455 (line in Coconut source)
    handle: PQ.Connection,  #456 (line in Coconut source)
    sql: Query,  #457 (line in Coconut source)
    params: _coconut.typing.Sequence[Action],  #458 (line in Coconut source)
    first: str,  #459 (line in Coconut source)
    others: T.List[str]  #460 (line in Coconut source)
    ) -> bytes:  #461 (line in Coconut source)
    try:  #462 (line in Coconut source)
        return first.encode() + b"".join(  #463 (line in Coconut source)
            (buildAction(handle, param) + piece.encode()  #464 (line in Coconut source)
            for param, piece in zip(params, others)))  #465 (line in Coconut source)
    except ValueError as err:  #467 (line in Coconut source)
        raise fmtError(str(err), sql, params) from None  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #455 (line in Coconut source)


__all__ = [  #471 (line in Coconut source)
    "RowParser",  #472 (line in Coconut source)
    "numFieldsRemaining",  #473 (line in Coconut source)
    "SomePostgreSqlException",  #474 (line in Coconut source)
    "SqlError",  #475 (line in Coconut source)
    "QueryError",  #476 (line in Coconut source)
    "FormatError",  #477 (line in Coconut source)
    "fatalError",  #478 (line in Coconut source)
    "disconnectedError",  #479 (line in Coconut source)
    "throwResultError",  #480 (line in Coconut source)
    "ConnectInfo",  #481 (line in Coconut source)
    "defaultConnectInfo",  #482 (line in Coconut source)
    "Connection",  #483 (line in Coconut source)
    "postgreSQLConnectionString",  #484 (line in Coconut source)
    "connectPostgreSQL",  #485 (line in Coconut source)
    "connect",  #486 (line in Coconut source)
    "withConnect",  #487 (line in Coconut source)
    "close",  #488 (line in Coconut source)
    "withConnection",  #489 (line in Coconut source)
    "newTempName",  #490 (line in Coconut source)
    "exec",  #491 (line in Coconut source)
    "execute_",  #492 (line in Coconut source)
    "finishExecute",  #493 (line in Coconut source)
    "Field",  #494 (line in Coconut source)
    "Conversion",  #495 (line in Coconut source)
    "Row",  #496 (line in Coconut source)
    "liftConversion",  #497 (line in Coconut source)
    "conversionError",  #498 (line in Coconut source)
    "liftRowParser",  #499 (line in Coconut source)
    "Action",  #500 (line in Coconut source)
    "Plain",  #501 (line in Coconut source)
    "Escape",  #502 (line in Coconut source)
    "EscapeByteA",  #503 (line in Coconut source)
    "EscapeIdentifier",  #504 (line in Coconut source)
    "Many",  #505 (line in Coconut source)
    "fmtError",  #506 (line in Coconut source)
    "buildAction",  #507 (line in Coconut source)
    "breakOnSingleQuestionMark",  #508 (line in Coconut source)
    "buildQuery"]  #509 (line in Coconut source)
