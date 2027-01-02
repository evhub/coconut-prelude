#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2b4035d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/DelaunayTriangulation/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.DelaunayTriangulation.Types: triangulations of points, as the neighbors of
each one.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Ext import coreOf  #8 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #9 (line in Coconut source)
from prelude.Data.Geometry.Triangle import Triangle  #10 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    VertexID = _coconut.TypeAliasType("VertexID", 'int')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    VertexID = _coconut_type_alias('VertexID', 'int', _coconut.globals())  #13 (line in Coconut source)



_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Triangulation(_coconut.typing.Tuple['T.Mapping[T.Any, int]', 'T.Tuple[_coconut_typevar_P_0, ...]', 'T.Tuple[T.Tuple[int, ...], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #16 (line in Coconut source)
        __match_args__ = ('vertexIds', 'positions', 'neighbours')  #16 (line in Coconut source)
        def __new__(cls,  #16 (line in Coconut source)
            vertexIds: 'T.Mapping[T.Any, int]',  #17 (line in Coconut source)
            positions: 'T.Tuple[_coconut_typevar_P_0, ...]',  #18 (line in Coconut source)
            neighbours: 'T.Tuple[T.Tuple[int, ...], ...]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def vertexIds(self) -> 'T.Mapping[T.Any, int]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def positions(self) -> 'T.Tuple[_coconut_typevar_P_0, ...]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def neighbours(self) -> 'T.Tuple[T.Tuple[int, ...], ...]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Triangulation(_coconut.NamedTuple("Triangulation", [("vertexIds", 'T.Mapping[T.Any, int]'), ("positions", 'T.Tuple[_coconut_typevar_P_0, ...]'), ("neighbours", 'T.Tuple[T.Tuple[int, ...], ...]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class Triangulation(_coconut_data_fields_Triangulation[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #16 (line in Coconut source)
    """
    data Triangulation p r = Triangulation { _vertexIds :: Map (Point 2 r) VertexID, _positions :: Vector (Point 2 r :+ p), _neighbours :: Vector (CList VertexID) }
    -- the points from left to right, whose positions there are their numbers, and the
    -- numbers of each one's neighbors, in counterclockwise order
    """  #25 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('vertexIds', 'positions', 'neighbours')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        vertexIds: T.Mapping[T.Any, int]  #16 (line in Coconut source)
        positions: T.Tuple[_coconut_typevar_P_0, ...]  #16 (line in Coconut source)
        neighbours: T.Tuple[T.Tuple[int, ...], ...]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertexIds, positions, neighbours,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertexIds', 'positions', 'neighbours'))  #16 (line in Coconut source)

def edgesAsVertices(t: Triangulation[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #28 (line in Coconut source)
    """
    edgesAsVertices :: Triangulation p r -> [(VertexID, VertexID)]
    """  #31 (line in Coconut source)
    return [(i, j) for i, near in enumerate(t.neighbours) for j in near if i < j]  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgesAsVertices)  #28 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #35 (line in Coconut source)

def edgesAsPoints(t: Triangulation[_coconut_typevar_P_1]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_1, _coconut_typevar_P_1])]:  #35 (line in Coconut source)
    """
    edgesAsPoints :: Triangulation p r -> [(Point 2 r :+ p, Point 2 r :+ p)]
    """  #38 (line in Coconut source)
    return [(t.positions[i], t.positions[j]) for i, j in edgesAsVertices(t)]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgesAsPoints)  #35 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #42 (line in Coconut source)

def triangles(t: Triangulation[_coconut_typevar_P_2]) -> T.List[Triangle[_coconut_typevar_P_2]]:  #42 (line in Coconut source)
    """
    The triangles that a triangulation is made of, each counterclockwise from its leftmost
    point.
    """  #46 (line in Coconut source)
    return [  #47 (line in Coconut source)
        Triangle(t.positions[i], t.positions[j], t.positions[k])  #48 (line in Coconut source)
        for i, near in enumerate(t.neighbours)  #49 (line in Coconut source)
        for j, k in zip(near, (*near[1:], *near[:1]))  #50 (line in Coconut source)
        if i < j  #51 (line in Coconut source)
        and i < k  #52 (line in Coconut source)
        and turn(*(coreOf(t.positions[v]) for v in (i, j, k))) > 0  #53 (line in Coconut source)
        and j in t.neighbours[k]]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triangles)  #42 (line in Coconut source)


__all__ = [  #58 (line in Coconut source)
    "edgesAsPoints",  #59 (line in Coconut source)
    "edgesAsVertices",  #60 (line in Coconut source)
    "triangles",  #61 (line in Coconut source)
    "Triangulation",  #62 (line in Coconut source)
    "VertexID"]  #63 (line in Coconut source)
