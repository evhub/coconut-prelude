#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a702582

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Image/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Image: rectangles of text to put on the screen, that are made
by joining others:

    string(defAttr `withForeColor` green, "ok") <-> string(defAttr, "done")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from prelude.base.operators import _coconut_op_U3c_U7c_U3e  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #10 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import BGFill  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import Crop  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import EmptyImage  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import HorizJoin  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import HorizText  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import Image  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import VertJoin  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import horizJoin  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import imageHeight  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import imageWidth  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import rewriteAttrs  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import vertJoin  #11 (line in Coconut source)
from prelude.Graphics.Text.Width import wcwidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wcswidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wctwidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wctlwidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcswidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWctwidth  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWctlwidth  # NOQA (re-exported)  #25 (line in Coconut source)

#: type DisplayRegion = (Int, Int) -- a width and a height
if TYPE_CHECKING:  #37 (line in Coconut source)
    DisplayRegion = _coconut.TypeAliasType("DisplayRegion", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    DisplayRegion = _coconut_type_alias('DisplayRegion', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #37 (line in Coconut source)



def regionWidth(region: DisplayRegion) -> int:  #40 (line in Coconut source)
    """regionWidth :: DisplayRegion -> Int"""  #41 (line in Coconut source)
    return region[0]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regionWidth)  #40 (line in Coconut source)


def regionHeight(region: DisplayRegion) -> int:  #45 (line in Coconut source)
    """regionHeight :: DisplayRegion -> Int"""  #46 (line in Coconut source)
    return region[1]  #47 (line in Coconut source)


#: emptyImage :: Image
if not TYPE_CHECKING: _coconut_lazy_annotate_def(regionHeight)  #45 (line in Coconut source)


emptyImage: Image = EmptyImage()  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def backgroundFill(w: int, h: int) -> Image:  #54 (line in Coconut source)
    """backgroundFill :: Int -> Int -> Image -- a hole, through which what's behind can be seen"""  #55 (line in Coconut source)
    if w and h:  #56 (line in Coconut source)
        return _coconut_tail_call_of(BGFill)(w, h)  #56 (line in Coconut source)
    return _coconut_tail_call_of(EmptyImage)()  #56 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(backgroundFill)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _coconut_op_U3c_U2d_U3e(top: Image, bottom: Image) -> Image:  #62 (line in Coconut source)
    """
    (<->) :: Image -> Image -> Image
    -- one above the other; the prelude's (<|>) puts them side by side
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(vertJoin)(top, bottom)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U3e)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _joined(join: _coconut.typing.Callable[[Image, Image], Image], images: _coconut.typing.Sequence[Image]) -> Image:  #70 (line in Coconut source)
    """All of them, joined as a balanced tree, for it not to be deep."""  #71 (line in Coconut source)
    _coconut_case_match_to_0 = images  #72 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #73 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #73 (line in Coconut source)
        _coconut_case_match_check_0 = True  #73 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #73 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = EmptyImage()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
        return _coconut_tail_call_of(EmptyImage)()  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            _coconut_match_set_name_image = _coconut_sentinel  #74 (line in Coconut source)
            image = _coconut_sentinel  #74 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #74 (line in Coconut source)
            _coconut_match_set_name_image = _coconut_case_match_to_0[0]  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            image = _coconut_match_set_name_image  #74 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #74 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [image] = image\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return image  #74 (line in Coconut source)
    return _coconut_tail_call_of(join)(_joined(join, images[:len(images) // 2]), _joined(join, images[len(images) // 2:]))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def horizCat(images: _coconut.typing.Iterable[Image]) -> Image:  #78 (line in Coconut source)
    """horizCat :: [Image] -> Image"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(horizJoin, list(images))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(horizCat)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def vertCat(images: _coconut.typing.Iterable[Image]) -> Image:  #83 (line in Coconut source)
    """vertCat :: [Image] -> Image"""  #84 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(vertJoin, list(images))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertCat)  #83 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def string(attr: Attr, s: str) -> Image:  #88 (line in Coconut source)
    """string :: Attr -> String -> Image -- a line, without any newlines or tabs"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(HorizText)(attr, s, safeWcswidth(s), len(s))  #90 (line in Coconut source)


#: text, text', iso10646String, char -- the same as string
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #88 (line in Coconut source)


text = string  #94 (line in Coconut source)
text_ = string  #95 (line in Coconut source)
iso10646String = string  #96 (line in Coconut source)
char = string  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def utf8Bytestring(attr: Attr, s: bytes) -> Image:  #100 (line in Coconut source)
    """utf8Bytestring :: Attr -> ByteString -> Image"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(string)(attr, s.decode())  #102 (line in Coconut source)


#: utf8Bytestring' :: Attr -> ByteString -> Image
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8Bytestring)  #100 (line in Coconut source)


utf8Bytestring_ = utf8Bytestring  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def utf8String(attr: Attr, s: _coconut.typing.Iterable[int]) -> Image:  #109 (line in Coconut source)
    """utf8String :: Attr -> [Word8] -> Image"""  #110 (line in Coconut source)
    return _coconut_tail_call_of(utf8Bytestring)(attr, bytes(s))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8String)  #109 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def charFill(attr: Attr, c: str, w: int, h: int) -> Image:  #114 (line in Coconut source)
    """charFill :: Integral d => Attr -> Char -> d -> d -> Image -- copies of a character, w in each of h lines"""  #115 (line in Coconut source)
    if w > 0 and h > 0:  #118 (line in Coconut source)
        return _coconut_tail_call_of(vertCat)([HorizText(attr, c * w, safeWcwidth(c) * w, w),] * h)  #117 (line in Coconut source)
    return _coconut_tail_call_of(EmptyImage)()  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charFill)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def pad(left: int, top: int, right: int, bottom: int, image: Image) -> Image:  #123 (line in Coconut source)
    """pad :: Int -> Int -> Int -> Int -> Image -> Image -- adds holes around it"""  #124 (line in Coconut source)
    if min(left, top, right, bottom) >= 0:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_pad)(left, top, right, bottom, image)  #125 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #125 (line in Coconut source)
        "cannot pad by negative amount")  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #123 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _pad(left: int, top: int, right: int, bottom: int, image: Image) -> Image:  #130 (line in Coconut source)

        if left == 0 and top == 0 and right == 0 and bottom == 0:  #132 (line in Coconut source)
            return image  #132 (line in Coconut source)
        if left == 0 and top == 0 and right == 0:  #133 (line in Coconut source)
            _coconut_case_b_0 = bottom  #133 (line in Coconut source)
            _coconut_where_w_0 = imageWidth(image)  #136 (line in Coconut source)
            return VertJoin(  #133 (line in Coconut source)
                image, BGFill(_coconut_where_w_0, _coconut_case_b_0), _coconut_where_w_0, imageHeight(image) + _coconut_case_b_0)  #134 (line in Coconut source)

        if left == 0 and top == 0:  #137 (line in Coconut source)
            _coconut_case_r_0 = right  #137 (line in Coconut source)
            _coconut_case_b_1 = bottom  #137 (line in Coconut source)
            _coconut_where_h_0 = imageHeight(image)  #140 (line in Coconut source)
            return _pad(  #137 (line in Coconut source)
                0, 0, 0, _coconut_case_b_1, HorizJoin(image, BGFill(_coconut_case_r_0, _coconut_where_h_0), imageWidth(image) + _coconut_case_r_0, _coconut_where_h_0))  #138 (line in Coconut source)

        if left == 0:  #141 (line in Coconut source)
            _coconut_case_t_0 = top  #141 (line in Coconut source)
            _coconut_case_r_1 = right  #141 (line in Coconut source)
            _coconut_case_b_2 = bottom  #141 (line in Coconut source)
            _coconut_where_w_1 = imageWidth(image)  #144 (line in Coconut source)
            return _pad(  #141 (line in Coconut source)
                0, 0, _coconut_case_r_1, _coconut_case_b_2, VertJoin(BGFill(_coconut_where_w_1, _coconut_case_t_0), image, _coconut_where_w_1, imageHeight(image) + _coconut_case_t_0))  #142 (line in Coconut source)

        l = left  #145 (line in Coconut source)
        _coconut_case_t_1 = top  #145 (line in Coconut source)
        _coconut_case_r_2 = right  #145 (line in Coconut source)
        _coconut_case_b_3 = bottom  #145 (line in Coconut source)
        _coconut_where_h_1 = imageHeight(image)  #148 (line in Coconut source)


        return _pad(  #145 (line in Coconut source)
            0, _coconut_case_t_1, _coconut_case_r_2, _coconut_case_b_3, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1))  #146 (line in Coconut source)

else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('4 left, top, right, bottom, image', {"left": 'int', "top": 'int', "right": 'int', "bottom": 'int', "image": 'Image', "return": 'Image'})  #130 (line in Coconut source)
    def _pad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #130 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #130 (line in Coconut source)
        while True:  #130 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
            if not _coconut_match_check_0:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0) and (_coconut_match_args[2] == 0) and (_coconut_match_args[3] == 0):  #132 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #132 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_0  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    image = _coconut_match_set_name_image  #132 (line in Coconut source)

                    return image  #132 (line in Coconut source)

            if not _coconut_match_check_0:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0) and (_coconut_match_args[2] == 0):  #133 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #133 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #133 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1  #133 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_2  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    b = _coconut_match_set_name_b  #133 (line in Coconut source)
                    image = _coconut_match_set_name_image  #133 (line in Coconut source)

                    _coconut_where_w_0 = imageWidth(image)  #136 (line in Coconut source)
                    return _coconut_tail_call_of(VertJoin)(  #133 (line in Coconut source)
                        image, BGFill(_coconut_where_w_0, b), _coconut_where_w_0, imageHeight(image) + b)  #134 (line in Coconut source)


            if not _coconut_match_check_0:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0):  #137 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #137 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #137 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #137 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3  #137 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4  #137 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_5  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    r = _coconut_match_set_name_r  #137 (line in Coconut source)
                    b = _coconut_match_set_name_b  #137 (line in Coconut source)
                    image = _coconut_match_set_name_image  #137 (line in Coconut source)

                    _coconut_where_h_0 = imageHeight(image)  #140 (line in Coconut source)
                    try:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #137 (line in Coconut source)
                    except _coconut.NameError:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = False  #137 (line in Coconut source)
                    if _coconut_tre_check_0:  #137 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #137 (line in Coconut source)
                            0, 0, 0, b, HorizJoin(image, BGFill(r, _coconut_where_h_0), imageWidth(image) + r, _coconut_where_h_0))  #138 (line in Coconut source)
                        continue  #137 (line in Coconut source)
                    else:  #137 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #137 (line in Coconut source)
                            0, 0, 0, b, HorizJoin(image, BGFill(r, _coconut_where_h_0), imageWidth(image) + r, _coconut_where_h_0))  #138 (line in Coconut source)



            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    if _coconut_match_args[0] == 0:  #141 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #141 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #141 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #141 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #141 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6  #141 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_7  #141 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8  #141 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_9  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    t = _coconut_match_set_name_t  #141 (line in Coconut source)
                    r = _coconut_match_set_name_r  #141 (line in Coconut source)
                    b = _coconut_match_set_name_b  #141 (line in Coconut source)
                    image = _coconut_match_set_name_image  #141 (line in Coconut source)

                    _coconut_where_w_1 = imageWidth(image)  #144 (line in Coconut source)
                    try:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #141 (line in Coconut source)
                    except _coconut.NameError:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = False  #141 (line in Coconut source)
                    if _coconut_tre_check_0:  #141 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #141 (line in Coconut source)
                            0, 0, r, b, VertJoin(BGFill(_coconut_where_w_1, t), image, _coconut_where_w_1, imageHeight(image) + t))  #142 (line in Coconut source)
                        continue  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #141 (line in Coconut source)
                            0, 0, r, b, VertJoin(BGFill(_coconut_where_w_1, t), image, _coconut_where_w_1, imageHeight(image) + t))  #142 (line in Coconut source)



            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #145 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #145 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #145 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #145 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #145 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_10  #145 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_11  #145 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_12  #145 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_13  #145 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_14  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    l = _coconut_match_set_name_l  #145 (line in Coconut source)
                    t = _coconut_match_set_name_t  #145 (line in Coconut source)
                    r = _coconut_match_set_name_r  #145 (line in Coconut source)
                    b = _coconut_match_set_name_b  #145 (line in Coconut source)
                    image = _coconut_match_set_name_image  #145 (line in Coconut source)

                    _coconut_where_h_1 = imageHeight(image)  #148 (line in Coconut source)


                    try:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #145 (line in Coconut source)
                    except _coconut.NameError:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = False  #145 (line in Coconut source)
                    if _coconut_tre_check_0:  #145 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #145 (line in Coconut source)
                            0, t, r, b, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1))  #146 (line in Coconut source)
                        continue  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #145 (line in Coconut source)
                            0, t, r, b, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1))  #146 (line in Coconut source)



            if _coconut_match_check_0 is False:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pad', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)
            return None  #130 (line in Coconut source)

    _coconut_recursive_func_0 = _pad  #130 (line in Coconut source)



@_coconut_tco  #151 (line in Coconut source)
def translate(x: int, y: int, image: Image) -> Image:  #151 (line in Coconut source)
    """translate :: Int -> Int -> Image -> Image -- moves it, losing what goes past the left or the top"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(translateX)(x, translateY(y, image))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #151 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def translateX(x: int, image: Image) -> Image:  #156 (line in Coconut source)
        """translateX :: Int -> Image -> Image"""  #156 (line in Coconut source)

        if x == 0:  #159 (line in Coconut source)
            return image  #159 (line in Coconut source)
        if x < -imageWidth(image):  #160 (line in Coconut source)
            return EmptyImage()  #160 (line in Coconut source)
        _coconut_case_image_0 = _coconut_sentinel  #161 (line in Coconut source)
        if x < 0:  #161 (line in Coconut source)
            return cropLeft(imageWidth(_coconut_case_image_0) + x, _coconut_case_image_0)  #161 (line in Coconut source)
        _coconut_case_image_1 = _coconut_sentinel  #162 (line in Coconut source)
        _coconut_where_h_2 = imageHeight(_coconut_case_image_1)  #163 (line in Coconut source)


        return HorizJoin(BGFill(x, _coconut_where_h_2), _coconut_case_image_1, imageWidth(_coconut_case_image_1) + x, _coconut_where_h_2)  #162 (line in Coconut source)

else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 x, image', {"x": 'int', "image": 'Image', "return": 'Image'})  #156 (line in Coconut source)
    def translateX(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """translateX :: Int -> Image -> Image"""  #156 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #159 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #159 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_15  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                image = _coconut_match_set_name_image  #159 (line in Coconut source)

                return image  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #160 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_17  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                image = _coconut_match_set_name_image  #160 (line in Coconut source)
                if x < -imageWidth(image):  #160 (line in Coconut source)

                    return _coconut_tail_call_of(EmptyImage)()  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_1 = False  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #161 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_19  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                image = _coconut_match_set_name_image  #161 (line in Coconut source)
                if x < 0:  #161 (line in Coconut source)

                    return _coconut_tail_call_of(cropLeft)(imageWidth(image) + x, image)  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_1 = False  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #162 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_21  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                image = _coconut_match_set_name_image  #162 (line in Coconut source)

                _coconut_where_h_2 = imageHeight(image)  #163 (line in Coconut source)


                return _coconut_tail_call_of(HorizJoin)(BGFill(x, _coconut_where_h_2), image, imageWidth(image) + x, _coconut_where_h_2)  #162 (line in Coconut source)


        if _coconut_match_check_1 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def translateX', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def translateY(y: int, image: Image) -> Image:  #166 (line in Coconut source)
        """translateY :: Int -> Image -> Image"""  #166 (line in Coconut source)

        if y == 0:  #169 (line in Coconut source)
            return image  #169 (line in Coconut source)
        if y < -imageHeight(image):  #170 (line in Coconut source)
            return EmptyImage()  #170 (line in Coconut source)
        _coconut_case_image_2 = _coconut_sentinel  #171 (line in Coconut source)
        if y < 0:  #171 (line in Coconut source)
            return cropTop(imageHeight(_coconut_case_image_2) + y, _coconut_case_image_2)  #171 (line in Coconut source)
        _coconut_case_image_3 = _coconut_sentinel  #172 (line in Coconut source)
        _coconut_where_w_2 = imageWidth(_coconut_case_image_3)  #173 (line in Coconut source)


        return VertJoin(BGFill(_coconut_where_w_2, y), _coconut_case_image_3, _coconut_where_w_2, imageHeight(_coconut_case_image_3) + y)  #172 (line in Coconut source)

else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 y, image', {"y": 'int', "image": 'Image', "return": 'Image'})  #166 (line in Coconut source)
    def translateY(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """translateY :: Int -> Image -> Image"""  #166 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_2:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #169 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #169 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_22  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_2 = True  #169 (line in Coconut source)
            if _coconut_match_check_2:  #169 (line in Coconut source)
                image = _coconut_match_set_name_image  #169 (line in Coconut source)

                return image  #169 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #170 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #170 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_23  #170 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_24  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                y = _coconut_match_set_name_y  #170 (line in Coconut source)
                image = _coconut_match_set_name_image  #170 (line in Coconut source)
                if y < -imageHeight(image):  #170 (line in Coconut source)

                    return _coconut_tail_call_of(EmptyImage)()  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_2 = False  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #171 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #171 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_25  #171 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_26  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                y = _coconut_match_set_name_y  #171 (line in Coconut source)
                image = _coconut_match_set_name_image  #171 (line in Coconut source)
                if y < 0:  #171 (line in Coconut source)

                    return _coconut_tail_call_of(cropTop)(imageHeight(image) + y, image)  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_2 = False  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #172 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #172 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #172 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_28  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                y = _coconut_match_set_name_y  #172 (line in Coconut source)
                image = _coconut_match_set_name_image  #172 (line in Coconut source)

                _coconut_where_w_2 = imageWidth(image)  #173 (line in Coconut source)


                return _coconut_tail_call_of(VertJoin)(BGFill(_coconut_where_w_2, y), image, _coconut_where_w_2, imageHeight(image) + y)  #172 (line in Coconut source)


        if _coconut_match_check_2 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def translateY', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




@_coconut_tco  #176 (line in Coconut source)
def crop(w: int, h: int, image: Image) -> Image:  #176 (line in Coconut source)
    """crop :: Int -> Int -> Image -> Image -- no wider or taller than this, without what's to the right and below"""  #177 (line in Coconut source)
    if w and h:  #178 (line in Coconut source)
        return _coconut_tail_call_of(cropBottom)(h, cropRight(w, image))  #178 (line in Coconut source)
    return _coconut_tail_call_of(EmptyImage)()  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crop)  #176 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def cropBottom(h: int, image: Image) -> Image:  #181 (line in Coconut source)
        """cropBottom :: Int -> Image -> Image -- no taller than this, without what's below"""  #181 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        if h < 0:  #184 (line in Coconut source)
            return error("cannot crop height to less than zero")  #184 (line in Coconut source)
        if h == 0:  #185 (line in Coconut source)
            return EmptyImage()  #185 (line in Coconut source)
        if h >= imageHeight(image):  #186 (line in Coconut source)
            return image  #186 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #187 (line in Coconut source)
            inside = l = t = w = _coconut_sentinel  #187 (line in Coconut source)
            return Crop(inside, l, t, w, h)  #187 (line in Coconut source)
        _coconut_case_image_4 = _coconut_sentinel  #188 (line in Coconut source)
        return Crop(_coconut_case_image_4, 0, 0, imageWidth(_coconut_case_image_4), h)  #188 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 h, image', {"h": 'int', "image": 'Image', "return": 'Image'})  #181 (line in Coconut source)
    def cropBottom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """cropBottom :: Int -> Image -> Image -- no taller than this, without what's below"""  #181 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_3:  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                h = _coconut_match_set_name_h  #184 (line in Coconut source)
                if h < 0:  #184 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop height to less than zero")  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_3 = False  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #186 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #186 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_29  #186 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_30  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                h = _coconut_match_set_name_h  #186 (line in Coconut source)
                image = _coconut_match_set_name_image  #186 (line in Coconut source)
                if h >= imageHeight(image):  #186 (line in Coconut source)

                    return image  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Crop):  #187 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_32[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_32[1]  #187 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_32[2]  #187 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_32[3]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                h = _coconut_match_set_name_h  #187 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #187 (line in Coconut source)
                l = _coconut_match_set_name_l  #187 (line in Coconut source)
                t = _coconut_match_set_name_t  #187 (line in Coconut source)
                w = _coconut_match_set_name_w  #187 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t, w, h)  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #188 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #188 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_33  #188 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_34  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_3 = True  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)
                h = _coconut_match_set_name_h  #188 (line in Coconut source)
                image = _coconut_match_set_name_image  #188 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, 0, imageWidth(image), h)  #188 (line in Coconut source)



        if _coconut_match_check_3 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropBottom', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def cropRight(w: int, image: Image) -> Image:  #191 (line in Coconut source)
        """cropRight :: Int -> Image -> Image -- no wider than this, without what's to the right"""  #191 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        if w < 0:  #194 (line in Coconut source)
            return error("cannot crop width to less than zero")  #194 (line in Coconut source)
        if w == 0:  #195 (line in Coconut source)
            return EmptyImage()  #195 (line in Coconut source)
        if w >= imageWidth(image):  #196 (line in Coconut source)
            return image  #196 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #197 (line in Coconut source)
            inside = l = t = h = _coconut_sentinel  #197 (line in Coconut source)
            return Crop(inside, l, t, w, h)  #197 (line in Coconut source)
        _coconut_case_image_5 = _coconut_sentinel  #198 (line in Coconut source)
        return Crop(_coconut_case_image_5, 0, 0, w, imageHeight(_coconut_case_image_5))  #198 (line in Coconut source)


else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('0 w, image', {"w": 'int', "image": 'Image', "return": 'Image'})  #191 (line in Coconut source)
    def cropRight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """cropRight :: Int -> Image -> Image -- no wider than this, without what's to the right"""  #191 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_4:  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                w = _coconut_match_set_name_w  #194 (line in Coconut source)
                if w < 0:  #194 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop width to less than zero")  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_4 = False  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 2:  #195 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #196 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #196 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_35  #196 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_36  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                w = _coconut_match_set_name_w  #196 (line in Coconut source)
                image = _coconut_match_set_name_image  #196 (line in Coconut source)
                if w >= imageWidth(image):  #196 (line in Coconut source)

                    return image  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_4 = False  #196 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Crop):  #197 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_38[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_38[1]  #197 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_38[2]  #197 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_38[4]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                w = _coconut_match_set_name_w  #197 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #197 (line in Coconut source)
                l = _coconut_match_set_name_l  #197 (line in Coconut source)
                t = _coconut_match_set_name_t  #197 (line in Coconut source)
                h = _coconut_match_set_name_h  #197 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t, w, h)  #197 (line in Coconut source)

        if not _coconut_match_check_4:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #198 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #198 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_39  #198 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_40  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                w = _coconut_match_set_name_w  #198 (line in Coconut source)
                image = _coconut_match_set_name_image  #198 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, 0, w, imageHeight(image))  #198 (line in Coconut source)



        if _coconut_match_check_4 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropRight', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def cropLeft(w: int, image: Image) -> Image:  #201 (line in Coconut source)
        """cropLeft :: Int -> Image -> Image -- no wider than this, without what's to the left"""  #201 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        if w < 0:  #204 (line in Coconut source)
            return error("cannot crop the width to less than zero")  #204 (line in Coconut source)
        if w == 0:  #205 (line in Coconut source)
            return EmptyImage()  #205 (line in Coconut source)
        if w >= imageWidth(image):  #206 (line in Coconut source)
            return image  #206 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #207 (line in Coconut source)
            inside = l = t = old = h = _coconut_sentinel  #207 (line in Coconut source)
            return Crop(inside, l + old - w, t, w, h)  #207 (line in Coconut source)
        _coconut_case_image_6 = _coconut_sentinel  #208 (line in Coconut source)
        return Crop(_coconut_case_image_6, imageWidth(_coconut_case_image_6) - w, 0, w, imageHeight(_coconut_case_image_6))  #208 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 w, image', {"w": 'int', "image": 'Image', "return": 'Image'})  #201 (line in Coconut source)
    def cropLeft(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """cropLeft :: Int -> Image -> Image -- no wider than this, without what's to the left"""  #201 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_5:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_5 = True  #204 (line in Coconut source)
            if _coconut_match_check_5:  #204 (line in Coconut source)
                w = _coconut_match_set_name_w  #204 (line in Coconut source)
                if w < 0:  #204 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop the width to less than zero")  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_5 = False  #204 (line in Coconut source)

        if not _coconut_match_check_5:  #205 (line in Coconut source)
            if _coconut_match_args_len == 2:  #205 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_5 = True  #205 (line in Coconut source)
            if _coconut_match_check_5:  #205 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #205 (line in Coconut source)

        if not _coconut_match_check_5:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #206 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #206 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_41  #206 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_42  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_5 = True  #206 (line in Coconut source)
            if _coconut_match_check_5:  #206 (line in Coconut source)
                w = _coconut_match_set_name_w  #206 (line in Coconut source)
                image = _coconut_match_set_name_image  #206 (line in Coconut source)
                if w >= imageWidth(image):  #206 (line in Coconut source)

                    return image  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_5 = False  #206 (line in Coconut source)

        if not _coconut_match_check_5:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Crop):  #207 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_44[0]  #207 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_44[1]  #207 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_44[2]  #207 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_44[3]  #207 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_44[4]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_5 = True  #207 (line in Coconut source)
            if _coconut_match_check_5:  #207 (line in Coconut source)
                w = _coconut_match_set_name_w  #207 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #207 (line in Coconut source)
                l = _coconut_match_set_name_l  #207 (line in Coconut source)
                t = _coconut_match_set_name_t  #207 (line in Coconut source)
                old = _coconut_match_set_name_old  #207 (line in Coconut source)
                h = _coconut_match_set_name_h  #207 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l + old - w, t, w, h)  #207 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #208 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #208 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_45  #208 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_46  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_5 = True  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)
                w = _coconut_match_set_name_w  #208 (line in Coconut source)
                image = _coconut_match_set_name_image  #208 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, imageWidth(image) - w, 0, w, imageHeight(image))  #208 (line in Coconut source)



        if _coconut_match_check_5 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropLeft', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def cropTop(h: int, image: Image) -> Image:  #211 (line in Coconut source)
        """cropTop :: Int -> Image -> Image -- no taller than this, without what's above"""  #211 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if h < 0:  #214 (line in Coconut source)
            return error("cannot crop the height to less than zero")  #214 (line in Coconut source)
        if h == 0:  #215 (line in Coconut source)
            return EmptyImage()  #215 (line in Coconut source)
        if h >= imageHeight(image):  #216 (line in Coconut source)
            return image  #216 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #217 (line in Coconut source)
            inside = l = t = w = old = _coconut_sentinel  #217 (line in Coconut source)
            return Crop(inside, l, t + old - h, w, h)  #217 (line in Coconut source)
        _coconut_case_image_7 = _coconut_sentinel  #218 (line in Coconut source)
        return Crop(_coconut_case_image_7, 0, imageHeight(_coconut_case_image_7) - h, imageWidth(_coconut_case_image_7), h)  #218 (line in Coconut source)


else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 h, image', {"h": 'int', "image": 'Image', "return": 'Image'})  #211 (line in Coconut source)
    def cropTop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """cropTop :: Int -> Image -> Image -- no taller than this, without what's above"""  #211 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_6:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_6 = True  #214 (line in Coconut source)
            if _coconut_match_check_6:  #214 (line in Coconut source)
                h = _coconut_match_set_name_h  #214 (line in Coconut source)
                if h < 0:  #214 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop the height to less than zero")  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_6 = False  #214 (line in Coconut source)

        if not _coconut_match_check_6:  #215 (line in Coconut source)
            if _coconut_match_args_len == 2:  #215 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_6 = True  #215 (line in Coconut source)
            if _coconut_match_check_6:  #215 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #215 (line in Coconut source)

        if not _coconut_match_check_6:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #216 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #216 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_47  #216 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_48  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_6 = True  #216 (line in Coconut source)
            if _coconut_match_check_6:  #216 (line in Coconut source)
                h = _coconut_match_set_name_h  #216 (line in Coconut source)
                image = _coconut_match_set_name_image  #216 (line in Coconut source)
                if h >= imageHeight(image):  #216 (line in Coconut source)

                    return image  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_6 = False  #216 (line in Coconut source)

        if not _coconut_match_check_6:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Crop):  #217 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_50[0]  #217 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_50[1]  #217 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_50[2]  #217 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_50[3]  #217 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_50[4]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_6 = True  #217 (line in Coconut source)
            if _coconut_match_check_6:  #217 (line in Coconut source)
                h = _coconut_match_set_name_h  #217 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #217 (line in Coconut source)
                l = _coconut_match_set_name_l  #217 (line in Coconut source)
                t = _coconut_match_set_name_t  #217 (line in Coconut source)
                w = _coconut_match_set_name_w  #217 (line in Coconut source)
                old = _coconut_match_set_name_old  #217 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t + old - h, w, h)  #217 (line in Coconut source)

        if not _coconut_match_check_6:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #218 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #218 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_51  #218 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_52  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_6 = True  #218 (line in Coconut source)
            if _coconut_match_check_6:  #218 (line in Coconut source)
                h = _coconut_match_set_name_h  #218 (line in Coconut source)
                image = _coconut_match_set_name_image  #218 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, imageHeight(image) - h, imageWidth(image), h)  #218 (line in Coconut source)



        if _coconut_match_check_6 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropTop', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




@_coconut_tco  #221 (line in Coconut source)
def resize(w: int, h: int, image: Image) -> Image:  #221 (line in Coconut source)
    """resize :: Int -> Int -> Image -> Image -- exactly this large, by cropping it or adding holes"""  #222 (line in Coconut source)
    return _coconut_tail_call_of(resizeHeight)(h, resizeWidth(w, image))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #221 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def resizeWidth(w: int, image: Image) -> Image:  #226 (line in Coconut source)
    """resizeWidth :: Int -> Image -> Image"""  #227 (line in Coconut source)
    if not imageWidth(image):  #228 (line in Coconut source)
        return _coconut_tail_call_of(backgroundFill)(w, imageHeight(image))  #228 (line in Coconut source)
    if w > imageWidth(image):  #230 (line in Coconut source)
        return _coconut_tail_call_of(horizJoin)(image, BGFill(w - imageWidth(image), imageHeight(image)))  #229 (line in Coconut source)
    return _coconut_tail_call_of(cropRight)(w, image)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeWidth)  #226 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def resizeHeight(h: int, image: Image) -> Image:  #235 (line in Coconut source)
    """resizeHeight :: Int -> Image -> Image"""  #236 (line in Coconut source)
    if h > imageHeight(image):  #237 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(image, BGFill(imageWidth(image), h - imageHeight(image)))  #237 (line in Coconut source)
    return _coconut_tail_call_of(cropBottom)(  #237 (line in Coconut source)
        h, image)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeHeight)  #235 (line in Coconut source)


__all__ = [  #242 (line in Coconut source)
    "Image",  #243 (line in Coconut source)
    "imageWidth",  #244 (line in Coconut source)
    "imageHeight",  #245 (line in Coconut source)
    "horizJoin",  #246 (line in Coconut source)
    "vertJoin",  #247 (line in Coconut source)
    "rewriteAttrs", "_coconut_op_U3c_U7c_U3e",  #248 (line in Coconut source)
    "regionWidth",  #250 (line in Coconut source)
    "regionHeight",  #251 (line in Coconut source)
    "emptyImage",  #252 (line in Coconut source)
    "backgroundFill",  #253 (line in Coconut source)
    "horizCat",  #254 (line in Coconut source)
    "vertCat",  #255 (line in Coconut source)
    "string",  #256 (line in Coconut source)
    "text",  #257 (line in Coconut source)
    "text_",  #258 (line in Coconut source)
    "iso10646String",  #259 (line in Coconut source)
    "char",  #260 (line in Coconut source)
    "utf8Bytestring",  #261 (line in Coconut source)
    "utf8Bytestring_",  #262 (line in Coconut source)
    "utf8String",  #263 (line in Coconut source)
    "charFill",  #264 (line in Coconut source)
    "pad",  #265 (line in Coconut source)
    "translate",  #266 (line in Coconut source)
    "translateX",  #267 (line in Coconut source)
    "translateY",  #268 (line in Coconut source)
    "crop",  #269 (line in Coconut source)
    "cropBottom",  #270 (line in Coconut source)
    "cropRight",  #271 (line in Coconut source)
    "cropLeft",  #272 (line in Coconut source)
    "cropTop",  #273 (line in Coconut source)
    "resize",  #274 (line in Coconut source)
    "resizeWidth",  #275 (line in Coconut source)
    "resizeHeight", "_coconut_op_U3c_U2d_U3e",  #276 (line in Coconut source)
    "DisplayRegion",  #278 (line in Coconut source)
    "wcwidth",  #279 (line in Coconut source)
    "wcswidth",  #280 (line in Coconut source)
    "wctwidth",  #281 (line in Coconut source)
    "wctlwidth",  #282 (line in Coconut source)
    "safeWcwidth",  #283 (line in Coconut source)
    "safeWcswidth",  #284 (line in Coconut source)
    "safeWctwidth",  #285 (line in Coconut source)
    "safeWctlwidth"]  #286 (line in Coconut source)
