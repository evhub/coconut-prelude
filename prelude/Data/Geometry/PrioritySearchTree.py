#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed32c200

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/PrioritySearchTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.PrioritySearchTree: points, for finding those that are between two lines
that go up, and above another one.

    tree = createTree([Point2(1, 1), Point2(2, 5), Point2(4, 2), Point2(6, 6)])
    queryRange(ClosedRange(1, 4), 2, tree) |> sorted
    # [Point2(2, 5), Point2(4, 2)]

That takes time in O(log n) and for each point that's found, as each part of the tree knows
its highest point. Import this module qualified.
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
from prelude.Data.Range import inRange  #16 (line in Coconut source)
from prelude.Data.Range import Range  #16 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_PrioritySearchTree(_coconut.typing.Tuple['_coconut_typevar_P_0', 'T.Any', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
        __match_args__ = ('highest', 'split', 'left', 'right')  #19 (line in Coconut source)
        def __new__(cls, highest: '_coconut_typevar_P_0', split: 'T.Any', left: 'T.Any', right: 'T.Any'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def highest(self) -> '_coconut_typevar_P_0':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def split(self) -> 'T.Any':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def left(self) -> 'T.Any':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def right(self) -> 'T.Any':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_PrioritySearchTree(_coconut.NamedTuple("PrioritySearchTree", [("highest", '_coconut_typevar_P_0'), ("split", 'T.Any'), ("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class PrioritySearchTree(_coconut_data_fields_PrioritySearchTree[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #19 (line in Coconut source)
    """
    newtype PrioritySearchTree p r
    -- the highest one of some points, and the others: those whose x is at most that of the
    -- split, and those that are to the right of it
    """  #24 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('highest', 'split', 'left', 'right')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        highest: _coconut_typevar_P_0  #19 (line in Coconut source)
        split: T.Any  #19 (line in Coconut source)
        left: T.Any  #19 (line in Coconut source)
        right: T.Any  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (highest, split, left, right,) = _coconut.data_field_getters(4)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('highest', 'split', 'left', 'right'))  #19 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #30 (line in Coconut source)
def createTree(points: _coconut.typing.Iterable[_coconut_typevar_P_1]) -> _coconut.typing.Optional[PrioritySearchTree[_coconut_typevar_P_1]]:  #27 (line in Coconut source)
    """
    createTree :: Ord r => NonEmpty (Point 2 r :+ p) -> PrioritySearchTree p r
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(_created)(sorted(points, key=(lambda p: coreOf(p).x)))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTree)  #27 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #34 (line in Coconut source)

def _created(points: T.List[_coconut_typevar_P_2]) -> _coconut.typing.Optional[PrioritySearchTree[_coconut_typevar_P_2]]:  #34 (line in Coconut source)
    """A tree of points that are in order from left to right."""  #35 (line in Coconut source)
    if not points:  #36 (line in Coconut source)
        return None  #37 (line in Coconut source)
    k = max(range(len(points)), key=(lambda i: coreOf(points[i]).y))  #38 (line in Coconut source)
    others = [*points[:k], *points[k + 1:]]  #39 (line in Coconut source)
    split = coreOf((others or points)[(len(others) - 1) // 2 if others else 0]).x  #40 (line in Coconut source)
    n = len([*takewhile(lambda p: coreOf(p).x <= split, others),])  #41 (line in Coconut source)
    return PrioritySearchTree(  #42 (line in Coconut source)
        points[k], split, _created(others[:n]), _created(others[n:]))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_created)  #34 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def insert(p: _coconut_typevar_P_3, tree: _coconut.typing.Optional[PrioritySearchTree[_coconut_typevar_P_3]]) -> PrioritySearchTree[_coconut_typevar_P_3]:  #47 (line in Coconut source)
    """
    insert :: Ord r => (Point 2 r :+ p) -> PrioritySearchTree p r -> PrioritySearchTree p r
    """  #50 (line in Coconut source)
    if tree is None:  #51 (line in Coconut source)
        return PrioritySearchTree(p, coreOf(p).x, None, None)  #52 (line in Coconut source)
    high, low = (  #53 (line in Coconut source)
        (p, tree.highest) if coreOf(p).y > coreOf(tree.highest).y else (tree.highest, p))  #54 (line in Coconut source)
    if coreOf(low).x <= tree.split:  #58 (line in Coconut source)
        return _coconut_tail_call_of(tree._replace)(highest=high, left=insert(low, tree.left))  #57 (line in Coconut source)
    return _coconut_tail_call_of(tree._replace)(highest=high, right=insert(low, tree.right))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #47 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #63 (line in Coconut source)

def queryRange(  #63 (line in Coconut source)
    xs: Range[T.Any],  #64 (line in Coconut source)
    y: T.Any,  #65 (line in Coconut source)
    tree: _coconut.typing.Optional[PrioritySearchTree[_coconut_typevar_P_4]]  #66 (line in Coconut source)
    ) -> T.List[_coconut_typevar_P_4]:  #67 (line in Coconut source)
    """
    queryRange :: Ord r => (Range r, r) -> PrioritySearchTree p r -> [Point 2 r :+ p]
    -- the points whose x is in a range, and whose y is at least some number
    """  #71 (line in Coconut source)
    return ([]  #72 (line in Coconut source)
        if tree is None or coreOf(tree.highest).y < y  #74 (line in Coconut source)
        else [  #75 (line in Coconut source)
            *([tree.highest,] if (inRange)(coreOf(tree.highest).x, xs) else []),  #76 (line in Coconut source)
            *(queryRange(xs, y, tree.left) if xs.lower.x <= tree.split else []),  #77 (line in Coconut source)
            *(queryRange(xs, y, tree.right) if xs.upper.x > tree.split else [])])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryRange)  #63 (line in Coconut source)


__all__ = [  #83 (line in Coconut source)
    "createTree",  #84 (line in Coconut source)
    "insert",  #85 (line in Coconut source)
    "PrioritySearchTree",  #86 (line in Coconut source)
    "queryRange"]  #87 (line in Coconut source)
