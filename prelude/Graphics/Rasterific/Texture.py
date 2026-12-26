#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf49f2c8b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Texture.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Texture: what shapes are filled with.

    linearGradientTexture([(0, PixelRGBA8(255, 200, 0, 255)), (1, PixelRGBA8(200, 0, 0, 255))], V2(0, 0), V2(0, 100))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Codec.Picture.Types import Image  #9 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Drawing  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Gradient  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import LinearGradientTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import ModulateTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import PatternTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RadialGradientTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RadialGradientWithFocusTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SampledTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import ShaderFunction  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import ShaderTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SolidTexture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Texture  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithSampler  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithTextureTransform  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Immediate import renderDrawingAtDpi  #26 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Line  #28 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Point  #28 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Sampler  #28 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Dpi  #29 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #32 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def uniformTexture(px: _coconut_typevar_P_0) -> Texture[_coconut_typevar_P_0]:  #32 (line in Coconut source)
    """
    uniformTexture :: px -> Texture px
    -- all one color
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(SolidTexture)(px)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformTexture)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def linearGradientTexture(  #40 (line in Coconut source)
    gradient: Gradient,  #41 (line in Coconut source)
    start: Point,  #42 (line in Coconut source)
    end: Point  #43 (line in Coconut source)
    ) -> Texture[T.Any]:  #44 (line in Coconut source)
    """
    linearGradientTexture :: Gradient px -> Point -> Point -> Texture px
    -- from one point to another
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(LinearGradientTexture)(gradient, Line(start, end))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearGradientTexture)  #40 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def radialGradientTexture(  #52 (line in Coconut source)
    gradient: Gradient,  #53 (line in Coconut source)
    center: Point,  #54 (line in Coconut source)
    radius: float  #55 (line in Coconut source)
    ) -> Texture[T.Any]:  #56 (line in Coconut source)
    """
    radialGradientTexture :: Gradient px -> Point -> Float -> Texture px
    -- from the center of a circle to its edge
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(RadialGradientTexture)(gradient, center, radius)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialGradientTexture)  #52 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def radialGradientWithFocusTexture(  #64 (line in Coconut source)
    gradient: Gradient,  #65 (line in Coconut source)
    center: Point,  #66 (line in Coconut source)
    radius: float,  #67 (line in Coconut source)
    focus: Point  #68 (line in Coconut source)
    ) -> Texture[T.Any]:  #69 (line in Coconut source)
    """
    radialGradientWithFocusTexture :: Gradient px -> Point -> Float -> Point -> Texture px
    -- from another point in a circle to its edge
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(RadialGradientWithFocusTexture)(gradient, center, radius, focus)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialGradientWithFocusTexture)  #64 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def sampledImageTexture(img: Image[_coconut_typevar_P_1]) -> Texture[_coconut_typevar_P_1]:  #77 (line in Coconut source)
    """
    sampledImageTexture :: Image px -> Texture px
    -- an image, with its corner at the origin
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(SampledTexture)(img)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampledImageTexture)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def shaderTexture(shader: ShaderFunction) -> Texture[T.Any]:  #85 (line in Coconut source)
    """
    -- the color of each point, from a function of it
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(ShaderTexture)(shader)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shaderTexture)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def patternTexture(  #92 (line in Coconut source)
    width: int,  #93 (line in Coconut source)
    height: int,  #94 (line in Coconut source)
    dpi: Dpi,  #95 (line in Coconut source)
    background: T.Any,  #96 (line in Coconut source)
    drawing: Drawing[T.Any]  #97 (line in Coconut source)
    ) -> Texture[T.Any]:  #98 (line in Coconut source)
    """
    patternTexture :: RenderablePixel px => Int -> Int -> Dpi -> px -> Drawing px () -> Texture px
    -- a drawing of some size, again and again
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(PatternTexture)(  #103 (line in Coconut source)
        width,  #104 (line in Coconut source)
        height,  #105 (line in Coconut source)
        background,  #106 (line in Coconut source)
        drawing,  #107 (line in Coconut source)
        renderDrawingAtDpi(width, height, dpi, background, drawing))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patternTexture)  #92 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def withSampler(sampler: Sampler, texture: Texture[_coconut_typevar_P_2]) -> Texture[_coconut_typevar_P_2]:  #112 (line in Coconut source)
    """
    withSampler :: SamplerRepeat -> Texture px -> Texture px
    -- what's outside of a gradient or an image
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(WithSampler)(sampler, texture)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSampler)  #112 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def transformTexture(  #120 (line in Coconut source)
    transformation: Transformation,  #121 (line in Coconut source)
    texture: Texture[_coconut_typevar_P_3]  #122 (line in Coconut source)
    ) -> Texture[_coconut_typevar_P_3]:  #123 (line in Coconut source)
    """
    transformTexture :: Transformation -> Texture px -> Texture px
    -- a transformation from a point of the drawing to one of the texture: the
    --  inverse of what happens to how it looks
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(WithTextureTransform)(transformation, texture)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformTexture)  #120 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def modulateTexture(texture: Texture[_coconut_typevar_P_4], by: Texture[T.Any]) -> Texture[_coconut_typevar_P_4]:  #132 (line in Coconut source)
    """
    modulateTexture :: Texture px -> Texture (PixelBaseComponent px) -> Texture px
    -- multiplies every component by a greyscale texture, where 255 is 1
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(ModulateTexture)(texture, by)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modulateTexture)  #132 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "Texture",  #141 (line in Coconut source)
    "Gradient",  #142 (line in Coconut source)
    "uniformTexture",  #143 (line in Coconut source)
    "linearGradientTexture",  #144 (line in Coconut source)
    "radialGradientTexture",  #145 (line in Coconut source)
    "radialGradientWithFocusTexture",  #146 (line in Coconut source)
    "sampledImageTexture",  #147 (line in Coconut source)
    "shaderTexture",  #148 (line in Coconut source)
    "patternTexture",  #149 (line in Coconut source)
    "withSampler",  #150 (line in Coconut source)
    "transformTexture",  #151 (line in Coconut source)
    "modulateTexture"]  #152 (line in Coconut source)
