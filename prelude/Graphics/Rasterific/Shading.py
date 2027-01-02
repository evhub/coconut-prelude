#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb3ae375f

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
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
from prelude.Graphics.Rasterific.Transformations import identity  #35 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #35 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Sampler  #36 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerPad  #36 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerReflect  #36 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerRepeat  #36 (line in Coconut source)


class _coconut_union_Shade(_coconut.union_base):  #44 (line in Coconut source)
    """A texture that's ready to be drawn with: one color, or a function of x, y, and how many pixels there are after that."""  #45 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Flat], _coconut.typing.Type[Rows]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shade]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('Flat', 'Rows')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shade = _coconut.class_named(_coconut_py_str('Shade'))(_coconut_union_Shade)  #44 (line in Coconut source)
class Flat(_coconut_union_Shade, _coconut.NamedTuple("Flat", [("color", 'bytes'), ("opacity", 'int')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('color', 'opacity')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        color: bytes  #46 (line in Coconut source)
        opacity: int  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, opacity,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'opacity'))  #46 (line in Coconut source)
class Rows(_coconut_union_Shade, _coconut.NamedTuple("Rows", [("row", '_coconut.typing.Callable[[int, int, int], bytes]'), ("layout", 'Layout')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('row', 'layout')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        row: _coconut.typing.Callable[[int, int, int], bytes]  #47 (line in Coconut source)
        layout: Layout  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, layout,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'layout'))  #47 (line in Coconut source)


# What color there is at a distance along a gradient, and at a point
if TYPE_CHECKING:  #44 (line in Coconut source)
    Shade: _coconut.typing.TypeAlias = Flat | Rows  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Shade.__union_variants__ = (Flat, Rows)  #44 (line in Coconut source)
    _coconut_union_Shade.__union__ = _coconut_union_Shade  #44 (line in Coconut source)
    Shade = _coconut_union_Shade  #44 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    _Ramp = _coconut.TypeAliasType("_Ramp", '_coconut.typing.Callable[[float], bytes]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _Ramp = _coconut_type_alias('_Ramp', '_coconut.typing.Callable[[float], bytes]', _coconut.globals())  #51 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    _Points = _coconut.TypeAliasType("_Points", '_coconut.typing.Callable[[float, float], bytes]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _Points = _coconut_type_alias('_Points', '_coconut.typing.Callable[[float, float], bytes]', _coconut.globals())  #52 (line in Coconut source)



@_coconut_tco  #55 (line in Coconut source)
def shaded(texture: Texture[T.Any]) -> Shade:  #55 (line in Coconut source)
    return _coconut_tail_call_of(_shaded)(identity, SamplerPad(), texture)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shaded)  #55 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def _shaded(trans: Transformation, sampler: Sampler, texture: Texture[T.Any]) -> Shade:  #58 (line in Coconut source)
        """A texture, after a transformation of the points that it's asked for."""  #58 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #58 (line in Coconut source)
            if _coconut.isinstance(texture, _coconut.unhandled_data_type(SolidTexture, 1)[0] or SolidTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(LinearGradientTexture, 2)[0] or LinearGradientTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RadialGradientTexture, 3)[0] or RadialGradientTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RadialGradientWithFocusTexture, 4)[0] or RadialGradientWithFocusTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(WithSampler, 2)[0] or WithSampler) or _coconut.isinstance(texture, _coconut.unhandled_data_type(WithTextureTransform, 2)[0] or WithTextureTransform) or _coconut.isinstance(texture, _coconut.unhandled_data_type(SampledTexture, 1)[0] or SampledTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(RawTexture, 1)[0] or RawTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(ShaderTexture, 1)[0] or ShaderTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(PatternTexture, 5)[0] or PatternTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(ModulateTexture, 2)[0] or ModulateTexture) or _coconut.isinstance(texture, _coconut.unhandled_data_type(AlphaModulateTexture, 2)[0] or AlphaModulateTexture):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(texture)  #58 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LinearGradientTexture, 'LinearGradientTexture', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RadialGradientTexture, 'RadialGradientTexture', 3)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RadialGradientWithFocusTexture, 'RadialGradientWithFocusTexture', 4)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, WithSampler, 'WithSampler', 2)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithTextureTransform, 'WithTextureTransform', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, SampledTexture, 'SampledTexture', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RawTexture, 'RawTexture', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ShaderTexture, 'ShaderTexture', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, PatternTexture, 'PatternTexture', 5)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ModulateTexture, 'ModulateTexture', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, AlphaModulateTexture, 'AlphaModulateTexture', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(texture, SolidTexture):  #61 (line in Coconut source)
            px = _coconut.data_fields_tuple(_coconut.fields_of(SolidTexture)(texture))[0]  #61 (line in Coconut source)
            _coconut_case_layout_0, color = layoutOf(typeOfPixel(px)), bytesOf(px)  #62 (line in Coconut source)
            return Flat(color[:-1], color[-1]) if _coconut_case_layout_0.hasAlpha else Flat(color, 255)  #63 (line in Coconut source)
        if _coconut.isinstance(texture, LinearGradientTexture):  #64 (line in Coconut source)
            _coconut_case_gradient_0 = _coconut.data_fields_tuple(_coconut.fields_of(LinearGradientTexture)(texture))[0]  #64 (line in Coconut source)
            line = _coconut.data_fields_tuple(_coconut.fields_of(LinearGradientTexture)(texture))[1]  #64 (line in Coconut source)
            start, end = line.lineX0, line.lineX1  #65 (line in Coconut source)
            dx, dy = end.x - start.x, end.y - start.y  #66 (line in Coconut source)
            _coconut_case_size_0 = (dx**2 + dy**2) or 1e-12  #67 (line in Coconut source)
            a, c, e, _coconut_case_b_0, d, f = tuple(trans)  #68 (line in Coconut source)
            # (along is x * across + y * down + here)
            across, down = (a * dx + _coconut_case_b_0 * dy) / _coconut_case_size_0, (c * dx + d * dy) / _coconut_case_size_0  #70 (line in Coconut source)
            here = ((e - start.x) * dx + (f - start.y) * dy) / _coconut_case_size_0 + (across + down) / 2  #71 (line in Coconut source)
            _coconut_case_ramp_0, _coconut_case_layout_1 = _ramp(_coconut_case_gradient_0, sampler)  #72 (line in Coconut source)

            def row(x: int, y: int, amount: int) -> bytes:  #74 (line in Coconut source)
                first = x * across + y * down + here  #75 (line in Coconut source)
                if abs(across) < 1e-9:  #76 (line in Coconut source)
                    return _coconut_case_ramp_0(first) * amount  #77 (line in Coconut source)
                return b"".join((_coconut_case_ramp_0(first + i * across) for i in range(amount)))  #78 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #74 (line in Coconut source)


            return Rows(row, _coconut_case_layout_1)  #80 (line in Coconut source)
        if _coconut.isinstance(texture, RadialGradientTexture):  #81 (line in Coconut source)
            _coconut_case_gradient_1 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientTexture)(texture))[0]  #81 (line in Coconut source)
            _coconut_case_center_0 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientTexture)(texture))[1]  #81 (line in Coconut source)
            _coconut_case_radius_0 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientTexture)(texture))[2]  #81 (line in Coconut source)
            _coconut_case_ramp_1, _coconut_case_layout_2 = _ramp(_coconut_case_gradient_1, sampler)  #82 (line in Coconut source)
            return _by_points(  #83 (line in Coconut source)
                trans, _coconut_case_layout_2, lambda x, y: _coconut_case_ramp_1(hypot(x - _coconut_case_center_0.x, y - _coconut_case_center_0.y) / _coconut_case_radius_0))  #84 (line in Coconut source)
        if _coconut.isinstance(texture, RadialGradientWithFocusTexture):  #89 (line in Coconut source)
            _coconut_case_gradient_2 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientWithFocusTexture)(texture))[0]  #89 (line in Coconut source)
            _coconut_case_center_1 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientWithFocusTexture)(texture))[1]  #89 (line in Coconut source)
            _coconut_case_radius_1 = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientWithFocusTexture)(texture))[2]  #89 (line in Coconut source)
            focus = _coconut.data_fields_tuple(_coconut.fields_of(RadialGradientWithFocusTexture)(texture))[3]  #89 (line in Coconut source)
            _coconut_case_ramp_2, _coconut_case_layout_3 = _ramp(_coconut_case_gradient_2, sampler)  #91 (line in Coconut source)
            distance = _from_focus(_coconut_case_radius_1, focus.x - _coconut_case_center_1.x, focus.y - _coconut_case_center_1.y)  #92 (line in Coconut source)
            return _by_points(  #93 (line in Coconut source)
                trans, _coconut_case_layout_3, lambda x, y: _coconut_case_ramp_2(distance(x - _coconut_case_center_1.x, y - _coconut_case_center_1.y)))  #94 (line in Coconut source)
        if _coconut.isinstance(texture, WithSampler):  #96 (line in Coconut source)
            _coconut_case_sampler_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithSampler)(texture))[0]  #96 (line in Coconut source)
            _coconut_case_inner_0 = _coconut.data_fields_tuple(_coconut.fields_of(WithSampler)(texture))[1]  #96 (line in Coconut source)
            return _shaded(trans, _coconut_case_sampler_0, _coconut_case_inner_0)  #96 (line in Coconut source)
        if _coconut.isinstance(texture, WithTextureTransform):  #100 (line in Coconut source)
            before = _coconut.data_fields_tuple(_coconut.fields_of(WithTextureTransform)(texture))[0]  #100 (line in Coconut source)
            _coconut_case_inner_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithTextureTransform)(texture))[1]  #100 (line in Coconut source)
            return _shaded(before.__mappend__(trans), sampler, _coconut_case_inner_1)  #101 (line in Coconut source)
        if _coconut.isinstance(texture, SampledTexture):  #102 (line in Coconut source)
            _coconut_case_img_0 = _coconut.data_fields_tuple(_coconut.fields_of(SampledTexture)(texture))[0]  #102 (line in Coconut source)
            return _of_image(trans, sampler, _coconut_case_img_0, True)  #102 (line in Coconut source)
        if _coconut.isinstance(texture, RawTexture):  #103 (line in Coconut source)
            _coconut_case_img_1 = _coconut.data_fields_tuple(_coconut.fields_of(RawTexture)(texture))[0]  #103 (line in Coconut source)
            return _of_image(trans, SamplerPad(), _coconut_case_img_1, False)  #103 (line in Coconut source)
        if _coconut.isinstance(texture, ShaderTexture):  #104 (line in Coconut source)
            shader = _coconut.data_fields_tuple(_coconut.fields_of(ShaderTexture)(texture))[0]  #104 (line in Coconut source)
            return _by_points(  #105 (line in Coconut source)
                trans,  #106 (line in Coconut source)
                layoutOf(typeOfPixel(shader(0.5, 0.5))),  #107 (line in Coconut source)
                lambda x, y: bytesOf(shader(x, y)))  #108 (line in Coconut source)
        if _coconut.isinstance(texture, PatternTexture):  #110 (line in Coconut source)
            _coconut_case_img_2 = _coconut.data_fields_tuple(_coconut.fields_of(PatternTexture)(texture))[4]  #110 (line in Coconut source)
            return _of_image(  #110 (line in Coconut source)
                trans, SamplerRepeat(), _coconut_case_img_2, True)  #111 (line in Coconut source)
        if _coconut.isinstance(texture, ModulateTexture):  #113 (line in Coconut source)
            _coconut_case_inner_2 = _coconut.data_fields_tuple(_coconut.fields_of(ModulateTexture)(texture))[0]  #113 (line in Coconut source)
            _coconut_case_by_0 = _coconut.data_fields_tuple(_coconut.fields_of(ModulateTexture)(texture))[1]  #113 (line in Coconut source)
            _coconut_case_colors_0, _coconut_case_layout_4 = _as_rows(_shaded(trans, sampler, _coconut_case_inner_2))  #114 (line in Coconut source)
            amounts, _coconut_case___0 = _as_rows(_shaded(trans, sampler, _coconut_case_by_0))  #115 (line in Coconut source)
            return Rows(  #116 (line in Coconut source)
                lambda x, y, size: modulated(  #117 (line in Coconut source)
                    _coconut_case_colors_0(x, y, size), amounts(x, y, size), _coconut_case_layout_4.size)  #118 (line in Coconut source)
                , _coconut_case_layout_4)  #119 (line in Coconut source)
        if _coconut.isinstance(texture, AlphaModulateTexture):  #122 (line in Coconut source)
            _coconut_case_inner_3 = _coconut.data_fields_tuple(_coconut.fields_of(AlphaModulateTexture)(texture))[0]  #122 (line in Coconut source)
            _coconut_case_by_1 = _coconut.data_fields_tuple(_coconut.fields_of(AlphaModulateTexture)(texture))[1]  #122 (line in Coconut source)
            _coconut_case_colors_1, _coconut_case_layout_5 = _as_rows(_shaded(trans, sampler, _coconut_case_inner_3))  #123 (line in Coconut source)
            alphas, _coconut_case___1 = _as_rows(_shaded(trans, sampler, _coconut_case_by_1))  #124 (line in Coconut source)
            if not _coconut_case_layout_5.hasAlpha:  #125 (line in Coconut source)
                return Rows(_coconut_case_colors_1, _coconut_case_layout_5)  #126 (line in Coconut source)
            last = _coconut_case_layout_5.size - 1  #127 (line in Coconut source)
            return Rows(  #128 (line in Coconut source)
                lambda x, y, size: b"".join(  #129 (line in Coconut source)
                    (_coconut_case_colors_1(x, y, size)[i * _coconut_case_layout_5.size:i * _coconut_case_layout_5.size + last] + bytes(  #130 (line in Coconut source)
                        [alpha,])  #131 (line in Coconut source)
                    for i, alpha in enumerate(alphas(x, y, size))))  #133 (line in Coconut source)
                , _coconut_case_layout_5)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('3 trans, sampler, texture', {"trans": 'Transformation', "sampler": 'Sampler', "texture": 'Texture[T.Any]', "return": 'Shade'})  #58 (line in Coconut source)
    def _shaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """A texture, after a transformation of the points that it's asked for."""  #58 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 3:  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SolidTexture if TYPE_CHECKING or _coconut_type(SolidTexture) is _coconut_type else _coconut_checkable(SolidTexture)):  #61 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SolidTexture, 'SolidTexture', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_px = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SolidTexture, 'SolidTexture', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                px = _coconut_match_set_name_px  #61 (line in Coconut source)

                layout, color = layoutOf(typeOfPixel(px)), bytesOf(px)  #62 (line in Coconut source)
                return Flat(color[:-1], color[-1]) if layout.hasAlpha else Flat(color, 255)  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LinearGradientTexture if TYPE_CHECKING or _coconut_type(LinearGradientTexture) is _coconut_type else _coconut_checkable(LinearGradientTexture)):  #64 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LinearGradientTexture, 'LinearGradientTexture', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_3[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_3[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, LinearGradientTexture, 'LinearGradientTexture', 2, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #64 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #64 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #64 (line in Coconut source)
                line = _coconut_match_set_name_line  #64 (line in Coconut source)

                start, end = line.lineX0, line.lineX1  #65 (line in Coconut source)
                dx, dy = end.x - start.x, end.y - start.y  #66 (line in Coconut source)
                size = (dx**2 + dy**2) or 1e-12  #67 (line in Coconut source)
                a, c, e, b, d, f = tuple(trans)  #68 (line in Coconut source)

                across, down = (a * dx + b * dy) / size, (c * dx + d * dy) / size  #70 (line in Coconut source)
                here = ((e - start.x) * dx + (f - start.y) * dy) / size + (across + down) / 2  #71 (line in Coconut source)
                ramp, layout = _ramp(gradient, sampler)  #72 (line in Coconut source)

                def row(x: int, y: int, amount: int) -> bytes:  #74 (line in Coconut source)
                    first = x * across + y * down + here  #75 (line in Coconut source)
                    if abs(across) < 1e-9:  #76 (line in Coconut source)
                        return ramp(first) * amount  #77 (line in Coconut source)
                    return b"".join((ramp(first + i * across) for i in range(amount)))  #78 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #74 (line in Coconut source)


                return Rows(row, layout)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RadialGradientTexture if TYPE_CHECKING or _coconut_type(RadialGradientTexture) is _coconut_type else _coconut_checkable(RadialGradientTexture)):  #81 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RadialGradientTexture, 'RadialGradientTexture', 3)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_5[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_5[1]  #81 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_5[2]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #81 (line in Coconut source)
                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, RadialGradientTexture, 'RadialGradientTexture', 3, ())  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #81 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #81 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #81 (line in Coconut source)
                center = _coconut_match_set_name_center  #81 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #81 (line in Coconut source)

                ramp, layout = _ramp(gradient, sampler)  #82 (line in Coconut source)
                return _coconut_tail_call_of(_by_points)(  #83 (line in Coconut source)
                    trans, layout, lambda x, y: ramp(hypot(x - center.x, y - center.y) / radius))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #86 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6,  #86 (line in Coconut source)
                    RadialGradientWithFocusTexture if TYPE_CHECKING or _coconut_type(RadialGradientWithFocusTexture) is _coconut_type else _coconut_checkable(RadialGradientWithFocusTexture)):  #89 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, RadialGradientWithFocusTexture, 'RadialGradientWithFocusTexture', 4)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_gradient = _coconut_match_temp_7[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_7[1]  #86 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_7[2]  #86 (line in Coconut source)
                        _coconut_match_set_name_focus = _coconut_match_temp_7[3]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, RadialGradientWithFocusTexture, 'RadialGradientWithFocusTexture', 4, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #86 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #86 (line in Coconut source)
                gradient = _coconut_match_set_name_gradient  #86 (line in Coconut source)
                center = _coconut_match_set_name_center  #86 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #86 (line in Coconut source)
                focus = _coconut_match_set_name_focus  #86 (line in Coconut source)

                ramp, layout = _ramp(gradient, sampler)  #91 (line in Coconut source)
                distance = _from_focus(radius, focus.x - center.x, focus.y - center.y)  #92 (line in Coconut source)
                return _coconut_tail_call_of(_by_points)(  #93 (line in Coconut source)
                    trans, layout, lambda x, y: ramp(distance(x - center.x, y - center.y)))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, WithSampler if TYPE_CHECKING or _coconut_type(WithSampler) is _coconut_type else _coconut_checkable(WithSampler)):  #96 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, WithSampler, 'WithSampler', 2)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_sampler = _coconut_match_temp_9[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_9[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #96 (line in Coconut source)
                        _coconut_match_check_0 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, WithSampler, 'WithSampler', 2, ())  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #96 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #96 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #96 (line in Coconut source)

                return _coconut_tail_call_of(_shaded)(trans, sampler, inner)  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10,  #97 (line in Coconut source)
                    WithTextureTransform if TYPE_CHECKING or _coconut_type(WithTextureTransform) is _coconut_type else _coconut_checkable(WithTextureTransform)):  #100 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, WithTextureTransform, 'WithTextureTransform', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_11[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_11[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, WithTextureTransform, 'WithTextureTransform', 2, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #97 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #97 (line in Coconut source)
                before = _coconut_match_set_name_before  #97 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #97 (line in Coconut source)

                return _coconut_tail_call_of(_shaded)(before.__mappend__(trans), sampler, inner)  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #102 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SampledTexture if TYPE_CHECKING or _coconut_type(SampledTexture) is _coconut_type else _coconut_checkable(SampledTexture)):  #102 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, SampledTexture, 'SampledTexture', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_13[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #102 (line in Coconut source)
                        _coconut_match_check_0 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, SampledTexture, 'SampledTexture', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #102 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #102 (line in Coconut source)
                img = _coconut_match_set_name_img  #102 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(trans, sampler, img, True)  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, RawTexture if TYPE_CHECKING or _coconut_type(RawTexture) is _coconut_type else _coconut_checkable(RawTexture)):  #103 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, RawTexture, 'RawTexture', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #103 (line in Coconut source)
                        _coconut_match_check_0 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, RawTexture, 'RawTexture', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #103 (line in Coconut source)
                img = _coconut_match_set_name_img  #103 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(trans, SamplerPad(), img, False)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ShaderTexture if TYPE_CHECKING or _coconut_type(ShaderTexture) is _coconut_type else _coconut_checkable(ShaderTexture)):  #104 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ShaderTexture, 'ShaderTexture', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_shader = _coconut_match_temp_17[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #104 (line in Coconut source)
                        _coconut_match_check_0 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, ShaderTexture, 'ShaderTexture', 1, ())  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #104 (line in Coconut source)
                shader = _coconut_match_set_name_shader  #104 (line in Coconut source)

                return _coconut_tail_call_of(_by_points)(  #105 (line in Coconut source)
                    trans,  #106 (line in Coconut source)
                    layoutOf(typeOfPixel(shader(0.5, 0.5))),  #107 (line in Coconut source)
                    lambda x, y: bytesOf(shader(x, y)))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, PatternTexture if TYPE_CHECKING or _coconut_type(PatternTexture) is _coconut_type else _coconut_checkable(PatternTexture)):  #110 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, PatternTexture, 'PatternTexture', 5)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_19[4]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, PatternTexture, 'PatternTexture', 5, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #110 (line in Coconut source)
                img = _coconut_match_set_name_img  #110 (line in Coconut source)

                return _coconut_tail_call_of(_of_image)(  #110 (line in Coconut source)
                    trans, SamplerRepeat(), img, True)  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #113 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ModulateTexture if TYPE_CHECKING or _coconut_type(ModulateTexture) is _coconut_type else _coconut_checkable(ModulateTexture)):  #113 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, ModulateTexture, 'ModulateTexture', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_21[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_21[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #113 (line in Coconut source)
                        _coconut_match_check_0 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, ModulateTexture, 'ModulateTexture', 2, ())  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #113 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #113 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #113 (line in Coconut source)
                by = _coconut_match_set_name_by  #113 (line in Coconut source)

                colors, layout = _as_rows(_shaded(trans, sampler, inner))  #114 (line in Coconut source)
                amounts, _ = _as_rows(_shaded(trans, sampler, by))  #115 (line in Coconut source)
                return Rows(  #116 (line in Coconut source)
                    lambda x, y, size: modulated(  #117 (line in Coconut source)
                        colors(x, y, size), amounts(x, y, size), layout.size),  #118 (line in Coconut source)
                    layout)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("trans" not in _coconut_match_kwargs) and ("sampler" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_trans = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_set_name_sampler = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AlphaModulateTexture if TYPE_CHECKING or _coconut_type(AlphaModulateTexture) is _coconut_type else _coconut_checkable(AlphaModulateTexture)):  #122 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, AlphaModulateTexture, 'AlphaModulateTexture', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_23[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_23[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #122 (line in Coconut source)
                        _coconut_match_check_0 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, AlphaModulateTexture, 'AlphaModulateTexture', 2, ())  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                trans = _coconut_match_set_name_trans  #122 (line in Coconut source)
                sampler = _coconut_match_set_name_sampler  #122 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #122 (line in Coconut source)
                by = _coconut_match_set_name_by  #122 (line in Coconut source)

                colors, layout = _as_rows(_shaded(trans, sampler, inner))  #123 (line in Coconut source)
                alphas, _ = _as_rows(_shaded(trans, sampler, by))  #124 (line in Coconut source)
                if not layout.hasAlpha:  #125 (line in Coconut source)
                    return Rows(colors, layout)  #126 (line in Coconut source)
                last = layout.size - 1  #127 (line in Coconut source)
                return Rows(  #128 (line in Coconut source)
                    lambda x, y, size: b"".join(  #129 (line in Coconut source)
                        (colors(x, y, size)[i * layout.size:i * layout.size + last] + bytes(  #130 (line in Coconut source)
                            [alpha,])  #131 (line in Coconut source)
                        for i, alpha in enumerate(alphas(x, y, size)))),  #133 (line in Coconut source)
                    layout)  #135 (line in Coconut source)



        if not _coconut_match_check_0:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shaded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #58 (line in Coconut source)




if TYPE_CHECKING:  #139 (line in Coconut source)
    def _as_rows(shade: Shade) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[int, int, int], bytes], Layout]):  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(shade, Rows) or _coconut.isinstance(shade, Flat):  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(shade)  #139 (line in Coconut source)
        if _coconut.isinstance(shade, Rows):  #141 (line in Coconut source)
            row = shade.row  #141 (line in Coconut source)
            layout = shade.layout  #141 (line in Coconut source)
            return (row, layout)  #141 (line in Coconut source)
        if _coconut.isinstance(shade, Flat) and shade.opacity == 255:  #142 (line in Coconut source)
            _coconut_case_color_0 = shade.color  #142 (line in Coconut source)
            return (lambda _x, _y, size: _coconut_case_color_0 * size, Layout(len(_coconut_case_color_0), False))  #142 (line in Coconut source)
        if _coconut.isinstance(shade, Flat):  #143 (line in Coconut source)
            _coconut_case_color_1 = shade.color  #143 (line in Coconut source)
            opacity = shade.opacity  #143 (line in Coconut source)
            return (lambda _x, _y, size: (_coconut_case_color_1 + bytes([opacity,])) * size, Layout(len(_coconut_case_color_1) + 1, True))  #144 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_match_params('1 shade', {"shade": 'Shade', "return": '(_coconut.typing.Tuple[_coconut.typing.Callable[[int, int, int], bytes], Layout])'})  #139 (line in Coconut source)
    def _as_rows(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Rows):  #141 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Rows and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Rows, 'Rows', 2)  #141 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_25[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_layout = _coconut_match_temp_25[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                row = _coconut_match_set_name_row  #141 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #141 (line in Coconut source)

                return (row, layout)  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if not TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Flat)) if _coconut_match_args_len == 1 else False  #142 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #142 (line in Coconut source)
                if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Flat)):  #142 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Flat and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Flat, 'Flat', 2)  #142 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[1] == 255):  #142 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_27[0]  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_1 = True  #142 (line in Coconut source)
                if _coconut_match_check_1:  #142 (line in Coconut source)
                    color = _coconut_match_set_name_color  #142 (line in Coconut source)

                    return (lambda _x, _y, size: color * size, Layout(len(color), False))  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #144 (line in Coconut source)
                if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #143 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, Flat)):  #143 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Flat and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Flat, 'Flat', 2)  #143 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #143 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_29[0]  #143 (line in Coconut source)
                            _coconut_match_set_name_opacity = _coconut_match_temp_29[1]  #143 (line in Coconut source)
                            if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                _coconut_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_match_check_1:  #143 (line in Coconut source)
                    color = _coconut_match_set_name_color  #143 (line in Coconut source)
                    opacity = _coconut_match_set_name_opacity  #143 (line in Coconut source)

                    return (lambda _x, _y, size: (color + bytes([opacity,])) * size, Layout(len(color) + 1, True))  #144 (line in Coconut source)



        if _coconut_match_check_1 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_rows', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




def _by_points(trans: Transformation, layout: Layout, func: _Points) -> Shade:  #148 (line in Coconut source)
    """A texture whose pixels each have the color of the point in the middle of them."""  #149 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #150 (line in Coconut source)

    def row(x: int, y: int, amount: int) -> bytes:  #152 (line in Coconut source)
        first_x, first_y = (  #153 (line in Coconut source)
            a * (x + 0.5) + c * (y + 0.5) + e, b * (x + 0.5) + d * (y + 0.5) + f)  #154 (line in Coconut source)
        return b"".join((func(first_x + i * a, first_y + i * b) for i in range(amount)))  #156 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #152 (line in Coconut source)


    return Rows(row, layout)  #158 (line in Coconut source)


# Gradients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_points)  #148 (line in Coconut source)


def _ramp(gradient: Gradient, sampler: Sampler) -> (_coconut.typing.Tuple[_Ramp, Layout]):  #164 (line in Coconut source)
    """The colors of a gradient."""  #165 (line in Coconut source)
    stops = [(place, bytesOf(px)) for place, px in gradient]  #166 (line in Coconut source)

    # (4096 colors are more than can be told apart)
    @lru_cache(maxsize=4097)  #169 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "bytes": lambda: not TYPE_CHECKING and bytes})  #170 (line in Coconut source)
    def color(step: int) -> bytes:  #170 (line in Coconut source)
        at = step / 4096  #171 (line in Coconut source)
        after = next((i for i, (place, _) in enumerate(stops) if at < place), None)  #172 (line in Coconut source)
        if after is None:  #173 (line in Coconut source)
            return stops[-1][1]  #174 (line in Coconut source)
        elif after == 0:  #175 (line in Coconut source)
            return stops[0][1]  #176 (line in Coconut source)
        (start, one), (end, other) = stops[after - 1:after + 1]  #177 (line in Coconut source)
        return _coconut_tail_call_of(mixed)(int((at - start) / (end - start) * 255 + 0.5), one, other)  #178 (line in Coconut source)


    wrapped = _wrapped(sampler)  #180 (line in Coconut source)
    return (lambda at: color(int(wrapped(at) * 4096)), layoutOf(typeOfPixel(gradient[0][1])))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ramp)  #164 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    def _wrapped(sampler: Sampler) -> _coconut.typing.Callable[[float], float]:  #184 (line in Coconut source)
        """Somewhere that's between 0 and 1, for anywhere."""  #184 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #184 (line in Coconut source)
            if _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerPad, 0)[0] or SamplerPad) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerRepeat, 0)[0] or SamplerRepeat) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerReflect, 0)[0] or SamplerReflect):  #184 (line in Coconut source)
                pass  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                _coconut.match_must_be_total(sampler)  #184 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SamplerPad, _coconut.typing.cast(SamplerPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_0):  #187 (line in Coconut source)
            return lambda at: min(1.0, max(0.0, at))  #187 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SamplerRepeat, _coconut.typing.cast(SamplerRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_1):  #188 (line in Coconut source)
            return lambda at: at % 1  #188 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SamplerReflect, _coconut.typing.cast(SamplerReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_2):  #189 (line in Coconut source)
            return lambda at: abs((at - 1) % 2 - 1)  #189 (line in Coconut source)


        raise _coconut.NotImplementedError  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    @_coconut_match_params('1 sampler', {"sampler": 'Sampler', "return": '_coconut.typing.Callable[[float], float]'})  #184 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """Somewhere that's between 0 and 1, for anywhere."""  #184 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SamplerPad if TYPE_CHECKING or _coconut_type(SamplerPad) is _coconut_type else _coconut_checkable(SamplerPad)):  #187 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #187 (line in Coconut source)
                        _coconut_match_check_2 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, SamplerPad, 'SamplerPad', 0, ())  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)

                return lambda at: min(1.0, max(0.0, at))  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SamplerRepeat if TYPE_CHECKING or _coconut_type(SamplerRepeat) is _coconut_type else _coconut_checkable(SamplerRepeat)):  #188 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_2 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #188 (line in Coconut source)
                        _coconut_match_check_2 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, SamplerRepeat, 'SamplerRepeat', 0, ())  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)

                return lambda at: at % 1  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, SamplerReflect if TYPE_CHECKING or _coconut_type(SamplerReflect) is _coconut_type else _coconut_checkable(SamplerReflect)):  #189 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_2 = True  #189 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #189 (line in Coconut source)
                        _coconut_match_check_2 = None  #189 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, SamplerReflect, 'SamplerReflect', 0, ())  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)

                return lambda at: abs((at - 1) % 2 - 1)  #189 (line in Coconut source)



        if not _coconut_match_check_2:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #184 (line in Coconut source)




def _from_focus(  #192 (line in Coconut source)
    radius: float,  #193 (line in Coconut source)
    focus_x: float,  #194 (line in Coconut source)
    focus_y: float) -> _coconut.typing.Callable[[float, float], float]:  #195 (line in Coconut source)
    """How far a point is from the focus of a gradient to the edge of its circle, whose center is the origin."""  #197 (line in Coconut source)
    # (the focus has to be inside)
    angle, inside = atan2(focus_y, focus_x), min(hypot(focus_x, focus_y), radius * 0.99)  #199 (line in Coconut source)
    fx, fy = inside * cos(angle), inside * sin(angle)  #200 (line in Coconut source)
    under = radius**2 - inside**2  #201 (line in Coconut source)

    def distance(x: float, y: float) -> float:  #203 (line in Coconut source)
        dx, dy = x - fx, y - fy  #204 (line in Coconut source)
        size = hypot(dx, dy)  #205 (line in Coconut source)
        if size == 0:  #206 (line in Coconut source)
            return 0.0  #207 (line in Coconut source)
        # (the edge is where a line from the focus through the point leaves the circle)
        along = (fx * dx + fy * dy) / size  #209 (line in Coconut source)
        return size / (sqrt(along**2 + under) - along)  #210 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance, None, lambda: {"float": lambda: float})  #203 (line in Coconut source)


    return distance  #212 (line in Coconut source)


# Images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_focus)  #192 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _of_image(  #218 (line in Coconut source)
    trans: Transformation,  #219 (line in Coconut source)
    sampler: Sampler,  #220 (line in Coconut source)
    img: Image[T.Any],  #221 (line in Coconut source)
    is_smooth: bool  #222 (line in Coconut source)
    ) -> Shade:  #223 (line in Coconut source)
    """An image, whose pixels each are 1 wide and tall."""  #224 (line in Coconut source)
    a, c, e, b, d, f = tuple(trans)  #225 (line in Coconut source)
    layout, width, height = layoutOf(img.pixelType), img.imageWidth, img.imageHeight  #226 (line in Coconut source)
    size, raw = layout.size, img.imageData  #227 (line in Coconut source)
    column, line = _index(sampler, width), _index(sampler, height)  #228 (line in Coconut source)

    def pixel(x: int, y: int) -> bytes:  #230 (line in Coconut source)
        at = (line(y) * width + column(x)) * size  #231 (line in Coconut source)
        return raw[at:at + size]  #232 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixel, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #230 (line in Coconut source)


    if (  #234 (line in Coconut source)
        (a, c, b, d) == (1, 0, 0, 1)  #235 (line in Coconut source)
        and abs(e - round(e)) < 1e-6  #236 (line in Coconut source)
        and abs(f - round(f)) < 1e-6):  #237 (line in Coconut source)
        def copied(x: int, y: int, amount: int) -> bytes:  #239 (line in Coconut source)
            first, at = x + round(e), line(y + round(f)) * width  #240 (line in Coconut source)
            if first >= 0 and first + amount <= width:  #241 (line in Coconut source)
                return raw[(at + first) * size:(at + first + amount) * size]  #242 (line in Coconut source)
            return b"".join((pixel(i, y + round(f)) for i in range(first, first + amount)))  #243 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(copied, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #239 (line in Coconut source)


        return Rows(copied, layout)  #245 (line in Coconut source)
    elif not is_smooth:  #246 (line in Coconut source)
        return _coconut_tail_call_of(_by_points)(trans, layout, lambda x, y: pixel(floor(x), floor(y)))  #247 (line in Coconut source)

    def between(x: float, y: float) -> bytes:  #249 (line in Coconut source)
        """The colors of the four pixels around a point, by how near they are."""  #250 (line in Coconut source)
        left, top = floor(x - 0.5), floor(y - 0.5)  #251 (line in Coconut source)
        right_part, low_part = x - 0.5 - left, y - 0.5 - top  #252 (line in Coconut source)
        return bytes(  #253 (line in Coconut source)
            (int(  #254 (line in Coconut source)
                (p + (q - p) * right_part) * (1 - low_part)  #255 (line in Coconut source)
                + (r + (s - r) * right_part) * low_part  #256 (line in Coconut source)
                + 0.5)  #257 (line in Coconut source)
            for p,  #259 (line in Coconut source)
            q,  #260 (line in Coconut source)
            r,  #261 (line in Coconut source)
            s in zip(  #262 (line in Coconut source)
                pixel(left, top),  #263 (line in Coconut source)
                pixel(left + 1, top),  #264 (line in Coconut source)
                pixel(left, top + 1),  #265 (line in Coconut source)
                pixel(left + 1, top + 1))))  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(between, None, lambda: {"float": lambda: float, "bytes": lambda: bytes})  #249 (line in Coconut source)


    return _coconut_tail_call_of(_by_points)(trans, layout, between)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_image)  #218 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    def _index(sampler: Sampler, size: int) -> _coconut.typing.Callable[[int], int]:  #273 (line in Coconut source)
        """Which row or column is seen at a place."""  #273 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #273 (line in Coconut source)
            if _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerPad, 0)[0] or SamplerPad) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerRepeat, 0)[0] or SamplerRepeat) or _coconut.isinstance(sampler, _coconut.unhandled_data_type(SamplerReflect, 0)[0] or SamplerReflect):  #273 (line in Coconut source)
                pass  #273 (line in Coconut source)
            else:  #273 (line in Coconut source)
                _coconut.match_must_be_total(sampler)  #273 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SamplerPad, _coconut.typing.cast(SamplerPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #276 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_3):  #276 (line in Coconut source)
            return lambda i: 0 if i < 0 else size - 1 if i >= size else i  #276 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SamplerRepeat, _coconut.typing.cast(SamplerRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #277 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_4):  #277 (line in Coconut source)
            return lambda i: i % size  #277 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SamplerReflect, _coconut.typing.cast(SamplerReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.is_instance(sampler, _coconut_case_instance_5):  #278 (line in Coconut source)
            return lambda i: i % (2 * size) if i % (  #278 (line in Coconut source)
                2 * size  #279 (line in Coconut source)
                ) < size else 2 * size - 1 - i % (2 * size)  #280 (line in Coconut source)


        raise _coconut.NotImplementedError  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_match_params('1 sampler, size', {"sampler": 'Sampler', "size": 'int', "return": '_coconut.typing.Callable[[int], int]'})  #273 (line in Coconut source)
    def _index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """Which row or column is seen at a place."""  #273 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SamplerPad if TYPE_CHECKING or _coconut_type(SamplerPad) is _coconut_type else _coconut_checkable(SamplerPad)):  #276 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, SamplerPad, 'SamplerPad', 0)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_37  #276 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_3 = True  #276 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #276 (line in Coconut source)
                        _coconut_match_check_3 = None  #276 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, SamplerPad, 'SamplerPad', 0, ())  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                size = _coconut_match_set_name_size  #276 (line in Coconut source)

                return lambda i: 0 if i < 0 else size - 1 if i >= size else i  #276 (line in Coconut source)

        if not _coconut_match_check_3:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, SamplerRepeat if TYPE_CHECKING or _coconut_type(SamplerRepeat) is _coconut_type else _coconut_checkable(SamplerRepeat)):  #277 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, SamplerRepeat, 'SamplerRepeat', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_40  #277 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_3 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #277 (line in Coconut source)
                        _coconut_match_check_3 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_39, SamplerRepeat, 'SamplerRepeat', 0, ())  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                size = _coconut_match_set_name_size  #277 (line in Coconut source)

                return lambda i: i % size  #277 (line in Coconut source)

        if not _coconut_match_check_3:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, SamplerReflect if TYPE_CHECKING or _coconut_type(SamplerReflect) is _coconut_type else _coconut_checkable(SamplerReflect)):  #278 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, SamplerReflect, 'SamplerReflect', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_43  #278 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_3 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #278 (line in Coconut source)
                        _coconut_match_check_3 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_42, SamplerReflect, 'SamplerReflect', 0, ())  #278 (line in Coconut source)
            if _coconut_match_check_3:  #278 (line in Coconut source)
                size = _coconut_match_set_name_size  #278 (line in Coconut source)

                return lambda i: i % (2 * size) if i % (  #278 (line in Coconut source)
                    2 * size  #279 (line in Coconut source)
                    ) < size else 2 * size - 1 - i % (2 * size)  #280 (line in Coconut source)



        if not _coconut_match_check_3:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _index', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #273 (line in Coconut source)




__all__ = ["Shade", "Flat", "Rows", "shaded"]  #283 (line in Coconut source)
