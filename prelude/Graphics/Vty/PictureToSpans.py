#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1246caf9

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Graphics/Vty/PictureToSpans.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.PictureToSpans: what's on each line of the screen, from images.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #8 (line in Coconut source)
from prelude.Graphics.Text.Width import wcswidth  #8 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import currentAttr  #9 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #10 (line in Coconut source)
from prelude.Graphics.Vty.Image import emptyImage  #10 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import BGFill  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import Crop  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import EmptyImage  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import HorizJoin  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import HorizText  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import Image  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import VertJoin  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import clipText  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import imageHeight  #11 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import imageWidth  #11 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Background  #14 (line in Coconut source)
from prelude.Graphics.Vty.Picture import ClearBackground  #14 (line in Coconut source)
from prelude.Graphics.Vty.Picture import FilledBackground  #14 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Picture  #14 (line in Coconut source)
from prelude.Graphics.Vty.Span import DisplayOps  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import RowEnd  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOp  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOps  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import spanOpsAffectedColumns  #15 (line in Coconut source)
from prelude.Graphics.Vty.Span import splitOpsAt  #15 (line in Coconut source)


def displayOpsForPic(pic: Picture, region: DisplayRegion) -> DisplayOps:  #27 (line in Coconut source)
    """displayOpsForPic :: Picture -> DisplayRegion -> DisplayOps"""  #28 (line in Coconut source)
    if 0 in region:  #29 (line in Coconut source)
        return ()  #30 (line in Coconut source)
    layers = [_layer(image, *region) for image in pic.picLayers or (emptyImage,)]  #31 (line in Coconut source)
    return tuple((_without_holes(pic.picBackground, reduce(_merge_row, rows)) for rows in zip(*layers)))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsForPic)  #27 (line in Coconut source)


def _layer(image: Image, width: int, height: int) -> DisplayOps:  #35 (line in Coconut source)
    """All of the lines of the screen, with holes where an image isn't."""  #36 (line in Coconut source)
    rows = [_completed(row, width) for row in _rows(image, 0, 0, width, height)]  #37 (line in Coconut source)
    return (*rows, *[(Skip(width),),] * (height - len(rows)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #35 (line in Coconut source)


def _completed(row: SpanOps, width: int) -> SpanOps:  #41 (line in Coconut source)
    _coconut_where_missing_0 = width - spanOpsAffectedColumns(row)  #43 (line in Coconut source)


    return row if _coconut_where_missing_0 <= 0 else (*row, Skip(_coconut_where_missing_0))  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #41 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _rows(image: Image, left: int, top: int, width: int, height: int) -> T.List[SpanOps]:  #46 (line in Coconut source)
    """
    The lines of the part of an image that starts at a column and a row of
    it, and that's no larger than a width and a height.
    """  #50 (line in Coconut source)
    while True:  #46 (line in Coconut source)
        if width <= 0 or height <= 0 or left >= imageWidth(image) or top >= imageHeight(image):  #51 (line in Coconut source)
            return []  #52 (line in Coconut source)
        _coconut_case_match_to_0 = image  #53 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #54 (line in Coconut source)
            _coconut_match_set_name_attr = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_chars = _coconut_sentinel  #54 (line in Coconut source)
            attr = _coconut_sentinel  #54 (line in Coconut source)
            text = _coconut_sentinel  #54 (line in Coconut source)
            out = _coconut_sentinel  #54 (line in Coconut source)
            chars = _coconut_sentinel  #54 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HorizText):  #54 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, HorizText, 'HorizText', 4)  # type: _coconut_matched_fields  #54 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #54 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[1]  #54 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_0[2]  #54 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_match_temp_0[3]  #54 (line in Coconut source)
                _coconut_case_match_check_0 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_0:  #54 (line in Coconut source)
            attr = _coconut_match_set_name_attr  #54 (line in Coconut source)
            text = _coconut_match_set_name_text  #54 (line in Coconut source)
            out = _coconut_match_set_name_out  #54 (line in Coconut source)
            chars = _coconut_match_set_name_chars  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
            if left <= 0 and out <= width:  #55 (line in Coconut source)
                return [(TextSpan(attr, out, chars, text),),]  #56 (line in Coconut source)
            clipped = clipText(text, left, width)  #57 (line in Coconut source)
            return [(TextSpan(attr, wcswidth(clipped), len(clipped), clipped),),]  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #59 (line in Coconut source)
                first = _coconut_sentinel  #59 (line in Coconut source)
                second = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HorizJoin):  #59 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, HorizJoin, 'HorizJoin', 4)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_1[1]  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_case_match_check_0:  #59 (line in Coconut source)
                first = _coconut_match_set_name_first  #59 (line in Coconut source)
                second = _coconut_match_set_name_second  #59 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
                across = imageWidth(first)  #60 (line in Coconut source)
                befores = _rows(first, left, top, width, height)  #61 (line in Coconut source)
                afters = _rows(second, max(0, left - across), top, width - max(0, across - left), height)  #62 (line in Coconut source)
                return [before + after for before, after in zip(befores, afters)] if befores and afters else (  #63 (line in Coconut source)
                    befores or afters)  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #66 (line in Coconut source)
                first = _coconut_sentinel  #66 (line in Coconut source)
                second = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, VertJoin):  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, VertJoin, 'VertJoin', 4)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #66 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_2[0]  #66 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_2[1]  #66 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_0:  #66 (line in Coconut source)
                first = _coconut_match_set_name_first  #66 (line in Coconut source)
                second = _coconut_match_set_name_second  #66 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
                down = imageHeight(first)  #67 (line in Coconut source)
                return (  #68 (line in Coconut source)
                    _rows(first, left, top, width, height)  #69 (line in Coconut source)
                    + _rows(second, left, max(0, top - down), width, height - max(0, down - top)))  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #72 (line in Coconut source)
                w = _coconut_sentinel  #72 (line in Coconut source)
                h = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BGFill):  #72 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, BGFill, 'BGFill', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #72 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_3[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_3[1]  #72 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_case_match_check_0:  #72 (line in Coconut source)
                w = _coconut_match_set_name_w  #72 (line in Coconut source)
                h = _coconut_match_set_name_h  #72 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
                return [(Skip(min(w - left, width)),),] * min(h - top, height)  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_over = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #74 (line in Coconut source)
                inside = _coconut_sentinel  #74 (line in Coconut source)
                skip = _coconut_sentinel  #74 (line in Coconut source)
                over = _coconut_sentinel  #74 (line in Coconut source)
                w = _coconut_sentinel  #74 (line in Coconut source)
                h = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Crop):  #74 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #74 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_4[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_match_temp_4[1]  #74 (line in Coconut source)
                    _coconut_match_set_name_over = _coconut_match_temp_4[2]  #74 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_4[3]  #74 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_4[4]  #74 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0:  #74 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #74 (line in Coconut source)
                skip = _coconut_match_set_name_skip  #74 (line in Coconut source)
                over = _coconut_match_set_name_over  #74 (line in Coconut source)
                w = _coconut_match_set_name_w  #74 (line in Coconut source)
                h = _coconut_match_set_name_h  #74 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
                try:  #75 (line in Coconut source)
                    _coconut_tre_check_0 = _rows is _coconut_recursive_func_0  #75 (line in Coconut source)
                except _coconut.NameError:  #75 (line in Coconut source)
                    _coconut_tre_check_0 = False  #75 (line in Coconut source)
                if _coconut_tre_check_0:  #75 (line in Coconut source)
                    (image, left, top, width, height,) = (inside, left + skip, top + over, min(w - left, width), min(h - top, height),)  #75 (line in Coconut source)
                    continue  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    return _coconut_tail_call_of(_rows)(inside, left + skip, top + over, min(w - left, width), min(h - top, height))  #75 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, EmptyImage):  #76 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, EmptyImage, 'EmptyImage', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #76 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
                return []  #77 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(HorizText, 4)[0] or HorizText) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(HorizJoin, 4)[0] or HorizJoin) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(VertJoin, 4)[0] or VertJoin) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(BGFill, 2)[0] or BGFill) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Crop, 5)[0] or Crop) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(EmptyImage, 0)[0] or EmptyImage):  #53 (line in Coconut source)
                    _coconut.match_already_handled()  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #53 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #53 (line in Coconut source)
                try: assert not _coconut.isinstance(image, (_coconut.unhandled_data_type(HorizText, 4)[0] or HorizText, _coconut.unhandled_data_type(HorizJoin, 4)[0] or HorizJoin, _coconut.unhandled_data_type(VertJoin, 4)[0] or VertJoin, _coconut.unhandled_data_type(BGFill, 2)[0] or BGFill, _coconut.unhandled_data_type(Crop, 5)[0] or Crop, _coconut.unhandled_data_type(EmptyImage, 0)[0] or EmptyImage))  #53 (line in Coconut source)
                finally: pass  #53 (line in Coconut source)
        return None  #46 (line in Coconut source)
_coconut_recursive_func_0 = _rows  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #46 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _merge_row(upper: SpanOps, lower: SpanOps) -> SpanOps:  #80 (line in Coconut source)
    """A line in front of another, which is seen through its holes."""  #81 (line in Coconut source)
    if not any(((isinstance)(op, Skip) for op in upper)):  #82 (line in Coconut source)
        return upper  #82 (line in Coconut source)
    return _coconut_tail_call_of(_merged)((), upper, lower)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_row)  #80 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _merged(done: SpanOps, upper: SpanOps, lower: SpanOps) -> SpanOps:  #85 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) == 0:  #87 (line in Coconut source)
            return done  #87 (line in Coconut source)
        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) >= 1 and _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_item_0 = upper[0]  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Skip)  #88 (line in Coconut source)
            width = _coconut.fields_of(Skip)(_coconut_case_item_0)[0]  #88 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(upper)[1:]  #88 (line in Coconut source)
            _coconut_where_seen_0, _coconut_where_hidden_0 = splitOpsAt(width, lower)  #89 (line in Coconut source)
            return _merged(done + _coconut_where_seen_0, _coconut_case_rest_0, _coconut_where_hidden_0)  #88 (line in Coconut source)

        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) >= 1:  #90 (line in Coconut source)
            op = _coconut_sentinel  #90 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(upper)[1:]  #90 (line in Coconut source)
            return _merged((*done, op), _coconut_case_rest_1, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1])  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('2 done, upper, lower', {"done": 'SpanOps', "upper": 'SpanOps', "lower": 'SpanOps', "return": 'SpanOps'})  #86 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #85 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #85 (line in Coconut source)
        while True:  #85 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not _coconut_match_check_0:  #87 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #87 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    done = _coconut_match_set_name_done  #87 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #87 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _merged:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                    return done  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("done" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("lower" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lower")  #88 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #88 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_lower = _coconut_match_temp_8  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Skip):  #88 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.tuple(_coconut_match_temp_7)[1:]  #88 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #88 (line in Coconut source)
                                _coconut_match_set_name_width = _coconut_match_temp_10[0]  #88 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_11  #88 (line in Coconut source)
                                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                    _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    done = _coconut_match_set_name_done  #88 (line in Coconut source)
                    width = _coconut_match_set_name_width  #88 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #88 (line in Coconut source)
                    lower = _coconut_match_set_name_lower  #88 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #88 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _merged:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

                    _coconut_where_seen_0, _coconut_where_hidden_0 = splitOpsAt(width, lower)  #89 (line in Coconut source)
                    try:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = _merged is _coconut_recursive_func_1  #88 (line in Coconut source)
                    except _coconut.NameError:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = False  #88 (line in Coconut source)
                    if _coconut_tre_check_0:  #88 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done + _coconut_where_seen_0, rest, _coconut_where_hidden_0)  #88 (line in Coconut source)
                        continue  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        return _coconut_tail_call_of(_merged)(done + _coconut_where_seen_0, rest, _coconut_where_hidden_0)  #88 (line in Coconut source)



            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("done" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("lower" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #90 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lower")  #90 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) >= 1):  #90 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_12[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_lower = _coconut_match_temp_13  #90 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.tuple(_coconut_match_temp_12)[1:]  #90 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    done = _coconut_match_set_name_done  #90 (line in Coconut source)
                    op = _coconut_match_set_name_op  #90 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #90 (line in Coconut source)
                    lower = _coconut_match_set_name_lower  #90 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #90 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _merged:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

                    try:  #90 (line in Coconut source)
                        _coconut_tre_check_0 = _merged is _coconut_recursive_func_1  #90 (line in Coconut source)
                    except _coconut.NameError:  #90 (line in Coconut source)
                        _coconut_tre_check_0 = False  #90 (line in Coconut source)
                    if _coconut_tre_check_0:  #90 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0((*done, op), rest, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1])  #90 (line in Coconut source)
                        continue  #90 (line in Coconut source)
                    else:  #90 (line in Coconut source)
                        return _coconut_tail_call_of(_merged)((*done, op), rest, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1])  #90 (line in Coconut source)




            if _coconut_match_check_0 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _merged:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
            return None  #85 (line in Coconut source)

    _coconut_recursive_func_1 = _merged  #85 (line in Coconut source)



if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def _without_holes(background: Background, row: SpanOps) -> SpanOps:  #93 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, FilledBackground, 'FilledBackground', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ClearBackground, _coconut.typing.cast(ClearBackground, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        _coconut_case_item_1 = row  #95 (line in Coconut source)
        if _coconut.is_instance(background, _coconut_case_instance_0) and _coconut.bool():  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #95 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #95 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Skip)  #95 (line in Coconut source)
            width = _coconut.fields_of(Skip)(_coconut_case_item_2)[0]  #95 (line in Coconut source)
            before = _coconut.tuple(_coconut_case_item_1)[0:-1]  #95 (line in Coconut source)
            return (*map(_coconut_partial(_filled, " ", currentAttr, 1), before), RowEnd(width))  #95 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ClearBackground, _coconut.typing.cast(ClearBackground, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(background, _coconut_case_instance_1):  #96 (line in Coconut source)
            _coconut_case_row_0 = _coconut_sentinel  #96 (line in Coconut source)
            return tuple(map(_coconut_partial(_filled, " ", currentAttr, 1), _coconut_case_row_0))  #96 (line in Coconut source)
        if _coconut.isinstance(background, FilledBackground):  #97 (line in Coconut source)
            _coconut_case_row_1 = _coconut_sentinel  #97 (line in Coconut source)
            c = _coconut.fields_of(FilledBackground)(background)[0]  #97 (line in Coconut source)
            attr = _coconut.fields_of(FilledBackground)(background)[1]  #97 (line in Coconut source)
            across = safeWcwidth(c)  #98 (line in Coconut source)
            return tuple(map(_coconut_partial(_filled, c, attr, across), _coconut_case_row_1)) if across else error(f"invalid background character {c!r}")  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('1 background, row', {"background": 'Background', "row": 'SpanOps', "return": 'SpanOps'})  #94 (line in Coconut source)
    def _without_holes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #95 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_15, ClearBackground)) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) >= 1):  #95 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16[-1]  #95 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut.isinstance(_coconut_match_temp_18, Skip)):  #95 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.tuple(_coconut_match_temp_16)[:-1]  #95 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_19[0]  #95 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_20  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                width = _coconut_match_set_name_width  #95 (line in Coconut source)
                before = _coconut_match_set_name_before  #95 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #95 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _without_holes:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                return (*map(_coconut_partial(_filled, " ", currentAttr, 1), before), RowEnd(width))  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("row" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row")  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ClearBackground):  #96 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_22  #96 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                row = _coconut_match_set_name_row  #96 (line in Coconut source)

                return tuple(map(_coconut_partial(_filled, " ", currentAttr, 1), row))  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("row" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row")  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FilledBackground):  #97 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, FilledBackground, 'FilledBackground', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_25  #97 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_26[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_26[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                c = _coconut_match_set_name_c  #97 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #97 (line in Coconut source)
                row = _coconut_match_set_name_row  #97 (line in Coconut source)

                across = safeWcwidth(c)  #98 (line in Coconut source)
                if across:  #99 (line in Coconut source)
                    return tuple(map(_coconut_partial(_filled, c, attr, across), row))  #99 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"invalid background character {c!r}")  #99 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_holes:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def _filled(c: str, attr: T.Any, across: int, op: SpanOp) -> SpanOp:  #102 (line in Coconut source)
    _coconut_case_match_to_1 = op  #103 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_match_set_name_width = _coconut_sentinel  #104 (line in Coconut source)
        width = _coconut_sentinel  #104 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Skip):  #104 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #104 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_27[0]  #104 (line in Coconut source)
            _coconut_case_match_check_1 = True  #104 (line in Coconut source)
    if _coconut_case_match_check_1:  #104 (line in Coconut source)
        width = _coconut_match_set_name_width  #104 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
        text = c * (width // across) + "…" * (width % across)  #106 (line in Coconut source)
        return _coconut_tail_call_of(TextSpan)(attr, width, len(text), text)  #107 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            try: assert not _coconut.isinstance(op, _coconut.unhandled_data_type(Skip, 1)[0] or Skip)  #108 (line in Coconut source)
            finally: pass  #108 (line in Coconut source)
        return op  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #102 (line in Coconut source)


__all__ = [  #112 (line in Coconut source)
    "displayOpsForPic",]  #113 (line in Coconut source)
