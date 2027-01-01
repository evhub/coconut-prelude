#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb464339

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

@_coconut_tco  #78 (line in Coconut source)
def withRotation(angle: float, program: BackendProgram[_coconut_typevar_A_0]) -> BackendProgram[_coconut_typevar_A_0]:  #75 (line in Coconut source)
    """
    withRotation :: Double -> BackendProgram a -> BackendProgram a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(rotate(angle), program)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRotation)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def withTranslation(p: Point, program: BackendProgram[_coconut_typevar_A_1]) -> BackendProgram[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """
    withTranslation :: Point -> BackendProgram a -> BackendProgram a
    -- with a point as the origin
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(translate(pointToVec(p)), program)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTranslation)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def withScale(v: Vector, program: BackendProgram[_coconut_typevar_A_2]) -> BackendProgram[_coconut_typevar_A_2]:  #90 (line in Coconut source)
    """
    withScale :: Vector -> BackendProgram a -> BackendProgram a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(withTransform)(scale(v), program)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScale)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def withScaleX(x: float, program: BackendProgram[_coconut_typevar_A_3]) -> BackendProgram[_coconut_typevar_A_3]:  #97 (line in Coconut source)
    """
    withScaleX :: Double -> BackendProgram a -> BackendProgram a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(withScale)(Vector(x, 1), program)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScaleX)  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def withScaleY(y: float, program: BackendProgram[_coconut_typevar_A_4]) -> BackendProgram[_coconut_typevar_A_4]:  #104 (line in Coconut source)
    """
    withScaleY :: Double -> BackendProgram a -> BackendProgram a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(withScale)(Vector(1, y), program)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScaleY)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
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
                _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(MoveTo)(step))[0]  #130 (line in Coconut source)
                return MoveTo(func(_coconut_case_p_0))  #130 (line in Coconut source)
            if _coconut.isinstance(step, LineTo):  #131 (line in Coconut source)
                _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(LineTo)(step))[0]  #131 (line in Coconut source)
                return LineTo(func(_coconut_case_p_1))  #131 (line in Coconut source)
            if _coconut.isinstance(step, Arc):  #132 (line in Coconut source)
                _coconut_case_c_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[0]  #132 (line in Coconut source)
                _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[1]  #132 (line in Coconut source)
                _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[2]  #132 (line in Coconut source)
                _coconut_case_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(Arc)(step))[3]  #132 (line in Coconut source)
                return Arc(func(_coconut_case_c_0), _coconut_case_r_0, _coconut_case_start_0, _coconut_case_end_0)  #132 (line in Coconut source)
            if _coconut.isinstance(step, ArcNeg):  #133 (line in Coconut source)
                _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[0]  #133 (line in Coconut source)
                _coconut_case_r_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[1]  #133 (line in Coconut source)
                _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[2]  #133 (line in Coconut source)
                _coconut_case_end_1 = _coconut.data_fields_tuple(_coconut.fields_of(ArcNeg)(step))[3]  #133 (line in Coconut source)
                return ArcNeg(func(_coconut_case_c_1), _coconut_case_r_1, _coconut_case_start_1, _coconut_case_end_1)  #133 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Close, _coconut.typing.cast(Close, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
            if _coconut.is_instance(step, _coconut_case_instance_0):  #134 (line in Coconut source)
                return Close()  #134 (line in Coconut source)

            raise _coconut.NotImplementedError  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        @_coconut_tco  #128 (line in Coconut source)
        @_coconut_match_params('1 step', {"step": 'PathStep', "return": 'PathStep'}, closure={"PathStep": lambda: PathStep})  #128 (line in Coconut source)
        def aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, MoveTo if TYPE_CHECKING or _coconut_type(MoveTo) is _coconut_type else _coconut_checkable(MoveTo)):  #130 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MoveTo, 'MoveTo', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #130 (line in Coconut source)
                            _coconut_match_check_0 = None  #130 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, MoveTo, 'MoveTo', 1, ())  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    p = _coconut_match_set_name_p  #130 (line in Coconut source)

                    return _coconut_tail_call_of(MoveTo)(func(p))  #130 (line in Coconut source)

            if not _coconut_match_check_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, LineTo if TYPE_CHECKING or _coconut_type(LineTo) is _coconut_type else _coconut_checkable(LineTo)):  #131 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LineTo, 'LineTo', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_3[0]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_0 = True  #131 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #131 (line in Coconut source)
                            _coconut_match_check_0 = None  #131 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, LineTo, 'LineTo', 1, ())  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    p = _coconut_match_set_name_p  #131 (line in Coconut source)

                    return _coconut_tail_call_of(LineTo)(func(p))  #131 (line in Coconut source)

            if not _coconut_match_check_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #132 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Arc, 'Arc', 4)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #132 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_5[1]  #132 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_5[2]  #132 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_5[3]  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #132 (line in Coconut source)
                            _coconut_match_check_0 = None  #132 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Arc, 'Arc', 4, ())  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    c = _coconut_match_set_name_c  #132 (line in Coconut source)
                    r = _coconut_match_set_name_r  #132 (line in Coconut source)
                    start = _coconut_match_set_name_start  #132 (line in Coconut source)
                    end = _coconut_match_set_name_end  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Arc)(func(c), r, start, end)  #132 (line in Coconut source)

            if not _coconut_match_check_0:  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ArcNeg if TYPE_CHECKING or _coconut_type(ArcNeg) is _coconut_type else _coconut_checkable(ArcNeg)):  #133 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ArcNeg, 'ArcNeg', 4)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_7[1]  #133 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_7[2]  #133 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_7[3]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #133 (line in Coconut source)
                            _coconut_match_check_0 = None  #133 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, ArcNeg, 'ArcNeg', 4, ())  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    c = _coconut_match_set_name_c  #133 (line in Coconut source)
                    r = _coconut_match_set_name_r  #133 (line in Coconut source)
                    start = _coconut_match_set_name_start  #133 (line in Coconut source)
                    end = _coconut_match_set_name_end  #133 (line in Coconut source)

                    return _coconut_tail_call_of(ArcNeg)(func(c), r, start, end)  #133 (line in Coconut source)

            if not _coconut_match_check_0:  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close)):  #134 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Close, 'Close', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_0 = True  #134 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #134 (line in Coconut source)
                            _coconut_match_check_0 = None  #134 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Close, 'Close', 0, ())  #134 (line in Coconut source)
                if _coconut_match_check_0:  #134 (line in Coconut source)

                    return _coconut_tail_call_of(Close)()  #134 (line in Coconut source)


            if not _coconut_match_check_0:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def aligned', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #128 (line in Coconut source)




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
    @_coconut_lazy_annotated_in(None, lambda: {"BackendProgram": lambda: not TYPE_CHECKING and BackendProgram, "Unit": lambda: not TYPE_CHECKING and Unit})  #242 (line in Coconut source)
    async def drawn() -> BackendProgram[Unit]:  #242 (line in Coconut source)
        sizes: _coconut.typing.Sequence[TextSize] = await mapM(textSize, lines)  #243 (line in Coconut source)
        tallest = max((size.textSizeYBearing for size in sizes))  #244 (line in Coconut source)
        first = _first_line(vta, sizes[0], tallest * (len(lines) + (len(lines) - 1) / 2))  #245 (line in Coconut source)
        # (with half a line in between lines)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, line: ([(drawText(  #249 (line in Coconut source)
                        Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for  #250 (line in Coconut source)
                    [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #249 (line in Coconut source)
        else:  #247 (line in Coconut source)
            @_coconut_tco  #247 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, line')  #247 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #247 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #247 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut.unmatched  #247 (line in Coconut source)
                    i = _coconut.unmatched  #247 (line in Coconut source)
                    size = _coconut.unmatched  #247 (line in Coconut source)
                    line = _coconut.unmatched  #247 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs))):  #247 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, size), line)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #247 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #247 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, size), line)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_10[0]  #247 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_10[1]  #247 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_11  #247 (line in Coconut source)
                if _coconut_match_kwargs:  #247 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, size), line)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
                i = _coconut_match_set_name_i  #247 (line in Coconut source)
                size = _coconut_match_set_name_size  #247 (line in Coconut source)
                line = _coconut_match_set_name_line  #247 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #247 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, size), line)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)
                return _coconut_tail_call_of(drawText)(  #249 (line in Coconut source)
                            Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)  #250 (line in Coconut source)

        return zipWithM_((  #247 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0, line: ([(drawText(  #249 (line in Coconut source)
                    Point(_adjust_x(hta, size), first + i * 1.5 * tallest), line)) for  #250 (line in Coconut source)
                [i, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #249 (line in Coconut source)
            enumerate(sizes),  #253 (line in Coconut source)
            lines)  #254 (line in Coconut source)


    if not lines:  #258 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #258 (line in Coconut source)
    if len(lines) == 1:  #259 (line in Coconut source)
        return _coconut_tail_call_of(drawTextR)(hta, vta, angle, p, lines[0])  #259 (line in Coconut source)
    return _coconut_tail_call_of(withTranslation)(p, withRotation(math.radians(angle), drawn()))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTextsR)  #228 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    def _first_line(vta: VTextAnchor, size: TextSize, height: float) -> float:  #264 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(vta)  #264 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_1):  #267 (line in Coconut source)
            return size.textSizeAscent  #267 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_2):  #268 (line in Coconut source)
            return size.textSizeYBearing - height / 2  #268 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_3):  #270 (line in Coconut source)
            return (size.textSizeYBearing - height - size.textSizeDescent)  #270 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #272 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_4):  #272 (line in Coconut source)
            return 0  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_match_params('1 vta, size, height', {"vta": 'VTextAnchor', "size": 'TextSize', "height": 'float', "return": 'float'})  #264 (line in Coconut source)
    def _first_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """Where the baseline of the first of some lines goes, with y going down."""  #264 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #264 (line in Coconut source)
        if not _coconut_match_check_1:  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("size" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #267 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VTA_Top if TYPE_CHECKING or _coconut_type(VTA_Top) is _coconut_type else _coconut_checkable(VTA_Top)):  #267 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_1 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #267 (line in Coconut source)
                        _coconut_match_check_1 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, VTA_Top, 'VTA_Top', 0, ())  #267 (line in Coconut source)
            if _coconut_match_check_1:  #267 (line in Coconut source)
                size = _coconut_match_set_name_size  #267 (line in Coconut source)

                return size.textSizeAscent  #267 (line in Coconut source)

        if not _coconut_match_check_1:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #268 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTA_Centre if TYPE_CHECKING or _coconut_type(VTA_Centre) is _coconut_type else _coconut_checkable(VTA_Centre)):  #268 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #268 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_16  #268 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_1 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #268 (line in Coconut source)
                        _coconut_match_check_1 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, VTA_Centre, 'VTA_Centre', 0, ())  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                size = _coconut_match_set_name_size  #268 (line in Coconut source)
                height = _coconut_match_set_name_height  #268 (line in Coconut source)

                return size.textSizeYBearing - height / 2  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #269 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, VTA_Bottom if TYPE_CHECKING or _coconut_type(VTA_Bottom) is _coconut_type else _coconut_checkable(VTA_Bottom)):  #269 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_19  #269 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_20  #269 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_1 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #269 (line in Coconut source)
                        _coconut_match_check_1 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, VTA_Bottom, 'VTA_Bottom', 0, ())  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                size = _coconut_match_set_name_size  #269 (line in Coconut source)
                height = _coconut_match_set_name_height  #269 (line in Coconut source)

                return (size.textSizeYBearing - height - size.textSizeDescent)  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3:  #272 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, VTA_BaseLine if TYPE_CHECKING or _coconut_type(VTA_BaseLine) is _coconut_type else _coconut_checkable(VTA_BaseLine)):  #272 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_1 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #272 (line in Coconut source)
                        _coconut_match_check_1 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, VTA_BaseLine, 'VTA_BaseLine', 0, ())  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)

                return 0  #272 (line in Coconut source)



        if not _coconut_match_check_1:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #264 (line in Coconut source)




if TYPE_CHECKING:  #275 (line in Coconut source)
    def _adjust_x(hta: HTextAnchor, size: TextSize) -> float:  #275 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #275 (line in Coconut source)
            if _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Left, 0)[0] or HTA_Left) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Centre, 0)[0] or HTA_Centre) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Right, 0)[0] or HTA_Right):  #275 (line in Coconut source)
                pass  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(hta)  #275 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(HTA_Left, _coconut.typing.cast(HTA_Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #277 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_5):  #277 (line in Coconut source)
            return 0  #277 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(HTA_Centre, _coconut.typing.cast(HTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_6):  #278 (line in Coconut source)
            return -size.textSizeWidth / 2  #278 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(HTA_Right, _coconut.typing.cast(HTA_Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #279 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_7):  #279 (line in Coconut source)
            return -size.textSizeWidth  #279 (line in Coconut source)


        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_match_params('1 hta, size', {"hta": 'HTextAnchor', "size": 'TextSize', "return": 'float'})  #275 (line in Coconut source)
    def _adjust_x(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #275 (line in Coconut source)
        if not _coconut_match_check_2:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2:  #277 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, HTA_Left if TYPE_CHECKING or _coconut_type(HTA_Left) is _coconut_type else _coconut_checkable(HTA_Left)):  #277 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_2 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #277 (line in Coconut source)
                        _coconut_match_check_2 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, HTA_Left, 'HTA_Left', 0, ())  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)

                return 0  #277 (line in Coconut source)

        if not _coconut_match_check_2:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, HTA_Centre if TYPE_CHECKING or _coconut_type(HTA_Centre) is _coconut_type else _coconut_checkable(HTA_Centre)):  #278 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_27  #278 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_2 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #278 (line in Coconut source)
                        _coconut_match_check_2 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, HTA_Centre, 'HTA_Centre', 0, ())  #278 (line in Coconut source)
            if _coconut_match_check_2:  #278 (line in Coconut source)
                size = _coconut_match_set_name_size  #278 (line in Coconut source)

                return -size.textSizeWidth / 2  #278 (line in Coconut source)

        if not _coconut_match_check_2:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, HTA_Right if TYPE_CHECKING or _coconut_type(HTA_Right) is _coconut_type else _coconut_checkable(HTA_Right)):  #279 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_30  #279 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_2 = True  #279 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #279 (line in Coconut source)
                        _coconut_match_check_2 = None  #279 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, HTA_Right, 'HTA_Right', 0, ())  #279 (line in Coconut source)
            if _coconut_match_check_2:  #279 (line in Coconut source)
                size = _coconut_match_set_name_size  #279 (line in Coconut source)

                return -size.textSizeWidth  #279 (line in Coconut source)



        if not _coconut_match_check_2:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_x', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #275 (line in Coconut source)




if TYPE_CHECKING:  #282 (line in Coconut source)
    def _adjust_y(vta: VTextAnchor, size: TextSize) -> float:  #282 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #282 (line in Coconut source)
            if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom):  #282 (line in Coconut source)
                pass  #282 (line in Coconut source)
            else:  #282 (line in Coconut source)
                _coconut.match_must_be_total(vta)  #282 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #284 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #286 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #284 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_8):  #284 (line in Coconut source)
            return size.textSizeAscent  #284 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #285 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_9):  #285 (line in Coconut source)
            return size.textSizeYBearing / 2  #285 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #286 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_10):  #286 (line in Coconut source)
            return 0  #286 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #287 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_11):  #287 (line in Coconut source)
            return -size.textSizeDescent  #287 (line in Coconut source)


        raise _coconut.NotImplementedError  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_match_params('1 vta, size', {"vta": 'VTextAnchor', "size": 'TextSize', "return": 'float'})  #282 (line in Coconut source)
    def _adjust_y(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_3:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, VTA_Top if TYPE_CHECKING or _coconut_type(VTA_Top) is _coconut_type else _coconut_checkable(VTA_Top)):  #284 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #284 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_33  #284 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_3 = True  #284 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #284 (line in Coconut source)
                        _coconut_match_check_3 = None  #284 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, VTA_Top, 'VTA_Top', 0, ())  #284 (line in Coconut source)
            if _coconut_match_check_3:  #284 (line in Coconut source)
                size = _coconut_match_set_name_size  #284 (line in Coconut source)

                return size.textSizeAscent  #284 (line in Coconut source)

        if not _coconut_match_check_3:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, VTA_Centre if TYPE_CHECKING or _coconut_type(VTA_Centre) is _coconut_type else _coconut_checkable(VTA_Centre)):  #285 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_36  #285 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_3 = True  #285 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #285 (line in Coconut source)
                        _coconut_match_check_3 = None  #285 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_35, VTA_Centre, 'VTA_Centre', 0, ())  #285 (line in Coconut source)
            if _coconut_match_check_3:  #285 (line in Coconut source)
                size = _coconut_match_set_name_size  #285 (line in Coconut source)

                return size.textSizeYBearing / 2  #285 (line in Coconut source)

        if not _coconut_match_check_3:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2:  #286 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, VTA_BaseLine if TYPE_CHECKING or _coconut_type(VTA_BaseLine) is _coconut_type else _coconut_checkable(VTA_BaseLine)):  #286 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #286 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_3 = True  #286 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #286 (line in Coconut source)
                        _coconut_match_check_3 = None  #286 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, VTA_BaseLine, 'VTA_BaseLine', 0, ())  #286 (line in Coconut source)
            if _coconut_match_check_3:  #286 (line in Coconut source)

                return 0  #286 (line in Coconut source)

        if not _coconut_match_check_3:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, VTA_Bottom if TYPE_CHECKING or _coconut_type(VTA_Bottom) is _coconut_type else _coconut_checkable(VTA_Bottom)):  #287 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_41  #287 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_3 = True  #287 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #287 (line in Coconut source)
                        _coconut_match_check_3 = None  #287 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_40, VTA_Bottom, 'VTA_Bottom', 0, ())  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                size = _coconut_match_set_name_size  #287 (line in Coconut source)

                return -size.textSizeDescent  #287 (line in Coconut source)



        if not _coconut_match_check_3:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adjust_y', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #282 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def textDrawRect(  #290 (line in Coconut source)
    hta: HTextAnchor,  #291 (line in Coconut source)
    vta: VTextAnchor,  #292 (line in Coconut source)
    p: Point,  #293 (line in Coconut source)
    s: str  #294 (line in Coconut source)
    ) -> BackendProgram[Rect]:  #295 (line in Coconut source)
    """
    textDrawRect :: HTextAnchor -> VTextAnchor -> Point -> String -> BackendProgram Rect
    -- where drawTextA would draw
    """  #299 (line in Coconut source)

    @_coconut_tco  #301 (line in Coconut source)
    def rect(size: TextSize) -> Rect:  #301 (line in Coconut source)
        left = p.x + _adjust_x(hta, size)  #302 (line in Coconut source)
        bottom = p.y + _adjust_y(vta, size) + size.textSizeDescent  #303 (line in Coconut source)
        return _coconut_tail_call_of(Rect)(  #304 (line in Coconut source)
            Point(left, bottom - size.textSizeHeight),  #305 (line in Coconut source)
            Point(left + size.textSizeWidth, bottom))  #306 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect, None, lambda: {"TextSize": lambda: TextSize, "Rect": lambda: Rect})  #301 (line in Coconut source)


    return _coconut_tail_call_of(textSize(s).__fmap__)(rect)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDrawRect)  #290 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def textDimension(s: str) -> BackendProgram[RectSize]:  #312 (line in Coconut source)
    """
    textDimension :: String -> BackendProgram RectSize
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(textSize(s).__fmap__)(lambda size: (size.textSizeWidth, size.textSizeHeight))  #316 (line in Coconut source)


# Points:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textDimension)  #312 (line in Coconut source)


class _coconut_union_PointShape(_coconut.union_base):  #322 (line in Coconut source)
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
    """  #334 (line in Coconut source)
    __slots__ = ()  #322 (line in Coconut source)
    if TYPE_CHECKING:  #322 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PointShapeCircle], _coconut.typing.Type[PointShapePolygon], _coconut.typing.Type[PointShapePlus], _coconut.typing.Type[PointShapeCross], _coconut.typing.Type[PointShapeStar], _coconut.typing.Type[PointShapeArrowHead], _coconut.typing.Type[PointShapeEllipse]], ...]]'  #322 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PointShape]]'  #322 (line in Coconut source)
    else:  #322 (line in Coconut source)
        _coconut_union_variants = ('PointShapeCircle', 'PointShapePolygon', 'PointShapePlus', 'PointShapeCross', 'PointShapeStar', 'PointShapeArrowHead', 'PointShapeEllipse')  #322 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PointShape = _coconut.class_named(_coconut_py_str('PointShape'))(_coconut_union_PointShape)  #322 (line in Coconut source)
class PointShapeCircle(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCircle", ()), _coconut.union_variant):  #335 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)

class PointShapePolygon(_coconut_union_PointShape, _coconut.NamedTuple("PointShapePolygon", [("sides", 'int'), ("upright", 'bool')]), _coconut.union_variant):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ('sides', 'upright')  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        sides: int  #336 (line in Coconut source)
        upright: bool  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sides, upright,) = _coconut.data_field_getters(2)  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sides', 'upright'))  #336 (line in Coconut source)
class PointShapePlus(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapePlus", ()), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ()  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)

class PointShapeCross(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeCross", ()), _coconut.union_variant):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ()  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)

class PointShapeStar(_coconut_union_PointShape, _coconut.collections.namedtuple("PointShapeStar", ()), _coconut.union_variant):  #339 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ()  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)

class PointShapeArrowHead(_coconut_union_PointShape, _coconut.NamedTuple("PointShapeArrowHead", [("angle", 'float')]), _coconut.union_variant):  #340 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ('angle',)  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        angle: float  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angle,) = _coconut.data_field_getters(1)  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angle',))  #340 (line in Coconut source)
class PointShapeEllipse(_coconut_union_PointShape, _coconut.NamedTuple("PointShapeEllipse", [("ratio", 'float'), ("angle", 'float')]), _coconut.union_variant):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ('ratio', 'angle')  #341 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        ratio: float  #341 (line in Coconut source)
        angle: float  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ratio, angle,) = _coconut.data_field_getters(2)  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ratio', 'angle'))  #341 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    PointShape: _coconut.typing.TypeAlias = PointShapeCircle | PointShapePolygon | PointShapePlus | PointShapeCross | PointShapeStar | PointShapeArrowHead | PointShapeEllipse  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    _coconut_union_PointShape.__union_variants__ = (PointShapeCircle, PointShapePolygon, PointShapePlus, PointShapeCross, PointShapeStar, PointShapeArrowHead, PointShapeEllipse)  #322 (line in Coconut source)
    _coconut_union_PointShape.__union__ = _coconut_union_PointShape  #322 (line in Coconut source)
    PointShape = _coconut_union_PointShape  #322 (line in Coconut source)

class PointStyle(_coconut.NamedTuple("PointStyle", [("color", 'AnyColour'), ("border_color", 'AnyColour'), ("border_width", 'float'), ("radius", 'float'), ("shape", 'PointShape')])):  #344 (line in Coconut source)
    """
    data PointStyle = PointStyle {_point_color, _point_border_color, _point_border_width, _point_radius, _point_shape}
    """  #353 (line in Coconut source)


    #: point_color :: Lens' PointStyle (AlphaColour Double)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('color', 'border_color', 'border_width', 'radius', 'shape')  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        color: AnyColour  #344 (line in Coconut source)
        border_color: AnyColour  #344 (line in Coconut source)
        border_width: float  #344 (line in Coconut source)
        radius: float  #344 (line in Coconut source)
        shape: PointShape  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, border_color, border_width, radius, shape,) = _coconut.data_field_getters(5)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
    def __new__(cls,  #344 (line in Coconut source)
        color: AnyColour=black,  #345 (line in Coconut source)
        border_color: AnyColour=transparent,  #346 (line in Coconut source)
        border_width: float=0.0,  #347 (line in Coconut source)
        radius: float=1.0,  #348 (line in Coconut source)
        shape: PointShape=PointShapeCircle()):  #349 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (color, border_color, border_width, radius, shape))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #344 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0], "border_color": __new__.__defaults__[1], "border_width": __new__.__defaults__[2], "radius": __new__.__defaults__[3], "shape": __new__.__defaults__[4]}  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'border_color', 'border_width', 'radius', 'shape'))  #344 (line in Coconut source)

point_color: Lens = field("color")  #357 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)
#: point_border_color :: Lens' PointStyle (AlphaColour Double)
point_border_color: Lens = field("border_color")  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)
#: point_border_width :: Lens' PointStyle Double
point_border_width: Lens = field("border_width")  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)
#: point_radius :: Lens' PointStyle Double
point_radius: Lens = field("radius")  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)
#: point_shape :: Lens' PointStyle PointShape
point_shape: Lens = field("shape")  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def withPointStyle(  #368 (line in Coconut source)
    style: PointStyle,  #369 (line in Coconut source)
    program: BackendProgram[_coconut_typevar_A_6]  #370 (line in Coconut source)
    ) -> BackendProgram[_coconut_typevar_A_6]:  #371 (line in Coconut source)
    """
    withPointStyle :: PointStyle -> BackendProgram a -> BackendProgram a
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(  #375 (line in Coconut source)
        LineStyle(style.border_width, style.border_color, join=LineJoinMiter()),  #376 (line in Coconut source)
        withFillStyle(FillStyle(style.color), program))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPointStyle)  #368 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def drawPoint(style: PointStyle, p: Point) -> BackendProgram[Unit]:  #381 (line in Coconut source)
    """
    drawPoint :: PointStyle -> Point -> BackendProgram ()
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(withPointStyle)(style, _shape(style.shape, style, p))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawPoint)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _painted(style: PointStyle, path: Path) -> BackendProgram[Unit]:  #388 (line in Coconut source)
    """Fills a path and draws its outline, if they'd be seen."""  #389 (line in Coconut source)
    if style.border_width <= 0 or style.border_color == transparent:  #391 (line in Coconut source)
        return _coconut_tail_call_of(fillPath)(path)  #391 (line in Coconut source)
    if style.color == transparent:  #392 (line in Coconut source)
        return _coconut_tail_call_of(strokePath)(path)  #392 (line in Coconut source)
    return _coconut_tail_call_of(fillPath(path).__bind__)(lambda _: strokePath(path))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #388 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def _strokes(r: float, p: Point, ends: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> BackendProgram[Unit]:  #397 (line in Coconut source)
    """Lines through p, to a point on a unit circle and to the one across from it."""  #398 (line in Coconut source)
    return _coconut_tail_call_of(strokePath)(Path(tuple(  #399 (line in Coconut source)
        (step for x, y in ends  #400 (line in Coconut source)
        for step in (  #401 (line in Coconut source)
            MoveTo(Point(p.x + r * x, p.y + r * y)),  #402 (line in Coconut source)
            LineTo(Point(p.x - r * x, p.y - r * y)))))))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strokes)  #397 (line in Coconut source)


_plus = [(1, 0), (0, -1)]  #408 (line in Coconut source)
_cross = [(math.sqrt(0.5), math.sqrt(0.5)), (math.sqrt(0.5), -math.sqrt(0.5))]  #409 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _shape(shape: PointShape, style: PointStyle, p: Point) -> BackendProgram[Unit]:  #412 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #412 (line in Coconut source)
            if _coconut.isinstance(shape, PointShapeCircle) or _coconut.isinstance(shape, PointShapePolygon) or _coconut.isinstance(shape, PointShapePlus) or _coconut.isinstance(shape, PointShapeCross) or _coconut.isinstance(shape, PointShapeStar) or _coconut.isinstance(shape, PointShapeArrowHead) or _coconut.isinstance(shape, PointShapeEllipse):  #412 (line in Coconut source)
                pass  #412 (line in Coconut source)
            else:  #412 (line in Coconut source)
                _coconut.match_must_be_total(shape)  #412 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCircle):  #414 (line in Coconut source)
            return _painted(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #415 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePolygon):  #416 (line in Coconut source)
            sides = shape.sides  #416 (line in Coconut source)
            upright = shape.upright  #416 (line in Coconut source)
            angles = [  #417 (line in Coconut source)
                (i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #418 (line in Coconut source)
            corners = [  #420 (line in Coconut source)
                Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a))  #421 (line in Coconut source)
                for a in angles]  #422 (line in Coconut source)
            return _painted(style, polyline(corners).__mappend__(close))  #424 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapePlus):  #425 (line in Coconut source)
            return _strokes(style.radius, p, _plus)  #425 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeCross):  #426 (line in Coconut source)
            return _strokes(style.radius, p, _cross)  #426 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeStar):  #427 (line in Coconut source)
            return _strokes(style.radius, p, _plus + _cross)  #427 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeArrowHead):  #428 (line in Coconut source)
            _coconut_case_angle_0 = shape.angle  #428 (line in Coconut source)
            return withTranslation(  #428 (line in Coconut source)
                p,  #429 (line in Coconut source)
                withRotation(  #430 (line in Coconut source)
                    _coconut_case_angle_0 + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #431 (line in Coconut source)
        if _coconut.isinstance(shape, PointShapeEllipse):  #434 (line in Coconut source)
            ratio = shape.ratio  #434 (line in Coconut source)
            _coconut_case_angle_1 = shape.angle  #434 (line in Coconut source)
            return withTranslation(  #434 (line in Coconut source)
                p,  #435 (line in Coconut source)
                withRotation(  #436 (line in Coconut source)
                    _coconut_case_angle_1, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #437 (line in Coconut source)


        # Styles:


        #: defaultColorSeq :: [AlphaColour Double]
        #: -- the colors of a chart's series, which are chosen to be told apart by
        #: --  anyone who's color-blind as well (Haskell's are blue, red, green, …)
        raise _coconut.NotImplementedError  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('1 shape, style, p', {"shape": 'PointShape', "style": 'PointStyle', "p": 'Point', "return": 'BackendProgram[Unit]'})  #412 (line in Coconut source)
    def _shape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #412 (line in Coconut source)
        if not _coconut_match_check_4:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #414 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, PointShapeCircle):  #414 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is PointShapeCircle and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, PointShapeCircle, 'PointShapeCircle', 0)  #414 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_44  #414 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_45  #414 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_4 = True  #414 (line in Coconut source)
            if _coconut_match_check_4:  #414 (line in Coconut source)
                style = _coconut_match_set_name_style  #414 (line in Coconut source)
                p = _coconut_match_set_name_p  #414 (line in Coconut source)

                return _coconut_tail_call_of(_painted)(style, arc(p, style.radius, 0, 2 * math.pi).__mappend__(close))  #415 (line in Coconut source)

        if not _coconut_match_check_4:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #416 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, PointShapePolygon):  #416 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is PointShapePolygon and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, PointShapePolygon, 'PointShapePolygon', 2)  #416 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_48  #416 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_49  #416 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_sides = _coconut_match_temp_50[0]  #416 (line in Coconut source)
                        _coconut_match_set_name_upright = _coconut_match_temp_50[1]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_4 = True  #416 (line in Coconut source)
            if _coconut_match_check_4:  #416 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #416 (line in Coconut source)
                upright = _coconut_match_set_name_upright  #416 (line in Coconut source)
                style = _coconut_match_set_name_style  #416 (line in Coconut source)
                p = _coconut_match_set_name_p  #416 (line in Coconut source)

                angles = [  #417 (line in Coconut source)
                    (i + (0 if upright else 0.5)) * 2 * math.pi / sides for i in range(sides)]  #418 (line in Coconut source)
                corners = [  #420 (line in Coconut source)
                    Point(p.x + style.radius * math.sin(a), p.y - style.radius * math.cos(a))  #421 (line in Coconut source)
                    for a in angles]  #422 (line in Coconut source)
                return _coconut_tail_call_of(_painted)(style, polyline(corners).__mappend__(close))  #424 (line in Coconut source)

        if not _coconut_match_check_4:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #425 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #425 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, PointShapePlus):  #425 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is PointShapePlus and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, PointShapePlus, 'PointShapePlus', 0)  #425 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_52  #425 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_53  #425 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_4 = True  #425 (line in Coconut source)
            if _coconut_match_check_4:  #425 (line in Coconut source)
                style = _coconut_match_set_name_style  #425 (line in Coconut source)
                p = _coconut_match_set_name_p  #425 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus)  #425 (line in Coconut source)

        if not _coconut_match_check_4:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #426 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, PointShapeCross):  #426 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is PointShapeCross and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, PointShapeCross, 'PointShapeCross', 0)  #426 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_56  #426 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_57  #426 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_match_check_4:  #426 (line in Coconut source)
                style = _coconut_match_set_name_style  #426 (line in Coconut source)
                p = _coconut_match_set_name_p  #426 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _cross)  #426 (line in Coconut source)

        if not _coconut_match_check_4:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #427 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, PointShapeStar):  #427 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is PointShapeStar and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, PointShapeStar, 'PointShapeStar', 0)  #427 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_60  #427 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_61  #427 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_4 = True  #427 (line in Coconut source)
            if _coconut_match_check_4:  #427 (line in Coconut source)
                style = _coconut_match_set_name_style  #427 (line in Coconut source)
                p = _coconut_match_set_name_p  #427 (line in Coconut source)

                return _coconut_tail_call_of(_strokes)(style.radius, p, _plus + _cross)  #427 (line in Coconut source)

        if not _coconut_match_check_4:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #428 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #428 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, PointShapeArrowHead):  #428 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is PointShapeArrowHead and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, PointShapeArrowHead, 'PointShapeArrowHead', 1)  #428 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_64  #428 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_65  #428 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_66[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_4 = True  #428 (line in Coconut source)
            if _coconut_match_check_4:  #428 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #428 (line in Coconut source)
                style = _coconut_match_set_name_style  #428 (line in Coconut source)
                p = _coconut_match_set_name_p  #428 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #428 (line in Coconut source)
                    p,  #429 (line in Coconut source)
                    withRotation(  #430 (line in Coconut source)
                        angle + math.pi / 2, _shape(PointShapePolygon(3, True), style, Point(0, 0))))  #431 (line in Coconut source)

        if not _coconut_match_check_4:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #434 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #434 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, PointShapeEllipse):  #434 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is PointShapeEllipse and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, PointShapeEllipse, 'PointShapeEllipse', 2)  #434 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_68  #434 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_69  #434 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_70[0]  #434 (line in Coconut source)
                        _coconut_match_set_name_angle = _coconut_match_temp_70[1]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_4 = True  #434 (line in Coconut source)
            if _coconut_match_check_4:  #434 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #434 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #434 (line in Coconut source)
                style = _coconut_match_set_name_style  #434 (line in Coconut source)
                p = _coconut_match_set_name_p  #434 (line in Coconut source)

                return _coconut_tail_call_of(withTranslation)(  #434 (line in Coconut source)
                    p,  #435 (line in Coconut source)
                    withRotation(  #436 (line in Coconut source)
                        angle, withScaleX(ratio, _shape(PointShapeCircle(), style, Point(0, 0)))))  #437 (line in Coconut source)









        if _coconut_match_check_4 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shape', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




defaultColorSeq: _coconut.typing.Iterable[Colour] = cycle(map(sRGB24read, (  #448 (line in Coconut source)
    "#257de0",  #449 (line in Coconut source)
    "#f47230",  #450 (line in Coconut source)
    "#00b894",  #451 (line in Coconut source)
    "#f2a600",  #452 (line in Coconut source)
    "#ee7fac",  #453 (line in Coconut source)
    "#008a17",  #454 (line in Coconut source)
    "#6a4ce2",  #455 (line in Coconut source)
    "#ec4647")))  #456 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def solidLine(width: float, color: AnyColour) -> LineStyle:  #460 (line in Coconut source)
    """
    solidLine :: Double -> AlphaColour Double -> LineStyle
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, (), LineCapButt(), LineJoinMiter())  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidLine)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def dashedLine(width: float, dashes: _coconut.typing.Sequence[float], color: AnyColour) -> LineStyle:  #467 (line in Coconut source)
    """
    dashedLine :: Double -> [Double] -> AlphaColour Double -> LineStyle
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(LineStyle)(width, color, dashes, LineCapButt(), LineJoinMiter())  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedLine)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def solidFillStyle(color: AnyColour) -> FillStyle:  #474 (line in Coconut source)
    """
    solidFillStyle :: AlphaColour Double -> FillStyle
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(FillStyle)(color)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidFillStyle)  #474 (line in Coconut source)


def filledCircles(radius: float, color: AnyColour) -> PointStyle:  #481 (line in Coconut source)
    """
    filledCircles :: Double -> AlphaColour Double -> PointStyle
    """  #484 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapeCircle())  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledCircles)  #481 (line in Coconut source)


def hollowCircles(radius: float, width: float, color: AnyColour) -> PointStyle:  #488 (line in Coconut source)
    """
    hollowCircles :: Double -> Double -> AlphaColour Double -> PointStyle
    -- with lines of some width
    """  #492 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCircle())  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowCircles)  #488 (line in Coconut source)


def hollowPolygon(  #496 (line in Coconut source)
    radius: float,  #497 (line in Coconut source)
    width: float,  #498 (line in Coconut source)
    sides: int,  #499 (line in Coconut source)
    upright: bool,  #500 (line in Coconut source)
    color: AnyColour  #501 (line in Coconut source)
    ) -> PointStyle:  #502 (line in Coconut source)
    """
    hollowPolygon :: Double -> Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #505 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePolygon(sides, upright))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hollowPolygon)  #496 (line in Coconut source)


def filledPolygon(  #509 (line in Coconut source)
    radius: float,  #510 (line in Coconut source)
    sides: int,  #511 (line in Coconut source)
    upright: bool,  #512 (line in Coconut source)
    color: AnyColour  #513 (line in Coconut source)
    ) -> PointStyle:  #514 (line in Coconut source)
    """
    filledPolygon :: Double -> Int -> Bool -> AlphaColour Double -> PointStyle
    """  #517 (line in Coconut source)
    return PointStyle(color, transparent, 0, radius, PointShapePolygon(sides, upright))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledPolygon)  #509 (line in Coconut source)


def plusses(radius: float, width: float, color: AnyColour) -> PointStyle:  #521 (line in Coconut source)
    """
    plusses :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #524 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapePlus())  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusses)  #521 (line in Coconut source)


def exes(radius: float, width: float, color: AnyColour) -> PointStyle:  #528 (line in Coconut source)
    """
    exes :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #531 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeCross())  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exes)  #528 (line in Coconut source)


def stars(radius: float, width: float, color: AnyColour) -> PointStyle:  #535 (line in Coconut source)
    """
    stars :: Double -> Double -> AlphaColour Double -> PointStyle
    """  #538 (line in Coconut source)
    return PointStyle(transparent, color, width, radius, PointShapeStar())  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #535 (line in Coconut source)


def arrows(radius: float, angle: float, width: float, color: AnyColour) -> PointStyle:  #542 (line in Coconut source)
    """
    arrows :: Double -> Double -> Double -> AlphaColour Double -> PointStyle
    -- which, unlike in Haskell, are filled with their color
    """  #546 (line in Coconut source)
    return PointStyle(color, transparent, width, radius, PointShapeArrowHead(angle))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrows)  #542 (line in Coconut source)


__all__ = [  #550 (line in Coconut source)
    "withRotation",  #551 (line in Coconut source)
    "withTranslation",  #552 (line in Coconut source)
    "withScale",  #553 (line in Coconut source)
    "withScaleX",  #554 (line in Coconut source)
    "withScaleY",  #555 (line in Coconut source)
    "withDefaultStyle",  #556 (line in Coconut source)
    "alignPath",  #557 (line in Coconut source)
    "alignStrokePath",  #558 (line in Coconut source)
    "alignFillPath",  #559 (line in Coconut source)
    "alignStrokePoints",  #560 (line in Coconut source)
    "alignFillPoints",  #561 (line in Coconut source)
    "alignStrokePoint",  #562 (line in Coconut source)
    "alignFillPoint",  #563 (line in Coconut source)
    "strokePointPath",  #564 (line in Coconut source)
    "fillPointPath",  #565 (line in Coconut source)
    "drawTextA",  #566 (line in Coconut source)
    "drawTextR",  #567 (line in Coconut source)
    "drawTextsR",  #568 (line in Coconut source)
    "textDrawRect",  #569 (line in Coconut source)
    "textDimension",  #570 (line in Coconut source)
    "PointShape",  #571 (line in Coconut source)
    "PointShapeCircle",  #572 (line in Coconut source)
    "PointShapePolygon",  #573 (line in Coconut source)
    "PointShapePlus",  #574 (line in Coconut source)
    "PointShapeCross",  #575 (line in Coconut source)
    "PointShapeStar",  #576 (line in Coconut source)
    "PointShapeArrowHead",  #577 (line in Coconut source)
    "PointShapeEllipse",  #578 (line in Coconut source)
    "PointStyle",  #579 (line in Coconut source)
    "point_color",  #580 (line in Coconut source)
    "point_border_color",  #581 (line in Coconut source)
    "point_border_width",  #582 (line in Coconut source)
    "point_radius",  #583 (line in Coconut source)
    "point_shape",  #584 (line in Coconut source)
    "withPointStyle",  #585 (line in Coconut source)
    "drawPoint",  #586 (line in Coconut source)
    "defaultColorSeq",  #587 (line in Coconut source)
    "solidLine",  #588 (line in Coconut source)
    "dashedLine",  #589 (line in Coconut source)
    "solidFillStyle",  #590 (line in Coconut source)
    "filledCircles",  #591 (line in Coconut source)
    "hollowCircles",  #592 (line in Coconut source)
    "hollowPolygon",  #593 (line in Coconut source)
    "filledPolygon",  #594 (line in Coconut source)
    "plusses",  #595 (line in Coconut source)
    "exes",  #596 (line in Coconut source)
    "stars",  #597 (line in Coconut source)
    "arrows"]  #598 (line in Coconut source)
