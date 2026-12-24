#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf877dfb8

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Backend/Diagrams.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Backend.Diagrams (the Chart-diagrams package): draws
charts with the diagrams package.

    toFile(FileOptions(), "waves.svg", chart()) |> unIO
    renderableToFile(FileOptions(size=(400, 300)), "pie.png", toRenderable(pie)) |> unIO

A file is SVG, PNG, JPEG, TIFF, or BMP, by its name. Haskell's package comes
with fonts, and this uses the system's. In an SVG, text stays text, so it looks
best where that font is installed. runBackendR gives a chart as a diagram, to use as
a part of another.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import math  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.classes import mconcat  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #21 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #22 (line in Coconut source)
from prelude.Control.Monad.Operational import Return  #23 (line in Coconut source)
from prelude.Control.Monad.Operational import Then  #23 (line in Coconut source)
from prelude.Control.Monad.Operational import view  #23 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #24 (line in Coconut source)
from prelude.Diagrams.Attributes import dashingO  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import lineCap  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import lineJoin  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import lwO  #25 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import renderRasterific  #26 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import fontNamed  #27 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import textBoundingBox  #27 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import textWidth  #27 (line in Coconut source)
from prelude.Diagrams.Backend.SVG import renderSVG  #28 (line in Coconut source)
from prelude.Diagrams.BoundingBox import fromCorners  #29 (line in Coconut source)
from prelude.Diagrams.Combinators import withEnvelope  #30 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #31 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #31 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #32 (line in Coconut source)
from prelude.Diagrams.Direction import direction  #33 (line in Coconut source)
from prelude.Diagrams.Located import Located  #34 (line in Coconut source)
from prelude.Diagrams.Located import at  #34 (line in Coconut source)
from prelude.Diagrams.Path import Path as DPath  #35 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #36 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #36 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #37 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #37 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #37 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #38 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fc  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lc  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import clipBy  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import dims2D  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import baselineText  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import font  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSizeL  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSlant  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontWeight  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import scale  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import translate  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import r2  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import DrawText  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import FillPath  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetAlignments  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetTextSize  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import StrokePath  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithClipRegion  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithFillStyle  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithFontStyle  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithLineStyle  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithTransform  #45 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontSlant  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontWeight  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import bitmapAlignmentFns  #58 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Arc  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import ArcNeg  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Close  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PathStep  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import makeLinesExplicit  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #67 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Layout import Layout  #79 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #80 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #80 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import toRenderable  #80 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.State import execEC  #81 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontError  #82 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #82 (line in Coconut source)
from prelude.Graphics.Text.TrueType import descriptorOf  #82 (line in Coconut source)
from prelude.Graphics.Text.TrueType import fontHeightAtDpi  #82 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #83 (line in Coconut source)


# Interpreting:


class _Env(_coconut.typing.NamedTuple("_Env", [("font_style", 'FontStyle'), ("fill_style", 'FillStyle'), ("line_style", 'LineStyle')])):  #89 (line in Coconut source)
    """What things are drawn with."""  #92 (line in Coconut source)


    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('font_style', 'fill_style', 'line_style')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        font_style: FontStyle  #89 (line in Coconut source)
        fill_style: FillStyle  #89 (line in Coconut source)
        line_style: LineStyle  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (font_style, fill_style, line_style,) = _coconut.data_field_getters(3)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    def __new__(cls,  #89 (line in Coconut source)
        font_style: FontStyle=FontStyle(), fill_style: FillStyle=FillStyle(), line_style: LineStyle=LineStyle()):  #90 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (font_style, fill_style, line_style))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #89 (line in Coconut source)
        _field_defaults = {"font_style": __new__.__defaults__[0], "fill_style": __new__.__defaults__[1], "line_style": __new__.__defaults__[2]}  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('font_style', 'fill_style', 'line_style'))  #89 (line in Coconut source)

if TYPE_CHECKING:  #95 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '_coconut.typing.Optional[(_coconut.typing.Tuple[QDiagram, _Drawn])]')  # type: _coconut.typing.TypeAlias  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '_coconut.typing.Optional[(_coconut.typing.Tuple[QDiagram, _Drawn])]', _coconut.globals())  #95 (line in Coconut source)



@_coconut_tco  #98 (line in Coconut source)
def _run(env: _Env, program: T.Any, drawn: _Drawn=None) -> (_coconut.typing.Tuple[QDiagram, T.Any]):  #98 (line in Coconut source)
    """A program's picture, whose y axis goes down as a chart's does, and its result."""  #99 (line in Coconut source)
    _coconut_case_match_to_0 = view(program)  #100 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #101 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
        x = _coconut_sentinel  #101 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Return):  #101 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Return, 'Return', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #101 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #101 (line in Coconut source)
            _coconut_case_match_check_0 = True  #101 (line in Coconut source)
    if _coconut_case_match_check_0:  #101 (line in Coconut source)
        x = _coconut_match_set_name_x  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
        return (mconcat([QDiagram.__mempty__(), *(d for d, _ in unfold(_ident_pair, drawn))]), x)  #103 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut_sentinel  #104 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #104 (line in Coconut source)
            instr = _coconut_sentinel  #104 (line in Coconut source)
            cont = _coconut_sentinel  #104 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Then):  #104 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #104 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_match_temp_1[0]  #104 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_1[1]  #104 (line in Coconut source)
                _coconut_case_match_check_0 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_0:  #104 (line in Coconut source)
            instr = _coconut_match_set_name_instr  #104 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
            picture, y = _done(env, instr)  #105 (line in Coconut source)
            return _coconut_tail_call_of(_run)(env, cont(y), drawn if picture is None else (picture, drawn))  #106 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Then, 2)[0] or Then):  #100 (line in Coconut source)
                _coconut.match_already_handled()  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #100 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #98 (line in Coconut source)


def _ident_pair(drawn: _Drawn) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Drawn])]:  #109 (line in Coconut source)
    return None if drawn is None else (drawn, drawn[1])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ident_pair)  #109 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _done(env: _Env, instr: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Optional[QDiagram], T.Any]):  #112 (line in Coconut source)
        """What an instruction draws, if anything, and its result."""  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(instr, _coconut.unhandled_data_type(StrokePath, 1)[0] or StrokePath) or _coconut.isinstance(instr, _coconut.unhandled_data_type(FillPath, 1)[0] or FillPath) or _coconut.isinstance(instr, _coconut.unhandled_data_type(GetTextSize, 1)[0] or GetTextSize) or _coconut.isinstance(instr, _coconut.unhandled_data_type(DrawText, 2)[0] or DrawText) or _coconut.isinstance(instr, _coconut.unhandled_data_type(GetAlignments, 0)[0] or GetAlignments) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithTransform, 2)[0] or WithTransform) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithFontStyle, 2)[0] or WithFontStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithFillStyle, 2)[0] or WithFillStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithLineStyle, 2)[0] or WithLineStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithClipRegion, 2)[0] or WithClipRegion):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(instr)  #112 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, StrokePath, 'StrokePath', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FillPath, 'FillPath', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, DrawText, 'DrawText', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, WithFontStyle, 'WithFontStyle', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, WithFillStyle, 'WithFillStyle', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, WithLineStyle, 'WithLineStyle', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, WithClipRegion, 'WithClipRegion', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut.isinstance(instr, StrokePath):  #115 (line in Coconut source)
            _coconut_case_path_0 = _coconut.fields_of(StrokePath)(instr)[0]  #115 (line in Coconut source)
            return (_with_line_style(env.line_style, stroke(_path(_coconut_case_path_0, False))), ())  #115 (line in Coconut source)
        if _coconut.isinstance(instr, FillPath):  #116 (line in Coconut source)
            _coconut_case_path_1 = _coconut.fields_of(FillPath)(instr)[0]  #116 (line in Coconut source)
            return ((lwO)(0, (fc)(env.fill_style.color, stroke(_path(_coconut_case_path_1, True)))), ())  #117 (line in Coconut source)
        if _coconut.isinstance(instr, GetTextSize):  #118 (line in Coconut source)
            _coconut_case_s_0 = _coconut.fields_of(GetTextSize)(instr)[0]  #118 (line in Coconut source)
            return (None, _text_size(env.font_style, _coconut_case_s_0))  #118 (line in Coconut source)
        if _coconut.isinstance(instr, DrawText):  #119 (line in Coconut source)
            p = _coconut.fields_of(DrawText)(instr)[0]  #119 (line in Coconut source)
            _coconut_case_s_1 = _coconut.fields_of(DrawText)(instr)[1]  #119 (line in Coconut source)
            return ((translate)(r2((p.x, p.y)), (reflectY)(_text(env.font_style, _coconut_case_s_1))), ())  #119 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GetAlignments, _coconut.typing.cast(GetAlignments, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(instr, _coconut_case_instance_0):  #120 (line in Coconut source)
            return (None, bitmapAlignmentFns)  #120 (line in Coconut source)
        if _coconut.isinstance(instr, WithTransform):  #121 (line in Coconut source)
            m = _coconut.fields_of(WithTransform)(instr)[0]  #121 (line in Coconut source)
            _coconut_case_program_0 = _coconut.fields_of(WithTransform)(instr)[1]  #121 (line in Coconut source)
            _coconut_case_picture_0, _coconut_case_x_0 = _run(env, _coconut_case_program_0)  #122 (line in Coconut source)
            return (transform(Transformation(m.xx, m.xy, m.yx, m.yy, m.x0, m.y0), _coconut_case_picture_0), _coconut_case_x_0)  #123 (line in Coconut source)
        if _coconut.isinstance(instr, WithFontStyle):  #124 (line in Coconut source)
            _coconut_case_style_0 = _coconut.fields_of(WithFontStyle)(instr)[0]  #124 (line in Coconut source)
            _coconut_case_program_1 = _coconut.fields_of(WithFontStyle)(instr)[1]  #124 (line in Coconut source)
            return _run(env._replace(font_style=_coconut_case_style_0), _coconut_case_program_1)  #124 (line in Coconut source)
        if _coconut.isinstance(instr, WithFillStyle):  #125 (line in Coconut source)
            _coconut_case_style_1 = _coconut.fields_of(WithFillStyle)(instr)[0]  #125 (line in Coconut source)
            _coconut_case_program_2 = _coconut.fields_of(WithFillStyle)(instr)[1]  #125 (line in Coconut source)
            return _run(env._replace(fill_style=_coconut_case_style_1), _coconut_case_program_2)  #125 (line in Coconut source)
        if _coconut.isinstance(instr, WithLineStyle):  #126 (line in Coconut source)
            _coconut_case_style_2 = _coconut.fields_of(WithLineStyle)(instr)[0]  #126 (line in Coconut source)
            _coconut_case_program_3 = _coconut.fields_of(WithLineStyle)(instr)[1]  #126 (line in Coconut source)
            return _run(env._replace(line_style=_coconut_case_style_2), _coconut_case_program_3)  #126 (line in Coconut source)
        if _coconut.isinstance(instr, WithClipRegion):  #127 (line in Coconut source)
            r = _coconut.fields_of(WithClipRegion)(instr)[0]  #127 (line in Coconut source)
            _coconut_case_program_4 = _coconut.fields_of(WithClipRegion)(instr)[1]  #127 (line in Coconut source)
            _coconut_case_picture_1, _coconut_case_x_1 = _run(env, _coconut_case_program_4)  #128 (line in Coconut source)
            return (clipBy(_path(rectPath(r), True), _coconut_case_picture_1), _coconut_case_x_1)  #129 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('2 env, instr', {"env": '_Env', "instr": 'T.Any', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[QDiagram], T.Any])'})  #113 (line in Coconut source)
    def _done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """What an instruction draws, if anything, and its result."""  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, StrokePath):  #115 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, StrokePath, 'StrokePath', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                env = _coconut_match_set_name_env  #115 (line in Coconut source)
                path = _coconut_match_set_name_path  #115 (line in Coconut source)

                return (_with_line_style(env.line_style, stroke(_path(path, False))), ())  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FillPath):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, FillPath, 'FillPath', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                env = _coconut_match_set_name_env  #116 (line in Coconut source)
                path = _coconut_match_set_name_path  #116 (line in Coconut source)

                return ((lwO)(0, (fc)(env.fill_style.color, stroke(_path(path, True)))), ())  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, GetTextSize):  #118 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                env = _coconut_match_set_name_env  #118 (line in Coconut source)
                s = _coconut_match_set_name_s  #118 (line in Coconut source)

                return (None, _text_size(env.font_style, s))  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DrawText):  #119 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DrawText, 'DrawText', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                env = _coconut_match_set_name_env  #119 (line in Coconut source)
                p = _coconut_match_set_name_p  #119 (line in Coconut source)
                s = _coconut_match_set_name_s  #119 (line in Coconut source)

                return ((translate)(r2((p.x, p.y)), (reflectY)(_text(env.font_style, s))), ())  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, GetAlignments):  #120 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)

                return (None, bitmapAlignmentFns)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, WithTransform):  #121 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_13[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                env = _coconut_match_set_name_env  #121 (line in Coconut source)
                m = _coconut_match_set_name_m  #121 (line in Coconut source)
                program = _coconut_match_set_name_program  #121 (line in Coconut source)

                picture, x = _run(env, program)  #122 (line in Coconut source)
                return (transform(Transformation(m.xx, m.xy, m.yx, m.yy, m.x0, m.y0), picture), x)  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, WithFontStyle):  #124 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, WithFontStyle, 'WithFontStyle', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_15[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_15[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                env = _coconut_match_set_name_env  #124 (line in Coconut source)
                style = _coconut_match_set_name_style  #124 (line in Coconut source)
                program = _coconut_match_set_name_program  #124 (line in Coconut source)

                return _coconut_tail_call_of(_run)(env._replace(font_style=style), program)  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, WithFillStyle):  #125 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, WithFillStyle, 'WithFillStyle', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_17[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_17[1]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                env = _coconut_match_set_name_env  #125 (line in Coconut source)
                style = _coconut_match_set_name_style  #125 (line in Coconut source)
                program = _coconut_match_set_name_program  #125 (line in Coconut source)

                return _coconut_tail_call_of(_run)(env._replace(fill_style=style), program)  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, WithLineStyle):  #126 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, WithLineStyle, 'WithLineStyle', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_19[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_19[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                env = _coconut_match_set_name_env  #126 (line in Coconut source)
                style = _coconut_match_set_name_style  #126 (line in Coconut source)
                program = _coconut_match_set_name_program  #126 (line in Coconut source)

                return _coconut_tail_call_of(_run)(env._replace(line_style=style), program)  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, WithClipRegion):  #127 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, WithClipRegion, 'WithClipRegion', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_21[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_21[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                env = _coconut_match_set_name_env  #127 (line in Coconut source)
                r = _coconut_match_set_name_r  #127 (line in Coconut source)
                program = _coconut_match_set_name_program  #127 (line in Coconut source)

                picture, x = _run(env, program)  #128 (line in Coconut source)
                return (clipBy(_path(rectPath(r), True), picture), x)  #129 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _done:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #132 (line in Coconut source)
def _with_line_style(style: LineStyle, d: QDiagram) -> QDiagram:  #132 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_partial(dashingO, style.dashes, 0) if style.dashes else ident)))(  #133 (line in Coconut source)
        (lineJoin)(style.join,  #137 (line in Coconut source)
        (lineCap)(style.cap,  #136 (line in Coconut source)
        (lc)(style.color,  #135 (line in Coconut source)
        (lwO)(style.width, d)))))  #134 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_line_style)  #132 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[Point, Point])')  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[Point, Point])', _coconut.globals())  #145 (line in Coconut source)



if TYPE_CHECKING:  #148 (line in Coconut source)
    def _moved(place: _Place, step: PathStep) -> _Place:  #148 (line in Coconut source)
        """Where a path started and where it is, after a step."""  #148 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #148 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.unhandled_data_type(MoveTo, 1)[0] or MoveTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo) and (_coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close)) or _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) and (_coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close)) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) and _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #148 (line in Coconut source)
                pass  #148 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo):  #148 (line in Coconut source)
                _coconut.match_unhandled(step)  #148 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #148 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc):  #148 (line in Coconut source)
                _coconut.match_unhandled(step)  #148 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #148 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg):  #148 (line in Coconut source)
                _coconut.match_unhandled(step)  #148 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #148 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #148 (line in Coconut source)
                _coconut.match_unhandled(step)  #148 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #148 (line in Coconut source)
            else:  #148 (line in Coconut source)
                _coconut.match_must_be_total(step)  #148 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Close, 'Close', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut.isinstance(step, MoveTo):  #151 (line in Coconut source)
            _coconut_case_p_0 = _coconut.fields_of(MoveTo)(step)[0]  #151 (line in Coconut source)
            return (_coconut_case_p_0, _coconut_case_p_0)  #151 (line in Coconut source)
        _coconut_case_item_0 = place  #152 (line in Coconut source)
        if _coconut.isinstance(step, LineTo) and _coconut.bool():  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #152 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #152 (line in Coconut source)
            _coconut_case_start_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            _coconut_case_p_1 = _coconut.fields_of(LineTo)(step)[0]  #152 (line in Coconut source)
            return (_coconut_case_start_0, _coconut_case_p_1)  #152 (line in Coconut source)
        _coconut_case_item_1 = place  #153 (line in Coconut source)
        _coconut_case_item_2 = step  #153 (line in Coconut source)
        if _coconut.bool():  #153 (line in Coconut source)
            c = r = end = _coconut_sentinel  #153 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #153 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #153 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_2, Arc) or _coconut.isinstance(_coconut_case_item_2, ArcNeg))  #153 (line in Coconut source)
            _coconut_case_start_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            return (_coconut_case_start_1, Point(c.x + r * math.cos(end), c.y + r * math.sin(end)))  #154 (line in Coconut source)
        _coconut_case_item_3 = place  #155 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Close, _coconut.typing.cast(Close, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(step, _coconut_case_instance_1) and _coconut.bool():  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #155 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #155 (line in Coconut source)
            _coconut_case_start_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            return (_coconut_case_start_2, _coconut_case_start_2)  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_match_params('2 place, step', {"place": '_Place', "step": 'PathStep', "return": '_Place'})  #148 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """Where a path started and where it is, after a step."""  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #151 (line in Coconut source)
            if _coconut_match_args_len == 2:  #151 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MoveTo):  #151 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_23[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                p = _coconut_match_set_name_p  #151 (line in Coconut source)

                return (p, p)  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2:  #152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #152 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut.isinstance(_coconut_match_temp_25, LineTo)):  #152 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_24[0]  #152 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_26[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                start = _coconut_match_set_name_start  #152 (line in Coconut source)
                p = _coconut_match_set_name_p  #152 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #152 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                return (start, p)  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            if not TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #153 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #153 (line in Coconut source)
                if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #153 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #153 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #153 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_27[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_1 = True  #153 (line in Coconut source)
                if _coconut_match_check_1:  #153 (line in Coconut source)
                    _coconut_match_check_1 = False  #153 (line in Coconut source)
                    if not _coconut_match_check_1:  #153 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, Arc):  #153 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_29[0]  #153 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_29[1]  #153 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_29[3]  #153 (line in Coconut source)
                                _coconut_match_check_1 = True  #153 (line in Coconut source)
                        if _coconut_match_check_1:  #153 (line in Coconut source)
                            c = _coconut_match_set_name_c  #153 (line in Coconut source)
                            r = _coconut_match_set_name_r  #153 (line in Coconut source)
                            end = _coconut_match_set_name_end  #153 (line in Coconut source)

                    if not _coconut_match_check_1:  #153 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_28  #153 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, ArcNeg):  #153 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_31[0]  #153 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_31[1]  #153 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_31[3]  #153 (line in Coconut source)
                                _coconut_match_check_1 = True  #153 (line in Coconut source)
                        if _coconut_match_check_1:  #153 (line in Coconut source)
                            c = _coconut_match_set_name_c  #153 (line in Coconut source)
                            r = _coconut_match_set_name_r  #153 (line in Coconut source)
                            end = _coconut_match_set_name_end  #153 (line in Coconut source)


                if _coconut_match_check_1:  #153 (line in Coconut source)
                    start = _coconut_match_set_name_start  #153 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #153 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)

                    return (start, Point(c.x + r * math.cos(end), c.y + r * math.sin(end)))  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #155 (line in Coconut source)
                if _coconut_match_args_len == 2:  #155 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #155 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2) and (_coconut.isinstance(_coconut_match_temp_33, Close)):  #155 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_32[0]  #155 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Close, 'Close', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_1 = True  #155 (line in Coconut source)
                if _coconut_match_check_1:  #155 (line in Coconut source)
                    start = _coconut_match_set_name_start  #155 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #155 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)

                    return (start, start)  #155 (line in Coconut source)



        if _coconut_match_check_1 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _moved:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _segments(step: PathStep, p: Point) -> _coconut.typing.Iterable[Segment]:  #158 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut.isinstance(step, LineTo):  #160 (line in Coconut source)
            q = _coconut.fields_of(LineTo)(step)[0]  #160 (line in Coconut source)
            return [straight(r2((q.x - p.x, q.y - p.y))),]  #160 (line in Coconut source)
        if _coconut.isinstance(step, Arc):  #161 (line in Coconut source)
            _coconut_case_r_0 = _coconut.fields_of(Arc)(step)[1]  #161 (line in Coconut source)
            _coconut_case_start_3 = _coconut.fields_of(Arc)(step)[2]  #161 (line in Coconut source)
            _coconut_case_end_0 = _coconut.fields_of(Arc)(step)[3]  #161 (line in Coconut source)
            return _arc(_coconut_case_r_0, _coconut_case_start_3, _coconut_case_end_0 - _coconut_case_start_3 if _coconut_case_end_0 >= _coconut_case_start_3 else (_coconut_case_end_0 - _coconut_case_start_3) % (2 * math.pi))  #161 (line in Coconut source)
        if _coconut.isinstance(step, ArcNeg):  #162 (line in Coconut source)
            _coconut_case_r_1 = _coconut.fields_of(ArcNeg)(step)[1]  #162 (line in Coconut source)
            _coconut_case_start_4 = _coconut.fields_of(ArcNeg)(step)[2]  #162 (line in Coconut source)
            _coconut_case_end_1 = _coconut.fields_of(ArcNeg)(step)[3]  #162 (line in Coconut source)
            return _arc(_coconut_case_r_1, _coconut_case_start_4, _coconut_case_end_1 - _coconut_case_start_4 if _coconut_case_end_1 <= _coconut_case_start_4 else -((_coconut_case_start_4 - _coconut_case_end_1) % (2 * math.pi)))  #163 (line in Coconut source)
        return []  #164 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('1 step, p', {"step": 'PathStep', "p": 'Point', "return": '_coconut.typing.Iterable[Segment]'})  #159 (line in Coconut source)
    def _segments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, LineTo):  #160 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_36  #160 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_37[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                q = _coconut_match_set_name_q  #160 (line in Coconut source)
                p = _coconut_match_set_name_p  #160 (line in Coconut source)

                return [straight(r2((q.x - p.x, q.y - p.y))),]  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Arc):  #161 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_39[1]  #161 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_39[2]  #161 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_39[3]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                r = _coconut_match_set_name_r  #161 (line in Coconut source)
                start = _coconut_match_set_name_start  #161 (line in Coconut source)
                end = _coconut_match_set_name_end  #161 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(r, start, end - start if end >= start else (end - start) % (2 * math.pi))  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2:  #162 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, ArcNeg):  #162 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_41[1]  #162 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_41[2]  #162 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_41[3]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                r = _coconut_match_set_name_r  #162 (line in Coconut source)
                start = _coconut_match_set_name_start  #162 (line in Coconut source)
                end = _coconut_match_set_name_end  #162 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(r, start, end - start if end <= start else -((start - end) % (2 * math.pi)))  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2:  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)

                return []  #164 (line in Coconut source)



        if _coconut_match_check_2 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segments:', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




def _arc(radius: float, start: float, sweep: float) -> _coconut.typing.Iterable[Segment]:  #167 (line in Coconut source)
    return scale(radius, arcT(direction(r2((math.cos(start), math.sin(start)))), Angle(sweep))).segments if radius > 0 else []  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #167 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    def _with_a_start(steps: _coconut.typing.Sequence[PathStep]) -> _coconut.typing.Sequence[PathStep]:  #171 (line in Coconut source)
        """With where the first step starts, if it's an arc."""  #171 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut.isinstance(steps, _coconut.abc.Sequence) and not _coconut.isinstance(steps, (_coconut.str, _coconut.bytes)) and _coconut.len(steps) >= 1 and _coconut.bool():  #174 (line in Coconut source)
            c = r = start = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_case_item_4 = steps[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_4, Arc) or _coconut.isinstance(_coconut_case_item_4, ArcNeg))  #174 (line in Coconut source)
            _coconut_case_steps_0 = steps  #174 (line in Coconut source)
            return [MoveTo(Point(c.x + r * math.cos(start), c.y + r * math.sin(start))), *_coconut_case_steps_0]  #175 (line in Coconut source)
        return steps  #176 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_match_params('0 steps', {"steps": '_coconut.typing.Sequence[PathStep]', "return": '_coconut.typing.Sequence[PathStep]'})  #171 (line in Coconut source)
    def _with_a_start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """With where the first step starts, if it's an arc."""  #171 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_3:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("steps" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("steps")  #174 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) >= 1):  #174 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_temp_42  #174 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42[0]  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_3 = True  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                _coconut_match_check_3 = False  #174 (line in Coconut source)
                if not _coconut_match_check_3:  #174 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Arc):  #174 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #174 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_44[0]  #174 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[1]  #174 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_44[2]  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
                    if _coconut_match_check_3:  #174 (line in Coconut source)
                        c = _coconut_match_set_name_c  #174 (line in Coconut source)
                        r = _coconut_match_set_name_r  #174 (line in Coconut source)
                        start = _coconut_match_set_name_start  #174 (line in Coconut source)

                if not _coconut_match_check_3:  #174 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43  #174 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, ArcNeg):  #174 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #174 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_46[0]  #174 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_46[1]  #174 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_46[2]  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
                    if _coconut_match_check_3:  #174 (line in Coconut source)
                        c = _coconut_match_set_name_c  #174 (line in Coconut source)
                        r = _coconut_match_set_name_r  #174 (line in Coconut source)
                        start = _coconut_match_set_name_start  #174 (line in Coconut source)


            if _coconut_match_check_3:  #174 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #174 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #174 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_a_start:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                return [MoveTo(Point(c.x + r * math.cos(start), c.y + r * math.sin(start))), *steps]  #175 (line in Coconut source)

        if not _coconut_match_check_3:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("steps" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("steps")  #176 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_temp_47  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_3 = True  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #176 (line in Coconut source)

                return steps  #176 (line in Coconut source)



        if _coconut_match_check_3 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_a_start:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




@_coconut_tco  #179 (line in Coconut source)
def _path(path: Path, closed: bool) -> DPath:  #179 (line in Coconut source)
    """A path of diagrams, whose lines can all be closed so that they can be filled."""  #180 (line in Coconut source)
    steps = _with_a_start(makeLinesExplicit(path).steps)  #181 (line in Coconut source)
    places = list(scan(_moved, steps, (Point(0, 0), Point(0, 0))))  #182 (line in Coconut source)
# (each trail goes on until something moves, or it's closed)
    starts = [  #184 (line in Coconut source)
        i for i, step in enumerate(steps) if i == 0 or (isinstance)(step, MoveTo) or (isinstance)(steps[i - 1], Close)]  #185 (line in Coconut source)

    @_coconut_tco  #188 (line in Coconut source)
    def trail(i: int, j: int) -> Located[Trail]:  #188 (line in Coconut source)
        begin = places[i + 1][1] if (isinstance)(steps[i], MoveTo) else places[i][1]  #189 (line in Coconut source)
        line = trailFromSegments(  #190 (line in Coconut source)
            (segment for step, (_, p) in zip(steps[i:j], places[i:j]) for segment in _segments(step, p)))  #191 (line in Coconut source)
        return _coconut_tail_call_of((at))((closeTrail(line) if closed or (isinstance)(steps[j - 1], Close) else line), p2((begin.x, begin.y)))  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(trail, None, lambda: {"int": lambda: int, "Located": lambda: Located, "Trail": lambda: Trail})  #188 (line in Coconut source)


    return _coconut_tail_call_of(DPath)(tuple(starmap(trail, zip(starts, [*starts[1:], len(steps)]))))  #195 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #179 (line in Coconut source)


class _FontInfo(_coconut.typing.NamedTuple("_FontInfo", [("family", 'str'), ("font", 'T.Any')])):  #201 (line in Coconut source)
    """What an SVG file calls a font, and the font, if there is one."""  #202 (line in Coconut source)


    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('family', 'font')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        family: str  #201 (line in Coconut source)
        font: T.Any  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (family, font,) = _coconut.data_field_getters(2)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('family', 'font'))  #201 (line in Coconut source)

@memoize(None)  #205 (line in Coconut source)
def _font_info(name: str, slant: FontSlant, weight: FontWeight) -> _FontInfo:  #206 (line in Coconut source)
    try:  #207 (line in Coconut source)
        found = fontNamed(name, slant, weight)  #208 (line in Coconut source)
    except FontError:  #209 (line in Coconut source)
        return _FontInfo(name, None)  #210 (line in Coconut source)
    _coconut_case_match_to_1 = descriptorOf(found)  #211 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #212 (line in Coconut source)
    if TYPE_CHECKING:  #212 (line in Coconut source)
        _coconut_match_set_name_descriptor = _coconut_sentinel  #212 (line in Coconut source)
        descriptor = _coconut_sentinel  #212 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #212 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #212 (line in Coconut source)
            _coconut_match_set_name_descriptor = _coconut_match_temp_48[0]  #212 (line in Coconut source)
            _coconut_case_match_check_1 = True  #212 (line in Coconut source)
    if _coconut_case_match_check_1:  #212 (line in Coconut source)
        descriptor = _coconut_match_set_name_descriptor  #212 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #212 (line in Coconut source)
        return _FontInfo(descriptor.descriptorFamilyName, found)  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #214 (line in Coconut source)
        return _FontInfo(name, found)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_font_info)  #205 (line in Coconut source)


@memoize(4096)  #218 (line in Coconut source)
@_coconut_tco  #219 (line in Coconut source)
def _text_size(style: FontStyle, s: str) -> TextSize:  #219 (line in Coconut source)
    found, size = _font_info(style.name, style.slant, style.weight).font, style.size  #220 (line in Coconut source)
    if found is None:  #221 (line in Coconut source)
# (what's usual)
        return _coconut_tail_call_of(TextSize)(0.55 * size * len(s), 0.93 * size, 0.24 * size, 0.72 * size, 1.17 * size)  #223 (line in Coconut source)
    above, below = fontHeightAtDpi(found, 72, PointSize(size))  #224 (line in Coconut source)
    capital = textBoundingBox(found, size, "H").corners  #225 (line in Coconut source)
    return _coconut_tail_call_of(TextSize)(  #226 (line in Coconut source)
        textWidth(found, size, s) if s else 0, above, below, capital[1].unP.y if capital else above, above + below)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_size)  #218 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _text(style: FontStyle, s: str) -> QDiagram:  #231 (line in Coconut source)
    family = _font_info(style.name, style.slant, style.weight).family  #232 (line in Coconut source)
    generic = style.name if style.name in ("serif", "monospace") else "sans-serif"  #233 (line in Coconut source)
    return _coconut_tail_call_of((fc))(style.color,  #234 (line in Coconut source)
        (fontWeight)(style.weight,  #238 (line in Coconut source)
        (fontSlant)(style.slant,  #237 (line in Coconut source)
        (fontSizeL)(style.size,  #236 (line in Coconut source)
        (font)(family if family == generic else f"{family}, {generic}",  #235 (line in Coconut source)
        baselineText(s))))))  #234 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #231 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    _Size = _coconut.TypeAliasType("_Size", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    _Size = _coconut_type_alias('_Size', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #246 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #249 (line in Coconut source)

def runBackend(size: _Size, program: BackendProgram[_coconut_typevar_A_0]) -> (_coconut.typing.Tuple[QDiagram, _coconut_typevar_A_0]):  #249 (line in Coconut source)
    """
    runBackend :: DEnv n -> BackendProgram a -> (QDiagram b V2 n Any, a)
    -- a picture that takes up a size, and the program's result
    """  #253 (line in Coconut source)
    picture, x = _run(_Env(), program)  #254 (line in Coconut source)
    w, h = size  #255 (line in Coconut source)
    return (withEnvelope(fromCorners(p2((0, -h)), p2((w, 0))), reflectY(picture)), x)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBackend)  #249 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def runBackendR(size: _Size, r: Renderable[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[QDiagram, PickFn[_coconut_typevar_A_1]]):  #259 (line in Coconut source)
    """
    runBackendR :: DEnv n -> Renderable a -> (QDiagram b V2 n Any, PickFn a)
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(runBackend)(size, r.render(size))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBackendR)  #259 (line in Coconut source)


class FileOptions(_coconut.typing.NamedTuple("FileOptions", [("size", '_Size')])):  #266 (line in Coconut source)
    """
    data FileOptions = FileOptions {_fo_size :: (Double, Double), …}
    -- (the format is by the file's name instead, and the fonts are the system's)
    """  #270 (line in Coconut source)


#: fo_size :: Lens' FileOptions (Double, Double)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('size',)  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        size: _Size  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    def __new__(cls, size: _Size=(800, 600)):  #266 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size,))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #266 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0]}  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #266 (line in Coconut source)

fo_size: Lens = field("size")  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def cBackendToFile(options: FileOptions, program: BackendProgram[_coconut_typevar_A_2], path: str) -> IO[_coconut_typevar_A_2]:  #277 (line in Coconut source)
    """
    cBackendToFile :: FileOptions -> BackendProgram a -> FilePath -> IO a
    """  #280 (line in Coconut source)
    picture, x = runBackend(options.size, program)  #281 (line in Coconut source)
    write = renderSVG if takeExtension(path).lower() == ".svg" else renderRasterific  #282 (line in Coconut source)
    return _coconut_tail_call_of(write(path, dims2D(*options.size), picture).__fmap__)(const(x))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cBackendToFile)  #277 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def renderableToFile(options: FileOptions, path: str, r: Renderable[_coconut_typevar_A_3]) -> IO[PickFn[_coconut_typevar_A_3]]:  #286 (line in Coconut source)
    """
    renderableToFile :: FileOptions -> FilePath -> Renderable a -> IO (PickFn a)
    -- gives what's at each point of the picture
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(cBackendToFile)(options, r.render(options.size), path)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderableToFile)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def toFile(options: FileOptions, path: str, chart: T.Any, start: T.Any=Layout()) -> IO[Unit]:  #294 (line in Coconut source)
    """
    toFile :: (Default r, ToRenderable r) => FileOptions -> FilePath -> EC r () -> IO ()
    -- of a block, or of anything that toRenderable takes. The block starts with
    --  an empty Layout unless it's given something else, such as a PieLayout
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__(()).__bind__(lambda _: renderableToFile(  #300 (line in Coconut source)
        options,  #301 (line in Coconut source)
        path,  #302 (line in Coconut source)
        toRenderable(chart if (defines)(chart, "__toRenderable__") else execEC(chart, start))  #303 (line in Coconut source)
        )).__fmap__)(const(()))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFile)  #294 (line in Coconut source)


__all__ = [  #307 (line in Coconut source)
    "runBackend",  #308 (line in Coconut source)
    "runBackendR",  #309 (line in Coconut source)
    "FileOptions",  #310 (line in Coconut source)
    "fo_size",  #311 (line in Coconut source)
    "cBackendToFile",  #312 (line in Coconut source)
    "renderableToFile",  #313 (line in Coconut source)
    "toFile"]  #314 (line in Coconut source)
