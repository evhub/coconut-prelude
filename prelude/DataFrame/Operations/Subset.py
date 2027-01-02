#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ae29bf1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Subset.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Subset: some of a data frame's rows or columns.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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


import builtins as _builtins  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #8 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #9 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import empty  #9 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import unsafeGetColumn  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #10 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import interpret  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import rowsAtIndices  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #12 (line in Coconut source)
from prelude.DataFrame.Internal.Types import isNullable  #12 (line in Coconut source)
from prelude.DataFrame.Operations.Core import missingColumns  #13 (line in Coconut source)
from prelude.System.Random import randoms  #14 (line in Coconut source)
from prelude.System.Random import split  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def take(n: int, df: DataFrame) -> DataFrame:  #17 (line in Coconut source)
    """
    take, takeLast, drop, dropLast :: Int -> DataFrame -> DataFrame
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(range)((0, n), df)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #17 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def takeLast(n: int, df: DataFrame) -> DataFrame:  #24 (line in Coconut source)
    return _coconut_tail_call_of(range)((df.size - n, df.size), df)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeLast)  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def drop(n: int, df: DataFrame) -> DataFrame:  #27 (line in Coconut source)
    return _coconut_tail_call_of(range)((n, df.size), df)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def dropLast(n: int, df: DataFrame) -> DataFrame:  #30 (line in Coconut source)
    return _coconut_tail_call_of(range)((0, df.size - n), df)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropLast)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def range(rows: (_coconut.typing.Tuple[int, int]), df: DataFrame) -> DataFrame:  #33 (line in Coconut source)
    """
    range :: (Int, Int) -> DataFrame -> DataFrame
    -- the rows from one up to another
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(rowsAtIndices)(_builtins.range(_clip(rows[0], df), _clip(rows[1], df)), df)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range)  #33 (line in Coconut source)


def _clip(i: int, df: DataFrame) -> int:  #41 (line in Coconut source)
    return min(max(i, 0), df.size)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clip)  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def selectRows(rows: _coconut.typing.Sequence[int], df: DataFrame) -> DataFrame:  #44 (line in Coconut source)
    """
    selectRows :: [Int] -> DataFrame -> DataFrame
    -- the rows with these indices, in this order
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(rowsAtIndices)([i for i in rows if 0 <= i < df.size], df)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectRows)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def filterBy(predicate: _coconut.typing.Callable[[T.Any], bool], expr: Expr, df: DataFrame) -> DataFrame:  #52 (line in Coconut source)
    """
    filterBy :: Columnable a => (a -> Bool) -> Expr a -> DataFrame -> DataFrame
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(rowsAtIndices)(  #56 (line in Coconut source)
        [i for i, x in enumerate(interpret(df, expr).values) if predicate(x)], df)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterBy)  #52 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def filter(condition: Expr, df: DataFrame) -> DataFrame:  #61 (line in Coconut source)
    """
    filter :: Expr Bool -> DataFrame -> DataFrame
    -- the rows for which a condition holds, and isn't missing
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(filterBy)(lambda x: x in (True, Just(True)), condition, df)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def filterJust(name: str, df: DataFrame) -> DataFrame:  #69 (line in Coconut source)
    """
    filterJust :: Text -> DataFrame -> DataFrame
    -- the rows that have a value in this column, which then holds no more Maybes
    """  #73 (line in Coconut source)
    column = unsafeGetColumn(name, df, "filterJust")  #74 (line in Coconut source)
    if not isNullable(column.tp):  #75 (line in Coconut source)
        return df  #76 (line in Coconut source)
    found = rowsAtIndices([  #77 (line in Coconut source)
        i for i, x in enumerate(column.values) if (isinstance)(x, Just)]  #78 (line in Coconut source)
        , df)  #79 (line in Coconut source)
    return _coconut_tail_call_of(found._replace)(columns=frozendict([  #80 (line in Coconut source)
        (key, _unwrapped(c) if key == name else c) for key, c in found.columns.items()]))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterJust)  #69 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _unwrapped(column: Column) -> Column:  #85 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([x.x for x in column.values], baseType(column.tp))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwrapped)  #85 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def filterNothing(name: str, df: DataFrame) -> DataFrame:  #89 (line in Coconut source)
    """
    filterNothing :: Text -> DataFrame -> DataFrame
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(rowsAtIndices)([  #93 (line in Coconut source)
        i for i, x in enumerate(unsafeGetColumn(name, df, "filterNothing").values)  #94 (line in Coconut source)
        if (isinstance)(x, Nothing)]  #95 (line in Coconut source)
        , df)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterNothing)  #89 (line in Coconut source)


def filterAllJust(df: DataFrame) -> DataFrame:  #99 (line in Coconut source)
    """
    filterAllJust, filterAllNothing :: DataFrame -> DataFrame
    -- the rows that have a value, or none, in every column
    """  #103 (line in Coconut source)
    return reduce(lambda d, name: filterJust(name, d), df.columns, df)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAllJust)  #99 (line in Coconut source)


def filterAllNothing(df: DataFrame) -> DataFrame:  #107 (line in Coconut source)
    return reduce(lambda d, name: filterNothing(name, d), df.columns, df)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAllNothing)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def cube(size: (_coconut.typing.Tuple[int, int]), df: DataFrame) -> DataFrame:  #111 (line in Coconut source)
    """
    cube :: (Int, Int) -> DataFrame -> DataFrame
    -- the first rows, and the first columns
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(select)(list(df.columns)[:size[1]], take(size[0], df))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cube)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def select(names: _coconut.typing.Sequence[str], df: DataFrame) -> DataFrame:  #119 (line in Coconut source)
    """
    select, exclude :: [Text] -> DataFrame -> DataFrame
    """  #122 (line in Coconut source)
    missingColumns(names, "select", df)  #123 (line in Coconut source)
    return _coconut_tail_call_of(DataFrame)(  #124 (line in Coconut source)
        frozendict([(name, df.columns[name]) for name in names]),  #125 (line in Coconut source)
        df.size if names else 0)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #119 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def exclude(names: _coconut.typing.Sequence[str], df: DataFrame) -> DataFrame:  #130 (line in Coconut source)
    return _coconut_tail_call_of(select)([name for name in df.columns if name not in names], df)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exclude)  #130 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    SelectionCriteria = _coconut.TypeAliasType("SelectionCriteria", '(_coconut.typing.Callable[[str, Column, DataFrame], bool])')  # type: _coconut.typing.TypeAlias  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    SelectionCriteria = _coconut_type_alias('SelectionCriteria', '(_coconut.typing.Callable[[str, Column, DataFrame], bool])', _coconut.globals())  #134 (line in Coconut source)



def byName(name: str) -> SelectionCriteria:  #137 (line in Coconut source)
    """
    byName :: Text -> SelectionCriteria
    """  #140 (line in Coconut source)
    return lambda found, _c, _df: found == name  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byName)  #137 (line in Coconut source)


def byProperty(f: _coconut.typing.Callable[[Column], bool]) -> SelectionCriteria:  #144 (line in Coconut source)
    """
    byProperty :: (Column -> Bool) -> SelectionCriteria
    """  #147 (line in Coconut source)
    return lambda _name, column, _df: f(column)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byProperty)  #144 (line in Coconut source)


def byNameProperty(f: _coconut.typing.Callable[[str], bool]) -> SelectionCriteria:  #151 (line in Coconut source)
    """
    byNameProperty :: (Text -> Bool) -> SelectionCriteria
    """  #154 (line in Coconut source)
    return lambda name, _c, _df: f(name)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byNameProperty)  #151 (line in Coconut source)


def byNameRange(names: (_coconut.typing.Tuple[str, str])) -> SelectionCriteria:  #158 (line in Coconut source)
    """
    byNameRange :: (Text, Text) -> SelectionCriteria
    -- the columns from one to another
    """  #162 (line in Coconut source)
    return lambda name, _c, df: name in _between(names, list(df.columns))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byNameRange)  #158 (line in Coconut source)


def _between(names: (_coconut.typing.Tuple[str, str]), columns: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #166 (line in Coconut source)
    """The columns from the first name to the last, or to the end if there isn't one."""  #167 (line in Coconut source)
    return columns[_place(names[0], columns):_place(names[1], columns) + 1]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #166 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _place(name: str, columns: _coconut.typing.Sequence[str]) -> int:  #171 (line in Coconut source)
    if name in columns:  #172 (line in Coconut source)
        return _coconut_tail_call_of(columns.index)(name)  #172 (line in Coconut source)
    return len(columns)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #171 (line in Coconut source)


def byIndexRange(indices: (_coconut.typing.Tuple[int, int])) -> SelectionCriteria:  #175 (line in Coconut source)
    """
    byIndexRange :: (Int, Int) -> SelectionCriteria
    """  #178 (line in Coconut source)
    return lambda name, _c, df: indices[0] <= list(df.columns).index(name) <= indices[1]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byIndexRange)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def selectBy(criteria: _coconut.typing.Sequence[SelectionCriteria], df: DataFrame) -> DataFrame:  #182 (line in Coconut source)
    """
    selectBy :: [SelectionCriteria] -> DataFrame -> DataFrame
    -- the columns that meet any of these
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(select)([  #187 (line in Coconut source)
            name for name, c in df.columns.items()  #189 (line in Coconut source)
            if any((meets(name, c, df) for meets in criteria))],  #190 (line in Coconut source)
        df)  #192 (line in Coconut source)


# By chance:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectBy)  #182 (line in Coconut source)


def _chances(gen: T.Any, n: int) -> T.List[float]:  #199 (line in Coconut source)
    """That many random numbers from 0 to 1."""  #200 (line in Coconut source)
    return list(_coconut_iter_getitem(randoms(float, gen), _coconut.slice(None, n)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chances)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def sample(gen: T.Any, p: float, df: DataFrame) -> DataFrame:  #204 (line in Coconut source)
    """
    sample :: RandomGen g => g -> Double -> DataFrame -> DataFrame
    -- each row, with this probability
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(rowsAtIndices)([i for i, x in enumerate(_chances(gen, df.size)) if x >= 1 - p], df)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #204 (line in Coconut source)


def randomSplit(gen: T.Any, p: float, df: DataFrame) -> (_coconut.typing.Tuple[DataFrame, DataFrame]):  #212 (line in Coconut source)
    """
    randomSplit
        :: RandomGen g => g -> Double -> DataFrame -> (DataFrame, DataFrame)
    -- each row goes to the first with this probability, and the others to the second
    """  #217 (line in Coconut source)
    chances = _chances(gen, df.size)  #218 (line in Coconut source)
    return (  #219 (line in Coconut source)
        rowsAtIndices([i for i, x in enumerate(chances) if x <= p], df),  #220 (line in Coconut source)
        rowsAtIndices([i for i, x in enumerate(chances) if x > p], df))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomSplit)  #212 (line in Coconut source)


def kFolds(gen: T.Any, folds: int, df: DataFrame) -> T.List[DataFrame]:  #225 (line in Coconut source)
    """
    kFolds :: RandomGen g => g -> Int -> DataFrame -> [DataFrame]
    -- rows in one of as many parts as that
    """  #229 (line in Coconut source)
    places = [min(int(x * folds), folds - 1) for x in _chances(gen, df.size)]  #230 (line in Coconut source)
    return [  #231 (line in Coconut source)
        rowsAtIndices([i for i, place in enumerate(places) if place == k], df)  #232 (line in Coconut source)
        for k in reversed(_builtins.range(folds))]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kFolds)  #225 (line in Coconut source)


def _strata(expr: Expr, df: DataFrame) -> T.List[DataFrame]:  #237 (line in Coconut source)
    """The rows with each value, in the order of how those are shown."""  #238 (line in Coconut source)
    values = interpret(df, expr).values  #239 (line in Coconut source)
    groups = collectby(lambda i: str(values[i]), _builtins.range(df.size))  #240 (line in Coconut source)
    return [rowsAtIndices(groups[key], df) for key in sorted(groups)]  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strata)  #237 (line in Coconut source)


def stratifiedSample(gen: T.Any, p: float, expr: Expr, df: DataFrame) -> DataFrame:  #244 (line in Coconut source)
    """
    stratifiedSample
        :: (SplittableGen g, Columnable a)
        => g -> Double -> Expr a -> DataFrame -> DataFrame
    -- a sample of the rows with each value of the expression
    """  #250 (line in Coconut source)
    return reduce(  #251 (line in Coconut source)
        (_coconut_op_U3c_U3e),  #252 (line in Coconut source)
        [sample(g, p, stratum) for g, stratum in _generators(gen, _strata(expr, df))],  #253 (line in Coconut source)
        empty)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stratifiedSample)  #244 (line in Coconut source)


def _generators(gen: T.Any, strata: _coconut.typing.Sequence[DataFrame]) -> T.List[(_coconut.typing.Tuple[T.Any, DataFrame])]:  #258 (line in Coconut source)
    """Each with a generator of its own."""  #259 (line in Coconut source)
    return [  #260 (line in Coconut source)
        (state[0], stratum) for state, stratum in zip(  #261 (line in Coconut source)
            scan(lambda state, _s: split(state[1]), strata[1:], split(gen)), strata)]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generators)  #258 (line in Coconut source)


def stratifiedSplit(  #267 (line in Coconut source)
    gen: T.Any,  #268 (line in Coconut source)
    p: float,  #269 (line in Coconut source)
    expr: Expr,  #270 (line in Coconut source)
    df: DataFrame) -> (  #271 (line in Coconut source)
    _coconut.typing.Tuple[DataFrame, DataFrame]):  #272 (line in Coconut source)
    """
    stratifiedSplit
        :: (SplittableGen g, Columnable a)
        => g -> Double -> Expr a -> DataFrame -> (DataFrame, DataFrame)
    """  #277 (line in Coconut source)
    parts = [  #278 (line in Coconut source)
        randomSplit(g, p, stratum) for g, stratum in _generators(gen, _strata(expr, df))]  #279 (line in Coconut source)
    return (  #281 (line in Coconut source)
        reduce((_coconut_op_U3c_U3e), map(_coconut.operator.itemgetter((0)), parts), empty),  #282 (line in Coconut source)
        reduce((_coconut_op_U3c_U3e), map(_coconut.operator.itemgetter((1)), parts), empty))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stratifiedSplit)  #267 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "byIndexRange",  #288 (line in Coconut source)
    "byName",  #289 (line in Coconut source)
    "byNameProperty",  #290 (line in Coconut source)
    "byNameRange",  #291 (line in Coconut source)
    "byProperty",  #292 (line in Coconut source)
    "cube",  #293 (line in Coconut source)
    "drop",  #294 (line in Coconut source)
    "dropLast",  #295 (line in Coconut source)
    "exclude",  #296 (line in Coconut source)
    "filter",  #297 (line in Coconut source)
    "filterAllJust",  #298 (line in Coconut source)
    "filterAllNothing",  #299 (line in Coconut source)
    "filterBy",  #300 (line in Coconut source)
    "filterJust",  #301 (line in Coconut source)
    "filterNothing",  #302 (line in Coconut source)
    "kFolds",  #303 (line in Coconut source)
    "randomSplit",  #304 (line in Coconut source)
    "range",  #305 (line in Coconut source)
    "sample",  #306 (line in Coconut source)
    "select",  #307 (line in Coconut source)
    "selectBy",  #308 (line in Coconut source)
    "SelectionCriteria",  #309 (line in Coconut source)
    "selectRows",  #310 (line in Coconut source)
    "stratifiedSample",  #311 (line in Coconut source)
    "stratifiedSplit",  #312 (line in Coconut source)
    "take",  #313 (line in Coconut source)
    "takeLast"]  #314 (line in Coconut source)
