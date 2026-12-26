#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a40107a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Cursor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Cursor: reading a query's rows a few at a time, in
a transaction. (Database.PostgreSQL.Simple.fold does this by itself.)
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


from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Exception import catch  #9 (line in Coconut source)
from prelude.Control.Exception import throwIO  #9 (line in Coconut source)
from prelude.Control.Monad import foldM  #10 (line in Coconut source)
from prelude.Control.Monad import unless  #10 (line in Coconut source)
from prelude.Control.Monad import void  #10 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import isFailedTransactionError  #11 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import RowParser  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromRow import fromRow  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SqlError  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import exec as _exec  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import execute_  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import newTempName  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal.PQResultUtils import finishQueryWith  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Query  #17 (line in Coconut source)
from prelude.typevars import TypeForm  #18 (line in Coconut source)


class Cursor(_coconut.NamedTuple("Cursor", [("name", 'Query'), ("connection", 'Connection')])):  #21 (line in Coconut source)
    """
    data Cursor
    """  #24 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('name', 'connection')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        name: Query  #21 (line in Coconut source)
        connection: Connection  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, connection,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'connection'))  #21 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def declareCursor(conn: Connection, sql: _coconut.typing.Union[Query, bytes]) -> IO[Cursor]:  #27 (line in Coconut source)
    """
    declareCursor :: Connection -> Query -> IO Cursor
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newTempName(conn), (lambda name:  #31 (line in Coconut source)
        ((fmap)(  #32 (line in Coconut source)
            const(Cursor(name, conn)),  #33 (line in Coconut source)
        execute_(conn, f"DECLARE {name} NO SCROLL CURSOR FOR ".encode() + _encoded(sql))))))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareCursor)  #27 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _encoded(sql: _coconut.typing.Union[Query, bytes]) -> bytes:  #38 (line in Coconut source)
    if (isinstance)(sql, bytes):  #39 (line in Coconut source)
        return sql  #39 (line in Coconut source)
    return _coconut_tail_call_of(sql.encode)()  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #38 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def closeCursor(cursor: Cursor) -> IO[Unit]:  #43 (line in Coconut source)
    """
    closeCursor :: Cursor -> IO ()
    -- (which a transaction that failed has already done)
    """  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def _coconut_lambda_0(err: SqlError):  #48 (line in Coconut source)
        return _coconut_tail_call_of(unless)(isFailedTransactionError(err), throwIO(err))  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"SqlError": lambda: SqlError})  #48 (line in Coconut source)



    return _coconut_tail_call_of(catch)(void(execute_(cursor.connection, f"CLOSE {cursor.name}")), _coconut_lambda_0)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeCursor)  #43 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def foldForwardWithParser(  #53 (line in Coconut source)
    cursor: Cursor,  #54 (line in Coconut source)
    parser: RowParser[_coconut_typevar_B_0],  #55 (line in Coconut source)
    chunkSize: int,  #56 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_B_0], IO[_coconut_typevar_A_0]],  #57 (line in Coconut source)
    acc:  #58 (line in Coconut source)
    _coconut_typevar_A_0) -> IO[Either[_coconut_typevar_A_0, _coconut_typevar_A_0]]:  #59 (line in Coconut source)
    """
    foldForwardWithParser :: Cursor -> RowParser r -> Int -> (a -> r -> IO a) -> a -> IO (Either a a)
    """  #62 (line in Coconut source)
    _coconut_where_sql_0 = f"FETCH FORWARD {chunkSize} FROM {cursor.name}"  #66 (line in Coconut source)


    return _coconut_tail_call_of((bind))((bind)(_exec(cursor.connection, _coconut_where_sql_0), _coconut_partial(finishQueryWith, parser, cursor.connection, _coconut_where_sql_0))  #63 (line in Coconut source)
        , (lambda rows: (fmap)(Right if rows else Left, foldM(func, acc, rows))))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldForwardWithParser)  #53 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def foldForward(  #69 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_B_1],  #70 (line in Coconut source)
    cursor: Cursor,  #71 (line in Coconut source)
    chunkSize: int,  #72 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_B_1], IO[_coconut_typevar_A_1]],  #73 (line in Coconut source)
    acc:  #74 (line in Coconut source)
    _coconut_typevar_A_1) -> IO[Either[_coconut_typevar_A_1, _coconut_typevar_A_1]]:  #75 (line in Coconut source)
    """
    foldForward :: FromRow r => Cursor -> Int -> (a -> r -> IO a) -> a -> IO (Either a a)
    -- the next rows, at most chunkSize of them: Left when there are no more,
    --  and otherwise Right
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(foldForwardWithParser)(cursor, fromRow(tp), chunkSize, func, acc)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldForward)  #69 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "Cursor", "declareCursor", "closeCursor", "foldForwardWithParser", "foldForward"]  #85 (line in Coconut source)
