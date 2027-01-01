#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb486fe68

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Grid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Grid (the diagrams-contrib package): grids to draw on, whose
points have names.

    grid = gridWithHalves(4, 4)
    gridLine((2, 2), (5, 7), grid)
    placeDiagramOnGrid(circle(0.1), [(3, 3)], grid)

The names are (column, row), where every other one is in the middle between
two lines. They start half a line left of and above the grid, with (0, 0), and
the rows go down.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import mconcat  #16 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #18 (line in Coconut source)
from prelude.Data.Colour import Colour  #19 (line in Coconut source)
from prelude.Data.Colour.Names import black  #20 (line in Coconut source)
from prelude.Data.Colour.Names import blue  #20 (line in Coconut source)
from prelude.Data.Colour.Names import red  #20 (line in Coconut source)
from prelude.Diagrams.Attributes import dashing  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import lineWidth  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import medium  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import thin  #21 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import place  #22 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #23 (line in Coconut source)
from prelude.Diagrams.Core.Measure import normalized  #23 (line in Coconut source)
from prelude.Diagrams.Core.Measure import output  #23 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #24 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  #25 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import location  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import pointDiagram  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import Subdiagram  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import withName  #26 (line in Coconut source)
from prelude.Diagrams.Names import named  #34 (line in Coconut source)
from prelude.Diagrams.TrailLike import fromOffsets  #35 (line in Coconut source)
from prelude.Diagrams.TrailLike import _coconut_op_U7e_U7e  #35 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fillColor  #36 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lineColor  #36 (line in Coconut source)
from prelude.Linear.V2 import V2  #37 (line in Coconut source)


class GridOpts(_coconut.NamedTuple("GridOpts", [("gridLineWidth", 'Measure'), ("gridYColour", 'Colour'), ("gridXColour", 'Colour'), ("gridLL", 'Vector'), ("gridLR", 'Vector'), ("gridUL", 'Vector')])):  #40 (line in Coconut source)
    """
    data GridOpts n = GridOpts {_gridLineWidth, _gridYColour, _gridXColour, _gridLL, _gridLR, _gridUL}
    -- the colors are those of the lines that go up and sideways, and the last
    --  three the lower left, lower right, and upper left corners
    """  #52 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('gridLineWidth', 'gridYColour', 'gridXColour', 'gridLL', 'gridLR', 'gridUL')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        gridLineWidth: Measure  #40 (line in Coconut source)
        gridYColour: Colour  #40 (line in Coconut source)
        gridXColour: Colour  #40 (line in Coconut source)
        gridLL: Vector  #40 (line in Coconut source)
        gridLR: Vector  #40 (line in Coconut source)
        gridUL: Vector  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gridLineWidth, gridYColour, gridXColour, gridLL, gridLR, gridUL,) = _coconut.data_field_getters(6)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        gridLineWidth: Measure=thin,  #41 (line in Coconut source)
        gridYColour: Colour=blue,  #42 (line in Coconut source)
        gridXColour: Colour=red,  #43 (line in Coconut source)
        gridLL: Vector=V2(1, 1),  #44 (line in Coconut source)
        gridLR: Vector=V2(2, 1),  #45 (line in Coconut source)
        gridUL: Vector=V2(1, 2)):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (gridLineWidth, gridYColour, gridXColour, gridLL, gridLR, gridUL))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #40 (line in Coconut source)
        _field_defaults = {"gridLineWidth": __new__.__defaults__[0], "gridYColour": __new__.__defaults__[1], "gridXColour": __new__.__defaults__[2], "gridLL": __new__.__defaults__[3], "gridLR": __new__.__defaults__[4], "gridUL": __new__.__defaults__[5]}  #40 (line in Coconut source)

    @staticmethod  #54 (line in Coconut source)
    def __def__() -> GridOpts:  #55 (line in Coconut source)
        return GridOpts()  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gridLineWidth', 'gridYColour', 'gridXColour', 'gridLL', 'gridLR', 'gridUL'))  #55 (line in Coconut source)

class HighlightLineOpts(_coconut.NamedTuple("HighlightLineOpts", [("highLightLineColour", 'Colour'), ("highLightLineWidth", 'Measure'), ("highLightLineDashingOnOff", '_coconut.typing.Sequence[Measure]'), ("highLightLineDashingOffset", 'Measure')])):  #58 (line in Coconut source)
    """
    data HighlightLineOpts n = HighlightLineOpts
        { _highLightLineColour, _highLightLineWidth, _highLightLineDashingOnOff, _highLightLineDashingOffset }
    """  #67 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('highLightLineColour', 'highLightLineWidth', 'highLightLineDashingOnOff', 'highLightLineDashingOffset')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        highLightLineColour: Colour  #58 (line in Coconut source)
        highLightLineWidth: Measure  #58 (line in Coconut source)
        highLightLineDashingOnOff: _coconut.typing.Sequence[Measure]  #58 (line in Coconut source)
        highLightLineDashingOffset: Measure  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (highLightLineColour, highLightLineWidth, highLightLineDashingOnOff, highLightLineDashingOffset,) = _coconut.data_field_getters(4)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls,  #58 (line in Coconut source)
        highLightLineColour: Colour=black,  #59 (line in Coconut source)
        highLightLineWidth: Measure=medium,  #60 (line in Coconut source)
        highLightLineDashingOnOff: _coconut.typing.Sequence[Measure]=(normalized(0.03), normalized(0.03)),  #61 (line in Coconut source)
        highLightLineDashingOffset: Measure=output(0)):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (highLightLineColour, highLightLineWidth, highLightLineDashingOnOff, highLightLineDashingOffset))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #58 (line in Coconut source)
        _field_defaults = {"highLightLineColour": __new__.__defaults__[0], "highLightLineWidth": __new__.__defaults__[1], "highLightLineDashingOnOff": __new__.__defaults__[2], "highLightLineDashingOffset": __new__.__defaults__[3]}  #58 (line in Coconut source)

    @staticmethod  #69 (line in Coconut source)
    def __def__() -> HighlightLineOpts:  #70 (line in Coconut source)
        return HighlightLineOpts()  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('highLightLineColour', 'highLightLineWidth', 'highLightLineDashingOnOff', 'highLightLineDashingOffset'))  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _field(name: str) -> Lens:  #73 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #73 (line in Coconut source)
        lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #73 (line in Coconut source)


gridLineWidth = _field("gridLineWidth")  #78 (line in Coconut source)
gridYColour = _field("gridYColour")  #79 (line in Coconut source)
gridXColour = _field("gridXColour")  #80 (line in Coconut source)
gridLL = _field("gridLL")  #81 (line in Coconut source)
gridLR = _field("gridLR")  #82 (line in Coconut source)
gridUL = _field("gridUL")  #83 (line in Coconut source)
highLightLineColour = _field("highLightLineColour")  #84 (line in Coconut source)
highLightLineWidth = _field("highLightLineWidth")  #85 (line in Coconut source)
highLightLineDashingOnOff = _field("highLightLineDashingOnOff")  #86 (line in Coconut source)
highLightLineDashingOffset = _field("highLightLineDashingOffset")  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def gridWithHalves(n: int, m: int) -> QDiagram:  #90 (line in Coconut source)
    """
    gridWithHalves :: Int -> Int -> QDiagram b V2 n Any
    -- with n columns and m rows
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(gridWithHalves_)(GridOpts(), n, m)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridWithHalves)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def gridWithHalves_(opts: GridOpts, n: int, m: int) -> QDiagram:  #98 (line in Coconut source)
    """
    gridWithHalves' :: GridOpts n -> Int -> Int -> QDiagram b V2 n Any
    """  #101 (line in Coconut source)
    left, bottom = opts.gridLL.x, opts.gridLL.y  #102 (line in Coconut source)
    w, h = (opts.gridLR.x - left) / n, (opts.gridUL.y - bottom) / m  #103 (line in Coconut source)

    @_coconut_tco  #105 (line in Coconut source)
    def line(along: Vector, c: Colour, x: float, y: float) -> QDiagram:  #105 (line in Coconut source)
        return _coconut_tail_call_of((lineWidth))(opts.gridLineWidth,  #109 (line in Coconut source)
            (lineColor)(c,  #108 (line in Coconut source)
            (translate)(V2(left + x, bottom + y),  #107 (line in Coconut source)
            fromOffsets([along,]))))  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"Vector": lambda: Vector, "Colour": lambda: Colour, "float": lambda: float, "QDiagram": lambda: QDiagram})  #105 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def tick(i: int, j: int) -> QDiagram:  #112 (line in Coconut source)
        return _coconut_tail_call_of((translate))(V2(left + (i - 1) * w / 2, opts.gridUL.y - (j - 1) * h / 2),  #115 (line in Coconut source)
            (named)((i, j),  #114 (line in Coconut source)
            pointDiagram(origin)))  #113 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tick, None, lambda: {"int": lambda: int, "QDiagram": lambda: QDiagram})  #112 (line in Coconut source)


    return _coconut_tail_call_of(mconcat)([*(  #118 (line in Coconut source)
            line(opts.gridLR - opts.gridLL, opts.gridXColour, 0, j * h)  #120 (line in Coconut source)
            for j in range(m + 1)), *(  #121 (line in Coconut source)
            line(opts.gridUL - opts.gridLL, opts.gridYColour, i * w, 0)  #124 (line in Coconut source)
            for i in range(n + 1)),  #125 (line in Coconut source)
        *(tick(i, j) for i in range(2 * n + 3) for j in range(2 * m + 3))])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridWithHalves_)  #98 (line in Coconut source)


def placeDiagramOnGrid(d: QDiagram, points: _coconut.typing.Iterable[T.Any], grid: QDiagram) -> QDiagram:  #131 (line in Coconut source)
    """
    placeDiagramOnGrid :: IsName nm => QDiagram b V2 n Any -> [nm] -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- copies of d at all of the points that have those names
    """  #135 (line in Coconut source)
    return reduce(  #136 (line in Coconut source)
        lambda done, name: withName(name, _coconut_partial(_put, d), done), reversed(list(points)), grid)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placeDiagramOnGrid)  #131 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _put(d: QDiagram, at: Subdiagram, done: QDiagram) -> QDiagram:  #141 (line in Coconut source)
    return _coconut_tail_call_of(atop)(place(d, location(at)), done)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #141 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def annotate(  #145 (line in Coconut source)
    s: str,  #146 (line in Coconut source)
    txtPt: _coconut.typing.Callable[[str], QDiagram],  #147 (line in Coconut source)
    c: Colour,  #148 (line in Coconut source)
    n: int,  #149 (line in Coconut source)
    m: int,  #150 (line in Coconut source)
    grid: QDiagram  #151 (line in Coconut source)
    ) -> QDiagram:  #152 (line in Coconut source)
    """
    annotate
        :: String -> (String -> QDiagram b V2 n Any) -> Colour Double -> Int -> Int
        -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- writes something at (n, m), given a function that makes diagrams from text
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(withName)((n, m), _coconut_partial(_put, fillColor(c, txtPt(s))), grid)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #145 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def gridLine(u: T.Any, v: T.Any, grid: QDiagram) -> QDiagram:  #162 (line in Coconut source)
    """
    gridLine :: (IsName a, IsName b) => a -> b -> QDiagram c V2 n Any -> QDiagram c V2 n Any
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(gridLine_)(HighlightLineOpts(), u, v, grid)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridLine)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def gridLine_(opts: HighlightLineOpts, u: T.Any, v: T.Any, grid: QDiagram) -> QDiagram:  #169 (line in Coconut source)
    """
    gridLine'
        :: (IsName a, IsName b)
        => HighlightLineOpts n -> a -> b -> QDiagram c V2 n Any -> QDiagram c V2 n Any
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(withName)(  #175 (line in Coconut source)
        u,  #176 (line in Coconut source)
        lambda x, d: withName(  #177 (line in Coconut source)
            v,  #178 (line in Coconut source)
            lambda y, e: atop((  #179 (line in Coconut source)
                dashing)(  #183 (line in Coconut source)
                    opts.highLightLineDashingOnOff, opts.highLightLineDashingOffset,  #184 (line in Coconut source)
                (lineWidth)(opts.highLightLineWidth,  #182 (line in Coconut source)
                (lineColor)(opts.highLightLineColour, ((_coconut_op_U7e_U7e)(  #181 (line in Coconut source)
                location(x), location(y)))))),  #180 (line in Coconut source)
                e),  #186 (line in Coconut source)
            d),  #188 (line in Coconut source)
        grid)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridLine_)  #169 (line in Coconut source)


def gridLines(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])], grid: QDiagram) -> QDiagram:  #194 (line in Coconut source)
    """
    gridLines :: (IsName a, IsName b) => [(a, b)] -> QDiagram c V2 n Any -> QDiagram c V2 n Any
    """  #197 (line in Coconut source)
    return reduce(lambda d, pair: gridLine(*pair, d), reversed(list(pairs)), grid)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridLines)  #194 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "annotate",  #202 (line in Coconut source)
    "gridLine",  #203 (line in Coconut source)
    "gridLine_",  #204 (line in Coconut source)
    "gridLines",  #205 (line in Coconut source)
    "gridLineWidth",  #206 (line in Coconut source)
    "gridLL",  #207 (line in Coconut source)
    "gridLR",  #208 (line in Coconut source)
    "GridOpts",  #209 (line in Coconut source)
    "gridUL",  #210 (line in Coconut source)
    "gridWithHalves",  #211 (line in Coconut source)
    "gridWithHalves_",  #212 (line in Coconut source)
    "gridXColour",  #213 (line in Coconut source)
    "gridYColour",  #214 (line in Coconut source)
    "highLightLineColour",  #215 (line in Coconut source)
    "highLightLineDashingOffset",  #216 (line in Coconut source)
    "highLightLineDashingOnOff",  #217 (line in Coconut source)
    "HighlightLineOpts",  #218 (line in Coconut source)
    "highLightLineWidth",  #219 (line in Coconut source)
    "placeDiagramOnGrid"]  #220 (line in Coconut source)
