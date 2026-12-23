#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51e1e14a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Shading.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Shading: the pixels that textures have, a run of a row at a
time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
from functools import lru_cache  #7 (line in Coconut source)
from math import atan2  #8 (line in Coconut source)
from math import cos  #8 (line in Coconut source)
from math import floor  #8 (line in Coconut source)
from math import hypot  #8 (line in Coconut source)
from math import sin  #8 (line in Coconut source)
from math import sqrt  #8 (line in Coconut source)

from prelude.Codec.Picture.Types import Image  #10 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import AlphaModulateTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Gradient  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import LinearGradientTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import ModulateTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import PatternTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RadialGradientTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RadialGradientWithFocusTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import RawTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SampledTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import ShaderTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SolidTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Texture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithSampler  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithTextureTransform  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import bytesOf  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import Layout  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import layoutOf  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import mixed  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import modulated  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Compositor import typeOfPixel  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import identity  #28 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #28 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Sampler  #29 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerPad  #29 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerReflect  #29 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerRepeat  #29 (line in Coconut source)


class _coconut_union_Shade(_coconut.union_base):  #32 (line in Coconut source)
    """A texture that's ready to be drawn with: one color, or a function of x, y, and how many pixels there are after that."""  #33 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Flat], _coconut.typing.Type[Rows]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shade]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Flat', 'Rows')  #32 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Shade'))(_coconut_union_Shade)  #32 (line in Coconut source)
class Flat(_coconut_union_Shade, _coconut.typing.NamedTuple("Flat", [("color", 'bytes'), ("opacity", 'int')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('color', 'opacity')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        color: bytes  #34 (line in Coconut source)
        opacity: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, opacity,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'opacity'))  #34 (line in Coconut source)
class Rows(_coconut_union_Shade, _coconut.typing.NamedTuple("Rows", [("row", '_coconut.typing.Callable[[int, int, int], bytes]'), ("layout", 'Layout')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('row', 'layout')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        row: _coconut.typing.Callable[[int, int, int], bytes]  #35 (line in Coconut source)
        layout: Layout  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, layout,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'layout'))  #35 (line in Coconut source)


# What color there is at a distance along a gradient, and at a point
if TYPE_CHECKING:  #32 (line in Coconut source)
    Shade = Flat | Rows  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Shade.__union_variants__ = (Flat, Rows)  #32 (line in Coconut source)
    _coconut_union_Shade.__union__ = _coconut_union_Shade  #32 (line in Coconut source)
    Shade = _coconut_union_Shade  #32 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    _Ramp = _coconut.TypeAliasType("_Ramp", '_coconut.typing.Callable[[float], bytes]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _Ramp = _coconut_type_alias('_Ramp', '_coconut.typing.Callable[[float], bytes]', _coconut.globals())  #39 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    _Points = _coconut.TypeAliasType("_Points", '_coconut.typing.Callable[[float, float], bytes]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _Points = _coconut_type_alias('_Points', '_coconut.typing.Callable[[float, float], bytes]', _coconut.globals())  #40 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def shaded(texture: Texture[T.Any]) -> Shade:  #43 (line in Coconut source)
    return _coconut_tail_call_of(_shaded)(identity, SamplerPad(), texture)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shaded)  #43 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _shaded(trans: Transformation, sampler: Sampler, texture: Texture[T.Any]) -> Shade:  #46 (line in Coconut source)
        """A texture, after a transformation of the points that it's asked for."""  #46 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LinearGradientTexture, 'LinearGradientTexture', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RadialGradientTexture, 'RadialGradientTexture', 3)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RadialGradientWithFocusTexture, 'RadialGradientWithFocusTexture', 4)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, WithSampler, 'WithSampler', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithTextureTransform, 'WithTextureTransform', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, SampledTexture, 'SampledTexture', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RawTexture, 'RawTexture', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ShaderTexture, 'ShaderTexture', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, PatternTexture, 'PatternTexture', 5)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ModulateTexture, 'ModulateTexture', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, AlphaModulateTexture, 'AlphaModulateTexture', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(texture, SolidTexture):  #49 (line in Coconut source)
            px = _coconut.fields_of(SolidTexture)(texture)[0]  #49 (line in Coconut source)
            _coconut_case_layout_0, color = layoutOf(typeOfPixel(px)), bytesOf(px)  #50 (line in Coconut source)
            return Flat(color[:-1], color[-1]) if _coconut_case_layout_0.hasAlpha else Flat(color, 255)  #51 (line in Coconut source)
        if _coconut.isinstance(texture, LinearGradientTexture):  #52 (line in Coconut source)
            _coconut_case_gradient_0 = _coconut.fields_of(LinearGradientTexture)(texture)[0]  #52 (line in Coconut source)
            line = _coconut.fields_of(LinearGradientTexture)(texture)[1]  #52 (line in Coconut source)
            start, end = line.lineX0, line.lineX1  #53 (line in Coconut source)
            dx, dy = end.x - start.x, end.y - start.y  #54 (line in Coconut source)
            _coconut_case_size_0 = (dx**2 + dy**2) or 1e-12  #55 (line in Coconut source)
            a, c, e, _coconut_case_b_0, d, f = tuple(trans)  #56 (line in Coconut source)
# (along is x * across + y * down + here)
            across, down = (a * dx + _coconut_case_b_0 * dy) / _coconut_case_size_0, (c * dx + d * dy) / _coconut_case_size_0  #58 (line in Coconut source)
            here = ((e - start.x) * dx + (f - start.y) * dy) / _coconut_case_size_0 + (across + down) / 2  #59 (line in Coconut source)
            _coconut_case_ramp_0, _coconut_case_layout_1 = _ramp(_coconut_case_gradient_0, sampler)  #60 (line in Coconut source)

            def row(x: int, y: int, amount: int) -> bytes:  #62 (line in Coconut source)
                first = x * across + y * down + here  #63 (line in Coconut source)
                if abs(across) < 1e-9:  #64 (line in Coconut source)
                    return _coconut_case_ramp_0(first) * amount  #65 (line in Coconut source)
                return b"".join((_coconut_case_ramp_0(first + i * across) for i in range(amount)))  #66 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #62 (line in Coconut source)


            return Rows(row, _coconut_case_layout_1)  #68 (line in Coconut source)
        if _coconut.isinstance(texture, RadialGradientTexture):  #69 (line in Coconut source)
            _coconut_case_gradient_1 = _coconut.fields_of(RadialGradientTexture)(texture)[0]  #69 (line in Coconut source)
            _coconut_case_center_0 = _coconut.fields_of(RadialGradientTexture)(texture)[1]  #69 (line in Coconut source)
            _coconut_case_radius_0 = _coconut.fields_of(RadialGradientTexture)(texture)[2]  #69 (line in Coconut source)
            _coconut_case_ramp_1, _coconut_case_layout_2 = _ramp(_coconut_case_gradient_1, sampler)  #70 (line in Coconut source)
            return _by_points(trans, _coconut_case_layout_2, lambda x, y: _coconut_case_ramp_1(hypot(x - _coconut_case_center_0.x, y - _coconut_case_center_0.y) / _coconut_case_radius_0))  #71 (line in Coconut source)
        if _coconut.isinstance(texture, RadialGradientWithFocusTexture):  #72 (line in Coconut source)
            _coconut_case_gradient_2 = _coconut.fields_of(RadialGradientWithFocusTexture)(texture)[0]  #72 (line in Coconut source)
            _coconut_case_center_1 = _coconut.fields_of(RadialGradientWithFocusTexture)(texture)[1]  #72 (line in Coconut source)
            _coconut_case_radius_1 = _coconut.fields_of(RadialGradientWithFocusTexture)(texture)[2]  #72 (line in Coconut source)
            focus = _coconut.fields_of(RadialGradientWithFocusTexture)(texture)[3]  #72 (line in Coconut source)
            _coconut_case_ramp_2, _coconut_case_layout_3 = _ramp(_coconut_case_gradient_2, sampler)  #73 (line in Coconut source)
            distance = _from_focus(_coconut_case_radius_1, focus.x - _coconut_case_center_1.x, focus.y - _coconut_case_center_1.y)  #74 (line in Coconut source)
            return _by_points(trans, _coconut_case_layout_3, lambda x, y: _coconut_case_ramp_2(distance(x - _coconut_case_center_1.x, y - _coconut_case_center_1.y)))  #75 (line in Coconut source)
        if _coconut.isinstance(texture, WithSampler):  #76 (line in Coconut source)
            _coconut_case_sampler_0 = _coconut.fields_of(WithSampler)(texture)[0]  #76 (line in Coconut source)
            _coconut_case_inner_0 = _coconut.fields_of(WithSampler)(texture)[1]  #76 (line in Coconut source)
            return _shaded(trans, _coconut_case_sampler_0, _coconut_case_inner_0)  #76 (line in Coconut source)
        if _coconut.isinstance(texture, WithTextureTransform):  #77 (line in Coconut source)
            before = _coconut.fields_of(WithTextureTransform)(texture)[0]  #77 (line in Coconut source)
            _coconut_case_inner_1 = _coconut.fields_of(WithTextureTransform)(texture)[1]  #77 (line in Coconut source)
            return _shaded(before.__mappend__(trans), sampler, _coconut_case_inner_1)  #77 (line in Coconut source)
        if _coconut.isinstance(texture, SampledTexture):  #78 (line in Coconut source)
            _coconut_case_img_0 = _coconut.fields_of(SampledTexture)(texture)[0]  #78 (line in Coconut source)
            return _of_image(trans, sampler, _coconut_case_img_0, True)  #78 (line in Coconut source)
        if _coconut.isinstance(texture, RawTexture):  #79 (line in Coconut source)
            _coconut_case_img_1 = _coconut.fields_of(RawTexture)(texture)[0]  #79 (line in Coconut source)
            return _of_image(trans, SamplerPad(), _coconut_case_img_1, False)  #79 (line in Coconut source)
        if _coconut.isinstance(texture, ShaderTexture):  #80 (line in Coconut source)
            shader = _coconut.fields_of(ShaderTexture)(texture)[0]  #80 (line in Coconut source)
            return _by_points(trans, layoutOf(typeOfPixel(shader(0.5, 0.5))), lambda x, y: bytesOf(shader(x, y)))  #81 (line in Coconut source)
        if _coconut.isinstance(texture, PatternTexture):  #82 (line in Coconut source)
            _coconut_case_img_2 = _coconut.fields_of(PatternTexture)(texture)[4]  #82 (line in Coconut source)
            return _of_image(trans, SamplerRepeat(), _coconut_case_img_2, True)  #82 (line in Coconut source)
        if _coconut.isinstance(texture, ModulateTexture):  #83 (line in Coconut source)
            _coconut_case_inner_2 = _coconut.fields_of(ModulateTexture)(texture)[0]  #83 (line in Coconut source)
            _coconut_case_by_0 = _coconut.fields_of(ModulateTexture)(texture)[1]  #83 (line in Coconut source)
            _coconut_case_colors_0, _coconut_case_layout_4 = _as_rows(_shaded(trans, sampler, _coconut_case_inner_2))  #84 (line in Coconut source)
            amounts, _coconut_case___0 = _as_rows(_shaded(trans, sampler, _coconut_case_by_0))  #85 (line in Coconut source)
            return Rows(lambda x, y, size: modulated(_coconut_case_colors_0(x, y, size), amounts(x, y, size), _coconut_case_layout_4.size), _coconut_case_layout_4)  #86 (line in Coconut source)
        if _coconut.isinstance(texture, AlphaModulateTexture):  #87 (line in Coconut source)
            _coconut_case_inner_3 = _coconut.fields_of(AlphaModulateTexture)(texture)[0]  #87 (line in Coconut source)
            _coconut_case_by_1 = _coconut.fields_of(AlphaModulateTexture)(texture)[1]  #87 (line in Coconut source)
            _coconut_case_colors_1, _coconut_case_layout_5 = _as_rows(_shaded(trans, sampler, _coconut_case_inner_3))  #88 (line in Coconut source)
            alphas, _coconut_case___1 = _as_rows(_shaded(trans, sampler, _coconut_case_by_1))  #89 (line in Coconut source)
            if not _coconut_case_layout_5.hasAlpha:  #90 (line in Coconut source)
                return Rows(_coconut_case_colors_1, _coconut_case_layout_5)  #91 (line in Coconut source)
            last = _coconut_case_layout_5.size - 1  #92 (line in Coconut source)
            return Rows(  #93 (line in Coconut source)
                lambda x, y, size: b"".join(  #94 (line in Coconut source)
                    (_coconut_case_colors_1(x, y, size)[i * _coconut_case_layout_5.size:i * _coconut_case_layout_5.size + last] + bytes([alpha,])  #95 (line in Coconut source)
                    for i, alpha in enumerate(alphas(x, y, size))))  #96 (line in Coconut source)
                , _coconut_case_layout_5)  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(trans: Transformation, sampler: Sampler, texture: Texture[T.Any]) -> None:  #46 (line in Coconut source)
        if _coconut.isinstance(texture, _coconut.unhandled_data_type(SolidTexture, 1)[0] or SolidTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(LinearGradientTexture, 2)[0] or LinearGradientTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RadialGradientTexture, 3)[0] or RadialGradientTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RadialGradientWithFocusTexture, 4)[0] or RadialGradientWithFocusTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(WithSampler, 2)[0] or WithSampler) or _coconut.isinstance(texture, _coconut.unhandled_data_type(WithTextureTransform, 2)[0] or WithTextureTransform) or _coconut.isinstance(texture, _coconut.unhandled_data_type(SampledTexture, 1)[0] or SampledTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RawTexture, 1)[0] or RawTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(ShaderTexture, 1)[0] or ShaderTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(PatternTexture, 5)[0] or PatternTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(ModulateTexture, 2)[0] or ModulateTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(AlphaModulateTexture, 2)[0] or AlphaModulateTexture):  #46 (line in Coconut source)
            pass  #46 (line in Coconut source)
        else:  #46 (line in Coconut source)
            _coconut.match_must_be_total(texture)  #46 (line in Coconut source)

else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('3 trans, sampler, texture', {"trans": 'Transformation', "sampler": 'Sampler', "texture": 'Texture[T.Any]', "return": 'Shade'})  #47 (line in Coconut source)
    def _shaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """A texture, after a transformation of the points that it's asked for."""  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 3:  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SolidTexture):  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_px = _coconut_match_temp_1[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                px = _coconut_match_set_name_px  #49 (line in Coconut source)

                layout, color = layoutOf(typeOfPixel(px)), bytesOf(px)  #50 (line in Coconut source)
                return Flat(color[:-1], color[-1]) if layout.hasAlpha else Flat(color, 255)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LinearGradientTexture):  #52 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LinearGradientTexture, 'LinearGradientTexture', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_3[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_3[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #52 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #52 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #52 (line in Coconut source)
                line = _coconut_match_set_name_line  #52 (line in Coconut source)

                start, end = line.lineX0, line.lineX1  #53 (line in Coconut source)
                dx, dy = end.x - start.x, end.y - start.y  #54 (line in Coconut source)
                size = (dx**2 + dy**2) or 1e-12  #55 (line in Coconut source)
                a, c, e, b, d, f = tuple(trans)  #56 (line in Coconut source)

                across, down = (a * dx + b * dy) / size, (c * dx + d * dy) / size  #58 (line in Coconut source)
                here = ((e - start.x) * dx + (f - start.y) * dy) / size + (across + down) / 2  #59 (line in Coconut source)
                ramp, layout = _ramp(gradient, sampler)  #60 (line in Coconut source)

                def row(x: int, y: int, amount: int) -> bytes:  #62 (line in Coconut source)
                    first = x * across + y * down + here  #63 (line in Coconut source)
                    if abs(across) < 1e-9:  #64 (line in Coconut source)
                        return ramp(first) * amount  #65 (line in Coconut source)
                    return b"".join((ramp(first + i * across) for i in range(amount)))  #66 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #62 (line in Coconut source)


                return Rows(row, layout)  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #69 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #69 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RadialGradientTexture):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RadialGradientTexture, 'RadialGradientTexture', 3)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_5[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_5[1]  #69 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_5[2]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #69 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #69 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #69 (line in Coconut source)
                center = _coconut_match_set_name_center  #69 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #69 (line in Coconut source)

                ramp, layout = _ramp(gradient, sampler)  #70 (line in Coconut source)
                return _coconut_tail_call_of(_by_points)(trans, layout, lambda x, y: ramp(hypot(x - center.x, y - center.y) / radius))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #72 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RadialGradientWithFocusTexture):  #72 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, RadialGradientWithFocusTexture, 'RadialGradientWithFocusTexture', 4)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_7[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_7[1]  #72 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_7[2]  #72 (line in Coconut source)
                        _coconut_match_set_name_focus = _coconut_match_temp_7[3]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #72 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #72 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #72 (line in Coconut source)
                center = _coconut_match_set_name_center  #72 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #72 (line in Coconut source)
                focus = _coconut_match_set_name_focus  #72 (line in Coconut source)

                ramp, layout = _ramp(gradient, sampler)  #73 (line in Coconut source)
                distance = _from_focus(radius, focus.x - center.x, focus.y - center.y)  #74 (line in Coconut source)
                return _coconut_tail_call_of(_by_points)(trans, layout, lambda x, y: ramp(distance(x - center.x, y - center.y)))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, WithSampler):  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, WithSampler, 'WithSampler', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_sampler = _coconut_match_temp_9[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_9[1]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #76 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #76 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #76 (line in Coconut source)

                return _coconut_tail_call_of(_shaded)(trans, sampler, inner)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #77 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, WithTextureTransform):  #77 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, WithTextureTransform, 'WithTextureTransform', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_11[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_11[1]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #77 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #77 (line in Coconut source)
                before = _coconut_match_set_name_before  #77 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #77 (line in Coconut source)

                return _coconut_tail_call_of(_shaded)(before.__mappend__(trans), sampler, inner)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SampledTexture):  #78 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, SampledTexture, 'SampledTexture', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_13[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #78 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #78 (line in Coconut source)
                img = _coconut_match_set_name_img  #78 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(trans, sampler, img, True)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, RawTexture):  #79 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, RawTexture, 'RawTexture', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_15[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #79 (line in Coconut source)
                img = _coconut_match_set_name_img  #79 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(trans, SamplerPad(), img, False)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ShaderTexture):  #80 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ShaderTexture, 'ShaderTexture', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_shader = _coconut_match_temp_17[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #80 (line in Coconut source)
                shader = _coconut_match_set_name_shader  #80 (line in Coconut source)

                return _coconut_tail_call_of(_by_points)(trans, layoutOf(typeOfPixel(shader(0.5, 0.5))), lambda x, y: bytesOf(shader(x, y)))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, PatternTexture):  #82 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, PatternTexture, 'PatternTexture', 5)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_19[4]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #82 (line in Coconut source)
                img = _coconut_match_set_name_img  #82 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(trans, SamplerRepeat(), img, True)  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ModulateTexture):  #83 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, ModulateTexture, 'ModulateTexture', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_21[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_21[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #83 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #83 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #83 (line in Coconut source)
                by = _coconut_match_set_name_by  #83 (line in Coconut source)

                colors, layout = _as_rows(_shaded(trans, sampler, inner))  #84 (line in Coconut source)
                amounts, _ = _as_rows(_shaded(trans, sampler, by))  #85 (line in Coconut source)
                return Rows(lambda x, y, size: modulated(colors(x, y, size), amounts(x, y, size), layout.size), layout)  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AlphaModulateTexture):  #87 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, AlphaModulateTexture, 'AlphaModulateTexture', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_23[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_23[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #87 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #87 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #87 (line in Coconut source)
                by = _coconut_match_set_name_by  #87 (line in Coconut source)

                colors, layout = _as_rows(_shaded(trans, sampler, inner))  #88 (line in Coconut source)
                alphas, _ = _as_rows(_shaded(trans, sampler, by))  #89 (line in Coconut source)
                if not layout.hasAlpha:  #90 (line in Coconut source)
                    return Rows(colors, layout)  #91 (line in Coconut source)
                last = layout.size - 1  #92 (line in Coconut source)
                return Rows(  #93 (line in Coconut source)
                    lambda x, y, size: b"".join(  #94 (line in Coconut source)
                        (colors(x, y, size)[i * layout.size:i * layout.size + last] + bytes([alpha,])  #95 (line in Coconut source)
                        for i, alpha in enumerate(alphas(x, y, size)))),  #96 (line in Coconut source)
                    layout)  #98 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shaded:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




if TYPE_CHECKING:  #102 (line in Coconut source)
    def _as_rows(shade: Shade) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[int, int, int], bytes], Layout]):  #102 (line in Coconut source)

        if _coconut.isinstance(shade, Rows):  #104 (line in Coconut source)
            row = shade.row  #104 (line in Coconut source)
            layout = shade.layout  #104 (line in Coconut source)
            return (row, layout)  #104 (line in Coconut source)
        if _coconut.isinstance(shade, Flat) and shade.opacity == 255:  #105 (line in Coconut source)
            _coconut_case_color_0 = shade.color  #105 (line in Coconut source)
            return (lambda _x, _y, size: _coconut_case_color_0 * size, Layout(len(_coconut_case_color_0), False))  #105 (line in Coconut source)
        if _coconut.isinstance(shade, Flat):  #106 (line in Coconut source)
            _coconut_case_color_1 = shade.color  #106 (line in Coconut source)
            opacity = shade.opacity  #106 (line in Coconut source)
            return (lambda _x, _y, size: (_coconut_case_color_1 + bytes([opacity,])) * size, Layout(len(_coconut_case_color_1) + 1, True))  #106 (line in Coconut source)


        raise _coconut.NotImplementedError  #102 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(shade: Shade) -> None:  #102 (line in Coconut source)
        if _coconut.isinstance(shade, Rows) or _coconut.isinstance(shade, Flat):  #102 (line in Coconut source)
            pass  #102 (line in Coconut source)
        else:  #102 (line in Coconut source)
            _coconut.match_must_be_total(shade)  #102 (line in Coconut source)

else:  #102 (line in Coconut source)
    @_coconut_match_params('1 shade', {"shade": 'Shade', "return": '(_coconut.typing.Tuple[_coconut.typing.Callable[[int, int, int], bytes], Layout])'})  #102 (line in Coconut source)
    def _as_rows(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Rows):  #104 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Rows and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Rows, 'Rows', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_25[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_layout = _coconut_match_temp_25[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                row = _coconut_match_set_name_row  #104 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #104 (line in Coconut source)

                return (row, layout)  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Flat):  #105 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Flat and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Flat, 'Flat', 2)  #105 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[1] == 255):  #105 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_27[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                color = _coconut_match_set_name_color  #105 (line in Coconut source)

                return (lambda _x, _y, size: color * size, Layout(len(color), False))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Flat):  #106 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Flat and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Flat, 'Flat', 2)  #106 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_29[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_29[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                color = _coconut_match_set_name_color  #106 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #106 (line in Coconut source)

                return (lambda _x, _y, size: (color + bytes([opacity,])) * size, Layout(len(color) + 1, True))  #106 (line in Coconut source)



        if _coconut_match_check_1 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_rows:', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




def _by_points(trans: Transformation, layout: Layout, func: _Points) -> Shade:  #109 (line in Coconut source)
    """A texture whose pixels each have the color of the point in the middle of them."""  #110 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #111 (line in Coconut source)

    def row(x: int, y: int, amount: int) -> bytes:  #113 (line in Coconut source)
        first_x, first_y = a * (x + 0.5) + c * (y + 0.5) + e, b * (x + 0.5) + d * (y + 0.5) + f  #114 (line in Coconut source)
        return b"".join((func(first_x + i * a, first_y + i * b) for i in range(amount)))  #115 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #113 (line in Coconut source)


    return Rows(row, layout)  #117 (line in Coconut source)


# Gradients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_points)  #109 (line in Coconut source)


def _ramp(gradient: Gradient, sampler: Sampler) -> (_coconut.typing.Tuple[_Ramp, Layout]):  #123 (line in Coconut source)
    """The colors of a gradient."""  #124 (line in Coconut source)
    stops = [(place, bytesOf(px)) for place, px in gradient]  #125 (line in Coconut source)

# (4096 colors are more than can be told apart)
    @lru_cache(maxsize=4097)  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def color(step: int) -> bytes:  #129 (line in Coconut source)
        at = step / 4096  #130 (line in Coconut source)
        after = next((i for i, (place, _) in enumerate(stops) if at < place), None)  #131 (line in Coconut source)
        if after is None:  #132 (line in Coconut source)
            return stops[-1][1]  #133 (line in Coconut source)
        elif after == 0:  #134 (line in Coconut source)
            return stops[0][1]  #135 (line in Coconut source)
        (start, one), (end, other) = stops[after - 1:after + 1]  #136 (line in Coconut source)
        return _coconut_tail_call_of(mixed)(int((at - start) / (end - start) * 255 + 0.5), one, other)  #137 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(color, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #128 (line in Coconut source)


    wrapped = _wrapped(sampler)  #139 (line in Coconut source)
    return (lambda at: color(int(wrapped(at) * 4096)), layoutOf(typeOfPixel(gradient[0][1])))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ramp)  #123 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    def _wrapped(sampler: Sampler) -> _coconut.typing.Callable[[float], float]:  #143 (line in Coconut source)
        """Somewhere that's between 0 and 1, for anywhere."""  #143 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SamplerPad, _coconut.typing.cast(SamplerPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #146 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_0):  #146 (line in Coconut source)
            return lambda at: min(1.0, max(0.0, at))  #146 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SamplerRepeat, _coconut.typing.cast(SamplerRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_1):  #147 (line in Coconut source)
            return lambda at: at % 1  #147 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SamplerReflect, _coconut.typing.cast(SamplerReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_2):  #148 (line in Coconut source)
            return lambda at: abs((at - 1) % 2 - 1)  #148 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(sampler: Sampler) -> None:  #143 (line in Coconut source)
        if _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerPad, 0)[0] or SamplerPad) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerRepeat, 0)[0] or SamplerRepeat) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerReflect, 0)[0] or SamplerReflect):  #143 (line in Coconut source)
            pass  #143 (line in Coconut source)
        else:  #143 (line in Coconut source)
            _coconut.match_must_be_total(sampler)  #143 (line in Coconut source)

else:  #143 (line in Coconut source)
    @_coconut_match_params('1 sampler', {"sampler": 'Sampler', "return": '_coconut.typing.Callable[[float], float]'})  #143 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """Somewhere that's between 0 and 1, for anywhere."""  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SamplerPad):  #146 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)

                return lambda at: min(1.0, max(0.0, at))  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SamplerRepeat):  #147 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)

                return lambda at: at % 1  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, SamplerReflect):  #148 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)

                return lambda at: abs((at - 1) % 2 - 1)  #148 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrapped:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def _from_focus(radius: float, focus_x: float, focus_y: float) -> _coconut.typing.Callable[[float, float], float]:  #151 (line in Coconut source)
    """How far a point is from the focus of a gradient to the edge of its circle, whose center is the origin."""  #152 (line in Coconut source)
# (the focus has to be inside)
    angle, inside = atan2(focus_y, focus_x), min(hypot(focus_x, focus_y), radius * 0.99)  #154 (line in Coconut source)
    fx, fy = inside * cos(angle), inside * sin(angle)  #155 (line in Coconut source)
    under = radius**2 - inside**2  #156 (line in Coconut source)

    def distance(x: float, y: float) -> float:  #158 (line in Coconut source)
        dx, dy = x - fx, y - fy  #159 (line in Coconut source)
        size = hypot(dx, dy)  #160 (line in Coconut source)
        if size == 0:  #161 (line in Coconut source)
            return 0.0  #162 (line in Coconut source)
# (the edge is where a line from the focus through the point leaves the circle)
        along = (fx * dx + fy * dy) / size  #164 (line in Coconut source)
        return size / (sqrt(along**2 + under) - along)  #165 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance, None, lambda: {"float": lambda: float})  #158 (line in Coconut source)


    return distance  #167 (line in Coconut source)


# Images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_focus)  #151 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _of_image(trans: Transformation, sampler: Sampler, img: Image[T.Any], is_smooth: bool) -> Shade:  #173 (line in Coconut source)
    """An image, whose pixels each are 1 wide and tall."""  #174 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #175 (line in Coconut source)
    layout, width, height = layoutOf(img.pixelType), img.imageWidth, img.imageHeight  #176 (line in Coconut source)
    size, raw = layout.size, img.imageData  #177 (line in Coconut source)
    column, line = _index(sampler, width), _index(sampler, height)  #178 (line in Coconut source)

    def pixel(x: int, y: int) -> bytes:  #180 (line in Coconut source)
        at = (line(y) * width + column(x)) * size  #181 (line in Coconut source)
        return raw[at:at + size]  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixel, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #180 (line in Coconut source)


    if (a, c, b, d) == (1, 0, 0, 1) and abs(e - round(e)) < 1e-6 and abs(f - round(f)) < 1e-6:  #184 (line in Coconut source)
        def copied(x: int, y: int, amount: int) -> bytes:  #185 (line in Coconut source)
            first, at = x + round(e), line(y + round(f)) * width  #186 (line in Coconut source)
            if first >= 0 and first + amount <= width:  #187 (line in Coconut source)
                return raw[(at + first) * size:(at + first + amount) * size]  #188 (line in Coconut source)
            return b"".join((pixel(i, y + round(f)) for i in range(first, first + amount)))  #189 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(copied, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #185 (line in Coconut source)


        return Rows(copied, layout)  #191 (line in Coconut source)
    elif not is_smooth:  #192 (line in Coconut source)
        return _coconut_tail_call_of(_by_points)(trans, layout, lambda x, y: pixel(floor(x), floor(y)))  #193 (line in Coconut source)

    def between(x: float, y: float) -> bytes:  #195 (line in Coconut source)
        """The colors of the four pixels around a point, by how near they are."""  #196 (line in Coconut source)
        left, top = floor(x - 0.5), floor(y - 0.5)  #197 (line in Coconut source)
        right_part, low_part = x - 0.5 - left, y - 0.5 - top  #198 (line in Coconut source)
        return bytes(  #199 (line in Coconut source)
            (int((p + (q - p) * right_part) * (1 - low_part) + (r + (s - r) * right_part) * low_part + 0.5)  #200 (line in Coconut source)
            for p,  #201 (line in Coconut source)
            q,  #202 (line in Coconut source)
            r,  #203 (line in Coconut source)
            s in zip(pixel(left, top), pixel(left + 1, top), pixel(left, top + 1), pixel(left + 1, top + 1))))  #204 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(between, None, lambda: {"float": lambda: float, "bytes": lambda: bytes})  #195 (line in Coconut source)


    return _coconut_tail_call_of(_by_points)(trans, layout, between)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_image)  #173 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    def _index(sampler: Sampler, size: int) -> _coconut.typing.Callable[[int], int]:  #210 (line in Coconut source)
        """Which row or column is seen at a place."""  #210 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SamplerPad, _coconut.typing.cast(SamplerPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_3):  #213 (line in Coconut source)
            return lambda i: 0 if i < 0 else size - 1 if i >= size else i  #213 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SamplerRepeat, _coconut.typing.cast(SamplerRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #214 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_4):  #214 (line in Coconut source)
            return lambda i: i % size  #214 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SamplerReflect, _coconut.typing.cast(SamplerReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #215 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_5):  #215 (line in Coconut source)
            return lambda i: i % (2 * size) if i % (2 * size) < size else 2 * size - 1 - i % (2 * size)  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #210 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(sampler: Sampler, size: int) -> None:  #210 (line in Coconut source)
        if _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerPad, 0)[0] or SamplerPad) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerRepeat, 0)[0] or SamplerRepeat) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerReflect, 0)[0] or SamplerReflect):  #210 (line in Coconut source)
            pass  #210 (line in Coconut source)
        else:  #210 (line in Coconut source)
            _coconut.match_must_be_total(sampler)  #210 (line in Coconut source)

else:  #210 (line in Coconut source)
    @_coconut_match_params('1 sampler, size', {"sampler": 'Sampler', "size": 'int', "return": '_coconut.typing.Callable[[int], int]'})  #210 (line in Coconut source)
    def _index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """Which row or column is seen at a place."""  #210 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_3:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SamplerPad):  #213 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_37  #213 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                size = _coconut_match_set_name_size  #213 (line in Coconut source)

                return lambda i: 0 if i < 0 else size - 1 if i >= size else i  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, SamplerRepeat):  #214 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_40  #214 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                size = _coconut_match_set_name_size  #214 (line in Coconut source)

                return lambda i: i % size  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, SamplerReflect):  #215 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_43  #215 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_match_check_3:  #215 (line in Coconut source)
                size = _coconut_match_set_name_size  #215 (line in Coconut source)

                return lambda i: i % (2 * size) if i % (2 * size) < size else 2 * size - 1 - i % (2 * size)  #215 (line in Coconut source)



        if _coconut_match_check_3 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _index:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




__all__ = ["Shade", "Flat", "Rows", "shaded"]  #218 (line in Coconut source)
