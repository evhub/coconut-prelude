#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e5989de

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Pie.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Pie (the Chart package): pie charts.

    PieLayout("Browsers", PieChart([PieItem("Firefox", 30), PieItem("Chrome", 60, offset=20)]))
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



import math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #15 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #16 (line in Coconut source)
from prelude.Data.Colour import black  #16 (line in Coconut source)
from prelude.Data.Colour.Names import white  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontWeightBold  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePoint  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawTextA  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDimension  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import arc  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import close  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import lineTo  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import polyline  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import aboveN  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import gridToRenderable  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tval  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import weights  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #56 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #56 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import addMargins  #56 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import fillBackground  #56 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import label  #56 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import nullPickFn  #56 (line in Coconut source)


class PieItem(_coconut.NamedTuple("PieItem", [("label", 'str'), ("value", 'float'), ("offset", 'float')])):  #66 (line in Coconut source)
    """
    data PieItem = PieItem {_pitem_label :: String, _pitem_offset, _pitem_value :: Double}
    -- where the offset is how far a slice is pulled out
    """  #70 (line in Coconut source)


    #: pitem_label :: Lens' PieItem String
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('label', 'value', 'offset')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        label: str  #66 (line in Coconut source)
        value: float  #66 (line in Coconut source)
        offset: float  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, value, offset,) = _coconut.data_field_getters(3)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls, label: str="", value: float=0.0, offset: float=0.0):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (label, value, offset))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #66 (line in Coconut source)
        _field_defaults = {"label": __new__.__defaults__[0], "value": __new__.__defaults__[1], "offset": __new__.__defaults__[2]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'value', 'offset'))  #66 (line in Coconut source)

pitem_label: Lens = field("label")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
#: pitem_offset :: Lens' PieItem Double
pitem_offset: Lens = field("offset")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: pitem_value :: Lens' PieItem Double
pitem_value: Lens = field("value")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


class PieChart(_coconut.NamedTuple("PieChart", [("data_", '_coconut.typing.Sequence[PieItem]'), ("colors", '_coconut.typing.Iterable[AnyColour]'), ("label_style", 'FontStyle'), ("label_line_style", 'LineStyle'), ("start_angle", 'float')])):  #81 (line in Coconut source)
    """
    data PieChart = PieChart {_pie_data, _pie_colors, _pie_label_style, _pie_label_line_style, _pie_start_angle}
    -- which starts at an angle in degrees, and goes clockwise
    """  #91 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('data_', 'colors', 'label_style', 'label_line_style', 'start_angle')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        data_: _coconut.typing.Sequence[PieItem]  #81 (line in Coconut source)
        colors: _coconut.typing.Iterable[AnyColour]  #81 (line in Coconut source)
        label_style: FontStyle  #81 (line in Coconut source)
        label_line_style: LineStyle  #81 (line in Coconut source)
        start_angle: float  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (data_, colors, label_style, label_line_style, start_angle,) = _coconut.data_field_getters(5)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        data_: _coconut.typing.Sequence[PieItem]=(),  #82 (line in Coconut source)
        colors: _coconut.typing.Iterable[AnyColour]=defaultColorSeq,  #83 (line in Coconut source)
        label_style: FontStyle=FontStyle(),  #84 (line in Coconut source)
        label_line_style: LineStyle=solidLine(1, black),  #85 (line in Coconut source)
        start_angle: float=0.0):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (data_, colors, label_style, label_line_style, start_angle))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #81 (line in Coconut source)
        _field_defaults = {"data_": __new__.__defaults__[0], "colors": __new__.__defaults__[1], "label_style": __new__.__defaults__[2], "label_line_style": __new__.__defaults__[3], "start_angle": __new__.__defaults__[4]}  #81 (line in Coconut source)

    @_coconut_tco  #92 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(pieChartToRenderable)(self)  #92 (line in Coconut source)


    #: pie_data :: Lens' PieChart [PieItem]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('data_', 'colors', 'label_style', 'label_line_style', 'start_angle'))  #92 (line in Coconut source)

pie_data: Lens = field("data_")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
#: pie_colors :: Lens' PieChart [AlphaColour Double]
pie_colors: Lens = field("colors")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
#: pie_label_style :: Lens' PieChart FontStyle
pie_label_style: Lens = field("label_style")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
#: pie_label_line_style :: Lens' PieChart LineStyle
pie_label_line_style: Lens = field("label_line_style")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
#: pie_start_angle :: Lens' PieChart Double
pie_start_angle: Lens = field("start_angle")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


class PieLayout(_coconut.NamedTuple("PieLayout", [("title", 'str'), ("plot", 'PieChart'), ("title_style", 'FontStyle'), ("background", 'FillStyle'), ("margin", 'float')])):  #107 (line in Coconut source)
    """
    data PieLayout = PieLayout {_pie_title, _pie_title_style, _pie_plot, _pie_background, _pie_margin}
    """  #116 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('title', 'plot', 'title_style', 'background', 'margin')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        title: str  #107 (line in Coconut source)
        plot: PieChart  #107 (line in Coconut source)
        title_style: FontStyle  #107 (line in Coconut source)
        background: FillStyle  #107 (line in Coconut source)
        margin: float  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, plot, title_style, background, margin,) = _coconut.data_field_getters(5)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        title: str="",  #108 (line in Coconut source)
        plot: PieChart=PieChart(),  #109 (line in Coconut source)
        title_style: FontStyle=FontStyle(size=15, weight=FontWeightBold()),  #110 (line in Coconut source)
        background: FillStyle=solidFillStyle(white),  #111 (line in Coconut source)
        margin: float=10.0):  #112 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, plot, title_style, background, margin))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #107 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "plot": __new__.__defaults__[1], "title_style": __new__.__defaults__[2], "background": __new__.__defaults__[3], "margin": __new__.__defaults__[4]}  #107 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(pieToRenderable)(self)  #117 (line in Coconut source)


    #: pie_title :: Lens' PieLayout String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'plot', 'title_style', 'background', 'margin'))  #117 (line in Coconut source)

pie_title: Lens = field("title")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
#: pie_title_style :: Lens' PieLayout FontStyle
pie_title_style: Lens = field("title_style")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
#: pie_plot :: Lens' PieLayout PieChart
pie_plot: Lens = field("plot")  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
#: pie_background :: Lens' PieLayout FillStyle
pie_background: Lens = field("background")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
#: pie_margin :: Lens' PieLayout Double
pie_margin: Lens = field("margin")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def pieToRenderable(p: PieLayout) -> Renderable[T.Any]:  #132 (line in Coconut source)
    """
    pieToRenderable :: PieLayout -> Renderable (PickFn a)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(fillBackground)(p.background, gridToRenderable(aboveN([  #136 (line in Coconut source)
        tval(  #137 (line in Coconut source)
            addMargins(  #138 (line in Coconut source)
                (p.margin / 2, 0, 0, 0),  #139 (line in Coconut source)
                label(p.title_style, HTA_Centre(), VTA_Top(), p.title))),  #140 (line in Coconut source)
        weights(  #143 (line in Coconut source)
            (1, 1),  #144 (line in Coconut source)
            tval(  #145 (line in Coconut source)
                addMargins(  #146 (line in Coconut source)
                    (p.margin, p.margin, p.margin, p.margin),  #147 (line in Coconut source)
                    pieChartToRenderable(p.plot))))])))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pieToRenderable)  #132 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def pieChartToRenderable(p: PieChart) -> Renderable[T.Any]:  #155 (line in Coconut source)
    """
    pieChartToRenderable :: PieChart -> Renderable (PickFn a)
    """  #158 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x * 2, y * 2)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #159 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
                y = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #159 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #159 (line in Coconut source)
            if _coconut_match_kwargs:  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
            x = _coconut_match_set_name_x  #159 (line in Coconut source)
            y = _coconut_match_set_name_y  #159 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #159 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
            return (x * 2, y * 2)  #159 (line in Coconut source)

    return _coconut_tail_call_of(Renderable)(_extra(p).__fmap__((((lambda _coconut_lambda_arg_0: ([((x * 2, y * 2)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))), _coconut_partial(_render, p))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pieChartToRenderable)  #155 (line in Coconut source)


_gap = 5.0  #162 (line in Coconut source)
_length = 15.0  #163 (line in Coconut source)


@do  #166 (line in Coconut source)
async def _extra(p: PieChart) -> BackendProgram[RectSize]:  #167 (line in Coconut source)
    """How much room there is on each side of the pie."""  #168 (line in Coconut source)
    sizes: _coconut.typing.Sequence[RectSize] = await mapM(  #169 (line in Coconut source)
        lambda item: withFontStyle(p.label_style, textDimension(item.label)), p.data_)  #170 (line in Coconut source)
    more = _gap + _length + max((item.offset for item in p.data_), default=0)  #172 (line in Coconut source)
    return pure((  #173 (line in Coconut source)
        more + max((w for w, _ in sizes), default=0),  #174 (line in Coconut source)
        more + max((h for _, h in sizes), default=0)))  #175 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extra)  #166 (line in Coconut source)


@do  #179 (line in Coconut source)
async def _render(p: PieChart, size: RectSize) -> BackendProgram[PickFn[T.Any]]:  #180 (line in Coconut source)
    extra = await _extra(p)  #181 (line in Coconut source)
    middle = Point(size[0] / 2, size[1] / 2)  #182 (line in Coconut source)
    radius = max(0.0, min(size[0] - 2 * extra[0], size[1] - 2 * extra[1]) / 2)  #183 (line in Coconut source)
    total = sum((item.value for item in p.data_))  #184 (line in Coconut source)
    angles = [  #185 (line in Coconut source)
        p.start_angle + 360 * part / total  #186 (line in Coconut source)
        for part in scan((_coconut.operator.add), (item.value for item in p.data_), 0.0)  #187 (line in Coconut source)
        ] if total else []  #188 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_slice(  #191 (line in Coconut source)
                    p, middle, radius, start, end, color, item)) for  #192 (line in Coconut source)
                [start, end, color, item] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #191 (line in Coconut source)
    else:  #189 (line in Coconut source)
        @_coconut_tco  #189 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #189 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #189 (line in Coconut source)
                start = _coconut_sentinel  #189 (line in Coconut source)
                end = _coconut_sentinel  #189 (line in Coconut source)
                color = _coconut_sentinel  #189 (line in Coconut source)
                item = _coconut_sentinel  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, end, color, item))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #189 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 4)):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, end, color, item))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_1[0]  #189 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_match_temp_1[1]  #189 (line in Coconut source)
            _coconut_match_set_name_color = _coconut_match_temp_1[2]  #189 (line in Coconut source)
            _coconut_match_set_name_item = _coconut_match_temp_1[3]  #189 (line in Coconut source)
            if _coconut_match_kwargs:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, end, color, item))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            start = _coconut_match_set_name_start  #189 (line in Coconut source)
            end = _coconut_match_set_name_end  #189 (line in Coconut source)
            color = _coconut_match_set_name_color  #189 (line in Coconut source)
            item = _coconut_match_set_name_item  #189 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #189 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, end, color, item))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
            return _coconut_tail_call_of(_slice)(  #191 (line in Coconut source)
                        p, middle, radius, start, end, color, item)  #192 (line in Coconut source)

    await mapM_((  #189 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_slice(  #191 (line in Coconut source)
                p, middle, radius, start, end, color, item)) for  #192 (line in Coconut source)
            [start, end, color, item] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #191 (line in Coconut source)
        list(zip(angles, angles[1:], p.colors, p.data_)))  #195 (line in Coconut source)
    return pure(nullPickFn)  #197 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #179 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _ray(middle: Point, angle: float, length: float) -> Point:  #200 (line in Coconut source)
    return _coconut_tail_call_of(pvadd)(  #201 (line in Coconut source)
        middle,  #202 (line in Coconut source)
        Vector(  #203 (line in Coconut source)
            length * math.cos(math.radians(angle)),  #204 (line in Coconut source)
            length * math.sin(math.radians(angle))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ray)  #200 (line in Coconut source)


@do  #210 (line in Coconut source)
async def _slice(  #211 (line in Coconut source)
    p: PieChart,  #212 (line in Coconut source)
    middle: Point,  #213 (line in Coconut source)
    radius: float,  #214 (line in Coconut source)
    start: float,  #215 (line in Coconut source)
    end: float,  #216 (line in Coconut source)
    color: AnyColour,  #217 (line in Coconut source)
    item: PieItem  #218 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #219 (line in Coconut source)
    angle = (start + end) / 2  #220 (line in Coconut source)
    centre = _ray(middle, angle, item.offset)  #221 (line in Coconut source)
    path = arc(centre, radius, math.radians(start), math.radians(end)).__mconcat__(  #222 (line in Coconut source)
        [lineTo(centre), close])  #223 (line in Coconut source)
    await withFillStyle(solidFillStyle(color), fillPath(path))  #225 (line in Coconut source)
    await withLineStyle(LineStyle(color=white), strokePath(path))  #226 (line in Coconut source)
    if not item.label:  #227 (line in Coconut source)
        return pure(())  #228 (line in Coconut source)
    near = await alignStrokePoint(_ray(middle, angle, radius + _gap + item.offset))  #229 (line in Coconut source)
    far = await alignStrokePoint(  #230 (line in Coconut source)
        _ray(middle, angle, radius + _gap + _length + item.offset))  #231 (line in Coconut source)
    width, _ = await withFontStyle(p.label_style, textDimension(item.label))  #233 (line in Coconut source)
    way = 1 if math.cos(math.radians(angle)) > 0 else -1  #234 (line in Coconut source)
    await withLineStyle(  #235 (line in Coconut source)
        p.label_line_style,  #236 (line in Coconut source)
        strokePath(polyline([near, far, Point(far.x + way * (width + _gap), far.y)])))  #237 (line in Coconut source)
    return withFontStyle(p.label_style, drawTextA(  #239 (line in Coconut source)
        HTA_Left() if way > 0 else HTA_Right(),  #240 (line in Coconut source)
        VTA_Bottom(),  #241 (line in Coconut source)
        Point(far.x + way * _gap, far.y),  #242 (line in Coconut source)
        item.label))  #243 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slice)  #210 (line in Coconut source)


__all__ = [  #247 (line in Coconut source)
    "PieItem",  #248 (line in Coconut source)
    "pitem_label",  #249 (line in Coconut source)
    "pitem_offset",  #250 (line in Coconut source)
    "pitem_value",  #251 (line in Coconut source)
    "PieChart",  #252 (line in Coconut source)
    "pie_data",  #253 (line in Coconut source)
    "pie_colors",  #254 (line in Coconut source)
    "pie_label_style",  #255 (line in Coconut source)
    "pie_label_line_style",  #256 (line in Coconut source)
    "pie_start_angle",  #257 (line in Coconut source)
    "PieLayout",  #258 (line in Coconut source)
    "pie_title",  #259 (line in Coconut source)
    "pie_title_style",  #260 (line in Coconut source)
    "pie_plot",  #261 (line in Coconut source)
    "pie_background",  #262 (line in Coconut source)
    "pie_margin",  #263 (line in Coconut source)
    "pieToRenderable",  #264 (line in Coconut source)
    "pieChartToRenderable"]  #265 (line in Coconut source)
