#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a630be9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/LeanCheck/Stats.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Stats: what the values that properties are tested with are like.

    classStats(100, (def (xs: T.List[int]) => len(xs)))

prints how many of the first 100 lists have each length.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _arguments_of  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def _tiers_for(func: T.Any) -> T.Any:  #17 (line in Coconut source)
    return _coconut_tail_call_of(tiers)(_arguments_of(func)[0])  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiers_for)  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def _label(x: T.Any) -> str:  #20 (line in Coconut source)
    if (_coconut.isinstance)(x, str):  #20 (line in Coconut source)
        return x  #20 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def classStats(n: int, func: _coconut.typing.Callable[..., T.Any]) -> IO[Unit]:  #23 (line in Coconut source)
    """
    classStats :: (Listable a, Show b) => Int -> (a -> b) -> IO ()
    -- how many of the first n values the function gives each result for
    """  #27 (line in Coconut source)
    _coconut_where_xs_0 = [*_coconut_iter_getitem(flattenT(_tiers_for(func)), _coconut.slice(None, n)),]  #32 (line in Coconut source)


    return _coconut_tail_call_of(putStrLn)(table(" ", [  #28 (line in Coconut source)
        [f"{label}:", f"{found}/{len(_coconut_where_xs_0)}", f"{100 * found // len(_coconut_where_xs_0)}%"]  #29 (line in Coconut source)
        for label, found in countsOn(lambda x: _label(func(x)), _coconut_where_xs_0)]))  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(classStats)  #23 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def classStatsT(n: int, func: _coconut.typing.Callable[..., T.Any]) -> IO[Unit]:  #35 (line in Coconut source)
    """
    classStatsT :: (Listable a, Show b) => Int -> (a -> b) -> IO ()
    -- how many of the values in each of the first n tiers the function gives
    --  each result for
    """  #40 (line in Coconut source)
    _coconut_where_labels_0 = [  #50 (line in Coconut source)
        [_label(func(x)) for x in tier] for tier in _coconut_iter_getitem(iter(_tiers_for(func)), _coconut.slice(None, n))]  #51 (line in Coconut source)


    return _coconut_tail_call_of(putStrLn)(table("  ", [  #41 (line in Coconut source)
        ["", "tot ", *map(str, range(n))],  #42 (line in Coconut source)
        [" ",],  #43 (line in Coconut source)
        _row("tot", [len(tier) for tier in _coconut_where_labels_0]), *(  #44 (line in Coconut source)
            _row(label, [tier.count(label) for tier in _coconut_where_labels_0])  #46 (line in Coconut source)
            for label, _ in counts(flatten(_coconut_where_labels_0)))]))  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(classStatsT)  #35 (line in Coconut source)


def _row(label: str, found: T.List[int]) -> T.List[str]:  #55 (line in Coconut source)
    return [f"{label}:", f"{sum(found)} ", *map(str, found)]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #55 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def conditionStats(  #59 (line in Coconut source)
    n: int,  #60 (line in Coconut source)
    conditions: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Callable[..., bool]])],  #61 (line in Coconut source)
    tp: T.Any=None  #62 (line in Coconut source)
    ) -> IO[Unit]:  #63 (line in Coconut source)
    """
    conditionStats :: Listable a => Int -> [(String,a->Bool)] -> IO ()
    -- how many of the first n values each condition is True for (whose type
    --  is the conditions' argument's, if it isn't given)
    """  #68 (line in Coconut source)
    _coconut_where_all_conditions_0 = [*conditions,]  #74 (line in Coconut source)
    _coconut_where_xs_1 = [*_coconut_iter_getitem(flattenT(_tiers_of(tp, _coconut_where_all_conditions_0)), _coconut.slice(None, n)),]  #75 (line in Coconut source)


    return _coconut_tail_call_of(putStrLn)(table(" ", [  #69 (line in Coconut source)
        [f"{name}:", f"{found}/{len(_coconut_where_xs_1)}", f"{100 * found // len(_coconut_where_xs_1)}%"]  #70 (line in Coconut source)
        for name, holds in  #71 (line in Coconut source)
        _coconut_where_all_conditions_0 for found in [sum((1 for x in _coconut_where_xs_1 if holds(x))),]]))  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditionStats)  #59 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def conditionStatsT(  #78 (line in Coconut source)
    n: int,  #79 (line in Coconut source)
    conditions: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Callable[..., bool]])],  #80 (line in Coconut source)
    tp: T.Any=None  #81 (line in Coconut source)
    ) -> IO[Unit]:  #82 (line in Coconut source)
    """
    conditionStatsT :: Listable a => Int -> [(String,a->Bool)] -> IO ()
    -- how many of the values in each of the first n tiers each condition is
    --  True for
    """  #87 (line in Coconut source)
    _coconut_where_all_conditions_1 = [*conditions,]  #92 (line in Coconut source)
    _coconut_where_found_0 = [*_coconut_iter_getitem(iter(_tiers_of(tp, _coconut_where_all_conditions_1)), _coconut.slice(None, n)),]  #93 (line in Coconut source)


    return _coconut_tail_call_of(putStrLn)(table(" ", [  #88 (line in Coconut source)
        [f"{name}:", *(str(sum((1 for x in tier if holds(x)))) for tier in _coconut_where_found_0)]  #89 (line in Coconut source)
        for name, holds in [("total", const(True)), *_coconut_where_all_conditions_1]]))  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditionStatsT)  #78 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _tiers_of(tp: T.Any, conditions: T.List[T.Any]) -> T.Any:  #96 (line in Coconut source)
    if tp is None:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_tiers_for)(conditions[0][1])  #97 (line in Coconut source)
    return _coconut_tail_call_of(tiers)(tp)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiers_of)  #96 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def classify(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[T.List[_coconut_typevar_A_0]]:  #100 (line in Coconut source)
    """
    classify :: Eq a => [a] -> [[a]]
    -- groups of equal values, wherever they are
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(classifyBy)((_coconut.operator.eq), xs)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #100 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def classifyBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[T.List[_coconut_typevar_A_1]]:  #108 (line in Coconut source)
    """
    classifyBy :: (a -> a -> Bool) -> [a] -> [[a]]
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_classified)(eq, (), tuple(xs))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyBy)  #108 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _classified(eq: T.Any, done: T.Tuple[T.Any, ...], left: T.Tuple[T.Any, ...]) -> T.Any:  #115 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #117 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and _coconut.len(left) == 0:  #117 (line in Coconut source)
            return [*done,]  #117 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #118 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and _coconut.len(left) >= 1:  #118 (line in Coconut source)
            x = left[0]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            rest = _coconut.tuple(left)[1:]  #118 (line in Coconut source)
            return _classified(  #118 (line in Coconut source)
                eq,  #119 (line in Coconut source)
                (*done, [x, *(y for y in rest if eq(y, x))]),  #120 (line in Coconut source)
                tuple((y for y in rest if not eq(y, x))))  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('3 eq, done, left', {"eq": 'T.Any', "done": 'T.Tuple[T.Any, ...]', "left": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #115 (line in Coconut source)
    def _classified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if not TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #117 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #117 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[1]  #117 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    done = _coconut_match_set_name_done  #117 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #117 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, done, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)

                    return [*done,]  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #118 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("eq" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                    _coconut_match_set_name_eq = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[1]  #118 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2]  #118 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #118 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.tuple(_coconut_match_temp_1)[1:]  #118 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_2  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    eq = _coconut_match_set_name_eq  #118 (line in Coconut source)
                    done = _coconut_match_set_name_done  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #118 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #118 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(eq, done, (x,) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_classified)(  #118 (line in Coconut source)
                        eq,  #119 (line in Coconut source)
                        (*done, [x, *(y for y in rest if eq(y, x))]),  #120 (line in Coconut source)
                        tuple((y for y in rest if not eq(y, x))))  #121 (line in Coconut source)



        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _classified', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #125 (line in Coconut source)

def classifyOn(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #125 (line in Coconut source)
    """
    classifyOn :: Eq b => (a -> b) -> [a] -> [[a]]
    """  #128 (line in Coconut source)
    return [[x for x, _ in group] for group in classifyBy(  #129 (line in Coconut source)
        (lambda p, q: p[1] == q[1]), [(x, func(x)) for x in xs])]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyOn)  #125 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def counts(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, int])]:  #134 (line in Coconut source)
    """
    counts :: Eq a => [a] -> [(a,Int)]
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(countsBy)((_coconut.operator.eq), xs)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counts)  #134 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #141 (line in Coconut source)

def countsBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_4, int])]:  #141 (line in Coconut source)
    """
    countsBy :: (a -> a -> Bool) -> [a] -> [(a,Int)]
    """  #144 (line in Coconut source)
    return [(group[0], len(group)) for group in classifyBy(eq, xs)]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countsBy)  #141 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def countsOn(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_B_0, int])]:  #148 (line in Coconut source)
    """
    countsOn :: Eq b => (a -> b) -> [a] -> [(b,Int)]
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(counts)(map(func, xs))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countsOn)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def table(separator: str, rows: T.List[T.List[str]]) -> str:  #155 (line in Coconut source)
    """
    table :: String -> [[String]] -> String
    -- rows of cells, aligned to the right
    """  #159 (line in Coconut source)
    _coconut_where_columns_0 = max(_coconut.map(len, rows), default=0)  #166 (line in Coconut source)
    _coconut_where_full_0 = [["" for _ in range(_coconut_where_columns_0 - len(row))] + row for row in rows]  #167 (line in Coconut source)
    _coconut_where_widths_0 = [max(_coconut.map(len, column)) for column in zip(*_coconut_where_full_0)]  #168 (line in Coconut source)


    return _coconut_tail_call_of("".join(  #160 (line in Coconut source)
        [separator.join((cell.rjust(width) for cell, width in zip(row, _coconut_where_widths_0))).rstrip(  #161 (line in Coconut source)
            " "  #162 (line in Coconut source)
        ) + "\n"  #163 (line in Coconut source)
        for row in _coconut_where_full_0]  #164 (line in Coconut source)
        ).removesuffix)("\n")  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #155 (line in Coconut source)


__all__ = [  #171 (line in Coconut source)
    "classify",  #172 (line in Coconut source)
    "classifyBy",  #173 (line in Coconut source)
    "classifyOn",  #174 (line in Coconut source)
    "classStats",  #175 (line in Coconut source)
    "classStatsT",  #176 (line in Coconut source)
    "conditionStats",  #177 (line in Coconut source)
    "conditionStatsT",  #178 (line in Coconut source)
    "counts",  #179 (line in Coconut source)
    "countsBy",  #180 (line in Coconut source)
    "countsOn",  #181 (line in Coconut source)
    "table"]  #182 (line in Coconut source)
