#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8dd5c01e

# Compiled with Coconut version 3.4.0-post_dev141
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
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
from prelude.Graphics.Rasterific.Types import FillMethod  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillWinding  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Path  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import planeBounds  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PlaneBound  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Point  #59 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Primitive  #59 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Dpi  #68 (line in Coconut source)
from prelude.Graphics.Text.TrueType import getStringCurveAtPoint  #68 (line in Coconut source)
from prelude.Linear.V2 import V2  #69 (line in Coconut source)

# How much of each pixel can be drawn on, a row at a time
if TYPE_CHECKING:  #72 (line in Coconut source)
    Mask = _coconut.TypeAliasType("Mask", 'T.List[bytes]')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Mask = _coconut_type_alias('Mask', 'T.List[bytes]', _coconut.globals())  #72 (line in Coconut source)



class DrawOrder(_coconut.NamedTuple("DrawOrder", [("orderCurves", 'T.List[Curve]'), ("orderTexture", 'Texture[T.Any]'), ("orderFillMethod", 'FillMethod'), ("orderMask", '_coconut.typing.Union[Mask, None]')])):  #75 (line in Coconut source)
    """
    data DrawOrder px = DrawOrder
        { _orderPrimitives :: ![[Primitive]]
        , _orderTexture :: !(Texture px)
        , _orderFillMethod :: !FillMethod
        , _orderMask :: !(Maybe (Texture (PixelBaseComponent px))) }
    -- a shape to fill. Its curves have complex numbers for points
    """  #88 (line in Coconut source)

    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('orderCurves', 'orderTexture', 'orderFillMethod', 'orderMask')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        orderCurves: T.List[Curve]  #75 (line in Coconut source)
        orderTexture: Texture[T.Any]  #75 (line in Coconut source)
        orderFillMethod: FillMethod  #75 (line in Coconut source)
        orderMask: _coconut.typing.Union[Mask, None]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (orderCurves, orderTexture, orderFillMethod, orderMask,) = _coconut.data_field_getters(4)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    @property  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def orderPrimitives(self) -> T.List[Primitive]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(primitivesOf)(self.orderCurves)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __planeBounds__(self) -> PlaneBound:  #93 (line in Coconut source)
        return _coconut_tail_call_of(planeBounds)(self.orderPrimitives)  #93 (line in Coconut source)


    # Drawing on an image:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('orderCurves', 'orderTexture', 'orderFillMethod', 'orderMask'))  #93 (line in Coconut source)

def _drawn(  #99 (line in Coconut source)
    layout: Layout,  #100 (line in Coconut source)
    width: int,  #101 (line in Coconut source)
    height: int,  #102 (line in Coconut source)
    rows: T.List[bytes],  #103 (line in Coconut source)
    order: DrawOrder  #104 (line in Coconut source)
    ) -> T.List[bytes]:  #105 (line in Coconut source)
    """The rows of an image after a shape is filled."""  #106 (line in Coconut source)
    curves, texture, method, mask = order  #107 (line in Coconut source)
    shade = shaded(texture)  #108 (line in Coconut source)
    changed = {  #109 (line in Coconut source)
        y: _painted(  #110 (line in Coconut source)
            layout, shade, y, rows[y], runs if mask is None else _masked(mask[y], runs))  #111 (line in Coconut source)
        for y, runs in coverage(method, curves, width, height)}  #113 (line in Coconut source)
    return [changed.get(y, row) for y, row in enumerate(rows)] if changed else rows  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #99 (line in Coconut source)


def _painted(  #118 (line in Coconut source)
    layout: Layout,  #119 (line in Coconut source)
    shade: Shade,  #120 (line in Coconut source)
    y: int,  #121 (line in Coconut source)
    row: bytes,  #122 (line in Coconut source)
    runs: T.List[Run]  #123 (line in Coconut source)
    ) -> bytes:  #124 (line in Coconut source)
    size = layout.size  #125 (line in Coconut source)
    starts = [0, *((x + amount) * size for x, amount, _ in runs)]  #126 (line in Coconut source)
    return b"".join([*(  #127 (line in Coconut source)
            piece  #129 (line in Coconut source)
            for start, (x, amount, covered) in zip(starts, runs)  #130 (line in Coconut source)
            for piece in (  #131 (line in Coconut source)
                row[start:x * size],  #132 (line in Coconut source)
                _on(  #133 (line in Coconut source)
                    layout,  #134 (line in Coconut source)
                    shade,  #135 (line in Coconut source)
                    x,  #136 (line in Coconut source)
                    y,  #137 (line in Coconut source)
                    amount,  #138 (line in Coconut source)
                    covered,  #139 (line in Coconut source)
                    row[x * size:(x + amount) * size]))),  #140 (line in Coconut source)
        row[starts[-1]:]])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #118 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _on(layout: Layout, shade: Shade, x: int, y: int, amount: int, covered: int, below: bytes) -> bytes:  #148 (line in Coconut source)
        """A run of pixels, with a texture on top of it."""  #148 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #148 (line in Coconut source)
            if _coconut.isinstance(shade, _coconut.unhandled_data_type(Flat, 2)[0] or Flat) or _coconut.isinstance(shade, _coconut.unhandled_data_type(Rows, 2)[0] or Rows):  #148 (line in Coconut source)
                pass  #148 (line in Coconut source)
            else:  #148 (line in Coconut source)
                _coconut.match_must_be_total(shade)  #148 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Flat, 'Flat', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Rows, 'Rows', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(shade, Flat):  #161 (line in Coconut source)
            color = _coconut.data_fields_tuple(_coconut.fields_of(Flat)(shade))[0]  #161 (line in Coconut source)
            opacity = _coconut.data_fields_tuple(_coconut.fields_of(Flat)(shade))[1]  #161 (line in Coconut source)
            return overSolid(below, layout, covered, color, opacity)  #167 (line in Coconut source)
        if _coconut.isinstance(shade, Rows):  #168 (line in Coconut source)
            above = _coconut.data_fields_tuple(_coconut.fields_of(Rows)(shade))[0]  #168 (line in Coconut source)
            its_layout = _coconut.data_fields_tuple(_coconut.fields_of(Rows)(shade))[1]  #168 (line in Coconut source)
            return overRow(below, layout, covered, above(x, y, amount), its_layout)  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('2 layout, shade, x, y, amount, covered, below', {"layout": 'Layout', "shade": 'Shade', "x": 'int', "y": 'int', "amount": 'int', "covered": 'int', "below": 'bytes', "return": 'bytes'})  #148 (line in Coconut source)
    def _on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """A run of pixels, with a texture on top of it."""  #148 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 7) and ("layout" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("covered" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("below" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #159 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("covered")  #159 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("below")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0,  #159 (line in Coconut source)
                    Flat if TYPE_CHECKING or _coconut_type(Flat) is _coconut_type else _coconut_checkable(Flat)):  #161 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, Flat, 'Flat', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_covered = _coconut_match_temp_1  #159 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut_match_temp_2  #159 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_3[0]  #159 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_3[1]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Flat, 'Flat', 2, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #159 (line in Coconut source)
                color = _coconut_match_set_name_color  #159 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #159 (line in Coconut source)
                covered = _coconut_match_set_name_covered  #159 (line in Coconut source)
                below = _coconut_match_set_name_below  #159 (line in Coconut source)

                return _coconut_tail_call_of(overSolid)(below, layout, covered, color, opacity)  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 7) and ("layout" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("amount" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("covered" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("below" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #168 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("amount")  #168 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("covered")  #168 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("below")  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Rows if TYPE_CHECKING or _coconut_type(Rows) is _coconut_type else _coconut_checkable(Rows)):  #168 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_4, Rows, 'Rows', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #168 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6  #168 (line in Coconut source)
                    _coconut_match_set_name_amount = _coconut_match_temp_7  #168 (line in Coconut source)
                    _coconut_match_set_name_covered = _coconut_match_temp_8  #168 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut_match_temp_9  #168 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_match_temp_10[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_its_layout = _coconut_match_temp_10[1]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #168 (line in Coconut source)
                        _coconut_match_check_0 = None  #168 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Rows, 'Rows', 2, ())  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #168 (line in Coconut source)
                above = _coconut_match_set_name_above  #168 (line in Coconut source)
                its_layout = _coconut_match_set_name_its_layout  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
                y = _coconut_match_set_name_y  #168 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #168 (line in Coconut source)
                covered = _coconut_match_set_name_covered  #168 (line in Coconut source)
                below = _coconut_match_set_name_below  #168 (line in Coconut source)

                return _coconut_tail_call_of(overRow)(below, layout, covered, above(x, y, amount), its_layout)  #169 (line in Coconut source)



        if not _coconut_match_check_0:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #148 (line in Coconut source)




def _masked(mask: bytes, runs: T.List[Run]) -> T.List[Run]:  #172 (line in Coconut source)
    """What's left of the runs of a row."""  #173 (line in Coconut source)
    return [  #174 (line in Coconut source)
        run  #175 (line in Coconut source)
        for x, amount, covered in runs  #176 (line in Coconut source)
        for start, end, shown in spans(mask[x:x + amount])  #177 (line in Coconut source)
        if shown != 0  #178 (line in Coconut source)
        for run in (  #179 (line in Coconut source)
            [(x + start, end - start, covered),] if shown  #180 (line in Coconut source)
            else ((x + i, 1, modulate(covered, mask[x + i])) for i in range(start, end)))  #181 (line in Coconut source)
        if run[2]]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #172 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def renderOrders(  #187 (line in Coconut source)
    width: int,  #188 (line in Coconut source)
    height: int,  #189 (line in Coconut source)
    background: T.Any,  #190 (line in Coconut source)
    orders: _coconut.typing.Iterable[DrawOrder]  #191 (line in Coconut source)
    ) -> Image[T.Any]:  #192 (line in Coconut source)
    """
    -- fills shapes, on top of a background
    """  #195 (line in Coconut source)
    pixel_type = typeOfPixel(background)  #196 (line in Coconut source)
    empty = [bytesOf(background) * width,] * height  #197 (line in Coconut source)
    return _coconut_tail_call_of(Image)(  #198 (line in Coconut source)
        width,  #199 (line in Coconut source)
        height,  #200 (line in Coconut source)
        b"".join(reduce(_coconut_partial(_drawn, layoutOf(pixel_type), width, height), orders, empty)),  #201 (line in Coconut source)
        pixel_type)  #202 (line in Coconut source)


# From drawings to shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderOrders)  #187 (line in Coconut source)


class _Context(_coconut.NamedTuple("_Context", [("size", '(_coconut.typing.Tuple[int, int])'), ("dpi", 'Dpi'), ("pixelType", 'T.Any'), ("texture", 'Texture[T.Any]'), ("trans", 'Transformation'), ("mask", '_coconut.typing.Union[Mask, None]')])):  #209 (line in Coconut source)
    """What's around a command."""  #217 (line in Coconut source)


    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('size', 'dpi', 'pixelType', 'texture', 'trans', 'mask')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #209 (line in Coconut source)
        dpi: Dpi  #209 (line in Coconut source)
        pixelType: T.Any  #209 (line in Coconut source)
        texture: Texture[T.Any]  #209 (line in Coconut source)
        trans: Transformation  #209 (line in Coconut source)
        mask: _coconut.typing.Union[Mask, None]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, dpi, pixelType, texture, trans, mask,) = _coconut.data_field_getters(6)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'dpi', 'pixelType', 'texture', 'trans', 'mask'))  #209 (line in Coconut source)

def drawOrdersOfDrawing(  #220 (line in Coconut source)
    width: int,  #221 (line in Coconut source)
    height: int,  #222 (line in Coconut source)
    dpi: Dpi,  #223 (line in Coconut source)
    background: T.Any,  #224 (line in Coconut source)
    drawing: Drawing[T.Any]  #225 (line in Coconut source)
    ) -> T.List[DrawOrder]:  #226 (line in Coconut source)
    """
    drawOrdersOfDrawing :: RenderablePixel px => Int -> Int -> Dpi -> px -> Drawing px () -> [DrawOrder px]
    -- the shapes that a drawing comes down to
    """  #230 (line in Coconut source)
    pixel_type = typeOfPixel(background)  #231 (line in Coconut source)
    # (black, or whatever 0 is)
    first = bytesOf(background)  #233 (line in Coconut source)
    is_alpha = layoutOf(pixel_type).hasAlpha  #234 (line in Coconut source)
    texture = SolidTexture(  #235 (line in Coconut source)
        pixel_type(*([0,] * (len(first) - 1)), 255)  #236 (line in Coconut source)
        if is_alpha  #237 (line in Coconut source)
        else pixel_type(*[0,] * len(first)))  #238 (line in Coconut source)
    return list(  #240 (line in Coconut source)
        _orders(  #241 (line in Coconut source)
            _Context((width, height), dpi, pixel_type, texture, identity, None), drawing))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawOrdersOfDrawing)  #220 (line in Coconut source)


def _orders(context: _Context, drawing: Drawing[T.Any]) -> _coconut.typing.Iterable[DrawOrder]:  #247 (line in Coconut source)
    return (order for command in drawing.commands.build() for order in _shapes(context, command))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_orders)  #247 (line in Coconut source)


def _moved(trans: Transformation, curves: _coconut.typing.Iterable[Curve]) -> T.List[Curve]:  #252 (line in Coconut source)
    """Curves, after a transformation."""  #253 (line in Coconut source)
    if trans is identity:  #254 (line in Coconut source)
        return list(curves)  #255 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #256 (line in Coconut source)
    # (which is this, for complex numbers)
    turn, mirror, shift = (  #258 (line in Coconut source)
        complex(a + d, b - c) / 2, complex(a - d, b + c) / 2, complex(e, f))  #259 (line in Coconut source)
    return [  #261 (line in Coconut source)
        tuple((turn * point + mirror * point.conjugate() + shift for point in curve))  #262 (line in Coconut source)
        for curve in curves]  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #252 (line in Coconut source)


def _tolerance(trans: Transformation) -> float:  #267 (line in Coconut source)
    """How far lines can be from their curves, before a transformation."""  #268 (line in Coconut source)
    a, c, _, b, d, _ = tuple(trans)  #269 (line in Coconut source)
    # (the most that it makes anything bigger by)
    bigger = (hypot(a + d, b - c) + hypot(a - d, b + c)) / 2  #271 (line in Coconut source)
    return 0.05 / max(bigger, 1e-6)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tolerance)  #267 (line in Coconut source)


def _filled(context: _Context, method: FillMethod, curves: _coconut.typing.Iterable[Curve]) -> DrawOrder:  #275 (line in Coconut source)
    return DrawOrder(  #276 (line in Coconut source)
        _moved(context.trans, curves),  #277 (line in Coconut source)
        _placed(context.trans, context.texture),  #278 (line in Coconut source)
        method,  #279 (line in Coconut source)
        context.mask)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #275 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _placed(trans: Transformation, texture: Texture[T.Any]) -> Texture[T.Any]:  #284 (line in Coconut source)
        """A texture, that's moved along with the shapes that it's on."""  #284 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        if _coconut.isinstance(texture, SolidTexture):  #287 (line in Coconut source)
            _coconut_case_texture_0 = texture  #287 (line in Coconut source)
            return _coconut_case_texture_0  #287 (line in Coconut source)
        if trans is identity:  #288 (line in Coconut source)
            return texture  #288 (line in Coconut source)
        _coconut_case_match_to_0 = inverseTransformation(trans)  #289 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_match_set_name_inverse = _coconut.unmatched  #291 (line in Coconut source)
            inverse = _coconut.unmatched  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #291 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #291 (line in Coconut source)
                _coconut_match_set_name_inverse = _coconut_match_temp_11[0]  #291 (line in Coconut source)
                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_0:  #291 (line in Coconut source)
            inverse = _coconut_match_set_name_inverse  #291 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
            return WithTextureTransform(inverse, texture)  #292 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
            return texture  #294 (line in Coconut source)



        return None  #289 (line in Coconut source)
else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('0 trans, texture', {"trans": 'Transformation', "texture": 'Texture[T.Any]', "return": 'Texture[T.Any]'})  #284 (line in Coconut source)
    def _placed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
        """A texture, that's moved along with the shapes that it's on."""  #284 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
        if not _coconut_match_check_1:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SolidTexture if TYPE_CHECKING or _coconut_type(SolidTexture) is _coconut_type else _coconut_checkable(SolidTexture)):  #287 (line in Coconut source)
                    _coconut_match_set_name_texture = _coconut_match_temp_12  #287 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_1 = True  #287 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #287 (line in Coconut source)
                        _coconut_match_check_1 = None  #287 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, SolidTexture, 'SolidTexture', 1, ())  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #287 (line in Coconut source)

                return texture  #287 (line in Coconut source)

        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trans" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trans")  #288 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #288 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_temp_14  #288 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_match_temp_15  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #288 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #288 (line in Coconut source)
                if trans is identity:  #288 (line in Coconut source)

                    return texture  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_1 = False  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trans" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("texture" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trans")  #289 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("texture")  #289 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_temp_16  #289 (line in Coconut source)
                _coconut_match_set_name_texture = _coconut_match_temp_17  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #289 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #289 (line in Coconut source)

                _coconut_case_match_to_0 = inverseTransformation(trans)  #290 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #291 (line in Coconut source)
                if TYPE_CHECKING:  #291 (line in Coconut source)
                    _coconut_match_set_name_inverse = _coconut.unmatched  #291 (line in Coconut source)
                    inverse = _coconut.unmatched  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #291 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_inverse = _coconut_match_temp_11[0]  #291 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                if _coconut_case_match_check_0:  #291 (line in Coconut source)
                    inverse = _coconut_match_set_name_inverse  #291 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
                    return _coconut_tail_call_of(WithTextureTransform)(inverse, texture)  #292 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
                    return texture  #294 (line in Coconut source)



        if not _coconut_match_check_1:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #284 (line in Coconut source)




if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _shapes(context: _Context, command: DrawCommand) -> _coconut.typing.Iterable[DrawOrder]:  #297 (line in Coconut source)
        """What a command draws."""  #297 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #297 (line in Coconut source)
            if _coconut.isinstance(command, _coconut.unhandled_data_type(Fill, 2)[0] or Fill) or _coconut.isinstance(command, _coconut.unhandled_data_type(Stroke, 4)[0] or Stroke) or _coconut.isinstance(command, _coconut.unhandled_data_type(DashedStroke, 6)[0] or DashedStroke) or _coconut.isinstance(command, _coconut.unhandled_data_type(TextFill, 2)[0] or TextFill) or _coconut.isinstance(command, _coconut.unhandled_data_type(SetTexture, 2)[0] or SetTexture) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithTransform, 2)[0] or WithTransform) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithClipping, 2)[0] or WithClipping) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithGlobalOpacity, 2)[0] or WithGlobalOpacity) or _coconut.isinstance(command, _coconut.unhandled_data_type(WithPathOrientation, 3)[0] or WithPathOrientation):  #297 (line in Coconut source)
                pass  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_must_be_total(command)  #297 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Fill, 'Fill', 2)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Stroke, 'Stroke', 4)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, DashedStroke, 'DashedStroke', 6)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TextFill, 'TextFill', 2)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SetTexture, 'SetTexture', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, WithClipping, 'WithClipping', 2)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, WithGlobalOpacity, 'WithGlobalOpacity', 2)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, WithPathOrientation, 'WithPathOrientation', 3)  # type: _coconut_matched_fields  #337 (line in Coconut source)
        if _coconut.isinstance(command, Fill):  #300 (line in Coconut source)
            method = _coconut.data_fields_tuple(_coconut.fields_of(Fill)(command))[0]  #300 (line in Coconut source)
            _coconut_case_prims_0 = _coconut.data_fields_tuple(_coconut.fields_of(Fill)(command))[1]  #300 (line in Coconut source)
            return [_filled(context, method, curvesOf(_coconut_case_prims_0)),]  #300 (line in Coconut source)
        if _coconut.isinstance(command, Stroke):  #301 (line in Coconut source)
            _coconut_case_width_0 = _coconut.data_fields_tuple(_coconut.fields_of(Stroke)(command))[0]  #301 (line in Coconut source)
            _coconut_case_join_0 = _coconut.data_fields_tuple(_coconut.fields_of(Stroke)(command))[1]  #301 (line in Coconut source)
            _coconut_case_caps_0 = _coconut.data_fields_tuple(_coconut.fields_of(Stroke)(command))[2]  #301 (line in Coconut source)
            _coconut_case_prims_1 = _coconut.data_fields_tuple(_coconut.fields_of(Stroke)(command))[3]  #301 (line in Coconut source)
            return [  #302 (line in Coconut source)
                _filled(  #303 (line in Coconut source)
                    context,  #304 (line in Coconut source)
                    FillWinding(),  #305 (line in Coconut source)
                    strokeCurves(  #306 (line in Coconut source)
                        _coconut_case_width_0, _coconut_case_join_0, _coconut_case_caps_0, curvesOf(_coconut_case_prims_1), _tolerance(context.trans))),]  #307 (line in Coconut source)
        if _coconut.isinstance(command, DashedStroke):  #311 (line in Coconut source)
            offset = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[0]  #311 (line in Coconut source)
            pattern = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[1]  #311 (line in Coconut source)
            _coconut_case_width_1 = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[2]  #311 (line in Coconut source)
            _coconut_case_join_1 = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[3]  #311 (line in Coconut source)
            _coconut_case_caps_1 = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[4]  #311 (line in Coconut source)
            _coconut_case_prims_2 = _coconut.data_fields_tuple(_coconut.fields_of(DashedStroke)(command))[5]  #311 (line in Coconut source)
            return (_filled(context, FillWinding(), dash)  #312 (line in Coconut source)
                for dash in dashCurves(  #313 (line in Coconut source)
                    offset,  #314 (line in Coconut source)
                    pattern,  #315 (line in Coconut source)
                    _coconut_case_width_1, _coconut_case_join_1, _coconut_case_caps_1,  #318 (line in Coconut source)
                    curvesOf(_coconut_case_prims_2),  #319 (line in Coconut source)
                    _tolerance(context.trans)))  #320 (line in Coconut source)
        if _coconut.isinstance(command, TextFill):  #323 (line in Coconut source)
            point = _coconut.data_fields_tuple(_coconut.fields_of(TextFill)(command))[0]  #323 (line in Coconut source)
            texts = _coconut.data_fields_tuple(_coconut.fields_of(TextFill)(command))[1]  #323 (line in Coconut source)
            return _letters(context, point, texts)  #323 (line in Coconut source)
        if _coconut.isinstance(command, SetTexture):  #324 (line in Coconut source)
            texture = _coconut.data_fields_tuple(_coconut.fields_of(SetTexture)(command))[0]  #324 (line in Coconut source)
            _coconut_case_drawing_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetTexture)(command))[1]  #324 (line in Coconut source)
            return _orders(  #324 (line in Coconut source)
                context._replace(texture=texture), _coconut_case_drawing_0)  #325 (line in Coconut source)
        if _coconut.isinstance(command, WithTransform):  #327 (line in Coconut source)
            _coconut_case_trans_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithTransform)(command))[0]  #327 (line in Coconut source)
            _coconut_case_drawing_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithTransform)(command))[1]  #327 (line in Coconut source)
            return _orders(  #327 (line in Coconut source)
                context._replace(trans=context.trans.__mappend__(_coconut_case_trans_0)), _coconut_case_drawing_1)  #328 (line in Coconut source)
        if _coconut.isinstance(command, WithClipping):  #330 (line in Coconut source)
            _coconut_case_path_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithClipping)(command))[0]  #330 (line in Coconut source)
            _coconut_case_drawing_2 = _coconut.data_fields_tuple(_coconut.fields_of(WithClipping)(command))[1]  #330 (line in Coconut source)
            return _orders(  #330 (line in Coconut source)
                context._replace(mask=_mask(context, _coconut_case_path_0)), _coconut_case_drawing_2)  #331 (line in Coconut source)
        if _coconut.isinstance(command, WithGlobalOpacity):  #335 (line in Coconut source)
            opacity = _coconut.data_fields_tuple(_coconut.fields_of(WithGlobalOpacity)(command))[0]  #335 (line in Coconut source)
            _coconut_case_drawing_3 = _coconut.data_fields_tuple(_coconut.fields_of(WithGlobalOpacity)(command))[1]  #335 (line in Coconut source)
            return _together(context, opacity, _coconut_case_drawing_3)  #336 (line in Coconut source)
        if _coconut.isinstance(command, WithPathOrientation):  #337 (line in Coconut source)
            _coconut_case_path_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithPathOrientation)(command))[0]  #337 (line in Coconut source)
            baseline = _coconut.data_fields_tuple(_coconut.fields_of(WithPathOrientation)(command))[1]  #337 (line in Coconut source)
            _coconut_case_drawing_4 = _coconut.data_fields_tuple(_coconut.fields_of(WithPathOrientation)(command))[2]  #337 (line in Coconut source)
            return _along(  #338 (line in Coconut source)
                context.trans,  #339 (line in Coconut source)
                baseline,  #340 (line in Coconut source)
                _coconut_case_path_1,  #341 (line in Coconut source)
                _orders(context._replace(trans=identity), _coconut_case_drawing_4))  #342 (line in Coconut source)


        raise _coconut.NotImplementedError  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('2 context, command', {"context": '_Context', "command": 'DrawCommand', "return": '_coconut.typing.Iterable[DrawOrder]'})  #297 (line in Coconut source)
    def _shapes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """What a command draws."""  #297 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_2:  #300 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Fill if TYPE_CHECKING or _coconut_type(Fill) is _coconut_type else _coconut_checkable(Fill)):  #300 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Fill, 'Fill', 2)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #300 (line in Coconut source)
                        _coconut_match_set_name_method = _coconut_match_temp_19[0]  #300 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_19[1]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_2 = True  #300 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #300 (line in Coconut source)
                        _coconut_match_check_2 = None  #300 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, Fill, 'Fill', 2, ())  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                context = _coconut_match_set_name_context  #300 (line in Coconut source)
                method = _coconut_match_set_name_method  #300 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #300 (line in Coconut source)

                return [_filled(context, method, curvesOf(prims)),]  #300 (line in Coconut source)

        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Stroke if TYPE_CHECKING or _coconut_type(Stroke) is _coconut_type else _coconut_checkable(Stroke)):  #301 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Stroke, 'Stroke', 4)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_21[0]  #301 (line in Coconut source)
                        _coconut_match_set_name_join = _coconut_match_temp_21[1]  #301 (line in Coconut source)
                        _coconut_match_set_name_caps = _coconut_match_temp_21[2]  #301 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_21[3]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_2 = True  #301 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #301 (line in Coconut source)
                        _coconut_match_check_2 = None  #301 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, Stroke, 'Stroke', 4, ())  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)
                context = _coconut_match_set_name_context  #301 (line in Coconut source)
                width = _coconut_match_set_name_width  #301 (line in Coconut source)
                join = _coconut_match_set_name_join  #301 (line in Coconut source)
                caps = _coconut_match_set_name_caps  #301 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #301 (line in Coconut source)

                return [_filled(  #303 (line in Coconut source)
                        context,  #304 (line in Coconut source)
                        FillWinding(),  #305 (line in Coconut source)
                        strokeCurves(  #306 (line in Coconut source)
                            width, join, caps, curvesOf(prims), _tolerance(context.trans))),]  #307 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, DashedStroke if TYPE_CHECKING or _coconut_type(DashedStroke) is _coconut_type else _coconut_checkable(DashedStroke)):  #311 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, DashedStroke, 'DashedStroke', 6)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_23[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_23[1]  #311 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_23[2]  #311 (line in Coconut source)
                        _coconut_match_set_name_join = _coconut_match_temp_23[3]  #311 (line in Coconut source)
                        _coconut_match_set_name_caps = _coconut_match_temp_23[4]  #311 (line in Coconut source)
                        _coconut_match_set_name_prims = _coconut_match_temp_23[5]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_2 = True  #311 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #311 (line in Coconut source)
                        _coconut_match_check_2 = None  #311 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, DashedStroke, 'DashedStroke', 6, ())  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                context = _coconut_match_set_name_context  #311 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #311 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #311 (line in Coconut source)
                width = _coconut_match_set_name_width  #311 (line in Coconut source)
                join = _coconut_match_set_name_join  #311 (line in Coconut source)
                caps = _coconut_match_set_name_caps  #311 (line in Coconut source)
                prims = _coconut_match_set_name_prims  #311 (line in Coconut source)

                return (_filled(context, FillWinding(), dash)  #312 (line in Coconut source)
                    for dash in dashCurves(  #313 (line in Coconut source)
                        offset,  #314 (line in Coconut source)
                        pattern,  #315 (line in Coconut source)
                        width,  #316 (line in Coconut source)
                        join,  #317 (line in Coconut source)
                        caps,  #318 (line in Coconut source)
                        curvesOf(prims),  #319 (line in Coconut source)
                        _tolerance(context.trans)))  #320 (line in Coconut source)

        if not _coconut_match_check_2:  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TextFill if TYPE_CHECKING or _coconut_type(TextFill) is _coconut_type else _coconut_checkable(TextFill)):  #323 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, TextFill, 'TextFill', 2)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_point = _coconut_match_temp_25[0]  #323 (line in Coconut source)
                        _coconut_match_set_name_texts = _coconut_match_temp_25[1]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_2 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #323 (line in Coconut source)
                        _coconut_match_check_2 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, TextFill, 'TextFill', 2, ())  #323 (line in Coconut source)
            if _coconut_match_check_2:  #323 (line in Coconut source)
                context = _coconut_match_set_name_context  #323 (line in Coconut source)
                point = _coconut_match_set_name_point  #323 (line in Coconut source)
                texts = _coconut_match_set_name_texts  #323 (line in Coconut source)

                return _coconut_tail_call_of(_letters)(context, point, texts)  #323 (line in Coconut source)

        if not _coconut_match_check_2:  #324 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, SetTexture if TYPE_CHECKING or _coconut_type(SetTexture) is _coconut_type else _coconut_checkable(SetTexture)):  #324 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, SetTexture, 'SetTexture', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_texture = _coconut_match_temp_27[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_27[1]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_2 = True  #324 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #324 (line in Coconut source)
                        _coconut_match_check_2 = None  #324 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, SetTexture, 'SetTexture', 2, ())  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                context = _coconut_match_set_name_context  #324 (line in Coconut source)
                texture = _coconut_match_set_name_texture  #324 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #324 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(  #324 (line in Coconut source)
                    context._replace(texture=texture), drawing)  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #327 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #327 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #327 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, WithTransform if TYPE_CHECKING or _coconut_type(WithTransform) is _coconut_type else _coconut_checkable(WithTransform)):  #327 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, WithTransform, 'WithTransform', 2)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_trans = _coconut_match_temp_29[0]  #327 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_29[1]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_2 = True  #327 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #327 (line in Coconut source)
                        _coconut_match_check_2 = None  #327 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, WithTransform, 'WithTransform', 2, ())  #327 (line in Coconut source)
            if _coconut_match_check_2:  #327 (line in Coconut source)
                context = _coconut_match_set_name_context  #327 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #327 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #327 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(  #327 (line in Coconut source)
                    context._replace(trans=context.trans.__mappend__(trans)), drawing)  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #330 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, WithClipping if TYPE_CHECKING or _coconut_type(WithClipping) is _coconut_type else _coconut_checkable(WithClipping)):  #330 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, WithClipping, 'WithClipping', 2)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #330 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_31[1]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_2 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #330 (line in Coconut source)
                        _coconut_match_check_2 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, WithClipping, 'WithClipping', 2, ())  #330 (line in Coconut source)
            if _coconut_match_check_2:  #330 (line in Coconut source)
                context = _coconut_match_set_name_context  #330 (line in Coconut source)
                path = _coconut_match_set_name_path  #330 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #330 (line in Coconut source)

                return _coconut_tail_call_of(_orders)(  #330 (line in Coconut source)
                    context._replace(mask=_mask(context, path)), drawing)  #331 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32,  #333 (line in Coconut source)
                    WithGlobalOpacity if TYPE_CHECKING or _coconut_type(WithGlobalOpacity) is _coconut_type else _coconut_checkable(WithGlobalOpacity)):  #335 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, WithGlobalOpacity, 'WithGlobalOpacity', 2)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_33[0]  #333 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_33[1]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_2 = True  #333 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #333 (line in Coconut source)
                        _coconut_match_check_2 = None  #333 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, WithGlobalOpacity, 'WithGlobalOpacity', 2, ())  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                context = _coconut_match_set_name_context  #333 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #333 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #333 (line in Coconut source)

                return _coconut_tail_call_of(_together)(context, opacity, drawing)  #336 (line in Coconut source)

        if not _coconut_match_check_2:  #337 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #337 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, WithPathOrientation if TYPE_CHECKING or _coconut_type(WithPathOrientation) is _coconut_type else _coconut_checkable(WithPathOrientation)):  #337 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, WithPathOrientation, 'WithPathOrientation', 3)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #337 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_35[0]  #337 (line in Coconut source)
                        _coconut_match_set_name_baseline = _coconut_match_temp_35[1]  #337 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_35[2]  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_2 = True  #337 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #337 (line in Coconut source)
                        _coconut_match_check_2 = None  #337 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, WithPathOrientation, 'WithPathOrientation', 3, ())  #337 (line in Coconut source)
            if _coconut_match_check_2:  #337 (line in Coconut source)
                context = _coconut_match_set_name_context  #337 (line in Coconut source)
                path = _coconut_match_set_name_path  #337 (line in Coconut source)
                baseline = _coconut_match_set_name_baseline  #337 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #337 (line in Coconut source)

                return _coconut_tail_call_of(_along)(  #338 (line in Coconut source)
                    context.trans,  #339 (line in Coconut source)
                    baseline,  #340 (line in Coconut source)
                    path,  #341 (line in Coconut source)
                    _orders(context._replace(trans=identity), drawing))  #342 (line in Coconut source)



        if not _coconut_match_check_2:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shapes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #297 (line in Coconut source)




def _letters(context: _Context, point: Point, texts: _coconut.typing.Sequence[TextRange]) -> _coconut.typing.Iterable[DrawOrder]:  #346 (line in Coconut source)
    letters = getStringCurveAtPoint(  #347 (line in Coconut source)
        context.dpi,  #348 (line in Coconut source)
        (point.x, point.y),  #349 (line in Coconut source)
        [(font, size, text) for font, size, text, _ in texts])  #350 (line in Coconut source)
    contexts = (  #352 (line in Coconut source)
        context if texture is None else context._replace(texture=texture)  #353 (line in Coconut source)
        for _, _, text, texture in texts  #354 (line in Coconut source)
        for _ in text)  #355 (line in Coconut source)
    return (  #357 (line in Coconut source)
        _filled(  #358 (line in Coconut source)
            its_context,  #359 (line in Coconut source)
            FillWinding(), [  #360 (line in Coconut source)
                tuple(points[i:i + 3])  #362 (line in Coconut source)
                for contour in contours  #363 (line in Coconut source)
                for points in [[complex(x, y) for x, y in contour],]  #364 (line in Coconut source)
                for i in range(0, len(points) - 2, 2)])  #365 (line in Coconut source)
        for its_context, contours in zip(contexts, letters)  #368 (line in Coconut source)
        if contours)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letters)  #346 (line in Coconut source)


def _mask(context: _Context, path: Drawing[T.Any]) -> Mask:  #373 (line in Coconut source)
    """Where a drawing is, that's also in the mask that there was before."""  #374 (line in Coconut source)
    width, height = context.size  #375 (line in Coconut source)
    inside = _Context(  #376 (line in Coconut source)
        context.size, context.dpi, Pixel8, SolidTexture(255), context.trans, None)  #377 (line in Coconut source)
    rows = reduce(  #379 (line in Coconut source)
        _coconut_partial(_drawn, layoutOf(Pixel8), width, height),  #380 (line in Coconut source)
        _orders(inside, path),  #381 (line in Coconut source)
        [bytes(width),] * height)  #382 (line in Coconut source)
    return rows if context.mask is None else [  #384 (line in Coconut source)
        modulated(one, other, 1) if one is not other else one  #385 (line in Coconut source)
        for one, other in zip(rows, context.mask)]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mask)  #373 (line in Coconut source)


def _together(context: _Context, opacity: int, drawing: Drawing[T.Any]) -> _coconut.typing.Iterable[DrawOrder]:  #390 (line in Coconut source)
    """Shapes that are drawn on an image of their own, which is then drawn on the other one."""  #391 (line in Coconut source)
    orders = list(_orders(context._replace(mask=None), drawing))  #392 (line in Coconut source)
    if not any((order.orderCurves for order in orders)):  #393 (line in Coconut source)
        return []  #394 (line in Coconut source)
    points = [  #395 (line in Coconut source)
        point for order in orders for curve in order.orderCurves for point in curve]  #396 (line in Coconut source)
    (width, height), xs, ys = (  #398 (line in Coconut source)
        context.size, [point.real for point in points], [point.imag for point in points])  #399 (line in Coconut source)
    left, top = max(0, floor(min(xs))), max(0, floor(min(ys)))  #401 (line in Coconut source)
    right, bottom = min(width, ceil(max(xs))), min(height, ceil(max(ys)))  #402 (line in Coconut source)
    if left >= right or top >= bottom:  #403 (line in Coconut source)
        return []  #404 (line in Coconut source)
    # (it needs an alpha)
    pixel_type = PixelYA8 if context.pixelType in (Pixel8, PixelYA8) else PixelRGBA8  #406 (line in Coconut source)
    corner = V2(left, top)  #407 (line in Coconut source)
    moved = [  #408 (line in Coconut source)
        order._replace(  #409 (line in Coconut source)
            orderCurves=[  #410 (line in Coconut source)
                tuple((point - complex(left, top) for point in curve))  #411 (line in Coconut source)
                for curve in order.orderCurves],  #412 (line in Coconut source)
            orderTexture=_placed(translate(-corner), order.orderTexture))  #414 (line in Coconut source)
        for order in orders]  #416 (line in Coconut source)
    img = renderOrders(  #418 (line in Coconut source)
        right - left,  #419 (line in Coconut source)
        bottom - top,  #420 (line in Coconut source)
        pixel_type(*[0,] * (2 if pixel_type is PixelYA8 else 4)),  #421 (line in Coconut source)
        moved)  #422 (line in Coconut source)
    fainter = bytes((modulate(opacity, x) for x in range(256)))  #424 (line in Coconut source)
    size = layoutOf(pixel_type).size  #425 (line in Coconut source)
    faint = img._replace(  #426 (line in Coconut source)
        imageData=_with_alphas(  #427 (line in Coconut source)
            img.imageData, size, img.imageData[size - 1::size].translate(fainter)))  #428 (line in Coconut source)
    corners = [  #431 (line in Coconut source)
        complex(left, top),  #432 (line in Coconut source)
        complex(right, top),  #433 (line in Coconut source)
        complex(right, bottom),  #434 (line in Coconut source)
        complex(left, bottom)]  #435 (line in Coconut source)
    return [  #437 (line in Coconut source)
        DrawOrder(  #438 (line in Coconut source)
            list(zip(corners, [*corners[1:], corners[0]])),  #439 (line in Coconut source)
            WithTextureTransform(translate(-corner), RawTexture(faint)),  #440 (line in Coconut source)
            FillWinding(),  #441 (line in Coconut source)
            context.mask),]  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #390 (line in Coconut source)


def _with_alphas(raw: bytes, size: int, alphas: bytes) -> bytes:  #447 (line in Coconut source)
    whole = bytearray(raw)  #448 (line in Coconut source)
    whole[size - 1::size] = alphas  # NOQA (it's new)  #449 (line in Coconut source)
    return bytes(whole)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_alphas)  #447 (line in Coconut source)


def _along(  #453 (line in Coconut source)
    trans: Transformation,  #454 (line in Coconut source)
    baseline: float,  #455 (line in Coconut source)
    path: Path,  #456 (line in Coconut source)
    orders: _coconut.typing.Iterable[DrawOrder]) -> _coconut.typing.Iterable[DrawOrder]:  #457 (line in Coconut source)
    """Shapes that follow a path: each is as far along it as it was to the right, and turned as the path is."""  #459 (line in Coconut source)
    points = [  #460 (line in Coconut source)
        point  #461 (line in Coconut source)
        for i, curve in enumerate(curvesOf(path.__toPrimitives__()))  #462 (line in Coconut source)
        for point in flattened(curve)[1 if i else 0:]]  #463 (line in Coconut source)
    lengths = (  #465 (line in Coconut source)
        (list)(  #469 (line in Coconut source)
        scan(  #466 (line in Coconut source)
            (_coconut.operator.add), (abs(after - before) for before, after in zip(points, points[1:])), 0.0)))  #467 (line in Coconut source)

    @_coconut_tco  #472 (line in Coconut source)
    def placed(order: DrawOrder) -> _coconut.typing.Union[DrawOrder, None]:  #472 (line in Coconut source)
        xs = [point.real for curve in order.orderCurves for point in curve]  #473 (line in Coconut source)
        if not xs:  #474 (line in Coconut source)
            return None  #475 (line in Coconut source)
        middle = (min(xs) + max(xs)) / 2  #476 (line in Coconut source)
        after = next((i for i, length in enumerate(lengths) if length > middle), None)  #477 (line in Coconut source)
        # (it's past the end)
        if after is None or after == 0:  #479 (line in Coconut source)
            return None  #480 (line in Coconut source)
        start, step = points[after - 1], points[after] - points[after - 1]  #481 (line in Coconut source)
        way = step / abs(step)  #482 (line in Coconut source)
        place = start + way * (middle - lengths[after - 1])  #483 (line in Coconut source)
        turned = Transformation(way.real, -way.imag, 0, way.imag, way.real, 0)  #484 (line in Coconut source)
        moved = (  #485 (line in Coconut source)
            trans  #486 (line in Coconut source)
            .__mappend__(translate(V2(place.real, place.imag)))  #487 (line in Coconut source)
            .__mappend__(turned)  #488 (line in Coconut source)
            .__mappend__(translate(V2(-middle, -baseline))))  #489 (line in Coconut source)
        return _coconut_tail_call_of(order._replace)(  #491 (line in Coconut source)
            orderCurves=_moved(moved, order.orderCurves),  #492 (line in Coconut source)
            orderTexture=_placed(moved, order.orderTexture))  #493 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed, None, lambda: {"DrawOrder": lambda: DrawOrder, "_coconut": lambda: _coconut})  #472 (line in Coconut source)


    return (order for order in map(placed, orders) if order is not None)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #453 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def renderDrawingAtDpi(  #499 (line in Coconut source)
    width: int,  #500 (line in Coconut source)
    height: int,  #501 (line in Coconut source)
    dpi: Dpi,  #502 (line in Coconut source)
    background: T.Any,  #503 (line in Coconut source)
    drawing: Drawing[T.Any]  #504 (line in Coconut source)
    ) -> Image[T.Any]:  #505 (line in Coconut source)
    """
    renderDrawingAtDpi :: RenderablePixel px => Int -> Int -> Dpi -> px -> Drawing px () -> Image px
    -- what a drawing looks like, with a size for its text in dots per inch
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(renderOrders)(  #510 (line in Coconut source)
        width,  #511 (line in Coconut source)
        height,  #512 (line in Coconut source)
        background,  #513 (line in Coconut source)
        drawOrdersOfDrawing(width, height, dpi, background, drawing))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDrawingAtDpi)  #499 (line in Coconut source)


__all__ = [  #518 (line in Coconut source)
    "DrawOrder", "Mask", "renderOrders", "drawOrdersOfDrawing", "renderDrawingAtDpi"]  #519 (line in Coconut source)
