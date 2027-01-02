#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa684b48a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Transformations.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Transformations: columns made from others.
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
from prelude.base.types import Nothing  #5 (line in Coconut source)
from prelude.DataFrame.Errors import DataFrameException  #6 (line in Coconut source)
from prelude.DataFrame.Errors import TypeMismatchException  #6 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #7 (line in Coconut source)
from prelude.DataFrame.Internal.Column import columnTypeString  #7 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #7 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #8 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import insertColumn  #8 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import unsafeGetColumn  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Col  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NamedExpr  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import columnOf  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import interpret  #14 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #15 (line in Coconut source)
from prelude.DataFrame.Internal.Types import isNullable  #15 (line in Coconut source)
from prelude.DataFrame.Internal.Types import nullable  #15 (line in Coconut source)
from prelude.DataFrame.Internal.Types import typeName  #15 (line in Coconut source)
from prelude.DataFrame.Operations.Core import attempted  #16 (line in Coconut source)
from prelude.DataFrame.Operations.Statistics import applyStatisticTo  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def apply(f: _coconut.typing.Callable[[T.Any], T.Any], name: str, df: DataFrame) -> DataFrame:  #20 (line in Coconut source)
    """
    apply :: (Columnable b, Columnable c) => (b -> c) -> Text -> DataFrame -> DataFrame
    -- a function of each of a column's values. What's missing stays so; for a
    --  function of Maybes, use derive and F.lift
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(name, _applied(f, unsafeGetColumn(name, df, "apply")), df)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #20 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _applied(f: _coconut.typing.Callable[[T.Any], T.Any], column: Column) -> Column:  #29 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #30 (line in Coconut source)
        [x.__fmap__(f) for x in column.values] if isNullable(column.tp)  #31 (line in Coconut source)
        else map(f, column.values))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def safeApply(  #36 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #37 (line in Coconut source)
    name: str,  #38 (line in Coconut source)
    df: DataFrame  #39 (line in Coconut source)
    ) -> Either[DataFrameException, DataFrame]:  #40 (line in Coconut source)
    """
    safeApply
        :: (Columnable b, Columnable c)
        => (b -> c) -> Text -> DataFrame -> Either DataFrameException DataFrame
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(attempted)(lambda: apply(f, name, df))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeApply)  #36 (line in Coconut source)


def applyMany(f: _coconut.typing.Callable[[T.Any], T.Any], names: _coconut.typing.Sequence[str], df: DataFrame) -> DataFrame:  #49 (line in Coconut source)
    """
    applyMany
        :: (Columnable b, Columnable c)
        => (b -> c) -> [Text] -> DataFrame -> DataFrame
    """  #54 (line in Coconut source)
    return reduce(lambda d, name: apply(f, name, d), names, df)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyMany)  #49 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def applyInt(f: _coconut.typing.Callable[[int], T.Any], name: str, df: DataFrame) -> DataFrame:  #58 (line in Coconut source)
    """
    applyInt, applyDouble :: Columnable b => (a -> b) -> Text -> DataFrame -> DataFrame
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(apply)(f, name, df)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyInt)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def applyDouble(f: _coconut.typing.Callable[[float], T.Any], name: str, df: DataFrame) -> DataFrame:  #65 (line in Coconut source)
    return _coconut_tail_call_of(apply)(f, name, df)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyDouble)  #65 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def applyWhere(  #69 (line in Coconut source)
    condition: _coconut.typing.Callable[[T.Any], bool],  #70 (line in Coconut source)
    filterColumn: str,  #71 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #72 (line in Coconut source)
    name: str,  #73 (line in Coconut source)
    df: DataFrame  #74 (line in Coconut source)
    ) -> DataFrame:  #75 (line in Coconut source)
    """
    applyWhere
        :: (Columnable a, Columnable b)
        => (a -> Bool) -> Text -> (b -> b) -> Text -> DataFrame -> DataFrame
    -- a function of a column's values in the rows where another column's meet a
    --  condition
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(  #83 (line in Coconut source)
        name,  #84 (line in Coconut source)
        fromList([  #85 (line in Coconut source)
            f(x) if condition(y) else x  #86 (line in Coconut source)
            for x, y in zip(  #87 (line in Coconut source)
                unsafeGetColumn(name, df, "applyWhere").values,  #88 (line in Coconut source)
                unsafeGetColumn(filterColumn, df, "applyWhere").values)]),  #89 (line in Coconut source)
        df)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyWhere)  #69 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def applyAtIndex(  #96 (line in Coconut source)
    i: int,  #97 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #98 (line in Coconut source)
    name: str,  #99 (line in Coconut source)
    df: DataFrame  #100 (line in Coconut source)
    ) -> DataFrame:  #101 (line in Coconut source)
    """
    applyAtIndex
        :: Columnable a => Int -> (a -> a) -> Text -> DataFrame -> DataFrame
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(  #106 (line in Coconut source)
        name,  #107 (line in Coconut source)
        fromList([  #108 (line in Coconut source)
            f(x) if j == i else x  #109 (line in Coconut source)
            for j, x in enumerate(unsafeGetColumn(name, df, "applyAtIndex").values)]),  #110 (line in Coconut source)
        df)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAtIndex)  #96 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def derive(name: str, expr: Expr, df: DataFrame) -> DataFrame:  #116 (line in Coconut source)
    """
    derive :: Columnable a => Text -> Expr a -> DataFrame -> DataFrame
    -- with a column of an expression's values
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(name, interpret(df, expr), df)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derive)  #116 (line in Coconut source)


def deriveWithExpr(name: str, expr: Expr, df: DataFrame) -> (_coconut.typing.Tuple[Expr, DataFrame]):  #124 (line in Coconut source)
    """
    deriveWithExpr
        :: Columnable a => Text -> Expr a -> DataFrame -> (Expr a, DataFrame)
    -- also an expression for the new column
    """  #129 (line in Coconut source)
    column = interpret(df, expr)  #130 (line in Coconut source)
    return (Col(name, column.tp), insertColumn(name, column, df))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveWithExpr)  #124 (line in Coconut source)


def deriveMany(exprs: _coconut.typing.Sequence[NamedExpr], df: DataFrame) -> DataFrame:  #134 (line in Coconut source)
    """
    deriveMany :: [NamedExpr] -> DataFrame -> DataFrame
    -- each of which can use the ones before it
    """  #138 (line in Coconut source)
    return reduce(lambda d, named: derive(named[0], named[1], d), exprs, df)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveMany)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def impute(expr: Expr, value: T.Any, df: DataFrame) -> DataFrame:  #142 (line in Coconut source)
    """
    impute :: Columnable b => Expr (Maybe b) -> b -> DataFrame -> DataFrame
    -- with a value wherever a column has none
    """  #146 (line in Coconut source)
    name = columnOf(expr)  #147 (line in Coconut source)
    column = unsafeGetColumn(name, df, "impute")  #148 (line in Coconut source)
    if not isNullable(column.tp):  #149 (line in Coconut source)
        raise TypeMismatchException(  #150 (line in Coconut source)
            typeName(nullable(column.tp)),  #151 (line in Coconut source)
            columnTypeString(column),  #152 (line in Coconut source)
            Just(name),  #153 (line in Coconut source)
            Just("impute"))  #154 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(  #156 (line in Coconut source)
        name,  #157 (line in Coconut source)
        fromList(  #158 (line in Coconut source)
            [value if (isinstance)(x, Nothing) else x.x for x in column.values],  #159 (line in Coconut source)
            baseType(column.tp)),  #160 (line in Coconut source)
        df)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impute)  #142 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def imputeWith(f: _coconut.typing.Callable[[Expr], Expr], expr: Expr, df: DataFrame) -> DataFrame:  #166 (line in Coconut source)
    """
    imputeWith
        :: Columnable b
        => (Expr b -> Expr b) -> Expr (Maybe b) -> DataFrame -> DataFrame
    -- with a statistic of a column wherever it has no value: imputeWith(F.mean, …)
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(impute)(expr, applyStatisticTo(f, columnOf(expr), df), df)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imputeWith)  #166 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "apply",  #177 (line in Coconut source)
    "applyAtIndex",  #178 (line in Coconut source)
    "applyDouble",  #179 (line in Coconut source)
    "applyInt",  #180 (line in Coconut source)
    "applyMany",  #181 (line in Coconut source)
    "applyWhere",  #182 (line in Coconut source)
    "derive",  #183 (line in Coconut source)
    "deriveMany",  #184 (line in Coconut source)
    "deriveWithExpr",  #185 (line in Coconut source)
    "impute",  #186 (line in Coconut source)
    "imputeWith",  #187 (line in Coconut source)
    "safeApply"]  #188 (line in Coconut source)
