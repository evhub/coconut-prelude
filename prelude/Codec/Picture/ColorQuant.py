#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9912257

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/Picture/ColorQuant.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.ColorQuant: images with only as many colors as a palette has.

    indices, palette = palettize(defaultPaletteOptions, img)
    encodeGifImageWithPalette(indices, palette)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifDisposalMethod  #11 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifFrame  #11 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #12 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #13 (line in Coconut source)


class _coconut_union_PaletteCreationMethod(_coconut.union_base):  #16 (line in Coconut source)
    """
    data PaletteCreationMethod
    -- MedianMeanCut finds the colors that an image needs, and Uniform has
    --  the same ones for every image, which is faster
    """  #21 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MedianMeanCut], _coconut.typing.Type[Uniform]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PaletteCreationMethod]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('MedianMeanCut', 'Uniform')  #16 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PaletteCreationMethod = _coconut.class_named(_coconut_py_str('PaletteCreationMethod'))(_coconut_union_PaletteCreationMethod)  #16 (line in Coconut source)
class MedianMeanCut(_coconut_union_PaletteCreationMethod, _coconut.collections.namedtuple("MedianMeanCut", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Uniform(_coconut_union_PaletteCreationMethod, _coconut.collections.namedtuple("Uniform", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)



if TYPE_CHECKING:  #16 (line in Coconut source)
    PaletteCreationMethod: _coconut.typing.TypeAlias = MedianMeanCut | Uniform  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_PaletteCreationMethod.__union_variants__ = (MedianMeanCut, Uniform)  #16 (line in Coconut source)
    _coconut_union_PaletteCreationMethod.__union__ = _coconut_union_PaletteCreationMethod  #16 (line in Coconut source)
    PaletteCreationMethod = _coconut_union_PaletteCreationMethod  #16 (line in Coconut source)

class PaletteOptions(_coconut.NamedTuple("PaletteOptions", [("paletteCreationMethod", 'PaletteCreationMethod'), ("enableImageDithering", 'bool'), ("paletteColorCount", 'int')])):  #26 (line in Coconut source)
    """
    data PaletteOptions
    """  #33 (line in Coconut source)


    #: defaultPaletteOptions :: PaletteOptions
    #: -- 256 colors, found with MedianMeanCut, and dithered
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('paletteCreationMethod', 'enableImageDithering', 'paletteColorCount')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        paletteCreationMethod: PaletteCreationMethod  #26 (line in Coconut source)
        enableImageDithering: bool  #26 (line in Coconut source)
        paletteColorCount: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paletteCreationMethod, enableImageDithering, paletteColorCount,) = _coconut.data_field_getters(3)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paletteCreationMethod', 'enableImageDithering', 'paletteColorCount'))  #26 (line in Coconut source)

defaultPaletteOptions = PaletteOptions(MedianMeanCut(), True, 256)  #38 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    _Color = _coconut.TypeAliasType("_Color", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _Color = _coconut_type_alias('_Color', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #40 (line in Coconut source)



def _colors(img: Image[T.Any]) -> T.List[_Color]:  #43 (line in Coconut source)
    each = len(img.imageData) // max(1, img.imageWidth * img.imageHeight)  #44 (line in Coconut source)
    return list(zip(*(img.imageData[i::each] for i in range(3))))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #43 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _palette(colors: _coconut.typing.Sequence[_Color]) -> Image[PixelRGB8]:  #48 (line in Coconut source)
    return _coconut_tail_call_of(Image)(  #48 (line in Coconut source)
        len(colors), 1, bytes(flatten(colors)), PixelRGB8)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_palette)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def palettize(  #53 (line in Coconut source)
    options: PaletteOptions,  #54 (line in Coconut source)
    img: Image[PixelRGB8]) -> (  #55 (line in Coconut source)
    _coconut.typing.Tuple[Image[Pixel8], Image[PixelRGB8]]):  #56 (line in Coconut source)
    """
    palettize :: PaletteOptions -> Image PixelRGB8 -> (Image Pixel8, Palette)
    -- an image of indices into the palette (images whose colors all fit in one
    --  stay as they are)
    """  #61 (line in Coconut source)
    pixels = _colors(img)  #62 (line in Coconut source)
    most = options.paletteColorCount  #63 (line in Coconut source)
    if not 0 < most <= 256:  #64 (line in Coconut source)
        raise ValueError("a palette has from 1 to 256 colors")  #65 (line in Coconut source)
    used = set(pixels)  #66 (line in Coconut source)
    is_uniform = (_coconut.isinstance)(options.paletteCreationMethod, Uniform)  #67 (line in Coconut source)
    if len(used) <= most and not is_uniform:  #68 (line in Coconut source)
        return _coconut_tail_call_of(_indexed)(img, pixels, sorted(used))  #69 (line in Coconut source)
    drawn = _dithered(img, pixels) if options.enableImageDithering else pixels  #70 (line in Coconut source)
    return _coconut_tail_call_of(_indexed)(  #71 (line in Coconut source)
        img, drawn, _uniform_colors(most) if is_uniform else _mean_colors(most, pixels))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(palettize)  #53 (line in Coconut source)


def _indexed(  #76 (line in Coconut source)
    img: Image[T.Any],  #77 (line in Coconut source)
    pixels: T.List[_Color],  #78 (line in Coconut source)
    colors: _coconut.typing.Sequence[_Color]) -> (  #79 (line in Coconut source)
    _coconut.typing.Tuple[Image[Pixel8], Image[PixelRGB8]]):  #80 (line in Coconut source)
    found = _nearest(set(pixels), colors)  #81 (line in Coconut source)
    return (  #82 (line in Coconut source)
        Image(  #83 (line in Coconut source)
            img.imageWidth,  #84 (line in Coconut source)
            img.imageHeight,  #85 (line in Coconut source)
            bytes([found[color] for color in pixels]),  #86 (line in Coconut source)
            Pixel8),  #87 (line in Coconut source)
        _palette(colors))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indexed)  #76 (line in Coconut source)


def _nearest(wanted: T.AbstractSet[_Color], colors: _coconut.typing.Sequence[_Color]) -> T.Mapping[_Color, int]:  #93 (line in Coconut source)
    """The index of the nearest color to each."""  #94 (line in Coconut source)
    exact = {color: i for i, color in reversed(list(enumerate(colors)))}  #95 (line in Coconut source)

    @memoize()  #97 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "_coconut": lambda: not TYPE_CHECKING and _coconut, "_Color": lambda: not TYPE_CHECKING and _Color})  #98 (line in Coconut source)
    def around(r: int, g: int, b: int) -> T.List[(_coconut.typing.Tuple[int, _Color])]:  #98 (line in Coconut source)
        """The colors that can be the nearest to one in this cube, whose sides are 16."""  #99 (line in Coconut source)
        middle = (r * 16 + 7.5, g * 16 + 7.5, b * 16 + 7.5)  #100 (line in Coconut source)
        away = [[abs(x - m) for x, m in zip(color, middle)] for color in colors]  #101 (line in Coconut source)
        most = min((sum(((d + 7.5)**2 for d in ds)) for ds in away))  #102 (line in Coconut source)
        return [  #103 (line in Coconut source)
            (i, colors[i])  #104 (line in Coconut source)
            for i, ds in enumerate(away)  #105 (line in Coconut source)
            if sum((max(0, d - 7.5)**2 for d in ds)) <= most]  #106 (line in Coconut source)


    def nearest(color: _Color) -> int:  #109 (line in Coconut source)
        r, g, b = color  #110 (line in Coconut source)
        return min(  #111 (line in Coconut source)
            (((r - x)**2 + (g - y)**2 + (b - z)**2, i)  #112 (line in Coconut source)
            for i, (x, y, z) in around(r >> 4, g >> 4, b >> 4)))[  #113 (line in Coconut source)
            1]  #114 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearest, None, lambda: {"_Color": lambda: _Color, "int": lambda: int})  #109 (line in Coconut source)


    return {  #116 (line in Coconut source)
        color: exact[color] if color in exact else nearest(color) for color in wanted}  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nearest)  #93 (line in Coconut source)


def _dithered(img: Image[T.Any], pixels: T.List[_Color]) -> T.List[_Color]:  #121 (line in Coconut source)
    """Colors that are changed a little, by a different amount for each of the pixels that are next to each other."""  #122 (line in Coconut source)
    width = max(1, img.imageWidth)  #123 (line in Coconut source)

    def dithered(i: int, color: _Color) -> _Color:  #125 (line in Coconut source)
        r, g, b = color  #126 (line in Coconut source)
        amount = 119 * (i % width) + 28084 * (i // width)  #127 (line in Coconut source)
        return (  #128 (line in Coconut source)
            min(255, r + (amount & 16)),  #129 (line in Coconut source)
            min(255, g + (amount + 7973 & 16)),  #130 (line in Coconut source)
            min(255, b + (amount + 15946 & 16)))  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dithered, None, lambda: {"int": lambda: int, "_Color": lambda: _Color})  #125 (line in Coconut source)


    return (  #134 (line in Coconut source)
        (list)(  #138 (line in Coconut source)
        (starmap)(dithered,  #137 (line in Coconut source)
        (enumerate)(pixels))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dithered)  #121 (line in Coconut source)


def _uniform_colors(most: int) -> T.List[_Color]:  #142 (line in Coconut source)
    """Up to that many colors, with the same distances between them."""  #143 (line in Coconut source)
    bits = most.bit_length() - 1  #144 (line in Coconut source)
    r, g, b = (bits + 2) // 3, (bits + 1) // 3, bits // 3  #145 (line in Coconut source)
    steps = [range(0, 256, 1 << 8 - n) for n in (r, g, b)]  #146 (line in Coconut source)
    return [(x, y, z) for x, y, z in cartesian_product(*steps)]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniform_colors)  #142 (line in Coconut source)


class _Cluster(_coconut.NamedTuple("_Cluster", [("size", 'float'), ("mean", '(_coconut.typing.Tuple[float, float, float])'), ("widest", 'int'), ("colors", 'T.List[_Color]')])):  #150 (line in Coconut source)
    """Colors that will be one, their mean, and which component they differ the most in."""  #156 (line in Coconut source)


    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('size', 'mean', 'widest', 'colors')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        size: float  #150 (line in Coconut source)
        mean: (_coconut.typing.Tuple[float, float, float])  #150 (line in Coconut source)
        widest: int  #150 (line in Coconut source)
        colors: T.List[_Color]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, mean, widest, colors,) = _coconut.data_field_getters(4)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'mean', 'widest', 'colors'))  #150 (line in Coconut source)

def _cluster(colors: T.List[_Color]) -> _Cluster:  #159 (line in Coconut source)
    planes = list(zip(*colors))  #160 (line in Coconut source)
    ranges = [max(plane) - min(plane) for plane in planes]  #161 (line in Coconut source)
    r, g, b = [sum(plane) / len(colors) for plane in planes]  #162 (line in Coconut source)
    size = (  #163 (line in Coconut source)
        (ranges[0] + 1) * (ranges[1] + 1) * (ranges[2] + 1) * len(colors)  #164 (line in Coconut source)
        if any(ranges)  #165 (line in Coconut source)
        else 0)  #166 (line in Coconut source)
    return _Cluster(size, (r, g, b), ranges.index(max(ranges)), colors)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cluster)  #159 (line in Coconut source)


def _mean_colors(most: int, pixels: T.List[_Color]) -> T.List[_Color]:  #171 (line in Coconut source)
    """Split the colors into clusters, the largest first."""  #172 (line in Coconut source)

    def divide(clusters: T.List[_Cluster], _) -> T.List[_Cluster]:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cluster.size) for [_coconut_wildcard, cluster] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #175 (line in Coconut source)
        else:  #175 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #175 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_match_set_name_cluster = _coconut.unmatched  #175 (line in Coconut source)
                    cluster = _coconut.unmatched  #175 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #175 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, cluster))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #175 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #175 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, cluster))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
                _coconut_match_set_name_cluster = _coconut_match_temp_0[1]  #175 (line in Coconut source)
                if _coconut_match_kwargs:  #175 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, cluster))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
                cluster = _coconut_match_set_name_cluster  #175 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, cluster))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)
                return cluster.size  #175 (line in Coconut source)

        i, largest = max(enumerate(clusters), key=(((lambda _coconut_lambda_arg_0: ([(cluster.size) for [_coconut_wildcard, cluster] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #175 (line in Coconut source)
        if not largest.size:  #176 (line in Coconut source)
            return clusters  #177 (line in Coconut source)
        at, middle = largest.widest, largest.mean[largest.widest]  #178 (line in Coconut source)
        under = [color for color in largest.colors if color[at] < middle]  #179 (line in Coconut source)
        over = [color for color in largest.colors if color[at] >= middle]  #180 (line in Coconut source)
        return [*clusters[:i], *clusters[i + 1:], _cluster(under), _cluster(over)]  #181 (line in Coconut source)

    # (some of the pixels are enough, if there are many)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(divide, None, lambda: {"T": lambda: T, "_Cluster": lambda: _Cluster})  #174 (line in Coconut source)


    sample = pixels[::9] if len(pixels) > 9 * 4096 else pixels  #184 (line in Coconut source)
    clusters = reduce(divide, range(most - 1), [_cluster(sample),])  #185 (line in Coconut source)
    return sorted({  #186 (line in Coconut source)
            (round(r), round(g), round(b))  #188 (line in Coconut source)
            for r, g, b in (cluster.mean for cluster in clusters)})  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mean_colors)  #171 (line in Coconut source)


def palettizeWithAlpha(  #194 (line in Coconut source)
    frames: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Image[PixelRGBA8]])],  #195 (line in Coconut source)
    dispose: GifDisposalMethod  #196 (line in Coconut source)
    ) -> T.List[GifFrame]:  #197 (line in Coconut source)
    """
    palettizeWithAlpha :: [(GifDelay, Image PixelRGBA8)] -> GifDisposalMethod -> [GifFrame]
    -- each with a palette of its own, and one color that isn't drawn, for the
    --  pixels that are fully transparent
    """  #202 (line in Coconut source)
    return [_clear_frame(delay, img, dispose) for delay, img in frames]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(palettizeWithAlpha)  #194 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _clear_frame(  #206 (line in Coconut source)
    delay: int,  #207 (line in Coconut source)
    img: Image[PixelRGBA8],  #208 (line in Coconut source)
    dispose: GifDisposalMethod  #209 (line in Coconut source)
    ) -> GifFrame:  #210 (line in Coconut source)
    alphas = img.imageData[3::4]  #211 (line in Coconut source)
    opaque = Image(  #212 (line in Coconut source)
        img.imageWidth,  #213 (line in Coconut source)
        img.imageHeight,  #214 (line in Coconut source)
        interleaved(  #215 (line in Coconut source)
            (bytes((x if a else 0 for x, a in zip(img.imageData[i::4], alphas)))  #216 (line in Coconut source)
            for i in range(3))),  #217 (line in Coconut source)
        PixelRGB8)  #219 (line in Coconut source)
    indices, palette = palettize(PaletteOptions(MedianMeanCut(), False, 255), opaque)  #221 (line in Coconut source)
    clear = palette.imageWidth  #222 (line in Coconut source)
    drawn = bytes((i if a else clear for i, a in zip(indices.imageData, alphas)))  #223 (line in Coconut source)
    return _coconut_tail_call_of(GifFrame)(  #224 (line in Coconut source)
        0,  #225 (line in Coconut source)
        0,  #226 (line in Coconut source)
        Just(Image(clear + 1, 1, palette.imageData + bytes(3), PixelRGB8)),  #227 (line in Coconut source)
        Just(clear),  #228 (line in Coconut source)
        delay,  #229 (line in Coconut source)
        dispose,  #230 (line in Coconut source)
        Image(img.imageWidth, img.imageHeight, drawn, Pixel8))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clear_frame)  #206 (line in Coconut source)


__all__ = [  #235 (line in Coconut source)
    "MedianMeanCut",  #236 (line in Coconut source)
    "Uniform",  #237 (line in Coconut source)
    "PaletteCreationMethod",  #238 (line in Coconut source)
    "PaletteOptions",  #239 (line in Coconut source)
    "defaultPaletteOptions",  #240 (line in Coconut source)
    "palettize",  #241 (line in Coconut source)
    "palettizeWithAlpha"]  #242 (line in Coconut source)
