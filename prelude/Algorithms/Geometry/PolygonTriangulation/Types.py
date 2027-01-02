#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe00f07ec

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/PolygonTriangulation/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.PolygonTriangulation.Types: polygons, and how they're divided by diagonals.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.Data.Ext import coreOf  #8 (line in Coconut source)
from prelude.Data.Ext import Ext  #8 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #9 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #10 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import fromSegments  #11 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import PlanarSubdivision  #11 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import polygonFaceData  #11 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #16 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import polygonVertices  #16 (line in Coconut source)


@deriving(Ord, Read)  #19 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PolygonEdgeType'))  #20 (line in Coconut source)
class _coconut_union_PolygonEdgeType(_coconut.union_base):  #20 (line in Coconut source)
    """
    data PolygonEdgeType = Original | Diagonal
    """  #23 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Original], _coconut.typing.Type[Diagonal]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PolygonEdgeType]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Original', 'Diagonal')  #20 (line in Coconut source)
class Original(_coconut_union_PolygonEdgeType, _coconut.collections.namedtuple("Original", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Diagonal(_coconut_union_PolygonEdgeType, _coconut.collections.namedtuple("Diagonal", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)



if TYPE_CHECKING:  #20 (line in Coconut source)
    PolygonEdgeType: _coconut.typing.TypeAlias = Original | Diagonal  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_PolygonEdgeType.__union_variants__ = (Original, Diagonal)  #20 (line in Coconut source)
    _coconut_union_PolygonEdgeType.__union__ = _coconut_union_PolygonEdgeType  #20 (line in Coconut source)
    PolygonEdgeType = _coconut_union_PolygonEdgeType  #20 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    Triangulation = _coconut.TypeAliasType("Triangulation", 'PlanarSubdivision[_coconut_typevar_P_0, PolygonEdgeType, PointLocationResult]', type_params=(_coconut_typevar_P_0,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Triangulation = _coconut_type_alias('Triangulation', 'PlanarSubdivision[_coconut_typevar_P_0, PolygonEdgeType, PointLocationResult]', _coconut.globals(), None, None, (_coconut_typevar_P_0,))  #28 (line in Coconut source)



@_coconut_tco  #31 (line in Coconut source)
def constructSubdivision(  #31 (line in Coconut source)
    edges: _coconut.typing.Iterable[T.Any],  #32 (line in Coconut source)
    diagonals: _coconut.typing.Iterable[T.Any]  #33 (line in Coconut source)
    ) -> PlanarSubdivision[T.Any, PolygonEdgeType, PointLocationResult]:  #34 (line in Coconut source)
    """
    constructSubdivision :: (Fractional r, Ord r) => [LineSegment 2 p r] -> [LineSegment 2 p r] -> PlanarSubdivision s p PolygonEdgeType PolygonFaceData r
    -- from a polygon's edges, which have its inside to their left, and its diagonals
    """  #38 (line in Coconut source)
    sides = list(edges)  #39 (line in Coconut source)
    found: T.Any = fromSegments(  #40 (line in Coconut source)
        [*(Ext(s, Original()) for s in sides), *(Ext(s, Diagonal()) for s in diagonals)])  #41 (line in Coconut source)
    return _coconut_tail_call_of(found._replace)(  #43 (line in Coconut source)
        vertexData=tuple((extras[0] for extras in found.vertexData)),  #44 (line in Coconut source)
        faceData=polygonFaceData(len(sides), found))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructSubdivision)  #31 (line in Coconut source)


def chords(points: _coconut.typing.Sequence[T.Any], pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> T.List[T.Any]:  #49 (line in Coconut source)
    return [ClosedLineSegment(points[i], points[j]) for i, j in pairs]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chords)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def atPlaces(polygon: Polygon[T.Any]) -> T.Mapping[T.Any, T.Any]:  #54 (line in Coconut source)
    """
    A polygon's points, by their places, without what's extra about them.
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({coreOf(p): p for p in polygonVertices(polygon)})  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atPlaces)  #54 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "atPlaces",  #62 (line in Coconut source)
    "chords",  #63 (line in Coconut source)
    "constructSubdivision",  #64 (line in Coconut source)
    "Diagonal",  #65 (line in Coconut source)
    "Original",  #66 (line in Coconut source)
    "PolygonEdgeType",  #67 (line in Coconut source)
    "Triangulation"]  #68 (line in Coconut source)
