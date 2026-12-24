#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb166855f

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_chart.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Chart package: geometry, axes, grids, plots, layouts, and drawing them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import datetime  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import xml.etree.ElementTree as ET  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import either  #10 (line in Coconut source)
from prelude import error  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.Control.Lens import set as put  #13 (line in Coconut source)
from prelude.Control.Monad.Operational import Return  #14 (line in Coconut source)
from prelude.Control.Monad.Operational import Then  #14 (line in Coconut source)
from prelude.Control.Monad.Operational import view  #14 (line in Coconut source)
from prelude.Data.Colour.Names import red  #15 (line in Coconut source)
from prelude.Data.Colour.Names import white  #15 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import AreaSpots  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import BarsStacked  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Candle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import ErrValue  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import FillStyle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import FontStyle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import HTA_Left  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LMax  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LMin  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LValue  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Layout  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutAxis  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutLR  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutPick_Legend  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutPick_PlotArea  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutPick_Title  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutPick_XBottomAxis  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LegendStyle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LineStyle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LogValue  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Percent  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PieChart  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PieItem  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PieLayout  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotBars  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotCandle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotErrBars  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotFillBetween  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotHidden  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotHist  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotIndex  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotLines  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotPoints  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotVectors  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Point  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Rect  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import StackedLayouts  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import VTA_Top  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Vector  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import addIndexes  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import addLabels  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import addMargins  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import arc  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import arcNeg  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import autoAxis  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import autoIndexAxis  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import close  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import defaultNormedPlotHist  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import hlinePlot  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import histToBins  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import invert  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import joinPlot  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import label  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import layout_all_font_styles  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import layout_foreground  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import makeLinesExplicit  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import mapPickFn  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import moveTo  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import plotHBars  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import polyline  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import rectPath  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import rotate  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import scale  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import scaledAxis  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import spacer  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import stepsInt  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import symErrPoint  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import toPlot  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import toRenderable  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import transformP  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import translate  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import vlinePlot  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import within  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import LinearAxisParams  #92 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import FileOptions  #93 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import cBackendToFile  #93 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import renderableToFile  #93 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import runBackendR  #93 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import toFile  #93 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import DrawText  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import FillPath  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetAlignments  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetTextSize  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import StrokePath  #100 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #108 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import vectorAlignmentFns  #108 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import bars  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import layout_title  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import layout_x_axis  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import laxis_generate  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import line  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import line_width  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import plot  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import plotLeft  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import plotRight  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import plot_lines_style  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import points  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import setColors  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import takeColor  #109 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import _coconut_op_U2e_U7e  #124 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Easy import _coconut_op_U2e_U7e_U3d  #124 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #125 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #125 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import identity  #125 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import above  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import aboveN  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import beside  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import besideN  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import empty  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import gridToRenderable  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import height  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import overlay  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tspan  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tval  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import weights  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import width  #126 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.SparkLine import SparkLine  #140 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.SparkLine import barSpark  #140 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.SparkLine import smoothSpark  #140 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.SparkLine import sparkSize  #140 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.SparkLine import sparkWidth  #140 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.State import execEC  #141 (line in Coconut source)
from prelude.Numeric.Histogram import binBounds  #142 (line in Coconut source)
from prelude.Numeric.Histogram import histValues  #142 (line in Coconut source)
from prelude.Numeric.Histogram import histWeightedValues  #142 (line in Coconut source)
from prelude.Numeric.Histogram import histWithBins  #142 (line in Coconut source)


# A backend that lists what's drawn, whose letters are all 6 wide and 10 high:


@_coconut_tco  #148 (line in Coconut source)
def drawn(program: BackendProgram[T.Any], done: _coconut.typing.Sequence[T.Any]=()) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]]):  #148 (line in Coconut source)
    """What a program gives, and the instructions that draw something, in order."""  #149 (line in Coconut source)
    while True:  #148 (line in Coconut source)
        _coconut_case_match_to_0 = view(program)  #149 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #151 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
            x = _coconut_sentinel  #151 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Return):  #151 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Return, 'Return', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #151 (line in Coconut source)
                _coconut_case_match_check_0 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_0:  #151 (line in Coconut source)
            x = _coconut_match_set_name_x  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            return (x, done)  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #153 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #153 (line in Coconut source)
                s = _coconut_sentinel  #153 (line in Coconut source)
                cont = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Then):  #153 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #153 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #153 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_1[1]  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, GetTextSize):  #153 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                s = _coconut_match_set_name_s  #153 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #153 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                try:  #154 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #154 (line in Coconut source)
                except _coconut.NameError:  #154 (line in Coconut source)
                    _coconut_tre_check_0 = False  #154 (line in Coconut source)
                if _coconut_tre_check_0:  #154 (line in Coconut source)
                    (program, done,) = (cont(TextSize(6 * len(s), 8, 2, 7, 10)), done,)  #154 (line in Coconut source)
                    continue  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(TextSize(6 * len(s), 8, 2, 7, 10)), done)  #154 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
            if not TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Then)  #155 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #155 (line in Coconut source)
                    cont = _coconut_sentinel  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Then):  #155 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #155 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_4[1]  #155 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, GetAlignments):  #155 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #155 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_0:  #155 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #155 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
                try:  #156 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #156 (line in Coconut source)
                except _coconut.NameError:  #156 (line in Coconut source)
                    _coconut_tre_check_0 = False  #156 (line in Coconut source)
                if _coconut_tre_check_0:  #156 (line in Coconut source)
                    (program, done,) = (cont(vectorAlignmentFns), done,)  #156 (line in Coconut source)
                    continue  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(vectorAlignmentFns), done)  #156 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #157 (line in Coconut source)
                    step = _coconut_sentinel  #157 (line in Coconut source)
                    cont = _coconut_sentinel  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Then):  #157 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_7[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_7[1]  #157 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_case_match_check_0:  #157 (line in Coconut source)
                    step = _coconut_match_set_name_step  #157 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #157 (line in Coconut source)
                if _coconut_case_match_check_0 and not ((isinstance)(step, (StrokePath, FillPath, DrawText))):  #157 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #157 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    assert (isinstance)(step, (StrokePath, FillPath, DrawText))  #157 (line in Coconut source)
                try:  #158 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #158 (line in Coconut source)
                except _coconut.NameError:  #158 (line in Coconut source)
                    _coconut_tre_check_0 = False  #158 (line in Coconut source)
                if _coconut_tre_check_0:  #158 (line in Coconut source)
                    (program, done,) = (cont(()), [*done, step],)  #158 (line in Coconut source)
                    continue  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(()), [*done, step])  #158 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #159 (line in Coconut source)
                step = _coconut_sentinel  #159 (line in Coconut source)
                cont = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Then):  #159 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #159 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_8[0]  #159 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_8[1]  #159 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_0:  #159 (line in Coconut source)
                step = _coconut_match_set_name_step  #159 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #159 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
                result, inside = drawn(step.program)  #160 (line in Coconut source)
                try:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #161 (line in Coconut source)
                except _coconut.NameError:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = False  #161 (line in Coconut source)
                if _coconut_tre_check_0:  #161 (line in Coconut source)
                    (program, done,) = (cont(result), [*done, step._replace(program=inside)],)  #161 (line in Coconut source)
                    continue  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(result), [*done, step._replace(program=inside)])  #161 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Then, 2)[0] or Then):  #150 (line in Coconut source)
                    _coconut.match_already_handled()  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #150 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #150 (line in Coconut source)
        return None  #148 (line in Coconut source)
_coconut_recursive_func_0 = drawn  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #148 (line in Coconut source)


def texts(steps: _coconut.typing.Iterable[T.Any]) -> T.List[str]:  #164 (line in Coconut source)
    """The texts among some instructions, and those inside of them."""  #165 (line in Coconut source)
    return [  #166 (line in Coconut source)
        s for step in steps  #167 (line in Coconut source)
        for s in (  #168 (line in Coconut source)
            [step.text,] if (isinstance)(step, DrawText) else [] if not (hasattr)(step, "program") else texts(step.program))]  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texts)  #164 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def rendered(x: T.Any, size: (_coconut.typing.Tuple[float, float])=(400, 300)) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]]):  #174 (line in Coconut source)
    return _coconut_tail_call_of(drawn)(toRenderable(x).render(size))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered)  #174 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def shown(x: T.Any) -> T.List[str]:  #177 (line in Coconut source)
    return _coconut_tail_call_of(texts)(rendered(x)[1])  #177 (line in Coconut source)


# Geometry:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #177 (line in Coconut source)


def test_geometry() -> None:  #183 (line in Coconut source)
    r = Rect(Point(0, 0), Point(3, 2))  #184 (line in Coconut source)
    assert (within)(Point(1, 1), r) and not (within)(Point(4, 1), r)  #185 (line in Coconut source)
    assert rectPath(r).steps == (*polyline([Point(0, 0), Point(0, 2), Point(3, 2), Point(3, 0)]).steps, *close.steps)  #186 (line in Coconut source)
    assert polyline([Point(0, 0), Point(1, 2)]).steps == (MoveTo(Point(0, 0)), LineTo(Point(1, 2)))  #187 (line in Coconut source)
    arcs = makeLinesExplicit(moveTo(Point(0, 0)).__mappend__(arc(Point(5, 0), 1, 0, math.pi))).steps  #188 (line in Coconut source)
    assert arcs[1] == LineTo(Point(6, 0))  #189 (line in Coconut source)
    assert len(makeLinesExplicit(arcNeg(Point(5, 0), 1, 0, -math.pi)).steps) == 1  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_geometry)  #183 (line in Coconut source)


def test_matrices() -> None:  #193 (line in Coconut source)
    m = (  #194 (line in Coconut source)
        (rotate)(math.pi / 2,  #198 (line in Coconut source)
        (scale)(Vector(2, 2),  #197 (line in Coconut source)
        (translate)(Vector(3, 4), identity))))  #196 (line in Coconut source)
    there = transformP(m, Point(1, 0))  #200 (line in Coconut source)
    assert (there.x, there.y) == pytest.approx((-8, 8))  #201 (line in Coconut source)
    back = transformP(invert(m), there)  #202 (line in Coconut source)
    assert (back.x, back.y) == pytest.approx((1, 0))  #203 (line in Coconut source)


# Axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matrices)  #193 (line in Coconut source)


def labels_of(xs: _coconut.typing.Sequence[T.Any]) -> T.List[str]:  #209 (line in Coconut source)
    return [s for row in autoAxis(xs).labels for _, s in row]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels_of)  #209 (line in Coconut source)


def test_number_axes() -> None:  #212 (line in Coconut source)
    assert labels_of([0.0, 1.0]) == ["0", "0.2", "0.4", "0.6", "0.8", "1"]  #213 (line in Coconut source)
    assert labels_of([0, 435]) == ["0", "100", "200", "300", "400", "500"]  #214 (line in Coconut source)
    assert labels_of([3, 3]) == ["2", "3", "4"]  #215 (line in Coconut source)
    assert labels_of([Percent(0.0), Percent(1.0)])[-1] == "100%"  #216 (line in Coconut source)
    assert labels_of([LogValue(1), LogValue(1000)]) == ["1", "5", "10", "50", "100", "500", "1000"]  #217 (line in Coconut source)
    assert list(stepsInt(5, (0, 7))) == [0, 2, 4, 6, 8]  #218 (line in Coconut source)
    axis = scaledAxis(LinearAxisParams(), (0.0, 10.0), [3.0,])  #219 (line in Coconut source)
    assert axis.viewport((100, 200), 5.0) == pytest.approx(150)  #220 (line in Coconut source)
    assert axis.tropweiv((100, 200), 150) == pytest.approx(5.0)  #221 (line in Coconut source)
# an int axis has no ticks beyond its labels
    ints = autoAxis([0, 12])  #223 (line in Coconut source)
    ends = [x for x, _ in ints.labels[0]]  #224 (line in Coconut source)
    assert all((ends[0] <= x <= ends[-1] for x, _ in ints.ticks))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_number_axes)  #212 (line in Coconut source)


@pytest.mark.parametrize("first, last, expected", [  #228 (line in Coconut source)
    (datetime.date(2025, 1, 3), datetime.date(2025, 4, 20), ["Jan-25", "Feb-25", "Mar-25", "Apr-25"]),  #229 (line in Coconut source)
    (fromGregorian(2025, 1, 3), fromGregorian(2025, 4, 20), ["Jan-25", "Feb-25", "Mar-25", "Apr-25"])])  #230 (line in Coconut source)
def test_time_axes(first: T.Any, last: T.Any, expected: _coconut.typing.Sequence[str]) -> None:  #232 (line in Coconut source)
    assert labels_of([first, last])[:4] == expected  #233 (line in Coconut source)
    axis = autoAxis([first, last])  #234 (line in Coconut source)
    assert type(axis.tropweiv((0, 100), 50)) is type(first)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time_axes)  #228 (line in Coconut source)


def test_index_axis() -> None:  #238 (line in Coconut source)
    axis = autoIndexAxis(["a", "b", "c"], [PlotIndex(0), PlotIndex(2)])  #239 (line in Coconut source)
    assert [s for _, s in axis.labels[0]] == ["a", "b", "c"]  #240 (line in Coconut source)
    assert addIndexes(["x", "y"]) == [(PlotIndex(0), "x"), (PlotIndex(1), "y")]  #241 (line in Coconut source)


# Grids and renderables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index_axis)  #238 (line in Coconut source)


def test_grids() -> None:  #247 (line in Coconut source)
    a, b = tval("a"), tval("b")  #248 (line in Coconut source)
    assert (width((beside)(a, b)), height((beside)(a, b))) == (2, 1)  #249 (line in Coconut source)
    assert (width((above)(a, b)), height((above)(a, b))) == (1, 2)  #250 (line in Coconut source)
    assert width(aboveN([besideN([a, b, a]), tspan("c", (3, 1))])) == 3  #251 (line in Coconut source)
    assert drawn(gridToRenderable(empty).minsize)[0] == (0, 0)  #252 (line in Coconut source)
    assert width(overlay(a, besideN([a, b]))) == 2  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grids)  #247 (line in Coconut source)


def test_grid_sizes() -> None:  #256 (line in Coconut source)
    cell = lambda name, w, h: mapPickFn(const(name), label(FontStyle(), HTA_Left(), VTA_Top(), "x" * w)) if h is None else (  #257 (line in Coconut source)
        spacer((w, h))._replace(render=(lambda size: pure(lambda p: Just((name, size))))))  #258 (line in Coconut source)
# what's left over goes to the one with a weight
    grid = besideN([tval(cell("left", 50, 20)), weights((1, 1), tval(cell("right", 30, 40)))])  #261 (line in Coconut source)
    pick, _ = drawn(gridToRenderable(grid).render((200, 100)))  #262 (line in Coconut source)
    assert drawn(gridToRenderable(grid).minsize)[0] == (80, 40)  #263 (line in Coconut source)
    assert pick(Point(10, 10)) == Just(("left", (50, 100)))  #264 (line in Coconut source)
    assert pick(Point(120, 10)) == Just(("right", (150, 100)))  #265 (line in Coconut source)
    margins = addMargins((1, 2, 3, 4), spacer((10, 20)))  #266 (line in Coconut source)
    assert drawn(margins.minsize)[0] == (17, 23)  #267 (line in Coconut source)


# Plots:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grid_sizes)  #256 (line in Coconut source)


def test_plots_have_values() -> None:  #273 (line in Coconut source)
    assert (  #274 (line in Coconut source)
        toPlot(PlotLines("", [[(1, 2), (3, 4)],], limit_values=[[(LMin(), LValue(9)), (LMax(), LValue(9))],])).all_points  #275 (line in Coconut source)
        == ([1, 3], [2, 4, 9, 9]))  #276 (line in Coconut source)
    assert toPlot(PlotPoints("", [(1, 2),])).all_points == ([1,], [2,])  #278 (line in Coconut source)
    assert toPlot(PlotFillBetween("", [(1, (2, 3)),])).all_points == ([1,], [2, 3])  #279 (line in Coconut source)
    assert toPlot(PlotHidden([5,], [6,])).all_points == ([5,], [6,])  #280 (line in Coconut source)
    assert toPlot(PlotCandle("", [Candle(1, 2, 3, 4, 5, 6),])).all_points == ([1,], [2, 6])  #281 (line in Coconut source)
    assert symErrPoint(1, 2, 0.5, 1).x == ErrValue(0.5, 1, 1.5)  #282 (line in Coconut source)
    assert toPlot(PlotErrBars("", [symErrPoint(1, 2, 0.5, 1),])).all_points == ([0.5, 1.5], [1, 3])  #283 (line in Coconut source)
    assert toPlot(AreaSpots("", [(1, 2, 3),])).all_points == ([1,], [2,])  #284 (line in Coconut source)
    assert toPlot(PlotVectors("", grid=[(1.0, 1.0),])).all_points == ([1.0,], [1.0,])  #285 (line in Coconut source)
    assert toPlot(PlotBars(["a",], [(0, [3, 4]), (1, [5, 6])])).all_points == ([0, 1], [0, 3, 4, 5, 6])  #286 (line in Coconut source)
    assert toPlot(PlotBars(["a",], [(0, [3, 4]),], style=BarsStacked())).all_points == ([0,], [0, 3, 7])  #287 (line in Coconut source)
    assert plotHBars(PlotBars(["a",], [(0, [3, 4]),])).all_points == ([0, 3, 4], [0,])  #288 (line in Coconut source)
    both = joinPlot(hlinePlot("h", LineStyle(), 1), vlinePlot("v", LineStyle(), 2))  #289 (line in Coconut source)
    assert both.all_points == ([2, 2], [1, 1]) and [title for title, _ in both.legend] == ["h", "v"]  #290 (line in Coconut source)
    with pytest.raises(TypeError, match="can't be plotted"):  #291 (line in Coconut source)
        toPlot("nothing")  # type: ignore  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plots_have_values)  #273 (line in Coconut source)


def test_histograms() -> None:  #295 (line in Coconut source)
    assert binBounds(0, 3, 4) == [(0, 0.75), (0.75, 1.5), (1.5, 2.25), (2.25, 3)]  #296 (line in Coconut source)
# (Haskell's examples)
    assert histValues(0, 3, 4, [0, 0, 1, 2, 2, 2, 3]) == [  #298 (line in Coconut source)
        ((0, 0.75), 2), ((0.75, 1.5), 1), ((1.5, 2.25), 3), ((2.25, 3), 1)]  #299 (line in Coconut source)
    assert [n for _, n in histWeightedValues(0, 2, 2, [(0.5, 0), (2, 0.5), (1, 1.5), (9, 7)])] == [2.5, 1]  #301 (line in Coconut source)
    assert histWithBins([(0, 1), (2, 3)], [(1, 0.5), (1, 1.5), (1, 3)]) == [((0, 1), 1), ((2, 3), 1)]  #302 (line in Coconut source)
    values = [0.0, 1.0, 1.0, 4.0]  #303 (line in Coconut source)
    assert [y for _, y in histToBins(PlotHist("", values, 2))] == [3, 1]  #304 (line in Coconut source)
    assert [y for _, y in histToBins(defaultNormedPlotHist._replace(values=values, bins=2))] == [3 / 8, 1 / 8]  #305 (line in Coconut source)
    assert histToBins(PlotHist("", values, 4, no_zeros=True, range=Just((0, 8)))) == [((0, 2), 3), ((4, 6), 1)]  #306 (line in Coconut source)
    assert histToBins(PlotHist("", [])) == []  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histograms)  #295 (line in Coconut source)


def test_bars_with_labels() -> None:  #310 (line in Coconut source)
    chart = Layout(plots=[PlotBars(["a", "b"], addLabels(addIndexes([[3, 4], [0, 6]]))),])  #311 (line in Coconut source)
# nothing is drawn for a zero
    assert shown(chart)[:3] == ["3", "4", "6"]  #313 (line in Coconut source)


# Layouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bars_with_labels)  #310 (line in Coconut source)


simple = Layout("The title", x_axis=LayoutAxis("across"), y_axis=LayoutAxis("up"), plots=[  #319 (line in Coconut source)
    PlotLines("first", [[(0.0, 0.0), (10.0, 5.0)],]), PlotPoints("second", [(5.0, 2.0),]), PlotPoints("", [(5.0, 2.0),])])  #320 (line in Coconut source)


def test_layout() -> None:  #324 (line in Coconut source)
    found = shown(simple)  #325 (line in Coconut source)
    assert {"The title", "across", "up", "first", "second", "0", "10", "5"} <= set(found)  #326 (line in Coconut source)
    assert found.count("The title") == found.count("first") == 1  #327 (line in Coconut source)
    no_legend = shown(simple._replace(legend=nothing))  #328 (line in Coconut source)
    assert "first" not in no_legend and "The title" in no_legend  #329 (line in Coconut source)
    assert "The title" not in shown(simple._replace(title=""))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout)  #324 (line in Coconut source)


def test_picking() -> None:  #333 (line in Coconut source)
    pick, _ = rendered(simple)  #334 (line in Coconut source)
    _coconut_case_match_to_1 = pick(Point(200, 100))  #335 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #336 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #336 (line in Coconut source)
        x = _coconut_sentinel  #336 (line in Coconut source)
        y = _coconut_sentinel  #336 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #336 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #336 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #336 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_10, LayoutPick_PlotArea):  #336 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LayoutPick_PlotArea, 'LayoutPick_PlotArea', 3)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #336 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11[0]  #336 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11[1]  #336 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #336 (line in Coconut source)
    if _coconut_case_match_check_1:  #336 (line in Coconut source)
        x = _coconut_match_set_name_x  #336 (line in Coconut source)
        y = _coconut_match_set_name_y  #336 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #336 (line in Coconut source)
        assert 0 < x < 10 and 0 < y < 5  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #338 (line in Coconut source)
        other = _coconut_case_match_to_1  #338 (line in Coconut source)
        assert False, other  #339 (line in Coconut source)
    found = {  #340 (line in Coconut source)
        type(p.x).__name__  #341 (line in Coconut source)
        for x in range(0, 400, 4)  #342 (line in Coconut source)
        for y in range(0, 300, 4)  #343 (line in Coconut source)
        for p in [pick(Point(x, y)),] if  #344 (line in Coconut source)
        (isinstance)(p, Just)}  #345 (line in Coconut source)
    assert found == {  #347 (line in Coconut source)
        type(LayoutPick_Title("")).__name__,  #348 (line in Coconut source)
        type(LayoutPick_Legend("")).__name__,  #349 (line in Coconut source)
        type(LayoutPick_XBottomAxis(0)).__name__,  #350 (line in Coconut source)
        "LayoutPick_YLeftAxis", "LayoutPick_PlotArea", "LayoutPick_XBottomAxisTitle", "LayoutPick_YLeftAxisTitle",}  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_picking)  #333 (line in Coconut source)


def test_reversed_axes() -> None:  #355 (line in Coconut source)
    pick, _ = rendered(simple._replace(y_axis=LayoutAxis("up", reverse=True)))  #356 (line in Coconut source)
    high, low = pick(Point(200, 60)).x, pick(Point(200, 200)).x  #357 (line in Coconut source)
    assert high.y1 < low.y1, _coconut_assert_msg('high.y1 < low.y1', 'high.y1', high.y1, 'low.y1', low.y1)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reversed_axes)  #355 (line in Coconut source)


def test_two_axes_and_stacks() -> None:  #361 (line in Coconut source)
    two = LayoutLR(  #362 (line in Coconut source)
        "two",  #363 (line in Coconut source)
        plots=[  #364 (line in Coconut source)
            Left(PlotLines("l", [[(0.0, 1.0), (1.0, 2.0)],])), Right(PlotLines("r", [[(0.0, 700.0), (1.0, 900.0)],]))])  #365 (line in Coconut source)
    assert {"l", "r", "1", "2", "700", "900"} <= set(shown(two))  #368 (line in Coconut source)
    stacked = StackedLayouts([simple, two])  #369 (line in Coconut source)
    assert {"The title", "two", "first", "l", "r"} <= set(shown(stacked))  #370 (line in Coconut source)
# one legend for all of them, or one each
    assert (  #372 (line in Coconut source)
        shown(stacked).count("first")  #373 (line in Coconut source)
        == shown(StackedLayouts([simple, two], compress_legend=False)).count("first")  #374 (line in Coconut source)
        == 1)  #375 (line in Coconut source)
    assert shown(StackedLayouts([])) == []  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_axes_and_stacks)  #361 (line in Coconut source)


def test_changing_styles() -> None:  #380 (line in Coconut source)
    bigger = put(layout_all_font_styles, FontStyle(size=20), simple)  #381 (line in Coconut source)
    assert bigger.title_style.size == bigger.x_axis.title_style.size == bigger.y_axis.style.label_style.size == 20  #382 (line in Coconut source)
    assert bigger.legend == Just(LegendStyle(label_style=FontStyle(size=20)))  #383 (line in Coconut source)
    colored = put(layout_foreground, red, simple)  #384 (line in Coconut source)
    assert colored.title_style.color == colored.x_axis.style.line_style.color == red  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_styles)  #380 (line in Coconut source)


def test_pie() -> None:  #388 (line in Coconut source)
    pie = PieLayout("pie", PieChart([PieItem("a", 1), PieItem("b", 2), PieItem("", 3)]))  #389 (line in Coconut source)
    assert shown(pie) == ["pie", "a", "b"]  #390 (line in Coconut source)
    assert shown(PieLayout("none", PieChart([]))) == ["none",]  #391 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pie)  #388 (line in Coconut source)


@do  #397 (line in Coconut source)
async def chart() -> T.Any:  #398 (line in Coconut source)
    await ((_coconut_op_U2e_U7e_U3d)(layout_title, "chart"))  #399 (line in Coconut source)
    await ((_coconut_op_U2e_U7e_U3d)(_coconut_forward_compose(laxis_generate, layout_x_axis), _coconut_partial(scaledAxis, LinearAxisParams(), (0.0, 20.0))))  #400 (line in Coconut source)
    await plot(line("one", [[(0.0, 1.0), (10.0, 2.0)],]))  #401 (line in Coconut source)
    await plot(line("two", [[(0.0, 1.0), (10.0, 2.0)],]).__fmap__((_coconut_op_U2e_U7e)(_coconut_forward_compose(line_width, plot_lines_style), 5)))  #402 (line in Coconut source)
    await plot(points("three", [(1.0, 1.0),]))  #403 (line in Coconut source)
    return plot(hlinePlot("", LineStyle(), 1.5))  #404 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(chart)  #397 (line in Coconut source)


def test_blocks() -> None:  #407 (line in Coconut source)
    made = execEC(chart())  #408 (line in Coconut source)
    assert made.title == "chart" and len(made.plots) == 4  #409 (line in Coconut source)
    assert {"one", "two", "three", "20"} <= set(shown(made))  #410 (line in Coconut source)

    @do  #412 (line in Coconut source)
    async def two_colors() -> T.Any:  #413 (line in Coconut source)
        await setColors([red, white])  #414 (line in Coconut source)
        taken = [await takeColor, await takeColor, await takeColor]  #415 (line in Coconut source)
        await ((_coconut_op_U2e_U7e_U3d)(layout_title, " ".join(("red" if c == red else "white" for c in taken))))  #416 (line in Coconut source)
        return plot(bars(["a", "b"], [(0, [1, 2]),]))  #417 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(two_colors, None, lambda: {"T": lambda: T})  #412 (line in Coconut source)


    assert execEC(two_colors()).title == "red white red"  #419 (line in Coconut source)

    @do  #421 (line in Coconut source)
    async def both() -> T.Any:  #422 (line in Coconut source)
        await plotLeft(line("l", [[(0.0, 1.0),],]))  #423 (line in Coconut source)
        return plotRight(line("r", [[(0.0, 1.0),],]))  #424 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"T": lambda: T})  #421 (line in Coconut source)


    assert [type(p) for p in execEC(both(), LayoutLR()).plots] == [Left, Right]  #426 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocks)  #407 (line in Coconut source)


def test_svg_file(tmp_path) -> None:  #432 (line in Coconut source)
    path = str(tmp_path / "chart.svg")  #433 (line in Coconut source)
    unIO(toFile(FileOptions(size=(300, 200)), path, chart()))  #434 (line in Coconut source)
    root = ET.parse(path).getroot()  #435 (line in Coconut source)
    assert (float(root.get("width") or 0), float(root.get("height") or 0)) == (300, 200)  #436 (line in Coconut source)
    assert {"chart", "one", "two", "three"} <= {"".join(x.itertext()) for x in root.iter() if x.tag.endswith("text")}  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_svg_file)  #432 (line in Coconut source)


def test_png_file(tmp_path) -> None:  #440 (line in Coconut source)
    from prelude.Codec.Picture import convertRGB8  #441 (line in Coconut source)
    from prelude.Codec.Picture import pixelAt  #441 (line in Coconut source)
    from prelude.Codec.Picture import readImage  #441 (line in Coconut source)

    path = str(tmp_path / "red.png")  #443 (line in Coconut source)
    r = toRenderable(  #444 (line in Coconut source)
        Layout(background=FillStyle(red), plots=[PlotPoints("", [(1.0, 1.0),]),], plot_background=Just(FillStyle(white))))  #445 (line in Coconut source)
    pick = unIO(renderableToFile(FileOptions(size=(200, 150)), path, r))  #447 (line in Coconut source)
    image = (either)(error, convertRGB8, unIO(readImage(path)))  #448 (line in Coconut source)
    assert (image.imageWidth, image.imageHeight) == (200, 150)  #449 (line in Coconut source)
    assert tuple(pixelAt(image, 1, 1)) == (255, 0, 0)  #450 (line in Coconut source)
    inside = [Point(x, y) for x in range(200) for y in range(150) if (isinstance)(pick(Point(x, y)), Just)]  #451 (line in Coconut source)
    assert inside  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_png_file)  #440 (line in Coconut source)


def test_sparklines(tmp_path) -> None:  #455 (line in Coconut source)
    spark = SparkLine(smoothSpark, [3, 5, 8, 6])  #456 (line in Coconut source)
    assert sparkSize(spark) == (10, 20) and sparkWidth(SparkLine(barSpark, [1, 2, 3])) == 14  #457 (line in Coconut source)
    picture, _ = runBackendR(sparkSize(spark), toRenderable(spark))  #458 (line in Coconut source)
    assert len(rendered(spark)[1]) == 5  #459 (line in Coconut source)
    assert len(rendered(SparkLine(barSpark, []))[1]) >= 1  #460 (line in Coconut source)
    assert picture is not None, _coconut_assert_msg('picture is not None', 'picture', picture)  #461 (line in Coconut source)
    assert (  #462 (line in Coconut source)
        unIO(cBackendToFile(FileOptions((10, 20)), toRenderable(spark).render((10, 20)), str(tmp_path / "x.svg")))(  #463 (line in Coconut source)
            Point(0, 0))  #464 (line in Coconut source)
        == nothing)  #466 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sparklines)  #455 (line in Coconut source)
