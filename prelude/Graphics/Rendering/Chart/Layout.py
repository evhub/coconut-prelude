#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb48a5b02

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Layout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Layout (the Chart package): plots with axes, a title,
and a legend.

    Layout(
        "Prices",
        x_axis=LayoutAxis("day"),
        y_axis=LayoutAxis("£", generate=scaledAxis$(LinearAxisParams(), (0, 100))),
        plots=[PlotLines("ours", [prices]), hlinePlot("", dashedLine(1, (4, 4), grey), 50)],
    )

A LayoutLR has another y axis on its right, for plots in a Right; and
StackedLayouts are above each other, with the same x axis.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import seqM  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.foldable import mapM_  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Lens.Combinators import sets  #22 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #23 (line in Coconut source)
from prelude.Control.Lens.Prism import _Just  #24 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #25 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #26 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #26 (line in Coconut source)
from prelude.Control.Monad import unless  #27 (line in Coconut source)
from prelude.Control.Monad import when  #27 (line in Coconut source)
from prelude.Data.Colour.Names import white  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisData  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisFn  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisStyle  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisT  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisVisibility  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import autoAxis  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisOverhang  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axisToRenderable  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_label_style  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import axis_line_style  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import renderAxisGrid  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #42 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withClipRegion  #42 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontWeightBold  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import font_color  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import line_color  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Bottom  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Left  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Right  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Top  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LMax  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LMin  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LValue  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Limit  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Range  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectEdge  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import Grid  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import aboveN  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import aboveWide  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import besideN  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import besideTall  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import empty  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import fullOverlayUnder  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import gridToRenderable  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import overlay  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tallBeside  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tval  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import weights  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import wideAbove  #73 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import Legend  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import LegendAbove  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import LegendLeft  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import LegendRight  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import LegendStyle  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import legendToRenderable  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Legend import legend_label_style  #88 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import LegendItem  #97 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #97 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import SupportsToPlot  #97 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import toPlot  #97 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import addMargins  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import embedRenderable  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import emptyRenderable  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import fillBackground  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import label  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import mapPickFn  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import rlabel  #98 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import spacer  #98 (line in Coconut source)


# Settings:


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    class _coconut_data_fields_LayoutAxis(_coconut.typing.Tuple['str', 'FontStyle', 'AxisStyle', 'AxisFn[_coconut_typevar_X_0]', '_coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0]):  #115 (line in Coconut source)
        __match_args__ = ('title', 'title_style', 'style', 'generate', 'override', 'reverse')  #115 (line in Coconut source)
        def __new__(cls,  #115 (line in Coconut source)
            title: 'str',  #116 (line in Coconut source)
            title_style: 'FontStyle',  #117 (line in Coconut source)
            style: 'AxisStyle',  #118 (line in Coconut source)
            generate: 'AxisFn[_coconut_typevar_X_0]',  #119 (line in Coconut source)
            override: '_coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]',  #120 (line in Coconut source)
            reverse: 'bool'):  #121 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def title(self) -> 'str':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def title_style(self) -> 'FontStyle':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def style(self) -> 'AxisStyle':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def generate(self) -> 'AxisFn[_coconut_typevar_X_0]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def override(self) -> '_coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def reverse(self) -> 'bool':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    class _coconut_data_fields_LayoutAxis(_coconut.typing.NamedTuple("LayoutAxis", [("title", 'str'), ("title_style", 'FontStyle'), ("style", 'AxisStyle'), ("generate", 'AxisFn[_coconut_typevar_X_0]'), ("override", '_coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]'), ("reverse", 'bool')]), _coconut.typing.Generic[_coconut_typevar_X_0]):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
class LayoutAxis(_coconut_data_fields_LayoutAxis[_coconut_typevar_X_0], _coconut.typing.Generic[_coconut_typevar_X_0]):  #115 (line in Coconut source)
    """
    data LayoutAxis x = LayoutAxis {_laxis_title_style, _laxis_title, _laxis_style, _laxis_generate, _laxis_override, _laxis_reverse}
    -- an axis is made from all of the plots' values by generate, and then
    --  changed by override
    """  #127 (line in Coconut source)


#: laxis_title_style :: Lens' (LayoutAxis x) FontStyle
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('title', 'title_style', 'style', 'generate', 'override', 'reverse')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        title: str  #115 (line in Coconut source)
        title_style: FontStyle  #115 (line in Coconut source)
        style: AxisStyle  #115 (line in Coconut source)
        generate: AxisFn[_coconut_typevar_X_0]  #115 (line in Coconut source)
        override: _coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]  #115 (line in Coconut source)
        reverse: bool  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, title_style, style, generate, override, reverse,) = _coconut.data_field_getters(6)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    def __new__(cls,  #115 (line in Coconut source)
        title: str="",  #116 (line in Coconut source)
        title_style: FontStyle=FontStyle(),  #117 (line in Coconut source)
        style: AxisStyle=AxisStyle(),  #118 (line in Coconut source)
        generate: AxisFn[_coconut_typevar_X_0]=autoAxis,  #119 (line in Coconut source)
        override: _coconut.typing.Callable[[AxisData[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]=ident,  #120 (line in Coconut source)
        reverse: bool=False):  #121 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, title_style, style, generate, override, reverse))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #115 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "title_style": __new__.__defaults__[1], "style": __new__.__defaults__[2], "generate": __new__.__defaults__[3], "override": __new__.__defaults__[4], "reverse": __new__.__defaults__[5]}  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'title_style', 'style', 'generate', 'override', 'reverse'))  #115 (line in Coconut source)

laxis_title_style: Lens = field("title_style")  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
#: laxis_title :: Lens' (LayoutAxis x) String
laxis_title: Lens = field("title")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
#: laxis_style :: Lens' (LayoutAxis x) AxisStyle
laxis_style: Lens = field("style")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
#: laxis_generate :: Lens' (LayoutAxis x) (AxisFn x)
laxis_generate: Lens = field("generate")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
#: laxis_override :: Lens' (LayoutAxis x) (AxisData x -> AxisData x)
laxis_override: Lens = field("override")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
#: laxis_reverse :: Lens' (LayoutAxis x) Bool
laxis_reverse: Lens = field("reverse")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


class _coconut_union_LayoutPick(_coconut.union_base):  #144 (line in Coconut source)
    """
    data LayoutPick x y1 y2
        = LayoutPick_Legend String
        | LayoutPick_Title String
        | LayoutPick_XTopAxisTitle String
        | LayoutPick_XBottomAxisTitle String
        | LayoutPick_YLeftAxisTitle String
        | LayoutPick_YRightAxisTitle String
        | LayoutPick_PlotArea x y1 y2
        | LayoutPick_XTopAxis x
        | LayoutPick_XBottomAxis x
        | LayoutPick_YLeftAxis y1
        | LayoutPick_YRightAxis y2
    -- what's at a point of the picture
    """  #159 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LayoutPick_Legend], _coconut.typing.Type[LayoutPick_Title], _coconut.typing.Type[LayoutPick_XTopAxisTitle], _coconut.typing.Type[LayoutPick_XBottomAxisTitle], _coconut.typing.Type[LayoutPick_YLeftAxisTitle], _coconut.typing.Type[LayoutPick_YRightAxisTitle], _coconut.typing.Type[LayoutPick_PlotArea], _coconut.typing.Type[LayoutPick_XTopAxis], _coconut.typing.Type[LayoutPick_XBottomAxis], _coconut.typing.Type[LayoutPick_YLeftAxis], _coconut.typing.Type[LayoutPick_YRightAxis]], ...]]'  #144 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LayoutPick]]'  #144 (line in Coconut source)
    else:  #144 (line in Coconut source)
        _coconut_union_variants = ('LayoutPick_Legend', 'LayoutPick_Title', 'LayoutPick_XTopAxisTitle', 'LayoutPick_XBottomAxisTitle', 'LayoutPick_YLeftAxisTitle', 'LayoutPick_YRightAxisTitle', 'LayoutPick_PlotArea', 'LayoutPick_XTopAxis', 'LayoutPick_XBottomAxis', 'LayoutPick_YLeftAxis', 'LayoutPick_YRightAxis')  #144 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LayoutPick'))(_coconut_union_LayoutPick)  #144 (line in Coconut source)
class LayoutPick_Legend(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_Legend", [("title", 'str')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('title',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        title: str  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #160 (line in Coconut source)
class LayoutPick_Title(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_Title", [("title", 'str')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('title',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        title: str  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #161 (line in Coconut source)
class LayoutPick_XTopAxisTitle(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_XTopAxisTitle", [("title", 'str')]), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('title',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        title: str  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #162 (line in Coconut source)
class LayoutPick_XBottomAxisTitle(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_XBottomAxisTitle", [("title", 'str')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('title',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        title: str  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #163 (line in Coconut source)
class LayoutPick_YLeftAxisTitle(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_YLeftAxisTitle", [("title", 'str')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('title',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        title: str  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #164 (line in Coconut source)
class LayoutPick_YRightAxisTitle(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_YRightAxisTitle", [("title", 'str')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('title',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        title: str  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #165 (line in Coconut source)
class LayoutPick_PlotArea(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_PlotArea", [("x", 'T.Any'), ("y1", 'T.Any'), ("y2", 'T.Any')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('x', 'y1', 'y2')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        x: T.Any  #166 (line in Coconut source)
        y1: T.Any  #166 (line in Coconut source)
        y2: T.Any  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y1, y2,) = _coconut.data_field_getters(3)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y1', 'y2'))  #166 (line in Coconut source)
class LayoutPick_XTopAxis(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_XTopAxis", [("value", 'T.Any')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('value',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        value: T.Any  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #167 (line in Coconut source)
class LayoutPick_XBottomAxis(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_XBottomAxis", [("value", 'T.Any')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('value',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        value: T.Any  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #168 (line in Coconut source)
class LayoutPick_YLeftAxis(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_YLeftAxis", [("value", 'T.Any')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('value',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        value: T.Any  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #169 (line in Coconut source)
class LayoutPick_YRightAxis(_coconut_union_LayoutPick, _coconut.typing.NamedTuple("LayoutPick_YRightAxis", [("value", 'T.Any')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('value',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        value: T.Any  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #170 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    LayoutPick = LayoutPick_Legend | LayoutPick_Title | LayoutPick_XTopAxisTitle | LayoutPick_XBottomAxisTitle | LayoutPick_YLeftAxisTitle | LayoutPick_YRightAxisTitle | LayoutPick_PlotArea | LayoutPick_XTopAxis | LayoutPick_XBottomAxis | LayoutPick_YLeftAxis | LayoutPick_YRightAxis  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    _coconut_union_LayoutPick.__union_variants__ = (LayoutPick_Legend, LayoutPick_Title, LayoutPick_XTopAxisTitle, LayoutPick_XBottomAxisTitle, LayoutPick_YLeftAxisTitle, LayoutPick_YRightAxisTitle, LayoutPick_PlotArea, LayoutPick_XTopAxis, LayoutPick_XBottomAxis, LayoutPick_YLeftAxis, LayoutPick_YRightAxis)  #144 (line in Coconut source)
    _coconut_union_LayoutPick.__union__ = _coconut_union_LayoutPick  #144 (line in Coconut source)
    LayoutPick = _coconut_union_LayoutPick  #144 (line in Coconut source)

_titleStyle: FontStyle = FontStyle(size=15, weight=FontWeightBold())  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
_hidden: AxisVisibility = AxisVisibility(False, False, False)  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #177 (line in Coconut source)
if TYPE_CHECKING:  #177 (line in Coconut source)
    class _coconut_data_fields_Layout(_coconut.typing.Tuple['str', 'LayoutAxis[_coconut_typevar_X_1]', 'LayoutAxis[_coconut_typevar_Y_0]', '_coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]', 'Maybe[LegendStyle]', 'FillStyle', 'Maybe[FillStyle]', 'FontStyle', 'AxisVisibility', 'AxisVisibility', 'AxisVisibility', 'AxisVisibility', 'float', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #177 (line in Coconut source)
        __match_args__ = ('title', 'x_axis', 'y_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last')  #177 (line in Coconut source)
        def __new__(cls,  #177 (line in Coconut source)
            title: 'str',  #178 (line in Coconut source)
            x_axis: 'LayoutAxis[_coconut_typevar_X_1]',  #179 (line in Coconut source)
            y_axis: 'LayoutAxis[_coconut_typevar_Y_0]',  #180 (line in Coconut source)
            plots: '_coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]',  #181 (line in Coconut source)
            legend: 'Maybe[LegendStyle]',  #182 (line in Coconut source)
            background: 'FillStyle',  #183 (line in Coconut source)
            plot_background: 'Maybe[FillStyle]',  #184 (line in Coconut source)
            title_style: 'FontStyle',  #185 (line in Coconut source)
            top_axis_visibility: 'AxisVisibility',  #186 (line in Coconut source)
            bottom_axis_visibility: 'AxisVisibility',  #187 (line in Coconut source)
            left_axis_visibility: 'AxisVisibility',  #188 (line in Coconut source)
            right_axis_visibility: 'AxisVisibility',  #189 (line in Coconut source)
            margin: 'float',  #190 (line in Coconut source)
            grid_last: 'bool'):  #191 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def title(self) -> 'str':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def x_axis(self) -> 'LayoutAxis[_coconut_typevar_X_1]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def y_axis(self) -> 'LayoutAxis[_coconut_typevar_Y_0]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def plots(self) -> '_coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def legend(self) -> 'Maybe[LegendStyle]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def background(self) -> 'FillStyle':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def plot_background(self) -> 'Maybe[FillStyle]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def title_style(self) -> 'FontStyle':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def top_axis_visibility(self) -> 'AxisVisibility':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def bottom_axis_visibility(self) -> 'AxisVisibility':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def left_axis_visibility(self) -> 'AxisVisibility':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def right_axis_visibility(self) -> 'AxisVisibility':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def margin(self) -> 'float':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def grid_last(self) -> 'bool':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    class _coconut_data_fields_Layout(_coconut.typing.NamedTuple("Layout", [("title", 'str'), ("x_axis", 'LayoutAxis[_coconut_typevar_X_1]'), ("y_axis", 'LayoutAxis[_coconut_typevar_Y_0]'), ("plots", '_coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]'), ("legend", 'Maybe[LegendStyle]'), ("background", 'FillStyle'), ("plot_background", 'Maybe[FillStyle]'), ("title_style", 'FontStyle'), ("top_axis_visibility", 'AxisVisibility'), ("bottom_axis_visibility", 'AxisVisibility'), ("left_axis_visibility", 'AxisVisibility'), ("right_axis_visibility", 'AxisVisibility'), ("margin", 'float'), ("grid_last", 'bool')]), _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #177 (line in Coconut source)
        __slots__ = ()  #177 (line in Coconut source)
class Layout(_coconut_data_fields_Layout[_coconut_typevar_X_1, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #177 (line in Coconut source)
    """
    data Layout x y = Layout {_layout_background, _layout_plot_background, _layout_title, _layout_title_style, _layout_x_axis, _layout_top_axis_visibility, _layout_bottom_axis_visibility, _layout_y_axis, _layout_left_axis_visibility, _layout_right_axis_visibility, _layout_plots, _layout_legend, _layout_margin, _layout_grid_last}
    -- whose plots are anything that toPlot takes
    """  #196 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('title', 'x_axis', 'y_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last')  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        title: str  #177 (line in Coconut source)
        x_axis: LayoutAxis[_coconut_typevar_X_1]  #177 (line in Coconut source)
        y_axis: LayoutAxis[_coconut_typevar_Y_0]  #177 (line in Coconut source)
        plots: _coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]  #177 (line in Coconut source)
        legend: Maybe[LegendStyle]  #177 (line in Coconut source)
        background: FillStyle  #177 (line in Coconut source)
        plot_background: Maybe[FillStyle]  #177 (line in Coconut source)
        title_style: FontStyle  #177 (line in Coconut source)
        top_axis_visibility: AxisVisibility  #177 (line in Coconut source)
        bottom_axis_visibility: AxisVisibility  #177 (line in Coconut source)
        left_axis_visibility: AxisVisibility  #177 (line in Coconut source)
        right_axis_visibility: AxisVisibility  #177 (line in Coconut source)
        margin: float  #177 (line in Coconut source)
        grid_last: bool  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, x_axis, y_axis, plots, legend, background, plot_background, title_style, top_axis_visibility, bottom_axis_visibility, left_axis_visibility, right_axis_visibility, margin, grid_last,) = _coconut.data_field_getters(14)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    def __new__(cls,  #177 (line in Coconut source)
        title: str="",  #178 (line in Coconut source)
        x_axis: LayoutAxis[_coconut_typevar_X_1]=LayoutAxis(),  #179 (line in Coconut source)
        y_axis: LayoutAxis[_coconut_typevar_Y_0]=LayoutAxis(),  #180 (line in Coconut source)
        plots: _coconut.typing.Sequence[SupportsToPlot[_coconut_typevar_X_1, _coconut_typevar_Y_0]]=(),  #181 (line in Coconut source)
        legend: Maybe[LegendStyle]=Just(LegendStyle()),  #182 (line in Coconut source)
        background: FillStyle=solidFillStyle(white),  #183 (line in Coconut source)
        plot_background: Maybe[FillStyle]=nothing,  #184 (line in Coconut source)
        title_style: FontStyle=_titleStyle,  #185 (line in Coconut source)
        top_axis_visibility: AxisVisibility=_hidden,  #186 (line in Coconut source)
        bottom_axis_visibility: AxisVisibility=AxisVisibility(),  #187 (line in Coconut source)
        left_axis_visibility: AxisVisibility=AxisVisibility(),  #188 (line in Coconut source)
        right_axis_visibility: AxisVisibility=_hidden,  #189 (line in Coconut source)
        margin: float=10.0,  #190 (line in Coconut source)
        grid_last: bool=False):  #191 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, x_axis, y_axis, plots, legend, background, plot_background, title_style, top_axis_visibility, bottom_axis_visibility, left_axis_visibility, right_axis_visibility, margin, grid_last))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13]}  #177 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "x_axis": __new__.__defaults__[1], "y_axis": __new__.__defaults__[2], "plots": __new__.__defaults__[3], "legend": __new__.__defaults__[4], "background": __new__.__defaults__[5], "plot_background": __new__.__defaults__[6], "title_style": __new__.__defaults__[7], "top_axis_visibility": __new__.__defaults__[8], "bottom_axis_visibility": __new__.__defaults__[9], "left_axis_visibility": __new__.__defaults__[10], "right_axis_visibility": __new__.__defaults__[11], "margin": __new__.__defaults__[12], "grid_last": __new__.__defaults__[13]}  #177 (line in Coconut source)

    @_coconut_tco  #197 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[LayoutPick]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(layoutToRenderable)(self)  #197 (line in Coconut source)


#: layout_background :: Lens' (Layout x y) FillStyle

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'x_axis', 'y_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last'))  #197 (line in Coconut source)

layout_background: Lens = field("background")  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
#: layout_plot_background :: Lens' (Layout x y) (Maybe FillStyle)
layout_plot_background: Lens = field("plot_background")  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
#: layout_title :: Lens' (Layout x y) String
layout_title: Lens = field("title")  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
#: layout_title_style :: Lens' (Layout x y) FontStyle
layout_title_style: Lens = field("title_style")  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
#: layout_x_axis :: Lens' (Layout x y) (LayoutAxis x)
layout_x_axis: Lens = field("x_axis")  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
#: layout_top_axis_visibility :: Lens' (Layout x y) AxisVisibility
layout_top_axis_visibility: Lens = field("top_axis_visibility")  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
#: layout_bottom_axis_visibility :: Lens' (Layout x y) AxisVisibility
layout_bottom_axis_visibility: Lens = field("bottom_axis_visibility")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
#: layout_y_axis :: Lens' (Layout x y) (LayoutAxis y)
layout_y_axis: Lens = field("y_axis")  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)
#: layout_left_axis_visibility :: Lens' (Layout x y) AxisVisibility
layout_left_axis_visibility: Lens = field("left_axis_visibility")  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)
#: layout_right_axis_visibility :: Lens' (Layout x y) AxisVisibility
layout_right_axis_visibility: Lens = field("right_axis_visibility")  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)
#: layout_margin :: Lens' (Layout x y) Double
layout_margin: Lens = field("margin")  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)
#: layout_plots :: Lens' (Layout x y) [Plot x y]
layout_plots: Lens = field("plots")  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)
#: layout_legend :: Lens' (Layout x y) (Maybe LegendStyle)
layout_legend: Lens = field("legend")  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)
#: layout_grid_last :: Lens' (Layout x y) Bool
#: -- whether the lines from the axes are over the plots
layout_grid_last: Lens = field("grid_last")  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_Y1_0 = _coconut.typing.TypeVar("_coconut_typevar_Y1_0", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_Y2_0 = _coconut.typing.TypeVar("_coconut_typevar_Y2_0", infer_variance=True)  #231 (line in Coconut source)
if TYPE_CHECKING:  #231 (line in Coconut source)
    class _coconut_data_fields_LayoutLR(_coconut.typing.Tuple['str', 'LayoutAxis[_coconut_typevar_X_2]', 'LayoutAxis[_coconut_typevar_Y1_0]', 'LayoutAxis[_coconut_typevar_Y2_0]', '_coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]', 'Maybe[LegendStyle]', 'FillStyle', 'Maybe[FillStyle]', 'FontStyle', 'AxisVisibility', 'AxisVisibility', 'AxisVisibility', 'AxisVisibility', 'float', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y1_0, _coconut_typevar_Y2_0]):  #231 (line in Coconut source)
        __match_args__ = ('title', 'x_axis', 'left_axis', 'right_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last')  #231 (line in Coconut source)
        def __new__(cls,  #231 (line in Coconut source)
            title: 'str',  #232 (line in Coconut source)
            x_axis: 'LayoutAxis[_coconut_typevar_X_2]',  #233 (line in Coconut source)
            left_axis: 'LayoutAxis[_coconut_typevar_Y1_0]',  #234 (line in Coconut source)
            right_axis: 'LayoutAxis[_coconut_typevar_Y2_0]',  #235 (line in Coconut source)
            plots: '_coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]',  #236 (line in Coconut source)
            legend: 'Maybe[LegendStyle]',  #237 (line in Coconut source)
            background: 'FillStyle',  #238 (line in Coconut source)
            plot_background: 'Maybe[FillStyle]',  #239 (line in Coconut source)
            title_style: 'FontStyle',  #240 (line in Coconut source)
            top_axis_visibility: 'AxisVisibility',  #241 (line in Coconut source)
            bottom_axis_visibility: 'AxisVisibility',  #242 (line in Coconut source)
            left_axis_visibility: 'AxisVisibility',  #243 (line in Coconut source)
            right_axis_visibility: 'AxisVisibility',  #244 (line in Coconut source)
            margin: 'float',  #245 (line in Coconut source)
            grid_last: 'bool'):  #246 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def title(self) -> 'str':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def x_axis(self) -> 'LayoutAxis[_coconut_typevar_X_2]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def left_axis(self) -> 'LayoutAxis[_coconut_typevar_Y1_0]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def right_axis(self) -> 'LayoutAxis[_coconut_typevar_Y2_0]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def plots(self) -> '_coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def legend(self) -> 'Maybe[LegendStyle]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def background(self) -> 'FillStyle':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def plot_background(self) -> 'Maybe[FillStyle]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def title_style(self) -> 'FontStyle':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def top_axis_visibility(self) -> 'AxisVisibility':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def bottom_axis_visibility(self) -> 'AxisVisibility':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def left_axis_visibility(self) -> 'AxisVisibility':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def right_axis_visibility(self) -> 'AxisVisibility':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def margin(self) -> 'float':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def grid_last(self) -> 'bool':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    class _coconut_data_fields_LayoutLR(_coconut.typing.NamedTuple("LayoutLR", [("title", 'str'), ("x_axis", 'LayoutAxis[_coconut_typevar_X_2]'), ("left_axis", 'LayoutAxis[_coconut_typevar_Y1_0]'), ("right_axis", 'LayoutAxis[_coconut_typevar_Y2_0]'), ("plots", '_coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]'), ("legend", 'Maybe[LegendStyle]'), ("background", 'FillStyle'), ("plot_background", 'Maybe[FillStyle]'), ("title_style", 'FontStyle'), ("top_axis_visibility", 'AxisVisibility'), ("bottom_axis_visibility", 'AxisVisibility'), ("left_axis_visibility", 'AxisVisibility'), ("right_axis_visibility", 'AxisVisibility'), ("margin", 'float'), ("grid_last", 'bool')]), _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y1_0, _coconut_typevar_Y2_0]):  #231 (line in Coconut source)
        __slots__ = ()  #231 (line in Coconut source)
class LayoutLR(_coconut_data_fields_LayoutLR[_coconut_typevar_X_2, _coconut_typevar_Y1_0, _coconut_typevar_Y2_0], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y1_0, _coconut_typevar_Y2_0]):  #231 (line in Coconut source)
    """
    data LayoutLR x y1 y2 = LayoutLR {_layoutlr_background, _layoutlr_plot_background, _layoutlr_title, _layoutlr_title_style, _layoutlr_x_axis, _layoutlr_top_axis_visibility, _layoutlr_bottom_axis_visibility, _layoutlr_left_axis, _layoutlr_right_axis, _layoutlr_left_axis_visibility, _layoutlr_right_axis_visibility, _layoutlr_plots, _layoutlr_legend, _layoutlr_margin, _layoutlr_grid_last}
    """  #250 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('title', 'x_axis', 'left_axis', 'right_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        title: str  #231 (line in Coconut source)
        x_axis: LayoutAxis[_coconut_typevar_X_2]  #231 (line in Coconut source)
        left_axis: LayoutAxis[_coconut_typevar_Y1_0]  #231 (line in Coconut source)
        right_axis: LayoutAxis[_coconut_typevar_Y2_0]  #231 (line in Coconut source)
        plots: _coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]  #231 (line in Coconut source)
        legend: Maybe[LegendStyle]  #231 (line in Coconut source)
        background: FillStyle  #231 (line in Coconut source)
        plot_background: Maybe[FillStyle]  #231 (line in Coconut source)
        title_style: FontStyle  #231 (line in Coconut source)
        top_axis_visibility: AxisVisibility  #231 (line in Coconut source)
        bottom_axis_visibility: AxisVisibility  #231 (line in Coconut source)
        left_axis_visibility: AxisVisibility  #231 (line in Coconut source)
        right_axis_visibility: AxisVisibility  #231 (line in Coconut source)
        margin: float  #231 (line in Coconut source)
        grid_last: bool  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, x_axis, left_axis, right_axis, plots, legend, background, plot_background, title_style, top_axis_visibility, bottom_axis_visibility, left_axis_visibility, right_axis_visibility, margin, grid_last,) = _coconut.data_field_getters(15)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    def __new__(cls,  #231 (line in Coconut source)
        title: str="",  #232 (line in Coconut source)
        x_axis: LayoutAxis[_coconut_typevar_X_2]=LayoutAxis(),  #233 (line in Coconut source)
        left_axis: LayoutAxis[_coconut_typevar_Y1_0]=LayoutAxis(),  #234 (line in Coconut source)
        right_axis: LayoutAxis[_coconut_typevar_Y2_0]=LayoutAxis(),  #235 (line in Coconut source)
        plots: _coconut.typing.Sequence[Either[SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y1_0], SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y2_0]]]=(),  #236 (line in Coconut source)
        legend: Maybe[LegendStyle]=Just(LegendStyle()),  #237 (line in Coconut source)
        background: FillStyle=solidFillStyle(white),  #238 (line in Coconut source)
        plot_background: Maybe[FillStyle]=nothing,  #239 (line in Coconut source)
        title_style: FontStyle=_titleStyle,  #240 (line in Coconut source)
        top_axis_visibility: AxisVisibility=_hidden,  #241 (line in Coconut source)
        bottom_axis_visibility: AxisVisibility=AxisVisibility(),  #242 (line in Coconut source)
        left_axis_visibility: AxisVisibility=AxisVisibility(),  #243 (line in Coconut source)
        right_axis_visibility: AxisVisibility=AxisVisibility(),  #244 (line in Coconut source)
        margin: float=10.0,  #245 (line in Coconut source)
        grid_last: bool=False):  #246 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, x_axis, left_axis, right_axis, plots, legend, background, plot_background, title_style, top_axis_visibility, bottom_axis_visibility, left_axis_visibility, right_axis_visibility, margin, grid_last))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #231 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "x_axis": __new__.__defaults__[1], "left_axis": __new__.__defaults__[2], "right_axis": __new__.__defaults__[3], "plots": __new__.__defaults__[4], "legend": __new__.__defaults__[5], "background": __new__.__defaults__[6], "plot_background": __new__.__defaults__[7], "title_style": __new__.__defaults__[8], "top_axis_visibility": __new__.__defaults__[9], "bottom_axis_visibility": __new__.__defaults__[10], "left_axis_visibility": __new__.__defaults__[11], "right_axis_visibility": __new__.__defaults__[12], "margin": __new__.__defaults__[13], "grid_last": __new__.__defaults__[14]}  #231 (line in Coconut source)

    @_coconut_tco  #251 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[LayoutPick]:  #251 (line in Coconut source)
        return _coconut_tail_call_of(layoutLRToRenderable)(self)  #251 (line in Coconut source)


#: layoutlr_background :: Lens' (LayoutLR x y1 y2) FillStyle

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'x_axis', 'left_axis', 'right_axis', 'plots', 'legend', 'background', 'plot_background', 'title_style', 'top_axis_visibility', 'bottom_axis_visibility', 'left_axis_visibility', 'right_axis_visibility', 'margin', 'grid_last'))  #251 (line in Coconut source)

layoutlr_background: Lens = field("background")  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
#: layoutlr_plot_background :: Lens' (LayoutLR x y1 y2) (Maybe FillStyle)
layoutlr_plot_background: Lens = field("plot_background")  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)
#: layoutlr_title :: Lens' (LayoutLR x y1 y2) String
layoutlr_title: Lens = field("title")  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)
#: layoutlr_title_style :: Lens' (LayoutLR x y1 y2) FontStyle
layoutlr_title_style: Lens = field("title_style")  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
#: layoutlr_x_axis :: Lens' (LayoutLR x y1 y2) (LayoutAxis x)
layoutlr_x_axis: Lens = field("x_axis")  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)
#: layoutlr_top_axis_visibility :: Lens' (LayoutLR x y1 y2) AxisVisibility
layoutlr_top_axis_visibility: Lens = field("top_axis_visibility")  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
#: layoutlr_bottom_axis_visibility :: Lens' (LayoutLR x y1 y2) AxisVisibility
layoutlr_bottom_axis_visibility: Lens = field("bottom_axis_visibility")  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)
#: layoutlr_left_axis :: Lens' (LayoutLR x y1 y2) (LayoutAxis y1)
layoutlr_left_axis: Lens = field("left_axis")  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)
#: layoutlr_right_axis :: Lens' (LayoutLR x y1 y2) (LayoutAxis y2)
layoutlr_right_axis: Lens = field("right_axis")  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)
#: layoutlr_left_axis_visibility :: Lens' (LayoutLR x y1 y2) AxisVisibility
layoutlr_left_axis_visibility: Lens = field("left_axis_visibility")  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)
#: layoutlr_right_axis_visibility :: Lens' (LayoutLR x y1 y2) AxisVisibility
layoutlr_right_axis_visibility: Lens = field("right_axis_visibility")  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
#: layoutlr_plots :: Lens' (LayoutLR x y1 y2) [Either (Plot x y1) (Plot x y2)]
layoutlr_plots: Lens = field("plots")  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)
#: layoutlr_legend :: Lens' (LayoutLR x y1 y2) (Maybe LegendStyle)
layoutlr_legend: Lens = field("legend")  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)
#: layoutlr_margin :: Lens' (LayoutLR x y1 y2) Double
layoutlr_margin: Lens = field("margin")  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)
#: layoutlr_grid_last :: Lens' (LayoutLR x y1 y2) Bool
layoutlr_grid_last: Lens = field("grid_last")  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)


if TYPE_CHECKING:  #286 (line in Coconut source)
    AnyLayout = _coconut.TypeAliasType("AnyLayout", '_coconut.typing.Union[Layout, LayoutLR]')  # type: _coconut.typing.TypeAlias  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    AnyLayout = _coconut_type_alias('AnyLayout', '_coconut.typing.Union[Layout, LayoutLR]', _coconut.globals())  #286 (line in Coconut source)



# (what's different between a Layout and a LayoutLR)


if TYPE_CHECKING:  #292 (line in Coconut source)
    def _y_axes(l: AnyLayout) -> (_coconut.typing.Tuple[LayoutAxis, LayoutAxis]):  #292 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #292 (line in Coconut source)
            if _coconut.isinstance(l, Layout) or _coconut.isinstance(l, LayoutLR):  #292 (line in Coconut source)
                pass  #292 (line in Coconut source)
            else:  #292 (line in Coconut source)
                _coconut.match_must_be_total(l)  #292 (line in Coconut source)
        if _coconut.isinstance(l, Layout):  #294 (line in Coconut source)
            _coconut_case_l_0 = l  #294 (line in Coconut source)
            return (_coconut_case_l_0.y_axis, _coconut_case_l_0.y_axis._replace(title=""))  #294 (line in Coconut source)
        if _coconut.isinstance(l, LayoutLR):  #295 (line in Coconut source)
            _coconut_case_l_1 = l  #295 (line in Coconut source)
            return (_coconut_case_l_1.left_axis, _coconut_case_l_1.right_axis)  #295 (line in Coconut source)


        raise _coconut.NotImplementedError  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'AnyLayout', "return": '(_coconut.typing.Tuple[LayoutAxis, LayoutAxis])'})  #292 (line in Coconut source)
    def _y_axes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_0:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Layout):  #294 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_0  #294 (line in Coconut source)
                    if not _coconut_match_kwargs:  #294 (line in Coconut source)
                        _coconut_match_check_0 = True  #294 (line in Coconut source)
            if _coconut_match_check_0:  #294 (line in Coconut source)
                l = _coconut_match_set_name_l  #294 (line in Coconut source)

                return (l.y_axis, l.y_axis._replace(title=""))  #294 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, LayoutLR):  #295 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_1  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                l = _coconut_match_set_name_l  #295 (line in Coconut source)

                return (l.left_axis, l.right_axis)  #295 (line in Coconut source)



        if _coconut_match_check_0 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _y_axes:', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




if TYPE_CHECKING:  #298 (line in Coconut source)
    def _sides(l: AnyLayout) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Plot], _coconut.typing.Sequence[Plot]]):  #298 (line in Coconut source)
        """The plots of the left axis, and those of the right axis."""  #298 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #298 (line in Coconut source)
            if _coconut.isinstance(l, Layout) or _coconut.isinstance(l, LayoutLR):  #298 (line in Coconut source)
                pass  #298 (line in Coconut source)
            else:  #298 (line in Coconut source)
                _coconut.match_must_be_total(l)  #298 (line in Coconut source)
        if _coconut.isinstance(l, Layout):  #301 (line in Coconut source)
            _coconut_case_l_2 = l  #301 (line in Coconut source)
            return (list(map(toPlot, _coconut_case_l_2.plots)), [])  #301 (line in Coconut source)
        if _coconut.isinstance(l, LayoutLR):  #302 (line in Coconut source)
            _coconut_case_l_3 = l  #303 (line in Coconut source)
            return ([toPlot(p.x) for p in _coconut_case_l_3.plots if (isinstance)(p, Left)], [toPlot(p.x) for p in _coconut_case_l_3.plots if (isinstance)(p, Right)])  #303 (line in Coconut source)


# Drawing:


        raise _coconut.NotImplementedError  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'AnyLayout', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[Plot], _coconut.typing.Sequence[Plot]])'})  #298 (line in Coconut source)
    def _sides(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)
        """The plots of the left axis, and those of the right axis."""  #298 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #298 (line in Coconut source)
        if not _coconut_match_check_1:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Layout):  #301 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_2  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)
                l = _coconut_match_set_name_l  #301 (line in Coconut source)

                return (list(map(toPlot, l.plots)), [])  #301 (line in Coconut source)

        if not _coconut_match_check_1:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, LayoutLR):  #302 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_3  #302 (line in Coconut source)
                    if not _coconut_match_kwargs:  #302 (line in Coconut source)
                        _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                l = _coconut_match_set_name_l  #302 (line in Coconut source)

                return ([toPlot(p.x) for p in l.plots if (isinstance)(p, Left)], [toPlot(p.x) for p in l.plots if (isinstance)(p, Right)])  #303 (line in Coconut source)






        if _coconut_match_check_1 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sides:', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




class _Axes(_coconut.typing.NamedTuple("_Axes", [("bottom", 'AxisT'), ("left", 'AxisT'), ("top", 'AxisT'), ("right", 'AxisT')])):  #310 (line in Coconut source)
    """A layout's axes, some of which might not be seen."""  #311 (line in Coconut source)


    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('bottom', 'left', 'top', 'right')  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        bottom: AxisT  #310 (line in Coconut source)
        left: AxisT  #310 (line in Coconut source)
        top: AxisT  #310 (line in Coconut source)
        right: AxisT  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bottom, left, top, right,) = _coconut.data_field_getters(4)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bottom', 'left', 'top', 'right'))  #310 (line in Coconut source)

def _visible(axis: AxisT) -> bool:  #314 (line in Coconut source)
    return any(axis.axis.visibility)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visible)  #314 (line in Coconut source)


def _axes(l: AnyLayout) -> _Axes:  #317 (line in Coconut source)
    lefts, rights = _sides(l)  #318 (line in Coconut source)
    left_axis, right_axis = _y_axes(l)  #319 (line in Coconut source)
    xs = _x_values(l)  #320 (line in Coconut source)
    left_ys = [y for p in lefts for y in p.all_points[1]]  #321 (line in Coconut source)
    right_ys = left_ys if (isinstance)(l, Layout) else [y for p in rights for y in p.all_points[1]]  #322 (line in Coconut source)

    @_coconut_tco  #324 (line in Coconut source)
    def axis(edge: RectEdge, settings: LayoutAxis, visibility: AxisVisibility, values: _coconut.typing.Sequence[T.Any]) -> AxisT:  #324 (line in Coconut source)
        made = settings.override(settings.generate(values))  #325 (line in Coconut source)
# (some axes hide parts of themselves)
        both = AxisVisibility(*(a and b for a, b in zip(made.visibility, visibility)))  #327 (line in Coconut source)
        return _coconut_tail_call_of(AxisT)(edge, settings.style, settings.reverse, made._replace(visibility=both))  #328 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(axis, None, lambda: {"RectEdge": lambda: RectEdge, "LayoutAxis": lambda: LayoutAxis, "AxisVisibility": lambda: AxisVisibility, "_coconut": lambda: _coconut, "T": lambda: T, "AxisT": lambda: AxisT})  #324 (line in Coconut source)


    return _Axes(  #330 (line in Coconut source)
        axis(E_Bottom(), l.x_axis, l.bottom_axis_visibility, xs),  #331 (line in Coconut source)
        axis(E_Left(), left_axis, l.left_axis_visibility, left_ys),  #332 (line in Coconut source)
        axis(E_Top(), l.x_axis, l.top_axis_visibility, xs),  #333 (line in Coconut source)
        axis(E_Right(), right_axis, l.right_axis_visibility, right_ys))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_axes)  #317 (line in Coconut source)


def _x_values(l: AnyLayout) -> _coconut.typing.Sequence[T.Any]:  #338 (line in Coconut source)
    return [x for ps in _sides(l) for p in ps for x in p.all_points[0]]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_values)  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def layoutToRenderable(l: Layout) -> Renderable[LayoutPick]:  #341 (line in Coconut source)
    """
    layoutToRenderable :: (Ord x, Ord y) => Layout x y -> Renderable (LayoutPick x y y)
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(fillBackground)(l.background, gridToRenderable(layoutToGrid(l)))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutToRenderable)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def layoutLRToRenderable(l: LayoutLR) -> Renderable[LayoutPick]:  #348 (line in Coconut source)
    """
    layoutLRToRenderable :: (Ord x, Ord yl, Ord yr) => LayoutLR x yl yr -> Renderable (LayoutPick x yl yr)
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(fillBackground)(l.background, gridToRenderable(layoutLRToGrid(l)))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutLRToRenderable)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def layoutToGrid(l: Layout) -> Grid[Renderable[LayoutPick]]:  #355 (line in Coconut source)
    """
    layoutToGrid :: (Ord x, Ord y) => Layout x y -> Grid (Renderable (LayoutPick x y y))
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_to_grid)(l)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutToGrid)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def layoutLRToGrid(l: LayoutLR) -> Grid[Renderable[LayoutPick]]:  #362 (line in Coconut source)
    """
    layoutLRToGrid :: (Ord x, Ord yl, Ord yr) => LayoutLR x yl yr -> Grid (Renderable (LayoutPick x yl yr))
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_to_grid)(l)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutLRToGrid)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _to_grid(l: AnyLayout) -> Grid[Renderable[LayoutPick]]:  #369 (line in Coconut source)
    plots = _margins(l.margin, _plot_area(l))  #370 (line in Coconut source)
    legend = _legends(l, _legend_items(l))  #371 (line in Coconut source)
    _coconut_case_match_to_0 = l.legend  #372 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #373 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #373 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #373 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, LegendStyle):  #373 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, LegendStyle, 'LegendStyle', 0, ('position',))  #373 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #373 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_5, 'position', _coconut_sentinel)  #373 (line in Coconut source)
                    if (_coconut_match_temp_7 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_7, LegendAbove)):  #373 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, LegendAbove, 'LegendAbove', 0)  # type: _coconut_matched_fields  #373 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #373 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #373 (line in Coconut source)
        joined = wideAbove(legend, plots)  #373 (line in Coconut source)
    else:  #374 (line in Coconut source)
        if not TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just)  #374 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #374 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #374 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #374 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #374 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, LegendStyle):  #374 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LegendStyle, 'LegendStyle', 0, ('position',))  #374 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #374 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_10, 'position', _coconut_sentinel)  #374 (line in Coconut source)
                            if (_coconut_match_temp_12 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_12, LegendRight)):  #374 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, LegendRight, 'LegendRight', 0)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #374 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #374 (line in Coconut source)
            joined = besideTall(plots, legend)  #374 (line in Coconut source)
        else:  #375 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just):  #375 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #375 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #375 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, LegendStyle):  #375 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, LegendStyle, 'LegendStyle', 0, ('position',))  #375 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #375 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut.getattr(_coconut_match_temp_15, 'position', _coconut_sentinel)  #375 (line in Coconut source)
                                if (_coconut_match_temp_17 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_17, LegendLeft)):  #375 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, LegendLeft, 'LegendLeft', 0)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                                    if _coconut_match_temp_18 is not None:  #375 (line in Coconut source)
                                        _coconut_case_match_check_0 = True  #375 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #375 (line in Coconut source)
                joined = tallBeside(legend, plots)  #375 (line in Coconut source)
            else:  #376 (line in Coconut source)
                joined = aboveWide(plots, legend)  #376 (line in Coconut source)
    return _coconut_tail_call_of(wideAbove)(_title(l), joined)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_grid)  #369 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _title(l: AnyLayout) -> Renderable[LayoutPick]:  #380 (line in Coconut source)
    if l.title:  #383 (line in Coconut source)
        return _coconut_tail_call_of(addMargins)((l.margin / 2, 0, 0, 0), mapPickFn(  #381 (line in Coconut source)
            LayoutPick_Title, label(l.title_style, HTA_Centre(), VTA_Centre(), l.title)))  #382 (line in Coconut source)
    return emptyRenderable  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #380 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _margins(size: float, grid: Grid[Renderable[LayoutPick]]) -> Grid[Renderable[LayoutPick]]:  #386 (line in Coconut source)
    space = tval(spacer((size, size)))  #387 (line in Coconut source)
    return _coconut_tail_call_of(aboveN)([besideN([empty, space, empty]), besideN([space, grid, space]), besideN([empty, space, empty])])  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_margins)  #386 (line in Coconut source)


def _legend_items(l: AnyLayout) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[LegendItem], _coconut.typing.Sequence[LegendItem]]):  #391 (line in Coconut source)
    lefts, rights = _sides(l)  #392 (line in Coconut source)
    items = lambda ps: [item for p in ps for item in p.legend if item[0]]  #393 (line in Coconut source)
    return (items(lefts), items(rights))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_legend_items)  #391 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def _legends(l: AnyLayout, items: (_coconut.typing.Tuple[_coconut.typing.Sequence[LegendItem], _coconut.typing.Sequence[LegendItem]])) -> Renderable[LayoutPick]:  #397 (line in Coconut source)
    """The left axis's legend, and the right one's."""  #398 (line in Coconut source)
    lefts, rights = items  #399 (line in Coconut source)
    room = weights((1, 1), tval(emptyRenderable))  #400 (line in Coconut source)
    return _coconut_tail_call_of(gridToRenderable)(besideN([  #401 (line in Coconut source)
        tval(_legend(l, lefts)), room, *([tval(_legend(l, rights)),] if (isinstance)(l, LayoutLR) else [])]))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_legends)  #397 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _legend(l: AnyLayout, items: _coconut.typing.Sequence[LegendItem]) -> Renderable[LayoutPick]:  #406 (line in Coconut source)
    _coconut_case_match_to_1 = l.legend  #407 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #408 (line in Coconut source)
    if TYPE_CHECKING:  #408 (line in Coconut source)
        _coconut_match_set_name_style = _coconut_sentinel  #408 (line in Coconut source)
        style = _coconut_sentinel  #408 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #408 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #408 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_19[0]  #408 (line in Coconut source)
            _coconut_case_match_check_1 = True  #408 (line in Coconut source)
    if _coconut_case_match_check_1:  #408 (line in Coconut source)
        style = _coconut_match_set_name_style  #408 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #408 (line in Coconut source)
        if items:  #410 (line in Coconut source)
            return _coconut_tail_call_of(addMargins)(  #408 (line in Coconut source)
                (0, l.margin, l.margin, l.margin), mapPickFn(LayoutPick_Legend, legendToRenderable(Legend(style, items))))  #409 (line in Coconut source)
        return emptyRenderable  #410 (line in Coconut source)
    return emptyRenderable  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_legend)  #406 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _plot_area(l: AnyLayout) -> Grid[Renderable[LayoutPick]]:  #414 (line in Coconut source)
    """The plots, with the axes and their titles around them."""  #415 (line in Coconut source)
    axes = _axes(l)  #416 (line in Coconut source)
    left_axis, right_axis = _y_axes(l)  #417 (line in Coconut source)
    nothing_there = tval(emptyRenderable)  #418 (line in Coconut source)
    plots = Renderable(pure((0, 0)), _coconut_partial(_render_plots, l, axes))  #419 (line in Coconut source)
    _coconut_case_match_to_2 = l.plot_background  #420 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #421 (line in Coconut source)
    if TYPE_CHECKING:  #421 (line in Coconut source)
        _coconut_match_set_name_style = _coconut_sentinel  #421 (line in Coconut source)
        style = _coconut_sentinel  #421 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #421 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #421 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_20[0]  #421 (line in Coconut source)
            _coconut_case_match_check_2 = True  #421 (line in Coconut source)
    if _coconut_case_match_check_2:  #421 (line in Coconut source)
        style = _coconut_match_set_name_style  #421 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #421 (line in Coconut source)
        filled = fillBackground(style, plots)  #421 (line in Coconut source)
    else:  #422 (line in Coconut source)
        filled = plots  #422 (line in Coconut source)

    @_coconut_tco  #424 (line in Coconut source)
    def shown(pick: _coconut.typing.Callable[[T.Any], LayoutPick], axis: AxisT) -> Grid[Renderable[LayoutPick]]:  #424 (line in Coconut source)
        return _coconut_tail_call_of(tval)(mapPickFn(pick, axisToRenderable(axis)) if _visible(axis) else emptyRenderable)  #425 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "LayoutPick": lambda: LayoutPick, "AxisT": lambda: AxisT, "Grid": lambda: Grid, "Renderable": lambda: Renderable})  #424 (line in Coconut source)


    @_coconut_tco  #427 (line in Coconut source)
    def corner(across: AxisT, end: int, down: AxisT, side: int) -> Grid[Renderable[LayoutPick]]:  #427 (line in Coconut source)
        """Room for the labels that go on beyond the ends of the axes."""  #428 (line in Coconut source)
        overhang = lambda axis: axisOverhang(axis) if _visible(axis) else pure((0, 0))  #429 (line in Coconut source)
        return _coconut_tail_call_of(tval)(embedRenderable(  #430 (line in Coconut source)
            overhang(across).__bind__(lambda x: overhang(down).__fmap__(lambda y: spacer((x[end], y[side]))))))  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(corner, None, lambda: {"AxisT": lambda: AxisT, "int": lambda: int, "Grid": lambda: Grid, "Renderable": lambda: Renderable, "LayoutPick": lambda: LayoutPick})  #427 (line in Coconut source)


    def titled(  #434 (line in Coconut source)
        pick: _coconut.typing.Callable[[str], LayoutPick], hta: HTextAnchor, vta: VTextAnchor, angle: float, axis: LayoutAxis  #435 (line in Coconut source)
        ) -> (_coconut.typing.Tuple[Grid[Renderable[LayoutPick]], Grid[Renderable[LayoutPick]]]):  #436 (line in Coconut source)
        """An axis's title, and the gap beside it."""  #437 (line in Coconut source)
        return (  #438 (line in Coconut source)
            tval(mapPickFn(pick, rlabel(axis.title_style, hta, vta, angle, axis.title))),  #439 (line in Coconut source)
            tval(spacer((l.margin, 0)))  #440 (line in Coconut source)
            ) if axis.title else (nothing_there, nothing_there)  #441 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(titled, None,  #434 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "LayoutPick": lambda: LayoutPick, "HTextAnchor": lambda: HTextAnchor, "VTextAnchor": lambda: VTextAnchor, "float": lambda: float, "LayoutAxis": lambda: LayoutAxis,  #435 (line in Coconut source)
        "Grid": lambda: Grid, "Renderable": lambda: Renderable})  #436 (line in Coconut source)


    left_title, left_gap = titled(LayoutPick_YLeftAxisTitle, HTA_Right(), VTA_Centre(), 270, left_axis)  #443 (line in Coconut source)
    right_title, right_gap = titled(LayoutPick_YRightAxisTitle, HTA_Left(), VTA_Centre(), 270, right_axis)  #444 (line in Coconut source)
    bottom_title, _ = titled(LayoutPick_XBottomAxisTitle, HTA_Centre(), VTA_Top(), 0, l.x_axis)  #445 (line in Coconut source)
# (what's empty has to be there, for the columns of both to be the same)
    under = aboveN([  #447 (line in Coconut source)
        besideN([nothing_there,] * 4),  #448 (line in Coconut source)
        besideN([nothing_there, nothing_there, nothing_there, weights((1, 1), tval(filled))])])  #449 (line in Coconut source)
    around = aboveN([  #451 (line in Coconut source)
        besideN([  #452 (line in Coconut source)
            nothing_there, nothing_there, corner(axes.top, 0, axes.left, 1),  #453 (line in Coconut source)
            shown(LayoutPick_XTopAxis, axes.top),  #454 (line in Coconut source)
            corner(axes.top, 1, axes.right, 1), nothing_there, nothing_there]),  #455 (line in Coconut source)
        besideN([  #457 (line in Coconut source)
            left_title, left_gap, shown(LayoutPick_YLeftAxis, axes.left),  #458 (line in Coconut source)
            nothing_there,  #459 (line in Coconut source)
            shown(LayoutPick_YRightAxis, axes.right), right_gap, right_title]),  #460 (line in Coconut source)
        besideN([  #462 (line in Coconut source)
            nothing_there, nothing_there, corner(axes.bottom, 0, axes.left, 0),  #463 (line in Coconut source)
            shown(LayoutPick_XBottomAxis, axes.bottom),  #464 (line in Coconut source)
            corner(axes.bottom, 1, axes.right, 0), nothing_there, nothing_there]),  #465 (line in Coconut source)
        besideN([  #467 (line in Coconut source)
            nothing_there, nothing_there, nothing_there, bottom_title, nothing_there, nothing_there, nothing_there])])  #468 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(around, under)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plot_area)  #414 (line in Coconut source)


@do  #474 (line in Coconut source)
async def _render_plots(l: AnyLayout, axes: _Axes, size: RectSize) -> BackendProgram[PickFn[LayoutPick]]:  #475 (line in Coconut source)
    w, h = size  #476 (line in Coconut source)
    lefts, rights = _sides(l)  #477 (line in Coconut source)
    lines = mapM_(  #478 (line in Coconut source)
        _coconut_partial(renderAxisGrid, size), [axis for axis in (axes.top, axes.bottom, axes.left, axes.right) if _visible(axis)])  #479 (line in Coconut source)
    await unless(l.grid_last, lines)  #481 (line in Coconut source)
    await withClipRegion(Rect(Point(0, 0), Point(w, h)), (seqM)(mapM_(_coconut_partial(_render_plot, size, axes.bottom, axes.left), lefts), mapM_(  #482 (line in Coconut source)
        _coconut_partial(_render_plot, size, axes.bottom, axes.right), rights)))  #483 (line in Coconut source)
    await when(l.grid_last, lines)  #485 (line in Coconut source)
    across, up = (0.0, w), (h, 0.0)  #486 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    def _coconut_lambda_0(p: Point):  #487 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LayoutPick_PlotArea(  #487 (line in Coconut source)
            axes.bottom.axis.tropweiv(_reversed(axes.bottom, across), p.x),  #488 (line in Coconut source)
            axes.left.axis.tropweiv(_reversed(axes.left, up), p.y),  #489 (line in Coconut source)
            axes.right.axis.tropweiv(_reversed(axes.right, up), p.y)))  #490 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Point": lambda: Point})  #487 (line in Coconut source)



    return pure(_coconut_lambda_0)  #487 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_plots)  #474 (line in Coconut source)


def _reversed(axis: AxisT, r: Range) -> Range:  #494 (line in Coconut source)
    return (r[1], r[0]) if axis.reverse else r  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #494 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _render_plot(size: RectSize, x_axis: AxisT, y_axis: AxisT, plot: Plot) -> BackendProgram[Unit]:  #497 (line in Coconut source)
    across, up = _reversed(x_axis, (0, size[0])), _reversed(y_axis, (size[1], 0))  #498 (line in Coconut source)
    return _coconut_tail_call_of(plot.render)(lambda x, y: Point(_place(x_axis.axis, across, x), _place(y_axis.axis, up, y)))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_plot)  #497 (line in Coconut source)


if TYPE_CHECKING:  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def _place(axis: AxisData[T.Any], ends: Range, x: Limit[T.Any]) -> float:  #502 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #502 (line in Coconut source)
            if _coconut.isinstance(ends, _coconut.tuple) and _coconut.len(ends) == 2:  #502 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(LMin, 0)[0] or LMin) or _coconut.isinstance(x, _coconut.unhandled_data_type(LMax, 0)[0] or LMax) or _coconut.isinstance(x, _coconut.unhandled_data_type(LValue, 1)[0] or LValue):  #502 (line in Coconut source)
                    pass  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #502 (line in Coconut source)
            else:  #502 (line in Coconut source)
                _coconut.match_unhandled(ends)  #502 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(LValue, 1)[0] or LValue):  #502 (line in Coconut source)
                    pass  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #502 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LMin, 'LMin', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LMax, 'LMax', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LValue, 'LValue', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_item_0 = ends  #504 (line in Coconut source)
        _coconut_case_item_1 = x  #504 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LMin, _coconut.typing.cast(LMin, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #504 (line in Coconut source)
        if _coconut.bool():  #504 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #504 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #504 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #504 (line in Coconut source)
            start = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #504 (line in Coconut source)
            return start  #504 (line in Coconut source)
        _coconut_case_item_2 = ends  #505 (line in Coconut source)
        _coconut_case_item_3 = x  #505 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LMax, _coconut.typing.cast(LMax, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #505 (line in Coconut source)
        if _coconut.bool():  #505 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #505 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #505 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_1)  #505 (line in Coconut source)
            end = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #505 (line in Coconut source)
            return end  #505 (line in Coconut source)
        if _coconut.isinstance(x, LValue):  #506 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(LValue)(x)[0]  #506 (line in Coconut source)
            return axis.viewport(ends, _coconut_case_x_0)  #506 (line in Coconut source)


# Several layouts:


        raise _coconut.NotImplementedError  #502 (line in Coconut source)
else:  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    @_coconut_match_params('3 axis, ends, x', {"axis": 'AxisData[T.Any]', "ends": 'Range', "x": 'Limit[T.Any]', "return": 'float'})  #503 (line in Coconut source)
    def _place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #502 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #502 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #502 (line in Coconut source)
        if not _coconut_match_check_2:  #504 (line in Coconut source)
            if _coconut_match_args_len == 3:  #504 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #504 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #504 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut.isinstance(_coconut_match_temp_22, LMin)):  #504 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_21[0]  #504 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, LMin, 'LMin', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #504 (line in Coconut source)
                        if not _coconut_match_kwargs:  #504 (line in Coconut source)
                            _coconut_match_check_2 = True  #504 (line in Coconut source)
            if _coconut_match_check_2:  #504 (line in Coconut source)
                start = _coconut_match_set_name_start  #504 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #504 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _place:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #504 (line in Coconut source)

                return start  #504 (line in Coconut source)

        if not _coconut_match_check_2:  #505 (line in Coconut source)
            if _coconut_match_args_len == 3:  #505 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #505 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #505 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut.isinstance(_coconut_match_temp_25, LMax)):  #505 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_24[1]  #505 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, LMax, 'LMax', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_2 = True  #505 (line in Coconut source)
            if _coconut_match_check_2:  #505 (line in Coconut source)
                end = _coconut_match_set_name_end  #505 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #505 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _place:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #505 (line in Coconut source)

                return end  #505 (line in Coconut source)

        if not _coconut_match_check_2:  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("axis" not in _coconut_match_kwargs) and ("ends" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_axis = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_set_name_ends = _coconut_match_args[1]  #506 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, LValue):  #506 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, LValue, 'LValue', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_2 = True  #506 (line in Coconut source)
            if _coconut_match_check_2:  #506 (line in Coconut source)
                axis = _coconut_match_set_name_axis  #506 (line in Coconut source)
                ends = _coconut_match_set_name_ends  #506 (line in Coconut source)
                x = _coconut_match_set_name_x  #506 (line in Coconut source)

                return _coconut_tail_call_of(axis.viewport)(ends, x)  #506 (line in Coconut source)






        if _coconut_match_check_2 is False:  #502 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _place:', _coconut_match_args, _coconut_match_kwargs)  #502 (line in Coconut source)




class StackedLayouts(_coconut.typing.NamedTuple("StackedLayouts", [("layouts", '_coconut.typing.Sequence[AnyLayout]'), ("compress_legend", 'bool')])):  #512 (line in Coconut source)
    """
    data StackedLayouts x = StackedLayouts {_slayouts_layouts :: [StackedLayout x], _slayouts_compress_legend :: Bool}
    -- which can have one legend for all of them, below the last
    """  #516 (line in Coconut source)
    __slots__ = ()  #512 (line in Coconut source)
    _coconut_is_data = True  #512 (line in Coconut source)
    __match_args__ = ('layouts', 'compress_legend')  #512 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #512 (line in Coconut source)
    def __eq__(self, other):  #512 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #512 (line in Coconut source)
    def __hash__(self):  #512 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #512 (line in Coconut source)
    if not TYPE_CHECKING:  #512 (line in Coconut source)
        layouts: _coconut.typing.Sequence[AnyLayout]  #512 (line in Coconut source)
        compress_legend: bool  #512 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #512 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #512 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #512 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #512 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #512 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layouts, compress_legend,) = _coconut.data_field_getters(2)  #512 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #512 (line in Coconut source)
    def __new__(cls, layouts: _coconut.typing.Sequence[AnyLayout]=(), compress_legend: bool=True):  #512 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (layouts, compress_legend))  #512 (line in Coconut source)
    if not TYPE_CHECKING:  #512 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #512 (line in Coconut source)
        _field_defaults = {"layouts": __new__.__defaults__[0], "compress_legend": __new__.__defaults__[1]}  #512 (line in Coconut source)

    @_coconut_tco  #517 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #517 (line in Coconut source)
        return _coconut_tail_call_of(renderStackedLayouts)(self)  #517 (line in Coconut source)


#: slayouts_layouts :: Lens' (StackedLayouts x) [StackedLayout x]
#: -- a StackedLayout is just a Layout or a LayoutLR

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layouts', 'compress_legend'))  #517 (line in Coconut source)

slayouts_layouts: Lens = field("layouts")  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #522 (line in Coconut source)
#: slayouts_compress_legend :: Lens' (StackedLayouts x) Bool
slayouts_compress_legend: Lens = field("compress_legend")  #524 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #524 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def renderStackedLayouts(stacked: StackedLayouts) -> Renderable[LayoutPick]:  #527 (line in Coconut source)
    """
    renderStackedLayouts :: Ord x => StackedLayouts x -> Renderable ()
    """  #530 (line in Coconut source)
    layouts = stacked.layouts  #531 (line in Coconut source)
    if not layouts:  #532 (line in Coconut source)
        return emptyRenderable  #533 (line in Coconut source)
    xs = [x for l in layouts for x in _x_values(l)]  #534 (line in Coconut source)
    every = [_legend_items(l) for l in layouts]  #535 (line in Coconut source)
    together = ([x for lefts, _ in every for x in lefts], [x for _, rights in every for x in rights])  #536 (line in Coconut source)

    @_coconut_tco  #538 (line in Coconut source)
    def one(i: int, l: AnyLayout) -> Grid[Renderable[LayoutPick]]:  #538 (line in Coconut source)
        items = every[i] if not stacked.compress_legend else together if i == len(layouts) - 1 else ([], [])  #539 (line in Coconut source)
# (all of the values, for every x axis to be the same)
        same = l.x_axis._replace(generate=lambda _: l.x_axis.generate(xs))  #541 (line in Coconut source)
        area = _margins(l.margin, _plot_area(l._replace(x_axis=same)))  #542 (line in Coconut source)
        return _coconut_tail_call_of(aboveWide)(wideAbove(_title(l), area), _legends(l, items) if any(items) else emptyRenderable)  #543 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"int": lambda: int, "AnyLayout": lambda: AnyLayout, "Grid": lambda: Grid, "Renderable": lambda: Renderable, "LayoutPick": lambda: LayoutPick})  #538 (line in Coconut source)


    return _coconut_tail_call_of(gridToRenderable)(fullOverlayUnder(  #545 (line in Coconut source)
        fillBackground(layouts[0].background, emptyRenderable), aboveN(starmap(one, enumerate(layouts)))))  #546 (line in Coconut source)


# Changing the style of several things:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStackedLayouts)  #527 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def _all_of(*setters: Setter) -> Setter:  #553 (line in Coconut source)
    """
    A setter of everything that any of some others set.
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(sets)(lambda func, s: reduce(lambda x, setter: over(setter, func, x), setters, s))  #557 (line in Coconut source)


#: layout_axes_styles :: Setter' (Layout x y) AxisStyle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #553 (line in Coconut source)


layout_axes_styles: Setter = _all_of(_coconut_forward_compose(laxis_style, layout_x_axis), _coconut_forward_compose(laxis_style, layout_y_axis))  #561 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #561 (line in Coconut source)

#: layout_axes_title_styles :: Setter' (Layout x y) FontStyle
layout_axes_title_styles: Setter = _all_of(_coconut_forward_compose(laxis_title_style, layout_x_axis), _coconut_forward_compose(laxis_title_style, layout_y_axis))  #564 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #564 (line in Coconut source)

#: layout_all_font_styles :: Setter' (Layout x y) FontStyle
layout_all_font_styles: Setter = _all_of(  #567 (line in Coconut source)
    layout_axes_title_styles,  #568 (line in Coconut source)
    _coconut_forward_compose(axis_label_style, layout_axes_styles),  #569 (line in Coconut source)
    _coconut_forward_compose(legend_label_style, _Just, layout_legend),  #570 (line in Coconut source)
    layout_title_style)  #571 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #567 (line in Coconut source)

#: layout_foreground :: Setter' (Layout x y) (AlphaColour Double)
layout_foreground: Setter = _all_of(  #575 (line in Coconut source)
    _coconut_forward_compose(font_color, layout_all_font_styles), _coconut_forward_compose(line_color, axis_line_style, layout_axes_styles))  #576 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #575 (line in Coconut source)

#: layoutlr_axes_styles :: Setter' (LayoutLR x y1 y2) AxisStyle
layoutlr_axes_styles: Setter = _all_of(  #580 (line in Coconut source)
    _coconut_forward_compose(laxis_style, layoutlr_x_axis), _coconut_forward_compose(laxis_style, layoutlr_left_axis), _coconut_forward_compose(laxis_style, layoutlr_right_axis))  #581 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #580 (line in Coconut source)

#: layoutlr_axes_title_styles :: Setter' (LayoutLR x y1 y2) FontStyle
layoutlr_axes_title_styles: Setter = _all_of(  #585 (line in Coconut source)
    _coconut_forward_compose(laxis_title_style,  #588 (line in Coconut source)
    layoutlr_x_axis), _coconut_forward_compose(laxis_title_style,  #586 (line in Coconut source)
    layoutlr_left_axis), _coconut_forward_compose(laxis_title_style,  #587 (line in Coconut source)
    layoutlr_right_axis))  #588 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #585 (line in Coconut source)

#: layoutlr_all_font_styles :: Setter' (LayoutLR x y1 y2) FontStyle
layoutlr_all_font_styles: Setter = _all_of(  #592 (line in Coconut source)
    layoutlr_axes_title_styles,  #593 (line in Coconut source)
    _coconut_forward_compose(axis_label_style, layoutlr_axes_styles),  #594 (line in Coconut source)
    _coconut_forward_compose(legend_label_style, _Just, layoutlr_legend),  #595 (line in Coconut source)
    layoutlr_title_style)  #596 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #592 (line in Coconut source)

#: layoutlr_foreground :: Setter' (LayoutLR x y1 y2) (AlphaColour Double)
layoutlr_foreground: Setter = _all_of(  #600 (line in Coconut source)
    _coconut_forward_compose(font_color, layoutlr_all_font_styles), _coconut_forward_compose(line_color, axis_line_style, layoutlr_axes_styles))  #601 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #600 (line in Coconut source)


__all__ = [  #605 (line in Coconut source)
    "LayoutAxis",  #606 (line in Coconut source)
    "laxis_title_style",  #607 (line in Coconut source)
    "laxis_title",  #608 (line in Coconut source)
    "laxis_style",  #609 (line in Coconut source)
    "laxis_generate",  #610 (line in Coconut source)
    "laxis_override",  #611 (line in Coconut source)
    "laxis_reverse",  #612 (line in Coconut source)
    "LayoutPick",  #613 (line in Coconut source)
    "LayoutPick_Legend",  #614 (line in Coconut source)
    "LayoutPick_Title",  #615 (line in Coconut source)
    "LayoutPick_XTopAxisTitle",  #616 (line in Coconut source)
    "LayoutPick_XBottomAxisTitle",  #617 (line in Coconut source)
    "LayoutPick_YLeftAxisTitle",  #618 (line in Coconut source)
    "LayoutPick_YRightAxisTitle",  #619 (line in Coconut source)
    "LayoutPick_PlotArea",  #620 (line in Coconut source)
    "LayoutPick_XTopAxis",  #621 (line in Coconut source)
    "LayoutPick_XBottomAxis",  #622 (line in Coconut source)
    "LayoutPick_YLeftAxis",  #623 (line in Coconut source)
    "LayoutPick_YRightAxis",  #624 (line in Coconut source)
    "Layout",  #625 (line in Coconut source)
    "layout_background",  #626 (line in Coconut source)
    "layout_plot_background",  #627 (line in Coconut source)
    "layout_title",  #628 (line in Coconut source)
    "layout_title_style",  #629 (line in Coconut source)
    "layout_x_axis",  #630 (line in Coconut source)
    "layout_top_axis_visibility",  #631 (line in Coconut source)
    "layout_bottom_axis_visibility",  #632 (line in Coconut source)
    "layout_y_axis",  #633 (line in Coconut source)
    "layout_left_axis_visibility",  #634 (line in Coconut source)
    "layout_right_axis_visibility",  #635 (line in Coconut source)
    "layout_margin",  #636 (line in Coconut source)
    "layout_plots",  #637 (line in Coconut source)
    "layout_legend",  #638 (line in Coconut source)
    "layout_grid_last",  #639 (line in Coconut source)
    "LayoutLR",  #640 (line in Coconut source)
    "layoutlr_background",  #641 (line in Coconut source)
    "layoutlr_plot_background",  #642 (line in Coconut source)
    "layoutlr_title",  #643 (line in Coconut source)
    "layoutlr_title_style",  #644 (line in Coconut source)
    "layoutlr_x_axis",  #645 (line in Coconut source)
    "layoutlr_top_axis_visibility",  #646 (line in Coconut source)
    "layoutlr_bottom_axis_visibility",  #647 (line in Coconut source)
    "layoutlr_left_axis",  #648 (line in Coconut source)
    "layoutlr_right_axis",  #649 (line in Coconut source)
    "layoutlr_left_axis_visibility",  #650 (line in Coconut source)
    "layoutlr_right_axis_visibility",  #651 (line in Coconut source)
    "layoutlr_plots",  #652 (line in Coconut source)
    "layoutlr_legend",  #653 (line in Coconut source)
    "layoutlr_margin",  #654 (line in Coconut source)
    "layoutlr_grid_last",  #655 (line in Coconut source)
    "AnyLayout",  #656 (line in Coconut source)
    "layoutToRenderable",  #657 (line in Coconut source)
    "layoutLRToRenderable",  #658 (line in Coconut source)
    "layoutToGrid",  #659 (line in Coconut source)
    "layoutLRToGrid",  #660 (line in Coconut source)
    "StackedLayouts",  #661 (line in Coconut source)
    "slayouts_layouts",  #662 (line in Coconut source)
    "slayouts_compress_legend",  #663 (line in Coconut source)
    "renderStackedLayouts",  #664 (line in Coconut source)
    "layout_axes_styles",  #665 (line in Coconut source)
    "layout_axes_title_styles",  #666 (line in Coconut source)
    "layout_all_font_styles",  #667 (line in Coconut source)
    "layout_foreground",  #668 (line in Coconut source)
    "layoutlr_axes_styles",  #669 (line in Coconut source)
    "layoutlr_axes_title_styles",  #670 (line in Coconut source)
    "layoutlr_all_font_styles",  #671 (line in Coconut source)
    "layoutlr_foreground"]  #672 (line in Coconut source)
