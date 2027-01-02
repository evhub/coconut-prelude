#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23c4b2d3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/Combinat/Sets/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Sets: ways to choose some of a list's elements, as tuples of
them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import itertools as _itertools  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import binomial  #10 (line in Coconut source)
from prelude.System.Random import randomR  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def choose_(k: int, n: int) -> T.List[T.Tuple[int, ...]]:  #14 (line in Coconut source)
    """
    choose_ :: Int -> Int -> [[Int]]
    -- k of the ints from 1 to n
    """  #18 (line in Coconut source)
    if n < 0 or k < 0:  #21 (line in Coconut source)
        return _coconut_tail_call_of(error)("choose_: n and k should nonnegative")  #20 (line in Coconut source)
    return _coconut_tail_call_of(choose)(k, range(1, n + 1))  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose_)  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

def choose(k: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[T.Tuple[_coconut_typevar_A_0, ...]]:  #26 (line in Coconut source)
    """
    choose :: Int -> [a] -> [[a]]
    -- every way to choose k elements of a list, in their order
    """  #30 (line in Coconut source)
    return (list)(_itertools.combinations(xs, k))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #26 (line in Coconut source)


def _tagged(k: int, xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Tuple[(_coconut.typing.Tuple[T.Any, bool]), ...]]:  #34 (line in Coconut source)
    """Elements and whether they're chosen, for every way to choose k of them."""  #35 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #41 (line in Coconut source)


    return [  #36 (line in Coconut source)
        tuple(((x, i in chosen) for i, x in enumerate(_coconut_where_items_0)))  #37 (line in Coconut source)
        for picked in choose(k, range(len(_coconut_where_items_0)))  #38 (line in Coconut source)
        for chosen in (frozenset(picked),)]  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #34 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)

def choose1_(k: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[(_coconut.typing.Tuple[T.Tuple[_coconut_typevar_A_1, ...], T.Tuple[_coconut_typevar_A_1, ...]])]:  #44 (line in Coconut source)
    """
    choose' :: Int -> [a] -> [([a], [a])]
    -- the elements that were chosen, and the others
    """  #48 (line in Coconut source)
    return [(  #49 (line in Coconut source)
            tuple((x for x, chosen in tags if chosen)),  #51 (line in Coconut source)
            tuple((x for x, chosen in tags if not chosen)))  #52 (line in Coconut source)
        for tags in _tagged(k, xs)]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose1_)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)

def choose2_(  #58 (line in Coconut source)
    k: int,  #59 (line in Coconut source)
    xys: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_0])]  #60 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Tuple[_coconut_typevar_A_2, ...], T.Tuple[_coconut_typevar_B_0, ...]])]:  #61 (line in Coconut source)
    """
    choose'' :: Int -> [(a, b)] -> [([a], [b])]
    -- the first halves of those that were chosen, and the second halves of the others
    """  #65 (line in Coconut source)
    return [  #66 (line in Coconut source)
        (tuple([_coconut_obj[0] for _coconut_obj in picked]), tuple([_coconut_obj[1] for _coconut_obj in left]))  #67 (line in Coconut source)
        for picked, left in choose1_(k, xys)]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose2_)  #58 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)

def chooseTagged(k: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[T.Tuple[Either[_coconut_typevar_A_3, _coconut_typevar_A_3], ...]]:  #72 (line in Coconut source)
    """
    chooseTagged :: Int -> [a] -> [[Either a a]]
    -- all of the elements, of which the chosen ones are in a Right
    """  #76 (line in Coconut source)
    return [  #77 (line in Coconut source)
        tuple((Right(x) if chosen else Left(x) for x, chosen in tags))  #78 (line in Coconut source)
        for tags in _tagged(k, xs)]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseTagged)  #72 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #83 (line in Coconut source)

def combine(k: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[T.Tuple[_coconut_typevar_A_4, ...]]:  #83 (line in Coconut source)
    """
    combine :: Int -> [a] -> [[a]]
    -- every way to choose k elements, each as often as you like
    """  #87 (line in Coconut source)
    return (list)(_itertools.combinations_with_replacement(xs, k))  #88 (line in Coconut source)


# compose :: Int -> [a] -> [[a]]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine)  #83 (line in Coconut source)


compose = combine  #92 (line in Coconut source)


def _last_slowest(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> T.List[T.Tuple[T.Any, ...]]:  #95 (line in Coconut source)
    """A product whose first element changes the fastest."""  #96 (line in Coconut source)
    return [found[::-1] for found in cartesian_product(*reversed(list(xss)))]  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_slowest)  #95 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def tuplesFromList(k: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> T.List[T.Tuple[_coconut_typevar_A_5, ...]]:  #100 (line in Coconut source)
    """
    tuplesFromList :: Int -> [a] -> [[a]]
    -- every tuple of k elements
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_last_slowest)([list(xs),] * k)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tuplesFromList)  #100 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def listTensor(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_6]]) -> T.List[T.Tuple[_coconut_typevar_A_6, ...]]:  #108 (line in Coconut source)
    """
    listTensor :: [[a]] -> [[a]]
    -- every way to take one element of each list
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_last_slowest)(xss)  #113 (line in Coconut source)


# kSublists :: Int -> [a] -> [[a]]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTensor)  #108 (line in Coconut source)


kSublists = choose  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def countKSublists(k: int, n: int) -> int:  #120 (line in Coconut source)
    """
    countKSublists :: Int -> Int -> Integer
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(binomial)(n, k)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countKSublists)  #120 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #127 (line in Coconut source)

def sublists(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> T.List[T.Tuple[_coconut_typevar_A_7, ...]]:  #127 (line in Coconut source)
    """
    sublists :: [a] -> [[a]]
    """  #130 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #135 (line in Coconut source)


    return [  #131 (line in Coconut source)
        tuple((x for x, chosen in zip(_coconut_where_items_1, mask) if chosen))  #132 (line in Coconut source)
        for mask in cartesian_product((False, True), repeat=len(_coconut_where_items_1))]  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublists)  #127 (line in Coconut source)


def countSublists(n: int) -> int:  #138 (line in Coconut source)
    """
    countSublists :: Int -> Integer
    """  #141 (line in Coconut source)
    return 2**n  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countSublists)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def randomChoice(k: int, n: int, g: T.Any) -> (_coconut.typing.Tuple[T.Tuple[int, ...], T.Any]):  #145 (line in Coconut source)
    """
    randomChoice :: RandomGen g => Int -> Int -> g -> ([Int], g)
    -- k of the ints from 1 to n
    """  #149 (line in Coconut source)
    # (Floyd's algorithm: each new number is in the way at most once)
    _coconut_where_chosen_0, _coconut_where_rest_0 = reduce(_pick, range(n - k + 1, n + 1), (frozenset(), g))  #156 (line in Coconut source)


    if not 0 <= k <= n:  #152 (line in Coconut source)
        return _coconut_tail_call_of(error)("randomChoice: k out of range")  #151 (line in Coconut source)
    return (tuple(sorted(_coconut_where_chosen_0)), _coconut_where_rest_0)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomChoice)  #145 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, most')  #159 (line in Coconut source)
def _pick(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_match_set_name_chosen = _coconut.unmatched  #159 (line in Coconut source)
        _coconut_match_set_name_g = _coconut.unmatched  #159 (line in Coconut source)
        _coconut_match_set_name_most = _coconut.unmatched  #159 (line in Coconut source)
        chosen = _coconut.unmatched  #159 (line in Coconut source)
        g = _coconut.unmatched  #159 (line in Coconut source)
        most = _coconut.unmatched  #159 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs))):  #159 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _pick((chosen, g), most)', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
    _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #159 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #159 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _pick((chosen, g), most)', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
    _coconut_match_set_name_chosen = _coconut_match_temp_0[0]  #159 (line in Coconut source)
    _coconut_match_set_name_g = _coconut_match_temp_0[1]  #159 (line in Coconut source)
    _coconut_match_set_name_most = _coconut_match_temp_1  #159 (line in Coconut source)
    if _coconut_match_kwargs:  #159 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _pick((chosen, g), most)', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
    chosen = _coconut_match_set_name_chosen  #159 (line in Coconut source)
    g = _coconut_match_set_name_g  #159 (line in Coconut source)
    most = _coconut_match_set_name_most  #159 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #159 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _pick((chosen, g), most)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)

    _coconut_where_found_0, _coconut_where_rest_1 = randomR((1, most), g)  #161 (line in Coconut source)


    return (chosen | {most if _coconut_where_found_0 in chosen else _coconut_where_found_0}, _coconut_where_rest_1)  #160 (line in Coconut source)

if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_match_signature(_pick)  # type: ignore  #159 (line in Coconut source)
    def _pick(_coconut_match_arg_0: _coconut.typing.Any, /, most: _coconut.typing.Any): ...  #159 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "choose_",  #165 (line in Coconut source)
    "choose",  #166 (line in Coconut source)
    "choose1_",  #167 (line in Coconut source)
    "choose2_",  #168 (line in Coconut source)
    "chooseTagged",  #169 (line in Coconut source)
    "combine",  #170 (line in Coconut source)
    "compose",  #171 (line in Coconut source)
    "tuplesFromList",  #172 (line in Coconut source)
    "listTensor",  #173 (line in Coconut source)
    "kSublists",  #174 (line in Coconut source)
    "sublists",  #175 (line in Coconut source)
    "countKSublists",  #176 (line in Coconut source)
    "countSublists",  #177 (line in Coconut source)
    "randomChoice"]  #178 (line in Coconut source)
