#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c18a0a5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_chart.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Chart package: geometry, axes, grids, plots, layouts, and drawing them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import datetime  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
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
from prelude.Graphics.Rendering.Chart.State import execEC  #147 (line in Coconut source)
from prelude.Numeric.Histogram import binBounds  #148 (line in Coconut source)
from prelude.Numeric.Histogram import histValues  #148 (line in Coconut source)
from prelude.Numeric.Histogram import histWeightedValues  #148 (line in Coconut source)
from prelude.Numeric.Histogram import histWithBins  #148 (line in Coconut source)


# A backend that lists what's drawn, whose letters are all 6 wide and 10 high:


@_coconut_tco  #159 (line in Coconut source)
def drawn(program: BackendProgram[T.Any], done: _coconut.typing.Sequence[T.Any]=()) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]]):  #159 (line in Coconut source)
    """What a program gives, and the instructions that draw something, in order."""  #160 (line in Coconut source)
    while True:  #159 (line in Coconut source)
        _coconut_case_match_to_0 = view(program)  #160 (line in Coconut source)
        if not TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #162 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #162 (line in Coconut source)
            x = _coconut.unmatched  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #162 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Return, 'Return', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #162 (line in Coconut source)
                _coconut_case_match_check_0 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_0:  #162 (line in Coconut source)
            x = _coconut_match_set_name_x  #162 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
            return (x, done)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if not TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #164 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut.unmatched  #164 (line in Coconut source)
                    s = _coconut.unmatched  #164 (line in Coconut source)
                    cont = _coconut.unmatched  #164 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))):  #164 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #164 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #164 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, GetTextSize if TYPE_CHECKING or _coconut_type(GetTextSize) is _coconut_type else _coconut_checkable(GetTextSize)):  #164 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #164 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_3[0]  #164 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_case_match_check_0:  #164 (line in Coconut source)
                    s = _coconut_match_set_name_s  #164 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #164 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
                try:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #165 (line in Coconut source)
                except _coconut.NameError:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = False  #165 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                    (program, done,) = (cont(TextSize(6 * len(s), 8, 2, 7, 10)), done,)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(TextSize(6 * len(s), 8, 2, 7, 10)), done)  #165 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut.unmatched  #166 (line in Coconut source)
                    cont = _coconut.unmatched  #166 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))):  #166 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #166 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_4[1]  #166 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, GetAlignments if TYPE_CHECKING or _coconut_type(GetAlignments) is _coconut_type else _coconut_checkable(GetAlignments)):  #166 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #166 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_case_match_check_0:  #166 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                    (program, done,) = (cont(vectorAlignmentFns), done,)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(vectorAlignmentFns), done)  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #168 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut.unmatched  #168 (line in Coconut source)
                    step = _coconut.unmatched  #168 (line in Coconut source)
                    cont = _coconut.unmatched  #168 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))):  #168 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_7[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_7[1]  #168 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_0:  #168 (line in Coconut source)
                    step = _coconut_match_set_name_step  #168 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #168 (line in Coconut source)
                if _coconut_case_match_check_0 and not ((isinstance)(step, (StrokePath, FillPath, DrawText))):  #168 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #168 (line in Coconut source)
                    if not TYPE_CHECKING:  #168 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))  #168 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    assert (isinstance)(step, (StrokePath, FillPath, DrawText))  #168 (line in Coconut source)
                try:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #169 (line in Coconut source)
                except _coconut.NameError:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = False  #169 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #169 (line in Coconut source)
                    (program, done,) = (cont(()), [*done, step],)  #169 (line in Coconut source)
                    continue  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(()), [*done, step])  #169 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #170 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut.unmatched  #170 (line in Coconut source)
                    step = _coconut.unmatched  #170 (line in Coconut source)
                    cont = _coconut.unmatched  #170 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then))):  #170 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_8[0]  #170 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_8[1]  #170 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #170 (line in Coconut source)
                if _coconut_case_match_check_0:  #170 (line in Coconut source)
                    step = _coconut_match_set_name_step  #170 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
                result, inside = drawn(step.program)  #171 (line in Coconut source)
                try:  #172 (line in Coconut source)
                    _coconut_tre_check_0 = drawn is _coconut_recursive_func_0  #172 (line in Coconut source)
                except _coconut.NameError:  #172 (line in Coconut source)
                    _coconut_tre_check_0 = False  #172 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #172 (line in Coconut source)
                    (program, done,) = (cont(result), [*done, step._replace(program=inside)],)  #172 (line in Coconut source)
                    continue  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    return _coconut_tail_call_of(drawn)(cont(result), [*done, step._replace(program=inside)])  #172 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                step = cont = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Then, 2)[0] or Then):  #161 (line in Coconut source)
                    _coconut.match_already_handled()  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #161 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #161 (line in Coconut source)
        return None  #159 (line in Coconut source)
_coconut_recursive_func_0 = drawn  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #159 (line in Coconut source)


def texts(steps: _coconut.typing.Iterable[T.Any]) -> T.List[str]:  #175 (line in Coconut source)
    """The texts among some instructions, and those inside of them."""  #176 (line in Coconut source)
    return [  #177 (line in Coconut source)
        s for step in steps  #178 (line in Coconut source)
        for s in (  #179 (line in Coconut source)
            [step.text,] if  #180 (line in Coconut source)
            (isinstance)(step, DrawText) else [] if  #181 (line in Coconut source)
            not (hasattr)(step, "program")  #183 (line in Coconut source)
            else texts(step.program))]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texts)  #175 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def rendered(  #189 (line in Coconut source)
    x: T.Any,  #190 (line in Coconut source)
    size: (_coconut.typing.Tuple[float, float])=(400, 300)) -> (  #191 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]]):  #192 (line in Coconut source)
    return _coconut_tail_call_of(drawn)(toRenderable(x).render(size))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered)  #189 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def shown(x: T.Any) -> T.List[str]:  #195 (line in Coconut source)
    return _coconut_tail_call_of(texts)(rendered(x)[1])  #195 (line in Coconut source)


# Geometry:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #195 (line in Coconut source)


def test_geometry() -> None:  #201 (line in Coconut source)
    r = Rect(Point(0, 0), Point(3, 2))  #202 (line in Coconut source)
    assert (within)(Point(1, 1), r) and not (within)(Point(4, 1), r)  #203 (line in Coconut source)
    assert rectPath(r).steps == (  #204 (line in Coconut source)
        *polyline([Point(0, 0), Point(0, 2), Point(3, 2), Point(3, 0)]).steps,  #205 (line in Coconut source)
        *close.steps)  #206 (line in Coconut source)
    assert polyline([Point(0, 0), Point(1, 2)]).steps == (  #208 (line in Coconut source)
        MoveTo(Point(0, 0)), LineTo(Point(1, 2)))  #209 (line in Coconut source)
    arcs = makeLinesExplicit(  #211 (line in Coconut source)
        moveTo(Point(0, 0)).__mappend__(arc(Point(5, 0), 1, 0, math.pi))  #212 (line in Coconut source)
        ).steps  #213 (line in Coconut source)
    assert arcs[1] == LineTo(Point(6, 0))  #214 (line in Coconut source)
    assert len(makeLinesExplicit(arcNeg(Point(5, 0), 1, 0, -math.pi)).steps) == 1  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_geometry)  #201 (line in Coconut source)


def test_matrices() -> None:  #218 (line in Coconut source)
    m = (  #219 (line in Coconut source)
        (rotate)(math.pi / 2,  #223 (line in Coconut source)
        (scale)(Vector(2, 2),  #222 (line in Coconut source)
        (translate)(Vector(3, 4), identity))))  #221 (line in Coconut source)
    there = transformP(m, Point(1, 0))  #225 (line in Coconut source)
    assert (there.x, there.y) == pytest.approx((-8, 8))  #226 (line in Coconut source)
    back = transformP(invert(m), there)  #227 (line in Coconut source)
    assert (back.x, back.y) == pytest.approx((1, 0))  #228 (line in Coconut source)


# Axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matrices)  #218 (line in Coconut source)


def labels_of(xs: _coconut.typing.Sequence[T.Any]) -> T.List[str]:  #234 (line in Coconut source)
    return [s for row in autoAxis(xs).labels for _, s in row]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels_of)  #234 (line in Coconut source)


def test_number_axes() -> None:  #239 (line in Coconut source)
    assert labels_of([0.0, 1.0]) == ["0", "0.2", "0.4", "0.6", "0.8", "1"]  #240 (line in Coconut source)
    assert labels_of([0, 435]) == ["0", "100", "200", "300", "400", "500"]  #241 (line in Coconut source)
    assert labels_of([3, 3]) == ["2", "3", "4"]  #242 (line in Coconut source)
    assert labels_of([Percent(0.0), Percent(1.0)])[-1] == "100%"  #243 (line in Coconut source)
    assert labels_of([LogValue(1), LogValue(1000)]) == [  #244 (line in Coconut source)
        "1", "5", "10", "50", "100", "500", "1000"]  #245 (line in Coconut source)
    assert list(stepsInt(5, (0, 7))) == [0, 2, 4, 6, 8]  #247 (line in Coconut source)
    axis = scaledAxis(LinearAxisParams(), (0.0, 10.0), [3.0,])  #248 (line in Coconut source)
    assert axis.viewport((100, 200), 5.0) == pytest.approx(150)  #249 (line in Coconut source)
    assert axis.tropweiv((100, 200), 150) == pytest.approx(5.0)  #250 (line in Coconut source)
    # an int axis has no ticks beyond its labels
    ints = autoAxis([0, 12])  #252 (line in Coconut source)
    ends = [x for x, _ in ints.labels[0]]  #253 (line in Coconut source)
    assert all((ends[0] <= x <= ends[-1] for x, _ in ints.ticks))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_number_axes)  #239 (line in Coconut source)


@pytest.mark.parametrize("first, last, expected", [(  #257 (line in Coconut source)
        datetime.date(2025, 1, 3),  #259 (line in Coconut source)
        datetime.date(2025, 4, 20),  #260 (line in Coconut source)
        ["Jan-25", "Feb-25", "Mar-25", "Apr-25"]), (  #261 (line in Coconut source)
        fromGregorian(2025, 1, 3),  #264 (line in Coconut source)
        fromGregorian(2025, 4, 20),  #265 (line in Coconut source)
        ["Jan-25", "Feb-25", "Mar-25", "Apr-25"])])  #266 (line in Coconut source)
@_coconut_lazy_annotated  #269 (line in Coconut source)
def test_time_axes(first: T.Any, last: T.Any, expected: _coconut.typing.Sequence[str]) -> None:  #269 (line in Coconut source)
    assert labels_of([first, last])[:4] == expected  #270 (line in Coconut source)
    axis = autoAxis([first, last])  #271 (line in Coconut source)
    assert type(axis.tropweiv((0, 100), 50)) is type(first)  #272 (line in Coconut source)



def test_index_axis() -> None:  #275 (line in Coconut source)
    axis = autoIndexAxis(["a", "b", "c"], [PlotIndex(0), PlotIndex(2)])  #276 (line in Coconut source)
    assert [s for _, s in axis.labels[0]] == ["a", "b", "c"]  #277 (line in Coconut source)
    assert addIndexes(["x", "y"]) == [(PlotIndex(0), "x"), (PlotIndex(1), "y")]  #278 (line in Coconut source)


# Grids and renderables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index_axis)  #275 (line in Coconut source)


def test_grids() -> None:  #284 (line in Coconut source)
    a, b = tval("a"), tval("b")  #285 (line in Coconut source)
    assert (width((beside)(a, b)), height((beside)(a, b))) == (2, 1)  #286 (line in Coconut source)
    assert (width((above)(a, b)), height((above)(a, b))) == (1, 2)  #287 (line in Coconut source)
    assert width(aboveN([besideN([a, b, a]), tspan("c", (3, 1))])) == 3  #288 (line in Coconut source)
    assert drawn(gridToRenderable(empty).minsize)[0] == (0, 0)  #289 (line in Coconut source)
    assert width(overlay(a, besideN([a, b]))) == 2  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grids)  #284 (line in Coconut source)


def test_grid_sizes() -> None:  #293 (line in Coconut source)
    cell = lambda name, w, h: mapPickFn(const(name), label(FontStyle(), HTA_Left(), VTA_Top(), "x" * w)) if h is None else (  #294 (line in Coconut source)
        spacer((w, h))._replace(render=(lambda size: pure(lambda p: Just((name, size))))))  #295 (line in Coconut source)
    # what's left over goes to the one with a weight
    grid = besideN(  #298 (line in Coconut source)
        [tval(cell("left", 50, 20)), weights((1, 1), tval(cell("right", 30, 40)))])  #299 (line in Coconut source)
    pick, _ = drawn(gridToRenderable(grid).render((200, 100)))  #301 (line in Coconut source)
    assert drawn(gridToRenderable(grid).minsize)[0] == (80, 40)  #302 (line in Coconut source)
    assert pick(Point(10, 10)) == Just(("left", (50, 100)))  #303 (line in Coconut source)
    assert pick(Point(120, 10)) == Just(("right", (150, 100)))  #304 (line in Coconut source)
    margins = addMargins((1, 2, 3, 4), spacer((10, 20)))  #305 (line in Coconut source)
    assert drawn(margins.minsize)[0] == (17, 23)  #306 (line in Coconut source)


# Plots:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grid_sizes)  #293 (line in Coconut source)


def test_plots_have_values() -> None:  #312 (line in Coconut source)
    assert (  #313 (line in Coconut source)
        toPlot(  #314 (line in Coconut source)
            PlotLines(  #315 (line in Coconut source)
                "",  #316 (line in Coconut source)
                [[(1, 2), (3, 4)],],  #317 (line in Coconut source)
                limit_values=[[(LMin(), LValue(9)), (LMax(), LValue(9))],])  #318 (line in Coconut source)
        ).all_points  #320 (line in Coconut source)
        == ([1, 3], [2, 4, 9, 9]))  #321 (line in Coconut source)
    assert toPlot(PlotPoints("", [(1, 2),])).all_points == ([1,], [2,])  #323 (line in Coconut source)
    assert toPlot(PlotFillBetween("", [(1, (2, 3)),])).all_points == ([1,], [2, 3])  #324 (line in Coconut source)
    assert toPlot(PlotHidden([5,], [6,])).all_points == ([5,], [6,])  #325 (line in Coconut source)
    assert toPlot(PlotCandle("", [Candle(1, 2, 3, 4, 5, 6),])).all_points == ([1,], [2, 6])  #326 (line in Coconut source)
    assert symErrPoint(1, 2, 0.5, 1).x == ErrValue(0.5, 1, 1.5)  #327 (line in Coconut source)
    assert toPlot(PlotErrBars("", [symErrPoint(1, 2, 0.5, 1),])).all_points == (  #328 (line in Coconut source)
        [0.5, 1.5], [1, 3])  #329 (line in Coconut source)
    assert toPlot(AreaSpots("", [(1, 2, 3),])).all_points == ([1,], [2,])  #331 (line in Coconut source)
    assert toPlot(PlotVectors("", grid=[(1.0, 1.0),])).all_points == ([1.0,], [1.0,])  #332 (line in Coconut source)
    assert toPlot(PlotBars(["a",], [(0, [3, 4]), (1, [5, 6])])).all_points == (  #333 (line in Coconut source)
        [0, 1], [0, 3, 4, 5, 6])  #334 (line in Coconut source)
    assert toPlot(PlotBars(["a",], [(0, [3, 4]),], style=BarsStacked())).all_points == (  #336 (line in Coconut source)
        [0,], [0, 3, 7])  #337 (line in Coconut source)
    assert plotHBars(PlotBars(["a",], [(0, [3, 4]),])).all_points == ([0, 3, 4], [0,])  #339 (line in Coconut source)
    both = joinPlot(hlinePlot("h", LineStyle(), 1), vlinePlot("v", LineStyle(), 2))  #340 (line in Coconut source)
    assert (  #341 (line in Coconut source)
        both.all_points == ([2, 2], [1, 1])  #342 (line in Coconut source)
        and [title for title, _ in both.legend] == ["h", "v"])  #343 (line in Coconut source)
    with pytest.raises(TypeError, match="can't be plotted"):  #345 (line in Coconut source)
        toPlot("nothing")  # type: ignore  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plots_have_values)  #312 (line in Coconut source)


def test_histograms() -> None:  #349 (line in Coconut source)
    assert binBounds(0, 3, 4) == [(0, 0.75), (0.75, 1.5), (1.5, 2.25), (2.25, 3)]  #350 (line in Coconut source)
    # (Haskell's examples)
    assert histValues(0, 3, 4, [0, 0, 1, 2, 2, 2, 3]) == [  #352 (line in Coconut source)
        ((0, 0.75), 2), ((0.75, 1.5), 1), ((1.5, 2.25), 3), ((2.25, 3), 1)]  #353 (line in Coconut source)
    assert ([  #355 (line in Coconut source)
            n  #357 (line in Coconut source)
            for _,  #358 (line in Coconut source)
            n in histWeightedValues(0, 2, 2, [(0.5, 0), (2, 0.5), (1, 1.5), (9, 7)])]  #359 (line in Coconut source)
        == [2.5, 1])  #361 (line in Coconut source)
    assert histWithBins([(0, 1), (2, 3)], [(1, 0.5), (1, 1.5), (1, 3)]) == [  #363 (line in Coconut source)
        ((0, 1), 1), ((2, 3), 1)]  #364 (line in Coconut source)
    values = [0.0, 1.0, 1.0, 4.0]  #366 (line in Coconut source)
    assert [y for _, y in histToBins(PlotHist("", values, 2))] == [3, 1]  #367 (line in Coconut source)
    assert (  #368 (line in Coconut source)
        [y for _, y in histToBins(defaultNormedPlotHist._replace(values=values, bins=2))]  #369 (line in Coconut source)
        == [3 / 8, 1 / 8])  #370 (line in Coconut source)
    assert histToBins(PlotHist("", values, 4, no_zeros=True, range=Just((0, 8)))) == [  #372 (line in Coconut source)
        ((0, 2), 3), ((4, 6), 1)]  #373 (line in Coconut source)
    assert histToBins(PlotHist("", [])) == []  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histograms)  #349 (line in Coconut source)


def test_bars_with_labels() -> None:  #378 (line in Coconut source)
    chart = Layout(plots=[PlotBars(["a", "b"], addLabels(addIndexes([[3, 4], [0, 6]]))),])  #379 (line in Coconut source)
    # nothing is drawn for a zero
    assert shown(chart)[:3] == ["3", "4", "6"]  #381 (line in Coconut source)


# Layouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bars_with_labels)  #378 (line in Coconut source)


simple = Layout("The title", x_axis=LayoutAxis("across"), y_axis=LayoutAxis("up"), plots=[  #387 (line in Coconut source)
    PlotLines("first", [[(0.0, 0.0), (10.0, 5.0)],]),  #388 (line in Coconut source)
    PlotPoints("second", [(5.0, 2.0),]),  #389 (line in Coconut source)
    PlotPoints("", [(5.0, 2.0),])])  #390 (line in Coconut source)


def test_layout() -> None:  #394 (line in Coconut source)
    found = shown(simple)  #395 (line in Coconut source)
    assert {"The title", "across", "up", "first", "second", "0", "10", "5"} <= set(found)  #396 (line in Coconut source)
    assert found.count("The title") == found.count("first") == 1  #397 (line in Coconut source)
    no_legend = shown(simple._replace(legend=nothing))  #398 (line in Coconut source)
    assert "first" not in no_legend and "The title" in no_legend  #399 (line in Coconut source)
    assert "The title" not in shown(simple._replace(title=""))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout)  #394 (line in Coconut source)


def test_picking() -> None:  #403 (line in Coconut source)
    pick, _ = rendered(simple)  #404 (line in Coconut source)
    _coconut_case_match_to_1 = pick(Point(200, 100))  #405 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #406 (line in Coconut source)
    if TYPE_CHECKING:  #406 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #406 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #406 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #406 (line in Coconut source)
        x = _coconut.unmatched  #406 (line in Coconut source)
        y = _coconut.unmatched  #406 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #406 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #406 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #406 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_10, LayoutPick_PlotArea if TYPE_CHECKING or _coconut_type(LayoutPick_PlotArea) is _coconut_type else _coconut_checkable(LayoutPick_PlotArea)):  #406 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LayoutPick_PlotArea, 'LayoutPick_PlotArea', 3)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #406 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11[0]  #406 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11[1]  #406 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #406 (line in Coconut source)
    if _coconut_case_match_check_1:  #406 (line in Coconut source)
        x = _coconut_match_set_name_x  #406 (line in Coconut source)
        y = _coconut_match_set_name_y  #406 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #406 (line in Coconut source)
        assert 0 < x < 10 and 0 < y < 5  #407 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #408 (line in Coconut source)
        other = _coconut_case_match_to_1  #408 (line in Coconut source)
        assert False, other  #409 (line in Coconut source)
    found = {  #410 (line in Coconut source)
        type(p.x).__name__  #411 (line in Coconut source)
        for x in range(0, 400, 4)  #412 (line in Coconut source)
        for y in range(0, 300, 4)  #413 (line in Coconut source)
        for p in [pick(Point(x, y)),] if  #414 (line in Coconut source)
        (isinstance)(p, Just)}  #415 (line in Coconut source)
    assert found == {  #417 (line in Coconut source)
        type(LayoutPick_Title("")).__name__,  #418 (line in Coconut source)
        type(LayoutPick_Legend("")).__name__,  #419 (line in Coconut source)
        type(LayoutPick_XBottomAxis(0)).__name__,  #420 (line in Coconut source)
        "LayoutPick_YLeftAxis",  #421 (line in Coconut source)
        "LayoutPick_PlotArea",  #422 (line in Coconut source)
        "LayoutPick_XBottomAxisTitle",  #423 (line in Coconut source)
        "LayoutPick_YLeftAxisTitle",}  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_picking)  #403 (line in Coconut source)


def test_reversed_axes() -> None:  #428 (line in Coconut source)
    pick, _ = rendered(simple._replace(y_axis=LayoutAxis("up", reverse=True)))  #429 (line in Coconut source)
    high, low = pick(Point(200, 60)).x, pick(Point(200, 200)).x  #430 (line in Coconut source)
    assert high.y1 < low.y1, TYPE_CHECKING or _coconut_assert_msg('high.y1 < low.y1', 'high.y1', high.y1, 'low.y1', low.y1)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reversed_axes)  #428 (line in Coconut source)


def test_two_axes_and_stacks() -> None:  #434 (line in Coconut source)
    two = LayoutLR(  #435 (line in Coconut source)
        "two",  #436 (line in Coconut source)
        plots=[  #437 (line in Coconut source)
            Left(PlotLines("l", [[(0.0, 1.0), (1.0, 2.0)],])),  #438 (line in Coconut source)
            Right(PlotLines("r", [[(0.0, 700.0), (1.0, 900.0)],]))])  #439 (line in Coconut source)
    assert {"l", "r", "1", "2", "700", "900"} <= set(shown(two))  #442 (line in Coconut source)
    stacked = StackedLayouts([simple, two])  #443 (line in Coconut source)
    assert {"The title", "two", "first", "l", "r"} <= set(shown(stacked))  #444 (line in Coconut source)
    # one legend for all of them, or one each
    assert (  #446 (line in Coconut source)
        shown(stacked).count("first")  #447 (line in Coconut source)
        == shown(StackedLayouts([simple, two], compress_legend=False)).count("first")  #448 (line in Coconut source)
        == 1)  #449 (line in Coconut source)
    assert shown(StackedLayouts([])) == []  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_axes_and_stacks)  #434 (line in Coconut source)


def test_changing_styles() -> None:  #454 (line in Coconut source)
    bigger = put(layout_all_font_styles, FontStyle(size=20), simple)  #455 (line in Coconut source)
    assert (  #456 (line in Coconut source)
        bigger.title_style.size  #457 (line in Coconut source)
        == bigger.x_axis.title_style.size  #458 (line in Coconut source)
        == bigger.y_axis.style.label_style.size  #459 (line in Coconut source)
        == 20)  #460 (line in Coconut source)
    assert bigger.legend == Just(LegendStyle(label_style=FontStyle(size=20)))  #462 (line in Coconut source)
    colored = put(layout_foreground, red, simple)  #463 (line in Coconut source)
    assert colored.title_style.color == colored.x_axis.style.line_style.color == red  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_styles)  #454 (line in Coconut source)


def test_pie() -> None:  #467 (line in Coconut source)
    pie = PieLayout("pie", PieChart([PieItem("a", 1), PieItem("b", 2), PieItem("", 3)]))  #468 (line in Coconut source)
    assert shown(pie) == ["pie", "a", "b"]  #469 (line in Coconut source)
    assert shown(PieLayout("none", PieChart([]))) == ["none",]  #470 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pie)  #467 (line in Coconut source)


@do  #476 (line in Coconut source)
@_coconut_lazy_annotated  #477 (line in Coconut source)
async def chart() -> T.Any:  #477 (line in Coconut source)
    await ((_coconut_op_U2e_U7e_U3d)(layout_title, "chart"))  #478 (line in Coconut source)
    await ((_coconut_op_U2e_U7e_U3d)(  #479 (line in Coconut source)
        _coconut_forward_compose(laxis_generate, layout_x_axis), _coconut_partial(scaledAxis, LinearAxisParams(), (0.0, 20.0))))  #480 (line in Coconut source)
    await plot(line("one", [[(0.0, 1.0), (10.0, 2.0)],]))  #482 (line in Coconut source)
    await plot(  #483 (line in Coconut source)
        line("two", [[(0.0, 1.0), (10.0, 2.0)],]).__fmap__((_coconut_op_U2e_U7e)(  #484 (line in Coconut source)
            _coconut_forward_compose(line_width, plot_lines_style), 5)))  #485 (line in Coconut source)
    await plot(points("three", [(1.0, 1.0),]))  #488 (line in Coconut source)
    return plot(hlinePlot("", LineStyle(), 1.5))  #489 (line in Coconut source)



def test_blocks() -> None:  #492 (line in Coconut source)
    made = execEC(chart())  #493 (line in Coconut source)
    assert made.title == "chart" and len(made.plots) == 4  #494 (line in Coconut source)
    assert {"one", "two", "three", "20"} <= set(shown(made))  #495 (line in Coconut source)

    @do  #497 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #498 (line in Coconut source)
    async def two_colors() -> T.Any:  #498 (line in Coconut source)
        await setColors([red, white])  #499 (line in Coconut source)
        taken = [await takeColor, await takeColor, await takeColor]  #500 (line in Coconut source)
        await ((_coconut_op_U2e_U7e_U3d)(layout_title, " ".join(["red" if c == red else "white" for c in taken])))  #501 (line in Coconut source)
        return plot(bars(["a", "b"], [(0, [1, 2]),]))  #502 (line in Coconut source)


    assert execEC(two_colors()).title == "red white red"  #504 (line in Coconut source)

    @do  #506 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #507 (line in Coconut source)
    async def both() -> T.Any:  #507 (line in Coconut source)
        await plotLeft(line("l", [[(0.0, 1.0),],]))  #508 (line in Coconut source)
        return plotRight(line("r", [[(0.0, 1.0),],]))  #509 (line in Coconut source)


    assert [type(p) for p in execEC(both(), LayoutLR()).plots] == [Left, Right]  #511 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocks)  #492 (line in Coconut source)


def test_svg_file(tmp_path) -> None:  #517 (line in Coconut source)
    path = str(tmp_path / "chart.svg")  #518 (line in Coconut source)
    unIO(toFile(FileOptions(size=(300, 200)), path, chart()))  #519 (line in Coconut source)
    root = ET.parse(path).getroot()  #520 (line in Coconut source)
    assert (float(root.get("width") or 0), float(root.get("height") or 0)) == (300, 200)  #521 (line in Coconut source)
    assert {"chart", "one", "two", "three"} <= {  #522 (line in Coconut source)
        "".join(x.itertext()) for x in root.iter() if x.tag.endswith("text")}  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_svg_file)  #517 (line in Coconut source)


def test_png_file(tmp_path) -> None:  #527 (line in Coconut source)
    from prelude.Codec.Picture import convertRGB8  #528 (line in Coconut source)
    from prelude.Codec.Picture import pixelAt  #528 (line in Coconut source)
    from prelude.Codec.Picture import readImage  #528 (line in Coconut source)

    path = str(tmp_path / "red.png")  #530 (line in Coconut source)
    r = toRenderable(  #531 (line in Coconut source)
        Layout(  #532 (line in Coconut source)
            background=FillStyle(red),  #533 (line in Coconut source)
            plots=[PlotPoints("", [(1.0, 1.0),]),],  #534 (line in Coconut source)
            plot_background=Just(FillStyle(white))))  #535 (line in Coconut source)
    pick = unIO(renderableToFile(FileOptions(size=(200, 150)), path, r))  #538 (line in Coconut source)
    image = (either)(error, convertRGB8, unIO(readImage(path)))  #539 (line in Coconut source)
    assert (image.imageWidth, image.imageHeight) == (200, 150)  #540 (line in Coconut source)
    assert tuple(pixelAt(image, 1, 1)) == (255, 0, 0)  #541 (line in Coconut source)
    inside = [  #542 (line in Coconut source)
        Point(x, y)  #543 (line in Coconut source)
        for x in range(200)  #544 (line in Coconut source)
        for y in range(150)  #545 (line in Coconut source)
        if (isinstance)(pick(Point(x, y)), Just)]  #546 (line in Coconut source)
    assert inside  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_png_file)  #527 (line in Coconut source)


def test_sparklines(tmp_path) -> None:  #551 (line in Coconut source)
    spark = SparkLine(smoothSpark, [3, 5, 8, 6])  #552 (line in Coconut source)
    assert (  #553 (line in Coconut source)
        sparkSize(spark) == (10, 20) and sparkWidth(SparkLine(barSpark, [1, 2, 3])) == 14)  #554 (line in Coconut source)
    picture, _ = runBackendR(sparkSize(spark), toRenderable(spark))  #556 (line in Coconut source)
    assert len(rendered(spark)[1]) == 5  #557 (line in Coconut source)
    assert len(rendered(SparkLine(barSpark, []))[1]) >= 1  #558 (line in Coconut source)
    assert picture is not None, TYPE_CHECKING or _coconut_assert_msg('picture is not None', 'picture', picture)  #559 (line in Coconut source)
    assert (  #560 (line in Coconut source)
        unIO(cBackendToFile(FileOptions((10, 20)), toRenderable(spark).render((10, 20)), str(tmp_path / "x.svg")))(  #561 (line in Coconut source)
            Point(0, 0))  #562 (line in Coconut source)
        == nothing)  #564 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sparklines)  #551 (line in Coconut source)
