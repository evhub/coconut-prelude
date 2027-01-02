#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x801f414b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/PolygonTriangulation/MakeMonotone.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.PolygonTriangulation.MakeMonotone: dividing a polygon, which can have
holes, into parts that any horizontal line goes through only once.

    chevron = fromPoints([Point2(0, 4), Point2(4, 0), Point2(8, 4), Point2(4, 2)])
    computeDiagonals(chevron)
    # [ClosedLineSegment(Point2(4, 0), Point2(4, 2))]
    polygonVertices(classifyVertices(chevron)) |> map$(.extra.extra) |> list
    # [Start(), End(), Start(), Merge()]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Algorithms.Geometry.PolygonTriangulation.Types import chords  #14 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.Types import constructSubdivision  #14 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.Types import PolygonEdgeType  #14 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.deriving import Read  #19 (line in Coconut source)
from prelude.base.inttree import insert  #20 (line in Coconut source)
from prelude.base.inttree import lookup  #20 (line in Coconut source)
from prelude.base.inttree import Tree  #20 (line in Coconut source)
from prelude.Data.Ext import coreOf  #21 (line in Coconut source)
from prelude.Data.Ext import Ext  #21 (line in Coconut source)
from prelude.Data.Ext import extraOf  #21 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #22 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import PlanarSubdivision  #24 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #25 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import holeList  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import MultiPolygon  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import outerBoundary  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toClockwiseOrder  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toCounterClockWiseOrder  #26 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #26 (line in Coconut source)


@deriving(Ord, Read)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('VertexType'))  #39 (line in Coconut source)
class _coconut_union_VertexType(_coconut.union_base):  #39 (line in Coconut source)
    """
    data VertexType = Start | Merge | Split | End | Regular
    -- what happens when a line that goes down gets to a vertex
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Start], _coconut.typing.Type[Merge], _coconut.typing.Type[Split], _coconut.typing.Type[End], _coconut.typing.Type[Regular]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VertexType]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Start', 'Merge', 'Split', 'End', 'Regular')  #39 (line in Coconut source)
class Start(_coconut_union_VertexType, _coconut.collections.namedtuple("Start", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Merge(_coconut_union_VertexType, _coconut.collections.namedtuple("Merge", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Split(_coconut_union_VertexType, _coconut.collections.namedtuple("Split", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class End(_coconut_union_VertexType, _coconut.collections.namedtuple("End", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Regular(_coconut_union_VertexType, _coconut.collections.namedtuple("Regular", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    VertexType: _coconut.typing.TypeAlias = Start | Merge | Split | End | Regular  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_VertexType.__union_variants__ = (Start, Merge, Split, End, Regular)  #39 (line in Coconut source)
    _coconut_union_VertexType.__union__ = _coconut_union_VertexType  #39 (line in Coconut source)
    VertexType = _coconut_union_VertexType  #39 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def insideToLeft(polygon: Polygon[_coconut_typevar_P_0]) -> Polygon[_coconut_typevar_P_0]:  #51 (line in Coconut source)
    """
    A polygon whose boundary is in counterclockwise order, and whose holes' are clockwise.
    """  #54 (line in Coconut source)
    outer = toCounterClockWiseOrder(outerBoundary(polygon))  #55 (line in Coconut source)
    holes = [toClockwiseOrder(hole) for hole in holeList(polygon)]  #56 (line in Coconut source)
    if holes:  #57 (line in Coconut source)
        return _coconut_tail_call_of(MultiPolygon)(outer, holes)  #57 (line in Coconut source)
    return outer  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insideToLeft)  #51 (line in Coconut source)


def _rank(p: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #60 (line in Coconut source)
    """What's less for a point that the line gets to earlier."""  #61 (line in Coconut source)
    q = coreOf(p)  #62 (line in Coconut source)
    return (-q.y, q.x)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rank)  #60 (line in Coconut source)


def _typeOf(before: T.Any, p: T.Any, after: T.Any) -> VertexType:  #66 (line in Coconut source)
    first, second = _rank(before) < _rank(p), _rank(after) < _rank(p)  #67 (line in Coconut source)
    isReflex = turn(before, p, after) < 0  #68 (line in Coconut source)
    return (  #69 (line in Coconut source)
        Regular()  #70 (line in Coconut source)
        if first != second  #71 (line in Coconut source)
        else (Merge() if isReflex else End())  #72 (line in Coconut source)
        if first  #73 (line in Coconut source)
        else (Split() if isReflex else Start()))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typeOf)  #66 (line in Coconut source)


def _typed(ring: T.List[T.Any]) -> T.List[VertexType]:  #78 (line in Coconut source)
    return [_typeOf(*ps) for ps in zip([*ring[-1:], *ring], ring, [*ring[1:], *ring[:1]])]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def classifyVertices(polygon: Polygon[T.Any]) -> Polygon[T.Any]:  #83 (line in Coconut source)
    """
    classifyVertices :: (Num r, Ord r) => Polygon t p r -> Polygon t (p :+ VertexType) r
    -- with each vertex's type after what's extra about it. The boundary has to be in
    -- counterclockwise order, and holes the other way around
    """  #88 (line in Coconut source)
    ofRing = lambda ring: SimplePolygon([  #89 (line in Coconut source)
            Ext(coreOf(p), Ext(extraOf(p), kind))  #91 (line in Coconut source)
            for points in [toPoints(ring),]  #92 (line in Coconut source)
            for p, kind in zip(points, _typed(points))])  #93 (line in Coconut source)
    holes = [ofRing(hole) for hole in holeList(polygon)]  #96 (line in Coconut source)
    outer = ofRing(outerBoundary(polygon))  #97 (line in Coconut source)
    if holes:  #98 (line in Coconut source)
        return _coconut_tail_call_of(MultiPolygon)(outer, holes)  #98 (line in Coconut source)
    return outer  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyVertices)  #83 (line in Coconut source)


class _Sweep(_coconut.NamedTuple("_Sweep", [("status", 'T.Tuple[int, ...]'), ("helpers", 'Tree'), ("found", 'T.List[(_coconut.typing.Tuple[int, int])]')])):  #101 (line in Coconut source)
    """
    The edges that the line goes through, and that have the inside to their right, from left
    to right, as the number of the vertex that they start at; the last vertex from which
    one could see each of those; and the diagonals that were found at the last vertex.
    """  #106 (line in Coconut source)


    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('status', 'helpers', 'found')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        status: T.Tuple[int, ...]  #101 (line in Coconut source)
        helpers: Tree  #101 (line in Coconut source)
        found: T.List[(_coconut.typing.Tuple[int, int])]  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, helpers, found,) = _coconut.data_field_getters(3)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'helpers', 'found'))  #101 (line in Coconut source)

def _step(  #109 (line in Coconut source)
    points: T.List[T.Any],  #110 (line in Coconut source)
    kinds: T.List[VertexType],  #111 (line in Coconut source)
    before: T.List[int],  #112 (line in Coconut source)
    after: T.List[int],  #113 (line in Coconut source)
    sweep: _Sweep,  #114 (line in Coconut source)
    i: int  #115 (line in Coconut source)
    ) -> _Sweep:  #116 (line in Coconut source)
    """What's true after the i-th vertex."""  #117 (line in Coconut source)
    p = points[i]  #118 (line in Coconut source)
    previous = before[i]  #119 (line in Coconut source)
    status, helpers, _ = sweep  #120 (line in Coconut source)
    where = lambda edges: firstWhere(lambda j: turn(points[j], points[after[j]], p) < 0, edges)  #121 (line in Coconut source)
    # The diagonals to the edge's helper, if that's where two parts came together.
    toMerge = lambda j: (  #123 (line in Coconut source)
        [(i, h),] if kinds[(h := lookup(j, helpers, j))] == Merge() else [])  #124 (line in Coconut source)
    without = tuple((j for j in status if j != previous))  #126 (line in Coconut source)
    left = lambda edges: edges[where(edges) - 1]  #127 (line in Coconut source)
    started = lambda edges: (*edges[:(k := where(edges))], i, *edges[k:])  #128 (line in Coconut source)
    _coconut_case_match_to_0 = kinds[i]  #129 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #130 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Start):  #130 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Start, 'Start', 0)  #130 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #130 (line in Coconut source)
            _coconut_case_match_check_0 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
        return _Sweep(started(status), insert(i, i, helpers), [])  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Split):  #132 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Split, 'Split', 0)  #132 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return _Sweep(  #133 (line in Coconut source)
                started(status),  #134 (line in Coconut source)
                insert(i, i, insert(left(status), i, helpers)),  #135 (line in Coconut source)
                [(i, lookup(left(status), helpers, i)),])  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, End):  #138 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, End, 'End', 0)  #138 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #138 (line in Coconut source)
                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return _Sweep(without, helpers, toMerge(previous))  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Merge):  #140 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Merge, 'Merge', 0)  #140 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #140 (line in Coconut source)
                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            return _Sweep(  #141 (line in Coconut source)
                without,  #142 (line in Coconut source)
                insert(left(without), i, helpers),  #143 (line in Coconut source)
                [*toMerge(previous), *toMerge(left(without))])  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Regular):  #146 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Regular, 'Regular', 0)  #146 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #146 (line in Coconut source)
                _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_rank(points[previous]) < _rank(p)):  #146 (line in Coconut source)
            _coconut_case_match_check_0 = False  #146 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                assert _rank(points[previous]) < _rank(p)  #146 (line in Coconut source)
            return _Sweep(  #147 (line in Coconut source)
                tuple((i if j == previous else j for j in status)),  #148 (line in Coconut source)
                insert(i, i, helpers),  #149 (line in Coconut source)
                toMerge(previous))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Regular):  #152 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Regular, 'Regular', 0)  #152 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #152 (line in Coconut source)
                _coconut_case_match_check_0 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
            return _Sweep(  #153 (line in Coconut source)
                status, insert(left(status), i, helpers), toMerge(left(status)))  #154 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Start) or _coconut.isinstance(_coconut_case_match_to_0, Split) or _coconut.isinstance(_coconut_case_match_to_0, End) or _coconut.isinstance(_coconut_case_match_to_0, Merge) or _coconut.isinstance(_coconut_case_match_to_0, Regular):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #129 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #109 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def computeDiagonals(polygon: Polygon[T.Any]) -> T.List[T.Any]:  #158 (line in Coconut source)
    """
    computeDiagonals :: (Fractional r, Ord r) => Polygon t p r -> [LineSegment 2 p r]
    -- the diagonals that divide a polygon into parts that are monotone in y
    """  #162 (line in Coconut source)
    oriented = insideToLeft(polygon)  #163 (line in Coconut source)
    rings = [toPoints(r) for r in [outerBoundary(oriented), *holeList(oriented)]]  #164 (line in Coconut source)
    starts = list(scan((_coconut.operator.add), map(len, rings), 0))  #165 (line in Coconut source)
    points = [p for ring in rings for p in ring]  #166 (line in Coconut source)
    after = [  #167 (line in Coconut source)
        s + (k + 1) % len(ring)  #168 (line in Coconut source)
        for s, ring in zip(starts, rings)  #169 (line in Coconut source)
        for k, _ in enumerate(ring)]  #170 (line in Coconut source)
    before = [  #172 (line in Coconut source)
        s + (k - 1) % len(ring)  #173 (line in Coconut source)
        for s, ring in zip(starts, rings)  #174 (line in Coconut source)
        for k, _ in enumerate(ring)]  #175 (line in Coconut source)
    kinds = [kind for ring in rings for kind in _typed(ring)]  #177 (line in Coconut source)
    steps = scan(  #178 (line in Coconut source)
        _coconut_partial(_step, points, kinds, before, after),  #179 (line in Coconut source)
        sorted(range(len(points)), key=(lambda i: _rank(points[i]))),  #180 (line in Coconut source)
        _Sweep((), None, []))  #181 (line in Coconut source)
    return _coconut_tail_call_of(chords)(points, [pair for sweep in steps for pair in sweep.found])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeDiagonals)  #158 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def makeMonotone(  #186 (line in Coconut source)
    polygon: Polygon[T.Any]  #187 (line in Coconut source)
    ) -> PlanarSubdivision[T.Any, PolygonEdgeType, PointLocationResult]:  #188 (line in Coconut source)
    """
    makeMonotone :: (Fractional r, Ord r) => Polygon t p r -> PlanarSubdivision s p PolygonEdgeType PolygonFaceData r
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(constructSubdivision)(insideToLeft(polygon).edges(), computeDiagonals(polygon))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeMonotone)  #186 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "classifyVertices",  #196 (line in Coconut source)
    "computeDiagonals",  #197 (line in Coconut source)
    "End",  #198 (line in Coconut source)
    "insideToLeft",  #199 (line in Coconut source)
    "makeMonotone",  #200 (line in Coconut source)
    "Merge",  #201 (line in Coconut source)
    "Regular",  #202 (line in Coconut source)
    "Split",  #203 (line in Coconut source)
    "Start",  #204 (line in Coconut source)
    "VertexType"]  #205 (line in Coconut source)
