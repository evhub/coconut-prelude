#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1473c0f7

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Control.Exception import throwIO  #22 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelDebug  #23 (line in Coconut source)
from prelude.Control.Monad.Logger import defaultLoc  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ask  #24 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #25 (line in Coconut source)
from prelude.Data.Acquire import allocateAcquire  #25 (line in Coconut source)
from prelude.Data.Acquire import with_  #25 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #26 (line in Coconut source)
from prelude.Data.Conduit import yield_  #26 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #27 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #27 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import Row  #32 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlBackend  #32 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #32 (line in Coconut source)
from prelude.Database.Persist.Types import Entity  #33 (line in Coconut source)
from prelude.Database.Persist.Types import Key  #33 (line in Coconut source)
from prelude.Database.Persist.Types import PersistMarshalError  #33 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #33 (line in Coconut source)
from prelude.Database.Persist.Types import fromEntityValues  #33 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #33 (line in Coconut source)
from prelude.Database.Persist.Types import keyAndEntityFields  #33 (line in Coconut source)
from prelude.Database.Persist.Types import keyFromValues  #33 (line in Coconut source)
from prelude.typevars import TypeForm  #43 (line in Coconut source)
from prelude.util import type_parts  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def withBackend(func: _coconut.typing.Callable[[SqlBackend], IO[_coconut_typevar_A_0]]) -> SqlPersistT[_coconut_typevar_A_0]:  #47 (line in Coconut source)
    """
    -- (not in Haskell) what func does with the connection
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda conn: liftIO(func(conn)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBackend)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _logged(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[Unit]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #55 (line in Coconut source)
        IO.__pure__(()),  #56 (line in Coconut source)
        lambda log: log(defaultLoc, "SQL", LevelDebug(), f"{sql}; {show(list(values))}"),  #57 (line in Coconut source)
        conn.connLogFunc)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _execute(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[int]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(_logged(conn, sql, values).__bind__)(lambda _: conn.connExecute(sql, values))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #62 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _rows(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> IO[T.List[Row]]:  #66 (line in Coconut source)
    return _coconut_tail_call_of(_logged(conn, sql, values).__bind__)(  #67 (line in Coconut source)
        lambda _: with_(conn.connQuery(sql, values), lambda rows: IO(lambda: list(rows))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #66 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _parsed(result: Either[str, _coconut_typevar_A_1], row: Row) -> IO[_coconut_typevar_A_1]:  #72 (line in Coconut source)
    """What a row is, or the exception that says why it isn't."""  #73 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #74 (line in Coconut source)
        lambda err: throwIO(PersistMarshalError(f"{err}, vals: {show(row)}")),  #75 (line in Coconut source)
        IO.__pure__,  #76 (line in Coconut source)
        result)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #72 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _parsed_rows(parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_2]], rows: T.List[Row]) -> IO[T.List[_coconut_typevar_A_2]]:  #81 (line in Coconut source)
    results = list(map(parser, rows))  #82 (line in Coconut source)
    _coconut_case_match_to_0 = next(  #83 (line in Coconut source)
        ((err.x, row) for err, row in zip(results, rows) if (isinstance)(err, Left)), None)  #84 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #86 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #86 (line in Coconut source)
        _coconut_case_match_check_0 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([T.cast(T.Any, result).x for result in results])  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #87 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_sentinel  #87 (line in Coconut source)
            err = _coconut_sentinel  #87 (line in Coconut source)
            row = _coconut_sentinel  #87 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #87 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_case_match_to_0[0]  #87 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_case_match_to_0[1]  #87 (line in Coconut source)
            _coconut_case_match_check_0 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_0:  #87 (line in Coconut source)
            err = _coconut_match_set_name_err  #87 (line in Coconut source)
            row = _coconut_match_set_name_row  #87 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #87 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (err, row)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(_parsed)(Left(err), row)  #87 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #83 (line in Coconut source)
                _coconut.match_already_handled()  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #83 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #83 (line in Coconut source)

    raise _coconut_MatchError('match next(((err.x, row) for err, row in zip(results, rows) if err `isinstance` Left), None):', _coconut_case_match_to_0)  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_rows)  #81 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def queryRows(  #90 (line in Coconut source)
    parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_3]],  #91 (line in Coconut source)
    sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]  #92 (line in Coconut source)
    ) -> SqlPersistT[T.List[_coconut_typevar_A_3]]:  #93 (line in Coconut source)
    """
    -- (not in Haskell) the results of a query, which can depend on the
    --  connection (for its names, for example), as what parser makes of each
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _rows(conn, *sql(conn)).__bind__(_coconut_partial(_parsed_rows, parser)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryRows)  #90 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def rawExecute(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[Unit]:  #101 (line in Coconut source)
    """
    rawExecute :: MonadIO m => Text -> [PersistValue] -> ReaderT SqlBackend m ()
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(rawExecuteCount(sql, values).__fmap__)(const(()))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawExecute)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def rawExecuteCount(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> SqlPersistT[int]:  #108 (line in Coconut source)
    """
    rawExecuteCount :: MonadIO m => Text -> [PersistValue] -> ReaderT SqlBackend m Int64
    -- how many rows it changed
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(lambda conn: _execute(conn, sql, values))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawExecuteCount)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def rawQueryRes(  #116 (line in Coconut source)
    sql: str,  #117 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #118 (line in Coconut source)
    ) -> SqlPersistT[Acquire[T.Iterator[Row]]]:  #119 (line in Coconut source)
    """
    rawQueryRes :: Text -> [PersistValue] -> ReaderT SqlBackend m1 (Acquire (ConduitM () [PersistValue] m2 ()))
    -- (here, what's acquired is an iterator)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(withBackend)(  #124 (line in Coconut source)
        lambda conn: _logged(conn, sql, values).__fmap__(lambda _: conn.connQuery(sql, values)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawQueryRes)  #116 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def rawQuery(sql: str, values: _coconut.typing.Sequence[PersistValue]) -> ConduitT[T.Any, Row, Unit]:  #129 (line in Coconut source)
    """
    rawQuery :: MonadResource m => Text -> [PersistValue] -> ConduitM () [PersistValue] (ReaderT SqlBackend m) ()
    -- each row, as it's needed
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(conduitQuery)(Right, lambda _: (sql, values))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawQuery)  #129 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def conduitQuery(  #137 (line in Coconut source)
    parser: _coconut.typing.Callable[[Row], Either[str, _coconut_typevar_A_4]],  #138 (line in Coconut source)
    sql: _coconut.typing.Callable[[SqlBackend], (_coconut.typing.Tuple[str, _coconut.typing.Sequence[PersistValue]])]  #139 (line in Coconut source)
    ) -> ConduitT[T.Any, _coconut_typevar_A_4, Unit]:  #140 (line in Coconut source)
    """
    -- (not in Haskell) queryRows, but as a conduit
    """  #143 (line in Coconut source)
    from prelude.Control.Monad.Trans.Resource import release  #144 (line in Coconut source)

    @_coconut_tco  #146 (line in Coconut source)
    def rest(key: T.Any, rows: T.Iterator[Row]) -> T.Any:  #146 (line in Coconut source)
        return _coconut_tail_call_of((bind))(liftIO(IO(lambda: next(rows, None))), (lambda row: (  #147 (line in Coconut source)
            lift(lift(release(key))) if row is None  #148 (line in Coconut source)
            else (seqM)((bind)(liftIO(_parsed(parser(row), row)), yield_), rest(key, rows)))))  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest, None, lambda: {"T": lambda: T, "Row": lambda: Row})  #146 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            conn = _coconut.typing.cast(_coconut.typing.Any, None)  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            try: conn = _coconut_lambda_locals_0['conn'] if 'conn' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #152 (line in Coconut source)
            except _coconut.NameError: pass  #152 (line in Coconut source)
        @_coconut_tco  #152 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_sentinel  #152 (line in Coconut source)
                key = _coconut_sentinel  #152 (line in Coconut source)
                rows = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, rows))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #152 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, rows))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #152 (line in Coconut source)
            _coconut_match_set_name_rows = _coconut_match_temp_0[1]  #152 (line in Coconut source)
            if _coconut_match_kwargs:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, rows))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            key = _coconut_match_set_name_key  #152 (line in Coconut source)
            rows = _coconut_match_set_name_rows  #152 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((key, rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
            return _coconut_tail_call_of(rest)(key, rows)  #154 (line in Coconut source)

        return _coconut_lambda_0  #152 (line in Coconut source)
    return _coconut_tail_call_of((_as_conduit))(  #152 (line in Coconut source)
        (bind)(  #154 (line in Coconut source)
        lift(ask), (lambda conn: ((bind)(  #152 (line in Coconut source)
        lift(lift(_acquired(conn, *sql(conn)))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: conn, )))))))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitQuery)  #137 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _acquired(conn: SqlBackend, sql: str, values: _coconut.typing.Sequence[PersistValue]) -> T.Any:  #158 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_logged(conn, sql, values)),  #159 (line in Coconut source)
        (lambda _: allocateAcquire(conn.connQuery(sql, values))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acquired)  #158 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _as_conduit(m: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #164 (line in Coconut source)
    from prelude.Data.Conduit import asConduit  #165 (line in Coconut source)
    return _coconut_tail_call_of(asConduit)(m)  #166 (line in Coconut source)


# Results of any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_conduit)  #164 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #172 (line in Coconut source)
if TYPE_CHECKING:  #172 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.typing.Tuple['_coconut_typevar_A_5'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #172 (line in Coconut source)
        __match_args__ = ('unSingle',)  #172 (line in Coconut source)
        def __new__(cls, unSingle: '_coconut_typevar_A_5'):  #172 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def unSingle(self) -> '_coconut_typevar_A_5':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.NamedTuple("Single", [("unSingle", '_coconut_typevar_A_5')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #172 (line in Coconut source)
        __slots__ = ()  #172 (line in Coconut source)
class Single(_coconut_data_fields_Single[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #172 (line in Coconut source)
    """
    newtype Single a = Single { unSingle :: a }
    -- one column. The type of a column can also be given without it, but in
    --  a tuple a Key is all of an entity's key, while Single[Key[Person]] is one column
    """  #177 (line in Coconut source)


    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('unSingle',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        unSingle: _coconut_typevar_A_5  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSingle,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSingle',))  #172 (line in Coconut source)

class RowType(_coconut.NamedTuple("RowType", [("columns", 'int'), ("entities", 'T.Tuple[T.Any, ...]'), ("parser", '_coconut.typing.Callable[[Row], Either[str, T.Any]]')])):  #180 (line in Coconut source)
    """
    class RawSql a
    -- a type of rows: how many columns it has, which entities it has (each a
    --  ?? in the query), and how a row is parsed
    """  #189 (line in Coconut source)


    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('columns', 'entities', 'parser')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        columns: int  #180 (line in Coconut source)
        entities: T.Tuple[T.Any, ...]  #180 (line in Coconut source)
        parser: _coconut.typing.Callable[[Row], Either[str, T.Any]]  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns, entities, parser,) = _coconut.data_field_getters(3)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns', 'entities', 'parser'))  #180 (line in Coconut source)

@memoize(None)  #192 (line in Coconut source)
@_coconut_tco  #193 (line in Coconut source)
def _row_type_of(tp: T.Any) -> RowType:  #193 (line in Coconut source)
    return _coconut_tail_call_of(_row_type)(*type_parts(tp), tp)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row_type_of)  #192 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def rowType(tp: T.Any) -> RowType:  #196 (line in Coconut source)
    """
    -- the RawSql instance of a type: Entity[Person], Key[Person], Single[int],
    --  a Maybe of one of them (all NULL, for Nothing), any type that a
    --  column can have, or a tuple of these
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_row_type_of)(tp)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowType)  #196 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _row_type(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> RowType:  #205 (line in Coconut source)

        _coconut_case_item_0 = origin  #207 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #207 (line in Coconut source)
        _coconut_case_item_1 = args  #207 (line in Coconut source)
        if _coconut.bool():  #207 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #207 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #207 (line in Coconut source)
            _coconut_case_record_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #207 (line in Coconut source)
            return RowType(  #207 (line in Coconut source)
                len(keyAndEntityFields(entityDef(_coconut_case_record_0))), (_coconut_case_record_0,), _coconut_partial(fromEntityValues, _coconut_case_record_0))  #208 (line in Coconut source)
        _coconut_case_item_2 = origin  #210 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #210 (line in Coconut source)
        _coconut_case_item_3 = args  #210 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #210 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #210 (line in Coconut source)
            _coconut_case_record_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #210 (line in Coconut source)
            return RowType(  #210 (line in Coconut source)
                len(getEntityKeyFields(entityDef(_coconut_case_record_1))), (), _coconut_partial(keyFromValues, _coconut_case_record_1))  #211 (line in Coconut source)
        _coconut_case_item_4 = origin  #213 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #213 (line in Coconut source)
        _coconut_case_item_5 = args  #213 (line in Coconut source)
        if _coconut.bool():  #213 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #213 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #213 (line in Coconut source)
            _coconut_case_inner_0 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #213 (line in Coconut source)
            _coconut_case_parser_0 = persistParser(_coconut_case_inner_0)  #214 (line in Coconut source)
            return RowType(1, (), lambda row: either(Left, _coconut_base_compose(Single, (Right, 0, False)), _coconut_case_parser_0(row[0])))  #215 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #216 (line in Coconut source)
        _coconut_case_item_6 = args  #216 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #216 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #216 (line in Coconut source)
            _coconut_case_origin_0 = origin  #216 (line in Coconut source)
            _coconut_case_inner_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            if (_coconut_case_origin_0 is Maybe or _coconut_case_origin_0 is Just) and type_parts(_coconut_case_inner_1)[0] in (Entity, Key):  #220 (line in Coconut source)
                found = rowType(_coconut_case_inner_1)  #222 (line in Coconut source)
                return found._replace(parser=lambda row: (  #223 (line in Coconut source)
                    Right(nothing)  #224 (line in Coconut source)
                    if all((x == PersistNull() for x in row))  #225 (line in Coconut source)
                    else either(Left, _coconut_base_compose(Just, (Right, 0, False)), found.parser(row))))  #226 (line in Coconut source)
        _coconut_case_origin_1 = origin  #228 (line in Coconut source)
        if _coconut_case_origin_1 is tuple and args and Ellipsis not in args:  #231 (line in Coconut source)
            return _tuple_type(list(map(rowType, args)))  #232 (line in Coconut source)
        _coconut_case_parser_1 = persistParser(tp)  #234 (line in Coconut source)
        return RowType(1, (), lambda row: _coconut_case_parser_1(row[0]))  #235 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'RowType'})  #205 (line in Coconut source)
    def _row_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_0:  #207 (line in Coconut source)
            if _coconut_match_args_len == 3:  #207 (line in Coconut source)
                if _coconut_match_args[0] == Entity:  #207 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #207 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #207 (line in Coconut source)
                        _coconut_match_set_name_record = _coconut_match_temp_1[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                record = _coconut_match_set_name_record  #207 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #207 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Entity, (record,), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)

                return RowType(  #207 (line in Coconut source)
                    len(keyAndEntityFields(entityDef(record))), (record,), _coconut_partial(fromEntityValues, record))  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 3:  #210 (line in Coconut source)
                if _coconut_match_args[0] == Key:  #210 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #210 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #210 (line in Coconut source)
                        _coconut_match_set_name_record = _coconut_match_temp_2[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                record = _coconut_match_set_name_record  #210 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #210 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Key, (record,), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)

                return RowType(  #210 (line in Coconut source)
                    len(getEntityKeyFields(entityDef(record))), (), _coconut_partial(keyFromValues, record))  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 3:  #213 (line in Coconut source)
                if _coconut_match_args[0] == Single:  #213 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #213 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 1):  #213 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #213 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Single, (inner,), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                parser = persistParser(inner)  #214 (line in Coconut source)
                return RowType(1, (), lambda row: either(Left, _coconut_base_compose(Single, (Right, 0, False)), parser(row[0])))  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #216 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #216 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #216 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #216 (line in Coconut source)
                if (origin is Maybe or origin is Just) and type_parts(inner)[0] in (Entity, Key):  #220 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #216 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (inner,), _ if (origin is Maybe or origin is Just) and type_parts(inner)[0] in (Entity, Key))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                    found = rowType(inner)  #222 (line in Coconut source)
                    return _coconut_tail_call_of(found._replace)(parser=lambda row: (  #223 (line in Coconut source)
                        Right(nothing)  #224 (line in Coconut source)
                        if all((x == PersistNull() for x in row))  #225 (line in Coconut source)
                        else either(Left, _coconut_base_compose(Just, (Right, 0, False)), found.parser(row))))  #226 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_0 = False  #216 (line in Coconut source)

        if not _coconut_match_check_0:  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_0 = True  #228 (line in Coconut source)
            if _coconut_match_check_0:  #228 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #228 (line in Coconut source)
                args = _coconut_match_set_name_args  #228 (line in Coconut source)
                if origin is tuple and args and Ellipsis not in args:  #231 (line in Coconut source)

                    return _coconut_tail_call_of(_tuple_type)(list(map(rowType, args)))  #232 (line in Coconut source)
                else:  #231 (line in Coconut source)
                    _coconut_match_check_0 = False  #228 (line in Coconut source)

        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #233 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #233 (line in Coconut source)

                parser = persistParser(tp)  #234 (line in Coconut source)
                return RowType(1, (), lambda row: parser(row[0]))  #235 (line in Coconut source)



        if _coconut_match_check_0 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_type', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




def _tuple_type(parts: T.List[RowType]) -> RowType:  #238 (line in Coconut source)
    ends = list(scan((_coconut.operator.add), [part.columns for part in parts]))  #239 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def parse(row: Row) -> Either[str, T.Any]:  #241 (line in Coconut source)
        results = [  #242 (line in Coconut source)
            part.parser(row[end - part.columns:end]) for part, end in zip(parts, ends)]  #243 (line in Coconut source)
        failed = [x for x in results if (isinstance)(x, Left)]  #245 (line in Coconut source)
        if failed:  #246 (line in Coconut source)
            return failed[0]  #246 (line in Coconut source)
        return _coconut_tail_call_of(Right)(tuple((x.x for x in results)))  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"Row": lambda: Row, "Either": lambda: Either, "str": lambda: str, "T": lambda: T})  #241 (line in Coconut source)


    return RowType(ends[-1], tuple((entity for part in parts for entity in part.entities)), parse)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_type)  #238 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def rawSql(  #251 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #252 (line in Coconut source)
    sql: str,  #253 (line in Coconut source)
    values: _coconut.typing.Sequence[PersistValue]  #254 (line in Coconut source)
    ) -> SqlPersistT[T.List[_coconut_typevar_A_6]]:  #255 (line in Coconut source)
    """
    rawSql :: (RawSql a, MonadIO m) => Text -> [PersistValue] -> ReaderT SqlBackend m [a]
    -- the results of a query, as values of a type, where each ?? in the
    --  query stands for the columns of an Entity:
    --  type Books = (Entity[Person]; Single[int])
    --  rawSql(Books, "select ??, count(*) from person, book where person.id = book.owner", [])
    """  #262 (line in Coconut source)
    _coconut_where_found_0 = rowType(tp)  #264 (line in Coconut source)

    @_coconut_tco  #266 (line in Coconut source)
    def _coconut_where_parse_0(row: Row) -> Either[str, T.Any]:  #266 (line in Coconut source)
        if len(row) == _coconut_where_found_0.columns:  #267 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_found_0.parser)(row)  #267 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #268 (line in Coconut source)
                f"rawSql: wrong number of columns, got {len(row)} but expected {_coconut_where_found_0.columns}")  #269 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_parse_0, None, lambda: {"Row": lambda: Row, "Either": lambda: Either, "str": lambda: str, "T": lambda: T})  #266 (line in Coconut source)


    return _coconut_tail_call_of(queryRows)(_coconut_where_parse_0, lambda conn: (_with_columns(conn, _coconut_where_found_0, sql), values))  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSql)  #251 (line in Coconut source)


def _with_columns(conn: SqlBackend, found: RowType, sql: str) -> str:  #274 (line in Coconut source)
    """sql with the columns of each entity for each ??."""  #275 (line in Coconut source)
    pieces = sql.split("??")  #276 (line in Coconut source)
    if len(pieces) - 1 != len(found.entities):  #277 (line in Coconut source)
        raise ValueError(  #278 (line in Coconut source)
            f"rawSql: the query has {len(pieces) - 1} of the placeholder ??, but its type has {len(found.entities)} entities")  #279 (line in Coconut source)
    columns = [  #281 (line in Coconut source)
        ", ".join(  #282 (line in Coconut source)
            (f"{conn.connEscape(entityDef(entity).entityDB)}.{conn.connEscape(field.fieldDB)}"  #283 (line in Coconut source)
            for field in keyAndEntityFields(entityDef(entity))))  #284 (line in Coconut source)
        for entity in found.entities]  #286 (line in Coconut source)
    return pieces[0] + "".join(  #288 (line in Coconut source)
        (names + piece for names, piece in zip(columns, pieces[1:])))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_columns)  #274 (line in Coconut source)


__all__ = [  #293 (line in Coconut source)
    "withBackend",  #294 (line in Coconut source)
    "queryRows",  #295 (line in Coconut source)
    "rawExecute",  #296 (line in Coconut source)
    "rawExecuteCount",  #297 (line in Coconut source)
    "rawQueryRes",  #298 (line in Coconut source)
    "rawQuery",  #299 (line in Coconut source)
    "conduitQuery",  #300 (line in Coconut source)
    "Single",  #301 (line in Coconut source)
    "RowType",  #302 (line in Coconut source)
    "rowType",  #303 (line in Coconut source)
    "rawSql"]  #304 (line in Coconut source)
