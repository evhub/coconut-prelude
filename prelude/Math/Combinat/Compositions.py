#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6505c3d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Math/Combinat/Compositions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Compositions: ways to write a number as a sum of a number of
others, in some order.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import binomial  #9 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Series import mulSeries  #10 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Series import unitSeries  #10 (line in Coconut source)
from prelude.Math.Combinat.Sets import randomChoice  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Composition = _coconut.TypeAliasType("Composition", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Composition = _coconut_type_alias('Composition', 'T.Tuple[int, ...]', _coconut.globals())  #14 (line in Coconut source)



@_coconut_tco  #17 (line in Coconut source)
def compositions_(limits: _coconut.typing.Iterable[int], total: int) -> T.List[Composition]:  #17 (line in Coconut source)
    """
    compositions' :: [Int] -> Int -> [[Int]]
    -- those of a number from 0 to each limit
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(_bounded)(tuple(limits), total)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compositions_)  #17 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    def _bounded(limits: Composition, total: int) -> T.List[Composition]:  #25 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((limits,)))  #27 (line in Coconut source)
        _coconut_case_item_0 = limits  #27 (line in Coconut source)
        if total == 0 and _coconut.bool():  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #27 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #27 (line in Coconut source)
            return [(),]  #27 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((limits,)))  #28 (line in Coconut source)
        if _coconut.isinstance(limits, _coconut.abc.Sequence) and not _coconut.isinstance(limits, (_coconut.str, _coconut.bytes)) and _coconut.len(limits) == 0:  #28 (line in Coconut source)
            return []  #28 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((limits,)))  #29 (line in Coconut source)
        if _coconut.isinstance(limits, _coconut.abc.Sequence) and not _coconut.isinstance(limits, (_coconut.str, _coconut.bytes)) and _coconut.len(limits) >= 1:  #29 (line in Coconut source)
            limit = limits[0]  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)
            rest = _coconut.tuple(limits)[1:]  #30 (line in Coconut source)
            return [(x, *xs)  #30 (line in Coconut source)
                for x in range(min(limit, total) + 1)  #31 (line in Coconut source)
                for xs in _bounded(rest, total - x)]  #32 (line in Coconut source)


        raise _coconut.NotImplementedError  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    @_coconut_match_params('1 limits, total', {"limits": 'Composition', "total": 'int', "return": 'T.List[Composition]'})  #25 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #27 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)

                return [(),]  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #28 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #28 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #28 (line in Coconut source)

                return []  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("total" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("total")  #29 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #29 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_temp_2[0]  #29 (line in Coconut source)
                    _coconut_match_set_name_total = _coconut_match_temp_3  #29 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.tuple(_coconut_match_temp_2)[1:]  #29 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_4  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #29 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #29 (line in Coconut source)
                total = _coconut_match_set_name_total  #29 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #29 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((limit,) + rest, total)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #29 (line in Coconut source)

                return [(x, *xs)  #30 (line in Coconut source)
                    for x in range(min(limit, total) + 1)  #31 (line in Coconut source)
                    for xs in _bounded(rest, total - x)]  #32 (line in Coconut source)



        if _coconut_match_check_0 is False:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




def countCompositions_(limits: _coconut.typing.Iterable[int], total: int) -> int:  #36 (line in Coconut source)
    """
    countCompositions' :: [Int] -> Int -> Integer
    """  #39 (line in Coconut source)
    return (  #40 (line in Coconut source)
        _coconut_iter_getitem(reduce(mulSeries, [[1,] * (limit + 1) for limit in limits], unitSeries()), total)  #41 (line in Coconut source)
        if total >= 0  #42 (line in Coconut source)
        else 0)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countCompositions_)  #36 (line in Coconut source)


def allCompositions1(total: int) -> T.List[T.List[Composition]]:  #47 (line in Coconut source)
    """
    allCompositions1 :: Int -> [[Composition]]
    -- those into positive numbers, by how many there are
    """  #51 (line in Coconut source)
    return [compositions1(length, total) for length in range(1, total + 1)]  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allCompositions1)  #47 (line in Coconut source)


def allCompositions_(limits: _coconut.typing.Iterable[int]) -> T.List[T.List[Composition]]:  #55 (line in Coconut source)
    """
    allCompositions' :: [Int] -> [[Composition]]
    -- those of a number from 0 to each limit, by their sum
    """  #59 (line in Coconut source)
    _coconut_where_found_0 = tuple(limits)  #61 (line in Coconut source)


    return [compositions_(_coconut_where_found_0, total) for total in range(sum(_coconut_where_found_0) + 1)]  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(allCompositions_)  #55 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def compositions(length: int, total: int) -> T.List[Composition]:  #64 (line in Coconut source)
    """
    compositions :: Integral a => a -> a -> [[Int]]
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(compositions_)([total,] * length, total)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compositions)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def countCompositions(length: int, total: int) -> int:  #71 (line in Coconut source)
    """
    countCompositions :: Integral a => a -> a -> Integer
    """  #74 (line in Coconut source)
    if length:  #75 (line in Coconut source)
        return _coconut_tail_call_of(binomial)(length + total - 1, length - 1)  #75 (line in Coconut source)
    return int(total == 0)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countCompositions)  #71 (line in Coconut source)


def compositions1(length: int, total: int) -> T.List[Composition]:  #78 (line in Coconut source)
    """
    compositions1 :: Integral a => a -> a -> [[Int]]
    -- those into positive numbers
    """  #82 (line in Coconut source)
    return (  #83 (line in Coconut source)
        [tuple([_coconut_obj + 1 for _coconut_obj in xs]) for xs in compositions(length, total - length)]  #84 (line in Coconut source)
        if length <= total  #85 (line in Coconut source)
        else [])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compositions1)  #78 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def countCompositions1(length: int, total: int) -> int:  #90 (line in Coconut source)
    """
    countCompositions1 :: Integral a => a -> a -> Integer
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(countCompositions)(length, total - length)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countCompositions1)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def randomComposition(length: int, total: int, g: T.Any) -> (_coconut.typing.Tuple[Composition, T.Any]):  #97 (line in Coconut source)
    """
    randomComposition :: RandomGen g => Int -> Int -> g -> ([Int], g)
    """  #100 (line in Coconut source)
    _coconut_where_bars_0, _coconut_where_rest_0 = (  #109 (line in Coconut source)
        randomChoice(length - 1, total + length - 1, g)  #110 (line in Coconut source)
        if length > 0 and total >= 0  #111 (line in Coconut source)
        else ((), g))  #112 (line in Coconut source)


    if length < 1 or total < 0:  #104 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #102 (line in Coconut source)
                "randomComposition: k should be positive, and n should be nonnegative")  #103 (line in Coconut source)
    # (the numbers that weren't chosen are between those that were)
    return (tuple((y - x - 1 for x, y in windowsof(2, (0, *_coconut_where_bars_0, total + length)))), _coconut_where_rest_0)  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomComposition)  #97 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def randomComposition1(length: int, total: int, g: T.Any) -> (_coconut.typing.Tuple[Composition, T.Any]):  #116 (line in Coconut source)
    """
    randomComposition1 :: RandomGen g => Int -> Int -> g -> ([Int], g)
    -- into positive numbers
    """  #120 (line in Coconut source)
    _coconut_where_found_1, _coconut_where_rest_1 = randomComposition(length, max(total - length, 0), g)  #124 (line in Coconut source)


    if not 0 < length <= total:  #121 (line in Coconut source)
        return _coconut_tail_call_of(error)("randomComposition1: we require 0 < k <= n")  #121 (line in Coconut source)
    return (tuple([_coconut_obj + 1 for _coconut_obj in _coconut_where_found_1]), _coconut_where_rest_1)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomComposition1)  #116 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "Composition",  #128 (line in Coconut source)
    "compositions_",  #129 (line in Coconut source)
    "countCompositions_",  #130 (line in Coconut source)
    "allCompositions1",  #131 (line in Coconut source)
    "allCompositions_",  #132 (line in Coconut source)
    "compositions",  #133 (line in Coconut source)
    "countCompositions",  #134 (line in Coconut source)
    "compositions1",  #135 (line in Coconut source)
    "countCompositions1",  #136 (line in Coconut source)
    "randomComposition",  #137 (line in Coconut source)
    "randomComposition1"]  #138 (line in Coconut source)
