#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc69f65f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Discrimination/Sorting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Discrimination.Sorting: sorting where only the different values are ever
compared with each other, and orders that are made from those of a type's parts.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.types import EQ  #9 (line in Coconut source)
from prelude.base.types import GT  #9 (line in Coconut source)
from prelude.base.types import LT  #9 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Ordering  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Data.Discrimination.Grouping import _collected  #10 (line in Coconut source)
from prelude.Data.Discrimination.Grouping import grouping  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Sort(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]], T.List[T.List[T.Any]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __match_args__ = ('runSort',)  #13 (line in Coconut source)
        def __new__(cls, runSort: '_coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]], T.List[T.List[T.Any]]]'):  #13 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def runSort(self) -> '_coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]], T.List[T.List[T.Any]]]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_Sort(_coconut.NamedTuple("Sort", [("runSort", '_coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]], T.List[T.List[T.Any]]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class Sort(_coconut_data_fields_Sort[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    newtype Sort a = Sort { runSort :: forall b. [(a,b)] -> [[b]] }
    -- an order: runSort puts the second elements in the order of the first
    --  ones, with those for equal ones together. It's Divisible and
    --  Decidable, and a Monoid (what the first one finds equal, the second
    --  one sorts).
    """  #20 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('runSort',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        runSort: _coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]], T.List[T.List[T.Any]]]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSort,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_0]) -> Sort[_coconut_typevar_B_0]:  #22 (line in Coconut source)
        return Sort(lambda xs: self.runSort([(func(key), x) for key, x in xs]))  #23 (line in Coconut source)


    @staticmethod  #25 (line in Coconut source)
    def __conquer__() -> Sort[T.Any]:  #26 (line in Coconut source)
        return Sort(lambda xs: _some([x for _, x in xs]))  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __divide__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], other: T.Any) -> Sort[T.Any]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(_then)(self, other, func)  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __lose__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sort[T.Any]:  #32 (line in Coconut source)
        return Sort(lambda xs: [[func(key),] for key, _ in xs])  #33 (line in Coconut source)


    def __choose__(  #35 (line in Coconut source)
        self,  #36 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #37 (line in Coconut source)
        other: T.Any  #38 (line in Coconut source)
        ) -> Sort[T.Any]:  #39 (line in Coconut source)
        return Sort(_coconut_partial(_choosing, self, other, func))  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __mappend__(self, other: Sort[T.Any]) -> Sort[_coconut_typevar_A_0]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #42 (line in Coconut source)
            self, other, lambda x: (x, x))  #43 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __mempty__() -> Sort[T.Any]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Sort.__conquer__)()  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSort',))  #47 (line in Coconut source)

def _some(xs: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #50 (line in Coconut source)
    return [xs,] if xs else []  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #50 (line in Coconut source)


def _then(  #53 (line in Coconut source)
    first: Sort[T.Any],  #54 (line in Coconut source)
    second: Sort[T.Any],  #55 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]  #56 (line in Coconut source)
    ) -> Sort[T.Any]:  #57 (line in Coconut source)
    def _coconut_where_split_0(key: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]):  #64 (line in Coconut source)
        one, two = func(key)  #65 (line in Coconut source)
        return (one, (two, x))  #66 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_split_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #64 (line in Coconut source)


    return (Sort(lambda xs: [  #58 (line in Coconut source)
            block  #59 (line in Coconut source)
            for rest in first.runSort([_coconut_where_split_0(key, x) for key, x in xs])  #60 (line in Coconut source)
            for block in second.runSort(rest)]))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #53 (line in Coconut source)


def _choosing(  #69 (line in Coconut source)
    on_left: Sort[T.Any],  #70 (line in Coconut source)
    on_right: Sort[T.Any],  #71 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #72 (line in Coconut source)
    xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]  #73 (line in Coconut source)
    ) -> T.List[T.List[T.Any]]:  #74 (line in Coconut source)
    chosen = [(func(key), x) for key, x in xs]  #75 (line in Coconut source)
    return (  #76 (line in Coconut source)
        on_left.runSort([(key.x, x) for key, x in chosen if (isinstance)(key, Left)])  #77 (line in Coconut source)
        + on_right.runSort([(key.x, x) for key, x in chosen if (isinstance)(key, Right)]))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choosing)  #69 (line in Coconut source)


def _sorted_blocks(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[T.List[T.Any]]:  #82 (line in Coconut source)
    keyed = list(xs)  #83 (line in Coconut source)
    # (the first key of each block stands for all of them)
    blocks = _collected([(grouping.getKey(key), (key, x)) for key, x in keyed]).values()  #85 (line in Coconut source)
    return [[x for _, x in block] for block in sorted(blocks, key=((lambda _coconut_obj: _coconut_obj[0][0]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (0)))))]  #86 (line in Coconut source)


#: sorting :: Sorting a => Sort a
#: -- for any values with <
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_blocks)  #82 (line in Coconut source)


sorting: Sort[T.Any] = Sort(_sorted_blocks)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


def sortingNat(n: int) -> Sort[int]:  #94 (line in Coconut source)
    """
    sortingNat :: Int -> Sort Int
    -- numbers from 0 to n, with a bucket for each and no comparisons
    """  #98 (line in Coconut source)
    return Sort(_coconut_partial(_in_buckets, n))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingNat)  #94 (line in Coconut source)


def _in_buckets(n: int, xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]) -> T.List[T.List[T.Any]]:  #102 (line in Coconut source)
    found = _collected(list(xs))  #103 (line in Coconut source)
    return [found[i] for i in range(n + 1) if i in found]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_buckets)  #102 (line in Coconut source)


def sortingBag(order: Sort[T.Any]) -> Sort[T.Any]:  #107 (line in Coconut source)
    """
    sortingBag :: Foldable f => Sort k -> Sort (f k)
    -- collections by what's in them, in any order: [1, 2, 1] and [2, 1, 1]
    --  are equal
    """  #112 (line in Coconut source)
    return Sort(_coconut_partial(_by_contents, order, ident))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingBag)  #107 (line in Coconut source)


def sortingSet(order: Sort[T.Any]) -> Sort[T.Any]:  #116 (line in Coconut source)
    """
    sortingSet :: Foldable f => Sort k -> Sort (f k)
    -- collections by what's in them, in any order and any number of times
    """  #120 (line in Coconut source)
    return Sort(_coconut_partial(_by_contents, order, dict.fromkeys))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingSet)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _by_contents(  #124 (line in Coconut source)
    order: Sort[T.Any],  #125 (line in Coconut source)
    chosen: _coconut.typing.Callable[[_coconut.typing.Iterable[int]], _coconut.typing.Iterable[int]],  #126 (line in Coconut source)
    xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]  #127 (line in Coconut source)
    ) -> T.List[T.List[T.Any]]:  #128 (line in Coconut source)
    keyed = list(xs)  #129 (line in Coconut source)
    # (every element of all the collections is sorted at once, and then each
    #  collection is the places of its elements)
    blocks = order.runSort([  #132 (line in Coconut source)
        (element, i) for i, (key, _) in enumerate(keyed) for element in toList(key)])  #133 (line in Coconut source)
    places = _collected(  #135 (line in Coconut source)
        [(i, place) for place, block in enumerate(blocks) for i in block])  #136 (line in Coconut source)
    return _coconut_tail_call_of(sorting.runSort)([  #138 (line in Coconut source)
        (tuple(chosen(places.get(i, []))), x) for i, (_, x) in enumerate(keyed)])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_contents)  #124 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #143 (line in Coconut source)

def desc(order: Sort[_coconut_typevar_A_1]) -> Sort[_coconut_typevar_A_1]:  #143 (line in Coconut source)
    """desc :: Sort a -> Sort a -- the other way around, though what's equal stays in order"""  #144 (line in Coconut source)
    return Sort(lambda xs: order.runSort(xs)[::-1])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #143 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def sortingCompare(x: T.Any, y: T.Any) -> Ordering:  #148 (line in Coconut source)
    """sortingCompare :: Sorting a => a -> a -> Ordering"""  #149 (line in Coconut source)
    first = sorting.runSort([(x, LT()), (y, GT())])[0]  #150 (line in Coconut source)
    if len(first) == 1:  #151 (line in Coconut source)
        return first[0]  #151 (line in Coconut source)
    return _coconut_tail_call_of(EQ)()  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingCompare)  #148 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #154 (line in Coconut source)
    """sort :: Sorting a => [a] -> [a]"""  #155 (line in Coconut source)
    return _coconut_tail_call_of(sortWith)(ident, xs)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #154 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #159 (line in Coconut source)

def sortWith(func: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #159 (line in Coconut source)
    """sortWith :: Sorting b => (a -> b) -> [a] -> [a]"""  #160 (line in Coconut source)
    return [x for block in sorting.runSort([(func(x), x) for x in xs]) for x in block]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #159 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def toMap(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #164 (line in Coconut source)
    """toMap :: Sorting k => [(k, v)] -> Map k v -- the last value for each key"""  #165 (line in Coconut source)
    return _coconut_tail_call_of(toMapWith)(lambda new, _: new, xs)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #164 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def toMapWith(func: _coconut.typing.Callable[[_coconut_typevar_V_1, _coconut_typevar_V_1], _coconut_typevar_V_1], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #169 (line in Coconut source)
    """
    toMapWith :: Sorting k => (v -> v -> v) -> [(k, v)] -> Map k v
    -- func gets the later value first, as in Data.Map's fromListWith
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(toMapWithKey)(lambda _, new, old: func(new, old), xs)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMapWith)  #169 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def toMapWithKey(func: _coconut.typing.Callable[[_coconut_typevar_K_2, _coconut_typevar_V_2, _coconut_typevar_V_2], _coconut_typevar_V_2], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_2, _coconut_typevar_V_2])]) -> T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #177 (line in Coconut source)
    """toMapWithKey :: Sorting k => (k -> v -> v -> v) -> [(k, v)] -> Map k v"""  #178 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #179 (line in Coconut source)
        ((key, reduce(lambda old, new: func(key, new, old), [x for _, x in block]))  #180 (line in Coconut source)
        for block in sorting.runSort([(kv[0], kv) for kv in xs])  #181 (line in Coconut source)
        for key in [block[0][0],]))  #182 (line in Coconut source)


#: toIntMap :: [(Int, v)] -> IntMap v
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMapWithKey)  #177 (line in Coconut source)


toIntMap = toMap  #187 (line in Coconut source)

#: toIntMapWith :: (v -> v -> v) -> [(Int, v)] -> IntMap v
toIntMapWith = toMapWith  #190 (line in Coconut source)

#: toIntMapWithKey :: (Int -> v -> v -> v) -> [(Int, v)] -> IntMap v
toIntMapWithKey = toMapWithKey  #193 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #196 (line in Coconut source)

def toSet(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.FrozenSet[_coconut_typevar_A_4]:  #196 (line in Coconut source)
    """toSet :: Sorting k => [k] -> Set k"""  #197 (line in Coconut source)
    return frozenset(xs)  #198 (line in Coconut source)


#: toIntSet :: [Int] -> IntSet
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSet)  #196 (line in Coconut source)


toIntSet: _coconut.typing.Callable[[_coconut.typing.Iterable[int]], T.FrozenSet[int]] = toSet  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


__all__ = [  #205 (line in Coconut source)
    "Sort",  #206 (line in Coconut source)
    "sorting",  #207 (line in Coconut source)
    "sort",  #208 (line in Coconut source)
    "sortWith",  #209 (line in Coconut source)
    "desc",  #210 (line in Coconut source)
    "sortingCompare",  #211 (line in Coconut source)
    "toMap",  #212 (line in Coconut source)
    "toMapWith",  #213 (line in Coconut source)
    "toMapWithKey",  #214 (line in Coconut source)
    "toIntMap",  #215 (line in Coconut source)
    "toIntMapWith",  #216 (line in Coconut source)
    "toIntMapWithKey",  #217 (line in Coconut source)
    "toSet",  #218 (line in Coconut source)
    "toIntSet",  #219 (line in Coconut source)
    "sortingNat",  #220 (line in Coconut source)
    "sortingBag",  #221 (line in Coconut source)
    "sortingSet"]  #222 (line in Coconut source)
