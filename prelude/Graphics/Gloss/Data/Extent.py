#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd898650

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/Extent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.Extent (the gloss-algorithms package): rectangles whose sides
are at whole numbers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Point  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import allQuads  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NE  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NW  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import Quad  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SE  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SW  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Line import intersectSegHorzSeg  #10 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Line import intersectSegVertSeg  #10 (line in Coconut source)

#: type Coord = (Int, Int)
if TYPE_CHECKING:  #13 (line in Coconut source)
    Coord = _coconut.TypeAliasType("Coord", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Coord = _coconut_type_alias('Coord', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #13 (line in Coconut source)



class Extent(_coconut.NamedTuple("Extent", [("north", 'int'), ("south", 'int'), ("east", 'int'), ("west", 'int')])):  #16 (line in Coconut source)
    """
    data Extent
    -- made by makeExtent. What's on its south and west sides is in it
    """  #20 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('north', 'south', 'east', 'west')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        north: int  #16 (line in Coconut source)
        south: int  #16 (line in Coconut source)
        east: int  #16 (line in Coconut source)
        west: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (north, south, east, west,) = _coconut.data_field_getters(4)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('north', 'south', 'east', 'west'))  #16 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def makeExtent(north: int, south: int, east: int, west: int) -> Extent:  #23 (line in Coconut source)
    """
    makeExtent :: Int -> Int -> Int -> Int -> Extent
    """  #26 (line in Coconut source)
    if north >= south and east >= west:  #28 (line in Coconut source)
        return Extent(north, south, east, west)  #28 (line in Coconut source)
    return _coconut_tail_call_of(error)("Graphics.Gloss.Geometry.Extent.makeExtent: invalid extent")  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeExtent)  #23 (line in Coconut source)


def takeExtent(extent: Extent) -> (_coconut.typing.Tuple[int, int, int, int]):  #33 (line in Coconut source)
    """
    takeExtent :: Extent -> (Int, Int, Int, Int)
    -- north, south, east, and west
    """  #37 (line in Coconut source)
    return (extent.north, extent.south, extent.east, extent.west)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExtent)  #33 (line in Coconut source)


def squareExtent(size: int) -> Extent:  #41 (line in Coconut source)
    """
    squareExtent :: Int -> Extent
    """  #44 (line in Coconut source)
    return Extent(size, 0, size, 0)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squareExtent)  #41 (line in Coconut source)


def sizeOfExtent(extent: Extent) -> (_coconut.typing.Tuple[int, int]):  #48 (line in Coconut source)
    """
    sizeOfExtent :: Extent -> (Int, Int)
    """  #51 (line in Coconut source)
    return (extent.east - extent.west, extent.north - extent.south)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeOfExtent)  #48 (line in Coconut source)


def isUnitExtent(extent: Extent) -> bool:  #55 (line in Coconut source)
    """
    isUnitExtent :: Extent -> Bool
    """  #58 (line in Coconut source)
    return sizeOfExtent(extent) == (1, 1)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnitExtent)  #55 (line in Coconut source)


def coordInExtent(extent: Extent, place: Coord) -> bool:  #62 (line in Coconut source)
    """
    coordInExtent :: Extent -> Coord -> Bool
    """  #65 (line in Coconut source)
    return extent.west <= place[0] < extent.east and extent.south <= place[1] < extent.north  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coordInExtent)  #62 (line in Coconut source)


def pointInExtent(extent: Extent, p: Point) -> bool:  #69 (line in Coconut source)
    """
    pointInExtent :: Extent -> Point -> Bool
    -- with every side
    """  #73 (line in Coconut source)
    return extent.west <= p[0] <= extent.east and extent.south <= p[1] <= extent.north  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointInExtent)  #69 (line in Coconut source)


def centerCoordOfExtent(extent: Extent) -> Coord:  #77 (line in Coconut source)
    """
    centerCoordOfExtent :: Extent -> (Int, Int)
    """  #80 (line in Coconut source)
    _coconut_where_width_0, _coconut_where_height_0 = sizeOfExtent(extent)  #82 (line in Coconut source)


    return (extent.west + _coconut_where_width_0 // 2, extent.south + _coconut_where_height_0 // 2)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerCoordOfExtent)  #77 (line in Coconut source)


def cutQuadOfExtent(quad: Quad, extent: Extent) -> Extent:  #85 (line in Coconut source)
    """
    cutQuadOfExtent :: Quad -> Extent -> Extent
    """  #88 (line in Coconut source)
    n, s, e, w = takeExtent(extent)  #89 (line in Coconut source)
    tall, wide = (n - s) // 2, (e - w) // 2  #90 (line in Coconut source)
    _coconut_case_match_to_0 = quad  #91 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #92 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, NW if TYPE_CHECKING or _coconut_type(NW) is _coconut_type else _coconut_checkable(NW)):  #92 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, NW, 'NW', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
            _coconut_case_match_check_0 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        return Extent(n, s + tall, e - wide, w)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NE if TYPE_CHECKING or _coconut_type(NE) is _coconut_type else _coconut_checkable(NE)):  #94 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, NE, 'NE', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #94 (line in Coconut source)
                _coconut_case_match_check_0 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return Extent(n, s + tall, e, w + wide)  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SW if TYPE_CHECKING or _coconut_type(SW) is _coconut_type else _coconut_checkable(SW)):  #96 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, SW, 'SW', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            return Extent(n - tall, s, e - wide, w)  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SE if TYPE_CHECKING or _coconut_type(SE) is _coconut_type else _coconut_checkable(SE)):  #98 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, SE, 'SE', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
                _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            return Extent(n - tall, s, e, w + wide)  #99 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NW, 0)[0] or NW) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NE, 0)[0] or NE) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(SW, 0)[0] or SW) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(SE, 0)[0] or SE):  #91 (line in Coconut source)
                _coconut.match_already_handled()  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #91 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #91 (line in Coconut source)
            assert not _coconut.isinstance(quad, (_coconut.unhandled_data_type(NW, 0)[0] or NW, _coconut.unhandled_data_type(NE, 0)[0] or NE, _coconut.unhandled_data_type(SW, 0)[0] or SW, _coconut.unhandled_data_type(SE, 0)[0] or SE))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutQuadOfExtent)  #85 (line in Coconut source)


def quadOfCoord(extent: Extent, place: Coord) -> Maybe[Quad]:  #102 (line in Coconut source)
    """
    quadOfCoord :: Extent -> Coord -> Maybe Quad
    """  #105 (line in Coconut source)
    return next(  #106 (line in Coconut source)
        (Just(q) for q in allQuads if coordInExtent(cutQuadOfExtent(q, extent), place)),  #107 (line in Coconut source)
        nothing)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadOfCoord)  #102 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def pathToCoord(extent: Extent, place: Coord) -> Maybe[_coconut.typing.Sequence[Quad]]:  #112 (line in Coconut source)
    """
    pathToCoord :: Extent -> Coord -> Maybe [Quad]
    -- the quarters, each of the one before, down to the square of a place
    """  #116 (line in Coconut source)
    if isUnitExtent(extent):  #118 (line in Coconut source)
        return _coconut_tail_call_of(Just)([])  #118 (line in Coconut source)
    return _coconut_tail_call_of(quadOfCoord(extent, place).__bind__)(  #119 (line in Coconut source)
            lambda quad: pathToCoord(cutQuadOfExtent(quad, extent), place).__fmap__(  #120 (line in Coconut source)
                lambda rest: [quad, *rest]))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToCoord)  #112 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def intersectSegExtent(p1: Point, p2: Point, extent: Extent) -> Maybe[Point]:  #127 (line in Coconut source)
    """
    intersectSegExtent :: Point -> Point -> Extent -> Maybe Point
    -- the first place, from p1, where a segment crosses the edge of an extent.
    --  Nothing if it starts inside
    """  #132 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = p1  #138 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_s_0, _coconut_where_e_0, _coconut_where_w_0 = takeExtent(extent)  #139 (line in Coconut source)


    return _coconut_tail_call_of((alt))(  #133 (line in Coconut source)
        ((alt)(  #136 (line in Coconut source)
        ((alt)(  #135 (line in Coconut source)
        (intersectSegHorzSeg(p1, p2, _coconut_where_s_0, _coconut_where_w_0, _coconut_where_e_0) if _coconut_where_y_0 < _coconut_where_s_0 else nothing),  #134 (line in Coconut source)
        (intersectSegHorzSeg(p1, p2, _coconut_where_n_0, _coconut_where_w_0, _coconut_where_e_0) if _coconut_where_y_0 > _coconut_where_n_0 else nothing))),  #135 (line in Coconut source)
        (intersectSegVertSeg(p1, p2, _coconut_where_w_0, _coconut_where_s_0, _coconut_where_n_0) if _coconut_where_x_0 < _coconut_where_w_0 else nothing))),  #136 (line in Coconut source)
        (intersectSegVertSeg(p1, p2, _coconut_where_e_0, _coconut_where_s_0, _coconut_where_n_0) if _coconut_where_x_0 > _coconut_where_e_0 else nothing))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegExtent)  #127 (line in Coconut source)


def touchesSegExtent(p1: Point, p2: Point, extent: Extent) -> bool:  #142 (line in Coconut source)
    """
    touchesSegExtent :: Point -> Point -> Extent -> Bool
    """  #145 (line in Coconut source)
    return (  #146 (line in Coconut source)
        pointInExtent(extent, p1)  #147 (line in Coconut source)
        or pointInExtent(extent, p2)  #148 (line in Coconut source)
        or (isinstance)(intersectSegExtent(p1, p2, extent), Just))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchesSegExtent)  #142 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "Extent",  #154 (line in Coconut source)
    "Coord",  #155 (line in Coconut source)
    "makeExtent",  #156 (line in Coconut source)
    "takeExtent",  #157 (line in Coconut source)
    "squareExtent",  #158 (line in Coconut source)
    "sizeOfExtent",  #159 (line in Coconut source)
    "isUnitExtent",  #160 (line in Coconut source)
    "coordInExtent",  #161 (line in Coconut source)
    "pointInExtent",  #162 (line in Coconut source)
    "centerCoordOfExtent",  #163 (line in Coconut source)
    "cutQuadOfExtent",  #164 (line in Coconut source)
    "quadOfCoord",  #165 (line in Coconut source)
    "pathToCoord",  #166 (line in Coconut source)
    "intersectSegExtent",  #167 (line in Coconut source)
    "touchesSegExtent"]  #168 (line in Coconut source)
