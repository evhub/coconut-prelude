#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x34a42a9d

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
    return _coconut_tail_call_of(withLineStyle)(  #115 (line in Coconut source)
        LineStyle(), withFillStyle(FillStyle(), withFontStyle(FontStyle(), program)))  #116 (line in Coconut source)


# Alignment:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefaultStyle)  #111 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def alignPath(func: _coconut.typing.Callable[[Point], Point], path: Path) -> Path:  #123 (line in Coconut source)
    """
    alignPath :: (Point -> Point) -> Path -> Path
    """  #126 (line in Coconut source)

    if TYPE_CHECKING:  #128 (line in Coconut source)
        @_coconut_tco  #128 (line in Coconut source)
        def aligned(step: PathStep) -> PathStep:  #128 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #128 (line in Coconut source)
                if _coconut.isinstance(step, _coconut.unhandled_data_type(MoveTo, 1)[0] or MoveTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(LineTo, 1)[0] or LineTo) or _coconut.isinstance(step, _coconut.unhandled_data_type(Arc, 4)[0] or Arc) or _coconut.isinstance(step, _coconut.unhandled_data_type(ArcNeg, 4)[0] or ArcNeg) or _coconut.isinstance(step, _coconut.unhandled_data_type(Close, 0)[0] or Close):  #128 (line in Coconut source)
                    pass  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut.match_must_be_total(step)  #128 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #133 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Close, 'Close', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
            if _coconut.isinstance(step, MoveTo):  #130 (line in Coconut source)
                _coconut_case_p_0 = _coconut.fields_of(MoveTo)(step)[0]  #130 (line in Coconut source)
                return MoveTo(func(_coconut_case_p_0))  #130 (line in Coconut source)
            if _coconut.isinstance(step, LineTo):  #131 (line in Coconut source)
                _coconut_case_p_1 = _coconut.fields_of(LineTo)(step)[0]  #131 (line in Coconut source)
                return LineTo(func(_coconut_case_p_1))  #131 (line in Coconut source)
            if _coconut.isinstance(step, Arc):  #132 (line in Coconut source)
                _coconut_case_c_0 = _coconut.fields_of(Arc)(step)[0]  #132 (line in Coconut source)
                _coconut_case_r_0 = _coconut.fields_of(Arc)(step)[1]  #132 (line in Coconut source)
                _coconut_case_start_0 = _coconut.fields_of(Arc)(step)[2]  #132 (line in Coconut source)
                _coconut_case_end_0 = _coconut.fields_of(Arc)(step)[3]  #132 (line in Coconut source)
                return Arc(func(_coconut_case_c_0), _coconut_case_r_0, _coconut_case_start_0, _coconut_case_end_0)  #132 (line in Coconut source)
            if _coconut.isinstance(step, ArcNeg):  #133 (line in Coconut source)
                _coconut_case_c_1 = _coconut.fields_of(ArcNeg)(step)[0]  #133 (line in Coconut source)
                _coconut_case_r_1 = _coconut.fields_of(ArcNeg)(step)[1]  #133 (line in Coconut source)
                _coconut_case_start_1 = _coconut.fields_of(ArcNeg)(step)[2]  #133 (line in Coconut source)
                _coconut_case_end_1 = _coconut.fields_of(ArcNeg)(step)[3]  #133 (line in Coconut source)
                return ArcNeg(func(_coconut_case_c_1), _coconut_case_r_1, _coconut_case_start_1, _coconut_case_end_1)  #133 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Close, _coconut.typing.cast(Close, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
            if _coconut.is_instance(step, _coconut_case_instance_0):  #134 (line in Coconut source)
                return Close()  #134 (line in Coconut source)

            raise _coconut.NotImplementedError  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        @_coconut_tco  #128 (line in Coconut source)
        @_coconut_match_params('1 step', {"step": 'PathStep', "return": 'PathStep'}, closure={"PathStep": lambda: PathStep})  #129 (line in Coconut source)
        def aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, MoveTo):  #130 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    p = _coconut_match_set_name_p  #130 (line in Coconut source)

                    return _coconut_tail_call_of(MoveTo)(func(p))  #130 (line in Coconut source)

            if not _coconut_match_check_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, LineTo):  #131 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_3[0]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    p = _coconut_match_set_name_p  #131 (line in Coconut source)

                    return _coconut_tail_call_of(LineTo)(func(p))  #131 (line in Coconut source)

            if not _coconut_match_check_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Arc):  #132 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #132 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_5[1]  #132 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_5[2]  #132 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_5[3]  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    c = _coconut_match_set_name_c  #132 (line in Coconut source)
                    r = _coconut_match_set_name_r  #132 (line in Coconut source)
                    start = _coconut_match_set_name_start  #132 (line in Coconut source)
                    end = _coconut_match_set_name_end  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Arc)(func(c), r, start, end)  #132 (line in Coconut source)

            if not _coconut_match_check_0:  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ArcNeg):  #133 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_7[1]  #133 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_7[2]  #133 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_7[3]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    c = _coconut_match_set_name_c  #133 (line in Coconut source)
                    r = _coconut_match_set_name_r  #133 (line in Coconut source)
                    start = _coconut_match_set_name_start  #133 (line in Coconut source)
                    end = _coconut_match_set_name_end  #133 (line in Coconut source)

                    return _coconut_tail_call_of(ArcNeg)(func(c), r, start, end)  #133 (line in Coconut source)

            if not _coconut_match_check_0:  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Close):  #134 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Close, 'Close', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_0 = True  #134 (line in Coconut source)
                if _coconut_match_check_0:  #134 (line in Coconut source)

                    return _coconut_tail_call_of(Close)()  #134 (line in Coconut source)


            if _coconut_match_check_0 is False:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def aligned:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




    return _coconut_tail_call_of(Path)(tuple(map(aligned, path.steps)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignPath)  #123 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def alignStrokePath(path: Path) -> BackendProgram[Path]:  #139 (line in Coconut source)
    """
    alignStrokePath :: Path -> BackendProgram Path
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: alignPath(func, path))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePath)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def alignFillPath(path: Path) -> BackendProgram[Path]:  #146 (line in Coconut source)
    """
    alignFillPath :: Path -> BackendProgram Path
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: alignPath(func, path))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPath)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def alignStrokePoints(points: _coconut.typing.Iterable[Point]) -> BackendProgram[_coconut.typing.Sequence[Point]]:  #153 (line in Coconut source)
    """
    alignStrokePoints :: [Point] -> BackendProgram [Point]
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: [func(p) for p in points])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePoints)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def alignFillPoints(points: _coconut.typing.Iterable[Point]) -> BackendProgram[_coconut.typing.Sequence[Point]]:  #160 (line in Coconut source)
    """
    alignFillPoints :: [Point] -> BackendProgram [Point]
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: [func(p) for p in points])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPoints)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def alignStrokePoint(p: Point) -> BackendProgram[Point]:  #167 (line in Coconut source)
    """
    alignStrokePoint :: Point -> BackendProgram Point
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(getPointAlignFn.__fmap__)(lambda func: func(p))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignStrokePoint)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def alignFillPoint(p: Point) -> BackendProgram[Point]:  #174 (line in Coconut source)
    """
    alignFillPoint :: Point -> BackendProgram Point
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(getCoordAlignFn.__fmap__)(lambda func: func(p))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFillPoint)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def strokePointPath(points: _coconut.typing.Iterable[Point]) -> BackendProgram[Unit]:  #181 (line in Coconut source)
    """
    strokePointPath :: [Point] -> BackendProgram ()
    -- draws lines from each point to the next
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(strokePath)(polyline(points))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokePointPath)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def fillPointPath(points: _coconut.typing.Iterable[Point]) -> BackendProgram[Unit]:  #189 (line in Coconut source)
    """
    fillPointPath :: [Point] -> BackendProgram ()
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(fillPath)(polyline(points))  #193 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillPointPath)  #189 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def drawTextA(  #199 (line in Coconut source)
    hta: HTextAnchor,  #200 (line in Coconut source)
    vta: VTextAnchor,  #201 (line in Coconut source)
    p: Point,  #202 (line in Coconut source)
    s: str  #203 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #204 (line in Coconut source)
    """
    drawTextA :: HTextAnchor -> VTextAnchor -> Point -> String -> BackendProgram ()
    -- draws text that has some part of it at a point
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(drawTextR)(hta, vta, 0, p, s)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextA)  #199 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def drawTextR(  #212 (line in Coconut source)
    hta: HTextAnchor,  #213 (line in Coconut source)
    vta: VTextAnchor,  #214 (line in Coconut source)
    angle: float,  #215 (line in Coconut source)
    p: Point,  #216 (line in Coconut source)
    s: str  #217 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #218 (line in Coconut source)
    """
    drawTextR :: HTextAnchor -> VTextAnchor -> Double -> Point -> String -> BackendProgram ()
    -- with an angle in degrees
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(withTranslation)(p, withRotation(math.radians(angle), textSize(s).__bind__(lambda size: drawText(  #223 (line in Coconut source)
        Point(_adjust_x(hta, size), _adjust_y(vta, size)), s))))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextR)  #212 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def drawTextsR(  #228 (line in Coconut source)
    hta: HTextAnchor,  #229 (line in Coconut source)
    vta: VTextAnchor,  #230 (line in Coconut source)
    angle: float,  #231 (line in Coconut source)
    p: Point,  #232 (line in Coconut source)
    s: str  #233 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #234 (line in Coconut source)
    """
    drawTextsR :: HTextAnchor -> VTextAnchor -> Double -> Point -> String -> BackendProgram ()
    -- draws any number of lines of text
    """  #238 (line in Coconut source)
    lines = s.splitlines()  #239 (line in Coconut source)

    @do  #241 (line in Coconut source)
    async def drawn() -> BackendProgram[Unit]:  #242 (line in Coconut source)
        sizes: _coconut.typing.Sequence[TextSize] = await mapM(textSize, lines)  #243 (line in Coconut source)
        tallest = max((size.textSizeYBearing for size in sizes))  #244 (line in Coconut source)
        first = _first_line(vta, sizes[0], tallest * (len(lines) + (len(lines) - 1) / 2))  #245 (line in Coconut source)
# (with half a line in between lines)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, line: ([(drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #248 (line in Coconut source)
        else:  #247 (line in Coconut source)
            @_coconut_tco  #247 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, line')  #247 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
                _coconut_match_check_1 = False  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #247 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #247 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_sentinel  #247 (line in Coconut source)
                    i = _coconut_sentinel  #247 (line in Coconut source)
                    size = _coconut_sentinel  #247 (line in Coconut source)
                    line = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #247 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #247 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #247 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_10[0]  #247 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_10[1]  #247 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_11  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_1 = True  #247 (line in Coconut source)
                if _coconut_match_check_1:  #247 (line in Coconut source)
                    i = _coconut_match_set_name_i  #247 (line in Coconut source)
                    size = _coconut_match_set_name_size  #247 (line in Coconut source)
                    line = _coconut_match_set_name_line  #247 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #247 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((i, size), line) => drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)
                if _coconut_match_check_1 is False:  #247 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((i, size), line) => drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)),', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
                return _coconut_tail_call_of(drawText)(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)  #248 (line in Coconut source)

        return zipWithM_(  #247 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, line: ([(drawText(Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #248 (line in Coconut source)
            enumerate(sizes),  #249 (line in Coconut source)
            lines)  #250 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"BackendProgram": lambda: BackendProgram, "Unit": lambda: Unit})  #241 (line in Coconut source)


    if not lines:  #254 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #254 (line in Coconut source)
    if len(lines) == 1:  #255 (line in Coconut source)
        return _coconut_tail_call_of(drawTextR)(hta, vta, angle, p, lines[0])  #255 (line in Coconut source)
    return _coconut_tail_call_of(withTranslation)(p, withRotation(math.radians(angle), drawn()))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextsR)  #228 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    def _first_line(vta: VTextAnchor, size: TextSize, height: float) -> float:  #260 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #260 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #260 (line in Coconut source)
            if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine):  #260 (line in Coconut source)
                pass  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(vta)  #260 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_1):  #263 (line in Coconut source)
            return size.textSizeAscent  #263 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_2):  #264 (line in Coconut source)
            return size.textSizeYBearing - height / 2  #264 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #265 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_3):  #266 (line in Coconut source)
            return (size.textSizeYBearing - height - size.textSizeDescent)  #266 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_4):  #268 (line in Coconut source)
            return 0  #268 (line in Coconut source)


        raise _coconut.NotImplementedError  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_match_params('1 vta, size, height', {"vta": 'VTextAnchor', "size": 'TextSize', "height": 'float', "return": 'float'})  #260 (line in Coconut source)
    def _first_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #260 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_2:  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("size" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VTA_Top):  #263 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_2 = True  #263 (line in Coconut source)
            if _coconut_match_check_2:  #263 (line in Coconut source)
                size = _coconut_match_set_name_size  #263 (line in Coconut source)

                return size.textSizeAscent  #263 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #264 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTA_Centre):  #264 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #264 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_16  #264 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)
                size = _coconut_match_set_name_size  #264 (line in Coconut source)
                height = _coconut_match_set_name_height  #264 (line in Coconut source)

                return size.textSizeYBearing - height / 2  #264 (line in Coconut source)

        if not _coconut_match_check_2:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #265 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, VTA_Bottom):  #265 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_19  #265 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_20  #265 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_2 = True  #265 (line in Coconut source)
            if _coconut_match_check_2:  #265 (line in Coconut source)
                size = _coconut_match_set_name_size  #265 (line in Coconut source)
                height = _coconut_match_set_name_height  #265 (line in Coconut source)

                return (size.textSizeYBearing - height - size.textSizeDescent)  #266 (line in Coconut source)

        if not _coconut_match_check_2:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3:  #268 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, VTA_BaseLine):  #268 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_2 = True  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)

                return 0  #268 (line in Coconut source)



        if _coconut_match_check_2 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_line:', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




if TYPE_CHECKING:  #271 (line in Coconut source)
    def _adjust_x(hta: HTextAnchor, size: TextSize) -> float:  #271 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #271 (line in Coconut source)
            if _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Left, 0)[0] or HTA_Left) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Centre, 0)[0] or HTA_Centre) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Right, 0)[0] or HTA_Right):  #271 (line in Coconut source)
                pass  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(hta)  #271 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(HTA_Left, _coconut.typing.cast(HTA_Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #273 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_5):  #273 (line in Coconut source)
            return 0  #273 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(HTA_Centre, _coconut.typing.cast(HTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #274 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_6):  #274 (line in Coconut source)
            return -size.textSizeWidth / 2  #274 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(HTA_Right, _coconut.typing.cast(HTA_Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_7):  #275 (line in Coconut source)
            return -size.textSizeWidth  #275 (line in Coconut source)


        raise _coconut.NotImplementedError  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_match_params('1 hta, size', {"hta": 'HTextAnchor', "size": 'TextSize', "return": 'float'})  #271 (line in Coconut source)
    def _adjust_x(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_3:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, HTA_Left):  #273 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_3 = True  #273 (line in Coconut source)
            if _coconut_match_check_3:  #273 (line in Coconut source)

                return 0  #273 (line in Coconut source)

        if not _coconut_match_check_3:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, HTA_Centre):  #274 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_27  #274 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_3 = True  #274 (line in Coconut source)
            if _coconut_match_check_3:  #274 (line in Coconut source)
                size = _coconut_match_set_name_size  #274 (line in Coconut source)

                return -size.textSizeWidth / 2  #274 (line in Coconut source)

        if not _coconut_match_check_3:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, HTA_Right):  #275 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_30  #275 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_3 = True  #275 (line in Coconut source)
            if _coconut_match_check_3:  #275 (line in Coconut source)
                size = _coconut_match_set_name_size  #275 (line in Coconut source)

                return -size.textSizeWidth  #275 (line in Coconut source)



        if _coconut_match_check_3 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_x:', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




if TYPE_CHECKING:  #278 (line in Coconut source)
    def _adjust_y(vta: VTextAnchor, size: TextSize) -> float:  #278 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #278 (line in Coconut source)
            if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom):  #278 (line in Coconut source)
                pass  #278 (line in Coconut source)
            else:  #278 (line in Coconut source)
                _coconut.match_must_be_total(vta)  #278 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #283 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #280 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_8):  #280 (line in Coconut source)
            return size.textSizeAscent  #280 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #281 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_9):  #281 (line in Coconut source)
            return size.textSizeYBearing / 2  #281 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #282 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_10):  #282 (line in Coconut source)
            return 0  #282 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #283 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_11):  #283 (line in Coconut source)
            return -size.textSizeDescent  #283 (line in Coconut source)


        raise _coconut.NotImplementedError  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    @_coconut_match_params('1 vta, size', {"vta": 'VTextAnchor', "size": 'TextSize', "return": 'float'})  #278 (line in Coconut source)
    def _adjust_y(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #278 (line in Coconut source)
        if not _coconut_match_check_4:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, VTA_Top):  #280 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_33  #280 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_4 = True  #280 (line in Coconut source)
            if _coconut_match_check_4:  #280 (line in Coconut source)
                size = _coconut_match_set_name_size  #280 (line in Coconut source)

                return size.textSizeAscent  #280 (line in Coconut source)

        if not _coconut_match_check_4:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, VTA_Centre):  #281 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_36  #281 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_4 = True  #281 (line in Coconut source)
            if _coconut_match_check_4:  #281 (line in Coconut source)
                size = _coconut_match_set_name_size  #281 (line in Coconut source)

                return size.textSizeYBearing / 2  #281 (line in Coconut source)

        if not _coconut_match_check_4:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2:  #282 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, VTA_BaseLine):  #282 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_4 = True  #282 (line in Coconut source)
            if _coconut_match_check_4:  #282 (line in Coconut source)

                return 0  #282 (line in Coconut source)

        if not _coconut_match_check_4:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, VTA_Bottom):  #283 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_41  #283 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_4 = True  #283 (line in Coconut source)
            if _coconut_match_check_4:  #283 (line in Coconut source)
                size = _coconut_match_set_name_size  #283 (line in Coconut source)

                return -size.textSizeDescent  #283 (line in Coconut source)



        if _coconut_match_check_4 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_y:', _coconut_match_args, _coconut_match_kwargs)  #278 (line in Coconut source)




@_coconut_tco  #286 (line in Coconut source)
def textDrawRect(  #286 (line in Coconut source)
    hta: HTextAnchor,  #287 (line in Coconut source)
    vta: VTextAnchor,  #288 (line in Coconut source)
    p: Point,  #289 (line in Coconut source)
    s: str  #290 (line in Coconut source)
    ) -> BackendProgram[Rect]:  #291 (line in Coconut source)
    """
    textDrawRect :: HTextAnchor -> VTextAnchor -> Point -> String -> BackendProgram Rect
    -- where drawTextA would draw
    """  #295 (line in Coconut source)

    @_coconut_tco  #297 (line in Coconut source)
    def rect(size: TextSize) -> Rect:  #297 (line in Coconut source)
        left = p.x + _adjust_x(hta, size)  #298 (line in Coconut source)
        bottom = p.y + _adjust_y(vta, size) + size.textSizeDescent  #299 (line in Coconut source)
        return _coconut_tail_call_of(Rect)(  #300 (line in Coconut source)
            Point(left, bottom - size.textSizeHeight),  #301 (line in Coconut source)
            Point(left + size.textSizeWidth, bottom))  #302 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect, None, lambda: {"TextSize": lambda: TextSize, "Rect": lambda: Rect})  #297 (line in Coconut source)


    return _coconut_tail_call_of(textSize(s).__fmap__)(rect)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDrawRect)  #286 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def textDimension(s: str) -> BackendProgram[RectSize]:  #308 (line in Coconut source)
    """
    textDimension :: String -> BackendProgram RectSize
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(textSize(s).__fmap__)(lambda size: (size.textSizeWidth, size.textSizeHeight))  #312 (line in Coconut source)


# Points:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDimension)  #308 (line in Coconut source)


class _coconut_union_PointShape(_coconut.union_base):  #318 (line in Coconut source)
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
    """  #330 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    if TYPE_CHECKING:  #318 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PointShapeCircle], _coconut.typing.Type[PointShapePolygon], _coconut.typing.Type[PointShapePlus], _coconut.typing.Type[PointShapeCross], _coconut.typing.Type[PointShapeStar], _coconut.typing.Type[PointShapeArrowHead], _coconut.typing.Type[PointShapeEllipse]], ...]]'  #318 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PointShape]]'  #318 (line in Coconut source)
    else:  #318 (line in Coconut source)
        _coconut_union_variants = ('PointShapeCircle', 'PointShapePolygon', 'PointShapePlus', 'PointShapeCross', 'PointShapeStar', 'PointShapeArrowHead', 'PointShapeEllipse')  #318 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PointShape'))(_coconut_union_PointShape)  #318 (line in Coconut source)
class PointShapeCircle(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCircle", ()), _coconut.union_variant):  #331 (line in Coconut source)
    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ()  #331 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)

class PointShapePolygon(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapePolygon", [("sides", 'int'), ("upright", 'bool')]), _coconut.union_variant):  #332 (line in Coconut source)
    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ('sides', 'upright')  #332 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        sides: int  #332 (line in Coconut source)
        upright: bool  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sides, upright,) = _coconut.data_field_getters(2)  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sides', 'upright'))  #332 (line in Coconut source)
class PointShapePlus(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapePlus", ()), _coconut.union_variant):  #333 (line in Coconut source)
    __slots__ = ()  #333 (line in Coconut source)
    _coconut_is_data = True  #333 (line in Coconut source)
    __match_args__ = ()  #333 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #333 (line in Coconut source)
    def __eq__(self, other):  #333 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #333 (line in Coconut source)
    def __hash__(self):  #333 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #333 (line in Coconut source)
    if not TYPE_CHECKING:  #333 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #333 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #333 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #333 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #333 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #333 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #333 (line in Coconut source)

class PointShapeCross(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCross", ()), _coconut.union_variant):  #334 (line in Coconut source)
    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ()  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)

class PointShapeStar(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeStar", ()), _coconut.union_variant):  #335 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)

class PointShapeArrowHead(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapeArrowHead", [("angle", 'float')]), _coconut.union_variant):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ('angle',)  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        angle: float  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angle,) = _coconut.data_field_getters(1)  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angle',))  #336 (line in Coconut source)
class PointShapeEllipse(_coconut_union_PointShape, _coconut.typing.NamedTuple("PointShapeEllipse", [("ratio", 'float'), ("angle", 'float')]), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('ratio', 'angle')  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        ratio: float  #337 (line in Coconut source)
        angle: float  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ratio, angle,) = _coconut.data_field_getters(2)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ratio', 'angle'))  #337 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    PointShape = PointShapeCircle | PointShapePolygon | PointShapePlus | PointShapeCross | PointShapeStar | PointShapeArrowHead | PointShapeEllipse  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    _coconut_union_PointShape.__union_variants__ = (PointShapeCircle, PointShapePolygon, PointShapePlus, PointShapeCross, PointShapeStar, PointShapeArrowHead, PointShapeEllipse)  #318 (line in Coconut source)
    _coconut_union_PointShape.__union__ = _coconut_union_PointShape  #318 (line in Coconut source)
    PointShape = _coconut_union_PointShape  #318 (line in Coconut source)

class PointStyle(_coconut.typing.NamedTuple("PointStyle", [("color", 'AnyColour'), ("border_color", 'AnyColour'), ("border_width", 'float'), ("radius", 'float'), ("shape", 'PointShape')])):  #340 (line in Coconut source)
    """
    data PointStyle = PointStyle {_point_color, _point_border_color, _point_border_width, _point_radius, _point_shape}
    """  #349 (line in Coconut source)


#: point_color :: Lens' PointStyle (AlphaColour Double)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ('color', 'border_color', 'border_width', 'radius', 'shape')  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        color: AnyColour  #340 (line in Coconut source)
        border_color: AnyColour  #340 (line in Coconut source)
        border_width: float  #340 (line in Coconut source)
        radius: float  #340 (line in Coconut source)
        shape: PointShape  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, border_color, border_width, radius, shape,) = _coconut.data_field_getters(5)  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)
    def __new__(cls,  #340 (line in Coconut source)
        color: AnyColour=black,  #341 (line in Coconut source)
        border_color: AnyColour=transparent,  #342 (line in Coconut source)
        border_width: float=0.0,  #343 (line in Coconut source)
        radius: float=1.0,  #344 (line in Coconut source)
        shape: PointShape=PointShapeCircle()):  #345 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (color, border_color, border_width, radius, shape))  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #340 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0], "border_color": __new__.__defaults__[1], "border_width": __new__.__defaults__[2], "radius": __new__.__defaults__[3], "shape": __new__.__defaults__[4]}  #340 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'border_color', 'border_width', 'radius', 'shape'))  #340 (line in Coconut source)

point_color: Lens = field("color")  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #353 (line in Coconut source)
#: point_border_color :: Lens' PointStyle (AlphaColour Double)
point_border_color: Lens = field("border_color")  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)
#: point_border_width :: Lens' PointStyle Double
point_border_width: Lens = field("border_width")  #357 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)
#: point_radius :: Lens' PointStyle Double
point_radius: Lens = field("radius")  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)
#: point_shape :: Lens' PointStyle PointShape
point_shape: Lens = field("shape")  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def withPointStyle(  #364 (line in Coconut source)
    style: PointStyle,  #365 (line in Coconut source)
    program: BackendProgram[_coconut_typevar_A_6]  #366 (line in Coconut source)
    ) -> BackendProgram[_coconut_typevar_A_6]:  #367 (line in Coconut source)
    """
    withPointStyle :: PointStyle -> BackendProgram a -> BackendProgram a
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(  #371 (line in Coconut source)
        LineStyle(style.border_width, style.border_color, join=LineJoinMiter()),  #372 (line in Coconut source)
        withFillStyle(FillStyle(style.color), program))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPointStyle)  #364 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def drawPoint(style: PointStyle, p: Point) -> BackendProgram[Unit]:  #377 (line in Coconut source)
    """
    drawPoint :: PointStyle -> Point -> BackendProgram ()
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(withPointStyle)(style, _shape(style.shape, style, p))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawPoint)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _painted(style: PointStyle, path: Path) -> BackendProgram[Unit]:  #384 (line in Coconut source)
    """Fills a path and draws its outline, if they'd be seen."""  #385 (line in Coconut source)
    if style.border_width <= 0 or style.border_color == transparent:  #387 (line in Coconut source)
        return _coconut_tail_call_of(fillPath)(path)  #387 (line in Coconut source)
    if style.color == transparent:  #388 (line in Coconut source)
        return _coconut_tail_call_of(strokePath)(path)  #388 (line in Coconut source)
    return _coconut_tail_call_of(fillPath(path).__bind__)(lambda _: strokePath(path))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #384 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _strokes(r: float, p: Point, ends: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> BackendProgram[Unit]:  #393 (line in Coconut source)
    """Lines through p, to a point on a unit circle and to the one across from it."""  #394 (line in Coconut source)
    return _coconut_tail_call_of(strokePath)(Path(tuple(  #395 (line in Coconut source)
        (step for x, y in ends  #396 (line in Coconut source)
        for step in (  #397 (line in Coconut source)
            MoveTo(Point(p.x + r * x, p.y + r * y)),  #398 (line in Coconut source)
            LineTo(Point(p.x - r * x, p.y - r * y)))))))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strokes)  #393 (line in Coconut source)


_plus = [(1, 0), (0, -1)]  #404 (line in Coconut source)
_cross = [(math.sqrt(0.5), math.sqrt(0.5)), (math.sqrt(0.5), -math.sqrt(0.5))]  #405 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _shape(shape: PointShape, style: PointStyle, p: Point) -> BackendProgram[Unit]:  #408 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #408 (line in Coconut source)
            if _coconut.isinstance(shape, PointShapeCircle) or _coconut.isinstance(shape, PointShapePolygon) or _coconut.isinstance(shape, PointShapePlus) or _coconut.isinstance(shape, PointShapeCross) or _coconut.isinstance(shape, PointShapeStar) or _coconut.isinstance(shape, PointShapeArrowHead) or _coconut.isinstance(shape, PointShapeEllipse):  #408 (line in Coconut source)
                pass  #408 (line in Coconut source)
            else:  #408 (line in Coconut source)
                _coconut.match_must_be_total(shape)  #408 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCircle):  #410 (line in Coconut source)
            return _painted(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #411 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePolygon):  #412 (line in Coconut source)
            sides = shape.sides  #412 (line in Coconut source)
            upright = shape.upright  #412 (line in Coconut source)
            angles = [  #413 (line in Coconut source)
                (i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #414 (line in Coconut source)
            corners = [  #416 (line in Coconut source)
                Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a))  #417 (line in Coconut source)
                for a in angles]  #418 (line in Coconut source)
            return _painted(style, polyline(corners).__mappend__(close))  #420 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePlus):  #421 (line in Coconut source)
            return _strokes(style.radius, p, _plus)  #421 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCross):  #422 (line in Coconut source)
            return _strokes(style.radius, p, _cross)  #422 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeStar):  #423 (line in Coconut source)
            return _strokes(style.radius, p, _plus + _cross)  #423 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeArrowHead):  #424 (line in Coconut source)
            _coconut_case_angle_0 = shape.angle  #424 (line in Coconut source)
            return withTranslation(  #424 (line in Coconut source)
                p,  #425 (line in Coconut source)
                withRotation(  #426 (line in Coconut source)
                    _coconut_case_angle_0 + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #427 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeEllipse):  #430 (line in Coconut source)
            ratio = shape.ratio  #430 (line in Coconut source)
            _coconut_case_angle_1 = shape.angle  #430 (line in Coconut source)
            return withTranslation(  #430 (line in Coconut source)
                p,  #431 (line in Coconut source)
                withRotation(  #432 (line in Coconut source)
                    _coconut_case_angle_1, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #433 (line in Coconut source)


# Styles:


#: defaultColorSeq :: [AlphaColour Double]
#: -- the colors of a chart's series, which are chosen to be told apart by
#: --  anyone who's color-blind as well (Haskell's are blue, red, green, …)
        raise _coconut.NotImplementedError  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 shape, style, p', {"shape": 'PointShape', "style": 'PointStyle', "p": 'Point', "return": 'BackendProgram[Unit]'})  #409 (line in Coconut source)
    def _shape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_5:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #410 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, PointShapeCircle):  #410 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is PointShapeCircle and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, PointShapeCircle, 'PointShapeCircle', 0)  #410 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_44  #410 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_45  #410 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_5 = True  #410 (line in Coconut source)
            if _coconut_match_check_5:  #410 (line in Coconut source)
                style = _coconut_match_set_name_style  #410 (line in Coconut source)
                p = _coconut_match_set_name_p  #410 (line in Coconut source)

                return _coconut_tail_call_of(_painted)(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #411 (line in Coconut source)

        if not _coconut_match_check_5:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #412 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, PointShapePolygon):  #412 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is PointShapePolygon and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, PointShapePolygon, 'PointShapePolygon', 2)  #412 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_48  #412 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_49  #412 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_sides = _coconut_match_temp_50[0]  #412 (line in Coconut source)
                        _coconut_match_set_name_upright = _coconut_match_temp_50[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_5 = True  #412 (line in Coconut source)
            if _coconut_match_check_5:  #412 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #412 (line in Coconut source)
                upright = _coconut_match_set_name_upright  #412 (line in Coconut source)
                style = _coconut_match_set_name_style  #412 (line in Coconut source)
                p = _coconut_match_set_name_p  #412 (line in Coconut source)

                angles = [  #413 (line in Coconut source)
                    (i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #414 (line in Coconut source)
                corners = [  #416 (line in Coconut source)
                    Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a))  #417 (line in Coconut source)
                    for a in angles]  #418 (line in Coconut source)
                return _coconut_tail_call_of(_painted)(style, polyline(corners).__mappend__(close))  #420 (line in Coconut source)

        if not _coconut_match_check_5:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #421 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #421 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #421 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, PointShapePlus):  #421 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is PointShapePlus and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, PointShapePlus, 'PointShapePlus', 0)  #421 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_52  #421 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_53  #421 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_5 = True  #421 (line in Coconut source)
            if _coconut_match_check_5:  #421 (line in Coconut source)
                style = _coconut_match_set_name_style  #421 (line in Coconut source)
                p = _coconut_match_set_name_p  #421 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus)  #421 (line in Coconut source)

        if not _coconut_match_check_5:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #422 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, PointShapeCross):  #422 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is PointShapeCross and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, PointShapeCross, 'PointShapeCross', 0)  #422 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_56  #422 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_57  #422 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_5 = True  #422 (line in Coconut source)
            if _coconut_match_check_5:  #422 (line in Coconut source)
                style = _coconut_match_set_name_style  #422 (line in Coconut source)
                p = _coconut_match_set_name_p  #422 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _cross)  #422 (line in Coconut source)

        if not _coconut_match_check_5:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #423 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, PointShapeStar):  #423 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is PointShapeStar and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, PointShapeStar, 'PointShapeStar', 0)  #423 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_60  #423 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_61  #423 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_5 = True  #423 (line in Coconut source)
            if _coconut_match_check_5:  #423 (line in Coconut source)
                style = _coconut_match_set_name_style  #423 (line in Coconut source)
                p = _coconut_match_set_name_p  #423 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus + _cross)  #423 (line in Coconut source)

        if not _coconut_match_check_5:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #424 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, PointShapeArrowHead):  #424 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is PointShapeArrowHead and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, PointShapeArrowHead, 'PointShapeArrowHead', 1)  #424 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_64  #424 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_65  #424 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #424 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_66[0]  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_5 = True  #424 (line in Coconut source)
            if _coconut_match_check_5:  #424 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #424 (line in Coconut source)
                style = _coconut_match_set_name_style  #424 (line in Coconut source)
                p = _coconut_match_set_name_p  #424 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #424 (line in Coconut source)
                    p,  #425 (line in Coconut source)
                    withRotation(  #426 (line in Coconut source)
                        angle + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #427 (line in Coconut source)

        if not _coconut_match_check_5:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #430 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #430 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, PointShapeEllipse):  #430 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is PointShapeEllipse and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, PointShapeEllipse, 'PointShapeEllipse', 2)  #430 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_68  #430 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_69  #430 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #430 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_70[0]  #430 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_70[1]  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_5 = True  #430 (line in Coconut source)
            if _coconut_match_check_5:  #430 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #430 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #430 (line in Coconut source)
                style = _coconut_match_set_name_style  #430 (line in Coconut source)
                p = _coconut_match_set_name_p  #430 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #430 (line in Coconut source)
                    p,  #431 (line in Coconut source)
                    withRotation(  #432 (line in Coconut source)
                        angle, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #433 (line in Coconut source)









        if _coconut_match_check_5 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shape:', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)




defaultColorSeq: _coconut.typing.Iterable[Colour] = cycle(map(sRGB24read, (  #444 (line in Coconut source)
    "#257de0",  #445 (line in Coconut source)
    "#f47230",  #446 (line in Coconut source)
    "#00b894",  #447 (line in Coconut source)
    "#f2a600",  #448 (line in Coconut source)
    "#ee7fac",  #449 (line in Coconut source)
    "#008a17",  #450 (line in Coconut source)
    "#6a4ce2",  #451 (line in Coconut source)
    "#ec4647")))  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #444 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def solidLine(width: float, color: AnyColour) -> LineStyle:  #456 (line in Coconut source)
    """
    solidLine :: Double -> AlphaColour Double -> LineStyle
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, (), LineCapButt(), LineJoinMiter())  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidLine)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def dashedLine(width: float, dashes: _coconut.typing.Sequence[float], color: AnyColour) -> LineStyle:  #463 (line in Coconut source)
    """
    dashedLine :: Double -> [Double] -> AlphaColour Double -> LineStyle
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, dashes, LineCapButt(), LineJoinMiter())  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedLine)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def solidFillStyle(color: AnyColour) -> FillStyle:  #470 (line in Coconut source)
    """
    solidFillStyle :: AlphaColour Double -> FillStyle
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(FillStyle)(color)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidFillStyle)  #470 (line in Coconut source)


def filledCircles(radius: float, color: AnyColour) -> PointStyle:  #477 (line in Coconut source)
    """
    filledCircles :: Double -> AlphaColour Double -> PointStyle
    """  #480 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapeCircle())  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledCircles)  #477 (line in Coconut source)


def hollowCircles(radius: float, width: float, color: AnyColour) -> PointStyle:  #484 (line in Coconut source)
    """
    hollowCircles :: Double -> Double -> AlphaColour Double -> PointStyle
    -- with lines of some width
    """  #488 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCircle())  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowCircles)  #484 (line in Coconut source)


def hollowPolygon(  #492 (line in Coconut source)
    radius: float,  #493 (line in Coconut source)
    width: float,  #494 (line in Coconut source)
    sides: int,  #495 (line in Coconut source)
    upright: bool,  #496 (line in Coconut source)
    color: AnyColour  #497 (line in Coconut source)
    ) -> PointStyle:  #498 (line in Coconut source)
    """
    hollowPolygon :: Double -> Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #501 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePolygon(sides, upright))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowPolygon)  #492 (line in Coconut source)


def filledPolygon(  #505 (line in Coconut source)
    radius: float,  #506 (line in Coconut source)
    sides: int,  #507 (line in Coconut source)
    upright: bool,  #508 (line in Coconut source)
    color: AnyColour  #509 (line in Coconut source)
    ) -> PointStyle:  #510 (line in Coconut source)
    """
    filledPolygon :: Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #513 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapePolygon(sides, upright))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledPolygon)  #505 (line in Coconut source)


def plusses(radius: float, width: float, color: AnyColour) -> PointStyle:  #517 (line in Coconut source)
    """
    plusses :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #520 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePlus())  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusses)  #517 (line in Coconut source)


def exes(radius: float, width: float, color: AnyColour) -> PointStyle:  #524 (line in Coconut source)
    """
    exes :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #527 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCross())  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exes)  #524 (line in Coconut source)


def stars(radius: float, width: float, color: AnyColour) -> PointStyle:  #531 (line in Coconut source)
    """
    stars :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #534 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeStar())  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #531 (line in Coconut source)


def arrows(radius: float, angle: float, width: float, color: AnyColour) -> PointStyle:  #538 (line in Coconut source)
    """
    arrows :: Double -> Double -> Double -> AlphaColour Double -> PointStyle
    -- which, unlike in Haskell, are filled with their color
    """  #542 (line in Coconut source)
    return PointStyle(color, transparent, width, radius, PointShapeArrowHead(angle))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrows)  #538 (line in Coconut source)


__all__ = [  #546 (line in Coconut source)
    "withRotation",  #547 (line in Coconut source)
    "withTranslation",  #548 (line in Coconut source)
    "withScale",  #549 (line in Coconut source)
    "withScaleX",  #550 (line in Coconut source)
    "withScaleY",  #551 (line in Coconut source)
    "withDefaultStyle",  #552 (line in Coconut source)
    "alignPath",  #553 (line in Coconut source)
    "alignStrokePath",  #554 (line in Coconut source)
    "alignFillPath",  #555 (line in Coconut source)
    "alignStrokePoints",  #556 (line in Coconut source)
    "alignFillPoints",  #557 (line in Coconut source)
    "alignStrokePoint",  #558 (line in Coconut source)
    "alignFillPoint",  #559 (line in Coconut source)
    "strokePointPath",  #560 (line in Coconut source)
    "fillPointPath",  #561 (line in Coconut source)
    "drawTextA",  #562 (line in Coconut source)
    "drawTextR",  #563 (line in Coconut source)
    "drawTextsR",  #564 (line in Coconut source)
    "textDrawRect",  #565 (line in Coconut source)
    "textDimension",  #566 (line in Coconut source)
    "PointShape",  #567 (line in Coconut source)
    "PointShapeCircle",  #568 (line in Coconut source)
    "PointShapePolygon",  #569 (line in Coconut source)
    "PointShapePlus",  #570 (line in Coconut source)
    "PointShapeCross",  #571 (line in Coconut source)
    "PointShapeStar",  #572 (line in Coconut source)
    "PointShapeArrowHead",  #573 (line in Coconut source)
    "PointShapeEllipse",  #574 (line in Coconut source)
    "PointStyle",  #575 (line in Coconut source)
    "point_color",  #576 (line in Coconut source)
    "point_border_color",  #577 (line in Coconut source)
    "point_border_width",  #578 (line in Coconut source)
    "point_radius",  #579 (line in Coconut source)
    "point_shape",  #580 (line in Coconut source)
    "withPointStyle",  #581 (line in Coconut source)
    "drawPoint",  #582 (line in Coconut source)
    "defaultColorSeq",  #583 (line in Coconut source)
    "solidLine",  #584 (line in Coconut source)
    "dashedLine",  #585 (line in Coconut source)
    "solidFillStyle",  #586 (line in Coconut source)
    "filledCircles",  #587 (line in Coconut source)
    "hollowCircles",  #588 (line in Coconut source)
    "hollowPolygon",  #589 (line in Coconut source)
    "filledPolygon",  #590 (line in Coconut source)
    "plusses",  #591 (line in Coconut source)
    "exes",  #592 (line in Coconut source)
    "stars",  #593 (line in Coconut source)
    "arrows"]  #594 (line in Coconut source)
