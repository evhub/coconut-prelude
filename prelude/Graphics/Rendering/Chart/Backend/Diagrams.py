#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfe2009ca

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import math  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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
from prelude.Diagrams.Backend.SVG import renderSVG  #32 (line in Coconut source)
from prelude.Diagrams.BoundingBox import fromCorners  #33 (line in Coconut source)
from prelude.Diagrams.Combinators import withEnvelope  #34 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #35 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #35 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #36 (line in Coconut source)
from prelude.Diagrams.Direction import direction  #37 (line in Coconut source)
from prelude.Diagrams.Located import Located  #38 (line in Coconut source)
from prelude.Diagrams.Located import at  #38 (line in Coconut source)
from prelude.Diagrams.Path import Path as DPath  #39 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #40 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #40 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #41 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #41 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fc  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lc  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import clipBy  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import dims2D  #45 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import baselineText  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import font  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSizeL  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSlant  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontWeight  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #53 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import scale  #53 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import translate  #53 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #54 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import r2  #54 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import DrawText  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import FillPath  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetAlignments  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import GetTextSize  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import StrokePath  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithClipRegion  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithFillStyle  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithFontStyle  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithLineStyle  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import WithTransform  #55 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontSlant  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontWeight  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import bitmapAlignmentFns  #68 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Arc  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import ArcNeg  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Close  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PathStep  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import makeLinesExplicit  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #77 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Layout import Layout  #89 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #90 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #90 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import toRenderable  #90 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.State import execEC  #91 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontError  #92 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #92 (line in Coconut source)
from prelude.Graphics.Text.TrueType import descriptorOf  #92 (line in Coconut source)
from prelude.Graphics.Text.TrueType import fontHeightAtDpi  #92 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #98 (line in Coconut source)


# Interpreting:


class _Env(_coconut.NamedTuple("_Env", [("font_style", 'FontStyle'), ("fill_style", 'FillStyle'), ("line_style", 'LineStyle')])):  #104 (line in Coconut source)
    """What things are drawn with."""  #109 (line in Coconut source)


    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('font_style', 'fill_style', 'line_style')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        font_style: FontStyle  #104 (line in Coconut source)
        fill_style: FillStyle  #104 (line in Coconut source)
        line_style: LineStyle  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (font_style, fill_style, line_style,) = _coconut.data_field_getters(3)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    def __new__(cls,  #104 (line in Coconut source)
        font_style: FontStyle=FontStyle(),  #105 (line in Coconut source)
        fill_style: FillStyle=FillStyle(),  #106 (line in Coconut source)
        line_style: LineStyle=LineStyle()):  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (font_style, fill_style, line_style))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #104 (line in Coconut source)
        _field_defaults = {"font_style": __new__.__defaults__[0], "fill_style": __new__.__defaults__[1], "line_style": __new__.__defaults__[2]}  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('font_style', 'fill_style', 'line_style'))  #104 (line in Coconut source)

if TYPE_CHECKING:  #112 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '_coconut.typing.Optional[(_coconut.typing.Tuple[QDiagram, _Drawn])]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '_coconut.typing.Optional[(_coconut.typing.Tuple[QDiagram, _Drawn])]', _coconut.globals())  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def _run(env: _Env, program: T.Any, drawn: _Drawn=None) -> (_coconut.typing.Tuple[QDiagram, T.Any]):  #115 (line in Coconut source)
    """A program's picture, whose y axis goes down as a chart's does, and its result."""  #116 (line in Coconut source)
    _coconut_case_match_to_0 = view(program)  #117 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #118 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #118 (line in Coconut source)
        x = _coconut.unmatched  #118 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #118 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Return, 'Return', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #118 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #118 (line in Coconut source)
            _coconut_case_match_check_0 = True  #118 (line in Coconut source)
    if _coconut_case_match_check_0:  #118 (line in Coconut source)
        x = _coconut_match_set_name_x  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
        # (what's drawn later is on top)
        return (  #120 (line in Coconut source)
            mconcat(  #121 (line in Coconut source)
                [QDiagram.__mempty__(), *(d for d, _ in unfold(_ident_pair, drawn))]),  #122 (line in Coconut source)
            x)  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut.unmatched  #126 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #126 (line in Coconut source)
            instr = _coconut.unmatched  #126 (line in Coconut source)
            cont = _coconut.unmatched  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then)):  #126 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_1[1]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            instr = _coconut_match_set_name_instr  #126 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            picture, y = _done(env, instr)  #127 (line in Coconut source)
            return _coconut_tail_call_of(_run)(env, cont(y), drawn if picture is None else (picture, drawn))  #128 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Then, 2)[0] or Then):  #117 (line in Coconut source)
                _coconut.match_already_handled()  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #117 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #115 (line in Coconut source)


def _ident_pair(drawn: _Drawn) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Drawn])]:  #131 (line in Coconut source)
    return (None if drawn is None else (drawn, drawn[1]))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ident_pair)  #131 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _done(env: _Env, instr: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Optional[QDiagram], T.Any]):  #136 (line in Coconut source)
        """What an instruction draws, if anything, and its result."""  #136 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #136 (line in Coconut source)
            if _coconut.isinstance(instr, _coconut.unhandled_data_type(StrokePath, 1)[0] or StrokePath) or _coconut.isinstance(instr, _coconut.unhandled_data_type(FillPath, 1)[0] or FillPath) or _coconut.isinstance(instr, _coconut.unhandled_data_type(GetTextSize, 1)[0] or GetTextSize) or _coconut.isinstance(instr, _coconut.unhandled_data_type(DrawText, 2)[0] or DrawText) or _coconut.isinstance(instr, _coconut.unhandled_data_type(GetAlignments, 0)[0] or GetAlignments) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithTransform, 2)[0] or WithTransform) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithFontStyle, 2)[0] or WithFontStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithFillStyle, 2)[0] or WithFillStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithLineStyle, 2)[0] or WithLineStyle) or _coconut.isinstance(instr, _coconut.unhandled_data_type(WithClipRegion, 2)[0] or WithClipRegion):  #136 (line in Coconut source)
                pass  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(instr)  #136 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, StrokePath, 'StrokePath', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FillPath, 'FillPath', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, DrawText, 'DrawText', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, WithFontStyle, 'WithFontStyle', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, WithFillStyle, 'WithFillStyle', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, WithLineStyle, 'WithLineStyle', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, WithClipRegion, 'WithClipRegion', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut.isinstance(instr, StrokePath):  #139 (line in Coconut source)
            _coconut_case_path_0 = _coconut.data_fields_tuple(_coconut.fields_of(StrokePath)(instr))[0]  #139 (line in Coconut source)
            return (_with_line_style(env.line_style, stroke(_path(_coconut_case_path_0, False))), ())  #140 (line in Coconut source)
        if _coconut.isinstance(instr, FillPath):  #142 (line in Coconut source)
            _coconut_case_path_1 = _coconut.data_fields_tuple(_coconut.fields_of(FillPath)(instr))[0]  #142 (line in Coconut source)
            return ((lwO)(0, (fc)(env.fill_style.color, stroke(_path(_coconut_case_path_1, True)))), ())  #143 (line in Coconut source)
        if _coconut.isinstance(instr, GetTextSize):  #144 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(GetTextSize)(instr))[0]  #144 (line in Coconut source)
            return (None, _text_size(env.font_style, _coconut_case_s_0))  #144 (line in Coconut source)
        if _coconut.isinstance(instr, DrawText):  #145 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(DrawText)(instr))[0]  #145 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(DrawText)(instr))[1]  #145 (line in Coconut source)
            return ((translate)(r2((p.x, p.y)), (reflectY)(_text(env.font_style, _coconut_case_s_1))), ())  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GetAlignments, _coconut.typing.cast(GetAlignments, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.is_instance(instr, _coconut_case_instance_0):  #148 (line in Coconut source)
            return (None, bitmapAlignmentFns)  #148 (line in Coconut source)
        if _coconut.isinstance(instr, WithTransform):  #149 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(WithTransform)(instr))[0]  #149 (line in Coconut source)
            _coconut_case_program_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithTransform)(instr))[1]  #149 (line in Coconut source)
            _coconut_case_picture_0, _coconut_case_x_0 = _run(env, _coconut_case_program_0)  #150 (line in Coconut source)
            return (  #151 (line in Coconut source)
                transform(Transformation(m.xx, m.xy, m.yx, m.yy, m.x0, m.y0), _coconut_case_picture_0), _coconut_case_x_0)  #152 (line in Coconut source)
        if _coconut.isinstance(instr, WithFontStyle):  #154 (line in Coconut source)
            _coconut_case_style_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithFontStyle)(instr))[0]  #154 (line in Coconut source)
            _coconut_case_program_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithFontStyle)(instr))[1]  #154 (line in Coconut source)
            return _run(  #154 (line in Coconut source)
                env._replace(font_style=_coconut_case_style_0), _coconut_case_program_1)  #155 (line in Coconut source)
        if _coconut.isinstance(instr, WithFillStyle):  #157 (line in Coconut source)
            _coconut_case_style_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithFillStyle)(instr))[0]  #157 (line in Coconut source)
            _coconut_case_program_2 = _coconut.data_fields_tuple(_coconut.fields_of(WithFillStyle)(instr))[1]  #157 (line in Coconut source)
            return _run(  #157 (line in Coconut source)
                env._replace(fill_style=_coconut_case_style_1), _coconut_case_program_2)  #158 (line in Coconut source)
        if _coconut.isinstance(instr, WithLineStyle):  #160 (line in Coconut source)
            _coconut_case_style_2 = _coconut.data_fields_tuple(_coconut.fields_of(WithLineStyle)(instr))[0]  #160 (line in Coconut source)
            _coconut_case_program_3 = _coconut.data_fields_tuple(_coconut.fields_of(WithLineStyle)(instr))[1]  #160 (line in Coconut source)
            return _run(  #160 (line in Coconut source)
                env._replace(line_style=_coconut_case_style_2), _coconut_case_program_3)  #161 (line in Coconut source)
        if _coconut.isinstance(instr, WithClipRegion):  #163 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(WithClipRegion)(instr))[0]  #163 (line in Coconut source)
            _coconut_case_program_4 = _coconut.data_fields_tuple(_coconut.fields_of(WithClipRegion)(instr))[1]  #163 (line in Coconut source)
            _coconut_case_picture_1, _coconut_case_x_1 = _run(env, _coconut_case_program_4)  #164 (line in Coconut source)
            return (clipBy(_path(rectPath(r), True), _coconut_case_picture_1), _coconut_case_x_1)  #165 (line in Coconut source)


        raise _coconut.NotImplementedError  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('2 env, instr', {"env": '_Env', "instr": 'T.Any', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[QDiagram], T.Any])'})  #136 (line in Coconut source)
    def _done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """What an instruction draws, if anything, and its result."""  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, StrokePath if TYPE_CHECKING or _coconut_type(StrokePath) is _coconut_type else _coconut_checkable(StrokePath)):  #139 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, StrokePath, 'StrokePath', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_3[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #139 (line in Coconut source)
                        _coconut_match_check_0 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, StrokePath, 'StrokePath', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                env = _coconut_match_set_name_env  #139 (line in Coconut source)
                path = _coconut_match_set_name_path  #139 (line in Coconut source)

                return (_with_line_style(env.line_style, stroke(_path(path, False))), ())  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FillPath if TYPE_CHECKING or _coconut_type(FillPath) is _coconut_type else _coconut_checkable(FillPath)):  #142 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, FillPath, 'FillPath', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, FillPath, 'FillPath', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                env = _coconut_match_set_name_env  #142 (line in Coconut source)
                path = _coconut_match_set_name_path  #142 (line in Coconut source)

                return ((lwO)(0, (fc)(env.fill_style.color, stroke(_path(path, True)))), ())  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, GetTextSize if TYPE_CHECKING or _coconut_type(GetTextSize) is _coconut_type else _coconut_checkable(GetTextSize)):  #144 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, GetTextSize, 'GetTextSize', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #144 (line in Coconut source)
                        _coconut_match_check_0 = None  #144 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, GetTextSize, 'GetTextSize', 1, ())  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                env = _coconut_match_set_name_env  #144 (line in Coconut source)
                s = _coconut_match_set_name_s  #144 (line in Coconut source)

                return (None, _text_size(env.font_style, s))  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DrawText if TYPE_CHECKING or _coconut_type(DrawText) is _coconut_type else _coconut_checkable(DrawText)):  #145 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DrawText, 'DrawText', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_9[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #145 (line in Coconut source)
                        _coconut_match_check_0 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, DrawText, 'DrawText', 2, ())  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                env = _coconut_match_set_name_env  #145 (line in Coconut source)
                p = _coconut_match_set_name_p  #145 (line in Coconut source)
                s = _coconut_match_set_name_s  #145 (line in Coconut source)

                return ((translate)(r2((p.x, p.y)), (reflectY)(_text(env.font_style, s))), ())  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, GetAlignments if TYPE_CHECKING or _coconut_type(GetAlignments) is _coconut_type else _coconut_checkable(GetAlignments)):  #148 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, GetAlignments, 'GetAlignments', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #148 (line in Coconut source)
                        _coconut_match_check_0 = None  #148 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, GetAlignments, 'GetAlignments', 0, ())  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)

                return (None, bitmapAlignmentFns)  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, WithTransform if TYPE_CHECKING or _coconut_type(WithTransform) is _coconut_type else _coconut_checkable(WithTransform)):  #149 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_13[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #149 (line in Coconut source)
                        _coconut_match_check_0 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, WithTransform, 'WithTransform', 2, ())  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                env = _coconut_match_set_name_env  #149 (line in Coconut source)
                m = _coconut_match_set_name_m  #149 (line in Coconut source)
                program = _coconut_match_set_name_program  #149 (line in Coconut source)

                picture, x = _run(env, program)  #150 (line in Coconut source)
                return (transform(Transformation(m.xx, m.xy, m.yx, m.yy, m.x0, m.y0), picture), x)  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, WithFontStyle if TYPE_CHECKING or _coconut_type(WithFontStyle) is _coconut_type else _coconut_checkable(WithFontStyle)):  #154 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, WithFontStyle, 'WithFontStyle', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_15[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_15[1]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, WithFontStyle, 'WithFontStyle', 2, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                env = _coconut_match_set_name_env  #154 (line in Coconut source)
                style = _coconut_match_set_name_style  #154 (line in Coconut source)
                program = _coconut_match_set_name_program  #154 (line in Coconut source)

                return _coconut_tail_call_of(_run)(  #154 (line in Coconut source)
                    env._replace(font_style=style), program)  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, WithFillStyle if TYPE_CHECKING or _coconut_type(WithFillStyle) is _coconut_type else _coconut_checkable(WithFillStyle)):  #157 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, WithFillStyle, 'WithFillStyle', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_17[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_17[1]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #157 (line in Coconut source)
                        _coconut_match_check_0 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, WithFillStyle, 'WithFillStyle', 2, ())  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                env = _coconut_match_set_name_env  #157 (line in Coconut source)
                style = _coconut_match_set_name_style  #157 (line in Coconut source)
                program = _coconut_match_set_name_program  #157 (line in Coconut source)

                return _coconut_tail_call_of(_run)(  #157 (line in Coconut source)
                    env._replace(fill_style=style), program)  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, WithLineStyle if TYPE_CHECKING or _coconut_type(WithLineStyle) is _coconut_type else _coconut_checkable(WithLineStyle)):  #160 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, WithLineStyle, 'WithLineStyle', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_19[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_19[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #160 (line in Coconut source)
                        _coconut_match_check_0 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, WithLineStyle, 'WithLineStyle', 2, ())  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                env = _coconut_match_set_name_env  #160 (line in Coconut source)
                style = _coconut_match_set_name_style  #160 (line in Coconut source)
                program = _coconut_match_set_name_program  #160 (line in Coconut source)

                return _coconut_tail_call_of(_run)(  #160 (line in Coconut source)
                    env._replace(line_style=style), program)  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, WithClipRegion if TYPE_CHECKING or _coconut_type(WithClipRegion) is _coconut_type else _coconut_checkable(WithClipRegion)):  #163 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, WithClipRegion, 'WithClipRegion', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_21[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_21[1]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #163 (line in Coconut source)
                        _coconut_match_check_0 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, WithClipRegion, 'WithClipRegion', 2, ())  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                env = _coconut_match_set_name_env  #163 (line in Coconut source)
                r = _coconut_match_set_name_r  #163 (line in Coconut source)
                program = _coconut_match_set_name_program  #163 (line in Coconut source)

                picture, x = _run(env, program)  #164 (line in Coconut source)
                return (clipBy(_path(rectPath(r), True), picture), x)  #165 (line in Coconut source)



        if not _coconut_match_check_0:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _done', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #136 (line in Coconut source)




@_coconut_tco  #168 (line in Coconut source)
def _with_line_style(style: LineStyle, d: QDiagram) -> QDiagram:  #168 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_partial(dashingO, style.dashes, 0) if style.dashes else ident)))(  #169 (line in Coconut source)
        (lineJoin)(style.join,  #173 (line in Coconut source)
        (lineCap)(style.cap,  #172 (line in Coconut source)
        (lc)(style.color,  #171 (line in Coconut source)
        (lwO)(style.width, d)))))  #170 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_line_style)  #168 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[Point, Point])')  # type: _coconut.typing.TypeAlias  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[Point, Point])', _coconut.globals())  #181 (line in Coconut source)



if TYPE_CHECKING:  #184 (line in Coconut source)
    def _moved(place: _Place, step: PathStep) -> _Place:  #184 (line in Coconut source)
        """Where a path started and where it is, after a step."""  #184 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #184 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.unhandled_data_type(MoveTo, 1)[0] or MoveTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo) and (_coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close)) or _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) and (_coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close)) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) and _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #184 (line in Coconut source)
                pass  #184 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo):  #184 (line in Coconut source)
                _coconut.match_unhandled(step)  #184 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #184 (line in Coconut source)
                    pass  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #184 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc):  #184 (line in Coconut source)
                _coconut.match_unhandled(step)  #184 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #184 (line in Coconut source)
                    pass  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #184 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg):  #184 (line in Coconut source)
                _coconut.match_unhandled(step)  #184 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #184 (line in Coconut source)
                    pass  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #184 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #184 (line in Coconut source)
                _coconut.match_unhandled(step)  #184 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #184 (line in Coconut source)
                    pass  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                _coconut.match_must_be_total(step)  #184 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Close, 'Close', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(step, MoveTo):  #187 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(MoveTo)(step))[0]  #187 (line in Coconut source)
            return (_coconut_case_p_0, _coconut_case_p_0)  #187 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((place,)))  #188 (line in Coconut source)
        _coconut_case_item_0 = place  #188 (line in Coconut source)
        if _coconut.isinstance(step, LineTo) and _coconut.bool():  #188 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #188 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #188 (line in Coconut source)
            _coconut_case_start_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #188 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(LineTo)(step))[0]  #188 (line in Coconut source)
            return (_coconut_case_start_0, _coconut_case_p_1)  #188 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((place,)))  #189 (line in Coconut source)
        _coconut_case_item_1 = place  #189 (line in Coconut source)
        _coconut_case_item_2 = step  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            c = r = end = _coconut_sentinel  #189 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #189 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #189 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_2, Arc) or _coconut.isinstance(_coconut_case_item_2, ArcNeg))  #189 (line in Coconut source)
            _coconut_case_start_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #189 (line in Coconut source)
            return (_coconut_case_start_1, Point(c.x + r * math.cos(end), c.y + r * math.sin(end)))  #190 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((place,)))  #191 (line in Coconut source)
        _coconut_case_item_3 = place  #191 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Close, _coconut.typing.cast(Close, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(step, _coconut_case_instance_1) and _coconut.bool():  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #191 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #191 (line in Coconut source)
            _coconut_case_start_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            return (_coconut_case_start_2, _coconut_case_start_2)  #191 (line in Coconut source)


        raise _coconut.NotImplementedError  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    @_coconut_match_params('2 place, step', {"place": '_Place', "step": 'PathStep', "return": '_Place'})  #184 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """Where a path started and where it is, after a step."""  #184 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_1:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2:  #187 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MoveTo if TYPE_CHECKING or _coconut_type(MoveTo) is _coconut_type else _coconut_checkable(MoveTo)):  #187 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_23[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #187 (line in Coconut source)
                        _coconut_match_check_1 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, MoveTo, 'MoveTo', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                p = _coconut_match_set_name_p  #187 (line in Coconut source)

                return (p, p)  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if not TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #188 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #188 (line in Coconut source)
                if _coconut_match_args_len == 2:  #188 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #188 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #188 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut.isinstance(_coconut_match_temp_25, LineTo if TYPE_CHECKING or _coconut_type(LineTo) is _coconut_type else _coconut_checkable(LineTo))):  #188 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[0]  #188 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_26[0]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_1 = True  #188 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #188 (line in Coconut source)
                            _coconut_match_check_1 = None  #188 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_25, LineTo, 'LineTo', 1, ())  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    start = _coconut_match_set_name_start  #188 (line in Coconut source)
                    p = _coconut_match_set_name_p  #188 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #188 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((start, _), LineTo(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)

                    return (start, p)  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #189 (line in Coconut source)
                if _coconut_match_args_len == 2:  #189 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #189 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #189 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2):  #189 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_27[0]  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
                if _coconut_match_check_1:  #189 (line in Coconut source)
                    _coconut_match_check_1 = False  #189 (line in Coconut source)
                    if not _coconut_match_check_1:  #189 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #189 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #189 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_29[0]  #189 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_29[1]  #189 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_29[3]  #189 (line in Coconut source)
                                _coconut_match_check_1 = True  #189 (line in Coconut source)
                        if _coconut_match_check_1:  #189 (line in Coconut source)
                            c = _coconut_match_set_name_c  #189 (line in Coconut source)
                            r = _coconut_match_set_name_r  #189 (line in Coconut source)
                            end = _coconut_match_set_name_end  #189 (line in Coconut source)

                    if not _coconut_match_check_1:  #189 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_28  #189 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, ArcNeg if TYPE_CHECKING or _coconut_type(ArcNeg) is _coconut_type else _coconut_checkable(ArcNeg)):  #189 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #189 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_31[0]  #189 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_31[1]  #189 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_31[3]  #189 (line in Coconut source)
                                _coconut_match_check_1 = True  #189 (line in Coconut source)
                        if _coconut_match_check_1:  #189 (line in Coconut source)
                            c = _coconut_match_set_name_c  #189 (line in Coconut source)
                            r = _coconut_match_set_name_r  #189 (line in Coconut source)
                            end = _coconut_match_set_name_end  #189 (line in Coconut source)

                if _coconut_match_check_1:  #189 (line in Coconut source)
                    start = _coconut_match_set_name_start  #189 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #189 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((start, _), Arc(c, r, _, end) or ArcNeg(c, r, _, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)

                    return (start, Point(c.x + r * math.cos(end), c.y + r * math.sin(end)))  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #191 (line in Coconut source)
                if _coconut_match_args_len == 2:  #191 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #191 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #191 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2) and (_coconut.isinstance(_coconut_match_temp_33, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close))):  #191 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_32[0]  #191 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Close, 'Close', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #191 (line in Coconut source)
                            if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                _coconut_match_check_1 = True  #191 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #191 (line in Coconut source)
                            _coconut_match_check_1 = None  #191 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_33, Close, 'Close', 0, ())  #191 (line in Coconut source)
                if _coconut_match_check_1:  #191 (line in Coconut source)
                    start = _coconut_match_set_name_start  #191 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #191 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((start, _), Close())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)

                    return (start, start)  #191 (line in Coconut source)



        if not _coconut_match_check_1:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _moved', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #184 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _segments(step: PathStep, p: Point) -> _coconut.typing.Iterable[Segment]:  #194 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(step, LineTo):  #196 (line in Coconut source)
            q = _coconut.data_fields_tuple(_coconut.fields_of(LineTo)(step))[0]  #196 (line in Coconut source)
            return [straight(r2((q.x - p.x, q.y - p.y))),]  #196 (line in Coconut source)
        if _coconut.isinstance(step, Arc):  #197 (line in Coconut source)
            _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[1]  #197 (line in Coconut source)
            _coconut_case_start_3 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[2]  #197 (line in Coconut source)
            _coconut_case_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[3]  #197 (line in Coconut source)
            return _arc(_coconut_case_r_0, _coconut_case_start_3, _coconut_case_end_0 - _coconut_case_start_3 if _coconut_case_end_0 >= _coconut_case_start_3 else  #197 (line in Coconut source)
                (_coconut_case_end_0 - _coconut_case_start_3) % (2 * math.pi))  #198 (line in Coconut source)
        if _coconut.isinstance(step, ArcNeg):  #200 (line in Coconut source)
            _coconut_case_r_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[1]  #200 (line in Coconut source)
            _coconut_case_start_4 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[2]  #200 (line in Coconut source)
            _coconut_case_end_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[3]  #200 (line in Coconut source)
            return _arc(_coconut_case_r_1, _coconut_case_start_4, _coconut_case_end_1 - _coconut_case_start_4 if _coconut_case_end_1 <= _coconut_case_start_4 else -((_coconut_case_start_4 - _coconut_case_end_1) % (2 * math.pi)))  #201 (line in Coconut source)
        return []  #202 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('1 step, p', {"step": 'PathStep', "p": 'Point', "return": '_coconut.typing.Iterable[Segment]'})  #194 (line in Coconut source)
    def _segments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_2:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, LineTo if TYPE_CHECKING or _coconut_type(LineTo) is _coconut_type else _coconut_checkable(LineTo)):  #196 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_36  #196 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_37[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #196 (line in Coconut source)
                        _coconut_match_check_2 = None  #196 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_35, LineTo, 'LineTo', 1, ())  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                q = _coconut_match_set_name_q  #196 (line in Coconut source)
                p = _coconut_match_set_name_p  #196 (line in Coconut source)

                return [straight(r2((q.x - p.x, q.y - p.y))),]  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2:  #197 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #197 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_39[1]  #197 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_39[2]  #197 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_39[3]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_2 = True  #197 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #197 (line in Coconut source)
                        _coconut_match_check_2 = None  #197 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, Arc, 'Arc', 4, ())  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                r = _coconut_match_set_name_r  #197 (line in Coconut source)
                start = _coconut_match_set_name_start  #197 (line in Coconut source)
                end = _coconut_match_set_name_end  #197 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(  #197 (line in Coconut source)
                    r, start, end - start if end >= start else (end - start) % (2 * math.pi))  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, ArcNeg if TYPE_CHECKING or _coconut_type(ArcNeg) is _coconut_type else _coconut_checkable(ArcNeg)):  #200 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_41[1]  #200 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_41[2]  #200 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_41[3]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #200 (line in Coconut source)
                        _coconut_match_check_2 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_40, ArcNeg, 'ArcNeg', 4, ())  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                r = _coconut_match_set_name_r  #200 (line in Coconut source)
                start = _coconut_match_set_name_start  #200 (line in Coconut source)
                end = _coconut_match_set_name_end  #200 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(r, start, end - start if end <= start else -((start - end) % (2 * math.pi)))  #201 (line in Coconut source)

        if not _coconut_match_check_2:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 2:  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_2 = True  #202 (line in Coconut source)
            if _coconut_match_check_2:  #202 (line in Coconut source)

                return []  #202 (line in Coconut source)



        if not _coconut_match_check_2:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segments', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #194 (line in Coconut source)




def _arc(radius: float, start: float, sweep: float) -> _coconut.typing.Iterable[Segment]:  #205 (line in Coconut source)
    return (scale(  #206 (line in Coconut source)
            radius, arcT(direction(r2((math.cos(start), math.sin(start)))), Angle(sweep))  #207 (line in Coconut source)
        ).segments  #208 (line in Coconut source)
        if radius > 0  #209 (line in Coconut source)
        else [])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #205 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    def _with_a_start(steps: _coconut.typing.Sequence[PathStep]) -> _coconut.typing.Sequence[PathStep]:  #214 (line in Coconut source)
        """With where the first step starts, if it's an arc."""  #214 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((steps,)))  #217 (line in Coconut source)
        if _coconut.isinstance(steps, _coconut.abc.Sequence) and not _coconut.isinstance(steps, (_coconut.str, _coconut.bytes)) and _coconut.len(steps) >= 1 and _coconut.bool():  #217 (line in Coconut source)
            c = r = start = _coconut_sentinel  #217 (line in Coconut source)
            _coconut_case_item_4 = steps[0]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_4, Arc) or _coconut.isinstance(_coconut_case_item_4, ArcNeg))  #217 (line in Coconut source)
            _coconut_case_steps_0 = steps  #217 (line in Coconut source)
            return [MoveTo(Point(c.x + r * math.cos(start), c.y + r * math.sin(start))), *_coconut_case_steps_0]  #218 (line in Coconut source)
        return steps  #219 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_match_params('0 steps', {"steps": '_coconut.typing.Sequence[PathStep]', "return": '_coconut.typing.Sequence[PathStep]'})  #214 (line in Coconut source)
    def _with_a_start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """With where the first step starts, if it's an arc."""  #214 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_3:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("steps" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("steps")  #217 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) >= 1):  #217 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_temp_42  #217 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42[0]  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_3 = True  #217 (line in Coconut source)
            if _coconut_match_check_3:  #217 (line in Coconut source)
                _coconut_match_check_3 = False  #217 (line in Coconut source)
                if not _coconut_match_check_3:  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #217 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #217 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_44[0]  #217 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[1]  #217 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_44[2]  #217 (line in Coconut source)
                            _coconut_match_check_3 = True  #217 (line in Coconut source)
                    if _coconut_match_check_3:  #217 (line in Coconut source)
                        c = _coconut_match_set_name_c  #217 (line in Coconut source)
                        r = _coconut_match_set_name_r  #217 (line in Coconut source)
                        start = _coconut_match_set_name_start  #217 (line in Coconut source)

                if not _coconut_match_check_3:  #217 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, ArcNeg if TYPE_CHECKING or _coconut_type(ArcNeg) is _coconut_type else _coconut_checkable(ArcNeg)):  #217 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #217 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_46[0]  #217 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_46[1]  #217 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_46[2]  #217 (line in Coconut source)
                            _coconut_match_check_3 = True  #217 (line in Coconut source)
                    if _coconut_match_check_3:  #217 (line in Coconut source)
                        c = _coconut_match_set_name_c  #217 (line in Coconut source)
                        r = _coconut_match_set_name_r  #217 (line in Coconut source)
                        start = _coconut_match_set_name_start  #217 (line in Coconut source)

            if _coconut_match_check_3:  #217 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #217 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #217 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Arc(c, r, start, _) or ArcNeg(c, r, start, _)] + _ as steps)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)

                return [MoveTo(Point(c.x + r * math.cos(start), c.y + r * math.sin(start))), *steps]  #218 (line in Coconut source)

        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("steps" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("steps")  #219 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_temp_47  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #219 (line in Coconut source)

                return steps  #219 (line in Coconut source)



        if _coconut_match_check_3 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_a_start', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




@_coconut_tco  #222 (line in Coconut source)
def _path(path: Path, closed: bool) -> DPath:  #222 (line in Coconut source)
    """A path of diagrams, whose lines can all be closed so that they can be filled."""  #223 (line in Coconut source)
    steps = _with_a_start(makeLinesExplicit(path).steps)  #224 (line in Coconut source)
    places = list(scan(_moved, steps, (Point(0, 0), Point(0, 0))))  #225 (line in Coconut source)
    # (each trail goes on until something moves, or it's closed)
    starts = [  #227 (line in Coconut source)
        i  #228 (line in Coconut source)
        for i, step in enumerate(steps)  #229 (line in Coconut source)
        if i == 0 or (isinstance)(step, MoveTo) or (isinstance)(steps[i - 1], Close)]  #230 (line in Coconut source)

    @_coconut_tco  #233 (line in Coconut source)
    def trail(i: int, j: int) -> Located[Trail]:  #233 (line in Coconut source)
        begin = places[i + 1][1] if (isinstance)(steps[i], MoveTo) else places[i][1]  #234 (line in Coconut source)
        line = trailFromSegments(  #235 (line in Coconut source)
            (segment  #236 (line in Coconut source)
            for step, (_, p) in zip(steps[i:j], places[i:j])  #237 (line in Coconut source)
            for segment in _segments(step, p)))  #238 (line in Coconut source)
        return _coconut_tail_call_of((at))(  #240 (line in Coconut source)
            (closeTrail(line) if closed or (isinstance)(steps[j - 1], Close) else line),  #241 (line in Coconut source)
            p2((begin.x, begin.y)))  #242 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(trail, None, lambda: {"int": lambda: int, "Located": lambda: Located, "Trail": lambda: Trail})  #233 (line in Coconut source)


    return _coconut_tail_call_of(DPath)(tuple(starmap(trail, zip(starts, [*starts[1:], len(steps)]))))  #245 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #222 (line in Coconut source)


class _FontInfo(_coconut.NamedTuple("_FontInfo", [("family", 'str'), ("font", 'T.Any')])):  #251 (line in Coconut source)
    """What an SVG file calls a font, and the font, if there is one."""  #252 (line in Coconut source)


    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('family', 'font')  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        family: str  #251 (line in Coconut source)
        font: T.Any  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (family, font,) = _coconut.data_field_getters(2)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('family', 'font'))  #251 (line in Coconut source)

@memoize(None)  #255 (line in Coconut source)
@_coconut_lazy_annotated  #256 (line in Coconut source)
def _font_info(name: str, slant: FontSlant, weight: FontWeight) -> _FontInfo:  #256 (line in Coconut source)
    try:  #257 (line in Coconut source)
        found = fontNamed(name, slant, weight)  #258 (line in Coconut source)
    except FontError:  #259 (line in Coconut source)
        return _FontInfo(name, None)  #260 (line in Coconut source)
    _coconut_case_match_to_1 = descriptorOf(found)  #261 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #262 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        _coconut_match_set_name_descriptor = _coconut.unmatched  #262 (line in Coconut source)
        descriptor = _coconut.unmatched  #262 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #262 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #262 (line in Coconut source)
            _coconut_match_set_name_descriptor = _coconut_match_temp_48[0]  #262 (line in Coconut source)
            _coconut_case_match_check_1 = True  #262 (line in Coconut source)
    if _coconut_case_match_check_1:  #262 (line in Coconut source)
        descriptor = _coconut_match_set_name_descriptor  #262 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #262 (line in Coconut source)
        return _FontInfo(descriptor.descriptorFamilyName, found)  #263 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #264 (line in Coconut source)
        return _FontInfo(name, found)  #265 (line in Coconut source)



@memoize(4096)  #268 (line in Coconut source)
@_coconut_tco  #269 (line in Coconut source)
@_coconut_lazy_annotated  #269 (line in Coconut source)
def _text_size(style: FontStyle, s: str) -> TextSize:  #269 (line in Coconut source)
    found, size = _font_info(style.name, style.slant, style.weight).font, style.size  #270 (line in Coconut source)
    if found is None:  #271 (line in Coconut source)
        # (what's usual)
        return _coconut_tail_call_of(TextSize)(  #273 (line in Coconut source)
            0.55 * size * len(s), 0.93 * size, 0.24 * size, 0.72 * size, 1.17 * size)  #274 (line in Coconut source)
    above, below = fontHeightAtDpi(found, 72, PointSize(size))  #276 (line in Coconut source)
    capital = textBoundingBox(found, size, "H").corners  #277 (line in Coconut source)
    return _coconut_tail_call_of(TextSize)(  #278 (line in Coconut source)
        textWidth(found, size, s) if s else 0,  #279 (line in Coconut source)
        above,  #280 (line in Coconut source)
        below,  #281 (line in Coconut source)
        capital[1].unP.y if capital else above,  #282 (line in Coconut source)
        above + below)  #283 (line in Coconut source)



@_coconut_tco  #287 (line in Coconut source)
def _text(style: FontStyle, s: str) -> QDiagram:  #287 (line in Coconut source)
    family = _font_info(style.name, style.slant, style.weight).family  #288 (line in Coconut source)
    generic = style.name if style.name in ("serif", "monospace") else "sans-serif"  #289 (line in Coconut source)
    return _coconut_tail_call_of((fc))(style.color,  #290 (line in Coconut source)
        (fontWeight)(style.weight,  #294 (line in Coconut source)
        (fontSlant)(style.slant,  #293 (line in Coconut source)
        (fontSizeL)(style.size,  #292 (line in Coconut source)
        (font)(family if family == generic else f"{family}, {generic}",  #291 (line in Coconut source)
        baselineText(s))))))  #290 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #287 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    _Size = _coconut.TypeAliasType("_Size", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    _Size = _coconut_type_alias('_Size', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #302 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #305 (line in Coconut source)

def runBackend(size: _Size, program: BackendProgram[_coconut_typevar_A_0]) -> (_coconut.typing.Tuple[QDiagram, _coconut_typevar_A_0]):  #305 (line in Coconut source)
    """
    runBackend :: DEnv n -> BackendProgram a -> (QDiagram b V2 n Any, a)
    -- a picture that takes up a size, and the program's result
    """  #309 (line in Coconut source)
    picture, x = _run(_Env(), program)  #310 (line in Coconut source)
    w, h = size  #311 (line in Coconut source)
    return (withEnvelope(fromCorners(p2((0, -h)), p2((w, 0))), reflectY(picture)), x)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBackend)  #305 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def runBackendR(size: _Size, r: Renderable[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[QDiagram, PickFn[_coconut_typevar_A_1]]):  #315 (line in Coconut source)
    """
    runBackendR :: DEnv n -> Renderable a -> (QDiagram b V2 n Any, PickFn a)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(runBackend)(size, r.render(size))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBackendR)  #315 (line in Coconut source)


class FileOptions(_coconut.NamedTuple("FileOptions", [("size", '_Size')])):  #322 (line in Coconut source)
    """
    data FileOptions = FileOptions {_fo_size :: (Double, Double), …}
    -- (the format is by the file's name instead, and the fonts are the system's)
    """  #326 (line in Coconut source)


    #: fo_size :: Lens' FileOptions (Double, Double)
    __slots__ = ()  #322 (line in Coconut source)
    _coconut_is_data = True  #322 (line in Coconut source)
    __match_args__ = ('size',)  #322 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #322 (line in Coconut source)
    def __eq__(self, other):  #322 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #322 (line in Coconut source)
    def __hash__(self):  #322 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        size: _Size  #322 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #322 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #322 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #322 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #322 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #322 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #322 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #322 (line in Coconut source)
    def __new__(cls, size: _Size=(800, 600)):  #322 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size,))  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #322 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0]}  #322 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #322 (line in Coconut source)

fo_size: Lens = field("size")  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def cBackendToFile(  #333 (line in Coconut source)
    options: FileOptions,  #334 (line in Coconut source)
    program: BackendProgram[_coconut_typevar_A_2],  #335 (line in Coconut source)
    path: str  #336 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #337 (line in Coconut source)
    """
    cBackendToFile :: FileOptions -> BackendProgram a -> FilePath -> IO a
    """  #340 (line in Coconut source)
    picture, x = runBackend(options.size, program)  #341 (line in Coconut source)
    write = renderSVG if takeExtension(path).lower() == ".svg" else renderRasterific  #342 (line in Coconut source)
    return _coconut_tail_call_of(write(path, dims2D(*options.size), picture).__fmap__)(const(x))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cBackendToFile)  #333 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def renderableToFile(  #346 (line in Coconut source)
    options: FileOptions,  #347 (line in Coconut source)
    path: str,  #348 (line in Coconut source)
    r: Renderable[_coconut_typevar_A_3]  #349 (line in Coconut source)
    ) -> IO[PickFn[_coconut_typevar_A_3]]:  #350 (line in Coconut source)
    """
    renderableToFile :: FileOptions -> FilePath -> Renderable a -> IO (PickFn a)
    -- gives what's at each point of the picture
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(cBackendToFile)(options, r.render(options.size), path)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderableToFile)  #346 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def toFile(  #358 (line in Coconut source)
    options: FileOptions,  #359 (line in Coconut source)
    path: str,  #360 (line in Coconut source)
    chart: T.Any,  #361 (line in Coconut source)
    start: T.Any=Layout()  #362 (line in Coconut source)
    ) -> IO[Unit]:  #363 (line in Coconut source)
    """
    toFile :: (Default r, ToRenderable r) => FileOptions -> FilePath -> EC r () -> IO ()
    -- of a block, or of anything that toRenderable takes. The block starts with
    --  an empty Layout unless it's given something else, such as a PieLayout
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__(()).__bind__(lambda _: renderableToFile(  #369 (line in Coconut source)
        options,  #370 (line in Coconut source)
        path,  #371 (line in Coconut source)
        toRenderable(  #372 (line in Coconut source)
            chart if (defines)(chart, "__toRenderable__") else execEC(chart, start))  #373 (line in Coconut source)
        )).__fmap__)(const(()))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFile)  #358 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "runBackend",  #379 (line in Coconut source)
    "runBackendR",  #380 (line in Coconut source)
    "FileOptions",  #381 (line in Coconut source)
    "fo_size",  #382 (line in Coconut source)
    "cBackendToFile",  #383 (line in Coconut source)
    "renderableToFile",  #384 (line in Coconut source)
    "toFile"]  #385 (line in Coconut source)
