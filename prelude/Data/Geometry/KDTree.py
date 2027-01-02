#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc545be8c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/KDTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.KDTree: points, of any dimension, divided by one coordinate after another,
for finding those that are in a box.

    tree = buildKDTree([Point2(1, 1), Point2(2, 5), Point2(4, 2), Point2(6, 6)])
    searchKDTree(Box(Point2(0, 0), Point2(4, 4)), tree)
    # [Point2(1, 1), Point2(4, 2)]

It takes less space than prelude.Data.Geometry.RangeTree, but more time. To find what's next
to a point, use prelude.Data.KdTree.Static.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Data.Ext import coreOf  #15 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #16 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #16 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox  #16 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_KDTree(_coconut.typing.Tuple['Box', 'T.Tuple[_coconut_typevar_P_0, ...]', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
        __match_args__ = ('box', 'points', 'left', 'right')  #19 (line in Coconut source)
        def __new__(cls, box: 'Box', points: 'T.Tuple[_coconut_typevar_P_0, ...]', left: 'T.Any', right: 'T.Any'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def box(self) -> 'Box':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def points(self) -> 'T.Tuple[_coconut_typevar_P_0, ...]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def left(self) -> 'T.Any':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def right(self) -> 'T.Any':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_KDTree(_coconut.NamedTuple("KDTree", [("box", 'Box'), ("points", 'T.Tuple[_coconut_typevar_P_0, ...]'), ("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class KDTree(_coconut_data_fields_KDTree[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
    """
    data KDTree d p r = Empty | Tree (KDTree' d p r)
    -- points, which are divided into the lower and the upper half by one of their
    -- coordinates, and the smallest box around them. Haskell's Empty is None
    """  #24 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('box', 'points', 'left', 'right')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        box: Box  #19 (line in Coconut source)
        points: T.Tuple[_coconut_typevar_P_0, ...]  #19 (line in Coconut source)
        left: T.Any  #19 (line in Coconut source)
        right: T.Any  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (box, points, left, right,) = _coconut.data_field_getters(4)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('box', 'points', 'left', 'right'))  #19 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #27 (line in Coconut source)

def _built(axis: int, points: T.List[_coconut_typevar_P_1]) -> KDTree[_coconut_typevar_P_1]:  #27 (line in Coconut source)
    dimensions = len(coreOf(points[0])._coords())  #28 (line in Coconut source)
    ordered = sorted(points, key=(lambda p: coreOf(p)._coords()[axis]))  #29 (line in Coconut source)
    middle = len(ordered) // 2  #30 (line in Coconut source)
    half = lambda ps: _built((axis + 1) % dimensions, ps) if len(points) > 1 else None  #31 (line in Coconut source)
    return KDTree(  #32 (line in Coconut source)
        boundingBoxList([coreOf(p) for p in points]),  #33 (line in Coconut source)
        tuple(points),  #34 (line in Coconut source)
        half(ordered[:middle]),  #35 (line in Coconut source)
        half(ordered[middle:]))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #27 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def buildKDTree(points: _coconut.typing.Iterable[_coconut_typevar_P_2]) -> _coconut.typing.Optional[KDTree[_coconut_typevar_P_2]]:  #40 (line in Coconut source)
    """
    buildKDTree :: (Arity d, 1 <= d, Ord r) => [Point d r :+ p] -> KDTree d p r
    """  #43 (line in Coconut source)
    _coconut_where_given_0 = list(points)  #45 (line in Coconut source)


    if _coconut_where_given_0:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_built)(0, _coconut_where_given_0)  #44 (line in Coconut source)
    return None  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildKDTree)  #40 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #48 (line in Coconut source)

def reportSubTree(tree: _coconut.typing.Optional[KDTree[_coconut_typevar_P_3]]) -> T.List[_coconut_typevar_P_3]:  #48 (line in Coconut source)
    """
    reportSubTree :: KDTree' d p r -> NonEmpty (Point d r :+ p)
    -- all of the points
    """  #52 (line in Coconut source)
    return list(tree.points) if tree is not None else []  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportSubTree)  #48 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def searchKDTree(box: Box, tree: _coconut.typing.Optional[KDTree[_coconut_typevar_P_4]]) -> T.List[_coconut_typevar_P_4]:  #56 (line in Coconut source)
    """
    searchKDTree :: (Arity d, Ord r) => Box d q r -> KDTree d p r -> [Point d r :+ p]
    """  #59 (line in Coconut source)
    if tree is None:  #60 (line in Coconut source)
        return []  #61 (line in Coconut source)
    low, high = (coreOf(p)._coords() for p in tree.box)  #62 (line in Coconut source)
    isApart = any(  #63 (line in Coconut source)
        (b < c or d < a  #64 (line in Coconut source)
        for a, b, c, d in zip(  #65 (line in Coconut source)
            coreOf(box.minPoint)._coords(), coreOf(box.maxPoint)._coords(), low, high)))  #66 (line in Coconut source)
    if isApart:  #71 (line in Coconut source)
        return []  #71 (line in Coconut source)
    if tree.left is None or (inBox)(coreOf(tree.box.minPoint), box) and (inBox)(coreOf(tree.box.maxPoint), box):  #73 (line in Coconut source)
        return _coconut_tail_call_of(reportSubTree)(tree)  #72 (line in Coconut source)
    return [*searchKDTree(box, tree.left), *searchKDTree(box, tree.right)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchKDTree)  #56 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "buildKDTree",  #81 (line in Coconut source)
    "KDTree",  #82 (line in Coconut source)
    "reportSubTree",  #83 (line in Coconut source)
    "searchKDTree"]  #84 (line in Coconut source)
