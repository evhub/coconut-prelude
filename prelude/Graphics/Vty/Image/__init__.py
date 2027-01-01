#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xceea5470

# Compiled with Coconut version 3.4.0-post_dev142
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



from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #8 (line in Coconut source)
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
from prelude.Graphics.Text.Width import wcwidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wcswidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wctwidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import wctlwidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcswidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWctwidth  #25 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWctlwidth  #25 (line in Coconut source)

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
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #73 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #73 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #73 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #73 (line in Coconut source)
            _coconut_case_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #73 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
        return _coconut_tail_call_of(EmptyImage)()  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #74 (line in Coconut source)
                _coconut_match_set_name_image = _coconut.unmatched  #74 (line in Coconut source)
                image = _coconut.unmatched  #74 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #74 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_case_match_to_0[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0:  #74 (line in Coconut source)
                image = _coconut_match_set_name_image  #74 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [image]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return image  #74 (line in Coconut source)
    return _coconut_tail_call_of(join)(  #75 (line in Coconut source)
        _joined(join, images[:len(images) // 2]),  #76 (line in Coconut source)
        _joined(join, images[len(images) // 2:]))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #70 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def horizCat(images: _coconut.typing.Iterable[Image]) -> Image:  #81 (line in Coconut source)
    """horizCat :: [Image] -> Image"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(horizJoin, list(images))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(horizCat)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def vertCat(images: _coconut.typing.Iterable[Image]) -> Image:  #86 (line in Coconut source)
    """vertCat :: [Image] -> Image"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(vertJoin, list(images))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertCat)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def string(attr: Attr, s: str) -> Image:  #91 (line in Coconut source)
    """string :: Attr -> String -> Image -- a line, without any newlines or tabs"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(HorizText)(attr, s, safeWcswidth(s), len(s))  #93 (line in Coconut source)


#: text, text', iso10646String, char -- the same as string
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #91 (line in Coconut source)


text = string  #97 (line in Coconut source)
text_ = string  #98 (line in Coconut source)
iso10646String = string  #99 (line in Coconut source)
char = string  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def utf8Bytestring(attr: Attr, s: bytes) -> Image:  #103 (line in Coconut source)
    """utf8Bytestring :: Attr -> ByteString -> Image"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(string)(attr, s.decode())  #105 (line in Coconut source)


#: utf8Bytestring' :: Attr -> ByteString -> Image
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8Bytestring)  #103 (line in Coconut source)


utf8Bytestring_ = utf8Bytestring  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def utf8String(attr: Attr, s: _coconut.typing.Iterable[int]) -> Image:  #112 (line in Coconut source)
    """utf8String :: Attr -> [Word8] -> Image"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(utf8Bytestring)(attr, bytes(s))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8String)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def charFill(attr: Attr, c: str, w: int, h: int) -> Image:  #117 (line in Coconut source)
    """charFill :: Integral d => Attr -> Char -> d -> d -> Image -- copies of a character, w in each of h lines"""  #118 (line in Coconut source)
    if w > 0 and h > 0:  #121 (line in Coconut source)
        return _coconut_tail_call_of(vertCat)([HorizText(attr, c * w, safeWcwidth(c) * w, w),] * h)  #120 (line in Coconut source)
    return _coconut_tail_call_of(EmptyImage)()  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charFill)  #117 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def pad(left: int, top: int, right: int, bottom: int, image: Image) -> Image:  #126 (line in Coconut source)
    """pad :: Int -> Int -> Int -> Int -> Image -> Image -- adds holes around it"""  #127 (line in Coconut source)
    if min(left, top, right, bottom) >= 0:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_pad)(left, top, right, bottom, image)  #128 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #128 (line in Coconut source)
        "cannot pad by negative amount")  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #126 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _pad(left: int, top: int, right: int, bottom: int, image: Image) -> Image:  #133 (line in Coconut source)

        if left == 0 and top == 0 and right == 0 and bottom == 0:  #135 (line in Coconut source)
            return image  #135 (line in Coconut source)
        if left == 0 and top == 0 and right == 0:  #136 (line in Coconut source)
            _coconut_case_b_0 = bottom  #136 (line in Coconut source)
            _coconut_where_w_0 = imageWidth(image)  #139 (line in Coconut source)
            return VertJoin(  #136 (line in Coconut source)
                image, BGFill(_coconut_where_w_0, _coconut_case_b_0), _coconut_where_w_0, imageHeight(image) + _coconut_case_b_0)  #137 (line in Coconut source)

        if left == 0 and top == 0:  #140 (line in Coconut source)
            _coconut_case_r_0 = right  #140 (line in Coconut source)
            _coconut_case_b_1 = bottom  #140 (line in Coconut source)
            _coconut_where_h_0 = imageHeight(image)  #143 (line in Coconut source)
            return _pad(  #140 (line in Coconut source)
                0, 0, 0, _coconut_case_b_1, HorizJoin(image, BGFill(_coconut_case_r_0, _coconut_where_h_0), imageWidth(image) + _coconut_case_r_0, _coconut_where_h_0))  #141 (line in Coconut source)

        if left == 0:  #144 (line in Coconut source)
            _coconut_case_t_0 = top  #144 (line in Coconut source)
            _coconut_case_r_1 = right  #144 (line in Coconut source)
            _coconut_case_b_2 = bottom  #144 (line in Coconut source)
            _coconut_where_w_1 = imageWidth(image)  #147 (line in Coconut source)
            return _pad(  #144 (line in Coconut source)
                0, 0, _coconut_case_r_1, _coconut_case_b_2, VertJoin(BGFill(_coconut_where_w_1, _coconut_case_t_0), image, _coconut_where_w_1, imageHeight(image) + _coconut_case_t_0))  #145 (line in Coconut source)

        l = left  #148 (line in Coconut source)
        _coconut_case_t_1 = top  #148 (line in Coconut source)
        _coconut_case_r_2 = right  #148 (line in Coconut source)
        _coconut_case_b_3 = bottom  #148 (line in Coconut source)
        _coconut_where_h_1 = imageHeight(image)  #151 (line in Coconut source)


        return _pad(  #148 (line in Coconut source)
            0, _coconut_case_t_1, _coconut_case_r_2, _coconut_case_b_3, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1))  #149 (line in Coconut source)

else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('4 left, top, right, bottom, image', {"left": 'int', "top": 'int', "right": 'int', "bottom": 'int', "image": 'Image', "return": 'Image'})  #133 (line in Coconut source)
    def _pad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)

        while True:  #133 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
            if not _coconut_match_check_0:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0) and (_coconut_match_args[2] == 0) and (_coconut_match_args[3] == 0):  #135 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #135 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_0  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
                if _coconut_match_check_0:  #135 (line in Coconut source)
                    image = _coconut_match_set_name_image  #135 (line in Coconut source)

                    return image  #135 (line in Coconut source)

            if not _coconut_match_check_0:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0) and (_coconut_match_args[2] == 0):  #136 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #136 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #136 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1  #136 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_2  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    b = _coconut_match_set_name_b  #136 (line in Coconut source)
                    image = _coconut_match_set_name_image  #136 (line in Coconut source)

                    _coconut_where_w_0 = imageWidth(image)  #139 (line in Coconut source)
                    return _coconut_tail_call_of(VertJoin)(  #136 (line in Coconut source)
                        image, BGFill(_coconut_where_w_0, b), _coconut_where_w_0, imageHeight(image) + b)  #137 (line in Coconut source)


            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0):  #140 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #140 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #140 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #140 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3  #140 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4  #140 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_5  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    r = _coconut_match_set_name_r  #140 (line in Coconut source)
                    b = _coconut_match_set_name_b  #140 (line in Coconut source)
                    image = _coconut_match_set_name_image  #140 (line in Coconut source)

                    _coconut_where_h_0 = imageHeight(image)  #143 (line in Coconut source)
                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #140 (line in Coconut source)
                            0, 0, 0, b, HorizJoin(image, BGFill(r, _coconut_where_h_0), imageWidth(image) + r, _coconut_where_h_0),), {}  #141 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #140 (line in Coconut source)
                            0, 0, 0, b, HorizJoin(image, BGFill(r, _coconut_where_h_0), imageWidth(image) + r, _coconut_where_h_0))  #141 (line in Coconut source)



            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    if _coconut_match_args[0] == 0:  #144 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #144 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #144 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #144 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #144 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6  #144 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_7  #144 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8  #144 (line in Coconut source)
                        _coconut_match_set_name_image = _coconut_match_temp_9  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    t = _coconut_match_set_name_t  #144 (line in Coconut source)
                    r = _coconut_match_set_name_r  #144 (line in Coconut source)
                    b = _coconut_match_set_name_b  #144 (line in Coconut source)
                    image = _coconut_match_set_name_image  #144 (line in Coconut source)

                    _coconut_where_w_1 = imageWidth(image)  #147 (line in Coconut source)
                    try:  #144 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #144 (line in Coconut source)
                    except _coconut.NameError:  #144 (line in Coconut source)
                        _coconut_tre_check_0 = False  #144 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #144 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #144 (line in Coconut source)
                            0, 0, r, b, VertJoin(BGFill(_coconut_where_w_1, t), image, _coconut_where_w_1, imageHeight(image) + t),), {}  #145 (line in Coconut source)
                        continue  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #144 (line in Coconut source)
                            0, 0, r, b, VertJoin(BGFill(_coconut_where_w_1, t), image, _coconut_where_w_1, imageHeight(image) + t))  #145 (line in Coconut source)



            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("image" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #148 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #148 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #148 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #148 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("image")  #148 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_10  #148 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_11  #148 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_12  #148 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_13  #148 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_14  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    l = _coconut_match_set_name_l  #148 (line in Coconut source)
                    t = _coconut_match_set_name_t  #148 (line in Coconut source)
                    r = _coconut_match_set_name_r  #148 (line in Coconut source)
                    b = _coconut_match_set_name_b  #148 (line in Coconut source)
                    image = _coconut_match_set_name_image  #148 (line in Coconut source)

                    _coconut_where_h_1 = imageHeight(image)  #151 (line in Coconut source)


                    try:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #148 (line in Coconut source)
                    except _coconut.NameError:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = False  #148 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #148 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #148 (line in Coconut source)
                            0, t, r, b, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1),), {}  #149 (line in Coconut source)
                        continue  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(  #148 (line in Coconut source)
                            0, t, r, b, HorizJoin(BGFill(l, _coconut_where_h_1), image, imageWidth(image) + l, _coconut_where_h_1))  #149 (line in Coconut source)



            if _coconut_match_check_0 is False:  #133 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pad', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
            return None  #133 (line in Coconut source)

    _coconut_recursive_func_0 = _pad  #133 (line in Coconut source)



@_coconut_tco  #154 (line in Coconut source)
def translate(x: int, y: int, image: Image) -> Image:  #154 (line in Coconut source)
    """translate :: Int -> Int -> Image -> Image -- moves it, losing what goes past the left or the top"""  #155 (line in Coconut source)
    return _coconut_tail_call_of(translateX)(x, translateY(y, image))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #154 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def translateX(x: int, image: Image) -> Image:  #159 (line in Coconut source)
        """translateX :: Int -> Image -> Image"""  #159 (line in Coconut source)

        if x == 0:  #162 (line in Coconut source)
            return image  #162 (line in Coconut source)
        if x < -imageWidth(image):  #163 (line in Coconut source)
            return EmptyImage()  #163 (line in Coconut source)
        _coconut_case_image_0 = _coconut_sentinel  #164 (line in Coconut source)
        if x < 0:  #164 (line in Coconut source)
            return cropLeft(imageWidth(_coconut_case_image_0) + x, _coconut_case_image_0)  #164 (line in Coconut source)
        _coconut_case_image_1 = _coconut_sentinel  #165 (line in Coconut source)
        _coconut_where_h_2 = imageHeight(_coconut_case_image_1)  #166 (line in Coconut source)


        return HorizJoin(BGFill(x, _coconut_where_h_2), _coconut_case_image_1, imageWidth(_coconut_case_image_1) + x, _coconut_where_h_2)  #165 (line in Coconut source)

else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('0 x, image', {"x": 'int', "image": 'Image', "return": 'Image'})  #159 (line in Coconut source)
    def translateX(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
        """translateX :: Int -> Image -> Image"""  #159 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #162 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #162 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_15  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                image = _coconut_match_set_name_image  #162 (line in Coconut source)

                return image  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #163 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_17  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                image = _coconut_match_set_name_image  #163 (line in Coconut source)
                if x < -imageWidth(image):  #163 (line in Coconut source)

                    return _coconut_tail_call_of(EmptyImage)()  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_1 = False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #164 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_19  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                image = _coconut_match_set_name_image  #164 (line in Coconut source)
                if x < 0:  #164 (line in Coconut source)

                    return _coconut_tail_call_of(cropLeft)(imageWidth(image) + x, image)  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #165 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_21  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)
                image = _coconut_match_set_name_image  #165 (line in Coconut source)

                _coconut_where_h_2 = imageHeight(image)  #166 (line in Coconut source)


                return _coconut_tail_call_of(HorizJoin)(BGFill(x, _coconut_where_h_2), image, imageWidth(image) + x, _coconut_where_h_2)  #165 (line in Coconut source)


        if _coconut_match_check_1 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def translateX', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def translateY(y: int, image: Image) -> Image:  #169 (line in Coconut source)
        """translateY :: Int -> Image -> Image"""  #169 (line in Coconut source)

        if y == 0:  #172 (line in Coconut source)
            return image  #172 (line in Coconut source)
        if y < -imageHeight(image):  #173 (line in Coconut source)
            return EmptyImage()  #173 (line in Coconut source)
        _coconut_case_image_2 = _coconut_sentinel  #174 (line in Coconut source)
        if y < 0:  #174 (line in Coconut source)
            return cropTop(imageHeight(_coconut_case_image_2) + y, _coconut_case_image_2)  #174 (line in Coconut source)
        _coconut_case_image_3 = _coconut_sentinel  #175 (line in Coconut source)
        _coconut_where_w_2 = imageWidth(_coconut_case_image_3)  #176 (line in Coconut source)


        return VertJoin(BGFill(_coconut_where_w_2, y), _coconut_case_image_3, _coconut_where_w_2, imageHeight(_coconut_case_image_3) + y)  #175 (line in Coconut source)

else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('0 y, image', {"y": 'int', "image": 'Image', "return": 'Image'})  #169 (line in Coconut source)
    def translateY(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """translateY :: Int -> Image -> Image"""  #169 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #172 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #172 (line in Coconut source)
                    _coconut_match_set_name_image = _coconut_match_temp_22  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                image = _coconut_match_set_name_image  #172 (line in Coconut source)

                return image  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #173 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #173 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_23  #173 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_24  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                y = _coconut_match_set_name_y  #173 (line in Coconut source)
                image = _coconut_match_set_name_image  #173 (line in Coconut source)
                if y < -imageHeight(image):  #173 (line in Coconut source)

                    return _coconut_tail_call_of(EmptyImage)()  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_2 = False  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #174 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #174 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_25  #174 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_26  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                y = _coconut_match_set_name_y  #174 (line in Coconut source)
                image = _coconut_match_set_name_image  #174 (line in Coconut source)
                if y < 0:  #174 (line in Coconut source)

                    return _coconut_tail_call_of(cropTop)(imageHeight(image) + y, image)  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_2 = False  #174 (line in Coconut source)

        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #175 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #175 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #175 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_28  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                y = _coconut_match_set_name_y  #175 (line in Coconut source)
                image = _coconut_match_set_name_image  #175 (line in Coconut source)

                _coconut_where_w_2 = imageWidth(image)  #176 (line in Coconut source)


                return _coconut_tail_call_of(VertJoin)(BGFill(_coconut_where_w_2, y), image, _coconut_where_w_2, imageHeight(image) + y)  #175 (line in Coconut source)


        if _coconut_match_check_2 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def translateY', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




@_coconut_tco  #179 (line in Coconut source)
def crop(w: int, h: int, image: Image) -> Image:  #179 (line in Coconut source)
    """crop :: Int -> Int -> Image -> Image -- no wider or taller than this, without what's to the right and below"""  #180 (line in Coconut source)
    if w and h:  #181 (line in Coconut source)
        return _coconut_tail_call_of(cropBottom)(h, cropRight(w, image))  #181 (line in Coconut source)
    return _coconut_tail_call_of(EmptyImage)()  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crop)  #179 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def cropBottom(h: int, image: Image) -> Image:  #184 (line in Coconut source)
        """cropBottom :: Int -> Image -> Image -- no taller than this, without what's below"""  #184 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        if h < 0:  #187 (line in Coconut source)
            return error("cannot crop height to less than zero")  #187 (line in Coconut source)
        if h == 0:  #188 (line in Coconut source)
            return EmptyImage()  #188 (line in Coconut source)
        if h >= imageHeight(image):  #189 (line in Coconut source)
            return image  #189 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #190 (line in Coconut source)
            inside = l = t = w = _coconut_sentinel  #190 (line in Coconut source)
            return Crop(inside, l, t, w, h)  #190 (line in Coconut source)
        _coconut_case_image_4 = _coconut_sentinel  #191 (line in Coconut source)
        return Crop(_coconut_case_image_4, 0, 0, imageWidth(_coconut_case_image_4), h)  #191 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 h, image', {"h": 'int', "image": 'Image', "return": 'Image'})  #184 (line in Coconut source)
    def cropBottom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """cropBottom :: Int -> Image -> Image -- no taller than this, without what's below"""  #184 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                h = _coconut_match_set_name_h  #187 (line in Coconut source)
                if h < 0:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop height to less than zero")  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_3 = False  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2:  #188 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_3 = True  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #188 (line in Coconut source)

        if not _coconut_match_check_3:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #189 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #189 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_29  #189 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_30  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_3 = True  #189 (line in Coconut source)
            if _coconut_match_check_3:  #189 (line in Coconut source)
                h = _coconut_match_set_name_h  #189 (line in Coconut source)
                image = _coconut_match_set_name_image  #189 (line in Coconut source)
                if h >= imageHeight(image):  #189 (line in Coconut source)

                    return image  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut_match_check_3 = False  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Crop if TYPE_CHECKING or _coconut_type(Crop) is _coconut_type else _coconut_checkable(Crop)):  #190 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_32[0]  #190 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_32[1]  #190 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_32[2]  #190 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_32[3]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_3 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #190 (line in Coconut source)
                        _coconut_match_check_3 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, Crop, 'Crop', 5, ())  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                h = _coconut_match_set_name_h  #190 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #190 (line in Coconut source)
                l = _coconut_match_set_name_l  #190 (line in Coconut source)
                t = _coconut_match_set_name_t  #190 (line in Coconut source)
                w = _coconut_match_set_name_w  #190 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t, w, h)  #190 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #191 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #191 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_33  #191 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_34  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                h = _coconut_match_set_name_h  #191 (line in Coconut source)
                image = _coconut_match_set_name_image  #191 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, 0, imageWidth(image), h)  #191 (line in Coconut source)



        if not _coconut_match_check_3:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropBottom', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #184 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def cropRight(w: int, image: Image) -> Image:  #194 (line in Coconut source)
        """cropRight :: Int -> Image -> Image -- no wider than this, without what's to the right"""  #194 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if w < 0:  #197 (line in Coconut source)
            return error("cannot crop width to less than zero")  #197 (line in Coconut source)
        if w == 0:  #198 (line in Coconut source)
            return EmptyImage()  #198 (line in Coconut source)
        if w >= imageWidth(image):  #199 (line in Coconut source)
            return image  #199 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #200 (line in Coconut source)
            inside = l = t = h = _coconut_sentinel  #200 (line in Coconut source)
            return Crop(inside, l, t, w, h)  #200 (line in Coconut source)
        _coconut_case_image_5 = _coconut_sentinel  #201 (line in Coconut source)
        return Crop(_coconut_case_image_5, 0, 0, w, imageHeight(_coconut_case_image_5))  #201 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 w, image', {"w": 'int', "image": 'Image', "return": 'Image'})  #194 (line in Coconut source)
    def cropRight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """cropRight :: Int -> Image -> Image -- no wider than this, without what's to the right"""  #194 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_4:  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                w = _coconut_match_set_name_w  #197 (line in Coconut source)
                if w < 0:  #197 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop width to less than zero")  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_4 = False  #197 (line in Coconut source)

        if not _coconut_match_check_4:  #198 (line in Coconut source)
            if _coconut_match_args_len == 2:  #198 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #199 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #199 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_35  #199 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_36  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_4 = True  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                w = _coconut_match_set_name_w  #199 (line in Coconut source)
                image = _coconut_match_set_name_image  #199 (line in Coconut source)
                if w >= imageWidth(image):  #199 (line in Coconut source)

                    return image  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_4 = False  #199 (line in Coconut source)

        if not _coconut_match_check_4:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Crop if TYPE_CHECKING or _coconut_type(Crop) is _coconut_type else _coconut_checkable(Crop)):  #200 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_38[0]  #200 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_38[1]  #200 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_38[2]  #200 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_38[4]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_4 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #200 (line in Coconut source)
                        _coconut_match_check_4 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_37, Crop, 'Crop', 5, ())  #200 (line in Coconut source)
            if _coconut_match_check_4:  #200 (line in Coconut source)
                w = _coconut_match_set_name_w  #200 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #200 (line in Coconut source)
                l = _coconut_match_set_name_l  #200 (line in Coconut source)
                t = _coconut_match_set_name_t  #200 (line in Coconut source)
                h = _coconut_match_set_name_h  #200 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t, w, h)  #200 (line in Coconut source)

        if not _coconut_match_check_4:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #201 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #201 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_39  #201 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_40  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_4 = True  #201 (line in Coconut source)
            if _coconut_match_check_4:  #201 (line in Coconut source)
                w = _coconut_match_set_name_w  #201 (line in Coconut source)
                image = _coconut_match_set_name_image  #201 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, 0, w, imageHeight(image))  #201 (line in Coconut source)



        if not _coconut_match_check_4:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropRight', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #194 (line in Coconut source)




if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def cropLeft(w: int, image: Image) -> Image:  #204 (line in Coconut source)
        """cropLeft :: Int -> Image -> Image -- no wider than this, without what's to the left"""  #204 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if w < 0:  #207 (line in Coconut source)
            return error("cannot crop the width to less than zero")  #207 (line in Coconut source)
        if w == 0:  #208 (line in Coconut source)
            return EmptyImage()  #208 (line in Coconut source)
        if w >= imageWidth(image):  #209 (line in Coconut source)
            return image  #209 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #210 (line in Coconut source)
            inside = l = t = old = h = _coconut_sentinel  #210 (line in Coconut source)
            return Crop(inside, l + old - w, t, w, h)  #210 (line in Coconut source)
        _coconut_case_image_6 = _coconut_sentinel  #211 (line in Coconut source)
        return Crop(_coconut_case_image_6, imageWidth(_coconut_case_image_6) - w, 0, w, imageHeight(_coconut_case_image_6))  #211 (line in Coconut source)


else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('0 w, image', {"w": 'int', "image": 'Image', "return": 'Image'})  #204 (line in Coconut source)
    def cropLeft(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """cropLeft :: Int -> Image -> Image -- no wider than this, without what's to the left"""  #204 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_5:  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_5 = True  #207 (line in Coconut source)
            if _coconut_match_check_5:  #207 (line in Coconut source)
                w = _coconut_match_set_name_w  #207 (line in Coconut source)
                if w < 0:  #207 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop the width to less than zero")  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_5 = False  #207 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            if _coconut_match_args_len == 2:  #208 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_5 = True  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #208 (line in Coconut source)

        if not _coconut_match_check_5:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #209 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #209 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_41  #209 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_42  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_5 = True  #209 (line in Coconut source)
            if _coconut_match_check_5:  #209 (line in Coconut source)
                w = _coconut_match_set_name_w  #209 (line in Coconut source)
                image = _coconut_match_set_name_image  #209 (line in Coconut source)
                if w >= imageWidth(image):  #209 (line in Coconut source)

                    return image  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_5 = False  #209 (line in Coconut source)

        if not _coconut_match_check_5:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Crop if TYPE_CHECKING or _coconut_type(Crop) is _coconut_type else _coconut_checkable(Crop)):  #210 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_44[0]  #210 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_44[1]  #210 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_44[2]  #210 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_44[3]  #210 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_44[4]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_5 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #210 (line in Coconut source)
                        _coconut_match_check_5 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_43, Crop, 'Crop', 5, ())  #210 (line in Coconut source)
            if _coconut_match_check_5:  #210 (line in Coconut source)
                w = _coconut_match_set_name_w  #210 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #210 (line in Coconut source)
                l = _coconut_match_set_name_l  #210 (line in Coconut source)
                t = _coconut_match_set_name_t  #210 (line in Coconut source)
                old = _coconut_match_set_name_old  #210 (line in Coconut source)
                h = _coconut_match_set_name_h  #210 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l + old - w, t, w, h)  #210 (line in Coconut source)

        if not _coconut_match_check_5:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #211 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #211 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_45  #211 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_46  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_5 = True  #211 (line in Coconut source)
            if _coconut_match_check_5:  #211 (line in Coconut source)
                w = _coconut_match_set_name_w  #211 (line in Coconut source)
                image = _coconut_match_set_name_image  #211 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, imageWidth(image) - w, 0, w, imageHeight(image))  #211 (line in Coconut source)



        if not _coconut_match_check_5:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropLeft', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #204 (line in Coconut source)




if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def cropTop(h: int, image: Image) -> Image:  #214 (line in Coconut source)
        """cropTop :: Int -> Image -> Image -- no taller than this, without what's above"""  #214 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        if h < 0:  #217 (line in Coconut source)
            return error("cannot crop the height to less than zero")  #217 (line in Coconut source)
        if h == 0:  #218 (line in Coconut source)
            return EmptyImage()  #218 (line in Coconut source)
        if h >= imageHeight(image):  #219 (line in Coconut source)
            return image  #219 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #220 (line in Coconut source)
            inside = l = t = w = old = _coconut_sentinel  #220 (line in Coconut source)
            return Crop(inside, l, t + old - h, w, h)  #220 (line in Coconut source)
        _coconut_case_image_7 = _coconut_sentinel  #221 (line in Coconut source)
        return Crop(_coconut_case_image_7, 0, imageHeight(_coconut_case_image_7) - h, imageWidth(_coconut_case_image_7), h)  #221 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 h, image', {"h": 'int', "image": 'Image', "return": 'Image'})  #214 (line in Coconut source)
    def cropTop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """cropTop :: Int -> Image -> Image -- no taller than this, without what's above"""  #214 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_6:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_6 = True  #217 (line in Coconut source)
            if _coconut_match_check_6:  #217 (line in Coconut source)
                h = _coconut_match_set_name_h  #217 (line in Coconut source)
                if h < 0:  #217 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot crop the height to less than zero")  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_6 = False  #217 (line in Coconut source)

        if not _coconut_match_check_6:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2:  #218 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_6 = True  #218 (line in Coconut source)
            if _coconut_match_check_6:  #218 (line in Coconut source)

                return _coconut_tail_call_of(EmptyImage)()  #218 (line in Coconut source)

        if not _coconut_match_check_6:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #219 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #219 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_47  #219 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_48  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_6 = True  #219 (line in Coconut source)
            if _coconut_match_check_6:  #219 (line in Coconut source)
                h = _coconut_match_set_name_h  #219 (line in Coconut source)
                image = _coconut_match_set_name_image  #219 (line in Coconut source)
                if h >= imageHeight(image):  #219 (line in Coconut source)

                    return image  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_6 = False  #219 (line in Coconut source)

        if not _coconut_match_check_6:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Crop if TYPE_CHECKING or _coconut_type(Crop) is _coconut_type else _coconut_checkable(Crop)):  #220 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_50[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_50[1]  #220 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_50[2]  #220 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_50[3]  #220 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_50[4]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_6 = True  #220 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #220 (line in Coconut source)
                        _coconut_match_check_6 = None  #220 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_49, Crop, 'Crop', 5, ())  #220 (line in Coconut source)
            if _coconut_match_check_6:  #220 (line in Coconut source)
                h = _coconut_match_set_name_h  #220 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #220 (line in Coconut source)
                l = _coconut_match_set_name_l  #220 (line in Coconut source)
                t = _coconut_match_set_name_t  #220 (line in Coconut source)
                w = _coconut_match_set_name_w  #220 (line in Coconut source)
                old = _coconut_match_set_name_old  #220 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(inside, l, t + old - h, w, h)  #220 (line in Coconut source)

        if not _coconut_match_check_6:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #221 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #221 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_51  #221 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_52  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_6 = True  #221 (line in Coconut source)
            if _coconut_match_check_6:  #221 (line in Coconut source)
                h = _coconut_match_set_name_h  #221 (line in Coconut source)
                image = _coconut_match_set_name_image  #221 (line in Coconut source)

                return _coconut_tail_call_of(Crop)(image, 0, imageHeight(image) - h, imageWidth(image), h)  #221 (line in Coconut source)



        if not _coconut_match_check_6:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cropTop', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #214 (line in Coconut source)




@_coconut_tco  #224 (line in Coconut source)
def resize(w: int, h: int, image: Image) -> Image:  #224 (line in Coconut source)
    """resize :: Int -> Int -> Image -> Image -- exactly this large, by cropping it or adding holes"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(resizeHeight)(h, resizeWidth(w, image))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #224 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def resizeWidth(w: int, image: Image) -> Image:  #229 (line in Coconut source)
    """resizeWidth :: Int -> Image -> Image"""  #230 (line in Coconut source)
    if not imageWidth(image):  #231 (line in Coconut source)
        return _coconut_tail_call_of(backgroundFill)(w, imageHeight(image))  #231 (line in Coconut source)
    if w > imageWidth(image):  #233 (line in Coconut source)
        return _coconut_tail_call_of(horizJoin)(image, BGFill(w - imageWidth(image), imageHeight(image)))  #232 (line in Coconut source)
    return _coconut_tail_call_of(cropRight)(w, image)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeWidth)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def resizeHeight(h: int, image: Image) -> Image:  #238 (line in Coconut source)
    """resizeHeight :: Int -> Image -> Image"""  #239 (line in Coconut source)
    if h > imageHeight(image):  #240 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(image, BGFill(imageWidth(image), h - imageHeight(image)))  #240 (line in Coconut source)
    return _coconut_tail_call_of(cropBottom)(  #240 (line in Coconut source)
        h, image)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeHeight)  #238 (line in Coconut source)


__all__ = [  #245 (line in Coconut source)
    "Image",  #246 (line in Coconut source)
    "imageWidth",  #247 (line in Coconut source)
    "imageHeight",  #248 (line in Coconut source)
    "horizJoin",  #249 (line in Coconut source)
    "vertJoin",  #250 (line in Coconut source)
    "rewriteAttrs", "_coconut_op_U3c_U7c_U3e",  #251 (line in Coconut source)
    "regionWidth",  #253 (line in Coconut source)
    "regionHeight",  #254 (line in Coconut source)
    "emptyImage",  #255 (line in Coconut source)
    "backgroundFill",  #256 (line in Coconut source)
    "horizCat",  #257 (line in Coconut source)
    "vertCat",  #258 (line in Coconut source)
    "string",  #259 (line in Coconut source)
    "text",  #260 (line in Coconut source)
    "text_",  #261 (line in Coconut source)
    "iso10646String",  #262 (line in Coconut source)
    "char",  #263 (line in Coconut source)
    "utf8Bytestring",  #264 (line in Coconut source)
    "utf8Bytestring_",  #265 (line in Coconut source)
    "utf8String",  #266 (line in Coconut source)
    "charFill",  #267 (line in Coconut source)
    "pad",  #268 (line in Coconut source)
    "translate",  #269 (line in Coconut source)
    "translateX",  #270 (line in Coconut source)
    "translateY",  #271 (line in Coconut source)
    "crop",  #272 (line in Coconut source)
    "cropBottom",  #273 (line in Coconut source)
    "cropRight",  #274 (line in Coconut source)
    "cropLeft",  #275 (line in Coconut source)
    "cropTop",  #276 (line in Coconut source)
    "resize",  #277 (line in Coconut source)
    "resizeWidth",  #278 (line in Coconut source)
    "resizeHeight", "_coconut_op_U3c_U2d_U3e",  #279 (line in Coconut source)
    "DisplayRegion",  #281 (line in Coconut source)
    "wcwidth",  #282 (line in Coconut source)
    "wcswidth",  #283 (line in Coconut source)
    "wctwidth",  #284 (line in Coconut source)
    "wctlwidth",  #285 (line in Coconut source)
    "safeWcwidth",  #286 (line in Coconut source)
    "safeWcswidth",  #287 (line in Coconut source)
    "safeWctwidth",  #288 (line in Coconut source)
    "safeWctlwidth"]  #289 (line in Coconut source)
