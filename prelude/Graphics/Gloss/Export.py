#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d295ad8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Graphics/Gloss/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Export (the gloss-export package): pictures as images, in files or
not, and animations as GIFs or many files. They're drawn by Graphics.Rasterific,
without a window, and their edges are smooth.

    exportPictureToPNG((200, 200), white, "circle.png", circle(80))
    exportPicturesToGif(
        5, LoopingForever(), (200, 200), white, "growing.gif",
        time => circle(20 * time), [x / 20 for x in range(80)],
    )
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



import math as _math  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.foldable import mapM_  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Codec.Picture import GifDelay  #19 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #19 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import writeBitmap  #20 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifLooping  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingForever  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingNever  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingRepeat  #21 (line in Coconut source)
from prelude.Codec.Picture.Png import writePng  #24 (line in Coconut source)
from prelude.Codec.Picture.Tga import writeTga  #25 (line in Coconut source)
from prelude.Codec.Picture.Tiff import writeTiff  #26 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #27 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #27 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #27 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #27 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import BitmapData  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import imageOfBitmapData  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import rectAtOrigin  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import Rectangle  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Color import Color  #31 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Arc  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Bitmap  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import BitmapSection  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Circle  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Line  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Path  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Picture  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Polygon  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Text  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import ThickArc  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import ThickCircle  #32 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Font import strokes  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import fromTop  #46 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import Placed  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import placed  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import scaleOf  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import sweep  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import transformed  #47 (line in Coconut source)
from prelude.Graphics.Rasterific import CapStraight  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImage  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import Drawing  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import fillWithMethod  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import FillEvenOdd  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinMiter  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import polygon as _polygon  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import polyline as _polyline  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawing  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import stroke  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import withTexture  #50 (line in Coconut source)
from prelude.Graphics.Rasterific import withTransformation  #50 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import uniformTexture  #64 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #65 (line in Coconut source)
from prelude.Linear.V2 import V2  #66 (line in Coconut source)

#: type Size = (Int, Int)
if TYPE_CHECKING:  #69 (line in Coconut source)
    Size = _coconut.TypeAliasType("Size", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    Size = _coconut_type_alias('Size', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #69 (line in Coconut source)


#: type Animation = Float -> Picture
if TYPE_CHECKING:  #72 (line in Coconut source)
    Animation = _coconut.TypeAliasType("Animation", '_coconut.typing.Callable[[float], Picture]')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Animation = _coconut_type_alias('Animation', '_coconut.typing.Callable[[float], Picture]', _coconut.globals())  #72 (line in Coconut source)



@_coconut_tco  #75 (line in Coconut source)
def _pixel(c: Color) -> PixelRGBA8:  #75 (line in Coconut source)
    return _coconut_tail_call_of(PixelRGBA8)(  #76 (line in Coconut source)
        *(round(255 * max(0, min(1, x))) for x in (c.red, c.green, c.blue, c.alpha)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pixel)  #75 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def pictureToImage(  #81 (line in Coconut source)
    size: Size,  #82 (line in Coconut source)
    background: Color,  #83 (line in Coconut source)
    picture: Picture  #84 (line in Coconut source)
    ) -> Image[PixelRGBA8]:  #85 (line in Coconut source)
    """
    What a window of some size would show, as an image (which Haskell's package
    gives only to a function, withImage).
    """  #89 (line in Coconut source)
    _coconut_where_width_0, _coconut_where_height_0 = size  #97 (line in Coconut source)


    return _coconut_tail_call_of(renderDrawing)(  #90 (line in Coconut source)
        _coconut_where_width_0, _coconut_where_height_0, _pixel(background), reduce(  #91 (line in Coconut source)
            lambda seqd, part: seqd.__bind__(lambda _: _drawn(size, part)),  #92 (line in Coconut source)
            placed(picture),  #93 (line in Coconut source)
            Drawing.__pure__(())))  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pictureToImage)  #81 (line in Coconut source)


def _ring(  #100 (line in Coconut source)
    part: Placed,  #101 (line in Coconut source)
    radius: float,  #102 (line in Coconut source)
    thickness: float,  #103 (line in Coconut source)
    start: float,  #104 (line in Coconut source)
    end: float) -> (  #105 (line in Coconut source)
    _coconut.typing.Tuple[bool, _coconut.typing.Sequence[Path]]):  #106 (line in Coconut source)
    """An arc's points, and whether it's filled: it is if it has some thickness."""  #107 (line in Coconut source)
    r, w = abs(radius), abs(thickness)  #108 (line in Coconut source)
    first, along = sweep(start, end)  #109 (line in Coconut source)
    # (enough of them that it's round, however large it is)
    steps = max(1, _math.ceil(  #111 (line in Coconut source)
        min(720, max(24, 12 * _math.sqrt(scaleOf(part.matrix) * (r + w / 2)))) * along  #112 (line in Coconut source)
        / (2 * _math.pi)))  #113 (line in Coconut source)

    def points(radius: float) -> Path:  #116 (line in Coconut source)
        return [(radius * _math.cos(angle), radius * _math.sin(angle))  #117 (line in Coconut source)
            for angle in (first + along * i / steps for i in range(steps + 1))]  #118 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(points, None, lambda: {"float": lambda: float, "Path": lambda: Path})  #116 (line in Coconut source)


    inner, outer = max(0.0, r - w / 2), r + w / 2  #121 (line in Coconut source)
    return (  #122 (line in Coconut source)
        (False, [points(r),]) if w == 0  #123 (line in Coconut source)
        # (the two circles of a whole ring don't touch, or a line would show between them)
        else (True, [points(outer), points(inner)] if inner > 0 else [points(outer),])  #125 (line in Coconut source)
        if along >= 2 * _math.pi  #126 (line in Coconut source)
        else (  #127 (line in Coconut source)
            True,  #128 (line in Coconut source)
            [[*points(outer), *reversed(points(inner) if inner > 0 else [(0, 0),])],]))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ring)  #100 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _drawn(size: Size, part: Placed) -> Drawing[Unit]:  #134 (line in Coconut source)
    """A part of a picture, where it goes in an image."""  #135 (line in Coconut source)
    _coconut_case_match_to_0 = part.picture  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #137 (line in Coconut source)
        path = _coconut.unmatched  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Polygon if TYPE_CHECKING or _coconut_type(Polygon) is _coconut_type else _coconut_checkable(Polygon)):  #137 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Polygon, 'Polygon', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #137 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #137 (line in Coconut source)
            _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0:  #137 (line in Coconut source)
        path = _coconut_match_set_name_path  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_shaped)(size, part, (True, [path,]))  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #139 (line in Coconut source)
            path = _coconut.unmatched  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Line if TYPE_CHECKING or _coconut_type(Line) is _coconut_type else _coconut_checkable(Line)):  #139 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Line, 'Line', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #139 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_1[0]  #139 (line in Coconut source)
                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_0:  #139 (line in Coconut source)
            path = _coconut_match_set_name_path  #139 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, (False, [path,]))  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #141 (line in Coconut source)
            s = _coconut.unmatched  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #141 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Text, 'Text', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #141 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2[0]  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            s = _coconut_match_set_name_s  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, (False, strokes(s)))  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #143 (line in Coconut source)
            r = _coconut.unmatched  #143 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Circle if TYPE_CHECKING or _coconut_type(Circle) is _coconut_type else _coconut_checkable(Circle)):  #143 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Circle, 'Circle', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #143 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_3[0]  #143 (line in Coconut source)
                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0:  #143 (line in Coconut source)
            r = _coconut_match_set_name_r  #143 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, _ring(part, r, 0, 0, 360))  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #145 (line in Coconut source)
            _coconut_match_set_name_thickness = _coconut.unmatched  #145 (line in Coconut source)
            r = _coconut.unmatched  #145 (line in Coconut source)
            thickness = _coconut.unmatched  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ThickCircle if TYPE_CHECKING or _coconut_type(ThickCircle) is _coconut_type else _coconut_checkable(ThickCircle)):  #145 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, ThickCircle, 'ThickCircle', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #145 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_4[0]  #145 (line in Coconut source)
                _coconut_match_set_name_thickness = _coconut_match_temp_4[1]  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            r = _coconut_match_set_name_r  #145 (line in Coconut source)
            thickness = _coconut_match_set_name_thickness  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, _ring(part, r, thickness, 0, 360))  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #147 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #147 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #147 (line in Coconut source)
            start = _coconut.unmatched  #147 (line in Coconut source)
            end = _coconut.unmatched  #147 (line in Coconut source)
            r = _coconut.unmatched  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Arc if TYPE_CHECKING or _coconut_type(Arc) is _coconut_type else _coconut_checkable(Arc)):  #147 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Arc, 'Arc', 3)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #147 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_5[0]  #147 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_5[1]  #147 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_5[2]  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            start = _coconut_match_set_name_start  #147 (line in Coconut source)
            end = _coconut_match_set_name_end  #147 (line in Coconut source)
            r = _coconut_match_set_name_r  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, _ring(part, r, 0, start, end))  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #149 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #149 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #149 (line in Coconut source)
            _coconut_match_set_name_thickness = _coconut.unmatched  #149 (line in Coconut source)
            start = _coconut.unmatched  #149 (line in Coconut source)
            end = _coconut.unmatched  #149 (line in Coconut source)
            r = _coconut.unmatched  #149 (line in Coconut source)
            thickness = _coconut.unmatched  #149 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ThickArc if TYPE_CHECKING or _coconut_type(ThickArc) is _coconut_type else _coconut_checkable(ThickArc)):  #149 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, ThickArc, 'ThickArc', 4)  # type: _coconut_matched_fields  #149 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #149 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_6[0]  #149 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_6[1]  #149 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_6[2]  #149 (line in Coconut source)
                _coconut_match_set_name_thickness = _coconut_match_temp_6[3]  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)
        if _coconut_case_match_check_0:  #149 (line in Coconut source)
            start = _coconut_match_set_name_start  #149 (line in Coconut source)
            end = _coconut_match_set_name_end  #149 (line in Coconut source)
            r = _coconut_match_set_name_r  #149 (line in Coconut source)
            thickness = _coconut_match_set_name_thickness  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
            return _coconut_tail_call_of(_shaped)(size, part, _ring(part, r, thickness, start, end))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
            _coconut_match_set_name_bitmap = _coconut.unmatched  #151 (line in Coconut source)
            bitmap = _coconut.unmatched  #151 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bitmap if TYPE_CHECKING or _coconut_type(Bitmap) is _coconut_type else _coconut_checkable(Bitmap)):  #151 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Bitmap, 'Bitmap', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #151 (line in Coconut source)
                _coconut_match_set_name_bitmap = _coconut_match_temp_7[0]  #151 (line in Coconut source)
                _coconut_case_match_check_0 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_0:  #151 (line in Coconut source)
            bitmap = _coconut_match_set_name_bitmap  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            return _coconut_tail_call_of(_pasted)(size, part, rectAtOrigin(*bitmap.bitmapSize), bitmap)  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
            _coconut_match_set_name_section = _coconut.unmatched  #153 (line in Coconut source)
            _coconut_match_set_name_bitmap = _coconut.unmatched  #153 (line in Coconut source)
            section = _coconut.unmatched  #153 (line in Coconut source)
            bitmap = _coconut.unmatched  #153 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BitmapSection if TYPE_CHECKING or _coconut_type(BitmapSection) is _coconut_type else _coconut_checkable(BitmapSection)):  #153 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, BitmapSection, 'BitmapSection', 2)  # type: _coconut_matched_fields  #153 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #153 (line in Coconut source)
                _coconut_match_set_name_section = _coconut_match_temp_8[0]  #153 (line in Coconut source)
                _coconut_match_set_name_bitmap = _coconut_match_temp_8[1]  #153 (line in Coconut source)
                _coconut_case_match_check_0 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_0:  #153 (line in Coconut source)
            section = _coconut_match_set_name_section  #153 (line in Coconut source)
            bitmap = _coconut_match_set_name_bitmap  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
            return _coconut_tail_call_of(_pasted)(size, part, section, bitmap)  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
        return _coconut_tail_call_of(Drawing.__pure__)(())  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #134 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _shaped(size: Size, part: Placed, shape: (_coconut.typing.Tuple[bool, _coconut.typing.Sequence[Path]])) -> Drawing[Unit]:  #159 (line in Coconut source)
    _coconut_where_width_1, _coconut_where_height_1 = size  #171 (line in Coconut source)
    _coconut_where_is_filled_0 = shape[0]  #172 (line in Coconut source)

    @_coconut_tco  #174 (line in Coconut source)
    def _coconut_where_onto_0(p: T.Any) -> T.Any:  #174 (line in Coconut source)
        return _coconut_tail_call_of(V2)(_coconut_where_width_1 / 2 + p[0], _coconut_where_height_1 / 2 - p[1])  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_onto_0, None, lambda: {"T": lambda: T})  #174 (line in Coconut source)


    _coconut_where_paths_0 = [[_coconut_where_onto_0(transformed(part.matrix, p)) for p in path] for path in shape[1]]  #177 (line in Coconut source)


    return _coconut_tail_call_of(withTexture)(uniformTexture(_pixel(part.color)), (  #160 (line in Coconut source)
        fillWithMethod(  #161 (line in Coconut source)
            FillEvenOdd(), [x for path in _coconut_where_paths_0 for x in _polygon(path)]  #162 (line in Coconut source)
        ) if  #163 (line in Coconut source)
        _coconut_where_is_filled_0 else stroke(  #164 (line in Coconut source)
            1,  #165 (line in Coconut source)
            JoinMiter(0),  #166 (line in Coconut source)
            (CapStraight(0), CapStraight(0)),  #167 (line in Coconut source)
            [x for path in _coconut_where_paths_0 for x in _polyline(path)])))  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shaped)  #159 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _pasted(  #180 (line in Coconut source)
    size: Size,  #181 (line in Coconut source)
    part: Placed,  #182 (line in Coconut source)
    section: Rectangle,  #183 (line in Coconut source)
    bitmap: BitmapData  #184 (line in Coconut source)
    ) -> Drawing[Unit]:  #185 (line in Coconut source)
    _coconut_where_width_2, _coconut_where_height_2 = size  #192 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0, _coconut_where_c_0, _coconut_where_d_0, _coconut_where_e_0, _coconut_where_f_0 = part.matrix  #193 (line in Coconut source)
    _coconut_where_corner_0 = fromTop(section, bitmap)  #194 (line in Coconut source)
    _coconut_where_wide_0, _coconut_where_tall_0 = section.rectSize  #195 (line in Coconut source)


    return _coconut_tail_call_of(withTransformation)(  #186 (line in Coconut source)
        Transformation(_coconut_where_a_0, -_coconut_where_c_0, _coconut_where_width_2 / 2 + _coconut_where_e_0, -_coconut_where_b_0, _coconut_where_d_0, _coconut_where_height_2 / 2 - _coconut_where_f_0),  #187 (line in Coconut source)
        drawImage(  #188 (line in Coconut source)
            _cropped(imageOfBitmapData(bitmap), *_coconut_where_corner_0), 0, V2(-_coconut_where_wide_0 / 2, -_coconut_where_tall_0 / 2)))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pasted)  #180 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _cropped(  #198 (line in Coconut source)
    img: Image[PixelRGBA8],  #199 (line in Coconut source)
    x: int,  #200 (line in Coconut source)
    y: int,  #201 (line in Coconut source)
    width: int,  #202 (line in Coconut source)
    height: int  #203 (line in Coconut source)
    ) -> Image[PixelRGBA8]:  #204 (line in Coconut source)
    if (x, y, width, height) == (0, 0, img.imageWidth, img.imageHeight):  #206 (line in Coconut source)
        return img  #206 (line in Coconut source)
    return _coconut_tail_call_of(Image)(width, height, b"".join(  #207 (line in Coconut source)
            (img.imageData[4 * start:4 * (start + width)]  #208 (line in Coconut source)
            for start in range(  #209 (line in Coconut source)
                y * img.imageWidth + x, (y + height) * img.imageWidth, img.imageWidth)))  #210 (line in Coconut source)
        , PixelRGBA8)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cropped)  #198 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def withImage(  #216 (line in Coconut source)
    size: Size,  #217 (line in Coconut source)
    background: Color,  #218 (line in Coconut source)
    picture: Picture,  #219 (line in Coconut source)
    use: _coconut.typing.Callable[[Image[PixelRGBA8]], IO[_coconut_typevar_A_0]]  #220 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #221 (line in Coconut source)
    """
    withImage :: Size -> Color -> State -> Picture -> (Image p -> IO a) -> IO a
    -- (there's no State here, as there's no window)
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: pictureToImage(size, background, picture)).__bind__)(use)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImage)  #216 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def withImages(  #229 (line in Coconut source)
    size: Size,  #230 (line in Coconut source)
    background: Color,  #231 (line in Coconut source)
    pictures: _coconut.typing.Iterable[Picture],  #232 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut.typing.Sequence[Image[PixelRGBA8]]], IO[_coconut_typevar_A_1]]  #233 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #234 (line in Coconut source)
    """
    withImages :: Size -> Color -> State -> [Picture] -> ([Image p] -> IO b) -> IO b
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: [pictureToImage(size, background, x) for x in pictures]).__bind__)(use)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImages)  #229 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    _Save = _coconut.TypeAliasType("_Save", '_coconut.typing.Callable[[str, Image[PixelRGBA8]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    _Save = _coconut_type_alias('_Save', '_coconut.typing.Callable[[str, Image[PixelRGBA8]], IO[Unit]]', _coconut.globals())  #241 (line in Coconut source)



@_coconut_tco  #244 (line in Coconut source)
def exportPictureToFormat(  #244 (line in Coconut source)
    save: _Save,  #245 (line in Coconut source)
    size: Size,  #246 (line in Coconut source)
    background: Color,  #247 (line in Coconut source)
    path: str,  #248 (line in Coconut source)
    picture: Picture  #249 (line in Coconut source)
    ) -> IO[Unit]:  #250 (line in Coconut source)
    """
    exportPictureToFormat :: (FilePath -> Image PixelRGBA8 -> IO ()) -> Size -> Color -> FilePath -> Picture -> IO ()
    -- to a file, by a function such as writePng from Codec.Picture
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(withImage)(size, background, picture, _coconut_partial(save, path))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportPictureToFormat)  #244 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def exportPicturesToFormat(  #258 (line in Coconut source)
    save: _Save,  #259 (line in Coconut source)
    size: Size,  #260 (line in Coconut source)
    background: Color,  #261 (line in Coconut source)
    path: str,  #262 (line in Coconut source)
    animation: Animation,  #263 (line in Coconut source)
    times: _coconut.typing.Iterable[float]  #264 (line in Coconut source)
    ) -> IO[Unit]:  #265 (line in Coconut source)
    """
    exportPicturesToFormat :: (FilePath -> Image PixelRGBA8 -> IO ()) -> Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
    -- to a file for each of some times. The path has a %d in it, for the
    --  number of the file, from 1
    """  #270 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(exportPictureToFormat(  #272 (line in Coconut source)
                save, size, background, path % n, animation(time))) for  #273 (line in Coconut source)
            [n, time] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #272 (line in Coconut source)
    else:  #271 (line in Coconut source)
        @_coconut_tco  #271 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #271 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #271 (line in Coconut source)
                _coconut_match_set_name_time = _coconut.unmatched  #271 (line in Coconut source)
                n = _coconut.unmatched  #271 (line in Coconut source)
                time = _coconut.unmatched  #271 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, time))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #271 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, time))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_9[0]  #271 (line in Coconut source)
            _coconut_match_set_name_time = _coconut_match_temp_9[1]  #271 (line in Coconut source)
            if _coconut_match_kwargs:  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, time))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            n = _coconut_match_set_name_n  #271 (line in Coconut source)
            time = _coconut_match_set_name_time  #271 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #271 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, time))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)
            return _coconut_tail_call_of(exportPictureToFormat)(  #272 (line in Coconut source)
                    save, size, background, path % n, animation(time))  #273 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #271 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(exportPictureToFormat(  #272 (line in Coconut source)
            save, size, background, path % n, animation(time))) for  #273 (line in Coconut source)
        [n, time] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #272 (line in Coconut source)
        list(enumerate(times, 1)))  #275 (line in Coconut source)


#: exportPictureToPNG :: Size -> Color -> FilePath -> Picture -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportPicturesToFormat)  #258 (line in Coconut source)


exportPictureToPNG: _coconut.typing.Callable[[Size, Color, str, Picture], IO[Unit]] = (  #280 (line in Coconut source)
    _coconut_partial(exportPictureToFormat, writePng))  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)

#: exportPicturesToPNG :: Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
exportPicturesToPNG: _coconut.typing.Callable[[Size, Color, str, Animation, _coconut.typing.Iterable[float]], IO[Unit]] = (  #285 (line in Coconut source)
    _coconut_partial(exportPicturesToFormat, writePng))  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)

#: exportPictureToBitmap :: Size -> Color -> FilePath -> Picture -> IO ()
exportPictureToBitmap: _coconut.typing.Callable[[Size, Color, str, Picture], IO[Unit]] = (  #290 (line in Coconut source)
    _coconut_partial(exportPictureToFormat, writeBitmap))  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)

#: exportPicturesToBitmap :: Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
exportPicturesToBitmap: _coconut.typing.Callable[[Size, Color, str, Animation, _coconut.typing.Iterable[float]], IO[Unit]] = (  #295 (line in Coconut source)
    _coconut_partial(exportPicturesToFormat, writeBitmap))  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)

#: exportPictureToTga :: Size -> Color -> FilePath -> Picture -> IO ()
exportPictureToTga: _coconut.typing.Callable[[Size, Color, str, Picture], IO[Unit]] = (  #300 (line in Coconut source)
    _coconut_partial(exportPictureToFormat, writeTga))  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)

#: exportPicturesToTga :: Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
exportPicturesToTga: _coconut.typing.Callable[[Size, Color, str, Animation, _coconut.typing.Iterable[float]], IO[Unit]] = (  #305 (line in Coconut source)
    _coconut_partial(exportPicturesToFormat, writeTga))  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)

#: exportPictureToTiff :: Size -> Color -> FilePath -> Picture -> IO ()
exportPictureToTiff: _coconut.typing.Callable[[Size, Color, str, Picture], IO[Unit]] = (  #310 (line in Coconut source)
    _coconut_partial(exportPictureToFormat, writeTiff))  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #310 (line in Coconut source)

#: exportPicturesToTiff :: Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
exportPicturesToTiff: _coconut.typing.Callable[[Size, Color, str, Animation, _coconut.typing.Iterable[float]], IO[Unit]] = (  #315 (line in Coconut source)
    _coconut_partial(exportPicturesToFormat, writeTiff))  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def exportPicturesToGif(  #320 (line in Coconut source)
    delay: GifDelay,  #321 (line in Coconut source)
    looping: GifLooping,  #322 (line in Coconut source)
    size: Size,  #323 (line in Coconut source)
    background: Color,  #324 (line in Coconut source)
    path: str,  #325 (line in Coconut source)
    animation: Animation,  #326 (line in Coconut source)
    times: _coconut.typing.Iterable[float]  #327 (line in Coconut source)
    ) -> IO[Unit]:  #328 (line in Coconut source)
    """
    exportPicturesToGif :: GifDelay -> GifLooping -> Size -> Color -> FilePath -> Animation -> [Float] -> IO ()
    -- with so many hundredths of a second between the frames
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(withImages)(size, background, map(animation, times), lambda images: either(  #333 (line in Coconut source)
        error,  #334 (line in Coconut source)
        ident,  #335 (line in Coconut source)
        writeGifAnimation(  #336 (line in Coconut source)
            path, delay, looping, [convertImage(PixelRGB8, x) for x in images])))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportPicturesToGif)  #320 (line in Coconut source)


__all__ = [  #342 (line in Coconut source)
    "Size",  #343 (line in Coconut source)
    "Animation",  #344 (line in Coconut source)
    "pictureToImage",  #345 (line in Coconut source)
    "withImage",  #346 (line in Coconut source)
    "withImages",  #347 (line in Coconut source)
    "exportPictureToFormat",  #348 (line in Coconut source)
    "exportPicturesToFormat",  #349 (line in Coconut source)
    "exportPictureToPNG",  #350 (line in Coconut source)
    "exportPicturesToPNG",  #351 (line in Coconut source)
    "exportPictureToBitmap",  #352 (line in Coconut source)
    "exportPicturesToBitmap",  #353 (line in Coconut source)
    "exportPictureToTga",  #354 (line in Coconut source)
    "exportPicturesToTga",  #355 (line in Coconut source)
    "exportPictureToTiff",  #356 (line in Coconut source)
    "exportPicturesToTiff",  #357 (line in Coconut source)
    "exportPicturesToGif",  #358 (line in Coconut source)
    "GifDelay",  #359 (line in Coconut source)
    "GifLooping",  #360 (line in Coconut source)
    "LoopingForever",  #361 (line in Coconut source)
    "LoopingNever",  #362 (line in Coconut source)
    "LoopingRepeat"]  #363 (line in Coconut source)
