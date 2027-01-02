#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46019cb0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Algorithms/Geometry/WSPD.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.WSPD: pairs of groups of points that are far apart compared to their
sizes, so that every two points are in exactly one of the pairs: a well separated pair
decomposition. There are only linearly many pairs, for any fixed separation.

    points = [Point2(0, 0), Point2(1, 0), Point2(20, 0), Point2(21, 0)]
    [
        (groupOf(a), groupOf(b))
        for a, b in wellSeparatedPairs(2, fairSplitTree(points))
        if len(groupOf(a)) > 1
    ]
    # [([Point2(0, 0), Point2(1, 0)], [Point2(20, 0), Point2(21, 0)])]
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.Data.Ext import coreOf  #17 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import centerPoint  #18 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #19 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #20 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #23 (line in Coconut source)
class _coconut_union_SplitTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_P_0]):  #23 (line in Coconut source)
    """
    type SplitTree d p r a = BinLeafTree (NodeData d r a) (Point d r :+ p)
    -- points, which are divided in the middle of where they're the widest
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SplitTree[_coconut.typing.Any]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SplitTree[_coconut.typing.Any]]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Single', 'Divided')  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SplitTree = _coconut.class_named(_coconut_py_str('SplitTree'))(_coconut_union_SplitTree)  #23 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.typing.Tuple['_coconut_typevar_P_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #28 (line in Coconut source)
        __match_args__ = ('point',)  #28 (line in Coconut source)
        def __new__(cls, point: '_coconut_typevar_P_0'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def point(self) -> '_coconut_typevar_P_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Single(_coconut.NamedTuple("Single", [("point", '_coconut_typevar_P_0')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Single(_coconut_union_SplitTree[_coconut_typevar_P_0], _coconut_data_fields_Single[_coconut_typevar_P_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('point',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        point: _coconut_typevar_P_0  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Divided(_coconut.typing.Tuple['T.Any', 'Box', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #29 (line in Coconut source)
        __match_args__ = ('left', 'box', 'right')  #29 (line in Coconut source)
        def __new__(cls, left: 'T.Any', box: 'Box', right: 'T.Any') -> 'Divided[_coconut.typing.Any]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def left(self) -> 'T.Any':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def box(self) -> 'Box':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def right(self) -> 'T.Any':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Divided(_coconut.NamedTuple("Divided", [("left", 'T.Any'), ("box", 'Box'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Divided(_coconut_union_SplitTree[_coconut_typevar_P_0], _coconut_data_fields_Divided[_coconut_typevar_P_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('left', 'box', 'right')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        left: T.Any  #29 (line in Coconut source)
        box: Box  #29 (line in Coconut source)
        right: T.Any  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, box, right,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'box', 'right'))  #29 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    SplitTree: _coconut.typing.TypeAlias = _coconut.typing.Union[Single[_coconut_typevar_P_0], Divided[_coconut_typevar_P_0]]  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_SplitTree.__union_variants__ = (Single, Divided)  #23 (line in Coconut source)
    _coconut_union_SplitTree.__union__ = _coconut_union_SplitTree  #23 (line in Coconut source)
    SplitTree = _coconut_union_SplitTree  #23 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    WSP = _coconut.TypeAliasType("WSP", '(_coconut.typing.Tuple[SplitTree[_coconut_typevar_P_1], SplitTree[_coconut_typevar_P_1]])', type_params=(_coconut_typevar_P_1,))  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    WSP = _coconut_type_alias('WSP', '(_coconut.typing.Tuple[SplitTree[_coconut_typevar_P_1], SplitTree[_coconut_typevar_P_1]])', _coconut.globals(), None, None, (_coconut_typevar_P_1,))  #32 (line in Coconut source)



_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #35 (line in Coconut source)

def fairSplitTree(points: _coconut.typing.Iterable[_coconut_typevar_P_2]) -> SplitTree[_coconut_typevar_P_2]:  #35 (line in Coconut source)
    """
    fairSplitTree :: (Fractional r, Ord r, Arity d, 1 <= d) => NonEmpty (Point d r :+ p) -> SplitTree d p r ()
    -- of at least one point, which all have to be different
    """  #39 (line in Coconut source)
    given = list(points)  #40 (line in Coconut source)
    if len(given) == 1:  #41 (line in Coconut source)
        return Single(given[0])  #42 (line in Coconut source)
    box = boundingBoxList(given)  #43 (line in Coconut source)
    low, high = box.minPoint._coords(), box.maxPoint._coords()  #44 (line in Coconut source)
    i = max(range(len(low)), key=(lambda k: high[k] - low[k]))  #45 (line in Coconut source)
    middle = quotient(low[i] + high[i], 2)  #46 (line in Coconut source)
    isLow = lambda p: coreOf(p)._coords()[i] <= middle  #47 (line in Coconut source)
    return Divided(  #48 (line in Coconut source)
        fairSplitTree([p for p in given if isLow(p)]),  #49 (line in Coconut source)
        box,  #50 (line in Coconut source)
        fairSplitTree([p for p in given if not isLow(p)]))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairSplitTree)  #35 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    _coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #55 (line in Coconut source)
    def groupOf(tree: SplitTree[_coconut_typevar_P_3]) -> T.List[_coconut_typevar_P_3]:  #55 (line in Coconut source)
        """The points of a tree."""  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(tree, Single) or _coconut.isinstance(tree, Divided):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #55 (line in Coconut source)
        if _coconut.isinstance(tree, Single):  #58 (line in Coconut source)
            p = tree.point  #58 (line in Coconut source)
            return [p,]  #58 (line in Coconut source)
        if _coconut.isinstance(tree, Divided):  #59 (line in Coconut source)
            left = tree.left  #59 (line in Coconut source)
            right = tree.right  #59 (line in Coconut source)
            return [*groupOf(left), *groupOf(right)]  #59 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_match_params('1 tree')  #55 (line in Coconut source)
    def groupOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """The points of a tree."""  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Single):  #58 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Single and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Single, 'Single', 1)  #58 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                p = _coconut_match_set_name_p  #58 (line in Coconut source)

                return [p,]  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Divided):  #59 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Divided and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, Divided, 'Divided', 3)  #59 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_3[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_3[2]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                left = _coconut_match_set_name_left  #59 (line in Coconut source)
                right = _coconut_match_set_name_right  #59 (line in Coconut source)

                return [*groupOf(left), *groupOf(right)]  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def groupOf[P]', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #62 (line in Coconut source)
    def _round(tree: SplitTree[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #62 (line in Coconut source)
        """The center of a group of points, and the square of a radius that's around them."""  #62 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #62 (line in Coconut source)
            if _coconut.isinstance(tree, Single) or _coconut.isinstance(tree, Divided):  #62 (line in Coconut source)
                pass  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #62 (line in Coconut source)
        if _coconut.isinstance(tree, Single):  #65 (line in Coconut source)
            p = tree.point  #65 (line in Coconut source)
            return (coreOf(p), 0)  #65 (line in Coconut source)
        if _coconut.isinstance(tree, Divided):  #66 (line in Coconut source)
            box = tree.box  #67 (line in Coconut source)
            return (centerPoint(box), quotient(squaredEuclideanDist(box.minPoint, box.maxPoint), 4))  #67 (line in Coconut source)


        raise _coconut.NotImplementedError  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'SplitTree[T.Any]', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #62 (line in Coconut source)
    def _round(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """The center of a group of points, and the square of a radius that's around them."""  #62 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Single):  #65 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Single and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Single, 'Single', 1)  #65 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_5[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                p = _coconut_match_set_name_p  #65 (line in Coconut source)

                return (coreOf(p), 0)  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Divided):  #66 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Divided and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Divided, 'Divided', 3)  #66 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_7[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                box = _coconut_match_set_name_box  #66 (line in Coconut source)

                return (centerPoint(box), quotient(squaredEuclideanDist(box.minPoint, box.maxPoint), 4))  #67 (line in Coconut source)



        if _coconut_match_check_1 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




def areWellSeparated(s: T.Any, a: SplitTree[T.Any], b: SplitTree[T.Any]) -> bool:  #71 (line in Coconut source)
    """
    areWellSeparated :: (Arity d, Arity (d + 1), Fractional r, Ord r) => r -> SplitTree d p r a -> SplitTree d p r a -> Bool
    -- whether the distance between two groups is at least s times the radius of both
    """  #75 (line in Coconut source)
    (p, r), (q, t) = _round(a), _round(b)  #76 (line in Coconut source)
    return squaredEuclideanDist(p, q) >= (s + 2)**2 * max(r, t)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(areWellSeparated)  #71 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def _pairs(s: T.Any, a: SplitTree[T.Any], b: SplitTree[T.Any]) -> T.List[WSP[T.Any]]:  #80 (line in Coconut source)
        """The pairs of groups with one point from each tree."""  #80 (line in Coconut source)

        _coconut_case_s_0 = s  #83 (line in Coconut source)
        if areWellSeparated(_coconut_case_s_0, a, b):  #83 (line in Coconut source)
            return [(a, b),]  #83 (line in Coconut source)
        _coconut_case_item_0 = a  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Divided)  #84 (line in Coconut source)
            _coconut_case_s_1 = s  #84 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_0.left  #84 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_0.right  #84 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_0  #84 (line in Coconut source)
            if _round(_coconut_case_a_0)[1] >= _round(b)[1]:  #84 (line in Coconut source)
                return [*_pairs(_coconut_case_s_1, _coconut_case_left_0, b), *_pairs(_coconut_case_s_1, _coconut_case_right_0, b)]  #85 (line in Coconut source)
        if _coconut.isinstance(b, Divided):  #87 (line in Coconut source)
            _coconut_case_left_1 = b.left  #87 (line in Coconut source)
            _coconut_case_right_1 = b.right  #87 (line in Coconut source)
            return [*_pairs(s, a, _coconut_case_left_1), *_pairs(s, a, _coconut_case_right_1)]  #87 (line in Coconut source)
        return [(a, b),]  #88 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_match_params('0 s, a, b', {"s": 'T.Any', "a": 'SplitTree[T.Any]', "b": 'SplitTree[T.Any]', "return": 'T.List[WSP[T.Any]]'})  #80 (line in Coconut source)
    def _pairs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """The pairs of groups with one point from each tree."""  #80 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_2:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #83 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #83 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #83 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_9  #83 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_10  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_2 = True  #83 (line in Coconut source)
            if _coconut_match_check_2:  #83 (line in Coconut source)
                s = _coconut_match_set_name_s  #83 (line in Coconut source)
                a = _coconut_match_set_name_a  #83 (line in Coconut source)
                b = _coconut_match_set_name_b  #83 (line in Coconut source)
                if areWellSeparated(s, a, b):  #83 (line in Coconut source)

                    return [(a, b),]  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_2 = False  #83 (line in Coconut source)

        if not _coconut_match_check_2:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #84 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #84 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Divided):  #84 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_11  #84 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_12  #84 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Divided and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, Divided, 'Divided', 3)  #84 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_13  #84 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_14[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_14[2]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                s = _coconut_match_set_name_s  #84 (line in Coconut source)
                a = _coconut_match_set_name_a  #84 (line in Coconut source)
                left = _coconut_match_set_name_left  #84 (line in Coconut source)
                right = _coconut_match_set_name_right  #84 (line in Coconut source)
                b = _coconut_match_set_name_b  #84 (line in Coconut source)
                if _round(a)[1] >= _round(b)[1]:  #84 (line in Coconut source)

                    return [*_pairs(s, left, b), *_pairs(s, right, b)]  #85 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_2 = False  #84 (line in Coconut source)

        if not _coconut_match_check_2:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("s" not in _coconut_match_kwargs) and ("a" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Divided):  #87 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Divided and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, Divided, 'Divided', 3)  #87 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_16[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_16[2]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                s = _coconut_match_set_name_s  #87 (line in Coconut source)
                a = _coconut_match_set_name_a  #87 (line in Coconut source)
                left = _coconut_match_set_name_left  #87 (line in Coconut source)
                right = _coconut_match_set_name_right  #87 (line in Coconut source)

                return [*_pairs(s, a, left), *_pairs(s, a, right)]  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #88 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #88 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_17  #88 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_18  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_2 = True  #88 (line in Coconut source)
            if _coconut_match_check_2:  #88 (line in Coconut source)
                a = _coconut_match_set_name_a  #88 (line in Coconut source)
                b = _coconut_match_set_name_b  #88 (line in Coconut source)

                return [(a, b),]  #88 (line in Coconut source)



        if _coconut_match_check_2 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pairs', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




if TYPE_CHECKING:  #91 (line in Coconut source)
    _coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #91 (line in Coconut source)
    def wellSeparatedPairs(s: T.Any, tree: SplitTree[_coconut_typevar_P_4]) -> T.List[WSP[_coconut_typevar_P_4]]:  #91 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #91 (line in Coconut source)
            if _coconut.isinstance(tree, Single) or _coconut.isinstance(tree, Divided):  #91 (line in Coconut source)
                pass  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #91 (line in Coconut source)
        if _coconut.isinstance(tree, Single):  #93 (line in Coconut source)
            """
        wellSeparatedPairs :: (Floating r, Ord r, Arity d, Arity (d + 1)) => r -> SplitTree d p r a -> [WSP d p r a]
        """  #96 (line in Coconut source)
            return []  #97 (line in Coconut source)
        if _coconut.isinstance(tree, Divided):  #98 (line in Coconut source)
            left = tree.left  #99 (line in Coconut source)
            right = tree.right  #99 (line in Coconut source)
            return [*wellSeparatedPairs(s, left),  #99 (line in Coconut source)
                *wellSeparatedPairs(s, right),  #100 (line in Coconut source)
                *_pairs(s, left, right)]  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_match_params('2 s, tree', {"s": 'T.Any'})  #91 (line in Coconut source)
    def wellSeparatedPairs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Single):  #93 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Single and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Single, 'Single', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)

                """
        wellSeparatedPairs :: (Floating r, Ord r, Arity d, Arity (d + 1)) => r -> SplitTree d p r a -> [WSP d p r a]
        """  #96 (line in Coconut source)
                return []  #97 (line in Coconut source)

        if not _coconut_match_check_3:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Divided):  #98 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Divided and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Divided, 'Divided', 3)  #98 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_22[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_22[2]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_3 = True  #98 (line in Coconut source)
            if _coconut_match_check_3:  #98 (line in Coconut source)
                s = _coconut_match_set_name_s  #98 (line in Coconut source)
                left = _coconut_match_set_name_left  #98 (line in Coconut source)
                right = _coconut_match_set_name_right  #98 (line in Coconut source)

                return [*wellSeparatedPairs(s, left),  #99 (line in Coconut source)
                    *wellSeparatedPairs(s, right),  #100 (line in Coconut source)
                    *_pairs(s, left, right)]  #101 (line in Coconut source)



        if _coconut_match_check_3 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def wellSeparatedPairs[P]', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




__all__ = [  #105 (line in Coconut source)
    "areWellSeparated",  #106 (line in Coconut source)
    "Divided",  #107 (line in Coconut source)
    "fairSplitTree",  #108 (line in Coconut source)
    "groupOf",  #109 (line in Coconut source)
    "Single",  #110 (line in Coconut source)
    "SplitTree",  #111 (line in Coconut source)
    "wellSeparatedPairs",  #112 (line in Coconut source)
    "WSP"]  #113 (line in Coconut source)
