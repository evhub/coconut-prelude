#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18d72c40

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/List/Ordered.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.Ordered (the data-ordlist package): lists that are in order, as sets
(whose items are all different) or bags. The functions that combine two take
linear time, and are lazy, so the lists can be infinite:

    evens, odds = count(0, 2), count(1, 2)
    merge(evens, odds)$[:4]          # 0, 1, 2, 3
    minus(count(), evens)$[:3]       # 1, 3, 5
    unionAll(count(n * n, n) for n in count(2))  # the numbers that aren't prime

Those give lazy iterables; the rest give lists. Each function has a version
that takes its own comparison, named with By.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

import prelude.Data.Heap as H  #17 (line in Coconut source)
from prelude.base.types import Ordering  #18 (line in Coconut source)
from prelude.base.types import compare  #18 (line in Coconut source)
from prelude.base.types import lt  #18 (line in Coconut source)
from prelude.base.types import eq  #18 (line in Coconut source)
from prelude.base.types import gt  #18 (line in Coconut source)
from prelude.Data.List import _key_of  #19 (line in Coconut source)
from prelude.Data.List import sort  #19 (line in Coconut source)
from prelude.Data.List import sortBy  #19 (line in Coconut source)
from prelude.Data.List import sortOn  #19 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    _Cmp = _coconut.TypeAliasType("_Cmp", '_coconut.typing.Callable[[T.Any, T.Any], Ordering]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _Cmp = _coconut_type_alias('_Cmp', '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', _coconut.globals())  #21 (line in Coconut source)


#: (at any type, since the items of an Iterable[A] aren't known to be comparable)
_compare: _Cmp = compare  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


# Predicates:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)

def memberBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering], x: _coconut_typevar_A_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> bool:  #30 (line in Coconut source)
    """
    memberBy :: (a -> a -> Ordering) -> a -> [a] -> Bool
    """  #33 (line in Coconut source)
    return next((cmp(x, y) == eq for y in xs if cmp(x, y) != gt), False)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memberBy)  #30 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def member(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> bool:  #37 (line in Coconut source)
    """
    member :: Ord a => a -> [a] -> Bool
    -- stops at the first item that's no smaller
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(memberBy)(_compare, x, xs)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def hasBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_2], x: _coconut_typevar_A_2) -> bool:  #45 (line in Coconut source)
    """
    hasBy :: (a -> a -> Ordering) -> [a] -> a -> Bool
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(memberBy)(cmp, x, xs)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasBy)  #45 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def has(xs: _coconut.typing.Iterable[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> bool:  #52 (line in Coconut source)
    """
    has :: Ord a => [a] -> a -> Bool
    -- member, the other way around
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(member)(x, xs)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #52 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #60 (line in Coconut source)

def isSortedBy(pred: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> bool:  #60 (line in Coconut source)
    """
    isSortedBy :: (a -> a -> Bool) -> [a] -> Bool
    -- whether each item and the next satisfy pred
    """  #64 (line in Coconut source)
    return all((pred(x, y) for x, y in windowsof(2, xs)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSortedBy)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def isSorted(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #68 (line in Coconut source)
    """
    isSorted :: Ord a => [a] -> Bool
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(isSortedBy)((_coconut.operator.le), xs)  #72 (line in Coconut source)


# Combining two lists. A step looks at the first item of each, and what to do
#  depends on how they compare:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSorted)  #68 (line in Coconut source)


class _Move(_coconut.NamedTuple("_Move", [("emit", 'int'), ("takes", '(_coconut.typing.Tuple[bool, bool])')])):  #79 (line in Coconut source)
    """Which of the two items to give (0, 1, or -1 for neither), and which to go past."""  #80 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('emit', 'takes')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        emit: int  #79 (line in Coconut source)
        takes: (_coconut.typing.Tuple[bool, bool])  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (emit, takes,) = _coconut.data_field_getters(2)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('emit', 'takes'))  #79 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    _Moves = _coconut.TypeAliasType("_Moves", 'T.Mapping[Ordering, _Move]')  # type: _coconut.typing.TypeAlias  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _Moves = _coconut_type_alias('_Moves', 'T.Mapping[Ordering, _Move]', _coconut.globals())  #83 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    _Head = _coconut.TypeAliasType("_Head", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _Head = _coconut_type_alias('_Head', 'T.Tuple[T.Any, ...]', _coconut.globals())  #84 (line in Coconut source)



def _head(it: T.Iterator[T.Any]) -> _Head:  #87 (line in Coconut source)
    return tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _past(  #90 (line in Coconut source)
    is_past: bool,  #91 (line in Coconut source)
    head: _Head,  #92 (line in Coconut source)
    rest: T.Iterator[T.Any]  #93 (line in Coconut source)
    ) -> _Head:  #94 (line in Coconut source)
    if is_past:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_head)(rest)  #94 (line in Coconut source)
    return head  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_past)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _combine(  #97 (line in Coconut source)
    moves: _Moves,  #98 (line in Coconut source)
    keeps: (_coconut.typing.Tuple[bool, bool]),  #99 (line in Coconut source)
    cmp: _Cmp,  #100 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #101 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #102 (line in Coconut source)
    """Combines two lists, keeping what's left of each when the other ends if keeps says so."""  #104 (line in Coconut source)
    x_items, y_items = iter(xs), iter(ys)  #105 (line in Coconut source)

    # (it goes past an item only when the next one is asked for, so that a list
    #  can be defined in terms of itself)
    @_coconut_tco  #109 (line in Coconut source)
    def step(state: (_coconut.typing.Tuple[_Head, _Head, (_coconut.typing.Tuple[bool, bool])])) -> T.Any:  #109 (line in Coconut source)
        while True:  #109 (line in Coconut source)
            x_head = _past(state[2][0], state[0], x_items)  #110 (line in Coconut source)
            y_head = _past(state[2][1], state[1], y_items)  #111 (line in Coconut source)
            _coconut_case_match_to_0 = (x_head, y_head)  #112 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #113 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #113 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #113 (line in Coconut source)
                    x = _coconut.unmatched  #113 (line in Coconut source)
                    y = _coconut.unmatched  #113 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #113 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_case_match_check_0:  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                    y = _coconut_match_set_name_y  #113 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((x,), (y,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    assert (x_head is not None) and (y_head is not None)  #113 (line in Coconut source)
                move = moves[cmp(x, y)]  #114 (line in Coconut source)
                after = (x_head, y_head, move.takes)  #115 (line in Coconut source)
                if move.emit < 0:  #116 (line in Coconut source)
                    try:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = step is _coconut_recursive_func_0  #116 (line in Coconut source)
                    except _coconut.NameError:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = False  #116 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #116 (line in Coconut source)
                        (state,) = (after,)  #116 (line in Coconut source)
                        continue  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        return _coconut_tail_call_of(step)(after)  #116 (line in Coconut source)
                return ((x, y)[move.emit], after)  #116 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #117 (line in Coconut source)
                    if TYPE_CHECKING:  #117 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #117 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut.unmatched  #117 (line in Coconut source)
                        x1 = _coconut.unmatched  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #117 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #117 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_case_match_to_0[1]  #117 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #117 (line in Coconut source)
                            _coconut_match_set_name_x1 = _coconut_match_temp_2[0]  #117 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
                    if _coconut_case_match_check_0:  #117 (line in Coconut source)
                        x1 = _coconut_match_set_name_x1  #117 (line in Coconut source)
                    if _coconut_case_match_check_0 and not (keeps[0]):  #117 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #117 (line in Coconut source)
                        if not TYPE_CHECKING:  #117 (line in Coconut source)
                            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #117 (line in Coconut source)

                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #117 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((x1,), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                    if TYPE_CHECKING:  #117 (line in Coconut source)
                        assert x_head is not None  #117 (line in Coconut source)
                        assert keeps[0]  #117 (line in Coconut source)
                    return (x1, (x_head, (), _X))  #118 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #119 (line in Coconut source)
                    if TYPE_CHECKING:  #119 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #119 (line in Coconut source)
                        _coconut_match_set_name_y1 = _coconut.unmatched  #119 (line in Coconut source)
                        y1 = _coconut.unmatched  #119 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #119 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #119 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_case_match_to_0[1]  #119 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #119 (line in Coconut source)
                            _coconut_match_set_name_y1 = _coconut_match_temp_5[0]  #119 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
                    if _coconut_case_match_check_0:  #119 (line in Coconut source)
                        y1 = _coconut_match_set_name_y1  #119 (line in Coconut source)
                    if _coconut_case_match_check_0 and not (keeps[1]):  #119 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #119 (line in Coconut source)

                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #119 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((), (y1,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                    if TYPE_CHECKING:  #119 (line in Coconut source)
                        assert y_head is not None  #119 (line in Coconut source)
                        assert keeps[1]  #119 (line in Coconut source)
                    return (y1, ((), y_head, _Y))  #120 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
                return None  #122 (line in Coconut source)
            return None  #109 (line in Coconut source)
    _coconut_recursive_func_0 = step  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "_Head": lambda: _Head, "bool": lambda: bool, "T": lambda: T})  #109 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, ((), (), _BOTH)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #97 (line in Coconut source)


def _once(items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #127 (line in Coconut source)
    """Makes an iterable that can only be gone through once keep its items, for the next time."""  #128 (line in Coconut source)
    return reiterable(iter(items))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #127 (line in Coconut source)


_X, _Y, _BOTH = (True, False), (False, True), (True, True)  #132 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def unionBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_5], ys: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #135 (line in Coconut source)
    """
    unionBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #139 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(0, _BOTH), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #135 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_6], ys: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #144 (line in Coconut source)
    """
    union :: Ord a => [a] -> [a] -> [a]
    -- has each item as often as the list that has it the most
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)(_compare, xs, ys)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #144 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_A_7], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_7], ys: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> _coconut.typing.Iterable[_coconut_typevar_A_7]:  #152 (line in Coconut source)
    """
    mergeBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_combine)({lt: _Move(0, _X), eq: _Move(0, _X), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #152 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def merge(xs: _coconut.typing.Iterable[_coconut_typevar_A_8], ys: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> _coconut.typing.Iterable[_coconut_typevar_A_8]:  #159 (line in Coconut source)
    """
    merge :: Ord a => [a] -> [a] -> [a]
    -- has every item of both
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(_compare, xs, ys)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #159 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def isectBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_0], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_9], ys: _coconut.typing.Iterable[_coconut_typevar_B_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_9]:  #167 (line in Coconut source)
    """
    isectBy :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #171 (line in Coconut source)
        {lt: _Move(-1, _X), eq: _Move(0, _BOTH), gt: _Move(-1, _Y)},  #172 (line in Coconut source)
        (False, False),  #173 (line in Coconut source)
        cmp,  #174 (line in Coconut source)
        xs,  #175 (line in Coconut source)
        ys)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isectBy)  #167 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def isect(xs: _coconut.typing.Iterable[_coconut_typevar_A_10], ys: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_A_10]:  #180 (line in Coconut source)
    """
    isect :: Ord a => [a] -> [a] -> [a]
    -- the intersection, which has each item as often as the list that has it
    --  the least
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(isectBy)(_compare, xs, ys)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isect)  #180 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def minusBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_1], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11], ys: _coconut.typing.Iterable[_coconut_typevar_B_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #189 (line in Coconut source)
    """
    minusBy :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #193 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(-1, _BOTH), gt: _Move(-1, _Y)}, _X, cmp, xs, ys)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minusBy)  #189 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def minus(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], ys: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut.typing.Iterable[_coconut_typevar_A_12]:  #198 (line in Coconut source)
    """
    minus :: Ord a => [a] -> [a] -> [a]
    -- xs, without one item for each equal one in ys
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(minusBy)(_compare, xs, ys)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #198 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def minusBy_(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_B_2], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_B_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_13]:  #206 (line in Coconut source)
    """
    minusBy' :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_combine)({lt: _Move(0, _X), eq: _Move(-1, _X), gt: _Move(-1, _Y)}, _X, cmp, xs, ys)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minusBy_)  #206 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def minus_(xs: _coconut.typing.Iterable[_coconut_typevar_A_14], ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #213 (line in Coconut source)
    """
    minus' :: Ord a => [a] -> [a] -> [a]
    -- xs, without any item that's in ys
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(minusBy_)(_compare, xs, ys)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus_)  #213 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def xunionBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_15], ys: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #221 (line in Coconut source)
    """
    xunionBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #225 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(-1, _BOTH), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xunionBy)  #221 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def xunion(xs: _coconut.typing.Iterable[_coconut_typevar_A_16], ys: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_A_16]:  #230 (line in Coconut source)
    """
    xunion :: Ord a => [a] -> [a] -> [a]
    -- the exclusive union: for sets, what's in only one of them
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(xunionBy)(_compare, xs, ys)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xunion)  #230 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #238 (line in Coconut source)

def subsetBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_A_17], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_17], ys: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> bool:  #238 (line in Coconut source)
    """
    subsetBy :: (a -> a -> Ordering) -> [a] -> [a] -> Bool
    """  #241 (line in Coconut source)
    return not any((True for _ in minusBy(cmp, xs, ys)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsetBy)  #238 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def subset(xs: _coconut.typing.Iterable[_coconut_typevar_A_18], ys: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> bool:  #245 (line in Coconut source)
    """
    subset :: Ord a => [a] -> [a] -> Bool
    -- whether xs is in ys
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(subsetBy)(_compare, xs, ys)  #250 (line in Coconut source)


# Inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subset)  #245 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #256 (line in Coconut source)

def insertBagBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], Ordering], x: _coconut_typevar_A_19, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[_coconut_typevar_A_19]:  #256 (line in Coconut source)
    """
    insertBagBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #259 (line in Coconut source)
    return list(mergeBy(cmp, (x,), xs))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBagBy)  #256 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def insertBag(x: _coconut_typevar_A_20, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> T.List[_coconut_typevar_A_20]:  #263 (line in Coconut source)
    """
    insertBag :: Ord a => a -> [a] -> [a]
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(insertBagBy)(_compare, x, xs)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBag)  #263 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #270 (line in Coconut source)

def insertSetBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], Ordering], x: _coconut_typevar_A_21, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> T.List[_coconut_typevar_A_21]:  #270 (line in Coconut source)
    """
    insertSetBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #273 (line in Coconut source)
    return list(unionBy(cmp, (x,), xs))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSetBy)  #270 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def insertSet(x: _coconut_typevar_A_22, xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> T.List[_coconut_typevar_A_22]:  #277 (line in Coconut source)
    """
    insertSet :: Ord a => a -> [a] -> [a]
    -- x replaces an item that's equal to it
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(insertSetBy)(_compare, x, xs)  #282 (line in Coconut source)


# Any number of lists. The ones that have been started are in a heap by their
#  first items, and since the heads are in order, another is started only when
#  its head is needed.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSet)  #277 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    _Entry = _coconut.TypeAliasType("_Entry", '(_coconut.typing.Tuple[T.Any, int, T.Any, T.Iterator[T.Any]])')  # type: _coconut.typing.TypeAlias  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    _Entry = _coconut_type_alias('_Entry', '(_coconut.typing.Tuple[T.Any, int, T.Any, T.Iterator[T.Any]])', _coconut.globals())  #290 (line in Coconut source)



def _entry(key: _coconut.typing.Callable[[T.Any], T.Any], i: int, it: T.Iterator[T.Any]) -> T.Tuple[_Entry, ...]:  #293 (line in Coconut source)
    """List number i, by its next item, if it has one."""  #294 (line in Coconut source)
    return tuple(((key(x), i, x, it) for x in _coconut_iter_getitem(it, _coconut.slice(None, 1))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #293 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _started(  #298 (line in Coconut source)
    heap: H.Heap[_Entry],  #299 (line in Coconut source)
    waiting: _Head,  #300 (line in Coconut source)
    others: T.Iterator[_Entry],  #301 (line in Coconut source)
    with_equals: bool) -> (  #302 (line in Coconut source)
    _coconut.typing.Tuple[H.Heap[_Entry], _Head]):  #303 (line in Coconut source)
    """Adds the lists to the heap that could have the next item, given the first one that isn't in it."""  #304 (line in Coconut source)
    while True:  #298 (line in Coconut source)
        _coconut_case_match_to_1 = waiting  #304 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #306 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut.unmatched  #306 (line in Coconut source)
            entry = _coconut.unmatched  #306 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #306 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_case_match_to_1[0]  #306 (line in Coconut source)
            _coconut_case_match_check_1 = True  #306 (line in Coconut source)
        if _coconut_case_match_check_1:  #306 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #306 (line in Coconut source)
        if _coconut_case_match_check_1 and not ((  #306 (line in Coconut source)
            H.null(heap)  #307 (line in Coconut source)
            or entry[0] < H.minimum(heap)[0]  #308 (line in Coconut source)
            or with_equals and entry[0] == H.minimum(heap)[0])):  #309 (line in Coconut source)
            _coconut_case_match_check_1 = False  #306 (line in Coconut source)

        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #306 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (entry,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                assert (H.null(heap)  #307 (line in Coconut source)
                    or entry[0] < H.minimum(heap)[0]  #308 (line in Coconut source)
                    or with_equals and entry[0] == H.minimum(heap)[0])  #309 (line in Coconut source)
            try:  #311 (line in Coconut source)
                _coconut_tre_check_0 = _started is _coconut_recursive_func_1  #311 (line in Coconut source)
            except _coconut.NameError:  #311 (line in Coconut source)
                _coconut_tre_check_0 = False  #311 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #311 (line in Coconut source)
                (heap, waiting, others, with_equals,) = (H.insert(entry, heap), _head(others), others, with_equals,)  #311 (line in Coconut source)
                continue  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                return _coconut_tail_call_of(_started)(H.insert(entry, heap), _head(others), others, with_equals)  #311 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #312 (line in Coconut source)
            return (heap, waiting)  #313 (line in Coconut source)
        return None  #298 (line in Coconut source)

_coconut_recursive_func_1 = _started  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #298 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _popped(  #316 (line in Coconut source)
    heap: H.Heap[_Entry],  #317 (line in Coconut source)
    done: T.Tuple[_Entry, ...],  #318 (line in Coconut source)
    with_equals: bool) -> (  #319 (line in Coconut source)
    _coconut.typing.Tuple[T.Tuple[_Entry, ...], H.Heap[_Entry]]):  #320 (line in Coconut source)
    """Takes out the entry with the first item, and any whose items are equal to it."""  #321 (line in Coconut source)
    while True:  #316 (line in Coconut source)
        if H.null(heap) or done and not (  #324 (line in Coconut source)
            with_equals and H.minimum(heap)[0] == done[0][0]):  #326 (line in Coconut source)
            return (done, heap)  #323 (line in Coconut source)
        try:  #327 (line in Coconut source)
            _coconut_tre_check_0 = _popped is _coconut_recursive_func_2  #327 (line in Coconut source)
        except _coconut.NameError:  #327 (line in Coconut source)
            _coconut_tre_check_0 = False  #327 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #327 (line in Coconut source)
            (heap, done, with_equals,) = (H.deleteMin(heap), (*done, H.minimum(heap)), with_equals,)  #327 (line in Coconut source)
            continue  #327 (line in Coconut source)
        else:  #327 (line in Coconut source)
            return _coconut_tail_call_of(_popped)(H.deleteMin(heap), (*done, H.minimum(heap)), with_equals)  #327 (line in Coconut source)
        return None  #316 (line in Coconut source)


_coconut_recursive_func_2 = _popped  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popped)  #316 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _all_by(cmp: _Cmp, with_equals: bool, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> _coconut.typing.Iterable[T.Any]:  #331 (line in Coconut source)
    """The merge, or if with_equals the union, of the lists."""  #332 (line in Coconut source)
    key: T.Any = _key_of(cmp)  #333 (line in Coconut source)
    others = (entry for i, xs in enumerate(xss) for entry in _entry(key, i, iter(xs)))  #334 (line in Coconut source)

    # (as in _combine, the lists that gave the last item only go on when the
    #  next is asked for)
    def step(state: T.Any) -> T.Any:  #338 (line in Coconut source)
        old, last, was_waiting = state  #339 (line in Coconut source)
        resumed = reduce(  #340 (line in Coconut source)
            lambda h, entry: H.insert(entry, h),  #341 (line in Coconut source)
            (entry for (_, i, _, it) in last for entry in _entry(key, i, it)),  #342 (line in Coconut source)
            old)  #343 (line in Coconut source)
        heap, waiting = _started(  #345 (line in Coconut source)
            resumed,  #346 (line in Coconut source)
            _head(others) if was_waiting is None else was_waiting,  #347 (line in Coconut source)
            others,  #348 (line in Coconut source)
            with_equals)  #349 (line in Coconut source)
        taken, rest = _popped(heap, (), with_equals)  #351 (line in Coconut source)
        return (taken[0][2], (rest, taken, waiting)) if taken else None  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #338 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, (H.fromList(()), (), None)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_by)  #331 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def mergeAllBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_A_23], Ordering], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_23]]) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #357 (line in Coconut source)
    """
    mergeAllBy :: (a -> a -> Ordering) -> [[a]] -> [a]
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_all_by)(cmp, False, xss)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAllBy)  #357 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def mergeAll(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_24]]) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #364 (line in Coconut source)
    """
    mergeAll :: Ord a => [[a]] -> [a]
    -- merges any number of lists, even infinitely many, if their first items
    --  are in order too
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(mergeAllBy)(_compare, xss)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAll)  #364 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def unionAllBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], Ordering], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_25]]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #373 (line in Coconut source)
    """
    unionAllBy :: (a -> a -> Ordering) -> [[a]] -> [a]
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_all_by)(cmp, True, xss)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAllBy)  #373 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #380 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def unionAll(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_26]]) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #380 (line in Coconut source)
    """
    unionAll :: Ord a => [[a]] -> [a]
    -- the union of any number of lists whose first items are in order
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(unionAllBy)(_compare, xss)  #385 (line in Coconut source)


# Sorting (sort, sortBy, and sortOn are Data.List's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll)  #380 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def sortOn_(func: _coconut.typing.Callable[[_coconut_typevar_A_27], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Sequence[_coconut_typevar_A_27]:  #391 (line in Coconut source)
    """
    sortOn' :: Ord b => (a -> b) -> [a] -> [a]
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(sortOn)(func, xs)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn_)  #391 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def nubBy(pred: _coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #398 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    -- leaves out each item that, with the last one kept, doesn't satisfy pred
    """  #402 (line in Coconut source)
    items = iter(xs)  #403 (line in Coconut source)

    def step(last: _Head) -> T.Any:  #405 (line in Coconut source)
        kept = _head((x for x in items if not last or pred(last[0], x)))  #406 (line in Coconut source)
        return (kept[0], kept) if kept else None  #407 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_Head": lambda: _Head, "T": lambda: T})  #405 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, ()))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #398 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> _coconut.typing.Iterable[_coconut_typevar_A_29]:  #412 (line in Coconut source)
    """
    nub :: Ord a => [a] -> [a]
    -- leaves out duplicates, in linear time, and anything out of order
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.lt), xs)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #412 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #420 (line in Coconut source)

def nubSortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_A_30], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> T.List[_coconut_typevar_A_30]:  #420 (line in Coconut source)
    """
    nubSortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #423 (line in Coconut source)
    return list(nubBy(lambda x, y: cmp(x, y) == lt, sorted(xs, key=_key_of(cmp))))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortBy)  #420 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #431 (line in Coconut source)
def nubSort(xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> T.List[_coconut_typevar_A_31]:  #427 (line in Coconut source)
    """
    nubSort :: Ord a => [a] -> [a]
    -- sorts, leaving out duplicates
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(nubSortBy)(_compare, xs)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSort)  #427 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #438 (line in Coconut source)
def nubSortOn(func: _coconut.typing.Callable[[_coconut_typevar_A_32], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> T.List[_coconut_typevar_A_32]:  #435 (line in Coconut source)
    """
    nubSortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(nubSortBy)(lambda x, y: compare(func(x), func(y)), xs)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortOn)  #435 (line in Coconut source)


nubSortOn_ = nubSortOn  #442 (line in Coconut source)


# Folds:


def _pairs(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #448 (line in Coconut source)
    return [plus(*pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, xs)]  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #448 (line in Coconut source)


if TYPE_CHECKING:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def foldt_(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], zero: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #452 (line in Coconut source)
        """
    foldt' :: (a -> a -> a) -> a -> [a] -> a
    -- folds a list as a balanced tree
    """  #452 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #458 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #458 (line in Coconut source)
            return zero  #458 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #459 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 1:  #459 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #459 (line in Coconut source)
            return x  #459 (line in Coconut source)
        return foldt_(plus, zero, _pairs(plus, xs))  #460 (line in Coconut source)


#: foldt :: (a -> a -> a) -> a -> [a] -> a
#: -- Haskell's goes on forever with an infinite list, giving items as it goes;
#: --  here the list has to end, so it's foldt'
else:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    @_coconut_match_params('0 plus, zero, xs', {"plus": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "zero": 'T.Any', "xs": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #452 (line in Coconut source)
    def foldt_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #452 (line in Coconut source)
        """
    foldt' :: (a -> a -> a) -> a -> [a] -> a
    -- folds a list as a balanced tree
    """  #452 (line in Coconut source)
        while True:  #452 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #452 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #452 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #452 (line in Coconut source)
            if not _coconut_match_check_0:  #458 (line in Coconut source)
                if not TYPE_CHECKING:  #458 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #458 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #458 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("zero" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                        _coconut_match_set_name_zero = _coconut_match_args[1]  #458 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[2]  #458 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #458 (line in Coconut source)
                            if not _coconut_match_kwargs:  #458 (line in Coconut source)
                                _coconut_match_check_0 = True  #458 (line in Coconut source)
                    if _coconut_match_check_0:  #458 (line in Coconut source)
                        zero = _coconut_match_set_name_zero  #458 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #458 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, zero, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #458 (line in Coconut source)

                        return zero  #458 (line in Coconut source)

            if not _coconut_match_check_0:  #459 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #459 (line in Coconut source)
                    if _coconut_match_args_len == 3:  #459 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2]  #459 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1):  #459 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #459 (line in Coconut source)
                            if not _coconut_match_kwargs:  #459 (line in Coconut source)
                                _coconut_match_check_0 = True  #459 (line in Coconut source)
                    if _coconut_match_check_0:  #459 (line in Coconut source)
                        x = _coconut_match_set_name_x  #459 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #459 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #459 (line in Coconut source)

                        return x  #459 (line in Coconut source)

            if not _coconut_match_check_0:  #460 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("plus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("zero" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("plus")  #460 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("zero")  #460 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #460 (line in Coconut source)
                    _coconut_match_set_name_plus = _coconut_match_temp_8  #460 (line in Coconut source)
                    _coconut_match_set_name_zero = _coconut_match_temp_9  #460 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #460 (line in Coconut source)
                    if not _coconut_match_kwargs:  #460 (line in Coconut source)
                        _coconut_match_check_0 = True  #460 (line in Coconut source)
                if _coconut_match_check_0:  #460 (line in Coconut source)
                    plus = _coconut_match_set_name_plus  #460 (line in Coconut source)
                    zero = _coconut_match_set_name_zero  #460 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #460 (line in Coconut source)

                    try:  #460 (line in Coconut source)
                        _coconut_tre_check_0 = foldt_ is _coconut_recursive_func_3  #460 (line in Coconut source)
                    except _coconut.NameError:  #460 (line in Coconut source)
                        _coconut_tre_check_0 = False  #460 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #460 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (plus, zero, _pairs(plus, xs),), {}  #460 (line in Coconut source)
                        continue  #460 (line in Coconut source)
                    else:  #460 (line in Coconut source)
                        return _coconut_tail_call_of(foldt_)(plus, zero, _pairs(plus, xs))  #460 (line in Coconut source)







            if _coconut_match_check_0 is False:  #452 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def foldt_', _coconut_match_args, _coconut_match_kwargs)  #452 (line in Coconut source)
            return None  #452 (line in Coconut source)

    _coconut_recursive_func_3 = foldt_  #452 (line in Coconut source)



foldt = foldt_  #466 (line in Coconut source)


__all__ = [  #469 (line in Coconut source)
    "memberBy",  #470 (line in Coconut source)
    "member",  #471 (line in Coconut source)
    "hasBy",  #472 (line in Coconut source)
    "has",  #473 (line in Coconut source)
    "isSortedBy",  #474 (line in Coconut source)
    "isSorted",  #475 (line in Coconut source)
    "unionBy",  #476 (line in Coconut source)
    "union",  #477 (line in Coconut source)
    "mergeBy",  #478 (line in Coconut source)
    "merge",  #479 (line in Coconut source)
    "isectBy",  #480 (line in Coconut source)
    "isect",  #481 (line in Coconut source)
    "minusBy",  #482 (line in Coconut source)
    "minus",  #483 (line in Coconut source)
    "minusBy_",  #484 (line in Coconut source)
    "minus_",  #485 (line in Coconut source)
    "xunionBy",  #486 (line in Coconut source)
    "xunion",  #487 (line in Coconut source)
    "subsetBy",  #488 (line in Coconut source)
    "subset",  #489 (line in Coconut source)
    "insertBagBy",  #490 (line in Coconut source)
    "insertBag",  #491 (line in Coconut source)
    "insertSetBy",  #492 (line in Coconut source)
    "insertSet",  #493 (line in Coconut source)
    "mergeAllBy",  #494 (line in Coconut source)
    "mergeAll",  #495 (line in Coconut source)
    "unionAllBy",  #496 (line in Coconut source)
    "unionAll",  #497 (line in Coconut source)
    "sortOn_",  #498 (line in Coconut source)
    "nubBy",  #499 (line in Coconut source)
    "nub",  #500 (line in Coconut source)
    "nubSortBy",  #501 (line in Coconut source)
    "nubSort",  #502 (line in Coconut source)
    "nubSortOn",  #503 (line in Coconut source)
    "nubSortOn_",  #504 (line in Coconut source)
    "foldt_",  #505 (line in Coconut source)
    "foldt",  #506 (line in Coconut source)
    "sort",  #507 (line in Coconut source)
    "sortBy",  #508 (line in Coconut source)
    "sortOn"]  #509 (line in Coconut source)
