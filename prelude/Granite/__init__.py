#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84bc3eaf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite: charts in a terminal, from the granite package, each a function from data
and a `Plot` to text. `Granite.Svg` has the same ones as SVG, and `Granite.Spec` has
the grammar of graphics that charts of any kind can be described in.

    bars([("A", 3), ("B", 5)], defPlot._replace(widthChars=20, heightChars=5))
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Granite.Color")  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Granite.Color import *  # NOQA (re-exported)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #9 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Granite.Flame")  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Granite.Flame import *  # NOQA (re-exported)  #10 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #10 (line in Coconut source)
import prelude.Granite.Internal.Charts as _Charts  #11 (line in Coconut source)
from prelude.Granite.Internal.Terminal import bars  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import boxPlot  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import gauss  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import heatmap  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import histogram  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import lineGraph  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import pie  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import scatter  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Terminal import stackedBars  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Granite.Internal.Types import AxisEnv  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import Bins  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import LabelFormatter  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendBottom  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendNone  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendPos  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendRight  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import Plot  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import bins  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import defPlot  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Internal.Types import series  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Granite.Render.Pipeline import renderChartTerminal  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def area(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #39 (line in Coconut source)
    """
    area :: [(Text, [(Double, Double)])] -> Plot -> Text
    -- with the area below each line filled
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.areaChart(sers, plot))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #39 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def ribbon(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]])], plot: Plot=defPlot) -> str:  #47 (line in Coconut source)
    """
    ribbon :: [(Text, [(Double, Double, Double)])] -> Plot -> Text
    -- between two numbers at each place
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.ribbonChart(sers, plot))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ribbon)  #47 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def density(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot=defPlot) -> str:  #55 (line in Coconut source)
    """
    density :: [(Text, [Double])] -> Plot -> Text
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.densityChart(sers, plot))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(density)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def errorBars(  #62 (line in Coconut source)
    sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float, float])]])],  #63 (line in Coconut source)
    plot: Plot=defPlot  #64 (line in Coconut source)
    ) -> str:  #65 (line in Coconut source)
    """
    errorBars :: [(Text, [(Double, Double, Double, Double)])] -> Plot -> Text
    -- x, y, and the ends of the bar
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.errorBarsChart(sers, plot))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBars)  #62 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def funnel(stages: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #73 (line in Coconut source)
    """
    funnel :: [(Text, Double)] -> Plot -> Text
    -- stages, from the top
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.funnelChart(stages, plot))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funnel)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def polarLine(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #81 (line in Coconut source)
    """
    polarLine :: [(Text, [(Double, Double)])] -> Plot -> Text
    -- by angle and radius
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.polarLineChart(sers, plot))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polarLine)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def waterfall(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float, float])], plot: Plot=defPlot) -> str:  #89 (line in Coconut source)
    """
    waterfall :: [(Text, Double, Double)] -> Plot -> Text
    -- bars from one number to another
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.waterfallChart(rows, plot))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waterfall)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def distPlot(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot=defPlot) -> str:  #97 (line in Coconut source)
    """
    distPlot :: [(Text, [Double])] -> Plot -> Text
    -- histograms with their densities
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(renderChartTerminal)(_Charts.distPlotChart(sers, plot))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distPlot)  #97 (line in Coconut source)


__all__ = [  #105 (line in Coconut source)
    "ansiCode",  #106 (line in Coconut source)
    "ansiOff",  #107 (line in Coconut source)
    "ansiOn",  #108 (line in Coconut source)
    "area",  #109 (line in Coconut source)
    "AxisEnv",  #110 (line in Coconut source)
    "bars",  #111 (line in Coconut source)
    "bins",  #112 (line in Coconut source)
    "Bins",  #113 (line in Coconut source)
    "Black",  #114 (line in Coconut source)
    "Blue",  #115 (line in Coconut source)
    "boxPlot",  #116 (line in Coconut source)
    "BrightBlack",  #117 (line in Coconut source)
    "BrightBlue",  #118 (line in Coconut source)
    "BrightCyan",  #119 (line in Coconut source)
    "BrightGreen",  #120 (line in Coconut source)
    "BrightMagenta",  #121 (line in Coconut source)
    "BrightRed",  #122 (line in Coconut source)
    "BrightWhite",  #123 (line in Coconut source)
    "BrightYellow",  #124 (line in Coconut source)
    "Color",  #125 (line in Coconut source)
    "colorHex",  #126 (line in Coconut source)
    "Cyan",  #127 (line in Coconut source)
    "Default",  #128 (line in Coconut source)
    "defFlameOpts",  #129 (line in Coconut source)
    "defPlot",  #130 (line in Coconut source)
    "density",  #131 (line in Coconut source)
    "distPlot",  #132 (line in Coconut source)
    "errorBars",  #133 (line in Coconut source)
    "flameDiff",  #134 (line in Coconut source)
    "FlameNode",  #135 (line in Coconut source)
    "FlameOpts",  #136 (line in Coconut source)
    "funnel",  #137 (line in Coconut source)
    "gauss",  #138 (line in Coconut source)
    "Green",  #139 (line in Coconut source)
    "heatmap",  #140 (line in Coconut source)
    "histogram",  #141 (line in Coconut source)
    "LabelFormatter",  #142 (line in Coconut source)
    "LegendBottom",  #143 (line in Coconut source)
    "LegendNone",  #144 (line in Coconut source)
    "LegendPos",  #145 (line in Coconut source)
    "LegendRight",  #146 (line in Coconut source)
    "lineGraph",  #147 (line in Coconut source)
    "Magenta",  #148 (line in Coconut source)
    "nearestColor",  #149 (line in Coconut source)
    "paint",  #150 (line in Coconut source)
    "paletteColors",  #151 (line in Coconut source)
    "parseHex",  #152 (line in Coconut source)
    "pie",  #153 (line in Coconut source)
    "pieColors",  #154 (line in Coconut source)
    "Plot",  #155 (line in Coconut source)
    "polarLine",  #156 (line in Coconut source)
    "Red",  #157 (line in Coconut source)
    "ribbon",  #158 (line in Coconut source)
    "scatter",  #159 (line in Coconut source)
    "series",  #160 (line in Coconut source)
    "stackedBars",  #161 (line in Coconut source)
    "waterfall",  #162 (line in Coconut source)
    "White",  #163 (line in Coconut source)
    "Yellow"]  #164 (line in Coconut source)
