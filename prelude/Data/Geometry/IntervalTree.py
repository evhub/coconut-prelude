#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b9fad17

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/IntervalTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.IntervalTree: intervals, for finding those that a number is in.

    meetings = [Ext(ClosedRange(9, 11), "plan"), Ext(ClosedRange(10, 12), "review")]
    search(10, fromIntervals(meetings)) |> map$(.extra) |> sorted
    # ['plan', 'review']
    search(12, fromIntervals(meetings)) |> map$(.extra) |> list
    # ['review']

The intervals are ranges, which can have something extra, and which can also be open at
their ends. Import this module qualified.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Data.Ext import coreOf  #16 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #17 (line in Coconut source)
from prelude.Data.Range import inRange  #18 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  # IntervalTree[I]?  #21 (line in Coconut source)
if TYPE_CHECKING:  # IntervalTree[I]?  #21 (line in Coconut source)
    class _coconut_data_fields_IntervalTree(_coconut.typing.Tuple['T.Any', 'T.Tuple[_coconut_typevar_I_0, ...]', 'T.Tuple[_coconut_typevar_I_0, ...]', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0]):  # IntervalTree[I]?  #21 (line in Coconut source)
        __match_args__ = ('split', 'byLower', 'byUpper', 'left', 'right')  # IntervalTree[I]?  #21 (line in Coconut source)
        def __new__(cls,  #21 (line in Coconut source)
            split: 'T.Any',  #22 (line in Coconut source)
            byLower: 'T.Tuple[_coconut_typevar_I_0, ...]',  #23 (line in Coconut source)
            byUpper: 'T.Tuple[_coconut_typevar_I_0, ...]',  #24 (line in Coconut source)
            left: 'T.Any',  # IntervalTree[I]?  #25 (line in Coconut source)
            right: 'T.Any'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  # IntervalTree[I]?  #21 (line in Coconut source)
        @_coconut.property  # IntervalTree[I]?  #21 (line in Coconut source)
        def split(self) -> 'T.Any':  # IntervalTree[I]?  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  # IntervalTree[I]?  #21 (line in Coconut source)
        @_coconut.property  # IntervalTree[I]?  #21 (line in Coconut source)
        def byLower(self) -> 'T.Tuple[_coconut_typevar_I_0, ...]':  # IntervalTree[I]?  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  # IntervalTree[I]?  #21 (line in Coconut source)
        @_coconut.property  # IntervalTree[I]?  #21 (line in Coconut source)
        def byUpper(self) -> 'T.Tuple[_coconut_typevar_I_0, ...]':  # IntervalTree[I]?  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  # IntervalTree[I]?  #21 (line in Coconut source)
        @_coconut.property  # IntervalTree[I]?  #21 (line in Coconut source)
        def left(self) -> 'T.Any':  # IntervalTree[I]?  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  # IntervalTree[I]?  #21 (line in Coconut source)
        @_coconut.property  # IntervalTree[I]?  #21 (line in Coconut source)
        def right(self) -> 'T.Any':  # IntervalTree[I]?  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  # IntervalTree[I]?  #21 (line in Coconut source)
else:  # IntervalTree[I]?  #21 (line in Coconut source)
    class _coconut_data_fields_IntervalTree(_coconut.NamedTuple("IntervalTree", [("split", 'T.Any'), ("byLower", 'T.Tuple[_coconut_typevar_I_0, ...]'), ("byUpper", 'T.Tuple[_coconut_typevar_I_0, ...]'), ("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0]):  # IntervalTree[I]?  #21 (line in Coconut source)
        __slots__ = ()  # IntervalTree[I]?  #21 (line in Coconut source)
class IntervalTree(_coconut_data_fields_IntervalTree[_coconut_typevar_I_0], _coconut.typing.Generic[_coconut_typevar_I_0]):  # IntervalTree[I]?  #21 (line in Coconut source)
    """
    data IntervalTree i r
    -- the intervals that a number is in, in the order of their ends, and trees of those
    -- that are all below the number, and above it
    """  #32 (line in Coconut source)


    __slots__ = ()  # IntervalTree[I]?  #21 (line in Coconut source)
    _coconut_is_data = True  # IntervalTree[I]?  #21 (line in Coconut source)
    __match_args__ = ('split', 'byLower', 'byUpper', 'left', 'right')  # IntervalTree[I]?  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # IntervalTree[I]?  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # IntervalTree[I]?  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # IntervalTree[I]?  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # IntervalTree[I]?  #21 (line in Coconut source)
    def __eq__(self, other):  # IntervalTree[I]?  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # IntervalTree[I]?  #21 (line in Coconut source)
    def __hash__(self):  # IntervalTree[I]?  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # IntervalTree[I]?  #21 (line in Coconut source)
    if not TYPE_CHECKING:  # IntervalTree[I]?  #21 (line in Coconut source)
        split: T.Any  # IntervalTree[I]?  #21 (line in Coconut source)
        byLower: T.Tuple[_coconut_typevar_I_0, ...]  # IntervalTree[I]?  #21 (line in Coconut source)
        byUpper: T.Tuple[_coconut_typevar_I_0, ...]  # IntervalTree[I]?  #21 (line in Coconut source)
        left: T.Any  # IntervalTree[I]?  #21 (line in Coconut source)
        right: T.Any  # IntervalTree[I]?  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # IntervalTree[I]?  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # IntervalTree[I]?  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # IntervalTree[I]?  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # IntervalTree[I]?  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # IntervalTree[I]?  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  # IntervalTree[I]?  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (split, byLower, byUpper, left, right,) = _coconut.data_field_getters(5)  # IntervalTree[I]?  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # IntervalTree[I]?  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('split', 'byLower', 'byUpper', 'left', 'right'))  # IntervalTree[I]?  #21 (line in Coconut source)

def _lower(i: T.Any) -> T.Any:  #35 (line in Coconut source)
    return coreOf(i).lower.x  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower)  #35 (line in Coconut source)


def _upper(i: T.Any) -> T.Any:  #38 (line in Coconut source)
    return coreOf(i).upper.x  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upper)  #38 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #41 (line in Coconut source)

def _node(  #41 (line in Coconut source)
    split: T.Any,  #42 (line in Coconut source)
    intervals: T.List[_coconut_typevar_I_1],  #43 (line in Coconut source)
    left: T.Any,  #44 (line in Coconut source)
    right: T.Any) -> IntervalTree[_coconut_typevar_I_1]:  #45 (line in Coconut source)
    return IntervalTree(  #46 (line in Coconut source)
        split,  #47 (line in Coconut source)
        tuple(sorted(intervals, key=_lower)),  #48 (line in Coconut source)
        tuple(sorted(intervals, key=_upper)),  #49 (line in Coconut source)
        left,  #50 (line in Coconut source)
        right)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #41 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def createTree(ends: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Optional[IntervalTree[T.Any]]:  #55 (line in Coconut source)
    """
    createTree :: Ord r => [r] -> IntervalTree i r
    -- a balanced tree without any intervals, for those that will start and end at some
    -- numbers
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_created)(sorted(set(ends)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTree)  #55 (line in Coconut source)


def _created(ends: T.List[T.Any]) -> _coconut.typing.Optional[IntervalTree[T.Any]]:  #64 (line in Coconut source)
    middle = len(ends) // 2  #65 (line in Coconut source)
    return (  #66 (line in Coconut source)
        IntervalTree(  #67 (line in Coconut source)
            ends[middle], (), (), _created(ends[:middle]), _created(ends[middle + 1:]))  #68 (line in Coconut source)
        if ends  #70 (line in Coconut source)
        else None)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_created)  #64 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def fromIntervals(intervals: _coconut.typing.Iterable[_coconut_typevar_I_2]) -> _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_2]]:  #75 (line in Coconut source)
    """
    fromIntervals :: (Ord r, IntervalLike i, NumType i ~ r) => [i] -> IntervalTree i r
    """  #78 (line in Coconut source)
    given = list(intervals)  #79 (line in Coconut source)
    if not given:  #80 (line in Coconut source)
        return None  #81 (line in Coconut source)
    ends = sorted((x for i in given for x in (_lower(i), _upper(i))))  #82 (line in Coconut source)
    split = ends[len(ends) // 2]  #83 (line in Coconut source)
    return _coconut_tail_call_of(_node)(  #84 (line in Coconut source)
        split,  #85 (line in Coconut source)
        [i for i in given if _lower(i) <= split <= _upper(i)],  #86 (line in Coconut source)
        fromIntervals((i for i in given if _upper(i) < split)),  #87 (line in Coconut source)
        fromIntervals((i for i in given if _lower(i) > split)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntervals)  #75 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #92 (line in Coconut source)

def toList(tree: _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_3]]) -> T.List[_coconut_typevar_I_3]:  #92 (line in Coconut source)
    """
    toList :: IntervalTree i r -> [i]
    """  #95 (line in Coconut source)
    return [*toList(tree.left), *tree.byLower, *toList(tree.right)] if tree is not None else []  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #92 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #99 (line in Coconut source)

def search(x: T.Any, tree: _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_4]]) -> T.List[_coconut_typevar_I_4]:  #99 (line in Coconut source)
    """
    search :: Ord r => r -> IntervalTree i r -> [i]
    -- every interval that a number is in, in time in O(log n) and for each that's found
    """  #103 (line in Coconut source)
    if tree is None:  #104 (line in Coconut source)
        return []  #105 (line in Coconut source)
    here, below = (  #106 (line in Coconut source)
        (tree.byLower[:firstWhere(lambda i: _lower(i) > x, tree.byLower)], tree.left)  #107 (line in Coconut source)
        if x < tree.split  #108 (line in Coconut source)
        else (tree.byUpper[firstWhere(lambda i: _upper(i) >= x, tree.byUpper):], tree.right))  #109 (line in Coconut source)
    return [  #111 (line in Coconut source)
        *(i for i in here if (inRange)(x, coreOf(i))),  #112 (line in Coconut source)
        *([] if x == tree.split else search(x, below))]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #99 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def stab(x: T.Any, tree: _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_5]]) -> T.List[_coconut_typevar_I_5]:  #117 (line in Coconut source)
    """
    stab :: Ord r => r -> IntervalTree i r -> [i]
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(search)(x, tree)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stab)  #117 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def insert(i: _coconut_typevar_I_6, tree: _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_6]]) -> IntervalTree[_coconut_typevar_I_6]:  #124 (line in Coconut source)
    """
    insert :: (Ord r, IntervalLike i, NumType i ~ r) => i -> IntervalTree i r -> IntervalTree i r
    -- which keeps a tree balanced only if it was made for the interval's ends
    """  #128 (line in Coconut source)
    if tree is None:  #129 (line in Coconut source)
        return IntervalTree(_lower(i), (i,), (i,), None, None)  #130 (line in Coconut source)
    if _upper(i) < tree.split:  #131 (line in Coconut source)
        return _coconut_tail_call_of(tree._replace)(left=insert(i, tree.left))  #132 (line in Coconut source)
    if _lower(i) > tree.split:  #133 (line in Coconut source)
        return _coconut_tail_call_of(tree._replace)(right=insert(i, tree.right))  #134 (line in Coconut source)
    at = firstWhere(lambda j: _lower(j) > _lower(i), tree.byLower)  #135 (line in Coconut source)
    to = firstWhere(lambda j: _upper(j) > _upper(i), tree.byUpper)  #136 (line in Coconut source)
    return _coconut_tail_call_of(tree._replace)(  #137 (line in Coconut source)
        byLower=(*tree.byLower[:at], i, *tree.byLower[at:]),  #138 (line in Coconut source)
        byUpper=(*tree.byUpper[:to], i, *tree.byUpper[to:]))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #124 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def delete(i: _coconut_typevar_I_7, tree: _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_7]]) -> _coconut.typing.Optional[IntervalTree[_coconut_typevar_I_7]]:  #143 (line in Coconut source)
    """
    delete :: (Ord r, IntervalLike i, NumType i ~ r, Eq i) => i -> IntervalTree i r -> IntervalTree i r
    """  #146 (line in Coconut source)
    if tree is None:  #149 (line in Coconut source)
        return None  #147 (line in Coconut source)
    if _upper(i) < tree.split:  #151 (line in Coconut source)
        return _coconut_tail_call_of(tree._replace)(left=delete(i, tree.left))  #150 (line in Coconut source)
    if _lower(i) > tree.split:  #153 (line in Coconut source)
        return _coconut_tail_call_of(tree._replace)(right=delete(i, tree.right))  #152 (line in Coconut source)
    return _coconut_tail_call_of(tree._replace)(  #154 (line in Coconut source)
            byLower=_without(i, tree.byLower), byUpper=_without(i, tree.byUpper))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #143 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #160 (line in Coconut source)

def _without(i: _coconut_typevar_I_8, xs: T.Tuple[_coconut_typevar_I_8, ...]) -> T.Tuple[_coconut_typevar_I_8, ...]:  #160 (line in Coconut source)
    return ((*xs[:(k := xs.index(i))], *xs[k + 1:]) if i in xs else xs)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #160 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "createTree",  #166 (line in Coconut source)
    "delete",  #167 (line in Coconut source)
    "fromIntervals",  #168 (line in Coconut source)
    "insert",  #169 (line in Coconut source)
    "IntervalTree",  #170 (line in Coconut source)
    "search",  #171 (line in Coconut source)
    "stab",  #172 (line in Coconut source)
    "toList"]  #173 (line in Coconut source)
