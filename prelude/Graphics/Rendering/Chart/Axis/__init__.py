#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd686a299

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Axis/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Axis (the Chart package): what's along the sides of a
plot. An axis is made from the values that it has to have, by their type: whole
numbers, decimals, Percent, LogValue, times and days, PlotIndex (with names), or ().
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Graphics.Rendering.Chart.Axis.Types import toValue  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import fromValue  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisFn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import autoAxis  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisVisibility  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_show_line  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_show_ticks  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_show_labels  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisData  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_visibility  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_viewport  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_tropweiv  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_ticks  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_labels  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_grid  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import defaultAxisLineStyle  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import defaultGridLineStyle  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisStyle  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_line_style  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_label_style  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_grid_style  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_label_gap  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisT  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisGridHide  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisGridAtTicks  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisGridAtBigTicks  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisGridAtLabels  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisLabelsOverride  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisToRenderable  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisOverhang  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import renderAxisGrid  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import makeAxis  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import makeAxis_  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import linMap  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import invLinMap  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import vmap  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import invmap  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import Percent  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import LogValue  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import LinearAxisParams  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import la_labelf  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import la_nLabels  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import la_nTicks  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import scaledAxis  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import autoScaledAxis  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import steps  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import autoSteps  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import LogAxisParams  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import loga_labelf  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Floating import autoScaledLogAxis  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Int import defaultIntAxis  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Int import autoScaledIntAxis  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Int import scaledIntAxis  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Int import stepsInt  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import utctimeFromTV  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import tvFromUTCTime  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import doubleFromTimeValue  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import timeValueFromDouble  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import TimeSeq  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import TimeLabelFn  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import TimeLabelAlignment  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import UnderTicks  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import BetweenTicks  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import secondSeq  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import seconds  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import minutes  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import hours  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import days  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import months  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import years  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import noTime  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import timeValueAxis  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Time import autoTimeValueAxis  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Unit import unitAxis  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Indexed import PlotIndex  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Indexed import addIndexes  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Indexed import autoIndexAxis  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Indexed import autoIndexAxis_  # NOQA (re-exported)  #91 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "toValue",  #100 (line in Coconut source)
    "fromValue",  #101 (line in Coconut source)
    "AxisFn",  #102 (line in Coconut source)
    "autoAxis",  #103 (line in Coconut source)
    "AxisVisibility",  #104 (line in Coconut source)
    "axis_show_line",  #105 (line in Coconut source)
    "axis_show_ticks",  #106 (line in Coconut source)
    "axis_show_labels",  #107 (line in Coconut source)
    "AxisData",  #108 (line in Coconut source)
    "axis_visibility",  #109 (line in Coconut source)
    "axis_viewport",  #110 (line in Coconut source)
    "axis_tropweiv",  #111 (line in Coconut source)
    "axis_ticks",  #112 (line in Coconut source)
    "axis_labels",  #113 (line in Coconut source)
    "axis_grid",  #114 (line in Coconut source)
    "defaultAxisLineStyle",  #115 (line in Coconut source)
    "defaultGridLineStyle",  #116 (line in Coconut source)
    "AxisStyle",  #117 (line in Coconut source)
    "axis_line_style",  #118 (line in Coconut source)
    "axis_label_style",  #119 (line in Coconut source)
    "axis_grid_style",  #120 (line in Coconut source)
    "axis_label_gap",  #121 (line in Coconut source)
    "AxisT",  #122 (line in Coconut source)
    "axisGridHide",  #123 (line in Coconut source)
    "axisGridAtTicks",  #124 (line in Coconut source)
    "axisGridAtBigTicks",  #125 (line in Coconut source)
    "axisGridAtLabels",  #126 (line in Coconut source)
    "axisLabelsOverride",  #127 (line in Coconut source)
    "axisToRenderable",  #128 (line in Coconut source)
    "axisOverhang",  #129 (line in Coconut source)
    "renderAxisGrid",  #130 (line in Coconut source)
    "makeAxis",  #131 (line in Coconut source)
    "makeAxis_",  #132 (line in Coconut source)
    "linMap",  #133 (line in Coconut source)
    "invLinMap",  #134 (line in Coconut source)
    "vmap",  #135 (line in Coconut source)
    "invmap",  #136 (line in Coconut source)
    "Percent",  #137 (line in Coconut source)
    "LogValue",  #138 (line in Coconut source)
    "LinearAxisParams",  #139 (line in Coconut source)
    "la_labelf",  #140 (line in Coconut source)
    "la_nLabels",  #141 (line in Coconut source)
    "la_nTicks",  #142 (line in Coconut source)
    "scaledAxis",  #143 (line in Coconut source)
    "autoScaledAxis",  #144 (line in Coconut source)
    "steps",  #145 (line in Coconut source)
    "autoSteps",  #146 (line in Coconut source)
    "LogAxisParams",  #147 (line in Coconut source)
    "loga_labelf",  #148 (line in Coconut source)
    "autoScaledLogAxis",  #149 (line in Coconut source)
    "defaultIntAxis",  #150 (line in Coconut source)
    "autoScaledIntAxis",  #151 (line in Coconut source)
    "scaledIntAxis",  #152 (line in Coconut source)
    "stepsInt",  #153 (line in Coconut source)
    "utctimeFromTV",  #154 (line in Coconut source)
    "tvFromUTCTime",  #155 (line in Coconut source)
    "doubleFromTimeValue",  #156 (line in Coconut source)
    "timeValueFromDouble",  #157 (line in Coconut source)
    "TimeSeq",  #158 (line in Coconut source)
    "TimeLabelFn",  #159 (line in Coconut source)
    "TimeLabelAlignment",  #160 (line in Coconut source)
    "UnderTicks",  #161 (line in Coconut source)
    "BetweenTicks",  #162 (line in Coconut source)
    "secondSeq",  #163 (line in Coconut source)
    "seconds",  #164 (line in Coconut source)
    "minutes",  #165 (line in Coconut source)
    "hours",  #166 (line in Coconut source)
    "days",  #167 (line in Coconut source)
    "months",  #168 (line in Coconut source)
    "years",  #169 (line in Coconut source)
    "noTime",  #170 (line in Coconut source)
    "timeValueAxis",  #171 (line in Coconut source)
    "autoTimeValueAxis",  #172 (line in Coconut source)
    "unitAxis",  #173 (line in Coconut source)
    "PlotIndex",  #174 (line in Coconut source)
    "addIndexes",  #175 (line in Coconut source)
    "autoIndexAxis",  #176 (line in Coconut source)
    "autoIndexAxis_"]  #177 (line in Coconut source)
