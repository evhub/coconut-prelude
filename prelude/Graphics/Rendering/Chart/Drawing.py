#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c1f7972

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Drawing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Drawing (the Chart package): drawing points, lines,
and text.

    @do
    async def drawing():
        await withLineStyle(solidLine(2, blue), strokePointPath([Point(0, 0), Point(10, 5)]))
        await drawPoint(filledCircles(3, red), Point(10, 5))
        return drawTextA(HTA_Left(), VTA_Centre(), Point(15, 5), "here")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import math  #12 (line in Coconut source)

from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.foldable import mapM  #16 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #19 (line in Coconut source)
from prelude.Control.Monad import zipWithM_  #20 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #21 (line in Coconut source)
from prelude.Data.Colour import Colour  #21 (line in Coconut source)
from prelude.Data.Colour import black  #21 (line in Coconut source)
from prelude.Data.Colour import transparent  #21 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import drawText  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import getCoordAlignFn  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import getPointAlignFn  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import textSize  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withTransform  #23 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapButt  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineJoinMiter  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_BaseLine  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Arc  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import ArcNeg  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Close  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PathStep  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import arc  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import close  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pointToVec  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import polyline  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rotate  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import scale  #53 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import translate  #53 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def withRotation(angle: float, program: BackendProgram[_coconut_typevar_A_0]) -> BackendProgram[_coconut_typevar_A_0]:  #75 (line in Coconut source)
    """
    withRotation :: Double -> BackendProgram a -> BackendProgram a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(rotate(angle), program)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRotation)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def withTranslation(p: Point, program: BackendProgram[_coconut_typevar_A_1]) -> BackendProgram[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """
    withTranslation :: Point -> BackendProgram a -> BackendProgram a
    -- with a point as the origin
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(translate(pointToVec(p)), program)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTranslation)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def withScale(v: Vector, program: BackendProgram[_coconut_typevar_A_2]) -> BackendProgram[_coconut_typevar_A_2]:  #90 (line in Coconut source)
    """
    withScale :: Vector -> BackendProgram a -> BackendProgram a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(scale(v), program)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScale)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def withScaleX(x: float, program: BackendProgram[_coconut_typevar_A_3]) -> BackendProgram[_coconut_typevar_A_3]:  #97 (line in Coconut source)
    """
    withScaleX :: Double -> BackendProgram a -> BackendProgram a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(withScale)(Vector(x, 1), program)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScaleX)  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def withScaleY(y: float, program: BackendProgram[_coconut_typevar_A_4]) -> BackendProgram[_coconut_typevar_A_4]:  #104 (line in Coconut source)
    """
    withScaleY :: Double -> BackendProgram a -> BackendProgram a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(withScale)(Vector(1, y), program)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScaleY)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def withDefaultStyle(program: BackendProgram[_coconut_typevar_A_5]) -> BackendProgram[_coconut_typevar_A_5]:  #111 (line in Coconut source)
    """
    withDefaultStyle :: BackendProgram a -> BackendProgram a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(LineStyle(), withFillStyle(FillStyle(), withFontStyle(FontStyle(), program)))  #115 (line in Coconut source)


# Alignment:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefaultStyle)  #111 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def alignPath(func: _coconut.typing.Callable[[Point], Point], path: Path) -> Path:  #121 (line in Coconut source)
    """
    alignPath :: (Point -> Point) -> Path -> Path
    """  #124 (line in Coconut source)

    if TYPE_CHECKING:  #126 (line in Coconut source)
        @_coconut_tco  #126 (line in Coconut source)
        def aligned(step: PathStep) -> PathStep:  #126 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #130 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Close, 'Close', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut.isinstance(step, MoveTo):  #128 (line in Coconut source)
                _coconut_case_p_0 = _coconut.fields_of(MoveTo)(step)[0]  #128 (line in Coconut source)
                return MoveTo(func(_coconut_case_p_0))  #128 (line in Coconut source)
            if _coconut.isinstance(step, LineTo):  #129 (line in Coconut source)
                _coconut_case_p_1 = _coconut.fields_of(LineTo)(step)[0]  #129 (line in Coconut source)
                return LineTo(func(_coconut_case_p_1))  #129 (line in Coconut source)
            if _coconut.isinstance(step, Arc):  #130 (line in Coconut source)
                _coconut_case_c_0 = _coconut.fields_of(Arc)(step)[0]  #130 (line in Coconut source)
                _coconut_case_r_0 = _coconut.fields_of(Arc)(step)[1]  #130 (line in Coconut source)
                _coconut_case_start_0 = _coconut.fields_of(Arc)(step)[2]  #130 (line in Coconut source)
                _coconut_case_end_0 = _coconut.fields_of(Arc)(step)[3]  #130 (line in Coconut source)
                return Arc(func(_coconut_case_c_0), _coconut_case_r_0, _coconut_case_start_0, _coconut_case_end_0)  #130 (line in Coconut source)
            if _coconut.isinstance(step, ArcNeg):  #131 (line in Coconut source)
                _coconut_case_c_1 = _coconut.fields_of(ArcNeg)(step)[0]  #131 (line in Coconut source)
                _coconut_case_r_1 = _coconut.fields_of(ArcNeg)(step)[1]  #131 (line in Coconut source)
                _coconut_case_start_1 = _coconut.fields_of(ArcNeg)(step)[2]  #131 (line in Coconut source)
                _coconut_case_end_1 = _coconut.fields_of(ArcNeg)(step)[3]  #131 (line in Coconut source)
                return ArcNeg(func(_coconut_case_c_1), _coconut_case_r_1, _coconut_case_start_1, _coconut_case_end_1)  #131 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Close, _coconut.typing.cast(Close, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
            if _coconut.is_instance(step, _coconut_case_instance_0):  #132 (line in Coconut source)
                return Close()  #132 (line in Coconut source)

            raise _coconut.NotImplementedError  #126 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(step: PathStep) -> None:  #126 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.unhandled_data_type(MoveTo, 1)[0] or MoveTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #126 (line in Coconut source)
                pass  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                _coconut.match_must_be_total(step)  #126 (line in Coconut source)

    else:  #126 (line in Coconut source)
        @_coconut_tco  #126 (line in Coconut source)
        @_coconut_match_params('1 step', {"step": 'PathStep', "return": 'PathStep'}, closure={"PathStep": lambda: PathStep})  #127 (line in Coconut source)
        def aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not _coconut_match_check_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, MoveTo):  #128 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    p = _coconut_match_set_name_p  #128 (line in Coconut source)

                    return _coconut_tail_call_of(MoveTo)(func(p))  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, LineTo):  #129 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    p = _coconut_match_set_name_p  #129 (line in Coconut source)

                    return _coconut_tail_call_of(LineTo)(func(p))  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Arc):  #130 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #130 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_5[1]  #130 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_5[2]  #130 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_5[3]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    c = _coconut_match_set_name_c  #130 (line in Coconut source)
                    r = _coconut_match_set_name_r  #130 (line in Coconut source)
                    start = _coconut_match_set_name_start  #130 (line in Coconut source)
                    end = _coconut_match_set_name_end  #130 (line in Coconut source)

                    return _coconut_tail_call_of(Arc)(func(c), r, start, end)  #130 (line in Coconut source)

            if not _coconut_match_check_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ArcNeg):  #131 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #131 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #131 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_7[1]  #131 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_7[2]  #131 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_7[3]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    c = _coconut_match_set_name_c  #131 (line in Coconut source)
                    r = _coconut_match_set_name_r  #131 (line in Coconut source)
                    start = _coconut_match_set_name_start  #131 (line in Coconut source)
                    end = _coconut_match_set_name_end  #131 (line in Coconut source)

                    return _coconut_tail_call_of(ArcNeg)(func(c), r, start, end)  #131 (line in Coconut source)

            if not _coconut_match_check_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Close):  #132 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Close, 'Close', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Close)()  #132 (line in Coconut source)


            if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def aligned:', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




    return _coconut_tail_call_of(Path)(tuple(map(aligned, path.steps)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignPath)  #121 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def alignStrokePath(path: Path) -> BackendProgram[Path]:  #137 (line in Coconut source)
    """
    alignStrokePath :: Path -> BackendProgram Path
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: alignPath(func, path))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePath)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def alignFillPath(path: Path) -> BackendProgram[Path]:  #144 (line in Coconut source)
    """
    alignFillPath :: Path -> BackendProgram Path
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: alignPath(func, path))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPath)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def alignStrokePoints(points: _coconut.typing.Iterable[Point]) -> BackendProgram[_coconut.typing.Sequence[Point]]:  #151 (line in Coconut source)
    """
    alignStrokePoints :: [Point] -> BackendProgram [Point]
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: [func(p) for p in points])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePoints)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def alignFillPoints(points: _coconut.typing.Iterable[Point]) -> BackendProgram[_coconut.typing.Sequence[Point]]:  #158 (line in Coconut source)
    """
    alignFillPoints :: [Point] -> BackendProgram [Point]
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: [func(p) for p in points])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPoints)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def alignStrokePoint(p: Point) -> BackendProgram[Point]:  #165 (line in Coconut source)
    """
    alignStrokePoint :: Point -> BackendProgram Point
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: func(p))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePoint)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def alignFillPoint(p: Point) -> BackendProgram[Point]:  #172 (line in Coconut source)
    """
    alignFillPoint :: Point -> BackendProgram Point
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: func(p))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPoint)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def strokePointPath(points: _coconut.typing.Iterable[Point]) -> BackendProgram[Unit]:  #179 (line in Coconut source)
    """
    strokePointPath :: [Point] -> BackendProgram ()
    -- draws lines from each point to the next
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(strokePath)(polyline(points))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokePointPath)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def fillPointPath(points: _coconut.typing.Iterable[Point]) -> BackendProgram[Unit]:  #187 (line in Coconut source)
    """
    fillPointPath :: [Point] -> BackendProgram ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(fillPath)(polyline(points))  #191 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillPointPath)  #187 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def drawTextA(hta: HTextAnchor, vta: VTextAnchor, p: Point, s: str) -> BackendProgram[Unit]:  #197 (line in Coconut source)
    """
    drawTextA :: HTextAnchor -> VTextAnchor -> Point -> String -> BackendProgram ()
    -- draws text that has some part of it at a point
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(drawTextR)(hta, vta, 0, p, s)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextA)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def drawTextR(hta: HTextAnchor, vta: VTextAnchor, angle: float, p: Point, s: str) -> BackendProgram[Unit]:  #205 (line in Coconut source)
    """
    drawTextR :: HTextAnchor -> VTextAnchor -> Double -> Point -> String -> BackendProgram ()
    -- with an angle in degrees
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(withTranslation)(p, withRotation(math.radians(angle), textSize(s).__bind__(lambda size: drawText(  #210 (line in Coconut source)
        Point(_adjust_x(hta, size), _adjust_y(vta, size)), s))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextR)  #205 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def drawTextsR(hta: HTextAnchor, vta: VTextAnchor, angle: float, p: Point, s: str) -> BackendProgram[Unit]:  #215 (line in Coconut source)
    """
    drawTextsR :: HTextAnchor -> VTextAnchor -> Double -> Point -> String -> BackendProgram ()
    -- draws any number of lines of text
    """  #219 (line in Coconut source)
    lines = s.splitlines()  #220 (line in Coconut source)

    @do  #222 (line in Coconut source)
    async def drawn() -> BackendProgram[Unit]:  #223 (line in Coconut source)
        sizes: _coconut.typing.Sequence[TextSize] = await mapM(textSize, lines)  #224 (line in Coconut source)
        tallest = max((size.textSizeYBearing for size in sizes))  #225 (line in Coconut source)
        first = _first_line(vta, sizes[0], tallest * (len(lines) + (len(lines) - 1) / 2))  #226 (line in Coconut source)
# (with half a line in between lines)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, line: ([(drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #229 (line in Coconut source)
        else:  #228 (line in Coconut source)
            @_coconut_tco  #228 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, line')  #228 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
                _coconut_match_check_1 = False  #228 (line in Coconut source)
                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #228 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #228 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_sentinel  #228 (line in Coconut source)
                    i = _coconut_sentinel  #228 (line in Coconut source)
                    size = _coconut_sentinel  #228 (line in Coconut source)
                    line = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #228 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #228 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_10[0]  #228 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_10[1]  #228 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_11  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
                if _coconut_match_check_1:  #228 (line in Coconut source)
                    i = _coconut_match_set_name_i  #228 (line in Coconut source)
                    size = _coconut_match_set_name_size  #228 (line in Coconut source)
                    line = _coconut_match_set_name_line  #228 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #228 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((i, size), line) => drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
                if _coconut_match_check_1 is False:  #228 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((i, size), line) => drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)),', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
                return _coconut_tail_call_of(drawText)(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)  #229 (line in Coconut source)

        return zipWithM_(  #228 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, line: ([(drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #229 (line in Coconut source)
            enumerate(sizes),  #230 (line in Coconut source)
            lines)  #231 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"BackendProgram": lambda: BackendProgram, "Unit": lambda: Unit})  #222 (line in Coconut source)


    if not lines:  #235 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #235 (line in Coconut source)
    if len(lines) == 1:  #236 (line in Coconut source)
        return _coconut_tail_call_of(drawTextR)(hta, vta, angle, p, lines[0])  #236 (line in Coconut source)
    return _coconut_tail_call_of(withTranslation)(p, withRotation(math.radians(angle), drawn()))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextsR)  #215 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    def _first_line(vta: VTextAnchor, size: TextSize, height: float) -> float:  #241 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #241 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_1):  #244 (line in Coconut source)
            return size.textSizeAscent  #244 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_2):  #245 (line in Coconut source)
            return size.textSizeYBearing - height / 2  #245 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_3):  #246 (line in Coconut source)
            return size.textSizeYBearing - height - size.textSizeDescent  #246 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #247 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_4):  #247 (line in Coconut source)
            return 0  #247 (line in Coconut source)


        raise _coconut.NotImplementedError  #241 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(vta: VTextAnchor, size: TextSize, height: float) -> None:  #241 (line in Coconut source)
        if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine):  #241 (line in Coconut source)
            pass  #241 (line in Coconut source)
        else:  #241 (line in Coconut source)
            _coconut.match_must_be_total(vta)  #241 (line in Coconut source)

else:  #241 (line in Coconut source)
    @_coconut_match_params('1 vta, size, height', {"vta": 'VTextAnchor', "size": 'TextSize', "height": 'float', "return": 'float'})  #241 (line in Coconut source)
    def _first_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #241 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_2:  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("size" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[1]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VTA_Top):  #244 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                size = _coconut_match_set_name_size  #244 (line in Coconut source)

                return size.textSizeAscent  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #245 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTA_Centre):  #245 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #245 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_16  #245 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_2 = True  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                size = _coconut_match_set_name_size  #245 (line in Coconut source)
                height = _coconut_match_set_name_height  #245 (line in Coconut source)

                return size.textSizeYBearing - height / 2  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #246 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, VTA_Bottom):  #246 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_19  #246 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_20  #246 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                size = _coconut_match_set_name_size  #246 (line in Coconut source)
                height = _coconut_match_set_name_height  #246 (line in Coconut source)

                return size.textSizeYBearing - height - size.textSizeDescent  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 3:  #247 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, VTA_BaseLine):  #247 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)

                return 0  #247 (line in Coconut source)



        if _coconut_match_check_2 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_line:', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




if TYPE_CHECKING:  #250 (line in Coconut source)
    def _adjust_x(hta: HTextAnchor, size: TextSize) -> float:  #250 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(HTA_Left, _coconut.typing.cast(HTA_Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #252 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_5):  #252 (line in Coconut source)
            return 0  #252 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(HTA_Centre, _coconut.typing.cast(HTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #253 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_6):  #253 (line in Coconut source)
            return -size.textSizeWidth / 2  #253 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(HTA_Right, _coconut.typing.cast(HTA_Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_7):  #254 (line in Coconut source)
            return -size.textSizeWidth  #254 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(hta: HTextAnchor, size: TextSize) -> None:  #250 (line in Coconut source)
        if _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Left, 0)[0] or HTA_Left) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Centre, 0)[0] or HTA_Centre) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Right, 0)[0] or HTA_Right):  #250 (line in Coconut source)
            pass  #250 (line in Coconut source)
        else:  #250 (line in Coconut source)
            _coconut.match_must_be_total(hta)  #250 (line in Coconut source)

else:  #250 (line in Coconut source)
    @_coconut_match_params('1 hta, size', {"hta": 'HTextAnchor', "size": 'TextSize', "return": 'float'})  #250 (line in Coconut source)
    def _adjust_x(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #250 (line in Coconut source)
        if not _coconut_match_check_3:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2:  #252 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, HTA_Left):  #252 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_3 = True  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)

                return 0  #252 (line in Coconut source)

        if not _coconut_match_check_3:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, HTA_Centre):  #253 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_27  #253 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)
                size = _coconut_match_set_name_size  #253 (line in Coconut source)

                return -size.textSizeWidth / 2  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, HTA_Right):  #254 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_30  #254 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)
                size = _coconut_match_set_name_size  #254 (line in Coconut source)

                return -size.textSizeWidth  #254 (line in Coconut source)



        if _coconut_match_check_3 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_x:', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




if TYPE_CHECKING:  #257 (line in Coconut source)
    def _adjust_y(vta: VTextAnchor, size: TextSize) -> float:  #257 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #259 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_8):  #259 (line in Coconut source)
            return size.textSizeAscent  #259 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #260 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_9):  #260 (line in Coconut source)
            return size.textSizeYBearing / 2  #260 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #261 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_10):  #261 (line in Coconut source)
            return 0  #261 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_11):  #262 (line in Coconut source)
            return -size.textSizeDescent  #262 (line in Coconut source)


        raise _coconut.NotImplementedError  #257 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(vta: VTextAnchor, size: TextSize) -> None:  #257 (line in Coconut source)
        if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom):  #257 (line in Coconut source)
            pass  #257 (line in Coconut source)
        else:  #257 (line in Coconut source)
            _coconut.match_must_be_total(vta)  #257 (line in Coconut source)

else:  #257 (line in Coconut source)
    @_coconut_match_params('1 vta, size', {"vta": 'VTextAnchor', "size": 'TextSize', "return": 'float'})  #257 (line in Coconut source)
    def _adjust_y(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_4:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #259 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, VTA_Top):  #259 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_33  #259 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_4 = True  #259 (line in Coconut source)
            if _coconut_match_check_4:  #259 (line in Coconut source)
                size = _coconut_match_set_name_size  #259 (line in Coconut source)

                return size.textSizeAscent  #259 (line in Coconut source)

        if not _coconut_match_check_4:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, VTA_Centre):  #260 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_36  #260 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_4 = True  #260 (line in Coconut source)
            if _coconut_match_check_4:  #260 (line in Coconut source)
                size = _coconut_match_set_name_size  #260 (line in Coconut source)

                return size.textSizeYBearing / 2  #260 (line in Coconut source)

        if not _coconut_match_check_4:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2:  #261 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, VTA_BaseLine):  #261 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_4 = True  #261 (line in Coconut source)
            if _coconut_match_check_4:  #261 (line in Coconut source)

                return 0  #261 (line in Coconut source)

        if not _coconut_match_check_4:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #262 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, VTA_Bottom):  #262 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_41  #262 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_4 = True  #262 (line in Coconut source)
            if _coconut_match_check_4:  #262 (line in Coconut source)
                size = _coconut_match_set_name_size  #262 (line in Coconut source)

                return -size.textSizeDescent  #262 (line in Coconut source)



        if _coconut_match_check_4 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_y:', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




@_coconut_tco  #265 (line in Coconut source)
def textDrawRect(hta: HTextAnchor, vta: VTextAnchor, p: Point, s: str) -> BackendProgram[Rect]:  #265 (line in Coconut source)
    """
    textDrawRect :: HTextAnchor -> VTextAnchor -> Point -> String -> BackendProgram Rect
    -- where drawTextA would draw
    """  #269 (line in Coconut source)

    @_coconut_tco  #271 (line in Coconut source)
    def rect(size: TextSize) -> Rect:  #271 (line in Coconut source)
        left = p.x + _adjust_x(hta, size)  #272 (line in Coconut source)
        bottom = p.y + _adjust_y(vta, size) + size.textSizeDescent  #273 (line in Coconut source)
        return _coconut_tail_call_of(Rect)(Point(left, bottom - size.textSizeHeight), Point(left + size.textSizeWidth, bottom))  #274 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect, None, lambda: {"TextSize": lambda: TextSize, "Rect": lambda: Rect})  #271 (line in Coconut source)


    return _coconut_tail_call_of(textSize(s).__fmap__)(rect)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDrawRect)  #265 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def textDimension(s: str) -> BackendProgram[RectSize]:  #279 (line in Coconut source)
    """
    textDimension :: String -> BackendProgram RectSize
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(textSize(s).__fmap__)(lambda size: (size.textSizeWidth, size.textSizeHeight))  #283 (line in Coconut source)


# Points:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDimension)  #279 (line in Coconut source)


class _coconut_union_PointShape(_coconut.union_base):  #289 (line in Coconut source)
    """
    data PointShape
        = PointShapeCircle
        | PointShapePolygon Int Bool
        | PointShapePlus
        | PointShapeCross
        | PointShapeStar
        | PointShapeArrowHead Double
        | PointShapeEllipse Double Double
    -- a polygon's number of corners, and whether the first is at the top; an
    --  arrow head's angle; or an ellipse's ratio of its axes, and its angle
    """  #301 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    if TYPE_CHECKING:  #289 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PointShapeCircle], _coconut.typing.Type[PointShapePolygon], _coconut.typing.Type[PointShapePlus], _coconut.typing.Type[PointShapeCross], _coconut.typing.Type[PointShapeStar], _coconut.typing.Type[PointShapeArrowHead], _coconut.typing.Type[PointShapeEllipse]], ...]]'  #289 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PointShape]]'  #289 (line in Coconut source)
    else:  #289 (line in Coconut source)
        _coconut_union_variants = ('PointShapeCircle', 'PointShapePolygon', 'PointShapePlus', 'PointShapeCross', 'PointShapeStar', 'PointShapeArrowHead', 'PointShapeEllipse')  #289 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PointShape'))(_coconut_union_PointShape)  #289 (line in Coconut source)
class PointShapeCircle(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCircle", ()), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

class PointShapePolygon(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapePolygon", [("sides", 'int'), ("upright", 'bool')]), _coconut.union_variant):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ('sides', 'upright')  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        sides: int  #303 (line in Coconut source)
        upright: bool  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sides, upright,) = _coconut.data_field_getters(2)  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sides', 'upright'))  #303 (line in Coconut source)
class PointShapePlus(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapePlus", ()), _coconut.union_variant):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ()  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)

class PointShapeCross(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCross", ()), _coconut.union_variant):  #305 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ()  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)

class PointShapeStar(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeStar", ()), _coconut.union_variant):  #306 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ()  #306 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)

class PointShapeArrowHead(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapeArrowHead", [("angle", 'float')]), _coconut.union_variant):  #307 (line in Coconut source)
    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ('angle',)  #307 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        angle: float  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angle,) = _coconut.data_field_getters(1)  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angle',))  #307 (line in Coconut source)
class PointShapeEllipse(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapeEllipse", [("ratio", 'float'), ("angle", 'float')]), _coconut.union_variant):  #308 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('ratio', 'angle')  #308 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        ratio: float  #308 (line in Coconut source)
        angle: float  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ratio, angle,) = _coconut.data_field_getters(2)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ratio', 'angle'))  #308 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    PointShape = PointShapeCircle | PointShapePolygon | PointShapePlus | PointShapeCross | PointShapeStar | PointShapeArrowHead | PointShapeEllipse  #289 (line in Coconut source)
else:  #289 (line in Coconut source)
    _coconut_union_PointShape.__union_variants__ = (PointShapeCircle, PointShapePolygon, PointShapePlus, PointShapeCross, PointShapeStar, PointShapeArrowHead, PointShapeEllipse)  #289 (line in Coconut source)
    _coconut_union_PointShape.__union__ = _coconut_union_PointShape  #289 (line in Coconut source)
    PointShape = _coconut_union_PointShape  #289 (line in Coconut source)

class PointStyle(_coconut.typing.NamedTuple("PointStyle", [("color", 'AnyColour'), ("border_color", 'AnyColour'), ("border_width", 'float'), ("radius", 'float'), ("shape", 'PointShape')])):  #311 (line in Coconut source)
    """
    data PointStyle = PointStyle {_point_color, _point_border_color, _point_border_width, _point_radius, _point_shape}
    """  #320 (line in Coconut source)


#: point_color :: Lens' PointStyle (AlphaColour Double)
    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('color', 'border_color', 'border_width', 'radius', 'shape')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        color: AnyColour  #311 (line in Coconut source)
        border_color: AnyColour  #311 (line in Coconut source)
        border_width: float  #311 (line in Coconut source)
        radius: float  #311 (line in Coconut source)
        shape: PointShape  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, border_color, border_width, radius, shape,) = _coconut.data_field_getters(5)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    def __new__(cls,  #311 (line in Coconut source)
        color: AnyColour=black,  #312 (line in Coconut source)
        border_color: AnyColour=transparent,  #313 (line in Coconut source)
        border_width: float=0.0,  #314 (line in Coconut source)
        radius: float=1.0,  #315 (line in Coconut source)
        shape: PointShape=PointShapeCircle()):  #316 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (color, border_color, border_width, radius, shape))  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #311 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0], "border_color": __new__.__defaults__[1], "border_width": __new__.__defaults__[2], "radius": __new__.__defaults__[3], "shape": __new__.__defaults__[4]}  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'border_color', 'border_width', 'radius', 'shape'))  #311 (line in Coconut source)

point_color: Lens = field("color")  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)
#: point_border_color :: Lens' PointStyle (AlphaColour Double)
point_border_color: Lens = field("border_color")  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)
#: point_border_width :: Lens' PointStyle Double
point_border_width: Lens = field("border_width")  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)
#: point_radius :: Lens' PointStyle Double
point_radius: Lens = field("radius")  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)
#: point_shape :: Lens' PointStyle PointShape
point_shape: Lens = field("shape")  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def withPointStyle(style: PointStyle, program: BackendProgram[_coconut_typevar_A_6]) -> BackendProgram[_coconut_typevar_A_6]:  #335 (line in Coconut source)
    """
    withPointStyle :: PointStyle -> BackendProgram a -> BackendProgram a
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(  #339 (line in Coconut source)
        LineStyle(style.border_width, style.border_color, join=LineJoinMiter()),  #340 (line in Coconut source)
        withFillStyle(FillStyle(style.color), program))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPointStyle)  #335 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def drawPoint(style: PointStyle, p: Point) -> BackendProgram[Unit]:  #345 (line in Coconut source)
    """
    drawPoint :: PointStyle -> Point -> BackendProgram ()
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(withPointStyle)(style, _shape(style.shape, style, p))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawPoint)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _painted(style: PointStyle, path: Path) -> BackendProgram[Unit]:  #352 (line in Coconut source)
    """Fills a path and draws its outline, if they'd be seen."""  #353 (line in Coconut source)
    if style.border_width <= 0 or style.border_color == transparent:  #355 (line in Coconut source)
        return _coconut_tail_call_of(fillPath)(path)  #355 (line in Coconut source)
    if style.color == transparent:  #356 (line in Coconut source)
        return _coconut_tail_call_of(strokePath)(path)  #356 (line in Coconut source)
    return _coconut_tail_call_of(fillPath(path).__bind__)(lambda _: strokePath(path))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #352 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def _strokes(r: float, p: Point, ends: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> BackendProgram[Unit]:  #361 (line in Coconut source)
    """Lines through p, to a point on a unit circle and to the one across from it."""  #362 (line in Coconut source)
    return _coconut_tail_call_of(strokePath)(Path(tuple(  #363 (line in Coconut source)
        (step for x, y in ends  #364 (line in Coconut source)
        for step in (MoveTo(Point(p.x + r * x, p.y + r * y)), LineTo(Point(p.x - r * x, p.y - r * y)))))))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strokes)  #361 (line in Coconut source)


_plus = [(1, 0), (0, -1)]  #369 (line in Coconut source)
_cross = [(math.sqrt(0.5), math.sqrt(0.5)), (math.sqrt(0.5), -math.sqrt(0.5))]  #370 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _shape(shape: PointShape, style: PointStyle, p: Point) -> BackendProgram[Unit]:  #373 (line in Coconut source)

        if _coconut.isinstance(shape, PointShapeCircle):  #375 (line in Coconut source)
            return _painted(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #376 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePolygon):  #377 (line in Coconut source)
            sides = shape.sides  #377 (line in Coconut source)
            upright = shape.upright  #377 (line in Coconut source)
            angles = [(i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #378 (line in Coconut source)
            corners = [Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a)) for a in angles]  #379 (line in Coconut source)
            return _painted(style, polyline(corners).__mappend__(close))  #380 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePlus):  #381 (line in Coconut source)
            return _strokes(style.radius, p, _plus)  #381 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCross):  #382 (line in Coconut source)
            return _strokes(style.radius, p, _cross)  #382 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeStar):  #383 (line in Coconut source)
            return _strokes(style.radius, p, _plus + _cross)  #383 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeArrowHead):  #384 (line in Coconut source)
            _coconut_case_angle_0 = shape.angle  #384 (line in Coconut source)
            return withTranslation(  #384 (line in Coconut source)
                p, withRotation(_coconut_case_angle_0 + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #385 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeEllipse):  #387 (line in Coconut source)
            ratio = shape.ratio  #387 (line in Coconut source)
            _coconut_case_angle_1 = shape.angle  #387 (line in Coconut source)
            return withTranslation(  #387 (line in Coconut source)
                p, withRotation(_coconut_case_angle_1, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #388 (line in Coconut source)


# Styles:


#: defaultColorSeq :: [AlphaColour Double]
#: -- the colors of a chart's series, which are chosen to be told apart by
#: --  anyone who's color-blind as well (Haskell's are blue, red, green, …)
        raise _coconut.NotImplementedError  #373 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(shape: PointShape, style: PointStyle, p: Point) -> None:  #373 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCircle) or _coconut.isinstance(shape, PointShapePolygon) or _coconut.isinstance(shape, PointShapePlus) or _coconut.isinstance(shape, PointShapeCross) or _coconut.isinstance(shape, PointShapeStar) or _coconut.isinstance(shape, PointShapeArrowHead) or _coconut.isinstance(shape, PointShapeEllipse):  #373 (line in Coconut source)
            pass  #373 (line in Coconut source)
        else:  #373 (line in Coconut source)
            _coconut.match_must_be_total(shape)  #373 (line in Coconut source)

else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('1 shape, style, p', {"shape": 'PointShape', "style": 'PointStyle', "p": 'Point', "return": 'BackendProgram[Unit]'})  #374 (line in Coconut source)
    def _shape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #373 (line in Coconut source)
        if not _coconut_match_check_5:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #375 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, PointShapeCircle):  #375 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is PointShapeCircle and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, PointShapeCircle, 'PointShapeCircle', 0)  #375 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_44  #375 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_45  #375 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)
                style = _coconut_match_set_name_style  #375 (line in Coconut source)
                p = _coconut_match_set_name_p  #375 (line in Coconut source)

                return _coconut_tail_call_of(_painted)(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #376 (line in Coconut source)

        if not _coconut_match_check_5:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #377 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, PointShapePolygon):  #377 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is PointShapePolygon and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, PointShapePolygon, 'PointShapePolygon', 2)  #377 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_48  #377 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_49  #377 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_sides = _coconut_match_temp_50[0]  #377 (line in Coconut source)
                        _coconut_match_set_name_upright = _coconut_match_temp_50[1]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_5 = True  #377 (line in Coconut source)
            if _coconut_match_check_5:  #377 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #377 (line in Coconut source)
                upright = _coconut_match_set_name_upright  #377 (line in Coconut source)
                style = _coconut_match_set_name_style  #377 (line in Coconut source)
                p = _coconut_match_set_name_p  #377 (line in Coconut source)

                angles = [(i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #378 (line in Coconut source)
                corners = [Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a)) for a in angles]  #379 (line in Coconut source)
                return _coconut_tail_call_of(_painted)(style, polyline(corners).__mappend__(close))  #380 (line in Coconut source)

        if not _coconut_match_check_5:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #381 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, PointShapePlus):  #381 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is PointShapePlus and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, PointShapePlus, 'PointShapePlus', 0)  #381 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_52  #381 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_53  #381 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_5 = True  #381 (line in Coconut source)
            if _coconut_match_check_5:  #381 (line in Coconut source)
                style = _coconut_match_set_name_style  #381 (line in Coconut source)
                p = _coconut_match_set_name_p  #381 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus)  #381 (line in Coconut source)

        if not _coconut_match_check_5:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #382 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, PointShapeCross):  #382 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is PointShapeCross and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, PointShapeCross, 'PointShapeCross', 0)  #382 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_56  #382 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_57  #382 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_5 = True  #382 (line in Coconut source)
            if _coconut_match_check_5:  #382 (line in Coconut source)
                style = _coconut_match_set_name_style  #382 (line in Coconut source)
                p = _coconut_match_set_name_p  #382 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _cross)  #382 (line in Coconut source)

        if not _coconut_match_check_5:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #383 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #383 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, PointShapeStar):  #383 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is PointShapeStar and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, PointShapeStar, 'PointShapeStar', 0)  #383 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_60  #383 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_61  #383 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_5 = True  #383 (line in Coconut source)
            if _coconut_match_check_5:  #383 (line in Coconut source)
                style = _coconut_match_set_name_style  #383 (line in Coconut source)
                p = _coconut_match_set_name_p  #383 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus + _cross)  #383 (line in Coconut source)

        if not _coconut_match_check_5:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #384 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, PointShapeArrowHead):  #384 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is PointShapeArrowHead and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, PointShapeArrowHead, 'PointShapeArrowHead', 1)  #384 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_64  #384 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_65  #384 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_66[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_5 = True  #384 (line in Coconut source)
            if _coconut_match_check_5:  #384 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #384 (line in Coconut source)
                style = _coconut_match_set_name_style  #384 (line in Coconut source)
                p = _coconut_match_set_name_p  #384 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #384 (line in Coconut source)
                    p, withRotation(angle + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #385 (line in Coconut source)

        if not _coconut_match_check_5:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #387 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, PointShapeEllipse):  #387 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is PointShapeEllipse and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, PointShapeEllipse, 'PointShapeEllipse', 2)  #387 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_68  #387 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_69  #387 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_70[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_70[1]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_5 = True  #387 (line in Coconut source)
            if _coconut_match_check_5:  #387 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #387 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #387 (line in Coconut source)
                style = _coconut_match_set_name_style  #387 (line in Coconut source)
                p = _coconut_match_set_name_p  #387 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #387 (line in Coconut source)
                    p, withRotation(angle, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #388 (line in Coconut source)









        if _coconut_match_check_5 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shape:', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




defaultColorSeq: _coconut.typing.Iterable[Colour] = cycle(map(sRGB24read, (  #398 (line in Coconut source)
    "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647")))  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def solidLine(width: float, color: AnyColour) -> LineStyle:  #403 (line in Coconut source)
    """
    solidLine :: Double -> AlphaColour Double -> LineStyle
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, (), LineCapButt(), LineJoinMiter())  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidLine)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def dashedLine(width: float, dashes: _coconut.typing.Sequence[float], color: AnyColour) -> LineStyle:  #410 (line in Coconut source)
    """
    dashedLine :: Double -> [Double] -> AlphaColour Double -> LineStyle
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, dashes, LineCapButt(), LineJoinMiter())  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedLine)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def solidFillStyle(color: AnyColour) -> FillStyle:  #417 (line in Coconut source)
    """
    solidFillStyle :: AlphaColour Double -> FillStyle
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(FillStyle)(color)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidFillStyle)  #417 (line in Coconut source)


def filledCircles(radius: float, color: AnyColour) -> PointStyle:  #424 (line in Coconut source)
    """
    filledCircles :: Double -> AlphaColour Double -> PointStyle
    """  #427 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapeCircle())  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledCircles)  #424 (line in Coconut source)


def hollowCircles(radius: float, width: float, color: AnyColour) -> PointStyle:  #431 (line in Coconut source)
    """
    hollowCircles :: Double -> Double -> AlphaColour Double -> PointStyle
    -- with lines of some width
    """  #435 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCircle())  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowCircles)  #431 (line in Coconut source)


def hollowPolygon(radius: float, width: float, sides: int, upright: bool, color: AnyColour) -> PointStyle:  #439 (line in Coconut source)
    """
    hollowPolygon :: Double -> Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #442 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePolygon(sides, upright))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowPolygon)  #439 (line in Coconut source)


def filledPolygon(radius: float, sides: int, upright: bool, color: AnyColour) -> PointStyle:  #446 (line in Coconut source)
    """
    filledPolygon :: Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #449 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapePolygon(sides, upright))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledPolygon)  #446 (line in Coconut source)


def plusses(radius: float, width: float, color: AnyColour) -> PointStyle:  #453 (line in Coconut source)
    """
    plusses :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #456 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePlus())  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusses)  #453 (line in Coconut source)


def exes(radius: float, width: float, color: AnyColour) -> PointStyle:  #460 (line in Coconut source)
    """
    exes :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #463 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCross())  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exes)  #460 (line in Coconut source)


def stars(radius: float, width: float, color: AnyColour) -> PointStyle:  #467 (line in Coconut source)
    """
    stars :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #470 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeStar())  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #467 (line in Coconut source)


def arrows(radius: float, angle: float, width: float, color: AnyColour) -> PointStyle:  #474 (line in Coconut source)
    """
    arrows :: Double -> Double -> Double -> AlphaColour Double -> PointStyle
    -- which, unlike in Haskell, are filled with their color
    """  #478 (line in Coconut source)
    return PointStyle(color, transparent, width, radius, PointShapeArrowHead(angle))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrows)  #474 (line in Coconut source)


__all__ = [  #482 (line in Coconut source)
    "withRotation",  #483 (line in Coconut source)
    "withTranslation",  #484 (line in Coconut source)
    "withScale",  #485 (line in Coconut source)
    "withScaleX",  #486 (line in Coconut source)
    "withScaleY",  #487 (line in Coconut source)
    "withDefaultStyle",  #488 (line in Coconut source)
    "alignPath",  #489 (line in Coconut source)
    "alignStrokePath",  #490 (line in Coconut source)
    "alignFillPath",  #491 (line in Coconut source)
    "alignStrokePoints",  #492 (line in Coconut source)
    "alignFillPoints",  #493 (line in Coconut source)
    "alignStrokePoint",  #494 (line in Coconut source)
    "alignFillPoint",  #495 (line in Coconut source)
    "strokePointPath",  #496 (line in Coconut source)
    "fillPointPath",  #497 (line in Coconut source)
    "drawTextA",  #498 (line in Coconut source)
    "drawTextR",  #499 (line in Coconut source)
    "drawTextsR",  #500 (line in Coconut source)
    "textDrawRect",  #501 (line in Coconut source)
    "textDimension",  #502 (line in Coconut source)
    "PointShape",  #503 (line in Coconut source)
    "PointShapeCircle",  #504 (line in Coconut source)
    "PointShapePolygon",  #505 (line in Coconut source)
    "PointShapePlus",  #506 (line in Coconut source)
    "PointShapeCross",  #507 (line in Coconut source)
    "PointShapeStar",  #508 (line in Coconut source)
    "PointShapeArrowHead",  #509 (line in Coconut source)
    "PointShapeEllipse",  #510 (line in Coconut source)
    "PointStyle",  #511 (line in Coconut source)
    "point_color",  #512 (line in Coconut source)
    "point_border_color",  #513 (line in Coconut source)
    "point_border_width",  #514 (line in Coconut source)
    "point_radius",  #515 (line in Coconut source)
    "point_shape",  #516 (line in Coconut source)
    "withPointStyle",  #517 (line in Coconut source)
    "drawPoint",  #518 (line in Coconut source)
    "defaultColorSeq",  #519 (line in Coconut source)
    "solidLine",  #520 (line in Coconut source)
    "dashedLine",  #521 (line in Coconut source)
    "solidFillStyle",  #522 (line in Coconut source)
    "filledCircles",  #523 (line in Coconut source)
    "hollowCircles",  #524 (line in Coconut source)
    "hollowPolygon",  #525 (line in Coconut source)
    "filledPolygon",  #526 (line in Coconut source)
    "plusses",  #527 (line in Coconut source)
    "exes",  #528 (line in Coconut source)
    "stars",  #529 (line in Coconut source)
    "arrows"]  #530 (line in Coconut source)
