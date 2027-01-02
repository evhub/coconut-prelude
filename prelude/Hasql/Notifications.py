#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfdbe3a47

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Notifications.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Notifications: messages between clients of a database, with NOTIFY and
LISTEN (the hasql-notifications package).

    channel = toPgIdentifier("news")

    @do
    async def main() -> IO[Unit]:
        await listen(connection, channel)
        # (for as long as the connection lasts)
        return waitForNotifications(
            (channel, payload) => print(f"{channel}: {payload}"), connection
        )

    notifyPool(pool, "news", "hello")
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #21 (line in Coconut source)
from prelude.base.deriving import Ord  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #24 (line in Coconut source)
from prelude.Control.Monad import forever  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Connection as _LibPQ  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import consumeInput  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import exec_  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import notifies  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import resultErrorMessage  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import waitForInput  #26 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import LibPQError  #34 (line in Coconut source)
from prelude.Hasql import Connection  #35 (line in Coconut source)
from prelude.Hasql import Decoders  #35 (line in Coconut source)
from prelude.Hasql import Encoders  #35 (line in Coconut source)
from prelude.Hasql import Pool  #35 (line in Coconut source)
from prelude.Hasql import Session  #35 (line in Coconut source)
from prelude.Hasql.Errors import UseError  #36 (line in Coconut source)
from prelude.Hasql.Statement import Statement  #37 (line in Coconut source)
from prelude.Hasql.Statement import unpreparable  #37 (line in Coconut source)


@deriving(Ord)  #40 (line in Coconut source)
class PgIdentifier(_coconut.NamedTuple("PgIdentifier", [("fromPgIdentifier", 'str')])):  #41 (line in Coconut source)
    """
    newtype PgIdentifier
    -- a name in quotes, as it's written in SQL
    """  #45 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('fromPgIdentifier',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        fromPgIdentifier: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromPgIdentifier,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromPgIdentifier',))  #41 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def toPgIdentifier(name: str) -> PgIdentifier:  #48 (line in Coconut source)
    """
    toPgIdentifier :: Text -> PgIdentifier
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(PgIdentifier)('"' + name.replace('"', '""') + '"')  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPgIdentifier)  #48 (line in Coconut source)


def fromPgIdentifier(name: PgIdentifier) -> str:  #55 (line in Coconut source)
    """
    fromPgIdentifier :: PgIdentifier -> Text
    """  #58 (line in Coconut source)
    return name.fromPgIdentifier  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPgIdentifier)  #55 (line in Coconut source)


class FatalError(Exception):  #62 (line in Coconut source)
    """
    newtype FatalError = FatalError {fatalErrorMessage :: String}
    """  #65 (line in Coconut source)

    @property  #67 (line in Coconut source)
    def fatalErrorMessage(self) -> str:  #68 (line in Coconut source)
        return str(self)  #68 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #68 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

_coconut_where_text_0: Encoders.Params[T.Any] = Encoders.param(Encoders.nonNullable(Encoders.  #71 (line in Coconut source)
    text))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


_notify: Statement[(_coconut.typing.Tuple[str, str]), Unit] = unpreparable(  #71 (line in Coconut source)
    "SELECT pg_notify($1, $2)",  #72 (line in Coconut source)
    _coconut_where_text_0.__contramap__(_coconut.operator.itemgetter((0))).__mappend__(_coconut_where_text_0.__contramap__(_coconut.operator.itemgetter((1)))),  #73 (line in Coconut source)
    Decoders.noResult)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def notifyPool(  #79 (line in Coconut source)
    pool: Pool.Pool,  #80 (line in Coconut source)
    channel: str,  #81 (line in Coconut source)
    message: str  #82 (line in Coconut source)
    ) -> IO[Either[Pool.UsageError, Unit]]:  #83 (line in Coconut source)
    """
    notifyPool :: Pool -> Text -> Text -> IO (Either UsageError ())
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(Pool.use)(pool, Session.statement((channel, message), _notify))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notifyPool)  #79 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def notify(  #90 (line in Coconut source)
    connection: Connection.Connection,  #91 (line in Coconut source)
    channel: PgIdentifier,  #92 (line in Coconut source)
    message: str  #93 (line in Coconut source)
    ) -> IO[Either[UseError, Unit]]:  #94 (line in Coconut source)
    """
    notify :: Connection -> PgIdentifier -> Text -> IO (Either UseError ())
    """  #97 (line in Coconut source)
    # (the same statement as notifyPool's, which Haskell's isn't: a message with
    # a quote in it would be SQL there)
    _coconut_where_name_0 = channel.fromPgIdentifier[1:-1].replace('""', '"')  #101 (line in Coconut source)


    return _coconut_tail_call_of(Connection.use)(connection, Session.statement((_coconut_where_name_0, message), _notify))  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(notify)  #90 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def listen(connection: Connection.Connection, channel: PgIdentifier) -> IO[Unit]:  #104 (line in Coconut source)
    """
    listen :: Connection -> PgIdentifier -> IO ()
    -- makes the connection get what's sent to a channel
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(_command)(connection, f"LISTEN {channel.fromPgIdentifier}")  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def unlisten(connection: Connection.Connection, channel: PgIdentifier) -> IO[Unit]:  #112 (line in Coconut source)
    """
    unlisten :: Connection -> PgIdentifier -> IO ()
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_command)(connection, f"UNLISTEN {channel.fromPgIdentifier}")  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlisten)  #112 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def _on_libpq(  #119 (line in Coconut source)
    connection: Connection.Connection,  #120 (line in Coconut source)
    action: _coconut.typing.Callable[[_LibPQ], IO[_coconut_typevar_A_0]]  #121 (line in Coconut source)
    ) -> IO[Unit]:  #122 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #125 (line in Coconut source)
        Connection.use(connection, Session.onLibpqConnection(  #123 (line in Coconut source)
        lambda conn: (bind)(action(conn), (lambda x: pure((Right(x), conn)))))),  #124 (line in Coconut source)
        (lambda found: (  #126 (line in Coconut source)
            throwIO(FatalError(f"{found.x}")) if (isinstance)(found, Left) else pure(()))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_libpq)  #119 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _command(connection: Connection.Connection, sql: str) -> IO[Unit]:  #132 (line in Coconut source)
    return _coconut_tail_call_of(_on_libpq)(connection, lambda conn: (bind)(exec_(conn, sql),  #133 (line in Coconut source)
        (lambda result: (  #134 (line in Coconut source)
            throwIO(  #135 (line in Coconut source)
                FatalError(  #136 (line in Coconut source)
                    maybe("", ((lambda _coconut_obj: _coconut_obj.decode("utf-8", "replace")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8", "replace")), resultErrorMessage(result))))  #137 (line in Coconut source)
            if result.failed else pure(())))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #132 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def waitForNotifications(  #145 (line in Coconut source)
    handler: _coconut.typing.Callable[[str, str], IO[T.Any]],  #146 (line in Coconut source)
    connection: Connection.Connection  #147 (line in Coconut source)
    ) -> IO[Unit]:  #148 (line in Coconut source)
    """
    waitForNotifications :: (ByteString -> ByteString -> IO ()) -> Connection -> IO ()
    -- does something for each notification, with its channel and its message,
    --  for as long as the connection lasts, which nothing else can use meanwhile
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_on_libpq)(connection, lambda conn: forever(_handle_next(handler, conn)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForNotifications)  #145 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _handle_next(handler: _coconut.typing.Callable[[str, str], IO[T.Any]], conn: _LibPQ) -> IO[Unit]:  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))(notifies(conn), (lambda found: (  #158 (line in Coconut source)
        handler(found.x.notifyRelname.decode(), found.x.notifyExtra.decode())  #159 (line in Coconut source)
        if (isinstance)(found, Just) else _wait(conn))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_next)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _wait(conn: _LibPQ) -> IO[T.Any]:  #164 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_((bind)(consumeInput(conn), (lambda _: waitForInput(conn))), LibPQError),  #165 (line in Coconut source)
        (lambda found: (  #166 (line in Coconut source)
            throwIO(FatalError(f"{found.x}")) if (isinstance)(found, Left) else pure(()))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #164 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "notifyPool",  #173 (line in Coconut source)
    "notify",  #174 (line in Coconut source)
    "listen",  #175 (line in Coconut source)
    "unlisten",  #176 (line in Coconut source)
    "waitForNotifications",  #177 (line in Coconut source)
    "PgIdentifier",  #178 (line in Coconut source)
    "toPgIdentifier",  #179 (line in Coconut source)
    "fromPgIdentifier",  #180 (line in Coconut source)
    "FatalError"]  #181 (line in Coconut source)
