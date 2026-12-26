#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x247586d1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Persist/Sql/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Sql.Run: running actions, each in a transaction that's
undone if there's an exception.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import asIO  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Exception import bracket  #9 (line in Coconut source)
from prelude.Control.Exception import mask  #9 (line in Coconut source)
from prelude.Control.Exception import onException  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #11 (line in Coconut source)
from prelude.Data.Pool import Pool  #12 (line in Coconut source)
from prelude.Data.Pool import defaultPoolConfig  #12 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #12 (line in Coconut source)
from prelude.Data.Pool import newPool  #12 (line in Coconut source)
from prelude.Data.Pool import withResource  #12 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #19 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import IsolationLevel  #20 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #20 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    ConnectionPool = _coconut.TypeAliasType("ConnectionPool", 'Pool[SqlBackend]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    ConnectionPool = _coconut_type_alias('ConnectionPool', 'Pool[SqlBackend]', _coconut.globals())  #23 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def _run_in(  #26 (line in Coconut source)
    level: Maybe[IsolationLevel],  #27 (line in Coconut source)
    action: SqlPersistT[_coconut_typevar_A_0],  #28 (line in Coconut source)
    conn: SqlBackend  #29 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #30 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #31 (line in Coconut source)
        ((seqM)(  #33 (line in Coconut source)
        conn.connBegin(level),  #32 (line in Coconut source)
        onException(restore(_unwrapped(action, conn)), conn.connRollback))  #33 (line in Coconut source)
        ).__bind__(lambda result: onException(conn.connCommit, conn.connRollback).__fmap__(const(result))))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_in)  #26 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _unwrapped(action: SqlPersistT[_coconut_typevar_A_1], conn: SqlBackend) -> IO[_coconut_typevar_A_1]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(asIO)(runResourceT(runReaderT(action, conn)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwrapped)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def runSqlConn(action: SqlPersistT[_coconut_typevar_A_2], conn: SqlBackend) -> IO[_coconut_typevar_A_2]:  #41 (line in Coconut source)
    """
    runSqlConn :: MonadUnliftIO m => ReaderT SqlBackend m a -> SqlBackend -> m a
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(_run_in)(nothing, action, conn)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlConn)  #41 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def runSqlConnWithIsolation(  #48 (line in Coconut source)
    action: SqlPersistT[_coconut_typevar_A_3],  #49 (line in Coconut source)
    conn: SqlBackend,  #50 (line in Coconut source)
    level: IsolationLevel  #51 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #52 (line in Coconut source)
    """
    runSqlConnWithIsolation :: MonadUnliftIO m => ReaderT SqlBackend m a -> SqlBackend -> IsolationLevel -> m a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_run_in)(Just(level), action, conn)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlConnWithIsolation)  #48 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def runSqlPool(action: SqlPersistT[_coconut_typevar_A_4], pool: ConnectionPool) -> IO[_coconut_typevar_A_4]:  #59 (line in Coconut source)
    """
    runSqlPool :: MonadUnliftIO m => ReaderT SqlBackend m a -> Pool SqlBackend -> m a
    -- with one of the pool's connections
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(withResource)(pool, _coconut_partial(runSqlConn, action))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlPool)  #59 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def runSqlPoolWithIsolation(  #67 (line in Coconut source)
    action: SqlPersistT[_coconut_typevar_A_5],  #68 (line in Coconut source)
    pool: ConnectionPool,  #69 (line in Coconut source)
    level: IsolationLevel  #70 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #71 (line in Coconut source)
    """
    runSqlPoolWithIsolation :: MonadUnliftIO m => ReaderT SqlBackend m a -> Pool SqlBackend -> IsolationLevel -> m a
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(withResource)(pool, lambda conn: runSqlConnWithIsolation(action, conn, level))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlPoolWithIsolation)  #67 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def runSqlPoolNoTransaction(action: SqlPersistT[_coconut_typevar_A_6], pool: ConnectionPool) -> IO[_coconut_typevar_A_6]:  #78 (line in Coconut source)
    """
    runSqlPoolNoTransaction :: ReaderT SqlBackend m a -> Pool SqlBackend -> Maybe IsolationLevel -> m a
    -- each statement is done at once, even if a later one fails
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(withResource)(pool, _coconut_partial(_unwrapped, action))  #83 (line in Coconut source)


#: runSqlPersistMPool :: ReaderT SqlBackend (NoLoggingT (ResourceT IO)) a -> Pool SqlBackend -> IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlPoolNoTransaction)  #78 (line in Coconut source)


runSqlPersistMPool = runSqlPool  #87 (line in Coconut source)

#: runSqlPersistM :: ReaderT SqlBackend (NoLoggingT (ResourceT IO)) a -> SqlBackend -> IO a
runSqlPersistM = runSqlConn  #90 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def withSqlConn(open_: IO[SqlBackend], use: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_7]]) -> IO[_coconut_typevar_A_7]:  #93 (line in Coconut source)
    """
    withSqlConn :: MonadUnliftIO m => (LogFunc -> IO SqlBackend) -> (SqlBackend -> m a) -> m a
    -- closes the connection at the end
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(open_, ((lambda _coconut_obj: _coconut_obj.connClose) if TYPE_CHECKING else _coconut.operator.attrgetter("connClose")), use)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlConn)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def createSqlPool(open_: IO[SqlBackend], size: int) -> IO[ConnectionPool]:  #101 (line in Coconut source)
    """
    createSqlPool :: MonadUnliftIO m => (LogFunc -> IO SqlBackend) -> Int -> m (Pool SqlBackend)
    -- at most size connections, which close if they aren't used for ten minutes
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(newPool)(defaultPoolConfig(open_, ((lambda _coconut_obj: _coconut_obj.connClose) if TYPE_CHECKING else _coconut.operator.attrgetter("connClose")), 600, size))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSqlPool)  #101 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def withSqlPool(  #109 (line in Coconut source)
    open_: IO[SqlBackend],  #110 (line in Coconut source)
    size: int,  #111 (line in Coconut source)
    use: _coconut.typing.Callable[[ConnectionPool], IO[_coconut_typevar_A_8]]  #112 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_8]:  #113 (line in Coconut source)
    """
    withSqlPool :: MonadUnliftIO m => (LogFunc -> IO SqlBackend) -> Int -> (Pool SqlBackend -> m a) -> m a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createSqlPool(open_, size), destroyAllResources, use)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSqlPool)  #109 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def transactionSave() -> SqlPersistT[Unit]:  #120 (line in Coconut source)
    """
    transactionSave :: MonadIO m => ReaderT SqlBackend m ()
    -- commits the transaction so far, and starts a new one
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (seqM)(conn.connCommit, conn.connBegin(nothing)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transactionSave)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def transactionUndo() -> SqlPersistT[Unit]:  #128 (line in Coconut source)
    """
    transactionUndo :: MonadIO m => ReaderT SqlBackend m ()
    -- undoes the transaction so far, and starts a new one
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: (seqM)(conn.connRollback, conn.connBegin(nothing)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transactionUndo)  #128 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "runSqlConn",  #137 (line in Coconut source)
    "runSqlConnWithIsolation",  #138 (line in Coconut source)
    "runSqlPool",  #139 (line in Coconut source)
    "runSqlPoolWithIsolation",  #140 (line in Coconut source)
    "runSqlPoolNoTransaction",  #141 (line in Coconut source)
    "runSqlPersistMPool",  #142 (line in Coconut source)
    "runSqlPersistM",  #143 (line in Coconut source)
    "withSqlConn",  #144 (line in Coconut source)
    "createSqlPool",  #145 (line in Coconut source)
    "withSqlPool",  #146 (line in Coconut source)
    "transactionSave",  #147 (line in Coconut source)
    "transactionUndo",  #148 (line in Coconut source)
    "ConnectionPool"]  #149 (line in Coconut source)
