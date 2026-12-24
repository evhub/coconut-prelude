#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5f68b517

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

import prelude.Data.Heap as H  #17 (line in Coconut source)
from prelude.base.types import Ordering  #18 (line in Coconut source)
from prelude.base.types import compare  #18 (line in Coconut source)
from prelude.base.types import lt  #18 (line in Coconut source)
from prelude.base.types import eq  #18 (line in Coconut source)
from prelude.base.types import gt  #18 (line in Coconut source)
from prelude.Data.List import _key_of  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.List import sort  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.List import sortBy  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.List import sortOn  # NOQA (re-exported)  #19 (line in Coconut source)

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

@_coconut_tco  #37 (line in Coconut source)
def member(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> bool:  #37 (line in Coconut source)
    """
    member :: Ord a => a -> [a] -> Bool
    -- stops at the first item that's no smaller
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(memberBy)(_compare, x, xs)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def hasBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_2], x: _coconut_typevar_A_2) -> bool:  #45 (line in Coconut source)
    """
    hasBy :: (a -> a -> Ordering) -> [a] -> a -> Bool
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(memberBy)(cmp, x, xs)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasBy)  #45 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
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


class _Move(_coconut.typing.NamedTuple("_Move", [("emit", 'int'), ("takes", '(_coconut.typing.Tuple[bool, bool])')])):  #79 (line in Coconut source)
    """Which of the two items to give (0, 1, or -1 for neither), and which to go past."""  #80 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('emit', 'takes')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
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
def _combine(moves: _Moves, keeps: (_coconut.typing.Tuple[bool, bool]), cmp: _Cmp, xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #97 (line in Coconut source)
    """Combines two lists, keeping what's left of each when the other ends if keeps says so."""  #98 (line in Coconut source)
    x_items, y_items = iter(xs), iter(ys)  #99 (line in Coconut source)

# (it goes past an item only when the next one is asked for, so that a list
#  can be defined in terms of itself)
    @_coconut_tco  #103 (line in Coconut source)
    def step(state: (_coconut.typing.Tuple[_Head, _Head, (_coconut.typing.Tuple[bool, bool])])) -> T.Any:  #103 (line in Coconut source)
        while True:  #103 (line in Coconut source)
            x_head = _past(state[2][0], state[0], x_items)  #104 (line in Coconut source)
            y_head = _past(state[2][1], state[1], y_items)  #105 (line in Coconut source)
            _coconut_case_match_to_0 = (x_head, y_head)  #106 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
                y = _coconut_sentinel  #107 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #107 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #107 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #107 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #107 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #107 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_case_match_check_0:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                y = _coconut_match_set_name_y  #107 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((x,), (y,)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
                move = moves[cmp(x, y)]  #108 (line in Coconut source)
                after = (x_head, y_head, move.takes)  #109 (line in Coconut source)
                if move.emit < 0:  #110 (line in Coconut source)
                    try:  #110 (line in Coconut source)
                        _coconut_tre_check_0 = step is _coconut_recursive_func_0  #110 (line in Coconut source)
                    except _coconut.NameError:  #110 (line in Coconut source)
                        _coconut_tre_check_0 = False  #110 (line in Coconut source)
                    if _coconut_tre_check_0:  #110 (line in Coconut source)
                        (state,) = (after,)  #110 (line in Coconut source)
                        continue  #110 (line in Coconut source)
                    else:  #110 (line in Coconut source)
                        return _coconut_tail_call_of(step)(after)  #110 (line in Coconut source)
                return ((x, y)[move.emit], after)  #110 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_sentinel  #111 (line in Coconut source)
                    x1 = _coconut_sentinel  #111 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #111 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #111 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_case_match_to_0[1]  #111 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 0):  #111 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_2[0]  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_case_match_check_0:  #111 (line in Coconut source)
                    x1 = _coconut_match_set_name_x1  #111 (line in Coconut source)
                if _coconut_case_match_check_0 and not (keeps[0]):  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #111 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((x1,), ()) if keeps[0]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                    if TYPE_CHECKING:  #111 (line in Coconut source)
                        assert keeps[0]  #111 (line in Coconut source)
                    return (x1, (x_head, (), _X))  #112 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_sentinel  #113 (line in Coconut source)
                    y1 = _coconut_sentinel  #113 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #113 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #113 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_case_match_to_0[1]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 0) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 1):  #113 (line in Coconut source)
                        _coconut_match_set_name_y1 = _coconut_match_temp_5[0]  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_case_match_check_0:  #113 (line in Coconut source)
                    y1 = _coconut_match_set_name_y1  #113 (line in Coconut source)
                if _coconut_case_match_check_0 and not (keeps[1]):  #113 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((), (y1,)) if keeps[1]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        assert keeps[1]  #113 (line in Coconut source)
                    return (y1, ((), y_head, _Y))  #114 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
                return None  #116 (line in Coconut source)
            return None  #103 (line in Coconut source)
    _coconut_recursive_func_0 = step  #103 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "_Head": lambda: _Head, "bool": lambda: bool, "T": lambda: T})  #103 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, ((), (), _BOTH)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #97 (line in Coconut source)


def _once(items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #121 (line in Coconut source)
    """Makes an iterable that can only be gone through once keep its items, for the next time."""  #122 (line in Coconut source)
    return reiterable(iter(items))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #121 (line in Coconut source)


_X, _Y, _BOTH = (True, False), (False, True), (True, True)  #126 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def unionBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_5], ys: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #129 (line in Coconut source)
    """
    unionBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #133 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(0, _BOTH), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #129 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_6], ys: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #138 (line in Coconut source)
    """
    union :: Ord a => [a] -> [a] -> [a]
    -- has each item as often as the list that has it the most
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)(_compare, xs, ys)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #138 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_A_7], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_7], ys: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> _coconut.typing.Iterable[_coconut_typevar_A_7]:  #146 (line in Coconut source)
    """
    mergeBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_combine)({lt: _Move(0, _X), eq: _Move(0, _X), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #146 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def merge(xs: _coconut.typing.Iterable[_coconut_typevar_A_8], ys: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> _coconut.typing.Iterable[_coconut_typevar_A_8]:  #153 (line in Coconut source)
    """
    merge :: Ord a => [a] -> [a] -> [a]
    -- has every item of both
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(_compare, xs, ys)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #153 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def isectBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_0], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_9], ys: _coconut.typing.Iterable[_coconut_typevar_B_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_9]:  #161 (line in Coconut source)
    """
    isectBy :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #165 (line in Coconut source)
        {lt: _Move(-1, _X), eq: _Move(0, _BOTH), gt: _Move(-1, _Y)},  #166 (line in Coconut source)
        (False, False),  #167 (line in Coconut source)
        cmp,  #168 (line in Coconut source)
        xs,  #169 (line in Coconut source)
        ys)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isectBy)  #161 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def isect(xs: _coconut.typing.Iterable[_coconut_typevar_A_10], ys: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_A_10]:  #174 (line in Coconut source)
    """
    isect :: Ord a => [a] -> [a] -> [a]
    -- the intersection, which has each item as often as the list that has it
    --  the least
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(isectBy)(_compare, xs, ys)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isect)  #174 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def minusBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_1], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11], ys: _coconut.typing.Iterable[_coconut_typevar_B_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #183 (line in Coconut source)
    """
    minusBy :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #187 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(-1, _BOTH), gt: _Move(-1, _Y)}, _X, cmp, xs, ys)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minusBy)  #183 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def minus(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], ys: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut.typing.Iterable[_coconut_typevar_A_12]:  #192 (line in Coconut source)
    """
    minus :: Ord a => [a] -> [a] -> [a]
    -- xs, without one item for each equal one in ys
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(minusBy)(_compare, xs, ys)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #192 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def minusBy_(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_B_2], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_B_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_13]:  #200 (line in Coconut source)
    """
    minusBy' :: (a -> b -> Ordering) -> [a] -> [b] -> [a]
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_combine)({lt: _Move(0, _X), eq: _Move(-1, _X), gt: _Move(-1, _Y)}, _X, cmp, xs, ys)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minusBy_)  #200 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def minus_(xs: _coconut.typing.Iterable[_coconut_typevar_A_14], ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #207 (line in Coconut source)
    """
    minus' :: Ord a => [a] -> [a] -> [a]
    -- xs, without any item that's in ys
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(minusBy_)(_compare, xs, ys)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus_)  #207 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def xunionBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_15], ys: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #215 (line in Coconut source)
    """
    xunionBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_combine)(  #219 (line in Coconut source)
        {lt: _Move(0, _X), eq: _Move(-1, _BOTH), gt: _Move(1, _Y)}, _BOTH, cmp, xs, ys)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xunionBy)  #215 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def xunion(xs: _coconut.typing.Iterable[_coconut_typevar_A_16], ys: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_A_16]:  #224 (line in Coconut source)
    """
    xunion :: Ord a => [a] -> [a] -> [a]
    -- the exclusive union: for sets, what's in only one of them
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(xunionBy)(_compare, xs, ys)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xunion)  #224 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #232 (line in Coconut source)

def subsetBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_A_17], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_17], ys: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> bool:  #232 (line in Coconut source)
    """
    subsetBy :: (a -> a -> Ordering) -> [a] -> [a] -> Bool
    """  #235 (line in Coconut source)
    return not any((True for _ in minusBy(cmp, xs, ys)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsetBy)  #232 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def subset(xs: _coconut.typing.Iterable[_coconut_typevar_A_18], ys: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> bool:  #239 (line in Coconut source)
    """
    subset :: Ord a => [a] -> [a] -> Bool
    -- whether xs is in ys
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(subsetBy)(_compare, xs, ys)  #244 (line in Coconut source)


# Inserting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subset)  #239 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #250 (line in Coconut source)

def insertBagBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], Ordering], x: _coconut_typevar_A_19, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[_coconut_typevar_A_19]:  #250 (line in Coconut source)
    """
    insertBagBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #253 (line in Coconut source)
    return list(mergeBy(cmp, (x,), xs))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBagBy)  #250 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def insertBag(x: _coconut_typevar_A_20, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> T.List[_coconut_typevar_A_20]:  #257 (line in Coconut source)
    """
    insertBag :: Ord a => a -> [a] -> [a]
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(insertBagBy)(_compare, x, xs)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBag)  #257 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #264 (line in Coconut source)

def insertSetBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], Ordering], x: _coconut_typevar_A_21, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> T.List[_coconut_typevar_A_21]:  #264 (line in Coconut source)
    """
    insertSetBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #267 (line in Coconut source)
    return list(unionBy(cmp, (x,), xs))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSetBy)  #264 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def insertSet(x: _coconut_typevar_A_22, xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> T.List[_coconut_typevar_A_22]:  #271 (line in Coconut source)
    """
    insertSet :: Ord a => a -> [a] -> [a]
    -- x replaces an item that's equal to it
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(insertSetBy)(_compare, x, xs)  #276 (line in Coconut source)


# Any number of lists. The ones that have been started are in a heap by their
#  first items, and since the heads are in order, another is started only when
#  its head is needed.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSet)  #271 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    _Entry = _coconut.TypeAliasType("_Entry", '(_coconut.typing.Tuple[T.Any, int, T.Any, T.Iterator[T.Any]])')  # type: _coconut.typing.TypeAlias  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    _Entry = _coconut_type_alias('_Entry', '(_coconut.typing.Tuple[T.Any, int, T.Any, T.Iterator[T.Any]])', _coconut.globals())  #284 (line in Coconut source)



def _entry(key: _coconut.typing.Callable[[T.Any], T.Any], i: int, it: T.Iterator[T.Any]) -> T.Tuple[_Entry, ...]:  #287 (line in Coconut source)
    """List number i, by its next item, if it has one."""  #288 (line in Coconut source)
    return tuple(((key(x), i, x, it) for x in _coconut_iter_getitem(it, _coconut.slice(None, 1))))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #287 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _started(heap: H.Heap[_Entry], waiting: _Head, others: T.Iterator[_Entry], with_equals: bool) -> (_coconut.typing.Tuple[H.Heap[_Entry], _Head]):  #292 (line in Coconut source)
    """Adds the lists to the heap that could have the next item, given the first one that isn't in it."""  #293 (line in Coconut source)
    while True:  #292 (line in Coconut source)
        _coconut_case_match_to_1 = waiting  #293 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #295 (line in Coconut source)
            entry = _coconut_sentinel  #295 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #295 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_case_match_to_1[0]  #295 (line in Coconut source)
            _coconut_case_match_check_1 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_1:  #295 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #295 (line in Coconut source)
        if _coconut_case_match_check_1 and not ((  #295 (line in Coconut source)
            H.null(heap)  #296 (line in Coconut source)
            or entry[0] < H.minimum(heap)[0]  #297 (line in Coconut source)
            or with_equals and entry[0] == H.minimum(heap)[0])):  #298 (line in Coconut source)
            _coconut_case_match_check_1 = False  #295 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #295 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (entry,) if (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                assert (H.null(heap)  #296 (line in Coconut source)
                    or entry[0] < H.minimum(heap)[0]  #297 (line in Coconut source)
                    or with_equals and entry[0] == H.minimum(heap)[0])  #298 (line in Coconut source)
            try:  #300 (line in Coconut source)
                _coconut_tre_check_0 = _started is _coconut_recursive_func_1  #300 (line in Coconut source)
            except _coconut.NameError:  #300 (line in Coconut source)
                _coconut_tre_check_0 = False  #300 (line in Coconut source)
            if _coconut_tre_check_0:  #300 (line in Coconut source)
                (heap, waiting, others, with_equals,) = (H.insert(entry, heap), _head(others), others, with_equals,)  #300 (line in Coconut source)
                continue  #300 (line in Coconut source)
            else:  #300 (line in Coconut source)
                return _coconut_tail_call_of(_started)(H.insert(entry, heap), _head(others), others, with_equals)  #300 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #301 (line in Coconut source)
            return (heap, waiting)  #302 (line in Coconut source)
        return None  #292 (line in Coconut source)

_coconut_recursive_func_1 = _started  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #292 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _popped(heap: H.Heap[_Entry], done: T.Tuple[_Entry, ...], with_equals: bool) -> (_coconut.typing.Tuple[T.Tuple[_Entry, ...], H.Heap[_Entry]]):  #305 (line in Coconut source)
    """Takes out the entry with the first item, and any whose items are equal to it."""  #306 (line in Coconut source)
    while True:  #305 (line in Coconut source)
        if H.null(heap) or done and not (  #309 (line in Coconut source)
            with_equals and H.minimum(heap)[0] == done[0][0]):  #311 (line in Coconut source)
            return (done, heap)  #308 (line in Coconut source)
        try:  #312 (line in Coconut source)
            _coconut_tre_check_0 = _popped is _coconut_recursive_func_2  #312 (line in Coconut source)
        except _coconut.NameError:  #312 (line in Coconut source)
            _coconut_tre_check_0 = False  #312 (line in Coconut source)
        if _coconut_tre_check_0:  #312 (line in Coconut source)
            (heap, done, with_equals,) = (H.deleteMin(heap), (*done, H.minimum(heap)), with_equals,)  #312 (line in Coconut source)
            continue  #312 (line in Coconut source)
        else:  #312 (line in Coconut source)
            return _coconut_tail_call_of(_popped)(H.deleteMin(heap), (*done, H.minimum(heap)), with_equals)  #312 (line in Coconut source)
        return None  #305 (line in Coconut source)


_coconut_recursive_func_2 = _popped  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popped)  #305 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _all_by(cmp: _Cmp, with_equals: bool, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> _coconut.typing.Iterable[T.Any]:  #316 (line in Coconut source)
    """The merge, or if with_equals the union, of the lists."""  #317 (line in Coconut source)
    key: T.Any = _key_of(cmp)  #318 (line in Coconut source)
    others = (entry for i, xs in enumerate(xss) for entry in _entry(key, i, iter(xs)))  #319 (line in Coconut source)

# (as in _combine, the lists that gave the last item only go on when the
#  next is asked for)
    def step(state: T.Any) -> T.Any:  #323 (line in Coconut source)
        old, last, was_waiting = state  #324 (line in Coconut source)
        resumed = reduce(  #325 (line in Coconut source)
            lambda h, entry: H.insert(entry, h),  #326 (line in Coconut source)
            (entry for (_, i, _, it) in last for entry in _entry(key, i, it)),  #327 (line in Coconut source)
            old)  #328 (line in Coconut source)
        heap, waiting = _started(  #330 (line in Coconut source)
            resumed,  #331 (line in Coconut source)
            _head(others) if was_waiting is None else was_waiting,  #332 (line in Coconut source)
            others,  #333 (line in Coconut source)
            with_equals)  #334 (line in Coconut source)
        taken, rest = _popped(heap, (), with_equals)  #336 (line in Coconut source)
        return (taken[0][2], (rest, taken, waiting)) if taken else None  #337 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #323 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, (H.fromList(()), (), None)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_by)  #316 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def mergeAllBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_A_23], Ordering], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_23]]) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #342 (line in Coconut source)
    """
    mergeAllBy :: (a -> a -> Ordering) -> [[a]] -> [a]
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_all_by)(cmp, False, xss)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAllBy)  #342 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def mergeAll(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_24]]) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #349 (line in Coconut source)
    """
    mergeAll :: Ord a => [[a]] -> [a]
    -- merges any number of lists, even infinitely many, if their first items
    --  are in order too
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(mergeAllBy)(_compare, xss)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAll)  #349 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def unionAllBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], Ordering], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_25]]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #358 (line in Coconut source)
    """
    unionAllBy :: (a -> a -> Ordering) -> [[a]] -> [a]
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(_all_by)(cmp, True, xss)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAllBy)  #358 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def unionAll(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_26]]) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #365 (line in Coconut source)
    """
    unionAll :: Ord a => [[a]] -> [a]
    -- the union of any number of lists whose first items are in order
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(unionAllBy)(_compare, xss)  #370 (line in Coconut source)


# Sorting (sort, sortBy, and sortOn are Data.List's):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionAll)  #365 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def sortOn_(func: _coconut.typing.Callable[[_coconut_typevar_A_27], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Sequence[_coconut_typevar_A_27]:  #376 (line in Coconut source)
    """
    sortOn' :: Ord b => (a -> b) -> [a] -> [a]
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(sortOn)(func, xs)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn_)  #376 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def nubBy(pred: _coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #383 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    -- leaves out each item that, with the last one kept, doesn't satisfy pred
    """  #387 (line in Coconut source)
    items = iter(xs)  #388 (line in Coconut source)

    def step(last: _Head) -> T.Any:  #390 (line in Coconut source)
        kept = _head((x for x in items if not last or pred(last[0], x)))  #391 (line in Coconut source)
        return (kept[0], kept) if kept else None  #392 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_Head": lambda: _Head, "T": lambda: T})  #390 (line in Coconut source)


    return _coconut_tail_call_of(_once)(unfold(step, ()))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #383 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> _coconut.typing.Iterable[_coconut_typevar_A_29]:  #397 (line in Coconut source)
    """
    nub :: Ord a => [a] -> [a]
    -- leaves out duplicates, in linear time, and anything out of order
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.lt), xs)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #397 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #405 (line in Coconut source)

def nubSortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_A_30], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> T.List[_coconut_typevar_A_30]:  #405 (line in Coconut source)
    """
    nubSortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #408 (line in Coconut source)
    return list(nubBy(lambda x, y: cmp(x, y) == lt, sorted(xs, key=_key_of(cmp))))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortBy)  #405 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def nubSort(xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> T.List[_coconut_typevar_A_31]:  #412 (line in Coconut source)
    """
    nubSort :: Ord a => [a] -> [a]
    -- sorts, leaving out duplicates
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(nubSortBy)(_compare, xs)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSort)  #412 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def nubSortOn(func: _coconut.typing.Callable[[_coconut_typevar_A_32], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> T.List[_coconut_typevar_A_32]:  #420 (line in Coconut source)
    """
    nubSortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(nubSortBy)(lambda x, y: compare(func(x), func(y)), xs)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortOn)  #420 (line in Coconut source)


nubSortOn_ = nubSortOn  #427 (line in Coconut source)


# Folds:


def _pairs(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #433 (line in Coconut source)
    return [plus(*pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, xs)]  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #433 (line in Coconut source)


if TYPE_CHECKING:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def foldt_(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], zero: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #437 (line in Coconut source)
        """
    foldt' :: (a -> a -> a) -> a -> [a] -> a
    -- folds a list as a balanced tree
    """  #437 (line in Coconut source)

        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #443 (line in Coconut source)
            return zero  #443 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 1:  #444 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            return x  #444 (line in Coconut source)
        return foldt_(plus, zero, _pairs(plus, xs))  #445 (line in Coconut source)


#: foldt :: (a -> a -> a) -> a -> [a] -> a
#: -- Haskell's goes on forever with an infinite list, giving items as it goes;
#: --  here the list has to end, so it's foldt'
else:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    @_coconut_match_params('0 plus, zero, xs', {"plus": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "zero": 'T.Any', "xs": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #441 (line in Coconut source)
    def foldt_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
        """
    foldt' :: (a -> a -> a) -> a -> [a] -> a
    -- folds a list as a balanced tree
    """  #437 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #437 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #437 (line in Coconut source)
        while True:  #437 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #437 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #437 (line in Coconut source)
            if not _coconut_match_check_0:  #443 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("zero" not in _coconut_match_kwargs):  #443 (line in Coconut source)
                    _coconut_match_set_name_zero = _coconut_match_args[1]  #443 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #443 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #443 (line in Coconut source)
                            _coconut_match_check_0 = True  #443 (line in Coconut source)
                if _coconut_match_check_0:  #443 (line in Coconut source)
                    zero = _coconut_match_set_name_zero  #443 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #443 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def foldt_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #443 (line in Coconut source)

                    return zero  #443 (line in Coconut source)

            if not _coconut_match_check_0:  #444 (line in Coconut source)
                if _coconut_match_args_len == 3:  #444 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2]  #444 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 1):  #444 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_0 = True  #444 (line in Coconut source)
                if _coconut_match_check_0:  #444 (line in Coconut source)
                    x = _coconut_match_set_name_x  #444 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #444 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def foldt_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                    return x  #444 (line in Coconut source)

            if not _coconut_match_check_0:  #445 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("plus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("zero" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #445 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("plus")  #445 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("zero")  #445 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #445 (line in Coconut source)
                    _coconut_match_set_name_plus = _coconut_match_temp_8  #445 (line in Coconut source)
                    _coconut_match_set_name_zero = _coconut_match_temp_9  #445 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_0 = True  #445 (line in Coconut source)
                if _coconut_match_check_0:  #445 (line in Coconut source)
                    plus = _coconut_match_set_name_plus  #445 (line in Coconut source)
                    zero = _coconut_match_set_name_zero  #445 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #445 (line in Coconut source)

                    try:  #445 (line in Coconut source)
                        _coconut_tre_check_0 = foldt_ is _coconut_recursive_func_3  #445 (line in Coconut source)
                    except _coconut.NameError:  #445 (line in Coconut source)
                        _coconut_tre_check_0 = False  #445 (line in Coconut source)
                    if _coconut_tre_check_0:  #445 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(plus, zero, _pairs(plus, xs))  #445 (line in Coconut source)
                        continue  #445 (line in Coconut source)
                    else:  #445 (line in Coconut source)
                        return _coconut_tail_call_of(foldt_)(plus, zero, _pairs(plus, xs))  #445 (line in Coconut source)







            if _coconut_match_check_0 is False:  #437 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def foldt_:', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)
            return None  #437 (line in Coconut source)

    _coconut_recursive_func_3 = foldt_  #437 (line in Coconut source)



foldt = foldt_  #451 (line in Coconut source)


__all__ = [  #454 (line in Coconut source)
    "memberBy",  #455 (line in Coconut source)
    "member",  #456 (line in Coconut source)
    "hasBy",  #457 (line in Coconut source)
    "has",  #458 (line in Coconut source)
    "isSortedBy",  #459 (line in Coconut source)
    "isSorted",  #460 (line in Coconut source)
    "unionBy",  #461 (line in Coconut source)
    "union",  #462 (line in Coconut source)
    "mergeBy",  #463 (line in Coconut source)
    "merge",  #464 (line in Coconut source)
    "isectBy",  #465 (line in Coconut source)
    "isect",  #466 (line in Coconut source)
    "minusBy",  #467 (line in Coconut source)
    "minus",  #468 (line in Coconut source)
    "minusBy_",  #469 (line in Coconut source)
    "minus_",  #470 (line in Coconut source)
    "xunionBy",  #471 (line in Coconut source)
    "xunion",  #472 (line in Coconut source)
    "subsetBy",  #473 (line in Coconut source)
    "subset",  #474 (line in Coconut source)
    "insertBagBy",  #475 (line in Coconut source)
    "insertBag",  #476 (line in Coconut source)
    "insertSetBy",  #477 (line in Coconut source)
    "insertSet",  #478 (line in Coconut source)
    "mergeAllBy",  #479 (line in Coconut source)
    "mergeAll",  #480 (line in Coconut source)
    "unionAllBy",  #481 (line in Coconut source)
    "unionAll",  #482 (line in Coconut source)
    "sortOn_",  #483 (line in Coconut source)
    "nubBy",  #484 (line in Coconut source)
    "nub",  #485 (line in Coconut source)
    "nubSortBy",  #486 (line in Coconut source)
    "nubSort",  #487 (line in Coconut source)
    "nubSortOn",  #488 (line in Coconut source)
    "nubSortOn_",  #489 (line in Coconut source)
    "foldt_",  #490 (line in Coconut source)
    "foldt",  #491 (line in Coconut source)
    "sort",  #492 (line in Coconut source)
    "sortBy",  #493 (line in Coconut source)
    "sortOn"]  #494 (line in Coconut source)
