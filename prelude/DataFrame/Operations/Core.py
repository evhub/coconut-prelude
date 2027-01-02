#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86b5382c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Core: making data frames, and looking at their columns.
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


if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from prelude.base.types import Either  #5 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.DataFrame.Errors import ColumnsNotFoundException  #6 (line in Coconut source)
from prelude.DataFrame.Errors import DataFrameException  #6 (line in Coconut source)
from prelude.DataFrame.Errors import EmptyDataSetException  #6 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import asColumnOf  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import columnLength  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import columnTypeString  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import hashable  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import numElements  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import toColumn  #11 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #21 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import fromColumns  #21 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import insertColumn  #21 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import unsafeGetColumn  #21 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #27 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import interpret  #28 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import isNullish  #29 (line in Coconut source)


def dimensions(df: DataFrame) -> (_coconut.typing.Tuple[int, int]):  #32 (line in Coconut source)
    """
    dimensions :: DataFrame -> (Int, Int)
    -- how many rows and columns there are
    """  #36 (line in Coconut source)
    return (df.size, len(df.columns))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensions)  #32 (line in Coconut source)


def nRows(df: DataFrame) -> int:  #40 (line in Coconut source)
    """
    nRows, nColumns :: DataFrame -> Int
    """  #43 (line in Coconut source)
    return df.size  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nRows)  #40 (line in Coconut source)


def nColumns(df: DataFrame) -> int:  #47 (line in Coconut source)
    return len(df.columns)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nColumns)  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def insert(name: str, xs: _coconut.typing.Iterable[T.Any], df: DataFrame) -> DataFrame:  #50 (line in Coconut source)
    """
    insert :: (Columnable a, Foldable t) => Text -> t a -> DataFrame -> DataFrame
    -- with another column, or another in place of the one with this name. Shorter
    --  columns than the longest get missing values at their ends
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(name, toColumn(xs), df)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #50 (line in Coconut source)


insertVector = insert  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def insertWithDefault(  #62 (line in Coconut source)
    default: T.Any,  #63 (line in Coconut source)
    name: str,  #64 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #65 (line in Coconut source)
    df: DataFrame  #66 (line in Coconut source)
    ) -> DataFrame:  #67 (line in Coconut source)
    """
    insertWithDefault
        :: (Columnable a, Foldable t) => a -> Text -> t a -> DataFrame -> DataFrame
    -- with the default for the rows that the values don't reach
    """  #72 (line in Coconut source)
    _coconut_where_values_0 = list(xs)  #74 (line in Coconut source)


    return _coconut_tail_call_of(insert)(name, _coconut_where_values_0 + [default,] * (df.size - len(_coconut_where_values_0)), df)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithDefault)  #62 (line in Coconut source)


insertVectorWithDefault = insertWithDefault  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def cloneColumn(original: str, new: str, df: DataFrame) -> DataFrame:  #80 (line in Coconut source)
    """
    cloneColumn :: Text -> Text -> DataFrame -> DataFrame
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(new, unsafeGetColumn(original, df, "cloneColumn"), df)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cloneColumn)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def rename(original: str, new: str, df: DataFrame) -> DataFrame:  #87 (line in Coconut source)
    """
    rename :: Text -> Text -> DataFrame -> DataFrame
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(renameMany)([(original, new),], df)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rename)  #87 (line in Coconut source)


def renameMany(names: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], df: DataFrame) -> DataFrame:  #94 (line in Coconut source)
    """
    renameMany :: [(Text, Text)] -> DataFrame -> DataFrame
    """  #97 (line in Coconut source)
    return reduce(_renamed, names, df)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameMany)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _renamed(df: DataFrame, names: (_coconut.typing.Tuple[str, str])) -> DataFrame:  #101 (line in Coconut source)
    original, new = names  #102 (line in Coconut source)
    column = unsafeGetColumn(original, df, "rename")  #103 (line in Coconut source)
    return _coconut_tail_call_of(df._replace)(columns=frozendict([  #104 (line in Coconut source)
        (new if name == original else name, column if name == original else c)  #105 (line in Coconut source)
        for name, c in df.columns.items() if name == original or name != new]))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renamed)  #101 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def renameSafe(  #110 (line in Coconut source)
    original: str,  #111 (line in Coconut source)
    new: str,  #112 (line in Coconut source)
    df: DataFrame  #113 (line in Coconut source)
    ) -> Either[DataFrameException, DataFrame]:  #114 (line in Coconut source)
    """
    renameSafe
        :: Text -> Text -> DataFrame -> Either DataFrameException DataFrame
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(attempted)(lambda: rename(original, new, df))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameSafe)  #110 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def attempted(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[DataFrameException, _coconut_typevar_A_0]:  #122 (line in Coconut source)
    """What a function gives, or the DataFrameException that it raises."""  #123 (line in Coconut source)
    try:  #124 (line in Coconut source)
        return Right(thunk())  #125 (line in Coconut source)
    except DataFrameException as err:  #126 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempted)  #122 (line in Coconut source)


def nulls(column: Column) -> int:  #130 (line in Coconut source)
    """
    nulls :: Column -> Int
    -- how many elements are missing, also those whose text says so
    """  #134 (line in Coconut source)
    return (  #135 (line in Coconut source)
        columnLength(column) - numElements(column)  #136 (line in Coconut source)
        or sum((1 for x in column.values if (_coconut.isinstance)(x, str) and isNullish(x))))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nulls)  #130 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def describeColumns(df: DataFrame) -> DataFrame:  #141 (line in Coconut source)
    """
    describeColumns :: DataFrame -> DataFrame
    -- each column's type, and how much of it is missing
    """  #145 (line in Coconut source)
    infos = sorted(  #146 (line in Coconut source)
        reversed([  #147 (line in Coconut source)
            (name, columnLength(c) - nulls(c), nulls(c), columnTypeString(c))  #148 (line in Coconut source)
            for name, c in df.columns.items()]),  #149 (line in Coconut source)
        key=_coconut.operator.itemgetter((1)))  #151 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([  #153 (line in Coconut source)
        ("Column Name", fromList([name for name, _, _, _ in infos], str)),  #154 (line in Coconut source)
        ("# Non-null Values", fromList([n for _, n, _, _ in infos], int)),  #155 (line in Coconut source)
        ("# Null Values", fromList([n for _, _, n, _ in infos], int)),  #156 (line in Coconut source)
        ("Type", fromList([tp for _, _, _, tp in infos], str))])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describeColumns)  #141 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def fromNamedColumns(  #161 (line in Coconut source)
    columns: _coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Iterable[(_coconut.typing.Tuple[str, T.Any])]]  #162 (line in Coconut source)
    ) -> DataFrame:  #163 (line in Coconut source)
    """
    fromNamedColumns :: [(Text, Column)] -> DataFrame
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)(columns)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNamedColumns)  #161 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def fromUnnamedColumns(columns: _coconut.typing.Iterable[T.Any]) -> DataFrame:  #170 (line in Coconut source)
    """
    fromUnnamedColumns :: [Column] -> DataFrame
    -- which are named 0, 1, and so on
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([(str(i), c) for i, c in enumerate(columns)])  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromUnnamedColumns)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def fromRows(names: _coconut.typing.Sequence[str], rows: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> DataFrame:  #178 (line in Coconut source)
    """
    fromRows :: [Text] -> [[Any]] -> DataFrame
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([(name, [row[i] for row in rows]) for i, name in enumerate(names)])  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #178 (line in Coconut source)


def valueCounts(expr: Expr, df: DataFrame) -> T.List[(_coconut.typing.Tuple[T.Any, int])]:  #185 (line in Coconut source)
    """
    valueCounts :: (Ord a, Columnable a) => Expr a -> DataFrame -> [(a, Int)]
    -- how often each value is there, in the values' order
    """  #189 (line in Coconut source)
    values = interpret(df, expr).values  #190 (line in Coconut source)
    counts = collectby(hashable, values, lambda _x: 1, reduce_func=(_coconut.operator.add))  #191 (line in Coconut source)
    firsts = {hashable(x): x for x in reversed(values)}  #192 (line in Coconut source)
    return sorted([(firsts[key], n) for key, n in counts.items()], key=_coconut.operator.itemgetter((0)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueCounts)  #185 (line in Coconut source)


def valueProportions(expr: Expr, df: DataFrame) -> T.List[(_coconut.typing.Tuple[T.Any, float])]:  #196 (line in Coconut source)
    """
    valueProportions
        :: (Ord a, Columnable a) => Expr a -> DataFrame -> [(a, Double)]
    """  #200 (line in Coconut source)
    return [(x, n / df.size) for x, n in valueCounts(expr, df)]  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueProportions)  #196 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #204 (line in Coconut source)

def fold(f: _coconut.typing.Callable[[_coconut_typevar_A_1, DataFrame], DataFrame], xs: _coconut.typing.Iterable[_coconut_typevar_A_1], df: DataFrame) -> DataFrame:  #204 (line in Coconut source)
    """
    fold :: (a -> DataFrame -> DataFrame) -> [a] -> DataFrame -> DataFrame
    """  #207 (line in Coconut source)
    return reduce(lambda d, x: f(x, d), xs, df)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #204 (line in Coconut source)


def columnAsVector(expr: Expr, df: DataFrame) -> T.Tuple[T.Any, ...]:  #211 (line in Coconut source)
    """
    columnAsVector
        :: Columnable a => Expr a -> DataFrame -> Either DataFrameException (Vector a)
    -- an expression's values. What goes wrong is raised
    """  #216 (line in Coconut source)
    return interpret(df, expr).values  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnAsVector)  #211 (line in Coconut source)


columnAsUnboxedVector = columnAsVector  #220 (line in Coconut source)


def columnAsList(expr: Expr, df: DataFrame) -> T.List[T.Any]:  #223 (line in Coconut source)
    """
    columnAsList :: Columnable a => Expr a -> DataFrame -> [a]
    """  #226 (line in Coconut source)
    return list(columnAsVector(expr, df))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnAsList)  #223 (line in Coconut source)


def columnAsIntVector(expr: Expr, df: DataFrame) -> T.Tuple[int, ...]:  #230 (line in Coconut source)
    """
    columnAsIntVector, columnAsDoubleVector
        :: (Columnable a, Num a)
        => Expr a -> DataFrame -> Either DataFrameException (Vector b)
    """  #235 (line in Coconut source)
    return tuple(_coconut.map(round, _numbers(interpret(df, expr), "columnAsIntVector")))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnAsIntVector)  #230 (line in Coconut source)


def columnAsDoubleVector(expr: Expr, df: DataFrame) -> T.Tuple[float, ...]:  #239 (line in Coconut source)
    return tuple(_coconut.map(float, _numbers(interpret(df, expr), "columnAsDoubleVector")))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnAsDoubleVector)  #239 (line in Coconut source)


def _numbers(column: Column, function: str, name: _coconut.typing.Optional[str]=None) -> T.Tuple[T.Any, ...]:  #243 (line in Coconut source)
    return (column  #244 (line in Coconut source)
        if column.tp in (int, float)  #245 (line in Coconut source)
        else asColumnOf(float, column, _given(name), Just(function))  #246 (line in Coconut source)
        ).values  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _given(x: T.Any) -> T.Any:  #250 (line in Coconut source)
    if x is None:  #250 (line in Coconut source)
        return nothing  #250 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #250 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def toDoubleMatrix(df: DataFrame) -> T.List[T.List[float]]:  #253 (line in Coconut source)
    """
    toDoubleMatrix, toIntMatrix
        :: DataFrame -> Either DataFrameException (Vector (Vector a))
    -- the rows, if every column has numbers
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)(float, df)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDoubleMatrix)  #253 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def toIntMatrix(df: DataFrame) -> T.List[T.List[int]]:  #262 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)(round, df)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIntMatrix)  #262 (line in Coconut source)


def _matrix(f: _coconut.typing.Callable[[T.Any], T.Any], df: DataFrame) -> T.List[T.List[T.Any]]:  #265 (line in Coconut source)
    if not df.columns:  #266 (line in Coconut source)
        raise EmptyDataSetException("toMatrix")  #267 (line in Coconut source)
    columns = [_numbers(c, "toMatrix", name) for name, c in df.columns.items()]  #268 (line in Coconut source)
    return [list(map(f, row)) for row in zip(*columns)]  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #265 (line in Coconut source)


def missingColumns(names: _coconut.typing.Sequence[str], function: str, df: DataFrame) -> None:  #272 (line in Coconut source)
    """A ColumnsNotFoundException, if the data frame hasn't got some of these."""  #273 (line in Coconut source)
    missing = [name for name in names if name not in df.columns]  #274 (line in Coconut source)
    if missing:  #275 (line in Coconut source)
        raise ColumnsNotFoundException(missing, function, list(df.columns))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingColumns)  #272 (line in Coconut source)


__all__ = [  #279 (line in Coconut source)
    "cloneColumn",  #280 (line in Coconut source)
    "columnAsDoubleVector",  #281 (line in Coconut source)
    "columnAsIntVector",  #282 (line in Coconut source)
    "columnAsList",  #283 (line in Coconut source)
    "columnAsUnboxedVector",  #284 (line in Coconut source)
    "columnAsVector",  #285 (line in Coconut source)
    "describeColumns",  #286 (line in Coconut source)
    "dimensions",  #287 (line in Coconut source)
    "fold",  #288 (line in Coconut source)
    "fromNamedColumns",  #289 (line in Coconut source)
    "fromRows",  #290 (line in Coconut source)
    "fromUnnamedColumns",  #291 (line in Coconut source)
    "insert",  #292 (line in Coconut source)
    "insertVector",  #293 (line in Coconut source)
    "insertVectorWithDefault",  #294 (line in Coconut source)
    "insertWithDefault",  #295 (line in Coconut source)
    "nColumns",  #296 (line in Coconut source)
    "nRows",  #297 (line in Coconut source)
    "nulls",  #298 (line in Coconut source)
    "rename",  #299 (line in Coconut source)
    "renameMany",  #300 (line in Coconut source)
    "renameSafe",  #301 (line in Coconut source)
    "toDoubleMatrix",  #302 (line in Coconut source)
    "toIntMatrix",  #303 (line in Coconut source)
    "valueCounts",  #304 (line in Coconut source)
    "valueProportions"]  #305 (line in Coconut source)
