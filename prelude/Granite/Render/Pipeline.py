#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5499434c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Render/Pipeline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Render.Pipeline: from a chart to a scene: statistics, positions, scales, and
then the marks of each layer, in each panel.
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



import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Granite.Color import Black  #11 (line in Coconut source)
from prelude.Granite.Color import Blue  #11 (line in Coconut source)
from prelude.Granite.Color import BrightBlack  #11 (line in Coconut source)
from prelude.Granite.Color import BrightBlue  #11 (line in Coconut source)
from prelude.Granite.Color import BrightCyan  #11 (line in Coconut source)
from prelude.Granite.Color import BrightGreen  #11 (line in Coconut source)
from prelude.Granite.Color import BrightRed  #11 (line in Coconut source)
from prelude.Granite.Color import BrightYellow  #11 (line in Coconut source)
from prelude.Granite.Color import Color  #11 (line in Coconut source)
from prelude.Granite.Color import Default  #11 (line in Coconut source)
from prelude.Granite.Data.Frame import ColCat  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import DataFrame  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import columnAsNum  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import columnAsText  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import filterByRows  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import lookupColumn  #23 (line in Coconut source)
from prelude.Granite.Data.Frame import textOr  #23 (line in Coconut source)
from prelude.Granite.Internal.Util import truncatePx  #32 (line in Coconut source)
from prelude.Granite.Position import applyPosition  #33 (line in Coconut source)
from prelude.Granite.Position import places  #33 (line in Coconut source)
from prelude.Granite.Render.Chrome import AxisLayout  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import Margins  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import PlotBox  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import XLabelMode  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import axesMarks  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import axisLayout  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import computePlotBox  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import domainLabels  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import exactColor  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import legendMarks  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import polarPlace  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import titleMarks  #34 (line in Coconut source)
from prelude.Granite.Render.Chrome import xModeNoRotate  #34 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorMiddle  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import Mark  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MArc  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MCircle  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolygon  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolyline  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import MText  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import Point  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #49 (line in Coconut source)
from prelude.Granite.Render.Scene import TextStyle  #49 (line in Coconut source)
import prelude.Granite.Render.Svg as _Svg  #64 (line in Coconut source)
import prelude.Granite.Render.Terminal as _Terminal  #65 (line in Coconut source)
from prelude.Granite.Scale import TrainedScale  #66 (line in Coconut source)
from prelude.Granite.Scale import train  #66 (line in Coconut source)
from prelude.Granite.Spec import Chart  #67 (line in Coconut source)
from prelude.Granite.Spec import ColorSpec  #67 (line in Coconut source)
from prelude.Granite.Spec import ColumnRef  #67 (line in Coconut source)
from prelude.Granite.Spec import Coord  #67 (line in Coconut source)
from prelude.Granite.Spec import CoordCartesian  #67 (line in Coconut source)
from prelude.Granite.Spec import CoordFlip  #67 (line in Coconut source)
from prelude.Granite.Spec import CoordPolar  #67 (line in Coconut source)
from prelude.Granite.Spec import Facet  #67 (line in Coconut source)
from prelude.Granite.Spec import FacetGrid  #67 (line in Coconut source)
from prelude.Granite.Spec import FacetNull  #67 (line in Coconut source)
from prelude.Granite.Spec import FacetScales  #67 (line in Coconut source)
from prelude.Granite.Spec import FacetWrap  #67 (line in Coconut source)
from prelude.Granite.Spec import Geom  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomArc  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomBar  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomBoxplot  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomCol  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomDensity  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomErrorbar  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomHistogram  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomLine  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomPoint  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomRibbon  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomText  #67 (line in Coconut source)
from prelude.Granite.Spec import GeomTile  #67 (line in Coconut source)
from prelude.Granite.Spec import Layer  #67 (line in Coconut source)
from prelude.Granite.Spec import Mapping  #67 (line in Coconut source)
from prelude.Granite.Spec import NamedColor  #67 (line in Coconut source)
from prelude.Granite.Spec import Scale  #67 (line in Coconut source)
from prelude.Granite.Spec import ScalesFixed  #67 (line in Coconut source)
from prelude.Granite.Spec import ScalesFree  #67 (line in Coconut source)
from prelude.Granite.Spec import ScalesFreeX  #67 (line in Coconut source)
from prelude.Granite.Spec import ScalesFreeY  #67 (line in Coconut source)
from prelude.Granite.Spec import SColorContinuous  #67 (line in Coconut source)
from prelude.Granite.Spec import SColorDiscrete  #67 (line in Coconut source)
from prelude.Granite.Spec import SColorManual  #67 (line in Coconut source)
from prelude.Granite.Spec import SizeResponsive  #67 (line in Coconut source)
from prelude.Granite.Spec import Theme  #67 (line in Coconut source)
from prelude.Granite.Stat import applyStat  #107 (line in Coconut source)

#: where data is in the picture
if TYPE_CHECKING:  #110 (line in Coconut source)
    Projector = _coconut.TypeAliasType("Projector", '_coconut.typing.Callable[[float, float], Point]')  # type: _coconut.typing.TypeAlias  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    Projector = _coconut_type_alias('Projector', '_coconut.typing.Callable[[float, float], Point]', _coconut.globals())  #110 (line in Coconut source)


#: the colors of a layer's categories
if TYPE_CHECKING:  #113 (line in Coconut source)
    Colors = _coconut.TypeAliasType("Colors", '_coconut.typing.Optional[T.Mapping[str, ColorSpec]]')  # type: _coconut.typing.TypeAlias  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    Colors = _coconut_type_alias('Colors', '_coconut.typing.Optional[T.Mapping[str, ColorSpec]]', _coconut.globals())  #113 (line in Coconut source)



def renderChart(chart: Chart) -> (_coconut.typing.Tuple[str, str]):  #116 (line in Coconut source)
    """
    renderChart :: Chart -> (Text, Text)
    -- for a terminal, and as SVG
    """  #120 (line in Coconut source)
    return (renderChartTerminal(chart), renderChartSvg(chart))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChart)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def renderChartTerminal(chart: Chart) -> str:  #124 (line in Coconut source)
    """
    renderChartTerminal :: Chart -> Text
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_Terminal.renderScene)(chartToScene(chart))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChartTerminal)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def renderChartSvg(chart: Chart) -> str:  #131 (line in Coconut source)
    """
    renderChartSvg :: Chart -> Text
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(((  #135 (line in Coconut source)
        _Svg.renderSceneResponsive  #136 (line in Coconut source)
        if (isinstance)(chart.chartSize, SizeResponsive)  #137 (line in Coconut source)
        else _Svg.renderScene)))(  #138 (line in Coconut source)
        chartToScene(chart))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChartSvg)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def chartToScene(chart: Chart) -> Scene:  #142 (line in Coconut source)
    """
    chartToScene :: Chart -> Scene
    """  #145 (line in Coconut source)
    _coconut_where_theme_0 = chart.chartTheme  #159 (line in Coconut source)
    _coconut_where_colors_0 = [_layer_colors(chart, layer) for layer in chart.chartLayers]  #160 (line in Coconut source)
    _coconut_where_legend_0 = _legend(chart, _coconut_where_colors_0)  #161 (line in Coconut source)
    _coconut_where_layout_0 = _layout(chart, bool(_coconut_where_legend_0))  #162 (line in Coconut source)
    _coconut_where_box_0 = computePlotBox(  #163 (line in Coconut source)
        chart.chartSize,  #164 (line in Coconut source)
        _coconut_where_theme_0,  #165 (line in Coconut source)
        Margins(  #166 (line in Coconut source)
            bool(maybe("", ident, chart.chartTitle)),  #167 (line in Coconut source)
            bool(_coconut_where_legend_0), False,  #168 (line in Coconut source)
            _coconut_where_layout_0.alExtraBottom,  #170 (line in Coconut source)
            _coconut_where_layout_0.alLeftWanted))  #171 (line in Coconut source)


    return _coconut_tail_call_of(Scene)(  #146 (line in Coconut source)
        _coconut_where_box_0.boxSceneW,  #147 (line in Coconut source)
        _coconut_where_box_0.boxSceneH, (*(  #148 (line in Coconut source)
                mark  #151 (line in Coconut source)
                for panel in _panels(_coconut_where_theme_0, _coconut_where_box_0, chart)  #152 (line in Coconut source)
                for mark in _panel_marks(chart, _coconut_where_layout_0.alMode, _coconut_where_colors_0, panel)),  #153 (line in Coconut source)
            *titleMarks(_coconut_where_theme_0, _coconut_where_box_0, chart.chartTitle),  #155 (line in Coconut source)
            *legendMarks(_coconut_where_theme_0, _coconut_where_box_0, _coconut_where_legend_0)))  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chartToScene)  #142 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _layout(chart: Chart, legend: bool) -> AxisLayout:  #176 (line in Coconut source)
    _coconut_where_labels_0 = [domainLabels(scale) for scale in _scales(chart, chart, ScalesFixed())]  #187 (line in Coconut source)


    # Panels


    if (isinstance)(chart.chartCoord, CoordPolar):  #178 (line in Coconut source)
        return _coconut_tail_call_of(AxisLayout)(xModeNoRotate, 0, 0)  #177 (line in Coconut source)
    return _coconut_tail_call_of(axisLayout)(  #179 (line in Coconut source)
            chart.chartTheme,  #180 (line in Coconut source)
            chart.chartSize,  #181 (line in Coconut source)
            legend,  #182 (line in Coconut source)
            not isinstance(chart.chartFacet, FacetNull),  #183 (line in Coconut source)
            *(_coconut_where_labels_0[::-1] if (isinstance)(chart.chartCoord, CoordFlip) else _coconut_where_labels_0))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #176 (line in Coconut source)


class _Panel(_coconut.NamedTuple("_Panel", [("box", 'PlotBox'), ("label", 'str'), ("frame", 'DataFrame'), ("layers", '_coconut.typing.Sequence[Layer]'), ("xs", 'TrainedScale'), ("ys", 'TrainedScale')])):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('box', 'label', 'frame', 'layers', 'xs', 'ys')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        box: PlotBox  #193 (line in Coconut source)
        label: str  #193 (line in Coconut source)
        frame: DataFrame  #193 (line in Coconut source)
        layers: _coconut.typing.Sequence[Layer]  #193 (line in Coconut source)
        xs: TrainedScale  #193 (line in Coconut source)
        ys: TrainedScale  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (box, label, frame, layers, xs, ys,) = _coconut.data_field_getters(6)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('box', 'label', 'frame', 'layers', 'xs', 'ys'))  #193 (line in Coconut source)


def _panel_marks(  #203 (line in Coconut source)
    chart: Chart,  #204 (line in Coconut source)
    mode: XLabelMode,  #205 (line in Coconut source)
    colors: _coconut.typing.Sequence[Colors],  #206 (line in Coconut source)
    p: _Panel  #207 (line in Coconut source)
    ) -> T.List[Mark]:  #208 (line in Coconut source)
    _coconut_where_project_0 = _projector(chart.chartCoord, p.box, p.xs, p.ys)  #218 (line in Coconut source)


    return [  #209 (line in Coconut source)
        *axesMarks(chart.chartTheme, p.box, chart.chartCoord, mode, p.xs, p.ys), *(  #210 (line in Coconut source)
            mark  #212 (line in Coconut source)
            for i, (layer, found) in enumerate(zip(p.layers, colors))  #213 (line in Coconut source)
            for mark in _layer_marks(chart, p, _coconut_where_project_0, found, i, layer)),  #214 (line in Coconut source)
        *(_strip(chart.chartTheme, p.box, p.label) if p.label else [])]  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_panel_marks)  #203 (line in Coconut source)


def _strip(theme: Theme, box: PlotBox, label: str) -> T.List[Mark]:  #221 (line in Coconut source)
    """What a panel is of."""  #222 (line in Coconut source)
    return [  #223 (line in Coconut source)
        MText(  #224 (line in Coconut source)
            Point(box.boxX + box.boxW / 2, box.boxY - 4),  #225 (line in Coconut source)
            text,  #226 (line in Coconut source)
            TextStyle(  #227 (line in Coconut source)
                theme.themeTextColor.color  #228 (line in Coconut source)
                if (isinstance)(theme.themeTextColor, NamedColor)  #229 (line in Coconut source)
                else Default,  #230 (line in Coconut source)
                theme.themeFontSize,  #231 (line in Coconut source)
                AnchorMiddle(),  #232 (line in Coconut source)
                textTitle=title))  #233 (line in Coconut source)
        for text, title in [truncatePx(theme.themeFontSize, box.boxW, label),]]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip)  #221 (line in Coconut source)


def _panels(theme: Theme, box: PlotBox, chart: Chart) -> T.List[_Panel]:  #240 (line in Coconut source)
    _coconut_where_rows_0, _coconut_where_columns_0, _coconut_where_mode_0, _coconut_where_found_0 = _facets(chart.chartFacet, chart)  #248 (line in Coconut source)


    return ([_panel(chart, chart, ScalesFixed(), "", box),] if  #241 (line in Coconut source)
        not _coconut_where_found_0 else [  #243 (line in Coconut source)
            _panel(chart, part, _coconut_where_mode_0, label, cell)  #244 (line in Coconut source)
            for (label, part), cell in zip(_coconut_where_found_0, _cells(theme, box, _coconut_where_rows_0, _coconut_where_columns_0))])  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_panels)  #240 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    def _facets(facet: Facet, chart: Chart) -> (_coconut.typing.Tuple[int, int, FacetScales, T.List[(_coconut.typing.Tuple[str, Chart])]]):  #251 (line in Coconut source)
        """The rows and columns of panels, and each one's part of the chart."""  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(facet, _coconut.unhandled_data_type(FacetNull, 0)[0] or FacetNull) or _coconut.isinstance(facet, _coconut.unhandled_data_type(FacetWrap, 4)[0] or FacetWrap) or _coconut.isinstance(facet, _coconut.unhandled_data_type(FacetGrid, 3)[0] or FacetGrid):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(facet)  #251 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FacetNull, 'FacetNull', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FacetWrap, 'FacetWrap', 4)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FacetGrid, 'FacetGrid', 3)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(FacetNull, _coconut.typing.cast(FacetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(facet, _coconut_case_instance_0):  #254 (line in Coconut source)
            return (1, 1, ScalesFixed(), [])  #254 (line in Coconut source)
        if _coconut.isinstance(facet, FacetWrap):  #255 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(FacetWrap)(facet))[0]  #255 (line in Coconut source)
            columns = _coconut.data_fields_tuple(_coconut.fields_of(FacetWrap)(facet))[1]  #255 (line in Coconut source)
            rows = _coconut.data_fields_tuple(_coconut.fields_of(FacetWrap)(facet))[2]  #255 (line in Coconut source)
            _coconut_case_mode_0 = _coconut.data_fields_tuple(_coconut.fields_of(FacetWrap)(facet))[3]  #255 (line in Coconut source)
            _coconut_where_keys_0 = _keys(ref, chart)  #260 (line in Coconut source)
            return (*_wrapped(len(_coconut_where_keys_0), columns, rows),  #256 (line in Coconut source)
                _coconut_case_mode_0,  #257 (line in Coconut source)
                [(key, _only([(ref, key),], chart)) for key in _coconut_where_keys_0])  #258 (line in Coconut source)

        if _coconut.isinstance(facet, FacetGrid):  #261 (line in Coconut source)
            down = _coconut.data_fields_tuple(_coconut.fields_of(FacetGrid)(facet))[0]  #261 (line in Coconut source)
            across = _coconut.data_fields_tuple(_coconut.fields_of(FacetGrid)(facet))[1]  #261 (line in Coconut source)
            _coconut_case_mode_1 = _coconut.data_fields_tuple(_coconut.fields_of(FacetGrid)(facet))[2]  #261 (line in Coconut source)
            _coconut_where_rows_1 = _compound(down, chart.chartData)  #274 (line in Coconut source)
            _coconut_where_columns_1 = _compound(across, chart.chartData)  #275 (line in Coconut source)


            return (len(_coconut_where_rows_1),  #262 (line in Coconut source)
                len(_coconut_where_columns_1),  #263 (line in Coconut source)
                _coconut_case_mode_1, [(  #264 (line in Coconut source)
                        " | ".join(["\x00".join(_coconut_comp_key) for _coconut_comp_key in (row, column) if any(_coconut_comp_key)]),  #267 (line in Coconut source)
                        _only([*zip(down, row), *zip(across, column)], chart))  #268 (line in Coconut source)
                    for row in  #270 (line in Coconut source)
                    _coconut_where_rows_1 for column in _coconut_where_columns_1])  #271 (line in Coconut source)

        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_match_params('1 facet, chart', {"facet": 'Facet', "chart": 'Chart', "return": '(_coconut.typing.Tuple[int, int, FacetScales, T.List[(_coconut.typing.Tuple[str, Chart])]])'})  #251 (line in Coconut source)
    def _facets(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """The rows and columns of panels, and each one's part of the chart."""  #251 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_0:  #254 (line in Coconut source)
            if _coconut_match_args_len == 2:  #254 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FacetNull if TYPE_CHECKING or _coconut_type(FacetNull) is _coconut_type else _coconut_checkable(FacetNull)):  #254 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, FacetNull, 'FacetNull', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_0 = True  #254 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #254 (line in Coconut source)
                        _coconut_match_check_0 = None  #254 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, FacetNull, 'FacetNull', 0, ())  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)

                return (1, 1, ScalesFixed(), [])  #254 (line in Coconut source)

        if not _coconut_match_check_0:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chart" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chart")  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FacetWrap if TYPE_CHECKING or _coconut_type(FacetWrap) is _coconut_type else _coconut_checkable(FacetWrap)):  #255 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, FacetWrap, 'FacetWrap', 4)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    _coconut_match_set_name_chart = _coconut_match_temp_3  #255 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_4[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_columns = _coconut_match_temp_4[1]  #255 (line in Coconut source)
                        _coconut_match_set_name_rows = _coconut_match_temp_4[2]  #255 (line in Coconut source)
                        _coconut_match_set_name_mode = _coconut_match_temp_4[3]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_0 = True  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #255 (line in Coconut source)
                        _coconut_match_check_0 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, FacetWrap, 'FacetWrap', 4, ())  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #255 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #255 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #255 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #255 (line in Coconut source)
                chart = _coconut_match_set_name_chart  #255 (line in Coconut source)

                _coconut_where_keys_0 = _keys(ref, chart)  #260 (line in Coconut source)
                return (*_wrapped(len(_coconut_where_keys_0), columns, rows),  #256 (line in Coconut source)
                    mode,  #257 (line in Coconut source)
                    [(key, _only([(ref, key),], chart)) for key in _coconut_where_keys_0])  #258 (line in Coconut source)


        if not _coconut_match_check_0:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chart" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chart")  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, FacetGrid if TYPE_CHECKING or _coconut_type(FacetGrid) is _coconut_type else _coconut_checkable(FacetGrid)):  #261 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, FacetGrid, 'FacetGrid', 3)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    _coconut_match_set_name_chart = _coconut_match_temp_6  #261 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_down = _coconut_match_temp_7[0]  #261 (line in Coconut source)
                        _coconut_match_set_name_across = _coconut_match_temp_7[1]  #261 (line in Coconut source)
                        _coconut_match_set_name_mode = _coconut_match_temp_7[2]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_0 = True  #261 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #261 (line in Coconut source)
                        _coconut_match_check_0 = None  #261 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, FacetGrid, 'FacetGrid', 3, ())  #261 (line in Coconut source)
            if _coconut_match_check_0:  #261 (line in Coconut source)
                down = _coconut_match_set_name_down  #261 (line in Coconut source)
                across = _coconut_match_set_name_across  #261 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #261 (line in Coconut source)
                chart = _coconut_match_set_name_chart  #261 (line in Coconut source)

                _coconut_where_rows_1 = _compound(down, chart.chartData)  #274 (line in Coconut source)
                _coconut_where_columns_1 = _compound(across, chart.chartData)  #275 (line in Coconut source)


                return (len(_coconut_where_rows_1),  #262 (line in Coconut source)
                    len(_coconut_where_columns_1),  #263 (line in Coconut source)
                    mode, [(  #264 (line in Coconut source)
                            " | ".join(["\x00".join(_coconut_comp_key) for _coconut_comp_key in (row, column) if any(_coconut_comp_key)]),  #267 (line in Coconut source)
                            _only([*zip(down, row), *zip(across, column)], chart))  #268 (line in Coconut source)
                        for row in  #270 (line in Coconut source)
                        _coconut_where_rows_1 for column in _coconut_where_columns_1])  #271 (line in Coconut source)


        if not _coconut_match_check_0:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _facets', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #251 (line in Coconut source)




def _keys(ref: ColumnRef, chart: Chart) -> T.List[str]:  #278 (line in Coconut source)
    """What's in a column, of the chart's data or else of its layers'."""  #279 (line in Coconut source)
    _coconut_where_found_1, _coconut_where_others_0 = ([  #281 (line in Coconut source)
            columnAsText(column.x)  #283 (line in Coconut source)
            for frame in frames  #284 (line in Coconut source)
            for column in [lookupColumn(ref.name, frame),] if  #285 (line in Coconut source)
            (isinstance)(column, Just)]  #286 (line in Coconut source)
        for frames in (  #288 (line in Coconut source)
            [chart.chartData,], [  #289 (line in Coconut source)
                layer.layerData.x  #291 (line in Coconut source)
                for layer in chart.chartLayers  #292 (line in Coconut source)
                if (isinstance)(layer.layerData, Just)]))  #293 (line in Coconut source)


    return list(dict.fromkeys((key for texts in (_coconut_where_found_1[:1] or _coconut_where_others_0) for key in texts)))  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #278 (line in Coconut source)


def _compound(refs: _coconut.typing.Sequence[ColumnRef], frame: DataFrame) -> T.List[_coconut.typing.Sequence[str]]:  #299 (line in Coconut source)
    """What's in some columns together."""  #300 (line in Coconut source)
    return list(dict.fromkeys(zip(*(textOr("", Just(ref), frame, 0) for ref in refs)))) or [(),]  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compound)  #299 (line in Coconut source)


def _wrapped(n: int, columns: Maybe[int], rows: Maybe[int]) -> (_coconut.typing.Tuple[int, int]):  #304 (line in Coconut source)
    _coconut_where_across_0 = max(  #308 (line in Coconut source)
        1,  #309 (line in Coconut source)
        columns.x  #310 (line in Coconut source)
        if (isinstance)(columns, Just)  #311 (line in Coconut source)
        else -(-n // max(1, rows.x))  #312 (line in Coconut source)
        if (isinstance)(rows, Just)  #313 (line in Coconut source)
        else math.ceil(math.sqrt(n)))  #314 (line in Coconut source)


    return (max(1, rows.x) if (isinstance)(rows, Just) else -(-n // _coconut_where_across_0), _coconut_where_across_0)  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #304 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _only(keys: _coconut.typing.Sequence[(_coconut.typing.Tuple[ColumnRef, str])], chart: Chart) -> Chart:  #318 (line in Coconut source)
    """A chart of the rows where columns have some values."""  #319 (line in Coconut source)
    def _coconut_where_narrowed_0(frame: DataFrame) -> DataFrame:  #327 (line in Coconut source)
        return reduce(lambda df, key: _rows_with(key[0], key[1], df), keys, frame)  #328 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_narrowed_0, None, lambda: {"DataFrame": lambda: DataFrame})  #327 (line in Coconut source)


    return _coconut_tail_call_of(chart._replace)(  #320 (line in Coconut source)
        chartData=_coconut_where_narrowed_0(chart.chartData),  #321 (line in Coconut source)
        chartLayers=[  #322 (line in Coconut source)
            layer._replace(layerData=maybe(nothing, _coconut_base_compose(_coconut_where_narrowed_0, (Just, 0, False)), layer.layerData))  #323 (line in Coconut source)
            for layer in chart.chartLayers])  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #318 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _rows_with(ref: ColumnRef, key: str, df: DataFrame) -> DataFrame:  #331 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #332 (line in Coconut source)
        df,  #333 (line in Coconut source)
        lambda column: filterByRows(  #334 (line in Coconut source)
            [i for i, text in enumerate(columnAsText(column)) if text == key], df),  #335 (line in Coconut source)
        lookupColumn(ref.name, df))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_with)  #331 (line in Coconut source)


def _panel(  #341 (line in Coconut source)
    whole: Chart,  #342 (line in Coconut source)
    part: Chart,  #343 (line in Coconut source)
    mode: FacetScales,  #344 (line in Coconut source)
    label: str,  #345 (line in Coconut source)
    box: PlotBox  #346 (line in Coconut source)
    ) -> _Panel:  #347 (line in Coconut source)
    return _Panel(  #348 (line in Coconut source)
        box,  #349 (line in Coconut source)
        label,  #350 (line in Coconut source)
        part.chartData,  #351 (line in Coconut source)
        part.chartLayers,  #352 (line in Coconut source)
        *_scales(whole, part, mode))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_panel)  #341 (line in Coconut source)


def _cells(theme: Theme, box: PlotBox, rows: int, columns: int) -> T.List[PlotBox]:  #357 (line in Coconut source)
    _coconut_where_strip_0 = max(32, theme.themeFontSize * 2 + 10)  #368 (line in Coconut source)
    _coconut_where_gap_x_0, _coconut_where_gap_y_0 = 10, 14  #369 (line in Coconut source)
    _coconut_where_width_0 = box.boxW / columns  #370 (line in Coconut source)
    _coconut_where_height_0 = box.boxH / rows  #371 (line in Coconut source)


    # Scales


    return [  #358 (line in Coconut source)
        box._replace(  #359 (line in Coconut source)
            boxX=box.boxX + column * _coconut_where_width_0 + _coconut_where_gap_x_0 / 2,  #360 (line in Coconut source)
            boxY=box.boxY + row * _coconut_where_height_0 + _coconut_where_strip_0,  #361 (line in Coconut source)
            boxW=_coconut_where_width_0 - _coconut_where_gap_x_0,  #362 (line in Coconut source)
            boxH=_coconut_where_height_0 - _coconut_where_strip_0 - _coconut_where_gap_y_0)  #363 (line in Coconut source)
        for row in range(rows)  #365 (line in Coconut source)
        for column in range(columns)]  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #357 (line in Coconut source)


def _scales(  #377 (line in Coconut source)
    whole: Chart,  #378 (line in Coconut source)
    part: Chart,  #379 (line in Coconut source)
    mode: FacetScales) -> (  #380 (line in Coconut source)
    _coconut.typing.Tuple[TrainedScale, TrainedScale]):  #381 (line in Coconut source)
    """The axes of a panel, for its own data or for the whole chart's."""  #382 (line in Coconut source)
    return (  #383 (line in Coconut source)
        _axis(  #384 (line in Coconut source)
            whole.chartScales.scaleX,  #385 (line in Coconut source)
            part if (isinstance)(mode, (ScalesFreeX, ScalesFree)) else whole,  #386 (line in Coconut source)
            part,  #387 (line in Coconut source)
            True),  #388 (line in Coconut source)
        _axis(  #390 (line in Coconut source)
            whole.chartScales.scaleY,  #391 (line in Coconut source)
            part if (isinstance)(mode, (ScalesFreeY, ScalesFree)) else whole,  #392 (line in Coconut source)
            part,  #393 (line in Coconut source)
            False))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scales)  #377 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _axis(scale: Scale, of: Chart, part: Chart, across: bool) -> TrainedScale:  #399 (line in Coconut source)
    _coconut_where_trained_0 = train(scale, _range(of, across))  #406 (line in Coconut source)
    _coconut_where_labels_1 = next((  #407 (line in Coconut source)
            list(dict.fromkeys(cats))  #409 (line in Coconut source)
            for layer in part.chartLayers  #410 (line in Coconut source)
            for cats in [  #411 (line in Coconut source)
                _categories(  #412 (line in Coconut source)
                    _main_ref(across)(layer.layerMapping), _frame(part, layer)),]  #413 (line in Coconut source)
            if cats is not None),  #416 (line in Coconut source)
        None)  #418 (line in Coconut source)


    if _coconut_where_labels_1 is None:  #402 (line in Coconut source)
        return _coconut_where_trained_0  #402 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_trained_0._replace)(  #402 (line in Coconut source)
            tsBreaks=list(_coconut.map(float, range(len(_coconut_where_labels_1)))), tsLabels=_coconut_where_labels_1)  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_axis)  #399 (line in Coconut source)


def _main_ref(across: bool) -> (_coconut.typing.Callable[[Mapping], Maybe[ColumnRef]]):  #422 (line in Coconut source)
    return (((lambda _coconut_obj: _coconut_obj.aesX) if TYPE_CHECKING else _coconut.operator.attrgetter("aesX")) if across else ((lambda _coconut_obj: _coconut_obj.aesY) if TYPE_CHECKING else _coconut.operator.attrgetter("aesY")))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_main_ref)  #422 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _frame(chart: Chart, layer: Layer) -> DataFrame:  #427 (line in Coconut source)
    """A layer's own data, or else the chart's."""  #428 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(chart.chartData, layer.layerData)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #427 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _drawn(chart: Chart, layer: Layer) -> DataFrame:  #432 (line in Coconut source)
    """A layer's data as it's drawn, by its statistic and position."""  #433 (line in Coconut source)
    return _coconut_tail_call_of(applyPosition)(  #434 (line in Coconut source)
        layer.layerPosition,  #435 (line in Coconut source)
        layer.layerMapping,  #436 (line in Coconut source)
        applyStat(layer.layerStat, layer.layerMapping, _frame(chart, layer)))  #437 (line in Coconut source)


# the columns that statistics and positions make
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #432 (line in Coconut source)


_MADE = [  #442 (line in Coconut source)
    Just(ColumnRef(f"__{name}"))  #443 (line in Coconut source)
    for name in ("ymin", "q1", "median", "q3", "ymax", "ybase")]  #444 (line in Coconut source)


def _refs(m: Mapping, across: bool) -> _coconut.typing.Sequence[Maybe[ColumnRef]]:  #448 (line in Coconut source)
    """All of the columns that an axis is for."""  #449 (line in Coconut source)
    return [m.aesX,] if across else [m.aesY, m.aesYmin, m.aesYmax, *_MADE]  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refs)  #448 (line in Coconut source)


def _range(chart: Chart, across: bool) -> (_coconut.typing.Tuple[float, float]):  #453 (line in Coconut source)
    """What an axis has to show, with room for bars (which start at 0)."""  #454 (line in Coconut source)
    _coconut_where_drawn_0 = [(layer, _drawn(chart, layer)) for layer in chart.chartLayers]  #460 (line in Coconut source)
    _coconut_where_found_2 = [  #461 (line in Coconut source)
        v  #462 (line in Coconut source)
        for layer, frame in  #463 (line in Coconut source)
        _coconut_where_drawn_0 for ref in _refs(layer.layerMapping, across)  #464 (line in Coconut source)
        for v in _numbers(ref, frame)]  #465 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = (min(_coconut_where_found_2), max(_coconut_where_found_2)) if _coconut_where_found_2 else (0, 1)  #467 (line in Coconut source)
    _coconut_where_room_0 = max((  #468 (line in Coconut source)
            barWidth(widths) / 2  #470 (line in Coconut source)
            for layer, frame in  #471 (line in Coconut source)
            _coconut_where_drawn_0 if _is_wide(layer.layerGeom, across)  #472 (line in Coconut source)
            for widths in [_numbers(_main_ref(across)(layer.layerMapping), frame),]),  #473 (line in Coconut source)
        default=0)  #475 (line in Coconut source)
    _coconut_where_bases_0 = [] if across else [  #477 (line in Coconut source)
        min([0, *_numbers(Just(ColumnRef("__ybase")), frame)])  #478 (line in Coconut source)
        for layer, frame in  #479 (line in Coconut source)
        _coconut_where_drawn_0 if _is_bar(layer.layerGeom)]  #480 (line in Coconut source)


    return (  #455 (line in Coconut source)
        (min(_coconut_where_low_0 - _coconut_where_room_0, *_coconut_where_bases_0), max(_coconut_where_high_0 + _coconut_where_room_0, *_coconut_where_bases_0)) if _coconut_where_bases_0 else (_coconut_where_low_0 - _coconut_where_room_0, _coconut_where_high_0 + _coconut_where_room_0))  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #453 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _numbers(ref: Maybe[ColumnRef], frame: DataFrame) -> _coconut.typing.Sequence[float]:  #484 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((), ident, places(ref, frame))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #484 (line in Coconut source)


def _is_bar(geom: Geom) -> bool:  #488 (line in Coconut source)
    return (isinstance)(geom, (GeomBar, GeomCol, GeomHistogram))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bar)  #488 (line in Coconut source)


def _is_wide(geom: Geom, across: bool) -> bool:  #491 (line in Coconut source)
    """Whether marks are wider than the place that they're at."""  #492 (line in Coconut source)
    return (  #493 (line in Coconut source)
        (isinstance)(geom, GeomTile)  #494 (line in Coconut source)
        or across  #495 (line in Coconut source)
        and (_is_bar(geom) or (isinstance)(geom, (GeomBoxplot, GeomErrorbar))))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_wide)  #491 (line in Coconut source)


if TYPE_CHECKING:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def _projector(coord: Coord, box: PlotBox, xs: TrainedScale, ys: TrainedScale) -> Projector:  #500 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #500 (line in Coconut source)
            if _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordCartesian, 0)[0] or CoordCartesian) or _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordFlip, 0)[0] or CoordFlip) or _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordPolar, 3)[0] or CoordPolar):  #500 (line in Coconut source)
                pass  #500 (line in Coconut source)
            else:  #500 (line in Coconut source)
                _coconut.match_must_be_total(coord)  #500 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CoordCartesian, 'CoordCartesian', 0)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CoordFlip, 'CoordFlip', 0)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CoordPolar, 'CoordPolar', 3)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CoordCartesian, _coconut.typing.cast(CoordCartesian, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #502 (line in Coconut source)
        if _coconut.is_instance(coord, _coconut_case_instance_1):  #502 (line in Coconut source)
            return lambda x, y: Point(  #503 (line in Coconut source)
                box.boxX + xs.tsProject(x) * box.boxW,  #504 (line in Coconut source)
                box.boxY + box.boxH - ys.tsProject(y) * box.boxH)  #505 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(CoordFlip, _coconut.typing.cast(CoordFlip, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #507 (line in Coconut source)
        if _coconut.is_instance(coord, _coconut_case_instance_2):  #507 (line in Coconut source)
            return lambda x, y: Point(  #508 (line in Coconut source)
                box.boxX + ys.tsProject(y) * box.boxW,  #509 (line in Coconut source)
                box.boxY + xs.tsProject(x) * box.boxH)  #510 (line in Coconut source)
        if _coconut.isinstance(coord, CoordPolar):  #512 (line in Coconut source)
            aes = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[0]  #512 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[1]  #512 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[2]  #512 (line in Coconut source)
            return polarPlace(aes, start, way, box, xs, ys)  #513 (line in Coconut source)


        # Colors


        raise _coconut.NotImplementedError  #500 (line in Coconut source)
else:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    @_coconut_match_params('1 coord, box, xs, ys', {"coord": 'Coord', "box": 'PlotBox', "xs": 'TrainedScale', "ys": 'TrainedScale', "return": 'Projector'})  #500 (line in Coconut source)
    def _projector(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #500 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #500 (line in Coconut source)
        if not _coconut_match_check_1:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ys" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #502 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("box")  #502 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #502 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ys")  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CoordCartesian if TYPE_CHECKING or _coconut_type(CoordCartesian) is _coconut_type else _coconut_checkable(CoordCartesian)):  #502 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_8, CoordCartesian, 'CoordCartesian', 0)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_temp_9  #502 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #502 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_11  #502 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #502 (line in Coconut source)
                        if not _coconut_match_kwargs:  #502 (line in Coconut source)
                            _coconut_match_check_1 = True  #502 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #502 (line in Coconut source)
                        _coconut_match_check_1 = None  #502 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, CoordCartesian, 'CoordCartesian', 0, ())  #502 (line in Coconut source)
            if _coconut_match_check_1:  #502 (line in Coconut source)
                box = _coconut_match_set_name_box  #502 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #502 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #502 (line in Coconut source)

                return lambda x, y: Point(  #503 (line in Coconut source)
                    box.boxX + xs.tsProject(x) * box.boxW,  #504 (line in Coconut source)
                    box.boxY + box.boxH - ys.tsProject(y) * box.boxH)  #505 (line in Coconut source)

        if not _coconut_match_check_1:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ys" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("box")  #507 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #507 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ys")  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CoordFlip if TYPE_CHECKING or _coconut_type(CoordFlip) is _coconut_type else _coconut_checkable(CoordFlip)):  #507 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_13, CoordFlip, 'CoordFlip', 0)  # type: _coconut_matched_fields  #507 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_temp_14  #507 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_15  #507 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_16  #507 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_1 = True  #507 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #507 (line in Coconut source)
                        _coconut_match_check_1 = None  #507 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, CoordFlip, 'CoordFlip', 0, ())  #507 (line in Coconut source)
            if _coconut_match_check_1:  #507 (line in Coconut source)
                box = _coconut_match_set_name_box  #507 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #507 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #507 (line in Coconut source)

                return lambda x, y: Point(  #508 (line in Coconut source)
                    box.boxX + ys.tsProject(y) * box.boxW,  #509 (line in Coconut source)
                    box.boxY + xs.tsProject(x) * box.boxH)  #510 (line in Coconut source)

        if not _coconut_match_check_1:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #512 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ys" in _coconut_match_kwargs)):  #512 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("box")  #512 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #512 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ys")  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CoordPolar if TYPE_CHECKING or _coconut_type(CoordPolar) is _coconut_type else _coconut_checkable(CoordPolar)):  #512 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_18, CoordPolar, 'CoordPolar', 3)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_temp_19  #512 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_20  #512 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_21  #512 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #512 (line in Coconut source)
                        _coconut_match_set_name_aes = _coconut_match_temp_22[0]  #512 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_22[1]  #512 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_22[2]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_1 = True  #512 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #512 (line in Coconut source)
                        _coconut_match_check_1 = None  #512 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, CoordPolar, 'CoordPolar', 3, ())  #512 (line in Coconut source)
            if _coconut_match_check_1:  #512 (line in Coconut source)
                aes = _coconut_match_set_name_aes  #512 (line in Coconut source)
                start = _coconut_match_set_name_start  #512 (line in Coconut source)
                way = _coconut_match_set_name_way  #512 (line in Coconut source)
                box = _coconut_match_set_name_box  #512 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #512 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #512 (line in Coconut source)

                return _coconut_tail_call_of(polarPlace)(aes, start, way, box, xs, ys)  #513 (line in Coconut source)






        if not _coconut_match_check_1:  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _projector', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #500 (line in Coconut source)




def _categories(ref: Maybe[ColumnRef], frame: DataFrame) -> _coconut.typing.Optional[_coconut.typing.Sequence[str]]:  #519 (line in Coconut source)
    """A column of text."""  #520 (line in Coconut source)
    _coconut_where_found_3 = ref.__bind__(lambda r: lookupColumn(r.name, frame))  #524 (line in Coconut source)


    return (  #521 (line in Coconut source)
        _coconut_where_found_3.x.cats if (isinstance)(_coconut_where_found_3, Just) and (isinstance)(_coconut_where_found_3.x, ColCat) else None)  #522 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_categories)  #519 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def _fills(m: Mapping, frame: DataFrame) -> _coconut.typing.Optional[_coconut.typing.Sequence[str]]:  #527 (line in Coconut source)
    """The categories that bars are colored by."""  #528 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _categories(m.aesFill, frame)) is None:  #529 (line in Coconut source)
        return _coconut_tail_call_of(_categories)(m.aesColor, frame)  #529 (line in Coconut source)
    return __coconut_none_coalesce_0__  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fills)  #527 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _in_turn(palette: _coconut.typing.Sequence[ColorSpec], i: int) -> ColorSpec:  #532 (line in Coconut source)
    if palette:  #533 (line in Coconut source)
        return palette[i % len(palette)]  #533 (line in Coconut source)
    return _coconut_tail_call_of(NamedColor)(BrightBlue)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #532 (line in Coconut source)


def _layer_colors(chart: Chart, layer: Layer) -> Colors:  #536 (line in Coconut source)
    """A color for each category of a layer, if it has any."""  #537 (line in Coconut source)
    _coconut_where_bars_0 = _is_bar(layer.layerGeom)  #546 (line in Coconut source)
    _coconut_where_frame_0 = _frame(chart, layer)  #547 (line in Coconut source)
    _coconut_where_cats_0 = (  #548 (line in Coconut source)
        _categories(layer.layerMapping.aesColor, _coconut_where_frame_0) if  #549 (line in Coconut source)
        (isinstance)(layer.layerGeom, GeomPoint)  #550 (line in Coconut source)
        else _fills(layer.layerMapping, _coconut_where_frame_0) if  #551 (line in Coconut source)
        _coconut_where_bars_0 else None)  #553 (line in Coconut source)
    _coconut_where_chosen_0 = _chosen_fills(chart, chart.chartScales.scaleFill) if _coconut_where_bars_0 else _coconut_frozendict()  #555 (line in Coconut source)


    return (  #538 (line in Coconut source)
        None  #539 (line in Coconut source)
        if _coconut_where_cats_0 is None  #540 (line in Coconut source)
        else {  #541 (line in Coconut source)
            cat: _coconut_where_chosen_0.get(cat, _in_turn(chart.chartTheme.themePalette, i))  #542 (line in Coconut source)
            for i, cat in enumerate(dict.fromkeys(_coconut_where_cats_0))})  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer_colors)  #536 (line in Coconut source)


if TYPE_CHECKING:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def _chosen_fills(chart: Chart, scale: Maybe[Scale]) -> T.Mapping[str, ColorSpec]:  #558 (line in Coconut source)
        """The colors that the chart's scale gives to categories."""  #558 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SColorManual, 'SColorManual', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SColorDiscrete, 'SColorDiscrete', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        if _coconut.isinstance(scale, Just) and _coconut.bool():  #561 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(scale))[0]  #561 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, SColorManual)  #561 (line in Coconut source)
            table = _coconut.data_fields_tuple(_coconut.fields_of(SColorManual)(_coconut_case_item_0))[0]  #561 (line in Coconut source)
            return frozendict(tuple(reversed(table)))  #563 (line in Coconut source)
        if _coconut.isinstance(scale, Just) and _coconut.bool():  #564 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(scale))[0]  #564 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SColorDiscrete)  #564 (line in Coconut source)
            specs = _coconut.data_fields_tuple(_coconut.fields_of(SColorDiscrete)(_coconut_case_item_1))[0]  #564 (line in Coconut source)
            _coconut_where_cats_1 = dict.fromkeys(  #566 (line in Coconut source)
                (cat  #567 (line in Coconut source)
                for layer in chart.chartLayers  #568 (line in Coconut source)
                for cat in (((() if _coconut_x is None else _coconut_x) for _coconut_x in (_fills(layer.layerMapping, _frame(chart, layer)),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: (() if _coconut_x is None else _coconut_x))(_fills(layer.layerMapping, _frame(chart, layer))))))  #569 (line in Coconut source)
            return frozendict(zip(_coconut_where_cats_1, cycle(specs)))  #565 (line in Coconut source)

        return _coconut_frozendict()  #571 (line in Coconut source)


else:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    @_coconut_match_params('2 chart, scale', {"chart": 'Chart', "scale": 'Maybe[Scale]', "return": 'T.Mapping[str, ColorSpec]'})  #558 (line in Coconut source)
    def _chosen_fills(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
        """The colors that the chart's scale gives to categories."""  #558 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        if not TYPE_CHECKING:  #558 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_sentinel  #558 (line in Coconut source)
        if not _coconut_match_check_2:  #561 (line in Coconut source)
            if not TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #561 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #561 (line in Coconut source)
                if _coconut_match_args_len == 2:  #561 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #561 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #561 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #561 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_23[0]  #561 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_25, SColorManual if TYPE_CHECKING or _coconut_type(SColorManual) is _coconut_type else _coconut_checkable(SColorManual)):  #561 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, SColorManual, 'SColorManual', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                                if _coconut_match_temp_26 is not None:  #561 (line in Coconut source)
                                    _coconut_match_set_name_table = _coconut_match_temp_26[0]  #561 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                                        _coconut_match_check_2 = True  #561 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #561 (line in Coconut source)
                                    _coconut_match_check_2 = None  #561 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_25, SColorManual, 'SColorManual', 1, ())  #561 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #561 (line in Coconut source)
                            _coconut_match_check_2 = None  #561 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #561 (line in Coconut source)
                if _coconut_match_check_2:  #561 (line in Coconut source)
                    table = _coconut_match_set_name_table  #561 (line in Coconut source)
                    # (where the first one counts, if there are two for a category)
                    return _coconut_tail_call_of(frozendict)(tuple(reversed(table)))  #563 (line in Coconut source)

        if not _coconut_match_check_2:  #564 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #564 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("chart" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                    _coconut_match_set_name_chart = _coconut_match_args[0]  #564 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #564 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #564 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #564 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #564 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_28[0]  #564 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_29, SColorDiscrete if TYPE_CHECKING or _coconut_type(SColorDiscrete) is _coconut_type else _coconut_checkable(SColorDiscrete)):  #564 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, SColorDiscrete, 'SColorDiscrete', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                                if _coconut_match_temp_30 is not None:  #564 (line in Coconut source)
                                    _coconut_match_set_name_specs = _coconut_match_temp_30[0]  #564 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #564 (line in Coconut source)
                                        _coconut_match_check_2 = True  #564 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #564 (line in Coconut source)
                                    _coconut_match_check_2 = None  #564 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_29, SColorDiscrete, 'SColorDiscrete', 1, ())  #564 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #564 (line in Coconut source)
                            _coconut_match_check_2 = None  #564 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #564 (line in Coconut source)
                if _coconut_match_check_2:  #564 (line in Coconut source)
                    chart = _coconut_match_set_name_chart  #564 (line in Coconut source)
                    specs = _coconut_match_set_name_specs  #564 (line in Coconut source)

                    _coconut_where_cats_1 = dict.fromkeys(  #566 (line in Coconut source)
                        (cat  #567 (line in Coconut source)
                        for layer in chart.chartLayers  #568 (line in Coconut source)
                        for cat in (((() if _coconut_x is None else _coconut_x) for _coconut_x in (_fills(layer.layerMapping, _frame(chart, layer)),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: (() if _coconut_x is None else _coconut_x))(_fills(layer.layerMapping, _frame(chart, layer))))))  #569 (line in Coconut source)
                    return _coconut_tail_call_of(frozendict)(zip(_coconut_where_cats_1, cycle(specs)))  #565 (line in Coconut source)


        if not _coconut_match_check_2:  #571 (line in Coconut source)
            if _coconut_match_args_len == 2:  #571 (line in Coconut source)
                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                    _coconut_match_check_2 = True  #571 (line in Coconut source)
            if _coconut_match_check_2:  #571 (line in Coconut source)

                return _coconut_frozendict()  #571 (line in Coconut source)



        if not _coconut_match_check_2:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chosen_fills', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #558 (line in Coconut source)




def _legend(chart: Chart, colors: _coconut.typing.Sequence[Colors]) -> T.List[(_coconut.typing.Tuple[str, ColorSpec])]:  #574 (line in Coconut source)
    return [  #575 (line in Coconut source)
        entry  #576 (line in Coconut source)
        for i, (layer, found) in enumerate(zip(chart.chartLayers, colors))  #577 (line in Coconut source)
        if not isinstance(layer.layerGeom, (GeomText, GeomTile))  #578 (line in Coconut source)
        for entry in ([(  #579 (line in Coconut source)
                    maybe(f"series {i}", ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), layer.layerMapping.aesGroup),  #582 (line in Coconut source)
                    _in_turn(chart.chartTheme.themePalette, i)),]  #583 (line in Coconut source)
            if found is None  #586 (line in Coconut source)
            else found.items())]  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_legend)  #574 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def specToColor(spec: ColorSpec) -> Color:  #592 (line in Coconut source)
    """
    specToColor :: ColorSpec -> Color
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(exactColor)(spec, Black)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(specToColor)  #592 (line in Coconut source)


_HEAT = (Blue, BrightBlue, BrightCyan, BrightGreen, BrightYellow, BrightRed)  #599 (line in Coconut source)


def gradientColor(t: float) -> Color:  #602 (line in Coconut source)
    """
    gradientColor :: Double -> Color
    -- one of six, from cold to warm, for a part of the whole
    """  #606 (line in Coconut source)
    return _HEAT[math.floor(max(0, min(0.9999, t)) * len(_HEAT))]  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradientColor)  #602 (line in Coconut source)


if TYPE_CHECKING:  #610 (line in Coconut source)
    @_coconut_tco  #610 (line in Coconut source)
    def _heat_color(specs: _coconut.typing.Optional[_coconut.typing.Sequence[ColorSpec]], t: float) -> Color:  #610 (line in Coconut source)

        if specs is None:  #612 (line in Coconut source)
            return gradientColor(t)  #612 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((specs,)))  #613 (line in Coconut source)
        if _coconut.isinstance(specs, _coconut.abc.Sequence) and not _coconut.isinstance(specs, (_coconut.str, _coconut.bytes)) and _coconut.len(specs) == 0:  #613 (line in Coconut source)
            return gradientColor(t)  #613 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((specs,)))  #614 (line in Coconut source)
        if _coconut.isinstance(specs, _coconut.abc.Sequence) and not _coconut.isinstance(specs, (_coconut.str, _coconut.bytes)) and _coconut.len(specs) == 1:  #614 (line in Coconut source)
            spec = specs[0]  # pyright: ignore[reportGeneralTypeIssues]  #614 (line in Coconut source)
            return specToColor(spec)  #614 (line in Coconut source)
        _coconut_case_specs_0 = _coconut_sentinel  #615 (line in Coconut source)
        _coconut_where_at_0 = max(0, min(1, t)) * (len(_coconut_case_specs_0) - 1)  #622 (line in Coconut source)
        _coconut_where_i_0 = min(len(_coconut_case_specs_0) - 2, math.floor(_coconut_where_at_0))  #623 (line in Coconut source)


        # Layers


        return Color(*(  #616 (line in Coconut source)
                round(a + (_coconut_where_at_0 - _coconut_where_i_0) * (b - a))  #618 (line in Coconut source)
                for a, b in zip(specToColor(_coconut_case_specs_0[_coconut_where_i_0]), specToColor(_coconut_case_specs_0[_coconut_where_i_0 + 1]))))  #619 (line in Coconut source)

else:  #610 (line in Coconut source)
    @_coconut_tco  #610 (line in Coconut source)
    @_coconut_match_params('0 specs, t', {"specs": '_coconut.typing.Optional[_coconut.typing.Sequence[ColorSpec]]', "t": 'float', "return": 'Color'})  #610 (line in Coconut source)
    def _heat_color(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #610 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #610 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #610 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #610 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #610 (line in Coconut source)
        if not _coconut_match_check_3:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #612 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                if _coconut_match_args[0] is None:  #612 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #612 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_31  #612 (line in Coconut source)
                    if not _coconut_match_kwargs:  #612 (line in Coconut source)
                        _coconut_match_check_3 = True  #612 (line in Coconut source)
            if _coconut_match_check_3:  #612 (line in Coconut source)
                t = _coconut_match_set_name_t  #612 (line in Coconut source)

                return _coconut_tail_call_of(gradientColor)(t)  #612 (line in Coconut source)

        if not _coconut_match_check_3:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #613 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #613 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #613 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 0):  #613 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_33  #613 (line in Coconut source)
                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                        _coconut_match_check_3 = True  #613 (line in Coconut source)
            if _coconut_match_check_3:  #613 (line in Coconut source)
                t = _coconut_match_set_name_t  #613 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #613 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #613 (line in Coconut source)

                return _coconut_tail_call_of(gradientColor)(t)  #613 (line in Coconut source)

        if not _coconut_match_check_3:  #614 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #614 (line in Coconut source)
            if _coconut_match_args_len == 2:  #614 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #614 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 1):  #614 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_34[0]  #614 (line in Coconut source)
                    if not _coconut_match_kwargs:  #614 (line in Coconut source)
                        _coconut_match_check_3 = True  #614 (line in Coconut source)
            if _coconut_match_check_3:  #614 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #614 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #614 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([spec], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #614 (line in Coconut source)

                return _coconut_tail_call_of(specToColor)(spec)  #614 (line in Coconut source)

        if not _coconut_match_check_3:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("specs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("specs")  #615 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #615 (line in Coconut source)
                _coconut_match_set_name_specs = _coconut_match_temp_35  #615 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_36  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_3 = True  #615 (line in Coconut source)
            if _coconut_match_check_3:  #615 (line in Coconut source)
                specs = _coconut_match_set_name_specs  #615 (line in Coconut source)
                t = _coconut_match_set_name_t  #615 (line in Coconut source)

                _coconut_where_at_0 = max(0, min(1, t)) * (len(specs) - 1)  #622 (line in Coconut source)
                _coconut_where_i_0 = min(len(specs) - 2, math.floor(_coconut_where_at_0))  #623 (line in Coconut source)





                return _coconut_tail_call_of(Color)(*(  #616 (line in Coconut source)
                        round(a + (_coconut_where_at_0 - _coconut_where_i_0) * (b - a))  #618 (line in Coconut source)
                        for a, b in zip(specToColor(specs[_coconut_where_i_0]), specToColor(specs[_coconut_where_i_0 + 1]))))  #619 (line in Coconut source)


        if _coconut_match_check_3 is False:  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _heat_color', _coconut_match_args, _coconut_match_kwargs)  #610 (line in Coconut source)




class _Look(_coconut.NamedTuple("_Look", [("frame", 'DataFrame'), ("m", 'Mapping'), ("project", 'Projector'), ("box", 'PlotBox'), ("color", 'Color'), ("width", 'float'), ("radius", 'float'), ("points", '_coconut.typing.Sequence[Color]'), ("bars", '_coconut.typing.Sequence[Color]'), ("alphas", '_coconut.typing.Sequence[float]'), ("heat", '_coconut.typing.Optional[_coconut.typing.Sequence[ColorSpec]]'), ("fontSize", 'float'), ("palette", '_coconut.typing.Sequence[ColorSpec]')])):  #629 (line in Coconut source)
    """What a layer's geometry needs to know: its data, where it goes, and how it looks."""  #644 (line in Coconut source)

    __slots__ = ()  #629 (line in Coconut source)
    _coconut_is_data = True  #629 (line in Coconut source)
    __match_args__ = ('frame', 'm', 'project', 'box', 'color', 'width', 'radius', 'points', 'bars', 'alphas', 'heat', 'fontSize', 'palette')  #629 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #629 (line in Coconut source)
    def __eq__(self, other):  #629 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #629 (line in Coconut source)
    def __hash__(self):  #629 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #629 (line in Coconut source)
    if not TYPE_CHECKING:  #629 (line in Coconut source)
        frame: DataFrame  #629 (line in Coconut source)
        m: Mapping  #629 (line in Coconut source)
        project: Projector  #629 (line in Coconut source)
        box: PlotBox  #629 (line in Coconut source)
        color: Color  #629 (line in Coconut source)
        width: float  #629 (line in Coconut source)
        radius: float  #629 (line in Coconut source)
        points: _coconut.typing.Sequence[Color]  #629 (line in Coconut source)
        bars: _coconut.typing.Sequence[Color]  #629 (line in Coconut source)
        alphas: _coconut.typing.Sequence[float]  #629 (line in Coconut source)
        heat: _coconut.typing.Optional[_coconut.typing.Sequence[ColorSpec]]  #629 (line in Coconut source)
        fontSize: float  #629 (line in Coconut source)
        palette: _coconut.typing.Sequence[ColorSpec]  #629 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #629 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #629 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #629 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #629 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #629 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frame, m, project, box, color, width, radius, points, bars, alphas, heat, fontSize, palette,) = _coconut.data_field_getters(13)  #629 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #629 (line in Coconut source)

    @_coconut_tco  #646 (line in Coconut source)
    def column(self, name: str) -> Maybe[_coconut.typing.Sequence[float]]:  #646 (line in Coconut source)
        return _coconut_tail_call_of(lookupColumn(name, self.frame).__bind__)(columnAsNum)  #647 (line in Coconut source)


    @_coconut_tco  #649 (line in Coconut source)
    def at(self, ref: Maybe[ColumnRef]) -> Maybe[_coconut.typing.Sequence[float]]:  #649 (line in Coconut source)
        return _coconut_tail_call_of(places)(ref, self.frame)  #649 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frame', 'm', 'project', 'box', 'color', 'width', 'radius', 'points', 'bars', 'alphas', 'heat', 'fontSize', 'palette'))  #649 (line in Coconut source)

@_coconut_tco  #652 (line in Coconut source)
def _layer_marks(  #652 (line in Coconut source)
    chart: Chart,  #653 (line in Coconut source)
    p: _Panel,  #654 (line in Coconut source)
    project: Projector,  #655 (line in Coconut source)
    colors: Colors,  #656 (line in Coconut source)
    i: int,  #657 (line in Coconut source)
    layer: Layer) -> _coconut.typing.Sequence[Mark]:  #658 (line in Coconut source)
    _coconut_where_m_0 = layer.layerMapping  #680 (line in Coconut source)
    _coconut_where_looks_0 = layer.layerAesDef  #681 (line in Coconut source)
    _coconut_where_frame_1 = _drawn(chart._replace(chartData=p.frame), layer)  #682 (line in Coconut source)
    _coconut_where_color_0 = specToColor(  #683 (line in Coconut source)
        fromMaybe(_in_turn(chart.chartTheme.themePalette, i), _coconut_where_looks_0.defColor))  #684 (line in Coconut source)
    _coconut_where_heat_0 = chart.chartScales.scaleFill  #686 (line in Coconut source)


    return _coconut_tail_call_of(_marks)(  #660 (line in Coconut source)
        layer.layerGeom,  #661 (line in Coconut source)
        _Look(  #662 (line in Coconut source)
            frame=  #663 (line in Coconut source)
            _coconut_where_frame_1, m=_coconut_where_m_0,  #664 (line in Coconut source)
            project=project,  #665 (line in Coconut source)
            box=p.box,  #666 (line in Coconut source)
            color=_coconut_where_color_0,  #667 (line in Coconut source)
            width=fromMaybe(2, _coconut_where_looks_0.defLineWidth),  #668 (line in Coconut source)
            radius=fromMaybe(3, _coconut_where_looks_0.defSize),  #669 (line in Coconut source)
            points=_by_category(colors, _categories(_coconut_where_m_0.aesColor, _coconut_where_frame_1), _coconut_where_color_0),  #670 (line in Coconut source)
            bars=_by_category(colors, _fills(_coconut_where_m_0, _coconut_where_frame_1), _coconut_where_color_0),  #671 (line in Coconut source)
            alphas=_alphas(places(_coconut_where_m_0.aesAlpha, _coconut_where_frame_1), fromMaybe(1, _coconut_where_looks_0.defAlpha)),  #672 (line in Coconut source)
            heat=_coconut_where_heat_0.x.colors  #673 (line in Coconut source)
            if (isinstance)(_coconut_where_heat_0, Just) and (isinstance)(_coconut_where_heat_0.x, SColorContinuous)  #674 (line in Coconut source)
            else None,  #675 (line in Coconut source)
            fontSize=chart.chartTheme.themeFontSize,  #676 (line in Coconut source)
            palette=chart.chartTheme.themePalette))  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer_marks)  #652 (line in Coconut source)


def _by_category(colors: Colors, cats: _coconut.typing.Optional[_coconut.typing.Sequence[str]], color: Color) -> _coconut.typing.Sequence[Color]:  #689 (line in Coconut source)
    """The color of each row's category (or just one, for all of them)."""  #690 (line in Coconut source)
    return (  #691 (line in Coconut source)
        (color,)  #692 (line in Coconut source)
        if cats is None  #693 (line in Coconut source)
        else [  #694 (line in Coconut source)
            color if spec is None else specToColor(spec)  #695 (line in Coconut source)
            for cat in cats  #696 (line in Coconut source)
            for spec in [(None if colors is None else colors.get(cat)),]])  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_category)  #689 (line in Coconut source)


if TYPE_CHECKING:  #702 (line in Coconut source)
    def _alphas(found: Maybe[_coconut.typing.Sequence[float]], alpha: float) -> _coconut.typing.Sequence[float]:  #702 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #704 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #704 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #704 (line in Coconut source)
            if len(xs) > 0 and max(xs) > min(xs):  #704 (line in Coconut source)
                _coconut_where_low_1, _coconut_where_high_1 = min(xs), max(xs)  #706 (line in Coconut source)
                return [0.15 + 0.85 * (x - _coconut_where_low_1) / (_coconut_where_high_1 - _coconut_where_low_1) for x in xs]  #705 (line in Coconut source)

        return (alpha,)  #707 (line in Coconut source)


else:  #702 (line in Coconut source)
    @_coconut_match_params('1 found, alpha', {"found": 'Maybe[_coconut.typing.Sequence[float]]', "alpha": 'float', "return": '_coconut.typing.Sequence[float]'})  #702 (line in Coconut source)
    def _alphas(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #702 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #702 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #702 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #702 (line in Coconut source)
        if not _coconut_match_check_4:  #704 (line in Coconut source)
            if _coconut_match_args_len == 2:  #704 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #704 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #704 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #704 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #704 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_38[0]  #704 (line in Coconut source)
                        if not _coconut_match_kwargs:  #704 (line in Coconut source)
                            _coconut_match_check_4 = True  #704 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #704 (line in Coconut source)
                        _coconut_match_check_4 = None  #704 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_37, Just, 'Just', 1, ())  #704 (line in Coconut source)
            if _coconut_match_check_4:  #704 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #704 (line in Coconut source)
                if len(xs) > 0 and max(xs) > min(xs):  #704 (line in Coconut source)

                    _coconut_where_low_1, _coconut_where_high_1 = min(xs), max(xs)  #706 (line in Coconut source)
                    return [0.15 + 0.85 * (x - _coconut_where_low_1) / (_coconut_where_high_1 - _coconut_where_low_1) for x in xs]  #705 (line in Coconut source)

                else:  #704 (line in Coconut source)
                    _coconut_match_check_4 = False  #704 (line in Coconut source)

        if not _coconut_match_check_4:  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("alpha" in _coconut_match_kwargs)):  #707 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alpha")  #707 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_temp_39  #707 (line in Coconut source)
                if not _coconut_match_kwargs:  #707 (line in Coconut source)
                    _coconut_match_check_4 = True  #707 (line in Coconut source)
            if _coconut_match_check_4:  #707 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #707 (line in Coconut source)

                return (alpha,)  #707 (line in Coconut source)



        if not _coconut_match_check_4:  #702 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alphas', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #702 (line in Coconut source)




if TYPE_CHECKING:  #710 (line in Coconut source)
    @_coconut_tco  #710 (line in Coconut source)
    def _marks(geom: Geom, look: _Look) -> _coconut.typing.Sequence[Mark]:  #710 (line in Coconut source)
        """A geometry's marks, if it has all of the columns that it needs."""  #710 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, GeomPoint, 'GeomPoint', 0)  # type: _coconut_matched_fields  #713 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GeomLine, 'GeomLine', 0)  # type: _coconut_matched_fields  #714 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GeomDensity, 'GeomDensity', 0)  # type: _coconut_matched_fields  #715 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, GeomRibbon, 'GeomRibbon', 0)  # type: _coconut_matched_fields  #717 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, GeomErrorbar, 'GeomErrorbar', 0)  # type: _coconut_matched_fields  #719 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, GeomTile, 'GeomTile', 0)  # type: _coconut_matched_fields  #721 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, GeomBoxplot, 'GeomBoxplot', 0)  # type: _coconut_matched_fields  #722 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, GeomText, 'GeomText', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, GeomArc, 'GeomArc', 0)  # type: _coconut_matched_fields  #724 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(GeomPoint, _coconut.typing.cast(GeomPoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #713 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_3):  #713 (line in Coconut source)
            return _with(_points, look, look.m.aesX, look.m.aesY)  #713 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(GeomLine, _coconut.typing.cast(GeomLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #714 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_4):  #714 (line in Coconut source)
            return _with(_line, look, look.m.aesX, look.m.aesY)  #714 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(GeomDensity, _coconut.typing.cast(GeomDensity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #715 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_5):  #715 (line in Coconut source)
            return _with(_line, look._replace(width=2), look.m.aesX, look.m.aesY)  #716 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(GeomRibbon, _coconut.typing.cast(GeomRibbon, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #717 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_6):  #717 (line in Coconut source)
            return _with(_ribbon, look, look.m.aesX, look.m.aesYmin, look.m.aesYmax)  #718 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(GeomErrorbar, _coconut.typing.cast(GeomErrorbar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #719 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_7):  #719 (line in Coconut source)
            return _with(_error_bars, look, look.m.aesX, look.m.aesYmin, look.m.aesYmax)  #720 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(GeomTile, _coconut.typing.cast(GeomTile, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #721 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_8):  #721 (line in Coconut source)
            return _with(_tiles, look, look.m.aesX, look.m.aesY)  #721 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(GeomBoxplot, _coconut.typing.cast(GeomBoxplot, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #722 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_9):  #722 (line in Coconut source)
            return _with(_boxes, look, look.m.aesX, *_MADE[:5])  #722 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(GeomText, _coconut.typing.cast(GeomText, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #723 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_10):  #723 (line in Coconut source)
            return _with(_texts, look, look.m.aesX, look.m.aesY)  #723 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(GeomArc, _coconut.typing.cast(GeomArc, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.is_instance(geom, _coconut_case_instance_11):  #724 (line in Coconut source)
            return _with(_slices, look, look.m.aesY)  #724 (line in Coconut source)
        return _with(_bars, look, look.m.aesX, look.m.aesY)  #725 (line in Coconut source)


else:  #710 (line in Coconut source)
    @_coconut_tco  #710 (line in Coconut source)
    @_coconut_match_params('1 geom, look', {"geom": 'Geom', "look": '_Look', "return": '_coconut.typing.Sequence[Mark]'})  #710 (line in Coconut source)
    def _marks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #710 (line in Coconut source)
        """A geometry's marks, if it has all of the columns that it needs."""  #710 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #710 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #710 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #710 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #710 (line in Coconut source)
        if not _coconut_match_check_5:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #713 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #713 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #713 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, GeomPoint if TYPE_CHECKING or _coconut_type(GeomPoint) is _coconut_type else _coconut_checkable(GeomPoint)):  #713 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, GeomPoint, 'GeomPoint', 0)  # type: _coconut_matched_fields  #713 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_41  #713 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #713 (line in Coconut source)
                        if not _coconut_match_kwargs:  #713 (line in Coconut source)
                            _coconut_match_check_5 = True  #713 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #713 (line in Coconut source)
                        _coconut_match_check_5 = None  #713 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_40, GeomPoint, 'GeomPoint', 0, ())  #713 (line in Coconut source)
            if _coconut_match_check_5:  #713 (line in Coconut source)
                look = _coconut_match_set_name_look  #713 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_points, look, look.m.aesX, look.m.aesY)  #713 (line in Coconut source)

        if not _coconut_match_check_5:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #714 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #714 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, GeomLine if TYPE_CHECKING or _coconut_type(GeomLine) is _coconut_type else _coconut_checkable(GeomLine)):  #714 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, GeomLine, 'GeomLine', 0)  # type: _coconut_matched_fields  #714 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_44  #714 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #714 (line in Coconut source)
                        if not _coconut_match_kwargs:  #714 (line in Coconut source)
                            _coconut_match_check_5 = True  #714 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #714 (line in Coconut source)
                        _coconut_match_check_5 = None  #714 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_43, GeomLine, 'GeomLine', 0, ())  #714 (line in Coconut source)
            if _coconut_match_check_5:  #714 (line in Coconut source)
                look = _coconut_match_set_name_look  #714 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_line, look, look.m.aesX, look.m.aesY)  #714 (line in Coconut source)

        if not _coconut_match_check_5:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #715 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #715 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, GeomDensity if TYPE_CHECKING or _coconut_type(GeomDensity) is _coconut_type else _coconut_checkable(GeomDensity)):  #715 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, GeomDensity, 'GeomDensity', 0)  # type: _coconut_matched_fields  #715 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_47  #715 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #715 (line in Coconut source)
                        if not _coconut_match_kwargs:  #715 (line in Coconut source)
                            _coconut_match_check_5 = True  #715 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #715 (line in Coconut source)
                        _coconut_match_check_5 = None  #715 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_46, GeomDensity, 'GeomDensity', 0, ())  #715 (line in Coconut source)
            if _coconut_match_check_5:  #715 (line in Coconut source)
                look = _coconut_match_set_name_look  #715 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_line, look._replace(width=2), look.m.aesX, look.m.aesY)  #716 (line in Coconut source)

        if not _coconut_match_check_5:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #717 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #717 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #717 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #717 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, GeomRibbon if TYPE_CHECKING or _coconut_type(GeomRibbon) is _coconut_type else _coconut_checkable(GeomRibbon)):  #717 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, GeomRibbon, 'GeomRibbon', 0)  # type: _coconut_matched_fields  #717 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_50  #717 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #717 (line in Coconut source)
                        if not _coconut_match_kwargs:  #717 (line in Coconut source)
                            _coconut_match_check_5 = True  #717 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #717 (line in Coconut source)
                        _coconut_match_check_5 = None  #717 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_49, GeomRibbon, 'GeomRibbon', 0, ())  #717 (line in Coconut source)
            if _coconut_match_check_5:  #717 (line in Coconut source)
                look = _coconut_match_set_name_look  #717 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_ribbon, look, look.m.aesX, look.m.aesYmin, look.m.aesYmax)  #718 (line in Coconut source)

        if not _coconut_match_check_5:  #719 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #719 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #719 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #719 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #719 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, GeomErrorbar if TYPE_CHECKING or _coconut_type(GeomErrorbar) is _coconut_type else _coconut_checkable(GeomErrorbar)):  #719 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, GeomErrorbar, 'GeomErrorbar', 0)  # type: _coconut_matched_fields  #719 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_53  #719 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #719 (line in Coconut source)
                        if not _coconut_match_kwargs:  #719 (line in Coconut source)
                            _coconut_match_check_5 = True  #719 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #719 (line in Coconut source)
                        _coconut_match_check_5 = None  #719 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_52, GeomErrorbar, 'GeomErrorbar', 0, ())  #719 (line in Coconut source)
            if _coconut_match_check_5:  #719 (line in Coconut source)
                look = _coconut_match_set_name_look  #719 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_error_bars, look, look.m.aesX, look.m.aesYmin, look.m.aesYmax)  #720 (line in Coconut source)

        if not _coconut_match_check_5:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #721 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #721 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #721 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #721 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, GeomTile if TYPE_CHECKING or _coconut_type(GeomTile) is _coconut_type else _coconut_checkable(GeomTile)):  #721 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, GeomTile, 'GeomTile', 0)  # type: _coconut_matched_fields  #721 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_56  #721 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #721 (line in Coconut source)
                        if not _coconut_match_kwargs:  #721 (line in Coconut source)
                            _coconut_match_check_5 = True  #721 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #721 (line in Coconut source)
                        _coconut_match_check_5 = None  #721 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_55, GeomTile, 'GeomTile', 0, ())  #721 (line in Coconut source)
            if _coconut_match_check_5:  #721 (line in Coconut source)
                look = _coconut_match_set_name_look  #721 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_tiles, look, look.m.aesX, look.m.aesY)  #721 (line in Coconut source)

        if not _coconut_match_check_5:  #722 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #722 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #722 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #722 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, GeomBoxplot if TYPE_CHECKING or _coconut_type(GeomBoxplot) is _coconut_type else _coconut_checkable(GeomBoxplot)):  #722 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, GeomBoxplot, 'GeomBoxplot', 0)  # type: _coconut_matched_fields  #722 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_59  #722 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #722 (line in Coconut source)
                        if not _coconut_match_kwargs:  #722 (line in Coconut source)
                            _coconut_match_check_5 = True  #722 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #722 (line in Coconut source)
                        _coconut_match_check_5 = None  #722 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_58, GeomBoxplot, 'GeomBoxplot', 0, ())  #722 (line in Coconut source)
            if _coconut_match_check_5:  #722 (line in Coconut source)
                look = _coconut_match_set_name_look  #722 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_boxes, look, look.m.aesX, *_MADE[:5])  #722 (line in Coconut source)

        if not _coconut_match_check_5:  #723 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #723 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #723 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #723 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, GeomText if TYPE_CHECKING or _coconut_type(GeomText) is _coconut_type else _coconut_checkable(GeomText)):  #723 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_61, GeomText, 'GeomText', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_62  #723 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_5 = True  #723 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #723 (line in Coconut source)
                        _coconut_match_check_5 = None  #723 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_61, GeomText, 'GeomText', 0, ())  #723 (line in Coconut source)
            if _coconut_match_check_5:  #723 (line in Coconut source)
                look = _coconut_match_set_name_look  #723 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_texts, look, look.m.aesX, look.m.aesY)  #723 (line in Coconut source)

        if not _coconut_match_check_5:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #724 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, GeomArc if TYPE_CHECKING or _coconut_type(GeomArc) is _coconut_type else _coconut_checkable(GeomArc)):  #724 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_64, GeomArc, 'GeomArc', 0)  # type: _coconut_matched_fields  #724 (line in Coconut source)
                    _coconut_match_set_name_look = _coconut_match_temp_65  #724 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_5 = True  #724 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #724 (line in Coconut source)
                        _coconut_match_check_5 = None  #724 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_64, GeomArc, 'GeomArc', 0, ())  #724 (line in Coconut source)
            if _coconut_match_check_5:  #724 (line in Coconut source)
                look = _coconut_match_set_name_look  #724 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_slices, look, look.m.aesY)  #724 (line in Coconut source)

        if not _coconut_match_check_5:  #725 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #725 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("look" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("look")  #725 (line in Coconut source)
                _coconut_match_set_name_look = _coconut_match_temp_67  #725 (line in Coconut source)
                if not _coconut_match_kwargs:  #725 (line in Coconut source)
                    _coconut_match_check_5 = True  #725 (line in Coconut source)
            if _coconut_match_check_5:  #725 (line in Coconut source)
                look = _coconut_match_set_name_look  #725 (line in Coconut source)

                return _coconut_tail_call_of(_with)(_bars, look, look.m.aesX, look.m.aesY)  #725 (line in Coconut source)



        if not _coconut_match_check_5:  #710 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _marks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #710 (line in Coconut source)




@_coconut_tco  #728 (line in Coconut source)
def _with(func: _coconut.typing.Callable[..., _coconut.typing.Sequence[Mark]], look: _Look, *refs: Maybe[ColumnRef]) -> _coconut.typing.Sequence[Mark]:  #728 (line in Coconut source)
    """What a function makes of some columns, or nothing if any isn't there."""  #729 (line in Coconut source)
    _coconut_where_columns_2 = [look.at(ref) for ref in refs]  #735 (line in Coconut source)


    if all(((isinstance)(column, Just) for column in _coconut_where_columns_2)):  #732 (line in Coconut source)
        return _coconut_tail_call_of(func)(look, *(column.x for column in _coconut_where_columns_2 if (isinstance)(column, Just)))  #731 (line in Coconut source)
    return []  #732 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #728 (line in Coconut source)


def _points(look: _Look, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #738 (line in Coconut source)
    return [  #739 (line in Coconut source)
        MCircle(  #740 (line in Coconut source)
            look.project(x, y), look.radius, Style(styleFill=Just(c), styleFillOpacity=a))  #741 (line in Coconut source)
        for x, y, c, a in zip(xs, ys, _each(look.points), _each(look.alphas))]  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_points)  #738 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #747 (line in Coconut source)

def _each(xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #747 (line in Coconut source)
    """One for each row, or the only one for all of them."""  #748 (line in Coconut source)
    return cycle(xs) if len(xs) == 1 else xs  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #747 (line in Coconut source)


def _line(look: _Look, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #752 (line in Coconut source)
    return [  #753 (line in Coconut source)
        MPolyline(  #754 (line in Coconut source)
            [look.project(x, y) for x, y in sorted(zip(xs, ys), key=_coconut.operator.itemgetter((0)))],  #755 (line in Coconut source)
            Style(styleStroke=Just(look.color), styleStrokeWidth=look.width)),]  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #752 (line in Coconut source)


def _bars(look: _Look, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #761 (line in Coconut source)
    _coconut_where_half_0 = barWidth(xs) / 2  #766 (line in Coconut source)
    _coconut_where_found_4 = fromMaybe((), look.column("__ybase"))  #767 (line in Coconut source)
    _coconut_where_bases_1 = _coconut_where_found_4 if len(_coconut_where_found_4) == len(xs) else [0,] * len(xs)  #768 (line in Coconut source)


    return [  #762 (line in Coconut source)
        _rect(look, x - _coconut_where_half_0, y0, x + _coconut_where_half_0, y, color)  #763 (line in Coconut source)
        for x, y, y0, color in zip(xs, ys, _coconut_where_bases_1, cycle(look.bars))]  #764 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bars)  #761 (line in Coconut source)


def barWidth(xs: _coconut.typing.Sequence[float]) -> float:  #771 (line in Coconut source)
    """
    barWidth :: [Double] -> Double
    -- most of the least distance between two
    """  #775 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(set(xs))  #777 (line in Coconut source)
    _coconut_where_gaps_0 = [b - a for a, b in zip(_coconut_where_in_order_0, _coconut_where_in_order_0[1:]) if b - a > 1e-9]  #778 (line in Coconut source)


    return min(_coconut_where_gaps_0) * 0.8 if _coconut_where_gaps_0 else 0.8  #776 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(barWidth)  #771 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def _rect(  #781 (line in Coconut source)
    look: _Look,  #782 (line in Coconut source)
    x0: float,  #783 (line in Coconut source)
    y0: float,  #784 (line in Coconut source)
    x1: float,  #785 (line in Coconut source)
    y1: float,  #786 (line in Coconut source)
    color: Color  #787 (line in Coconut source)
    ) -> Mark:  #788 (line in Coconut source)
    _coconut_where_a_0 = look.project(x0, y0)  #793 (line in Coconut source)
    _coconut_where_b_0 = look.project(x1, y1)  #794 (line in Coconut source)


    return _coconut_tail_call_of(MRect)(  #789 (line in Coconut source)
        Rect(min(_coconut_where_a_0.x, _coconut_where_b_0.x), min(_coconut_where_a_0.y, _coconut_where_b_0.y), abs(_coconut_where_a_0.x - _coconut_where_b_0.x), abs(_coconut_where_a_0.y - _coconut_where_b_0.y)),  #790 (line in Coconut source)
        Style(styleFill=Just(color)))  #791 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rect)  #781 (line in Coconut source)


def _ribbon(look: _Look, xs: _coconut.typing.Sequence[float], lows: _coconut.typing.Sequence[float], highs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #797 (line in Coconut source)
    _coconut_where_rows_2 = sorted(zip(xs, lows, highs), key=_coconut.operator.itemgetter((0)))  #807 (line in Coconut source)


    return [  #798 (line in Coconut source)
        MPolygon([  #799 (line in Coconut source)
                *(look.project(x, high) for x, _, high in _coconut_where_rows_2),  #801 (line in Coconut source)
                *(look.project(x, low) for x, low, _ in reversed(_coconut_where_rows_2))],  #802 (line in Coconut source)
            Style(Just(look.color), Just(look.color), 1, 0.4)),]  #804 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ribbon)  #797 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def _stroke(look: _Look, width: float, *points: (_coconut.typing.Tuple[float, float])) -> Mark:  #810 (line in Coconut source)
    return _coconut_tail_call_of(MPolyline)(  #811 (line in Coconut source)
        [look.project(x, y) for x, y in points],  #812 (line in Coconut source)
        Style(styleStroke=Just(look.color), styleStrokeWidth=width))  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stroke)  #810 (line in Coconut source)


def _error_bars(look: _Look, xs: _coconut.typing.Sequence[float], lows: _coconut.typing.Sequence[float], highs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #817 (line in Coconut source)
    _coconut_where_half_1 = barWidth(xs) * 0.4 / 2  #827 (line in Coconut source)


    return [  #818 (line in Coconut source)
        mark  #819 (line in Coconut source)
        for x, low, high in zip(xs, lows, highs)  #820 (line in Coconut source)
        for mark in (  #821 (line in Coconut source)
            _stroke(look, 1.5, (x, low), (x, high)),  #822 (line in Coconut source)
            _stroke(look, 1.5, (x - _coconut_where_half_1, low), (x + _coconut_where_half_1, low)),  #823 (line in Coconut source)
            _stroke(look, 1.5, (x - _coconut_where_half_1, high), (x + _coconut_where_half_1, high)))]  #824 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_bars)  #817 (line in Coconut source)


def _tiles(look: _Look, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #830 (line in Coconut source)
    _coconut_where_half_x_0 = barWidth(xs) / 0.8 / 2  #846 (line in Coconut source)
    _coconut_where_half_y_0 = barWidth(ys) / 0.8 / 2  #847 (line in Coconut source)
    _coconut_where_values_0 = fromMaybe((), look.at(look.m.aesFill))  #848 (line in Coconut source)
    _coconut_where_low_2, _coconut_where_high_2 = min(_coconut_where_values_0, default=0), max(_coconut_where_values_0, default=1)  #849 (line in Coconut source)


    return [  #831 (line in Coconut source)
        _rect(  #832 (line in Coconut source)
            look,  #833 (line in Coconut source)
            x - _coconut_where_half_x_0,  #834 (line in Coconut source)
            y - _coconut_where_half_y_0,  #835 (line in Coconut source)
            x + _coconut_where_half_x_0,  #836 (line in Coconut source)
            y + _coconut_where_half_y_0,  #837 (line in Coconut source)
            _heat_color(  #838 (line in Coconut source)
                look.heat, 0.5 if _coconut_where_high_2 == _coconut_where_low_2 else (_coconut_where_values_0[i] - _coconut_where_low_2) / (_coconut_where_high_2 - _coconut_where_low_2))  #839 (line in Coconut source)
            if i < len(_coconut_where_values_0)  #841 (line in Coconut source)
            else look.color)  #842 (line in Coconut source)
        for i, (x, y) in enumerate(zip(xs, ys))]  #844 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiles)  #830 (line in Coconut source)


def _boxes(  #852 (line in Coconut source)
    look: _Look,  #853 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #854 (line in Coconut source)
    lows: _coconut.typing.Sequence[float],  #855 (line in Coconut source)
    firsts: _coconut.typing.Sequence[float],  #856 (line in Coconut source)
    middles: _coconut.typing.Sequence[float],  #857 (line in Coconut source)
    thirds: _coconut.typing.Sequence[float],  #858 (line in Coconut source)
    highs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #859 (line in Coconut source)
    _coconut_where_half_2 = barWidth(xs) / 2  #879 (line in Coconut source)


    return [  #861 (line in Coconut source)
        mark  #862 (line in Coconut source)
        for x, low, q1, middle, q3, high in zip(xs, lows, firsts, middles, thirds, highs)  #863 (line in Coconut source)
        for mark in (  #864 (line in Coconut source)
            MPolygon([  #865 (line in Coconut source)
                    look.project(x - _coconut_where_half_2, q1),  #867 (line in Coconut source)
                    look.project(x + _coconut_where_half_2, q1),  #868 (line in Coconut source)
                    look.project(x + _coconut_where_half_2, q3),  #869 (line in Coconut source)
                    look.project(x - _coconut_where_half_2, q3)],  #870 (line in Coconut source)
                Style(Just(look.color), Just(look.color), 1, 0.2)),  #872 (line in Coconut source)
            _stroke(look, 2, (x - _coconut_where_half_2, middle), (x + _coconut_where_half_2, middle)),  #874 (line in Coconut source)
            _stroke(look, 1, (x, q1), (x, low)),  #875 (line in Coconut source)
            _stroke(look, 1, (x, q3), (x, high)))]  #876 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boxes)  #852 (line in Coconut source)


def _texts(look: _Look, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #882 (line in Coconut source)
    return [  #883 (line in Coconut source)
        MText(  #884 (line in Coconut source)
            look.project(x, y),  #885 (line in Coconut source)
            label,  #886 (line in Coconut source)
            TextStyle(look.color, look.fontSize, AnchorMiddle()))  #887 (line in Coconut source)
        for x, y, label in zip(xs, ys, textOr("", look.m.aesLabel, look.frame, 0))]  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #882 (line in Coconut source)


def _slices(look: _Look, values: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Mark]:  #893 (line in Coconut source)
    _coconut_where_total_0 = sum(values)  #904 (line in Coconut source)
    _coconut_where_angles_0 = list(  #905 (line in Coconut source)
        scan(  #906 (line in Coconut source)
            (_coconut.operator.add),  #907 (line in Coconut source)
            [v / _coconut_where_total_0 * (2 * math.pi) if _coconut_where_total_0 else 0 for v in values],  #908 (line in Coconut source)
            -math.pi / 2))  #909 (line in Coconut source)


    return [  #894 (line in Coconut source)
        MArc(  #895 (line in Coconut source)
            Point(look.box.boxX + look.box.boxW / 2, look.box.boxY + look.box.boxH / 2),  #896 (line in Coconut source)
            min(look.box.boxW, look.box.boxH) / 2 * 0.9,  #897 (line in Coconut source)
            start,  #898 (line in Coconut source)
            end,  #899 (line in Coconut source)
            Style(Just(specToColor(_in_turn(look.palette, i))), Just(BrightBlack)))  #900 (line in Coconut source)
        for i, (start, end) in enumerate(zip(_coconut_where_angles_0, _coconut_where_angles_0[1:]))]  #902 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slices)  #893 (line in Coconut source)


__all__ = [  #914 (line in Coconut source)
    "barWidth",  #915 (line in Coconut source)
    "chartToScene",  #916 (line in Coconut source)
    "Colors",  #917 (line in Coconut source)
    "gradientColor",  #918 (line in Coconut source)
    "Projector",  #919 (line in Coconut source)
    "renderChart",  #920 (line in Coconut source)
    "renderChartSvg",  #921 (line in Coconut source)
    "renderChartTerminal",  #922 (line in Coconut source)
    "specToColor"]  #923 (line in Coconut source)
