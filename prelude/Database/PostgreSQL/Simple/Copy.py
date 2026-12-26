#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe353586c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Copy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Copy: getting many rows into or out of the
database, much faster than with queries, as text whose format the COPY
command says.

    @do
    async def load(conn: Connection, lines: str[]) -> IO[int]:
        await copy_(conn, "COPY users FROM STDIN (FORMAT csv)")
        await mapM_(putCopyData$(conn), lines)
        return putCopyEnd(conn)

Nothing else can be done with the connection between a copy and its end. (If
something is, the copy fails.)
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


from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.Control.Exception import throwIO  #20 (line in Coconut source)
from prelude.Control.Monad import void  #21 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple import formatQuery  #23 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import QueryError  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import exec as _exec  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import fatalError  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import throwResultError  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import withConnection  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Query  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def copy(conn: Connection, sql: Query, params: T.Any) -> IO[Unit]:  #31 (line in Coconut source)
    """
    copy :: ToRow params => Connection -> Query -> params -> IO ()
    -- starts a COPY … FROM STDIN or a COPY … TO STDOUT
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(formatQuery(conn, sql, params), _coconut_partial(_exec, conn)), _coconut_partial(_started, "copy", sql))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #31 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def copy_(conn: Connection, sql: Query) -> IO[Unit]:  #39 (line in Coconut source)
    """
    copy_ :: Connection -> Query -> IO ()
    -- of a query without parameters
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_exec(conn, sql), _coconut_partial(_started, "copy_", sql))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy_)  #39 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _started(name: str, sql: Query, result: PQ.Result) -> IO[Unit]:  #47 (line in Coconut source)
    if result.failed:  #48 (line in Coconut source)
        return _coconut_tail_call_of(throwResultError)(result)  #48 (line in Coconut source)
    if (isinstance)(result.status, (PQ.CopyIn, PQ.CopyOut)):  #49 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #49 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(  #50 (line in Coconut source)
            QueryError(  #51 (line in Coconut source)
                f"{name}: not a COPY from or to this program ({type(result.status).__name__})",  #52 (line in Coconut source)
                sql))  #53 (line in Coconut source)


# Out of the database:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #47 (line in Coconut source)


class _coconut_union_CopyOutResult(_coconut.union_base):  #62 (line in Coconut source)
    """
    data CopyOutResult = CopyOutRow ByteString | CopyOutDone Int64
    -- a row, or how many there were
    """  #66 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CopyOutRow], _coconut.typing.Type[CopyOutDone]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CopyOutResult]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('CopyOutRow', 'CopyOutDone')  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CopyOutResult = _coconut.class_named(_coconut_py_str('CopyOutResult'))(_coconut_union_CopyOutResult)  #62 (line in Coconut source)
class CopyOutRow(_coconut_union_CopyOutResult, _coconut.NamedTuple("CopyOutRow", [("row", 'bytes')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('row',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        row: bytes  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row',))  #67 (line in Coconut source)
class CopyOutDone(_coconut_union_CopyOutResult, _coconut.NamedTuple("CopyOutDone", [("count", 'int')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('count',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        count: int  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #68 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    CopyOutResult = CopyOutRow | CopyOutDone  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_CopyOutResult.__union_variants__ = (CopyOutRow, CopyOutDone)  #62 (line in Coconut source)
    _coconut_union_CopyOutResult.__union__ = _coconut_union_CopyOutResult  #62 (line in Coconut source)
    CopyOutResult = _coconut_union_CopyOutResult  #62 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def getCopyData(conn: Connection) -> IO[CopyOutResult]:  #71 (line in Coconut source)
    """
    getCopyData :: Connection -> IO CopyOutResult
    -- the next row of a COPY … TO STDOUT; the last thing has to be a
    --  CopyOutDone before the connection can be used for something else
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(withConnection)(conn, _next_row)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCopyData)  #71 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _next_row(handle: PQ.Connection) -> IO[CopyOutResult]:  #80 (line in Coconut source)
    return _coconut_tail_call_of((bind))(PQ.getCopyData(handle), (lambda got: (  #81 (line in Coconut source)
        pure(CopyOutRow(got.row)) if (isinstance)(got, PQ.CopyOutRow) else  #82 (line in Coconut source)
        (fmap)(CopyOutDone, (bind)(PQ.getResult(handle), _row_count)))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_row)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _row_count(result: PQ.Result) -> IO[int]:  #87 (line in Coconut source)
    if result.failed:  #88 (line in Coconut source)
        return _coconut_tail_call_of(throwResultError)(result)  #88 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #88 (line in Coconut source)
        throwIO(fatalError("no copy in progress")), pure, PQ.cmdTuples(result))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row_count)  #87 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #94 (line in Coconut source)

@do  #93 (line in Coconut source)
async def foldCopyData(  #94 (line in Coconut source)
    conn: Connection,  #95 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, bytes], IO[_coconut_typevar_A_0]],  #96 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_A_0, int], IO[_coconut_typevar_B_0]],  #97 (line in Coconut source)
    acc:  #98 (line in Coconut source)
    _coconut_typevar_A_0) -> IO[_coconut_typevar_B_0]:  #99 (line in Coconut source)
    """
    foldCopyData :: Connection -> (a -> ByteString -> IO a) -> (a -> Int64 -> IO b) -> a -> IO b
    -- goes through all of the rows
    """  #103 (line in Coconut source)
    got = await getCopyData(conn)  #104 (line in Coconut source)
    _coconut_case_match_to_0 = got  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
        _coconut_match_set_name_row = _coconut_sentinel  #106 (line in Coconut source)
        row = _coconut_sentinel  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, CopyOutRow):  #106 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CopyOutRow and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CopyOutRow, 'CopyOutRow', 1)  #106 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #106 (line in Coconut source)
            _coconut_match_set_name_row = _coconut_match_temp_0[0]  #106 (line in Coconut source)
            _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0:  #106 (line in Coconut source)
        row = _coconut_match_set_name_row  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        return foldCopyData(conn, func, done, await func(acc, row))  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            _coconut_match_set_name_rows = _coconut_sentinel  #108 (line in Coconut source)
            rows = _coconut_sentinel  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CopyOutDone):  #108 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CopyOutDone and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CopyOutDone, 'CopyOutDone', 1)  #108 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0:  #108 (line in Coconut source)
            rows = _coconut_match_set_name_rows  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return done(acc, rows)  #109 (line in Coconut source)


    # Into the database:


    if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CopyOutRow) or _coconut.isinstance(_coconut_case_match_to_0, CopyOutDone):  #105 (line in Coconut source)
                _coconut.match_already_handled()  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #105 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #105 (line in Coconut source)
            try: assert not _coconut.isinstance(got, (CopyOutRow, CopyOutDone))  #105 (line in Coconut source)
            finally: pass  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldCopyData)  #93 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def putCopyData(conn: Connection, data_: _coconut.typing.Union[str, bytes]) -> IO[Unit]:  #115 (line in Coconut source)
    """
    putCopyData :: Connection -> ByteString -> IO ()
    -- some of the text that a COPY … FROM STDIN reads, which doesn't have to be
    --  a row; what's wrong with it is only known at the end
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(withConnection)(  #121 (line in Coconut source)
        conn, _coconut_complex_partial(PQ.putCopyData, {1: data_.encode() if (isinstance)(data_, str) else data_}, 2, ()))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCopyData)  #115 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def putCopyEnd(conn: Connection) -> IO[int]:  #126 (line in Coconut source)
    """
    putCopyEnd :: Connection -> IO Int64
    -- the end of it, which gives the number of rows
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withConnection(conn, PQ.putCopyEnd), _row_count)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCopyEnd)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def putCopyError(conn: Connection, reason: str) -> IO[Unit]:  #134 (line in Coconut source)
    """
    putCopyError :: Connection -> ByteString -> IO ()
    -- ends it without copying anything
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((void))(withConnection(conn, _coconut_complex_partial(PQ.putCopyEnd, {1: Just(reason.encode())}, 2, ())))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCopyError)  #134 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "copy",  #143 (line in Coconut source)
    "copy_",  #144 (line in Coconut source)
    "CopyOutResult",  #145 (line in Coconut source)
    "CopyOutRow",  #146 (line in Coconut source)
    "CopyOutDone",  #147 (line in Coconut source)
    "foldCopyData",  #148 (line in Coconut source)
    "getCopyData",  #149 (line in Coconut source)
    "putCopyData",  #150 (line in Coconut source)
    "putCopyEnd",  #151 (line in Coconut source)
    "putCopyError"]  #152 (line in Coconut source)
