#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e857d1d

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Immediate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Immediate: what a drawing comes down to, which is shapes to
fill, one after another, and how they're filled.

An image that's being drawn on is a list of rows, which are bytes. A shape makes
new rows from the ones that it's in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
from math import ceil  #10 (line in Coconut source)
from math import floor  #10 (line in Coconut source)
from math import hypot  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #13 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import DashedStroke  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import DrawCommand  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Drawing  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Fill  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RawTexture  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SetTexture  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SolidTexture  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Stroke  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import TextFill  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import TextRange  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Texture  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithClipping  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithGlobalOpacity  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithPathOrientation  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithTextureTransform  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithTransform  #14 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import bytesOf  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import Layout  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import layoutOf  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import modulate  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import modulated  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import overRow  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import overSolid  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import spans  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import typeOfPixel  #32 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import Curve  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import curvesOf  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import dashCurves  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import flattened  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import primitivesOf  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import strokeCurves  #43 (line in Coconut source)
from prelude.Graphics.Rasterific.Rasterize import coverage  #51 (line in Coconut source)
from prelude.Graphics.Rasterific.Rasterize import Run  #51 (line in Coconut source)
from prelude.Graphics.Rasterific.Shading import Flat  #52 (line in Coconut source)
from prelude.Graphics.Rasterific.Shading import Rows  #52 (line in Coconut source)
from prelude.Graphics.Rasterific.Shading import Shade  #52 (line in Coconut source)
from prelude.Graphics.Rasterific.Shading import shaded  #52 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import identity  #53 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import inverseTransformation  #53 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #53 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import translate  #53 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillMethod  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillWinding  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Path  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import planeBounds  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PlaneBound  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Point  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Primitive  #54 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Dpi  #63 (line in Coconut source)
from prelude.Graphics.Text.TrueType import getStringCurveAtPoint  #63 (line in Coconut source)
from prelude.Linear.V2 import V2  #64 (line in Coconut source)

# How much of each pixel can be drawn on, a row at a time
if TYPE_CHECKING:  #67 (line in Coconut source)
    Mask = _coconut.TypeAliasType("Mask", 'T.List[bytes]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    Mask = _coconut_type_alias('Mask', 'T.List[bytes]', _coconut.globals())  #67 (line in Coconut source)



class DrawOrder(_coconut.typing.NamedTuple("DrawOrder", [("orderCurves", 'T.List[Curve]'), ("orderTexture", 'Texture[T.Any]'), ("orderFillMethod", 'FillMethod'), ("orderMask", '_coconut.typing.Union[Mask, None]')])):  #70 (line in Coconut source)
    """
    data DrawOrder px = DrawOrder
        { _orderPrimitives :: ![[Primitive]]
        , _orderTexture :: !(Texture px)
        , _orderFillMethod :: !FillMethod
        , _orderMask :: !(Maybe (Texture (PixelBaseComponent px))) }
    -- a shape to fill. Its curves have complex numbers for points
    """  #80 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('orderCurves', 'orderTexture', 'orderFillMethod', 'orderMask')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        orderCurves: T.List[Curve]  #70 (line in Coconut source)
        orderTexture: Texture[T.Any]  #70 (line in Coconut source)
        orderFillMethod: FillMethod  #70 (line in Coconut source)
        orderMask: _coconut.typing.Union[Mask, None]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (orderCurves, orderTexture, orderFillMethod, orderMask,) = _coconut.data_field_getters(4)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    @property  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def orderPrimitives(self) -> T.List[Primitive]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(primitivesOf)(self.orderCurves)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __planeBounds__(self) -> PlaneBound:  #85 (line in Coconut source)
        return _coconut_tail_call_of(planeBounds)(self.orderPrimitives)  #85 (line in Coconut source)


# Drawing on an image:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('orderCurves', 'orderTexture', 'orderFillMethod', 'orderMask'))  #85 (line in Coconut source)

def _drawn(layout: Layout, width: int, height: int, rows: T.List[bytes], order: DrawOrder) -> T.List[bytes]:  #91 (line in Coconut source)
    """The rows of an image after a shape is filled."""  #92 (line in Coconut source)
    curves, texture, method, mask = order  #93 (line in Coconut source)
    shade = shaded(texture)  #94 (line in Coconut source)
    changed = {  #95 (line in Coconut source)
        y: _painted(layout, shade, y, rows[y], runs if mask is None else _masked(mask[y], runs))  #96 (line in Coconut source)
        for y, runs in coverage(method, curves, width, height)}  #97 (line in Coconut source)
    return [changed.get(y, row) for y, row in enumerate(rows)] if changed else rows  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #91 (line in Coconut source)


def _painted(layout: Layout, shade: Shade, y: int, row: bytes, runs: T.List[Run]) -> bytes:  #102 (line in Coconut source)
    size = layout.size  #103 (line in Coconut source)
    starts = [0, *((x + amount) * size for x, amount, _ in runs)]  #104 (line in Coconut source)
    return b"".join([*(  #105 (line in Coconut source)
            piece  #107 (line in Coconut source)
            for start, (x, amount, covered) in zip(starts, runs)  #108 (line in Coconut source)
            for piece in (  #109 (line in Coconut source)
                row[start:x * size],  #110 (line in Coconut source)
                _on(layout, shade, x, y, amount, covered, row[x * size:(x + amount) * size]))),  #111 (line in Coconut source)
        row[starts[-1]:]])  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #102 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _on(layout: Layout, shade: Shade, x: int, y: int, amount: int, covered: int, below: bytes) -> bytes:  #118 (line in Coconut source)
        """A run of pixels, with a texture on top of it."""  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(layout: Layout, shade: Shade, x: int, y: int, amount: int, covered: int, below: bytes) -> None:  #118 (line in Coconut source)
        if _coconut.isinstance(shade, _coconut.unhandled_data_type(Flat, 2)[0] or Flat) or _coconut.isinstance(shade, _coconut.unhandled_data_type(Rows, 2)[0] or Rows):  #118 (line in Coconut source)
            pass  #118 (line in Coconut source)
        else:  #118 (line in Coconut source)
            _coconut.match_must_be_total(shade)  #118 (line in Coconut source)

else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('2 layout, shade, x, y, amount, covered, below', {"layout": 'Layout', "shade": 'Shade', "x": 'int', "y": 'int', "amount": 'int', "covered": 'int', "below": 'bytes', "return": 'bytes'})  #119 (line in Coconut source)
    def _on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """A run of pixels, with a texture on top of it."""  #118 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_covered = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_sentinel  #121 (line in Coconut source)
                layout = _coconut_sentinel  #121 (line in Coconut source)
                color = _coconut_sentinel  #121 (line in Coconut source)
                opacity = _coconut_sentinel  #121 (line in Coconut source)
                covered = _coconut_sentinel  #121 (line in Coconut source)
                below = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 7) and ("layout" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("covered" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("below" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #121 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("covered")  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("below")  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Flat):  #121 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, Flat, 'Flat', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    _coconut_match_set_name_covered = _coconut_match_temp_1  #121 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut_match_temp_2  #121 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_3[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_3[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #121 (line in Coconut source)
                color = _coconut_match_set_name_color  #121 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #121 (line in Coconut source)
                covered = _coconut_match_set_name_covered  #121 (line in Coconut source)
                below = _coconut_match_set_name_below  #121 (line in Coconut source)

                return _coconut_tail_call_of(overSolid)(below, layout, covered, color, opacity)  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_its_layout = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_covered = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_sentinel  #122 (line in Coconut source)
                layout = _coconut_sentinel  #122 (line in Coconut source)
                above = _coconut_sentinel  #122 (line in Coconut source)
                its_layout = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
                y = _coconut_sentinel  #122 (line in Coconut source)
                amount = _coconut_sentinel  #122 (line in Coconut source)
                covered = _coconut_sentinel  #122 (line in Coconut source)
                below = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 7) and ("layout" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("amount" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("covered" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("below" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #122 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("amount")  #122 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("covered")  #122 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("below")  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Rows):  #122 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_4, Rows, 'Rows', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #122 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6  #122 (line in Coconut source)
                    _coconut_match_set_name_amount = _coconut_match_temp_7  #122 (line in Coconut source)
                    _coconut_match_set_name_covered = _coconut_match_temp_8  #122 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut_match_temp_9  #122 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_match_temp_10[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_its_layout = _coconut_match_temp_10[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #122 (line in Coconut source)
                above = _coconut_match_set_name_above  #122 (line in Coconut source)
                its_layout = _coconut_match_set_name_its_layout  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                y = _coconut_match_set_name_y  #122 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #122 (line in Coconut source)
                covered = _coconut_match_set_name_covered  #122 (line in Coconut source)
                below = _coconut_match_set_name_below  #122 (line in Coconut source)

                return _coconut_tail_call_of(overRow)(below, layout, covered, above(x, y, amount), its_layout)  #123 (line in Coconut source)



        if _coconut_match_check_0 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on:', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




def _masked(mask: bytes, runs: T.List[Run]) -> T.List[Run]:  #126 (line in Coconut source)
    """What's left of the runs of a row."""  #127 (line in Coconut source)
    return [  #128 (line in Coconut source)
        run  #129 (line in Coconut source)
        for x, amount, covered in runs  #130 (line in Coconut source)
        for start, end, shown in spans(mask[x:x + amount])  #131 (line in Coconut source)
        if shown != 0  #132 (line in Coconut source)
        for run in (  #133 (line in Coconut source)
            [(x + start, end - start, covered),] if shown  #134 (line in Coconut source)
            else ((x + i, 1, modulate(covered, mask[x + i])) for i in range(start, end)))  #135 (line in Coconut source)
        if run[2]]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #126 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def renderOrders(width: int, height: int, background: T.Any, orders: _coconut.typing.Iterable[DrawOrder]) -> Image[T.Any]:  #141 (line in Coconut source)
    """
    -- fills shapes, on top of a background
    """  #144 (line in Coconut source)
    pixel_type = typeOfPixel(background)  #145 (line in Coconut source)
    empty = [bytesOf(background) * width,] * height  #146 (line in Coconut source)
    return _coconut_tail_call_of(Image)(  #147 (line in Coconut source)
        width, height, b"".join(reduce(_coconut_partial(_drawn, layoutOf(pixel_type), width, height), orders, empty)), pixel_type)  #148 (line in Coconut source)


# From drawings to shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderOrders)  #141 (line in Coconut source)


class _Context(_coconut.typing.NamedTuple("_Context", [("size", '(_coconut.typing.Tuple[int, int])'), ("dpi", 'Dpi'), ("pixelType", 'T.Any'), ("texture", 'Texture[T.Any]'), ("trans", 'Transformation'), ("mask", '_coconut.typing.Union[Mask, None]')])):  #155 (line in Coconut source)
    """What's around a command."""  #156 (line in Coconut source)


    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('size', 'dpi', 'pixelType', 'texture', 'trans', 'mask')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #155 (line in Coconut source)
        dpi: Dpi  #155 (line in Coconut source)
        pixelType: T.Any  #155 (line in Coconut source)
        texture: Texture[T.Any]  #155 (line in Coconut source)
        trans: Transformation  #155 (line in Coconut source)
        mask: _coconut.typing.Union[Mask, None]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, dpi, pixelType, texture, trans, mask,) = _coconut.data_field_getters(6)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'dpi', 'pixelType', 'texture', 'trans', 'mask'))  #155 (line in Coconut source)

def drawOrdersOfDrawing(  #159 (line in Coconut source)
    width: int, height: int, dpi: Dpi, background: T.Any, drawing: Drawing[T.Any]  #160 (line in Coconut source)
    ) -> T.List[DrawOrder]:  #161 (line in Coconut source)
    """
    drawOrdersOfDrawing :: RenderablePixel px => Int -> Int -> Dpi -> px -> Drawing px () -> [DrawOrder px]
    -- the shapes that a drawing comes down to
    """  #165 (line in Coconut source)
    pixel_type = typeOfPixel(background)  #166 (line in Coconut source)
# (black, or whatever 0 is)
    first = bytesOf(background)  #168 (line in Coconut source)
    is_alpha = layoutOf(pixel_type).hasAlpha  #169 (line in Coconut source)
    texture = SolidTexture(pixel_type(*([0,] * (len(first) - 1)), 255) if is_alpha else pixel_type(*[0,] * len(first)))  #170 (line in Coconut source)
    return list(_orders(_Context((width, height), dpi, pixel_type, texture, identity, None), drawing))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawOrdersOfDrawing)  #159 (line in Coconut source)


def _orders(context: _Context, drawing: Drawing[T.Any]) -> _coconut.typing.Iterable[DrawOrder]:  #174 (line in Coconut source)
    return (order for command in drawing.commands.build() for order in _shapes(context, command))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_orders)  #174 (line in Coconut source)


def _moved(trans: Transformation, curves: _coconut.typing.Iterable[Curve]) -> T.List[Curve]:  #179 (line in Coconut source)
    """Curves, after a transformation."""  #180 (line in Coconut source)
    if trans is identity:  #181 (line in Coconut source)
        return list(curves)  #182 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #183 (line in Coconut source)
# (which is this, for complex numbers)
    turn, mirror, shift = complex(a + d, b - c) / 2, complex(a - d, b + c) / 2, complex(e, f)  #185 (line in Coconut source)
    return [tuple((turn * point + mirror * point.conjugate() + shift for point in curve)) for curve in curves]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #179 (line in Coconut source)


def _tolerance(trans: Transformation) -> float:  #189 (line in Coconut source)
    """How far lines can be from their curves, before a transformation."""  #190 (line in Coconut source)
    a, c, _, b, d, _ = tuple(trans)  #191 (line in Coconut source)
# (the most that it makes anything bigger by)
    bigger = (hypot(a + d, b - c) + hypot(a - d, b + c)) / 2  #193 (line in Coconut source)
    return 0.05 / max(bigger, 1e-6)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tolerance)  #189 (line in Coconut source)


def _filled(context: _Context, method: FillMethod, curves: _coconut.typing.Iterable[Curve]) -> DrawOrder:  #197 (line in Coconut source)
    return DrawOrder(_moved(context.trans, curves), _placed(context.trans, context.texture), method, context.mask)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #197 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _placed(trans: Transformation, texture: Texture[T.Any]) -> Texture[T.Any]:  #201 (line in Coconut source)
        """A texture, that's moved along with the shapes that it's on."""  #201 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 trans, texture', {"trans": 'Transformation', "texture": 'Texture[T.Any]', "return": 'Texture[T.Any]'})  #202 (line in Coconut source)
    def _placed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """A texture, that's moved along with the shapes that it's on."""  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #201 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_sentinel  #204 (line in Coconut source)
                texture = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SolidTexture):  #204 (line in Coconut source)
                    _coconut_match_set_name_texture = _coconut_match_temp_11  #204 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #204 (line in Coconut source)

                return texture  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_sentinel  #205 (line in Coconut source)
                trans = _coconut_sentinel  #205 (line in Coconut source)
                texture = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trans" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trans")  #205 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #205 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_temp_13  #205 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_match_temp_14  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #205 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #205 (line in Coconut source)
                if trans is identity:  #205 (line in Coconut source)

                    return texture  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_1 = False  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_sentinel  #206 (line in Coconut source)
                trans = _coconut_sentinel  #206 (line in Coconut source)
                texture = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trans" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trans")  #206 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #206 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_temp_15  #206 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_match_temp_16  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #206 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #206 (line in Coconut source)

                _coconut_case_match_to_0 = inverseTransformation(trans)  #207 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_match_set_name_inverse = _coconut_sentinel  #208 (line in Coconut source)
                    inverse = _coconut_sentinel  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just):  #208 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_inverse = _coconut_match_temp_17[0]  #208 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #208 (line in Coconut source)
                if _coconut_case_match_check_0:  #208 (line in Coconut source)
                    inverse = _coconut_match_set_name_inverse  #208 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
                    return _coconut_tail_call_of(WithTextureTransform)(inverse, texture)  #209 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
                    return texture  #211 (line in Coconut source)



        if _coconut_match_check_1 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _shapes(context: _Context, command: DrawCommand) -> _coconut.typing.Iterable[DrawOrder]:  #214 (line in Coconut source)
        """What a command draws."""  #214 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #214 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(context: _Context, command: DrawCommand) -> None:  #214 (line in Coconut source)
        if _coconut.isinstance(command, _coconut.unhandled_data_type(Fill, 2)[0] or Fill) or _coconut.isinstance(command, _coconut.unhandled_data_type(Stroke, 4)[0] or Stroke) or _coconut.isinstance(command, _coconut.unhandled_data_type(DashedStroke, 6)[0] or DashedStroke) or _coconut.isinstance(command, _coconut.unhandled_data_type(TextFill, 2)[0] or TextFill) or _coconut.isinstance(command, _coconut.unhandled_data_type(SetTexture, 2)[0] or SetTexture) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithTransform, 2)[0] or WithTransform) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithClipping, 2)[0] or WithClipping) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithGlobalOpacity, 2)[0] or WithGlobalOpacity) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithPathOrientation, 3)[0] or WithPathOrientation):  #214 (line in Coconut source)
            pass  #214 (line in Coconut source)
        else:  #214 (line in Coconut source)
            _coconut.match_must_be_total(command)  #214 (line in Coconut source)

else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('2 context, command', {"context": '_Context', "command": 'DrawCommand', "return": '_coconut.typing.Iterable[DrawOrder]'})  #215 (line in Coconut source)
    def _shapes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """What a command draws."""  #214 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #214 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_2:  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_prims = _coconut_sentinel  #217 (line in Coconut source)
                context = _coconut_sentinel  #217 (line in Coconut source)
                method = _coconut_sentinel  #217 (line in Coconut source)
                prims = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Fill):  #217 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Fill, 'Fill', 2)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_method = _coconut_match_temp_19[0]  #217 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_19[1]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_2 = True  #217 (line in Coconut source)
            if _coconut_match_check_2:  #217 (line in Coconut source)
                context = _coconut_match_set_name_context  #217 (line in Coconut source)
                method = _coconut_match_set_name_method  #217 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #217 (line in Coconut source)

                return [_filled(context, method, curvesOf(prims)),]  #217 (line in Coconut source)

        if not _coconut_match_check_2:  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_join = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_caps = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_prims = _coconut_sentinel  #218 (line in Coconut source)
                context = _coconut_sentinel  #218 (line in Coconut source)
                width = _coconut_sentinel  #218 (line in Coconut source)
                join = _coconut_sentinel  #218 (line in Coconut source)
                caps = _coconut_sentinel  #218 (line in Coconut source)
                prims = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #218 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Stroke):  #218 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Stroke, 'Stroke', 4)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_21[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_join = _coconut_match_temp_21[1]  #218 (line in Coconut source)
                        _coconut_match_set_name_caps = _coconut_match_temp_21[2]  #218 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_21[3]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_2 = True  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)
                context = _coconut_match_set_name_context  #218 (line in Coconut source)
                width = _coconut_match_set_name_width  #218 (line in Coconut source)
                join = _coconut_match_set_name_join  #218 (line in Coconut source)
                caps = _coconut_match_set_name_caps  #218 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #218 (line in Coconut source)

                return [_filled(context, FillWinding(), strokeCurves(width, join, caps, curvesOf(prims), _tolerance(context.trans))),]  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_join = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_caps = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_prims = _coconut_sentinel  #220 (line in Coconut source)
                context = _coconut_sentinel  #220 (line in Coconut source)
                offset = _coconut_sentinel  #220 (line in Coconut source)
                pattern = _coconut_sentinel  #220 (line in Coconut source)
                width = _coconut_sentinel  #220 (line in Coconut source)
                join = _coconut_sentinel  #220 (line in Coconut source)
                caps = _coconut_sentinel  #220 (line in Coconut source)
                prims = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, DashedStroke):  #220 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, DashedStroke, 'DashedStroke', 6)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_23[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_23[1]  #220 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_23[2]  #220 (line in Coconut source)
                        _coconut_match_set_name_join = _coconut_match_temp_23[3]  #220 (line in Coconut source)
                        _coconut_match_set_name_caps = _coconut_match_temp_23[4]  #220 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_23[5]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_2 = True  #220 (line in Coconut source)
            if _coconut_match_check_2:  #220 (line in Coconut source)
                context = _coconut_match_set_name_context  #220 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #220 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #220 (line in Coconut source)
                width = _coconut_match_set_name_width  #220 (line in Coconut source)
                join = _coconut_match_set_name_join  #220 (line in Coconut source)
                caps = _coconut_match_set_name_caps  #220 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #220 (line in Coconut source)

                return (_filled(context, FillWinding(), dash)  #221 (line in Coconut source)
                    for dash in dashCurves(offset, pattern, width, join, caps, curvesOf(prims), _tolerance(context.trans)))  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_point = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_texts = _coconut_sentinel  #224 (line in Coconut source)
                context = _coconut_sentinel  #224 (line in Coconut source)
                point = _coconut_sentinel  #224 (line in Coconut source)
                texts = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TextFill):  #224 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, TextFill, 'TextFill', 2)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_point = _coconut_match_temp_25[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_texts = _coconut_match_temp_25[1]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                context = _coconut_match_set_name_context  #224 (line in Coconut source)
                point = _coconut_match_set_name_point  #224 (line in Coconut source)
                texts = _coconut_match_set_name_texts  #224 (line in Coconut source)

                return _coconut_tail_call_of(_letters)(context, point, texts)  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_drawing = _coconut_sentinel  #225 (line in Coconut source)
                context = _coconut_sentinel  #225 (line in Coconut source)
                texture = _coconut_sentinel  #225 (line in Coconut source)
                drawing = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, SetTexture):  #225 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, SetTexture, 'SetTexture', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_texture = _coconut_match_temp_27[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_27[1]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                context = _coconut_match_set_name_context  #225 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #225 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #225 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(context._replace(texture=texture), drawing)  #225 (line in Coconut source)

        if not _coconut_match_check_2:  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_drawing = _coconut_sentinel  #226 (line in Coconut source)
                context = _coconut_sentinel  #226 (line in Coconut source)
                trans = _coconut_sentinel  #226 (line in Coconut source)
                drawing = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, WithTransform):  #226 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_trans = _coconut_match_temp_29[0]  #226 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_29[1]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                context = _coconut_match_set_name_context  #226 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #226 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #226 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(  #226 (line in Coconut source)
                    context._replace(trans=context.trans.__mappend__(trans)), drawing)  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_set_name_drawing = _coconut_sentinel  #229 (line in Coconut source)
                context = _coconut_sentinel  #229 (line in Coconut source)
                path = _coconut_sentinel  #229 (line in Coconut source)
                drawing = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, WithClipping):  #229 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, WithClipping, 'WithClipping', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #229 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_31[1]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_2 = True  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)
                context = _coconut_match_set_name_context  #229 (line in Coconut source)
                path = _coconut_match_set_name_path  #229 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #229 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(context._replace(mask=_mask(context, path)), drawing)  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_drawing = _coconut_sentinel  #230 (line in Coconut source)
                context = _coconut_sentinel  #230 (line in Coconut source)
                opacity = _coconut_sentinel  #230 (line in Coconut source)
                drawing = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, WithGlobalOpacity):  #230 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, WithGlobalOpacity, 'WithGlobalOpacity', 2)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_33[0]  #230 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_33[1]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                context = _coconut_match_set_name_context  #230 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #230 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #230 (line in Coconut source)

                return _coconut_tail_call_of(_together)(context, opacity, drawing)  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_baseline = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_drawing = _coconut_sentinel  #231 (line in Coconut source)
                context = _coconut_sentinel  #231 (line in Coconut source)
                path = _coconut_sentinel  #231 (line in Coconut source)
                baseline = _coconut_sentinel  #231 (line in Coconut source)
                drawing = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, WithPathOrientation):  #231 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, WithPathOrientation, 'WithPathOrientation', 3)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_35[0]  #231 (line in Coconut source)
                        _coconut_match_set_name_baseline = _coconut_match_temp_35[1]  #231 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_35[2]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                context = _coconut_match_set_name_context  #231 (line in Coconut source)
                path = _coconut_match_set_name_path  #231 (line in Coconut source)
                baseline = _coconut_match_set_name_baseline  #231 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #231 (line in Coconut source)

                return _coconut_tail_call_of(_along)(context.trans, baseline, path, _orders(context._replace(trans=identity), drawing))  #232 (line in Coconut source)



        if _coconut_match_check_2 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shapes:', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




def _letters(context: _Context, point: Point, texts: _coconut.typing.Sequence[TextRange]) -> _coconut.typing.Iterable[DrawOrder]:  #235 (line in Coconut source)
    letters = getStringCurveAtPoint(  #236 (line in Coconut source)
        context.dpi, (point.x, point.y), [(font, size, text) for font, size, text, _ in texts])  #237 (line in Coconut source)
    contexts = (  #239 (line in Coconut source)
        context if texture is None else context._replace(texture=texture)  #240 (line in Coconut source)
        for _, _, text, texture in texts  #241 (line in Coconut source)
        for _ in text)  #242 (line in Coconut source)
    return (  #244 (line in Coconut source)
        _filled(  #245 (line in Coconut source)
            its_context,  #246 (line in Coconut source)
            FillWinding(), [  #247 (line in Coconut source)
                tuple(points[i:i + 3])  #249 (line in Coconut source)
                for contour in contours  #250 (line in Coconut source)
                for points in [[complex(x, y) for x, y in contour],]  #251 (line in Coconut source)
                for i in range(0, len(points) - 2, 2)])  #252 (line in Coconut source)
        for its_context, contours in zip(contexts, letters)  #255 (line in Coconut source)
        if contours)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letters)  #235 (line in Coconut source)


def _mask(context: _Context, path: Drawing[T.Any]) -> Mask:  #260 (line in Coconut source)
    """Where a drawing is, that's also in the mask that there was before."""  #261 (line in Coconut source)
    width, height = context.size  #262 (line in Coconut source)
    inside = _Context(context.size, context.dpi, Pixel8, SolidTexture(255), context.trans, None)  #263 (line in Coconut source)
    rows = reduce(_coconut_partial(_drawn, layoutOf(Pixel8), width, height), _orders(inside, path), [bytes(width),] * height)  #264 (line in Coconut source)
    return rows if context.mask is None else [  #265 (line in Coconut source)
        modulated(one, other, 1) if one is not other else one for one, other in zip(rows, context.mask)]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mask)  #260 (line in Coconut source)


def _together(context: _Context, opacity: int, drawing: Drawing[T.Any]) -> _coconut.typing.Iterable[DrawOrder]:  #270 (line in Coconut source)
    """Shapes that are drawn on an image of their own, which is then drawn on the other one."""  #271 (line in Coconut source)
    orders = list(_orders(context._replace(mask=None), drawing))  #272 (line in Coconut source)
    if not any((order.orderCurves for order in orders)):  #273 (line in Coconut source)
        return []  #274 (line in Coconut source)
    points = [point for order in orders for curve in order.orderCurves for point in curve]  #275 (line in Coconut source)
    (width, height), xs, ys = context.size, [point.real for point in points], [point.imag for point in points]  #276 (line in Coconut source)
    left, top = max(0, floor(min(xs))), max(0, floor(min(ys)))  #277 (line in Coconut source)
    right, bottom = min(width, ceil(max(xs))), min(height, ceil(max(ys)))  #278 (line in Coconut source)
    if left >= right or top >= bottom:  #279 (line in Coconut source)
        return []  #280 (line in Coconut source)
# (it needs an alpha)
    pixel_type = PixelYA8 if context.pixelType in (Pixel8, PixelYA8) else PixelRGBA8  #282 (line in Coconut source)
    corner = V2(left, top)  #283 (line in Coconut source)
    moved = [  #284 (line in Coconut source)
        order._replace(  #285 (line in Coconut source)
            orderCurves=[tuple((point - complex(left, top) for point in curve)) for curve in order.orderCurves],  #286 (line in Coconut source)
            orderTexture=_placed(translate(-corner), order.orderTexture))  #287 (line in Coconut source)
        for order in orders]  #289 (line in Coconut source)
    img = renderOrders(right - left, bottom - top, pixel_type(*[0,] * (2 if pixel_type is PixelYA8 else 4)), moved)  #291 (line in Coconut source)
    fainter = bytes((modulate(opacity, x) for x in range(256)))  #292 (line in Coconut source)
    size = layoutOf(pixel_type).size  #293 (line in Coconut source)
    faint = img._replace(  #294 (line in Coconut source)
        imageData=_with_alphas(img.imageData, size, img.imageData[size - 1::size].translate(fainter)))  #295 (line in Coconut source)
    corners = [complex(left, top), complex(right, top), complex(right, bottom), complex(left, bottom)]  #297 (line in Coconut source)
    return [  #298 (line in Coconut source)
        DrawOrder(  #299 (line in Coconut source)
            list(zip(corners, [*corners[1:], corners[0]])),  #300 (line in Coconut source)
            WithTextureTransform(translate(-corner), RawTexture(faint)),  #301 (line in Coconut source)
            FillWinding(),  #302 (line in Coconut source)
            context.mask),]  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #270 (line in Coconut source)


def _with_alphas(raw: bytes, size: int, alphas: bytes) -> bytes:  #308 (line in Coconut source)
    whole = bytearray(raw)  #309 (line in Coconut source)
    whole[size - 1::size] = alphas  # NOQA (it's new)  #310 (line in Coconut source)
    return bytes(whole)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_alphas)  #308 (line in Coconut source)


def _along(trans: Transformation, baseline: float, path: Path, orders: _coconut.typing.Iterable[DrawOrder]) -> _coconut.typing.Iterable[DrawOrder]:  #314 (line in Coconut source)
    """Shapes that follow a path: each is as far along it as it was to the right, and turned as the path is."""  #315 (line in Coconut source)
    points = [  #316 (line in Coconut source)
        point  #317 (line in Coconut source)
        for i, curve in enumerate(curvesOf(path.__toPrimitives__()))  #318 (line in Coconut source)
        for point in flattened(curve)[1 if i else 0:]]  #319 (line in Coconut source)
    lengths = (list)(scan((_coconut.operator.add), (abs(after - before) for before, after in zip(points, points[1:])), 0.0))  #321 (line in Coconut source)

    @_coconut_tco  #323 (line in Coconut source)
    def placed(order: DrawOrder) -> _coconut.typing.Union[DrawOrder, None]:  #323 (line in Coconut source)
        xs = [point.real for curve in order.orderCurves for point in curve]  #324 (line in Coconut source)
        if not xs:  #325 (line in Coconut source)
            return None  #326 (line in Coconut source)
        middle = (min(xs) + max(xs)) / 2  #327 (line in Coconut source)
        after = next((i for i, length in enumerate(lengths) if length > middle), None)  #328 (line in Coconut source)
# (it's past the end)
        if after is None or after == 0:  #330 (line in Coconut source)
            return None  #331 (line in Coconut source)
        start, step = points[after - 1], points[after] - points[after - 1]  #332 (line in Coconut source)
        way = step / abs(step)  #333 (line in Coconut source)
        place = start + way * (middle - lengths[after - 1])  #334 (line in Coconut source)
        turned = Transformation(way.real, -way.imag, 0, way.imag, way.real, 0)  #335 (line in Coconut source)
        moved = (  #336 (line in Coconut source)
            trans  #337 (line in Coconut source)
            .__mappend__(translate(V2(place.real, place.imag)))  #338 (line in Coconut source)
            .__mappend__(turned)  #339 (line in Coconut source)
            .__mappend__(translate(V2(-middle, -baseline))))  #340 (line in Coconut source)
        return _coconut_tail_call_of(order._replace)(  #342 (line in Coconut source)
            orderCurves=_moved(moved, order.orderCurves), orderTexture=_placed(moved, order.orderTexture))  #343 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed, None, lambda: {"DrawOrder": lambda: DrawOrder, "_coconut": lambda: _coconut})  #323 (line in Coconut source)


    return (order for order in map(placed, orders) if order is not None)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #314 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def renderDrawingAtDpi(width: int, height: int, dpi: Dpi, background: T.Any, drawing: Drawing[T.Any]) -> Image[T.Any]:  #349 (line in Coconut source)
    """
    renderDrawingAtDpi :: RenderablePixel px => Int -> Int -> Dpi -> px -> Drawing px () -> Image px
    -- what a drawing looks like, with a size for its text in dots per inch
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(renderOrders)(width, height, background, drawOrdersOfDrawing(width, height, dpi, background, drawing))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDrawingAtDpi)  #349 (line in Coconut source)


__all__ = ["DrawOrder", "Mask", "renderOrders", "drawOrdersOfDrawing", "renderDrawingAtDpi"]  #357 (line in Coconut source)
