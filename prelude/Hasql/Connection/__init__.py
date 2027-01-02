#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb3ec35aa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Hasql/Connection/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Connection: connections to a server, on each of which one session at a
time runs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #22 (line in Coconut source)
from prelude.Control.Exception import mask  #23 (line in Coconut source)
from prelude.Control.Exception import mask_  #23 (line in Coconut source)
from prelude.Control.Exception import onException  #23 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import connectdb  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import exec_  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import finish  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import serverVersion  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import AuthenticationError  #27 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import Connection as _LibPQ  #27 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import LibPQError  #27 (line in Coconut source)
from prelude.Hasql.Connection.Settings import Settings as _Settings  #30 (line in Coconut source)
from prelude.Hasql.Connection.Settings import _conninfo  #30 (line in Coconut source)
from prelude.Hasql.Connection.Settings import _prepares  #30 (line in Coconut source)
from prelude.Hasql.Decoders import serverError  #31 (line in Coconut source)
from prelude.Hasql.Errors import AcquireError  #32 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionAcquireError  #32 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionPasswordRequiredAcquireError  #32 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionUseError  #32 (line in Coconut source)
from prelude.Hasql.Errors import InitializationConnectionLossAcquireError  #32 (line in Coconut source)
from prelude.Hasql.Errors import InitializationServerErrorAcquireError  #32 (line in Coconut source)
from prelude.Hasql.Errors import LocalConnectionError  #32 (line in Coconut source)
from prelude.Hasql.Errors import UseError  #32 (line in Coconut source)
from prelude.Hasql.Errors import VersionTooOldAcquireError  #32 (line in Coconut source)
from prelude.Hasql.Session import Session  #43 (line in Coconut source)
from prelude.Hasql.Session import run as _run  #43 (line in Coconut source)
from prelude.Hasql.State import State  #44 (line in Coconut source)
from prelude.Hasql.State import UseProblem  #44 (line in Coconut source)


class Connection(_coconut.NamedTuple("Connection", [("state", 'MVar[Maybe[State]]')])):  #47 (line in Coconut source)
    """
    data Connection
    -- a connection that threads can share: a session waits until the one
    --  before it is done
    """  #52 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('state',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        state: MVar[Maybe[State]]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #47 (line in Coconut source)

_START = b"SET client_encoding = 'UTF8';\nSET client_min_messages TO WARNING;"  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def acquire(settings: _Settings) -> IO[Either[AcquireError, Connection]]:  #58 (line in Coconut source)
    """
    acquire :: Settings -> IO (Either AcquireError Connection)
    -- connects, which release undoes. (Haskell's has an adapter before that,
    --  for what it's made from; here that's always Database.PostgreSQL.LibPQ)
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #64 (line in Coconut source)
        (bind)(  #67 (line in Coconut source)
        try_(  #64 (line in Coconut source)
        restore(connectdb(_conninfo(settings))),  #65 (line in Coconut source)
        _ConnectionProblem),  #66 (line in Coconut source)
        (lambda found: (  #68 (line in Coconut source)
            pure(Left(_connection_problem(found.x))) if (isinstance)(found, Left) else  #69 (line in Coconut source)
            (onException)(_started(settings, found.x), finish(found.x))))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire)  #58 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    _ConnectionProblem = _coconut.TypeAliasType("_ConnectionProblem", '_coconut.typing.Union[OSError, AuthenticationError, ValueError]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _ConnectionProblem = _coconut_type_alias('_ConnectionProblem', '_coconut.typing.Union[OSError, AuthenticationError, ValueError]', _coconut.globals())  #75 (line in Coconut source)



@_coconut_tco  #78 (line in Coconut source)
def _connection_problem(err: Exception) -> AcquireError:  #78 (line in Coconut source)
    return _coconut_tail_call_of((  #79 (line in Coconut source)
        ConnectionPasswordRequiredAcquireError if "there's none" in str(err)  #80 (line in Coconut source)
        else ConnectionAcquireError)  #81 (line in Coconut source)
        )(str(err))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connection_problem)  #78 (line in Coconut source)


@do  #85 (line in Coconut source)
@_coconut_lazy_annotated  #86 (line in Coconut source)
async def _started(  #86 (line in Coconut source)
    settings: _Settings,  #87 (line in Coconut source)
    conn: _LibPQ  #88 (line in Coconut source)
    ) -> IO[Either[AcquireError, Connection]]:  #89 (line in Coconut source)
    """A connection, once it has been set up, or what's wrong with it."""  #90 (line in Coconut source)
    version = await serverVersion(conn)  #91 (line in Coconut source)
    problem = (  #92 (line in Coconut source)
        Just(  #93 (line in Coconut source)
            VersionTooOldAcquireError(  #94 (line in Coconut source)
                version // 10000, version // 100 % 100, version % 100))  #95 (line in Coconut source)
        if version < 90000 else await _set_up(conn))  #98 (line in Coconut source)
    if (isinstance)(problem, Just):  #100 (line in Coconut source)
        await finish(conn)  #101 (line in Coconut source)
        return pure(Left(problem.x))  #102 (line in Coconut source)
    state = State(conn, _prepares(settings))  #103 (line in Coconut source)
    return (bind)(newMVar(Just(state)), (lambda var: pure(Right(Connection(var)))))  #104 (line in Coconut source)



@do  #107 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
async def _set_up(conn: _LibPQ) -> IO[Maybe[AcquireError]]:  #108 (line in Coconut source)
    found = await try_(exec_(conn, _START), LibPQError)  #109 (line in Coconut source)
    _coconut_case_match_to_0 = found  #110 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #111 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #111 (line in Coconut source)
        err = _coconut.unmatched  #111 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #111 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_0:  #111 (line in Coconut source)
        err = _coconut_match_set_name_err  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
        return pure(Just(InitializationConnectionLossAcquireError(str(err))))  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #113 (line in Coconut source)
            result = _coconut.unmatched  #113 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #113 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
        if _coconut_case_match_check_0:  #113 (line in Coconut source)
            result = _coconut_match_set_name_result  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
            return pure(  #114 (line in Coconut source)
                Just(  #115 (line in Coconut source)
                    InitializationServerErrorAcquireError(  #116 (line in Coconut source)
                        serverError(result.diagnostics)))  #117 (line in Coconut source)
                if result.failed else nothing)  #120 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #110 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #110 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def release(connection: Connection) -> IO[Unit]:  #124 (line in Coconut source)
    """
    release :: Connection -> IO ()
    -- closes it, once the session that's using it is done. Sessions after that
    --  get a ConnectionUseError
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(  #130 (line in Coconut source)
        (bind)  #131 (line in Coconut source)
        (  #130 (line in Coconut source)
        takeMVar(connection.state),  #131 (line in Coconut source)
            (lambda state: (bind)(putMVar(connection.state, nothing),  #132 (line in Coconut source)
                (lambda _: maybe(pure(()), _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.conn) if TYPE_CHECKING else _coconut.operator.attrgetter("conn")), (finish, 0, False)), state))))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #124 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def use(connection: Connection, session: Session[_coconut_typevar_A_0]) -> IO[Either[UseError, _coconut_typevar_A_0]]:  #139 (line in Coconut source)
    """
    use :: Connection -> Session a -> IO (Either UseError a)
    -- runs a session. After an exception, or an error of the connection, it's
    --  closed; after an error of the session, it can go on being used
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _use(connection, session, restore))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(use)  #139 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #149 (line in Coconut source)

@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def _use(  #149 (line in Coconut source)
    connection: Connection,  #150 (line in Coconut source)
    session: Session[_coconut_typevar_A_1],  #151 (line in Coconut source)
    restore: T.Any  #152 (line in Coconut source)
    ) -> IO[Either[UseError, _coconut_typevar_A_1]]:  #153 (line in Coconut source)
    var = connection.state  #154 (line in Coconut source)
    held = await takeMVar(var)  #155 (line in Coconut source)
    _coconut_case_match_to_1 = held  #156 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #157 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #157 (line in Coconut source)
            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
        await putMVar(var, nothing)  #158 (line in Coconut source)
        return pure(Left(ConnectionUseError(  #159 (line in Coconut source)
            LocalConnectionError("The connection is no longer available"))))  #160 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #162 (line in Coconut source)
            assert not _coconut.isinstance(held, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #162 (line in Coconut source)
            _coconut_match_set_name_state = _coconut.unmatched  #162 (line in Coconut source)
            state = _coconut.unmatched  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #162 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #162 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_3[0]  #162 (line in Coconut source)
                _coconut_case_match_check_1 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_1:  #162 (line in Coconut source)
            state = _coconut_match_set_name_state  #162 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                assert _coconut.isinstance(held, Just)  #162 (line in Coconut source)
            result = await (  #163 (line in Coconut source)
                (onException)(  #165 (line in Coconut source)
                try_(restore(_run(session, state)), UseProblem),  #164 (line in Coconut source)
                ((bind)(putMVar(var, nothing), (lambda _: finish(state.conn))))))  #165 (line in Coconut source)
            _coconut_case_match_to_2 = result  #167 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #168 (line in Coconut source)
                x = _coconut.unmatched  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #168 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #168 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_2:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #168 (line in Coconut source)
                await putMVar(var, held)  #169 (line in Coconut source)
                return pure(Right(x))  #170 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #171 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut.unmatched  #171 (line in Coconut source)
                    problem = _coconut.unmatched  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #171 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_5[0]  #171 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #171 (line in Coconut source)
                if _coconut_case_match_check_2:  #171 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #171 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #171 (line in Coconut source)
                    is_gone = (isinstance)(problem.err, ConnectionUseError)  #172 (line in Coconut source)
                    await putMVar(var, nothing if is_gone else held)  #173 (line in Coconut source)
                    await (finish(state.conn) if is_gone else pure(()))  #174 (line in Coconut source)
                    return pure(Left(problem.err))  #175 (line in Coconut source)


            if _coconut_case_match_check_2 is False:  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #167 (line in Coconut source)
                        _coconut.match_already_handled()  #167 (line in Coconut source)
                    else:  #167 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #167 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #167 (line in Coconut source)
                    assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #167 (line in Coconut source)

        else:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #156 (line in Coconut source)
                    _coconut.match_already_handled()  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #156 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #156 (line in Coconut source)
                assert not _coconut.isinstance(held, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #156 (line in Coconut source)


__all__ = ["Connection", "acquire", "release", "use"]  #178 (line in Coconut source)
