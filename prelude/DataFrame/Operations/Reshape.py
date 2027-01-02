#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b7d571f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Reshape.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Reshape: lists and maps taken apart into rows and columns.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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


if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import Nothing  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #6 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #6 (line in Coconut source)
from prelude.DataFrame import Functions as _F  #7 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import ensureNullable  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #8 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #13 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import fromColumns  #13 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import insertColumn  #13 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import unsafeGetColumn  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #19 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import columnOf  #19 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import rowsAtIndices  #20 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #21 (line in Coconut source)
from prelude.DataFrame.Internal.Types import elementType  #21 (line in Coconut source)
from prelude.DataFrame.Internal.Types import nullable  #21 (line in Coconut source)
from prelude.DataFrame.Operations.Subset import exclude  #22 (line in Coconut source)
from prelude.DataFrame.Operations.Transformations import derive  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def explode(expr: Expr, df: DataFrame) -> DataFrame:  #26 (line in Coconut source)
    """
    explode :: Columnable a => Expr [a] -> DataFrame -> DataFrame
    -- a row for each element of a column's lists, or one without any if it's empty
    """  #30 (line in Coconut source)
    name = columnOf(expr)  #31 (line in Coconut source)
    column = unsafeGetColumn(name, df, "explode")  #32 (line in Coconut source)
    lists = [  #33 (line in Coconut source)
        fromMaybe([], xs) if (isinstance)(xs, (Just, Nothing)) else xs  #34 (line in Coconut source)
        for xs in column.values]  #35 (line in Coconut source)
    rows = rowsAtIndices(  #37 (line in Coconut source)
        [i for i, xs in enumerate(lists) for _x in range(max(1, len(xs)))], df)  #38 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(  #40 (line in Coconut source)
        name,  #41 (line in Coconut source)
        fromList(  #42 (line in Coconut source)
            [y for xs in lists for y in ([Just(x) for x in xs] or [nothing,])],  #43 (line in Coconut source)
            nullable(elementType(baseType(column.tp)))),  #44 (line in Coconut source)
        rows)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explode)  #26 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def flatten(expr: Expr, df: DataFrame) -> DataFrame:  #50 (line in Coconut source)
    """
    flatten :: Columnable a => Expr [[a]] -> DataFrame -> DataFrame
    -- a column of lists of lists becomes one of lists
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(derive)(columnOf(expr), _F.flatten(expr), df)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def unnest(expr: Expr, df: DataFrame) -> DataFrame:  #58 (line in Coconut source)
    """
    unnest :: UnnestOp a => Expr a -> DataFrame -> DataFrame
    -- a column for each key of a column's maps, or each column of its data frames,
    --  whose names have the column's own before them if there are such columns
    --  already. Lists are exploded
    """  #64 (line in Coconut source)
    name = columnOf(expr)  #65 (line in Coconut source)
    column = unsafeGetColumn(name, df, "unnest")  #66 (line in Coconut source)
    cells = [x if (isinstance)(x, (Just, Nothing)) else Just(x) for x in column.values]  #67 (line in Coconut source)
    found = [x.x for x in cells if (isinstance)(x, Just)]  #68 (line in Coconut source)
    if all(((isinstance)(x, DataFrame) for x in found)):  #69 (line in Coconut source)
        return _coconut_tail_call_of(_unnest_frames)(name, cells, df)  #70 (line in Coconut source)
    if all(((isinstance)(x, T.Mapping) for x in found)):  #71 (line in Coconut source)
        return _coconut_tail_call_of(_unnest_maps)(name, cells, df)  #72 (line in Coconut source)
    return _coconut_tail_call_of(explode)(expr, df)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unnest)  #58 (line in Coconut source)


def _inserted(  #76 (line in Coconut source)
    name: str,  #77 (line in Coconut source)
    columns: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Column])],  #78 (line in Coconut source)
    df: DataFrame,  #79 (line in Coconut source)
    base: DataFrame  #80 (line in Coconut source)
    ) -> DataFrame:  #81 (line in Coconut source)
    """With a column's parts, which its name tells from those that are there."""  #82 (line in Coconut source)
    present = set(exclude([name,], df).columns)  #83 (line in Coconut source)
    return reduce(  #84 (line in Coconut source)
        lambda found, named: insertColumn(  #85 (line in Coconut source)
            f"{name}.{named[0]}" if named[0] in present else named[0], named[1], found),  #86 (line in Coconut source)
        columns,  #88 (line in Coconut source)
        base)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted)  #76 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _unnest_maps(name: str, cells: _coconut.typing.Sequence[T.Any], df: DataFrame) -> DataFrame:  #93 (line in Coconut source)
    keys = sorted({key for x in cells if (isinstance)(x, Just) for key in x.x})  #94 (line in Coconut source)
    return _coconut_tail_call_of(_inserted)(  #95 (line in Coconut source)
        name, [  #96 (line in Coconut source)
            (key, ensureNullable(columnFromMaybes([_entry(key, x) for x in cells])))  #98 (line in Coconut source)
            for key in keys],  #99 (line in Coconut source)
        df,  #101 (line in Coconut source)
        exclude([name,], df))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unnest_maps)  #93 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _entry(key: T.Any, cell: Maybe[T.Any]) -> Maybe[T.Any]:  #106 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_item_0 = cell  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #108 (line in Coconut source)
            _coconut_case_key_0 = key  #108 (line in Coconut source)
            mapping = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #108 (line in Coconut source)
            if _coconut_case_key_0 in mapping:  #108 (line in Coconut source)
                value = mapping[_coconut_case_key_0]  #109 (line in Coconut source)
                return value if (isinstance)(value, (Just, Nothing)) else Just(value)  #110 (line in Coconut source)
        return nothing  #111 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('2 key, cell', {"key": 'T.Any', "cell": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #106 (line in Coconut source)
    def _entry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #108 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_mapping = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                key = _coconut_match_set_name_key  #108 (line in Coconut source)
                mapping = _coconut_match_set_name_mapping  #108 (line in Coconut source)
                if key in mapping:  #108 (line in Coconut source)

                    value = mapping[key]  #109 (line in Coconut source)
                    if (isinstance)(value, (Just, Nothing)):  #110 (line in Coconut source)
                        return value  #110 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(value)  #110 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return nothing  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _entry', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #106 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _unnest_frames(name: str, cells: _coconut.typing.Sequence[T.Any], df: DataFrame) -> DataFrame:  #114 (line in Coconut source)
    frames = [x.x if (isinstance)(x, Just) else None for x in cells]  #115 (line in Coconut source)
    heights = [max(1, frame.size if frame is not None else 0) for frame in frames]  #116 (line in Coconut source)
    names = dict.fromkeys(  #117 (line in Coconut source)
        (key for frame in frames if frame is not None for key in frame.columns))  #118 (line in Coconut source)
    rows = rowsAtIndices(  #120 (line in Coconut source)
        [i for i, n in enumerate(heights) for _j in range(n)], exclude([name,], df))  #121 (line in Coconut source)
    return _coconut_tail_call_of(_inserted)(  #123 (line in Coconut source)
        name, [  #124 (line in Coconut source)
            (key, columnFromMaybes([  #126 (line in Coconut source)
                cell  #127 (line in Coconut source)
                for frame, n in zip(frames, heights)  #128 (line in Coconut source)
                for cell in _cells(key, n, frame)]))  #129 (line in Coconut source)
            for key in names],  #131 (line in Coconut source)
        df,  #133 (line in Coconut source)
        rows)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unnest_frames)  #114 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _cells(name: str, n: int, df: _coconut.typing.Optional[DataFrame]) -> _coconut.typing.Sequence[Maybe[T.Any]]:  #138 (line in Coconut source)
    if df is not None and df.size and name in df.columns:  #140 (line in Coconut source)
        return _coconut_tail_call_of(columnCells)(df.columns[name])  #139 (line in Coconut source)
    return [nothing,] * n  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def transpose(df: DataFrame) -> DataFrame:  #145 (line in Coconut source)
    """
    transpose :: DataFrame -> DataFrame
    -- rows as columns, with the columns' names in a column called "column", whose
    --  values are the names of the columns if the data frame has one already
    """  #150 (line in Coconut source)
    if not df.columns:  #151 (line in Coconut source)
        return df  #152 (line in Coconut source)
    names = list(df.columns)  #153 (line in Coconut source)
    first = df.columns.get("column")  #154 (line in Coconut source)
    labels = (  #155 (line in Coconut source)
        first.values  #156 (line in Coconut source)
        if first is not None and names[0] == "column" and first.tp is str  #157 (line in Coconut source)
        and len(set(first.values)) == df.size  #158 (line in Coconut source)
        else None)  #159 (line in Coconut source)
    others = names if labels is None else names[1:]  #161 (line in Coconut source)
    cells = [columnCells(df.columns[name]) for name in others]  #162 (line in Coconut source)
    columns = [  #163 (line in Coconut source)
        (label, columnFromMaybes([column[i] for column in cells]))  #164 (line in Coconut source)
        for i, label in enumerate(map(str, (range(df.size) if labels is None else labels)))]  #165 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)(  #167 (line in Coconut source)
        columns if labels is not None and others == list(_coconut.map(str, range(len(others))))  #168 (line in Coconut source)
        else [("column", fromList(others, str)), *columns])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #145 (line in Coconut source)


def columnCells(column: Column) -> T.List[Maybe[T.Any]]:  #173 (line in Coconut source)
    """
    columnCells :: Column -> Vector Any
    """  #176 (line in Coconut source)
    return [x if (isinstance)(x, (Just, Nothing)) else Just(x) for x in column.values]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnCells)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def columnFromMaybes(cells: _coconut.typing.Sequence[Maybe[T.Any]]) -> Column:  #180 (line in Coconut source)
    """
    columnFromAnys :: [Any] -> Column
    -- a column of Maybes only if something is missing
    """  #184 (line in Coconut source)
    if any(((isinstance)(x, Nothing) for x in cells)):  #186 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(cells)  #186 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(catMaybes(cells))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnFromMaybes)  #180 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "columnCells",  #192 (line in Coconut source)
    "columnFromMaybes",  #193 (line in Coconut source)
    "explode",  #194 (line in Coconut source)
    "flatten",  #195 (line in Coconut source)
    "transpose",  #196 (line in Coconut source)
    "unnest"]  #197 (line in Coconut source)
