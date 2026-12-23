#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e410f09

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Database/Persist/Sql/Raw.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Sql.Raw: SQL of your own. Text that isn't a query's own
should always be a parameter, and never made part of the query.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import lift  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelDebug  #13 (line in Coconut source)
from prelude.Control.Monad.Logger import defaultLoc  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ask  #14 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #15 (line in Coconut source)
from prelude.Data.Acquire import allocateAcquire  #15 (line in Coconut source)
from prelude.Data.Acquire import with_  #15 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #16 (line in Coconut source)
from prelude.Data.Conduit import yield_  #16 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #17 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #17 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #17 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import Row  #18 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #18 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #18 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #19 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #19 (line in Coconut source)
from prelude.Database.Persist.Types import PersistMarshalError  #19 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #19 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #19 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #19 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #19 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  #19 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)
from prelude.util import type_parts  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def withBackend(func: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> SqlPersistT[_coconut_typevar_A_0]:  #33 (line in Coconut source)
    """
    -- (not in Haskell) what func does with the connection
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda conn: liftIO(func(conn)))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBackend)  #33 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _logged(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[Unit]:  #40 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #41 (line in Coconut source)
        IO.__pure__(()), lambda log: log(defaultLoc, "SQL", LevelDebug(), f"{sql}; {show(list(values))}"), conn.connLogFunc)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #40 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _execute(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[int]:  #46 (line in Coconut source)
    return _coconut_tail_call_of(_logged(conn, sql, values).__bind__)(lambda _: conn.connExecute(sql, values))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #46 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _rows(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[T.List[Row]]:  #50 (line in Coconut source)
    return _coconut_tail_call_of(_logged(conn, sql, values).__bind__)(lambda _: with_(conn.connQuery(sql, values), lambda rows: IO(lambda: list(rows))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #50 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _parsed(result: Either[str, _coconut_typevar_A_1], row: Row) -> IO[_coconut_typevar_A_1]:  #54 (line in Coconut source)
    """What a row is, or the exception that says why it isn't."""  #55 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: throwIO(PersistMarshalError(f"{err}, vals: {show(row)}")), IO.__pure__, result)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #54 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def _parsed_rows(parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_2]], rows: T.List[Row]) -> IO[T.List[_coconut_typevar_A_2]]:  #59 (line in Coconut source)
    results = list(map(parser, rows))  #60 (line in Coconut source)
    _coconut_case_match_to_0 = next(((err.x, row) for err, row in zip(results, rows) if (isinstance)(err, Left)), None)  #61 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #62 (line in Coconut source)
        _coconut_case_match_check_0 = True  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([T.cast(T.Any, result).x for result in results])  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #63 (line in Coconut source)
            err = _coconut_sentinel  #63 (line in Coconut source)
            row = _coconut_sentinel  #63 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #63 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_case_match_to_0[0]  #63 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_case_match_to_0[1]  #63 (line in Coconut source)
            _coconut_case_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_0:  #63 (line in Coconut source)
            err = _coconut_match_set_name_err  #63 (line in Coconut source)
            row = _coconut_match_set_name_row  #63 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #63 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (err, row) = _parsed(Left(err), row)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
            return _coconut_tail_call_of(_parsed)(Left(err), row)  #63 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #61 (line in Coconut source)
                _coconut.match_already_handled()  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #61 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #61 (line in Coconut source)

    raise _coconut_MatchError('match next(((err.x, row) for err, row in zip(results, rows) if err `isinstance` Left), None):', _coconut_case_match_to_0)  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_rows)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def queryRows(parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_3]], sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]) -> SqlPersistT[T.List[_coconut_typevar_A_3]]:  #66 (line in Coconut source)
    """
    -- (not in Haskell) the results of a query, which can depend on the
    --  connection (for its names, for example), as what parser makes of each
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _rows(conn, *sql(conn)).__bind__(_coconut_partial(_parsed_rows, parser)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryRows)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def rawExecute(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[Unit]:  #74 (line in Coconut source)
    """
    rawExecute :: MonadIO m => Text -> [PersistValue] -> ReaderT SqlBackend m ()
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(rawExecuteCount(sql, values).__fmap__)(const(()))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawExecute)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def rawExecuteCount(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[int]:  #81 (line in Coconut source)
    """
    rawExecuteCount :: MonadIO m => Text -> [PersistValue] -> ReaderT SqlBackend m Int64
    -- how many rows it changed
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _execute(conn, sql, values))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawExecuteCount)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def rawQueryRes(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[Acquire[T.Iterator[Row]]]:  #89 (line in Coconut source)
    """
    rawQueryRes :: Text -> [PersistValue] -> ReaderT SqlBackend m1 (Acquire (ConduitM () [PersistValue] m2 ()))
    -- (here, what's acquired is an iterator)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _logged(conn, sql, values).__fmap__(lambda _: conn.connQuery(sql, values)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawQueryRes)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def rawQuery(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> ConduitT[T.Any, Row, Unit]:  #97 (line in Coconut source)
    """
    rawQuery :: MonadResource m => Text -> [PersistValue] -> ConduitM () [PersistValue] (ReaderT SqlBackend m) ()
    -- each row, as it's needed
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(Right, lambda _: (sql, values))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawQuery)  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def conduitQuery(  #105 (line in Coconut source)
    parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_4]], sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]  #106 (line in Coconut source)
    ) -> ConduitT[T.Any, _coconut_typevar_A_4, Unit]:  #107 (line in Coconut source)
    """
    -- (not in Haskell) queryRows, but as a conduit
    """  #110 (line in Coconut source)
    from prelude.Control.Monad.Trans.Resource import release  #111 (line in Coconut source)

    @_coconut_tco  #113 (line in Coconut source)
    def rest(key: T.Any, rows: T.Iterator[Row]) -> T.Any:  #113 (line in Coconut source)
        return _coconut_tail_call_of((bind))(liftIO(IO(lambda: next(rows, None))), (lambda row: (  #114 (line in Coconut source)
            lift(lift(release(key))) if row is None  #115 (line in Coconut source)
            else (seqM)((bind)(liftIO(_parsed(parser(row), row)), yield_), rest(key, rows)))))  #116 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest, None, lambda: {"T": lambda: T, "Row": lambda: Row})  #113 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #119 (line in Coconut source)
        else:  #119 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #119 (line in Coconut source)
            except _coconut.NameError: pass  #119 (line in Coconut source)
        @_coconut_tco  #119 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #119 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
            _coconut_match_check_0 = False  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_sentinel  #119 (line in Coconut source)
                key = _coconut_sentinel  #119 (line in Coconut source)
                rows = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #119 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #119 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_0[0]  #119 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_0[1]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                key = _coconut_match_set_name_key  #119 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #119 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'lift(lift(_acquired(conn, *sql(conn)))) `bind` (def ((key, rows)) => rest(key, rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
            if _coconut_match_check_0 is False:  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('lift(lift(_acquired(conn, *sql(conn)))) `bind` (def ((key, rows)) => rest(key, rows))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            return _coconut_tail_call_of(rest)(key, rows)  #120 (line in Coconut source)

        return _coconut_lambda_0  #119 (line in Coconut source)
    return _coconut_tail_call_of((_as_conduit))((bind)(lift(ask), (lambda conn:  #119 (line in Coconut source)
        ((bind)(lift(lift(_acquired(conn, *sql(conn)))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))))))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitQuery)  #105 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _acquired(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> T.Any:  #124 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_logged(conn, sql, values)), (lambda _: allocateAcquire(conn.connQuery(sql, values))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acquired)  #124 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _as_conduit(m: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #128 (line in Coconut source)
    from prelude.Data.Conduit import asConduit  #129 (line in Coconut source)
    return _coconut_tail_call_of(asConduit)(m)  #130 (line in Coconut source)


# Results of any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_conduit)  #128 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #136 (line in Coconut source)
if TYPE_CHECKING:  #136 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.typing.Tuple['_coconut_typevar_A_5'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #136 (line in Coconut source)
        __match_args__ = ('unSingle',)  #136 (line in Coconut source)
        def __new__(cls, unSingle: '_coconut_typevar_A_5'):  #136 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #136 (line in Coconut source)
        @_coconut.property  #136 (line in Coconut source)
        def unSingle(self) -> '_coconut_typevar_A_5':  #136 (line in Coconut source)
            raise _coconut.NotImplementedError()  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.typing.NamedTuple("Single", [("unSingle", '_coconut_typevar_A_5')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #136 (line in Coconut source)
        __slots__ = ()  #136 (line in Coconut source)
class Single(_coconut_data_fields_Single[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #136 (line in Coconut source)
    """
    newtype Single a = Single { unSingle :: a }
    -- one column. The type of a column can also be given without it, but in
    --  a tuple a Key is all of an entity's key, while Single[Key[Person]] is one column
    """  #141 (line in Coconut source)


    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('unSingle',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        unSingle: _coconut_typevar_A_5  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSingle,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSingle',))  #136 (line in Coconut source)

class RowType(_coconut.typing.NamedTuple("RowType", [("columns", 'int'), ("entities", 'T.Tuple[T.Any, ...]'), ("parser", '_coconut.typing.Callable[[Row], Either[str, T.Any]]')])):  #144 (line in Coconut source)
    """
    class RawSql a
    -- a type of rows: how many columns it has, which entities it has (each a
    --  ?? in the query), and how a row is parsed
    """  #149 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('columns', 'entities', 'parser')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        columns: int  #144 (line in Coconut source)
        entities: T.Tuple[T.Any, ...]  #144 (line in Coconut source)
        parser: _coconut.typing.Callable[[Row], Either[str, T.Any]]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns, entities, parser,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns', 'entities', 'parser'))  #144 (line in Coconut source)

@memoize(None)  #152 (line in Coconut source)
@_coconut_tco  #153 (line in Coconut source)
def _row_type_of(tp: T.Any) -> RowType:  #153 (line in Coconut source)
    return _coconut_tail_call_of(_row_type)(*type_parts(tp), tp)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row_type_of)  #152 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def rowType(tp: T.Any) -> RowType:  #156 (line in Coconut source)
    """
    -- the RawSql instance of a type: Entity[Person], Key[Person], Single[int],
    --  a Maybe of one of them (all NULL, for Nothing), any type that a
    --  column can have, or a tuple of these
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_row_type_of)(tp)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowType)  #156 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _row_type(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> RowType:  #165 (line in Coconut source)

        _coconut_case_item_0 = origin  #167 (line in Coconut source)
        _coconut_case_item_1 = args  #167 (line in Coconut source)
        if _coconut.bool():  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #167 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #167 (line in Coconut source)
            _coconut_case_record_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #167 (line in Coconut source)
            return RowType(  #167 (line in Coconut source)
                len(keyAndEntityFields(entityDef(_coconut_case_record_0))), (_coconut_case_record_0,), _coconut_partial(fromEntityValues, _coconut_case_record_0))  #168 (line in Coconut source)
        _coconut_case_item_2 = origin  #170 (line in Coconut source)
        _coconut_case_item_3 = args  #170 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #170 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #170 (line in Coconut source)
            _coconut_case_record_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #170 (line in Coconut source)
            return RowType(  #170 (line in Coconut source)
                len(getEntityKeyFields(entityDef(_coconut_case_record_1))), (), _coconut_partial(keyFromValues, _coconut_case_record_1))  #171 (line in Coconut source)
        _coconut_case_item_4 = origin  #173 (line in Coconut source)
        _coconut_case_item_5 = args  #173 (line in Coconut source)
        if _coconut.bool():  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #173 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #173 (line in Coconut source)
            _coconut_case_inner_0 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            _coconut_case_parser_0 = persistParser(_coconut_case_inner_0)  #174 (line in Coconut source)
            return RowType(1, (), lambda row: either(Left, _coconut_base_compose(Single, (Right, 0, False)), _coconut_case_parser_0(row[0])))  #175 (line in Coconut source)
        _coconut_case_item_6 = args  #176 (line in Coconut source)
        if _coconut.bool():  #176 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #176 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #176 (line in Coconut source)
            _coconut_case_origin_0 = origin  #176 (line in Coconut source)
            _coconut_case_inner_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)
            if (_coconut_case_origin_0 is Maybe or _coconut_case_origin_0 is Just) and type_parts(_coconut_case_inner_1)[0] in (Entity, Key):  #176 (line in Coconut source)
                found = rowType(_coconut_case_inner_1)  #177 (line in Coconut source)
                return found._replace(parser=lambda row: (  #178 (line in Coconut source)
                    Right(nothing) if all((x == PersistNull() for x in row)) else either(Left, _coconut_base_compose(Just, (Right, 0, False)), found.parser(row))))  #179 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #181 (line in Coconut source)
        if _coconut_case_origin_1 is tuple and args and Ellipsis not in args:  #181 (line in Coconut source)
            return _tuple_type(list(map(rowType, args)))  #181 (line in Coconut source)
        _coconut_case_parser_1 = persistParser(tp)  #183 (line in Coconut source)
        return RowType(1, (), lambda row: _coconut_case_parser_1(row[0]))  #184 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'RowType'})  #166 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_1:  #167 (line in Coconut source)
            if _coconut_match_args_len == 3:  #167 (line in Coconut source)
                if _coconut_match_args[0] == Entity:  #167 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #167 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #167 (line in Coconut source)
                        _coconut_match_set_name_record = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                record = _coconut_match_set_name_record  #167 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #167 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_type:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)

                return RowType(  #167 (line in Coconut source)
                    len(keyAndEntityFields(entityDef(record))), (record,), _coconut_partial(fromEntityValues, record))  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3:  #170 (line in Coconut source)
                if _coconut_match_args[0] == Key:  #170 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #170 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #170 (line in Coconut source)
                        _coconut_match_set_name_record = _coconut_match_temp_2[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                record = _coconut_match_set_name_record  #170 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #170 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_type:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                return RowType(  #170 (line in Coconut source)
                    len(getEntityKeyFields(entityDef(record))), (), _coconut_partial(keyFromValues, record))  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if _coconut_match_args_len == 3:  #173 (line in Coconut source)
                if _coconut_match_args[0] == Single:  #173 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 1):  #173 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #173 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #173 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_type:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)

                parser = persistParser(inner)  #174 (line in Coconut source)
                return RowType(1, (), lambda row: either(Left, _coconut_base_compose(Single, (Right, 0, False)), parser(row[0])))  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #176 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #176 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #176 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #176 (line in Coconut source)
                if (origin is Maybe or origin is Just) and type_parts(inner)[0] in (Entity, Key):  #176 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #176 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_type:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                    found = rowType(inner)  #177 (line in Coconut source)
                    return _coconut_tail_call_of(found._replace)(parser=lambda row: (  #178 (line in Coconut source)
                        Right(nothing) if all((x == PersistNull() for x in row)) else either(Left, _coconut_base_compose(Just, (Right, 0, False)), found.parser(row))))  #179 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_1 = False  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #181 (line in Coconut source)
                args = _coconut_match_set_name_args  #181 (line in Coconut source)
                if origin is tuple and args and Ellipsis not in args:  #181 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(rowType, args)))  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_1 = False  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #182 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #182 (line in Coconut source)

                parser = persistParser(tp)  #183 (line in Coconut source)
                return RowType(1, (), lambda row: parser(row[0]))  #184 (line in Coconut source)



        if _coconut_match_check_1 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




def _tuple_type(parts: T.List[RowType]) -> RowType:  #187 (line in Coconut source)
    ends = list(scan((_coconut.operator.add), [part.columns for part in parts]))  #188 (line in Coconut source)

    @_coconut_tco  #190 (line in Coconut source)
    def parse(row: Row) -> Either[str, T.Any]:  #190 (line in Coconut source)
        results = [part.parser(row[end - part.columns:end]) for part, end in zip(parts, ends)]  #191 (line in Coconut source)
        failed = [x for x in results if (isinstance)(x, Left)]  #192 (line in Coconut source)
        if failed:  #193 (line in Coconut source)
            return failed[0]  #193 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tuple((x.x for x in results)))  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"Row": lambda: Row, "Either": lambda: Either, "str": lambda: str, "T": lambda: T})  #190 (line in Coconut source)


    return RowType(ends[-1], tuple((entity for part in parts for entity in part.entities)), parse)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_type)  #187 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def rawSql(tp: TypeForm[_coconut_typevar_A_6], sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[T.List[_coconut_typevar_A_6]]:  #198 (line in Coconut source)
    """
    rawSql :: (RawSql a, MonadIO m) => Text -> [PersistValue] -> ReaderT SqlBackend m [a]
    -- the results of a query, as values of a type, where each ?? in the
    --  query stands for the columns of an Entity:
    --  type Books = (Entity[Person]; Single[int])
    --  rawSql(Books, "select ??, count(*) from person, book where person.id = book.owner", [])
    """  #205 (line in Coconut source)
    _coconut_where_found_0 = rowType(tp)  #207 (line in Coconut source)

    @_coconut_tco  #209 (line in Coconut source)
    def _coconut_where_parse_0(row: Row) -> Either[str, T.Any]:  #209 (line in Coconut source)
        if len(row) == _coconut_where_found_0.columns:  #210 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_found_0.parser)(row)  #210 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"rawSql: wrong number of columns, got {len(row)} but expected {_coconut_where_found_0.columns}")  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_parse_0, None, lambda: {"Row": lambda: Row, "Either": lambda: Either, "str": lambda: str, "T": lambda: T})  #209 (line in Coconut source)


    return _coconut_tail_call_of(queryRows)(_coconut_where_parse_0, lambda conn: (_with_columns(conn, _coconut_where_found_0, sql), values))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSql)  #198 (line in Coconut source)


def _with_columns(conn: SqlBackend, found: RowType, sql: str) -> str:  #215 (line in Coconut source)
    """sql with the columns of each entity for each ??."""  #216 (line in Coconut source)
    pieces = sql.split("??")  #217 (line in Coconut source)
    if len(pieces) - 1 != len(found.entities):  #218 (line in Coconut source)
        raise ValueError(  #219 (line in Coconut source)
            f"rawSql: the query has {len(pieces) - 1} of the placeholder ??, but its type has {len(found.entities)} entities")  #220 (line in Coconut source)
    columns = [  #222 (line in Coconut source)
        ", ".join(  #223 (line in Coconut source)
            (f"{conn.connEscape(entityDef(entity).entityDB)}.{conn.connEscape(field.fieldDB)}"  #224 (line in Coconut source)
            for field in keyAndEntityFields(entityDef(entity))))  #225 (line in Coconut source)
        for entity in found.entities]  #227 (line in Coconut source)
    return pieces[0] + "".join((names + piece for names, piece in zip(columns, pieces[1:])))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_columns)  #215 (line in Coconut source)


__all__ = [  #232 (line in Coconut source)
    "withBackend",  #233 (line in Coconut source)
    "queryRows",  #234 (line in Coconut source)
    "rawExecute",  #235 (line in Coconut source)
    "rawExecuteCount",  #236 (line in Coconut source)
    "rawQueryRes",  #237 (line in Coconut source)
    "rawQuery",  #238 (line in Coconut source)
    "conduitQuery",  #239 (line in Coconut source)
    "Single",  #240 (line in Coconut source)
    "RowType",  #241 (line in Coconut source)
    "rowType",  #242 (line in Coconut source)
    "rawSql"]  #243 (line in Coconut source)
