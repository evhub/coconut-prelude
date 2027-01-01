#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5b71113

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/KdTree/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.KdTree.Static (the kdt package): points, in any number of dimensions,
that are kept so that the nearest ones to another can be found, or those in
some range, without looking at all of them.

    points = build(tuple, [(0, 0), (3, 4), (6, 1)])
    nearest(points, (2, 2))       # (3, 4)
    inRadius(points, 3, (2, 2))   # [(0, 0), (3, 4)]

See Data.KdMap.Static, which has a value with each point, for more. Import it
qualified.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.show import show  #16 (line in Coconut source)
import prelude.Data.KdMap.Static as _M  #17 (line in Coconut source)
from prelude.Data.KdMap.Static import PointAsListFn  #18 (line in Coconut source)
from prelude.Data.KdMap.Static import SquaredDistanceFn  #18 (line in Coconut source)
from prelude.Data.KdMap.Static import defaultSqrDist  #18 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_KdTree(_coconut.typing.Tuple['_M.KdMap[_coconut_typevar_P_0, None]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #21 (line in Coconut source)
        __match_args__ = ('points',)  #21 (line in Coconut source)
        def __new__(cls, points: '_M.KdMap[_coconut_typevar_P_0, None]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def points(self) -> '_M.KdMap[_coconut_typevar_P_0, None]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_KdTree(_coconut.NamedTuple("KdTree", [("points", '_M.KdMap[_coconut_typevar_P_0, None]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class KdTree(_coconut_data_fields_KdTree[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #21 (line in Coconut source)
    """
    newtype KdTree a p
    -- Foldable; it's a map from the points to nothing
    """  #25 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('points',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        points: _M.KdMap[_coconut_typevar_P_0, None]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __toList__(self) -> T.List[_coconut_typevar_P_0]:  #27 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self)  #27 (line in Coconut source)


    def __show__(self) -> str:  #29 (line in Coconut source)
        return f"KdTree {show(toList(self))}"  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points',))  #29 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #32 (line in Coconut source)

def emptyWithDist(  #32 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_1],  #33 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_1]  #34 (line in Coconut source)
    ) -> KdTree[_coconut_typevar_P_1]:  #35 (line in Coconut source)
    """
    emptyWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> KdTree a p
    """  #38 (line in Coconut source)
    return KdTree(_M.emptyWithDist(pointAsList, distSqr))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyWithDist)  #32 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #42 (line in Coconut source)

def empty(pointAsList: PointAsListFn[_coconut_typevar_P_2]) -> KdTree[_coconut_typevar_P_2]:  #42 (line in Coconut source)
    """
    empty :: Real a => PointAsListFn a p -> KdTree a p
    """  #45 (line in Coconut source)
    return KdTree(_M.empty(pointAsList))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #42 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #49 (line in Coconut source)

def singletonWithDist(  #49 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_3],  #50 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_3],  #51 (line in Coconut source)
    p:  #52 (line in Coconut source)
    _coconut_typevar_P_3) -> KdTree[_coconut_typevar_P_3]:  #53 (line in Coconut source)
    """
    singletonWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> p -> KdTree a p
    """  #56 (line in Coconut source)
    return KdTree(_M.singletonWithDist(pointAsList, distSqr, (p, None)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonWithDist)  #49 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #60 (line in Coconut source)

def singleton(pointAsList: PointAsListFn[_coconut_typevar_P_4], p: _coconut_typevar_P_4) -> KdTree[_coconut_typevar_P_4]:  #60 (line in Coconut source)
    """
    singleton :: Real a => PointAsListFn a p -> p -> KdTree a p
    """  #63 (line in Coconut source)
    return KdTree(_M.singleton(pointAsList, (p, None)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #60 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #67 (line in Coconut source)

def buildWithDist(  #67 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_5],  #68 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_5],  #69 (line in Coconut source)
    points: _coconut.typing.Iterable[_coconut_typevar_P_5]  #70 (line in Coconut source)
    ) -> KdTree[_coconut_typevar_P_5]:  #71 (line in Coconut source)
    """
    buildWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> [p] -> KdTree a p
    """  #74 (line in Coconut source)
    return KdTree(_M.buildWithDist(pointAsList, distSqr, [(p, None) for p in points]))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildWithDist)  #67 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #78 (line in Coconut source)

def build(pointAsList: PointAsListFn[_coconut_typevar_P_6], points: _coconut.typing.Iterable[_coconut_typevar_P_6]) -> KdTree[_coconut_typevar_P_6]:  #78 (line in Coconut source)
    """
    build :: Real a => PointAsListFn a p -> [p] -> KdTree a p
    """  #81 (line in Coconut source)
    return KdTree(_M.build(pointAsList, [(p, None) for p in points]))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #78 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #85 (line in Coconut source)

def insertUnbalanced(tree: KdTree[_coconut_typevar_P_7], p: _coconut_typevar_Q_0) -> KdTree[_coconut.Union[_coconut_typevar_P_7, _coconut_typevar_Q_0]]:  #85 (line in Coconut source)
    """
    insertUnbalanced :: Real a => KdTree a p -> p -> KdTree a p
    """  #88 (line in Coconut source)
    return KdTree(_M.insertUnbalanced(tree.points, p, None))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnbalanced)  #85 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #92 (line in Coconut source)

def batchInsertUnbalanced(tree: KdTree[_coconut_typevar_P_8], points: _coconut.typing.Iterable[_coconut_typevar_Q_1]) -> KdTree[_coconut.Union[_coconut_typevar_P_8, _coconut_typevar_Q_1]]:  #92 (line in Coconut source)
    """
    batchInsertUnbalanced :: Real a => KdTree a p -> [p] -> KdTree a p
    """  #95 (line in Coconut source)
    return KdTree(_M.batchInsertUnbalanced(tree.points, [(p, None) for p in points]))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(batchInsertUnbalanced)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def null(tree: KdTree[T.Any]) -> bool:  #99 (line in Coconut source)
    """
    null :: KdTree a p -> Bool
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_M.null)(tree.points)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #99 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #106 (line in Coconut source)

def nearest(tree: KdTree[_coconut_typevar_P_9], query: T.Any) -> _coconut_typevar_P_9:  #106 (line in Coconut source)
    """
    nearest :: Real a => KdTree a p -> p -> p
    -- an error if there are no points
    """  #110 (line in Coconut source)
    return _M.nearest(tree.points, query)[0]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearest)  #106 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #114 (line in Coconut source)

def kNearest(tree: KdTree[_coconut_typevar_P_10], k: int, query: T.Any) -> T.List[_coconut_typevar_P_10]:  #114 (line in Coconut source)
    """
    kNearest :: Real a => KdTree a p -> Int -> p -> [p]
    -- the k nearest ones, or all if there are fewer, the nearest first
    """  #118 (line in Coconut source)
    return [p for p, _ in _M.kNearest(tree.points, k, query)]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kNearest)  #114 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #122 (line in Coconut source)

def inRadius(tree: KdTree[_coconut_typevar_P_11], radius: T.Any, query: T.Any) -> T.List[_coconut_typevar_P_11]:  #122 (line in Coconut source)
    """
    inRadius :: Real a => KdTree a p -> a -> p -> [p]
    -- those that are at most that far away, in any order
    """  #126 (line in Coconut source)
    return [p for p, _ in _M.inRadius(tree.points, radius, query)]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRadius)  #122 (line in Coconut source)


_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #130 (line in Coconut source)

def inRange(tree: KdTree[_coconut_typevar_P_12], lowers: T.Any, uppers: T.Any) -> T.List[_coconut_typevar_P_12]:  #130 (line in Coconut source)
    """
    inRange :: Real a => KdTree a p -> p -> p -> [p]
    -- those between two corners of a box, with its sides, in any order
    """  #134 (line in Coconut source)
    return [p for p, _ in _M.inRange(tree.points, lowers, uppers)]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #130 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def toList(tree: KdTree[_coconut_typevar_P_13]) -> T.List[_coconut_typevar_P_13]:  #138 (line in Coconut source)
    """
    toList :: KdTree a p -> [p]
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_M.keys)(tree.points)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def size(tree: KdTree[T.Any]) -> int:  #145 (line in Coconut source)
    """
    size :: KdTree a p -> Int
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_M.size)(tree.points)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #145 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "PointAsListFn",  #153 (line in Coconut source)
    "SquaredDistanceFn",  #154 (line in Coconut source)
    "defaultSqrDist",  #155 (line in Coconut source)
    "KdTree",  #156 (line in Coconut source)
    "emptyWithDist",  #157 (line in Coconut source)
    "empty",  #158 (line in Coconut source)
    "singletonWithDist",  #159 (line in Coconut source)
    "singleton",  #160 (line in Coconut source)
    "buildWithDist",  #161 (line in Coconut source)
    "build",  #162 (line in Coconut source)
    "insertUnbalanced",  #163 (line in Coconut source)
    "batchInsertUnbalanced",  #164 (line in Coconut source)
    "null",  #165 (line in Coconut source)
    "nearest",  #166 (line in Coconut source)
    "kNearest",  #167 (line in Coconut source)
    "inRadius",  #168 (line in Coconut source)
    "inRange",  #169 (line in Coconut source)
    "toList",  #170 (line in Coconut source)
    "size"]  #171 (line in Coconut source)
