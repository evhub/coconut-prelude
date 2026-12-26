#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a12ae75

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/LibPQ/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.LibPQ (the postgresql-libpq package): talking to a
PostgreSQL server. Database.PostgreSQL.Simple is made of this, and is easier
to use.

Haskell's package is a binding to PostgreSQL's own library, libpq; this one
speaks the server's protocol itself, so there's nothing to install. The
functions have libpq's names, except that

    - whatever goes wrong with the connection is an exception, a LibPQError,
      rather than a result that says to look at errorMessage;
    - they wait like any other IO action, so there's no asynchronous
      interface: other threads go on, and timeout and killThread interrupt
      them. After that, the connection can still be used: the query that
      wasn't finished is canceled first;
    - a Result is a value, so the functions that look into one aren't IO.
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



import re as _re  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.deriving import Enum  #24 (line in Coconut source)
from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.enum import fromEnum  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Control.Exception import mask_  #28 (line in Coconut source)
from prelude.Control.Exception import throwIO  #28 (line in Coconut source)
from prelude.Control.Monad import void  #29 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import AuthenticationError  #30 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import ConninfoError  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import Connection  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import LibPQError  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import connect as _connect  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import packet  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import reconnect as _reconnect  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import text as _text  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import _INT32  #32 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import _COUNT  #32 (line in Coconut source)
from prelude.System.IO import AppendMode  #42 (line in Coconut source)
from prelude.System.IO import IOMode  #42 (line in Coconut source)
from prelude.System.IO import ReadMode  #42 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Oid  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import ExecStatus  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import EmptyQuery  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CommandOk  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TuplesOk  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyOut  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyIn  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyBoth  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import BadResponse  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import NonfatalError  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import FatalError  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import SingleTuple  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import ConnStatus  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import ConnectionOk  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import ConnectionBad  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransactionStatus  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransIdle  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransActive  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransInTrans  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransInError  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TransUnknown  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Format  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Text  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Binary  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagField  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSeverity  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSqlstate  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagMessagePrimary  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagMessageDetail  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagMessageHint  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagStatementPosition  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagInternalPosition  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagInternalQuery  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagContext  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSchemaName  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagTableName  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagColumnName  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagDatatypeName  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagConstraintName  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSourceFile  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSourceLine  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import DiagSourceFunction  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Diagnostics  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Result  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Notify  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyOutResult  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyOutRow  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyOutDone  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import shown_error  # NOQA (re-exported)  #43 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def _io(func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #96 (line in Coconut source)
    """An action on a connection, which is only interrupted where that's safe."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(IO(func))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _io_(func: _coconut.typing.Callable[[], T.Any]) -> IO[Unit]:  #101 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _io(func))  #101 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io_)  #101 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def connectdb(conninfo: _coconut.typing.Union[str, bytes]) -> IO[Connection]:  #107 (line in Coconut source)
    """
    connectdb :: ByteString -> IO Connection
    -- connects to a database, given as "host=localhost dbname=app user=me" or
    --  postgresql://me@localhost/app. What's left out is from the environment
    --  (PGHOST, PGUSER, …) or the usual: a socket on this machine, and the
    --  user's own name
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _connect(conninfo.decode() if (isinstance)(conninfo, bytes) else conninfo))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectdb)  #107 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def finish(conn: Connection) -> IO[Unit]:  #118 (line in Coconut source)
    """
    finish :: Connection -> IO ()
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_io_)(conn.close)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def reset(conn: Connection) -> IO[Unit]:  #125 (line in Coconut source)
    """
    reset :: Connection -> IO ()
    -- closes it and connects again, which is for when it was lost
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_io_)(lambda: _reconnect(conn))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def status(conn: Connection) -> IO[ConnStatus]:  #133 (line in Coconut source)
    """
    status :: Connection -> IO ConnStatus
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ConnectionOk() if isConnected(conn) else ConnectionBad())  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _option(conn: Connection, name: str) -> IO[Maybe[bytes]]:  #140 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (fmap)(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), _maybe(conn.options.get(name))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #140 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def db(conn: Connection) -> IO[Maybe[bytes]]:  #144 (line in Coconut source)
    """
    db :: Connection -> IO (Maybe ByteString)
    -- the database's name
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_option)(conn, "dbname")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(db)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def user(conn: Connection) -> IO[Maybe[bytes]]:  #152 (line in Coconut source)
    """
    user :: Connection -> IO (Maybe ByteString)
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_option)(conn, "user")  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(user)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def pass_(conn: Connection) -> IO[Maybe[bytes]]:  #159 (line in Coconut source)
    """
    pass :: Connection -> IO (Maybe ByteString)
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_option)(conn, "password")  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def host(conn: Connection) -> IO[Maybe[bytes]]:  #166 (line in Coconut source)
    """
    host :: Connection -> IO (Maybe ByteString)
    -- where it's connected to: a name, or the folder of a socket
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(conn.address[0].encode()))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(host)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def port(conn: Connection) -> IO[Maybe[bytes]]:  #174 (line in Coconut source)
    """
    port :: Connection -> IO (Maybe ByteString)
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(conn.address[1].encode()))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(port)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def options(conn: Connection) -> IO[Maybe[bytes]]:  #181 (line in Coconut source)
    """
    options :: Connection -> IO (Maybe ByteString)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_option)(conn, "options")  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def protocolVersion(conn: Connection) -> IO[int]:  #188 (line in Coconut source)
    """
    protocolVersion :: Connection -> IO Int
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(pure)(3)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(protocolVersion)  #188 (line in Coconut source)


def isConnected(conn: Connection) -> bool:  #195 (line in Coconut source)
    """Whether it hasn't been closed or lost, as far as this side knows."""  #196 (line in Coconut source)
    return conn.link is not None  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConnected)  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def errorMessage(conn: Connection) -> IO[Maybe[bytes]]:  #200 (line in Coconut source)
    """
    errorMessage :: Connection -> IO (Maybe ByteString)
    -- the last thing that went wrong
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(conn.error) if conn.error else nothing)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessage)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def transactionStatus(conn: Connection) -> IO[TransactionStatus]:  #208 (line in Coconut source)
    """
    transactionStatus :: Connection -> IO TransactionStatus
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #212 (line in Coconut source)
        TransUnknown() if conn.link is None  #213 (line in Coconut source)
        else TransActive() if conn.copying is not None  #214 (line in Coconut source)
        else {b"I": TransIdle(), b"T": TransInTrans()}.get(  #215 (line in Coconut source)
            conn.transaction, TransInError())))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transactionStatus)  #208 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def parameterStatus(conn: Connection, name: str) -> IO[Maybe[bytes]]:  #221 (line in Coconut source)
    """
    parameterStatus :: Connection -> ByteString -> IO (Maybe ByteString)
    -- one of the settings that the server says, such as "TimeZone"
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _maybe(conn.parameters.get(name.encode())))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parameterStatus)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _maybe(x: T.Any) -> Maybe[T.Any]:  #229 (line in Coconut source)
    if x is None:  #229 (line in Coconut source)
        return nothing  #229 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #229 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def serverVersion(conn: Connection) -> IO[int]:  #232 (line in Coconut source)
    """
    serverVersion :: Connection -> IO Int
    -- such as 160003 for 16.3, or 90603 for 9.6.3
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _version(conn.parameters[b"server_version"].decode()))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serverVersion)  #232 (line in Coconut source)


def _version(shown: str) -> int:  #240 (line in Coconut source)
    major, minor, patch, *_ = [*map(int, _re.findall(r"\d+", shown.split(" ")[0])), 0, 0]  #241 (line in Coconut source)
    return major * 10000 + (minor if major >= 10 else minor * 100 + patch)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def backendPID(conn: Connection) -> IO[int]:  #245 (line in Coconut source)
    """
    backendPID :: Connection -> IO CPid
    -- the process that serves this connection
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: conn.process)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backendPID)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def cancel(conn: Connection) -> IO[Unit]:  #253 (line in Coconut source)
    """
    cancel :: Cancel -> IO (Either ByteString ())
    -- from another thread, stops the query that a connection is running
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := conn.cancel()) is None else __coconut_none_coalesce_0__))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def setNoticeReceiver(  #261 (line in Coconut source)
    conn: Connection,  #262 (line in Coconut source)
    receive: Maybe[_coconut.typing.Callable[[Diagnostics], T.Any]]  #263 (line in Coconut source)
    ) -> IO[Unit]:  #264 (line in Coconut source)
    """
    -- calls a function with each notice (such as a warning) that the server
    --  sends, instead of keeping it for getNotice
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := conn.__setattr__("on_notice", maybe(None, ident, receive))) is None else __coconut_none_coalesce_1__))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNoticeReceiver)  #261 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def getNotice(conn: Connection) -> IO[Maybe[bytes]]:  #272 (line in Coconut source)
    """
    getNotice :: Connection -> IO (Maybe ByteString)
    -- the next of the last hundred notices
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #277 (line in Coconut source)
        lambda: Just(  #278 (line in Coconut source)
            shown_error(conn.notices.popleft()).encode()  #279 (line in Coconut source)
        ) if conn.notices else nothing)  #280 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNotice)  #272 (line in Coconut source)


def _query_text(query: _coconut.typing.Union[str, bytes]) -> bytes:  #287 (line in Coconut source)
    encoded = query.encode() if (isinstance)(query, str) else query  #288 (line in Coconut source)
    if b"\0" in encoded:  #289 (line in Coconut source)
        raise ValueError("a query can't have a zero byte in it")  #290 (line in Coconut source)
    return encoded  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_text)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def exec_(conn: Connection, query: _coconut.typing.Union[str, bytes]) -> IO[Result]:  #294 (line in Coconut source)
    """
    exec :: Connection -> ByteString -> IO (Maybe Result)
    -- runs a query, or several with semicolons between them (which are then one
    --  transaction, and the result is the last one's)
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.ask(packet(b"Q", _text(_query_text(query)))))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec_)  #294 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    Param = _coconut.TypeAliasType("Param", 'Maybe[(_coconut.typing.Tuple[Oid, bytes, Format])]')  # type: _coconut.typing.TypeAlias  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    Param = _coconut_type_alias('Param', 'Maybe[(_coconut.typing.Tuple[Oid, bytes, Format])]', _coconut.globals())  #303 (line in Coconut source)



def _codes(formats: _coconut.typing.Iterable[Format]) -> bytes:  #306 (line in Coconut source)
    return b"".join((_COUNT.pack(1 if fmt == Binary() else 0) for fmt in formats))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_codes)  #306 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _value(param: Param) -> bytes:  #310 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_INT32.pack(len(value)) + value) for [_coconut_wildcard, value, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
    else:  #311 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #311 (line in Coconut source)
                value = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, value, _))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #311 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, value, _))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[1]  #311 (line in Coconut source)
            if _coconut_match_kwargs:  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, value, _))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            value = _coconut_match_set_name_value  #311 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #311 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, value, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
            return _INT32.pack(len(value)) + value  #312 (line in Coconut source)

    return _coconut_tail_call_of(maybe)(  #311 (line in Coconut source)
        _INT32.pack(-1), (((lambda _coconut_lambda_arg_0: ([(_INT32.pack(len(value)) + value) for [_coconut_wildcard, value, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), param)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #310 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _parse(  #316 (line in Coconut source)
    name: bytes,  #317 (line in Coconut source)
    query: _coconut.typing.Union[str, bytes],  #318 (line in Coconut source)
    types: _coconut.typing.Sequence[Oid]  #319 (line in Coconut source)
    ) -> bytes:  #320 (line in Coconut source)
    return _coconut_tail_call_of(packet)(b"P", b"".join([  #320 (line in Coconut source)
        _text(name, _query_text(query)),  #321 (line in Coconut source)
        _COUNT.pack(len(types)),  #322 (line in Coconut source)
        *(_INT32.pack(tp.unwrap()) for tp in types)]))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #316 (line in Coconut source)


def _bind_and_run(  #327 (line in Coconut source)
    name: bytes,  #328 (line in Coconut source)
    params: _coconut.typing.Sequence[Param],  #329 (line in Coconut source)
    result_format: Format  #330 (line in Coconut source)
    ) -> bytes:  #331 (line in Coconut source)
    return b"".join([  #331 (line in Coconut source)
        packet(b"B", b"".join([  #332 (line in Coconut source)
            _text(b"", name),  #333 (line in Coconut source)
            _COUNT.pack(len(params)),  #334 (line in Coconut source)
            _codes((maybe(Text(), _coconut.operator.itemgetter((2)), param) for param in params)),  #335 (line in Coconut source)
            _COUNT.pack(len(params)),  #336 (line in Coconut source)
            *map(_value, params),  #337 (line in Coconut source)
            _COUNT.pack(1),  #338 (line in Coconut source)
            _codes([result_format,])])),  #339 (line in Coconut source)
        packet(b"D", b"P" + _text(b"")),  #341 (line in Coconut source)
        packet(b"E", _text(b"") + _INT32.pack(0)),  #342 (line in Coconut source)
        packet(b"S", b"")])  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind_and_run)  #327 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def execParams(  #347 (line in Coconut source)
    conn: Connection,  #348 (line in Coconut source)
    query: _coconut.typing.Union[str, bytes],  #349 (line in Coconut source)
    params: _coconut.typing.Sequence[Param],  #350 (line in Coconut source)
    resultFormat: Format=Text()  #351 (line in Coconut source)
    ) -> IO[Result]:  #352 (line in Coconut source)
    """
    execParams :: Connection -> ByteString -> [Maybe (Oid, ByteString, Format)] -> Format -> IO (Maybe Result)
    -- runs one query whose parameters, $1 and on, are separate from it. A type
    --  can be Oid(0) for whatever the query needs
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.ask(  #358 (line in Coconut source)
        _parse(b"", query, [maybe(Oid(0), _coconut.operator.itemgetter((0)), param) for param in params])  #359 (line in Coconut source)
        + _bind_and_run(b"", params, resultFormat)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParams)  #347 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def prepare(  #364 (line in Coconut source)
    conn: Connection,  #365 (line in Coconut source)
    name: str,  #366 (line in Coconut source)
    query: _coconut.typing.Union[str, bytes],  #367 (line in Coconut source)
    types: Maybe[_coconut.typing.Sequence[Oid]]=nothing  #368 (line in Coconut source)
    ) -> IO[Result]:  #369 (line in Coconut source)
    """
    prepare :: Connection -> ByteString -> ByteString -> Maybe [Oid] -> IO (Maybe Result)
    -- gives a query a name, to run it with execPrepared
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.ask(  #374 (line in Coconut source)
        _parse(name.encode(), query, maybe([], ident, types)) + packet(b"S", b"")))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepare)  #364 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def execPrepared(  #379 (line in Coconut source)
    conn: Connection,  #380 (line in Coconut source)
    name: str,  #381 (line in Coconut source)
    params: _coconut.typing.Sequence[Maybe[(_coconut.typing.Tuple[bytes, Format])]],  #382 (line in Coconut source)
    resultFormat: Format=Text()  #383 (line in Coconut source)
    ) -> IO[Result]:  #384 (line in Coconut source)
    """
    execPrepared :: Connection -> ByteString -> [Maybe (ByteString, Format)] -> Format -> IO (Maybe Result)
    """  #387 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            param = _coconut.typing.cast(_coconut.typing.Any, None)  #390 (line in Coconut source)
        else:  #388 (line in Coconut source)
            try: param = _coconut_lambda_locals_0['param'] if 'param' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #388 (line in Coconut source)
            except _coconut.NameError: pass  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((Oid(0), value, fmt)) for [value, fmt] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #390 (line in Coconut source)
        else:  #388 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
                if TYPE_CHECKING:  #388 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #388 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #388 (line in Coconut source)
                    value = _coconut_sentinel  #388 (line in Coconut source)
                    fmt = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((value, fmt))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #388 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((value, fmt))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_1[0]  #388 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_1[1]  #388 (line in Coconut source)
                if _coconut_match_kwargs:  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((value, fmt))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                value = _coconut_match_set_name_value  #388 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #388 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #388 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((value, fmt))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)
                return (Oid(0), value, fmt)  #390 (line in Coconut source)

        return _coconut_lambda_1  #388 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.ask(_bind_and_run(  #388 (line in Coconut source)
        name.encode(),  #389 (line in Coconut source)
        [fmap((((lambda _coconut_lambda_arg_0: ([((Oid(0), value, fmt)) for [value, fmt] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: param, ))))), param) for param in params],  #390 (line in Coconut source)
        resultFormat)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execPrepared)  #379 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def describePrepared(conn: Connection, name: str) -> IO[Result]:  #395 (line in Coconut source)
    """
    describePrepared :: Connection -> ByteString -> IO (Maybe Result)
    -- the types of its parameters (paramtype) and columns, without any rows
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.ask(packet(b"D", b"S" + _text(name.encode())) + packet(b"S", b"")))  #400 (line in Coconut source)


# Results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describePrepared)  #395 (line in Coconut source)


def resultStatus(result: Result) -> ExecStatus:  #406 (line in Coconut source)
    """
    resultStatus :: Result -> IO ExecStatus
    """  #409 (line in Coconut source)
    return result.status  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultStatus)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def resultErrorMessage(result: Result) -> Maybe[bytes]:  #413 (line in Coconut source)
    """
    resultErrorMessage :: Result -> IO (Maybe ByteString)
    """  #416 (line in Coconut source)
    if result.diagnostics:  #417 (line in Coconut source)
        return _coconut_tail_call_of(Just)(shown_error(result.diagnostics).encode())  #417 (line in Coconut source)
    return nothing  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultErrorMessage)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def resultErrorField(result: Result, field: DiagField) -> Maybe[bytes]:  #420 (line in Coconut source)
    """
    resultErrorField :: Result -> FieldCode -> IO (Maybe ByteString)
    -- a part of an error, such as DiagSqlstate()
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(_maybe)(result.diagnostics.get(field.code))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultErrorField)  #420 (line in Coconut source)


def ntuples(result: Result) -> int:  #428 (line in Coconut source)
    """
    ntuples :: Result -> IO Row
    -- how many rows there are
    """  #432 (line in Coconut source)
    return len(result.rows)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ntuples)  #428 (line in Coconut source)


def nfields(result: Result) -> int:  #436 (line in Coconut source)
    """
    nfields :: Result -> IO Column
    -- how many columns there are
    """  #440 (line in Coconut source)
    return len(result.columns)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfields)  #436 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def fname(result: Result, column: int) -> Maybe[bytes]:  #444 (line in Coconut source)
    """
    fname :: Result -> Column -> IO (Maybe ByteString)
    """  #447 (line in Coconut source)
    if 0 <= column < len(result.columns):  #448 (line in Coconut source)
        return _coconut_tail_call_of(Just)(result.columns[column].name)  #448 (line in Coconut source)
    return nothing  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fname)  #444 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def fnumber(result: Result, name: str) -> Maybe[int]:  #451 (line in Coconut source)
    """
    fnumber :: Result -> ByteString -> IO (Maybe Column)
    -- which column has a name
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(_maybe)(  #456 (line in Coconut source)
        next((  #457 (line in Coconut source)
                i  #459 (line in Coconut source)
                for i, column in enumerate(result.columns)  #460 (line in Coconut source)
                if column.name == name.encode()),  #461 (line in Coconut source)
            None))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fnumber)  #451 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def ftable(result: Result, column: int) -> Oid:  #468 (line in Coconut source)
    """
    ftable :: Result -> Column -> IO Oid
    -- the table that a column is from, or Oid(0)
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(Oid)(result.columns[column].table)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftable)  #468 (line in Coconut source)


def ftablecol(result: Result, column: int) -> int:  #476 (line in Coconut source)
    """
    ftablecol :: Result -> Column -> IO Column
    -- which of its table's columns a column is, from 1
    """  #480 (line in Coconut source)
    return result.columns[column].tableColumn  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftablecol)  #476 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def fformat(result: Result, column: int) -> Format:  #484 (line in Coconut source)
    """
    fformat :: Result -> Column -> IO Format
    """  #487 (line in Coconut source)
    if result.columns[column].isBinary:  #488 (line in Coconut source)
        return _coconut_tail_call_of(Binary)()  #488 (line in Coconut source)
    return _coconut_tail_call_of(Text)()  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fformat)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def ftype(result: Result, column: int) -> Oid:  #491 (line in Coconut source)
    """
    ftype :: Result -> Column -> IO Oid
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(Oid)(result.columns[column].typeOid)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftype)  #491 (line in Coconut source)


def fmod(result: Result, column: int) -> int:  #498 (line in Coconut source)
    """
    fmod :: Result -> Column -> IO Int
    -- what a type is given, such as the length of a varchar
    """  #502 (line in Coconut source)
    return result.columns[column].mod  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmod)  #498 (line in Coconut source)


def fsize(result: Result, column: int) -> int:  #506 (line in Coconut source)
    """
    fsize :: Result -> Column -> IO Int
    -- how many bytes a type's values have, or a negative number if that varies
    """  #510 (line in Coconut source)
    return result.columns[column].size  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fsize)  #506 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def getvalue(result: Result, row: int, column: int) -> Maybe[bytes]:  #514 (line in Coconut source)
    """
    getvalue :: Result -> Row -> Column -> IO (Maybe ByteString)
    -- Nothing is NULL
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(_maybe)(result.rows[row][column])  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getvalue)  #514 (line in Coconut source)


def getisnull(result: Result, row: int, column: int) -> bool:  #522 (line in Coconut source)
    """
    getisnull :: Result -> Row -> Column -> IO Bool
    """  #525 (line in Coconut source)
    return result.rows[row][column] is None  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getisnull)  #522 (line in Coconut source)


def getlength(result: Result, row: int, column: int) -> int:  #529 (line in Coconut source)
    """
    getlength :: Result -> Row -> Column -> IO Int
    """  #532 (line in Coconut source)
    return len((b"" if (__coconut_none_coalesce_2__ := result.rows[row][column]) is None else __coconut_none_coalesce_2__))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getlength)  #529 (line in Coconut source)


def nparams(result: Result) -> int:  #536 (line in Coconut source)
    """
    nparams :: Result -> IO Int
    -- how many parameters the statement that describePrepared looked at has
    """  #540 (line in Coconut source)
    return len(result.paramTypes)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nparams)  #536 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def paramtype(result: Result, number: int) -> Oid:  #544 (line in Coconut source)
    """
    paramtype :: Result -> Int -> IO Oid
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(Oid)(result.paramTypes[number])  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramtype)  #544 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def cmdStatus(result: Result) -> Maybe[bytes]:  #551 (line in Coconut source)
    """
    cmdStatus :: Result -> IO (Maybe ByteString)
    -- what a command said it did, such as "INSERT 0 3"
    """  #555 (line in Coconut source)
    if result.commandTag:  #556 (line in Coconut source)
        return _coconut_tail_call_of(Just)(result.commandTag)  #556 (line in Coconut source)
    return nothing  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdStatus)  #551 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def cmdTuples(result: Result) -> Maybe[int]:  #559 (line in Coconut source)
    """
    cmdTuples :: Result -> IO (Maybe ByteString)
    -- how many rows a command changed (or resulted in)
    """  #563 (line in Coconut source)
    _coconut_where_number_0 = result.commandTag.rpartition(b" ")[2]  #565 (line in Coconut source)


    # Escaping:


    if _coconut_where_number_0.isdigit():  #564 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(_coconut_where_number_0))  #564 (line in Coconut source)
    return nothing  #564 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdTuples)  #559 (line in Coconut source)


def _checked(text: bytes) -> bytes:  #571 (line in Coconut source)
    """Text that's safe to put in a query: the server wouldn't take anything else, but could read it differently."""  #572 (line in Coconut source)
    if b"\0" in text:  #573 (line in Coconut source)
        raise ValueError("text can't have a zero byte in it")  #574 (line in Coconut source)
    text.decode("utf-8")  #575 (line in Coconut source)
    return text  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #571 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def escapeStringConn(conn: Connection, text: bytes) -> bytes:  #579 (line in Coconut source)
    """
    escapeStringConn :: Connection -> ByteString -> IO (Maybe ByteString)
    -- text to put between single quotes. It's a ValueError if it can't be text
    """  #583 (line in Coconut source)
    _coconut_where_doubled_0 = _checked(text).replace(b"'", b"''")  #587 (line in Coconut source)


    if conn.parameters.get(b"standard_conforming_strings") == b"on":  #584 (line in Coconut source)
        return _coconut_where_doubled_0  #584 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_doubled_0.replace)(b"\\", b"\\\\")  #585 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeStringConn)  #579 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def escapeByteaConn(conn: Connection, data: bytes) -> bytes:  #590 (line in Coconut source)
    """
    escapeByteaConn :: Connection -> ByteString -> IO (Maybe ByteString)
    -- any bytes, to put between single quotes as a bytea
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(escapeStringConn)(conn, b"\\x" + data.hex().encode())  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeByteaConn)  #590 (line in Coconut source)


def escapeIdentifier(conn: Connection, name: bytes) -> bytes:  #598 (line in Coconut source)
    """
    escapeIdentifier :: Connection -> ByteString -> IO (Maybe ByteString)
    -- a name, with its quotes, such as "my table"
    """  #602 (line in Coconut source)
    return b'"' + _checked(name).replace(b'"', b'""') + b'"'  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeIdentifier)  #598 (line in Coconut source)


_OCTAL = _re.compile(br"\\(\\|[0-3][0-7]{2})")  #606 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def unescapeBytea(shown: bytes) -> Maybe[bytes]:  #609 (line in Coconut source)
    """
    unescapeBytea :: ByteString -> IO (Maybe ByteString)
    -- the bytes that a bytea is, from how the server shows it
    """  #613 (line in Coconut source)
    if not shown.startswith(b"\\x"):  #614 (line in Coconut source)
        # (what servers before 9.0 do, or ones where bytea_output is escape)
        return _coconut_tail_call_of(Just)(  #616 (line in Coconut source)
            _OCTAL.sub(  #617 (line in Coconut source)
                lambda found: b"\\" if found[1] == b"\\" else bytes([int(found[1], 8),]), shown))  #618 (line in Coconut source)
    try:  #621 (line in Coconut source)
        return Just(bytes.fromhex(shown[2:].decode("ascii")))  #622 (line in Coconut source)
    except ValueError:  #623 (line in Coconut source)
        return nothing  #624 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unescapeBytea)  #609 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def putCopyData(conn: Connection, data: bytes) -> IO[Unit]:  #630 (line in Coconut source)
    """
    putCopyData :: Connection -> ByteString -> IO CopyInResult
    -- some of what COPY … FROM STDIN copies
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_io_)(lambda: conn.copy_data(data))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCopyData)  #630 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def putCopyEnd(conn: Connection, problem: Maybe[bytes]=nothing) -> IO[Result]:  #638 (line in Coconut source)
    """
    putCopyEnd :: Connection -> Maybe ByteString -> IO CopyInResult
    -- the end of it, or a reason that it fails; this gives the command's result
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: conn.copy_end(maybe(None, ident, problem)))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCopyEnd)  #638 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def getCopyData(conn: Connection) -> IO[CopyOutResult]:  #646 (line in Coconut source)
    """
    getCopyData :: Connection -> Bool -> IO CopyOutResult
    -- the next row that COPY … TO STDOUT gives. After CopyOutDone, getResult
    --  has the command's result
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda row: CopyOutDone() if row is None else CopyOutRow(row), _io(conn.copy_row))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCopyData)  #646 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def getResult(conn: Connection) -> IO[Result]:  #655 (line in Coconut source)
    """
    getResult :: Connection -> IO (Maybe Result)
    -- the result of a COPY, at its end
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(_io)(conn.results)  #660 (line in Coconut source)


# Notifications:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResult)  #655 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def consumeInput(conn: Connection) -> IO[Unit]:  #666 (line in Coconut source)
    """
    consumeInput :: Connection -> IO Bool
    -- looks at what the server sent since the last query, without waiting
    """  #670 (line in Coconut source)
    return _coconut_tail_call_of(_io_)(conn.look)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consumeInput)  #666 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def notifies(conn: Connection) -> IO[Maybe[Notify]]:  #674 (line in Coconut source)
    """
    notifies :: Connection -> IO (Maybe Notify)
    -- the next notification of those that arrived
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(conn.notifications.popleft()) if conn.notifications else nothing)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notifies)  #674 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def waitForInput(conn: Connection) -> IO[Unit]:  #682 (line in Coconut source)
    """
    -- waits until the server sends something that wasn't asked for
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(_io_)(conn.wait)  #686 (line in Coconut source)


# Large objects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForInput)  #682 (line in Coconut source)


@deriving(Enum)  #692 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SeekMode'))  #693 (line in Coconut source)
class _coconut_union_SeekMode(_coconut.union_base):  #693 (line in Coconut source)
    """
    data SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd
    """  #696 (line in Coconut source)
    __slots__ = ()  #693 (line in Coconut source)
    if TYPE_CHECKING:  #693 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSeek], _coconut.typing.Type[RelativeSeek], _coconut.typing.Type[SeekFromEnd]], ...]]'  #693 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SeekMode]]'  #693 (line in Coconut source)
    else:  #693 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSeek', 'RelativeSeek', 'SeekFromEnd')  #693 (line in Coconut source)
class AbsoluteSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("AbsoluteSeek", ()), _coconut.union_variant):  #697 (line in Coconut source)
    __slots__ = ()  #697 (line in Coconut source)
    _coconut_is_data = True  #697 (line in Coconut source)
    __match_args__ = ()  #697 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #697 (line in Coconut source)
    def __eq__(self, other):  #697 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #697 (line in Coconut source)
    def __hash__(self):  #697 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #697 (line in Coconut source)
    if not TYPE_CHECKING:  #697 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #697 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #697 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #697 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #697 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #697 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #697 (line in Coconut source)

class RelativeSeek(_coconut_union_SeekMode, _coconut.collections.namedtuple("RelativeSeek", ()), _coconut.union_variant):  #698 (line in Coconut source)
    __slots__ = ()  #698 (line in Coconut source)
    _coconut_is_data = True  #698 (line in Coconut source)
    __match_args__ = ()  #698 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #698 (line in Coconut source)
    def __eq__(self, other):  #698 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #698 (line in Coconut source)
    def __hash__(self):  #698 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #698 (line in Coconut source)
    if not TYPE_CHECKING:  #698 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #698 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #698 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #698 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #698 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #698 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #698 (line in Coconut source)

class SeekFromEnd(_coconut_union_SeekMode, _coconut.collections.namedtuple("SeekFromEnd", ()), _coconut.union_variant):  #699 (line in Coconut source)
    __slots__ = ()  #699 (line in Coconut source)
    _coconut_is_data = True  #699 (line in Coconut source)
    __match_args__ = ()  #699 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #699 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #699 (line in Coconut source)
    def __eq__(self, other):  #699 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #699 (line in Coconut source)
    def __hash__(self):  #699 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #699 (line in Coconut source)
    if not TYPE_CHECKING:  #699 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #699 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #699 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #699 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #699 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #699 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #699 (line in Coconut source)



if TYPE_CHECKING:  #693 (line in Coconut source)
    SeekMode = AbsoluteSeek | RelativeSeek | SeekFromEnd  #693 (line in Coconut source)
else:  #693 (line in Coconut source)
    _coconut_union_SeekMode.__union_variants__ = (AbsoluteSeek, RelativeSeek, SeekFromEnd)  #693 (line in Coconut source)
    _coconut_union_SeekMode.__union__ = _coconut_union_SeekMode  #693 (line in Coconut source)
    SeekMode = _coconut_union_SeekMode  #693 (line in Coconut source)

@do  #702 (line in Coconut source)
async def _call(conn: Connection, function: str, *args: _coconut.typing.Union[int, bytes]) -> IO[T.Any]:  #703 (line in Coconut source)
    """What one of the server's functions results in, given ints or bytes."""  #704 (line in Coconut source)
    places = ", ".join(  #705 (line in Coconut source)
        (f"${i}::{'bytea' if (isinstance)(arg, bytes) else 'int8'}{_CASTS.get((function, i), '')}"  #706 (line in Coconut source)
        for i, arg in enumerate(args, 1)))  #707 (line in Coconut source)
    params = [  #709 (line in Coconut source)
        Just(  #710 (line in Coconut source)
            (Oid(17), arg, Binary())  #711 (line in Coconut source)
            if (isinstance)(arg, bytes)  #712 (line in Coconut source)
            else (Oid(20), str(arg).encode(), Text()))  #713 (line in Coconut source)
        for arg in args]  #715 (line in Coconut source)
    result = await execParams(conn, f"SELECT {function}({places})", params, Binary())  #717 (line in Coconut source)
    if result.failed:  #718 (line in Coconut source)
        return throwIO(LibPQError(shown_error(result.diagnostics), result.diagnostics))  #719 (line in Coconut source)
    value = (b"" if (__coconut_none_coalesce_3__ := result.rows[0][0]) is None else __coconut_none_coalesce_3__)  #720 (line in Coconut source)
    return pure(  #721 (line in Coconut source)
        value if function == "loread" else int.from_bytes(value, "big", signed=True))  #722 (line in Coconut source)


#: parameters that aren't int8 or bytea

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #702 (line in Coconut source)


_CASTS = {**{  #727 (line in Coconut source)
        (function, 1): "::oid" for function in ("lo_create", "lo_open", "lo_unlink")}, **{  #729 (line in Coconut source)
        (function, 1): "::int4"  #732 (line in Coconut source)
        for function in (  #733 (line in Coconut source)
            "lo_creat",  #734 (line in Coconut source)
            "loread",  #735 (line in Coconut source)
            "lowrite",  #736 (line in Coconut source)
            "lo_lseek64",  #737 (line in Coconut source)
            "lo_tell64",  #738 (line in Coconut source)
            "lo_truncate64",  #739 (line in Coconut source)
            "lo_close")},  #740 (line in Coconut source)
    ("lo_open", 2): "::int4",  #743 (line in Coconut source)
    ("loread", 2): "::int4",  #744 (line in Coconut source)
    ("lo_lseek64", 3): "::int4"}  #745 (line in Coconut source)

_READ, _WRITE = 0x40000, 0x20000  #748 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def loCreat(conn: Connection) -> IO[Oid]:  #751 (line in Coconut source)
    """
    loCreat :: Connection -> IO (Maybe Oid)
    -- a new large object: bytes in the database that can be read and written in
    --  parts, in a transaction
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Oid, _call(conn, "lo_creat", _READ | _WRITE))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loCreat)  #751 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def loCreate(conn: Connection, oid: Oid) -> IO[Oid]:  #760 (line in Coconut source)
    """
    loCreate :: Connection -> Oid -> IO (Maybe Oid)
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Oid, _call(conn, "lo_create", oid.unwrap()))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loCreate)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def loOpen(conn: Connection, oid: Oid, mode: IOMode) -> IO[int]:  #767 (line in Coconut source)
    """
    loOpen :: Connection -> Oid -> IOMode -> IO (Maybe LoFd)
    -- until the end of the transaction, or loClose
    """  #771 (line in Coconut source)
    _coconut_where_flags_0 = _READ if mode == ReadMode() else _READ | _WRITE  #777 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_call(conn, "lo_open", oid.unwrap(), _coconut_where_flags_0), (lambda fd: (  #772 (line in Coconut source)
        pure(fd)  #773 (line in Coconut source)
        if mode != AppendMode()  #774 (line in Coconut source)
        else (fmap)(const(fd), loSeek(conn, fd, SeekFromEnd(), 0)))))  #775 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(loOpen)  #767 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def loWrite(conn: Connection, fd: int, data: bytes) -> IO[int]:  #780 (line in Coconut source)
    """
    loWrite :: Connection -> LoFd -> ByteString -> IO (Maybe Int)
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(_call)(conn, "lowrite", fd, data)  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loWrite)  #780 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def loRead(conn: Connection, fd: int, size: int) -> IO[bytes]:  #787 (line in Coconut source)
    """
    loRead :: Connection -> LoFd -> Int -> IO (Maybe ByteString)
    -- at most so many bytes; b"" is the end
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(_call)(conn, "loread", fd, size)  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loRead)  #787 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def loSeek(conn: Connection, fd: int, mode: SeekMode, offset: int) -> IO[int]:  #795 (line in Coconut source)
    """
    loSeek :: Connection -> LoFd -> SeekMode -> Int -> IO (Maybe Int)
    """  #798 (line in Coconut source)
    return _coconut_tail_call_of(_call)(conn, "lo_lseek64", fd, offset, fromEnum(mode))  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loSeek)  #795 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def loTell(conn: Connection, fd: int) -> IO[int]:  #802 (line in Coconut source)
    """
    loTell :: Connection -> LoFd -> IO (Maybe Int)
    """  #805 (line in Coconut source)
    return _coconut_tail_call_of(_call)(conn, "lo_tell64", fd)  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loTell)  #802 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def loTruncate(conn: Connection, fd: int, size: int) -> IO[Unit]:  #809 (line in Coconut source)
    """
    loTruncate :: Connection -> LoFd -> Int -> IO (Maybe ())
    """  #812 (line in Coconut source)
    return _coconut_tail_call_of(void)(_call(conn, "lo_truncate64", fd, size))  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loTruncate)  #809 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def loClose(conn: Connection, fd: int) -> IO[Unit]:  #816 (line in Coconut source)
    """
    loClose :: Connection -> LoFd -> IO (Maybe ())
    """  #819 (line in Coconut source)
    return _coconut_tail_call_of(void)(_call(conn, "lo_close", fd))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loClose)  #816 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def loUnlink(conn: Connection, oid: Oid) -> IO[Unit]:  #823 (line in Coconut source)
    """
    loUnlink :: Connection -> Oid -> IO (Maybe ())
    -- deletes a large object
    """  #827 (line in Coconut source)
    return _coconut_tail_call_of(void)(_call(conn, "lo_unlink", oid.unwrap()))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loUnlink)  #823 (line in Coconut source)


__all__ = [  #831 (line in Coconut source)
    "Oid",  #832 (line in Coconut source)
    "ExecStatus",  #833 (line in Coconut source)
    "EmptyQuery",  #834 (line in Coconut source)
    "CommandOk",  #835 (line in Coconut source)
    "TuplesOk",  #836 (line in Coconut source)
    "CopyOut",  #837 (line in Coconut source)
    "CopyIn",  #838 (line in Coconut source)
    "CopyBoth",  #839 (line in Coconut source)
    "BadResponse",  #840 (line in Coconut source)
    "NonfatalError",  #841 (line in Coconut source)
    "FatalError",  #842 (line in Coconut source)
    "SingleTuple",  #843 (line in Coconut source)
    "ConnStatus",  #844 (line in Coconut source)
    "ConnectionOk",  #845 (line in Coconut source)
    "ConnectionBad",  #846 (line in Coconut source)
    "TransactionStatus",  #847 (line in Coconut source)
    "TransIdle",  #848 (line in Coconut source)
    "TransActive",  #849 (line in Coconut source)
    "TransInTrans",  #850 (line in Coconut source)
    "TransInError",  #851 (line in Coconut source)
    "TransUnknown",  #852 (line in Coconut source)
    "Format",  #853 (line in Coconut source)
    "Text",  #854 (line in Coconut source)
    "Binary",  #855 (line in Coconut source)
    "DiagField",  #856 (line in Coconut source)
    "DiagSeverity",  #857 (line in Coconut source)
    "DiagSqlstate",  #858 (line in Coconut source)
    "DiagMessagePrimary",  #859 (line in Coconut source)
    "DiagMessageDetail",  #860 (line in Coconut source)
    "DiagMessageHint",  #861 (line in Coconut source)
    "DiagStatementPosition",  #862 (line in Coconut source)
    "DiagInternalPosition",  #863 (line in Coconut source)
    "DiagInternalQuery",  #864 (line in Coconut source)
    "DiagContext",  #865 (line in Coconut source)
    "DiagSchemaName",  #866 (line in Coconut source)
    "DiagTableName",  #867 (line in Coconut source)
    "DiagColumnName",  #868 (line in Coconut source)
    "DiagDatatypeName",  #869 (line in Coconut source)
    "DiagConstraintName",  #870 (line in Coconut source)
    "DiagSourceFile",  #871 (line in Coconut source)
    "DiagSourceLine",  #872 (line in Coconut source)
    "DiagSourceFunction",  #873 (line in Coconut source)
    "Diagnostics",  #874 (line in Coconut source)
    "Result",  #875 (line in Coconut source)
    "Notify",  #876 (line in Coconut source)
    "CopyOutResult",  #877 (line in Coconut source)
    "CopyOutRow",  #878 (line in Coconut source)
    "CopyOutDone",  #879 (line in Coconut source)
    "AuthenticationError",  #880 (line in Coconut source)
    "ConninfoError",  #881 (line in Coconut source)
    "Connection",  #882 (line in Coconut source)
    "LibPQError",  #883 (line in Coconut source)
    "connectdb",  #884 (line in Coconut source)
    "finish",  #885 (line in Coconut source)
    "reset",  #886 (line in Coconut source)
    "status",  #887 (line in Coconut source)
    "db",  #888 (line in Coconut source)
    "user",  #889 (line in Coconut source)
    "pass_",  #890 (line in Coconut source)
    "host",  #891 (line in Coconut source)
    "port",  #892 (line in Coconut source)
    "options",  #893 (line in Coconut source)
    "protocolVersion",  #894 (line in Coconut source)
    "isConnected",  #895 (line in Coconut source)
    "errorMessage",  #896 (line in Coconut source)
    "transactionStatus",  #897 (line in Coconut source)
    "parameterStatus",  #898 (line in Coconut source)
    "serverVersion",  #899 (line in Coconut source)
    "backendPID",  #900 (line in Coconut source)
    "cancel",  #901 (line in Coconut source)
    "setNoticeReceiver",  #902 (line in Coconut source)
    "getNotice",  #903 (line in Coconut source)
    "exec_",  #904 (line in Coconut source)
    "Param",  #905 (line in Coconut source)
    "execParams",  #906 (line in Coconut source)
    "prepare",  #907 (line in Coconut source)
    "execPrepared",  #908 (line in Coconut source)
    "describePrepared",  #909 (line in Coconut source)
    "resultStatus",  #910 (line in Coconut source)
    "resultErrorMessage",  #911 (line in Coconut source)
    "resultErrorField",  #912 (line in Coconut source)
    "ntuples",  #913 (line in Coconut source)
    "nfields",  #914 (line in Coconut source)
    "fname",  #915 (line in Coconut source)
    "fnumber",  #916 (line in Coconut source)
    "ftable",  #917 (line in Coconut source)
    "ftablecol",  #918 (line in Coconut source)
    "fformat",  #919 (line in Coconut source)
    "ftype",  #920 (line in Coconut source)
    "fmod",  #921 (line in Coconut source)
    "fsize",  #922 (line in Coconut source)
    "getvalue",  #923 (line in Coconut source)
    "getisnull",  #924 (line in Coconut source)
    "getlength",  #925 (line in Coconut source)
    "nparams",  #926 (line in Coconut source)
    "paramtype",  #927 (line in Coconut source)
    "cmdStatus",  #928 (line in Coconut source)
    "cmdTuples",  #929 (line in Coconut source)
    "escapeStringConn",  #930 (line in Coconut source)
    "escapeByteaConn",  #931 (line in Coconut source)
    "escapeIdentifier",  #932 (line in Coconut source)
    "unescapeBytea",  #933 (line in Coconut source)
    "putCopyData",  #934 (line in Coconut source)
    "putCopyEnd",  #935 (line in Coconut source)
    "getCopyData",  #936 (line in Coconut source)
    "getResult",  #937 (line in Coconut source)
    "consumeInput",  #938 (line in Coconut source)
    "notifies",  #939 (line in Coconut source)
    "waitForInput",  #940 (line in Coconut source)
    "SeekMode",  #941 (line in Coconut source)
    "AbsoluteSeek",  #942 (line in Coconut source)
    "RelativeSeek",  #943 (line in Coconut source)
    "SeekFromEnd",  #944 (line in Coconut source)
    "loCreat",  #945 (line in Coconut source)
    "loCreate",  #946 (line in Coconut source)
    "loOpen",  #947 (line in Coconut source)
    "loWrite",  #948 (line in Coconut source)
    "loRead",  #949 (line in Coconut source)
    "loSeek",  #950 (line in Coconut source)
    "loTell",  #951 (line in Coconut source)
    "loTruncate",  #952 (line in Coconut source)
    "loClose",  #953 (line in Coconut source)
    "loUnlink"]  #954 (line in Coconut source)
