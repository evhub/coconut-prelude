#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c90e893

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/gallery.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Guards for an art gallery: corners of a building from which every spot can be seen
(Data.Geometry and Algorithms.Geometry).

    python -m prelude.examples.gallery corners.txt plan.svg

Each line has a corner's x and y, in order around the building:

    0 0
    12 0
    12 8

A third of the corners is always enough: after dividing the building into triangles, their
corners can be given three colors so that no triangle has two of the same, so that all of
the corners with one of the colors see everything. Most of those often aren't necessary,
which is found out by dividing the building by everything that limits what anybody sees.
All of that is exact, as the coordinates are fractions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
from fractions import Fraction  #21 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #23 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #23 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation import triangles  #24 (line in Coconut source)
from prelude.Algorithms.Geometry.VisibilityPolygon import visibilityPolygonFromVertex  #25 (line in Coconut source)
from prelude.Data.Ext import coreOf  #26 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #27 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBox  #27 (line in Coconut source)
from prelude.Data.Geometry.Box import height  #27 (line in Coconut source)
from prelude.Data.Geometry.Box import width  #27 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import LineSegment  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import fromCrossingSegments  #29 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import internalFacePolygons  #29 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #33 (line in Coconut source)
from prelude.Data.Geometry.Polygon import area  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import fromPoints  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import insidePolygon  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import isSimple  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import listEdges  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import Polygon  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon import toPoints  #34 (line in Coconut source)
from prelude.Data.Geometry.Triangle import Triangle  #43 (line in Coconut source)
import prelude.Graphics.Svg as Svg  #44 (line in Coconut source)
from prelude.Graphics.Svg import _coconut_op_U3c_U3c_U2d  #45 (line in Coconut source)
from prelude.System.Environment import getArgs  #46 (line in Coconut source)
from prelude.System.Environment import getProgName  #46 (line in Coconut source)
from prelude.System.Exit import die  #47 (line in Coconut source)


class Guard(_coconut.NamedTuple("Guard", [("place", 'Point2[T.Any]'), ("sees", 'Polygon[T.Any]')])):  #50 (line in Coconut source)
    """
    A corner where somebody stands, and what they can see.
    """  #53 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('place', 'sees')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        place: Point2[T.Any]  #50 (line in Coconut source)
        sees: Polygon[T.Any]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, sees,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'sees'))  #50 (line in Coconut source)

def parse(text: str) -> _coconut.typing.Optional[Polygon[T.Any]]:  #56 (line in Coconut source)
    """The building, or None if the lines aren't the corners of one."""  #57 (line in Coconut source)
    rows = [[*map(_number, line.split()),] for line in text.splitlines() if line.strip()]  #58 (line in Coconut source)
    if len(rows) < 3 or any((len(row) != 2 or None in row for row in rows)):  #59 (line in Coconut source)
        return None  #60 (line in Coconut source)
    building = fromPoints([Point2(*row) for row in rows])  #61 (line in Coconut source)
    return building if isSimple(building) and area(building) > 0 else None  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #56 (line in Coconut source)


def _number(word: str) -> _coconut.typing.Optional[Fraction]:  #65 (line in Coconut source)
    return safe_call(Fraction, word).result  #65 (line in Coconut source)


# Guards:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #65 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def colored(parts: _coconut.typing.Sequence[Triangle[T.Any]], colors: T.Mapping[T.Any, int]) -> T.Mapping[T.Any, int]:  #71 (line in Coconut source)
        """Gives each of the triangles' corners one of three colors."""  #71 (line in Coconut source)

        _coconut_case_item_0 = parts  #77 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            return colors  #77 (line in Coconut source)
        # A triangle that's next to those that are done, which leaves one color for it.
        _coconut_where_following_0 = max(parts, key=(lambda part: sum((p in colors for p in part))))  #83 (line in Coconut source)
        _coconut_where_new_0 = [p for p in _coconut_where_following_0 if p not in colors]  #84 (line in Coconut source)
        _coconut_where_missing_0 = sorted({0, 1, 2} - {colors[p] for p in _coconut_where_following_0 if p in colors})  #85 (line in Coconut source)


        return colored(  #78 (line in Coconut source)
            tuple((part for part in parts if part is not _coconut_where_following_0)),  #79 (line in Coconut source)
            {**colors, **dict(zip(_coconut_where_new_0, _coconut_where_missing_0))})  #80 (line in Coconut source)

else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 parts, colors', {"parts": '_coconut.typing.Sequence[Triangle[T.Any]]', "colors": 'T.Mapping[T.Any, int]', "return": 'T.Mapping[T.Any, int]'})  #71 (line in Coconut source)
    def colored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """Gives each of the triangles' corners one of three colors."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("colors" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                if _coconut_match_args[0] == ():  #77 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("colors")  #77 (line in Coconut source)
                    _coconut_match_set_name_colors = _coconut_match_temp_0  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #77 (line in Coconut source)

                return colors  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("colors" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("colors")  #78 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_1  #78 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_temp_2  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #78 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #78 (line in Coconut source)


                _coconut_where_following_0 = max(parts, key=(lambda part: sum((p in colors for p in part))))  #83 (line in Coconut source)
                _coconut_where_new_0 = [p for p in _coconut_where_following_0 if p not in colors]  #84 (line in Coconut source)
                _coconut_where_missing_0 = sorted({0, 1, 2} - {colors[p] for p in _coconut_where_following_0 if p in colors})  #85 (line in Coconut source)


                return _coconut_tail_call_of(colored)(  #78 (line in Coconut source)
                    tuple((part for part in parts if part is not _coconut_where_following_0)),  #79 (line in Coconut source)
                    {**colors, **dict(zip(_coconut_where_new_0, _coconut_where_missing_0))})  #80 (line in Coconut source)


        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colored', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




@_coconut_tco  #88 (line in Coconut source)
def candidates(building: Polygon[T.Any]) -> T.List[Guard]:  #88 (line in Coconut source)
    """The corners with the color that the fewest of them have, by how much they see."""  #89 (line in Coconut source)
    colors = colored(tuple(triangles(building)), {})  #90 (line in Coconut source)
    groups = collectby(_coconut.operator.itemgetter((1)), colors.items(), _coconut.operator.itemgetter((0)))  #91 (line in Coconut source)
    corners = toPoints(building)  #92 (line in Coconut source)
    guards = [  #93 (line in Coconut source)
        Guard(p, visibilityPolygonFromVertex(building, corners.index(p)))  #94 (line in Coconut source)
        for p in min(groups.values(), key=len)]  #95 (line in Coconut source)
    return _coconut_tail_call_of(sorted)(guards, key=(lambda g: (-area(g.sees), g.place)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(candidates)  #88 (line in Coconut source)


def spots(building: Polygon[T.Any], guards: _coconut.typing.Iterable[Guard]) -> T.List[Point2[T.Any]]:  #100 (line in Coconut source)
    """
    Somewhere in each part of the building that's all seen by the same guards.
    """  #103 (line in Coconut source)
    _coconut_where_edges_0: T.List[LineSegment] = [  #110 (line in Coconut source)
        edge  #111 (line in Coconut source)
        for shape in [building, *(g.sees for g in guards)]  #112 (line in Coconut source)
        for edge in listEdges(shape)]  #113 (line in Coconut source)


    return [  #104 (line in Coconut source)
        a + ((b - a) + (c - a)) * Fraction(1, 3)  #105 (line in Coconut source)
        for _, part in internalFacePolygons(fromCrossingSegments(_coconut_where_edges_0))  #106 (line in Coconut source)
        for corners in triangles(part.core)[:1]  #107 (line in Coconut source)
        for a, b, c in [map(coreOf, corners),]]  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spots)  #100 (line in Coconut source)


def _without(places: T.List[T.Any], kept: T.List[Guard], g: Guard) -> T.List[Guard]:  #117 (line in Coconut source)
    _coconut_where_others_0 = [h for h in kept if h != g]  #122 (line in Coconut source)


    return (_coconut_where_others_0 if all((any(((insidePolygon)(p, h.sees) for h in _coconut_where_others_0)) for p in places))  #119 (line in Coconut source)
        else kept)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def necessary(building: Polygon[T.Any], guards: T.List[Guard]) -> T.List[Guard]:  #125 (line in Coconut source)
    """Leaves out guards that only see what others do, starting with who sees the least."""  #126 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(_coconut_partial(_without, spots(building, guards)), guards[::-1], guards)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(necessary)  #125 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def placed(building: Polygon[T.Any]) -> T.List[Guard]:  #130 (line in Coconut source)
    """Guards who see all of a building together."""  #131 (line in Coconut source)
    return _coconut_tail_call_of(necessary)(building, candidates(building))  #132 (line in Coconut source)


# What's shown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed)  #130 (line in Coconut source)


def _written(x: T.Any) -> str:  #138 (line in Coconut source)
    return f"{float(x):g}"  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #138 (line in Coconut source)


def report(building: Polygon[T.Any], guards: T.List[Guard]) -> str:  #141 (line in Coconut source)
    return "".join([  #141 (line in Coconut source)
        f"{len(guards)} of {len(toPoints(building))} corners see everything:\n\n", *(  #142 (line in Coconut source)
            f"  ({_written(g.place.x)}, {_written(g.place.y)})"  #144 (line in Coconut source)
            + f" sees {float(area(g.sees) / area(building)):.0%}\n"  #145 (line in Coconut source)
            for g in guards)])  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #141 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _shape(polygon: Polygon[T.Any], *attributes: Svg.Attribute) -> Svg.Element:  #151 (line in Coconut source)
    return _coconut_tail_call_of(Svg.polygon_)([(_coconut_op_U3c_U3c_U2d)(  #152 (line in Coconut source)
        Svg.Points_, " ".join(  #153 (line in Coconut source)
            [f"{_written(p.x)},{_written(-p.y)}" for p in toPoints(polygon)])),  #154 (line in Coconut source)
        *attributes])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shape)  #151 (line in Coconut source)


_COLORS = ("#2a78d6", "#1baf7a", "#eda100", "#4a3aa7", "#e34948", "#eb6834")  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def drawing(building: Polygon[T.Any], guards: T.List[Guard]) -> Svg.Element:  #163 (line in Coconut source)
    """The building, what each guard sees, and where they are."""  #164 (line in Coconut source)
    box: Box = boundingBox(building)  #165 (line in Coconut source)
    size = max(width(box), height(box))  #166 (line in Coconut source)
    margin = size / 20  #167 (line in Coconut source)
    view = (  #168 (line in Coconut source)
        box.minPoint.x - margin,  #169 (line in Coconut source)
        -box.maxPoint.y - margin,  #170 (line in Coconut source)
        width(box) + 2 * margin,  #171 (line in Coconut source)
        height(box) + 2 * margin)  #172 (line in Coconut source)
    colors = [color for color, _ in zip(cycle(_COLORS), guards)]  #174 (line in Coconut source)
    return _coconut_tail_call_of(Svg.with_)(  #175 (line in Coconut source)
        Svg.svg11_(  #176 (line in Coconut source)
            _shape(building, (_coconut_op_U3c_U3c_U2d)(Svg.Fill_, "#fcfcfb")), *(  #177 (line in Coconut source)
                _shape(g.sees, (_coconut_op_U3c_U3c_U2d)(Svg.Fill_, color), (_coconut_op_U3c_U3c_U2d)(Svg.Fill_opacity_, 0.25))  #179 (line in Coconut source)
                for g, color in zip(guards, colors)),  #180 (line in Coconut source)
            _shape(  #182 (line in Coconut source)
                building, (_coconut_op_U3c_U3c_U2d)(  #183 (line in Coconut source)
                Svg.Fill_, "none"), (_coconut_op_U3c_U3c_U2d)(  #184 (line in Coconut source)
                Svg.Stroke_, "#0b0b0b"), (_coconut_op_U3c_U3c_U2d)(  #185 (line in Coconut source)
                Svg.Stroke_width_, _written(size / 150))), *(  #186 (line in Coconut source)
                Svg.circle_([(_coconut_op_U3c_U3c_U2d)(  #189 (line in Coconut source)
                    Svg.Cx_, _written(g.place.x)), (_coconut_op_U3c_U3c_U2d)(  #190 (line in Coconut source)
                    Svg.Cy_, _written(-g.place.y)), (_coconut_op_U3c_U3c_U2d)(  #191 (line in Coconut source)
                    Svg.R_, _written(size / 60)), (_coconut_op_U3c_U3c_U2d)(  #192 (line in Coconut source)
                    Svg.Fill_, color)])  #193 (line in Coconut source)
                for g, color in zip(guards, colors)))  #195 (line in Coconut source)
            , [(_coconut_op_U3c_U3c_U2d)(  #196 (line in Coconut source)
        Svg.ViewBox_, " ".join(map(_written, view))),])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawing)  #163 (line in Coconut source)


@do  #202 (line in Coconut source)
@_coconut_lazy_annotated  #203 (line in Coconut source)
async def main() -> IO[Unit]:  #203 (line in Coconut source)
    args = await getArgs  #204 (line in Coconut source)
    name = await getProgName  #205 (line in Coconut source)
    path, to = await (  #206 (line in Coconut source)
        pure(args) if len(args) == 2 else die(f"usage: {name} corners.txt plan.svg"))  #207 (line in Coconut source)
    building = parse(await readFile(path))  #209 (line in Coconut source)
    return _planned(building, to) if building is not None else (  #210 (line in Coconut source)
        die("each line has a corner's x and y, and the walls can't cross each other"))  #211 (line in Coconut source)



@do  #215 (line in Coconut source)
@_coconut_lazy_annotated  #216 (line in Coconut source)
async def _planned(building: Polygon[T.Any], path: str) -> IO[Unit]:  #216 (line in Coconut source)
    guards = placed(building)  #217 (line in Coconut source)
    await putStr(report(building, guards))  #218 (line in Coconut source)
    return Svg.renderToFile(path, drawing(building, guards))  #219 (line in Coconut source)



if __name__ == "__main__":  #222 (line in Coconut source)
    unIO(main())  #223 (line in Coconut source)


__all__ = [  #226 (line in Coconut source)
    "candidates",  #227 (line in Coconut source)
    "colored",  #228 (line in Coconut source)
    "drawing",  #229 (line in Coconut source)
    "Guard",  #230 (line in Coconut source)
    "main",  #231 (line in Coconut source)
    "necessary",  #232 (line in Coconut source)
    "parse",  #233 (line in Coconut source)
    "placed",  #234 (line in Coconut source)
    "report",  #235 (line in Coconut source)
    "spots"]  #236 (line in Coconut source)
