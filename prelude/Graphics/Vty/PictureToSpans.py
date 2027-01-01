#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x919b47ea

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Graphics.Vty.Picture import Background  #23 (line in Coconut source)
from prelude.Graphics.Vty.Picture import ClearBackground  #23 (line in Coconut source)
from prelude.Graphics.Vty.Picture import FilledBackground  #23 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Picture  #23 (line in Coconut source)
from prelude.Graphics.Vty.Span import DisplayOps  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import RowEnd  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOp  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOps  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import spanOpsAffectedColumns  #29 (line in Coconut source)
from prelude.Graphics.Vty.Span import splitOpsAt  #29 (line in Coconut source)


def displayOpsForPic(pic: Picture, region: DisplayRegion) -> DisplayOps:  #41 (line in Coconut source)
    """displayOpsForPic :: Picture -> DisplayRegion -> DisplayOps"""  #42 (line in Coconut source)
    if 0 in region:  #43 (line in Coconut source)
        return ()  #44 (line in Coconut source)
    layers = [_layer(image, *region) for image in pic.picLayers or (emptyImage,)]  #45 (line in Coconut source)
    return tuple(  #46 (line in Coconut source)
        (_without_holes(pic.picBackground, reduce(_merge_row, rows))  #47 (line in Coconut source)
        for rows in zip(*layers)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsForPic)  #41 (line in Coconut source)


def _layer(image: Image, width: int, height: int) -> DisplayOps:  #52 (line in Coconut source)
    """All of the lines of the screen, with holes where an image isn't."""  #53 (line in Coconut source)
    rows = [_completed(row, width) for row in _rows(image, 0, 0, width, height)]  #54 (line in Coconut source)
    return (*rows, *[(Skip(width),),] * (height - len(rows)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #52 (line in Coconut source)


def _completed(row: SpanOps, width: int) -> SpanOps:  #58 (line in Coconut source)
    _coconut_where_missing_0 = width - spanOpsAffectedColumns(row)  #60 (line in Coconut source)


    return row if _coconut_where_missing_0 <= 0 else (*row, Skip(_coconut_where_missing_0))  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #58 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _rows(image: Image, left: int, top: int, width: int, height: int) -> T.List[SpanOps]:  #63 (line in Coconut source)
    """
    The lines of the part of an image that starts at a column and a row of
    it, and that's no larger than a width and a height.
    """  #67 (line in Coconut source)
    while True:  #63 (line in Coconut source)
        if (  #68 (line in Coconut source)
            width <= 0  #69 (line in Coconut source)
            or height <= 0  #70 (line in Coconut source)
            or left >= imageWidth(image)  #71 (line in Coconut source)
            or top >= imageHeight(image)):  #72 (line in Coconut source)
            return []  #74 (line in Coconut source)
        _coconut_case_match_to_0 = image  #75 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #76 (line in Coconut source)
            _coconut_match_set_name_attr = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_out = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_chars = _coconut.unmatched  #76 (line in Coconut source)
            attr = _coconut.unmatched  #76 (line in Coconut source)
            text = _coconut.unmatched  #76 (line in Coconut source)
            out = _coconut.unmatched  #76 (line in Coconut source)
            chars = _coconut.unmatched  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HorizText if TYPE_CHECKING or _coconut_type(HorizText) is _coconut_type else _coconut_checkable(HorizText)):  #76 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, HorizText, 'HorizText', 4)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_temp_0[0]  #76 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[1]  #76 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_0[2]  #76 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_match_temp_0[3]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            attr = _coconut_match_set_name_attr  #76 (line in Coconut source)
            text = _coconut_match_set_name_text  #76 (line in Coconut source)
            out = _coconut_match_set_name_out  #76 (line in Coconut source)
            chars = _coconut_match_set_name_chars  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            if left <= 0 and out <= width:  #77 (line in Coconut source)
                return [(TextSpan(attr, out, chars, text),),]  #78 (line in Coconut source)
            clipped = clipText(text, left, width)  #79 (line in Coconut source)
            return [(TextSpan(attr, wcswidth(clipped), len(clipped), clipped),),]  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #81 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #81 (line in Coconut source)
                first = _coconut.unmatched  #81 (line in Coconut source)
                second = _coconut.unmatched  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HorizJoin if TYPE_CHECKING or _coconut_type(HorizJoin) is _coconut_type else _coconut_checkable(HorizJoin)):  #81 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, HorizJoin, 'HorizJoin', 4)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_1[1]  #81 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0:  #81 (line in Coconut source)
                first = _coconut_match_set_name_first  #81 (line in Coconut source)
                second = _coconut_match_set_name_second  #81 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
                across = imageWidth(first)  #82 (line in Coconut source)
                befores = _rows(first, left, top, width, height)  #83 (line in Coconut source)
                afters = _rows(  #84 (line in Coconut source)
                    second, max(0, left - across), top, width - max(0, across - left), height)  #85 (line in Coconut source)
                return [before + after for before, after in zip(befores, afters)] if befores and afters else (  #87 (line in Coconut source)
                    befores or afters)  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #90 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #90 (line in Coconut source)
                first = _coconut.unmatched  #90 (line in Coconut source)
                second = _coconut.unmatched  #90 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, VertJoin if TYPE_CHECKING or _coconut_type(VertJoin) is _coconut_type else _coconut_checkable(VertJoin)):  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, VertJoin, 'VertJoin', 4)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #90 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_2[0]  #90 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_2[1]  #90 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_case_match_check_0:  #90 (line in Coconut source)
                first = _coconut_match_set_name_first  #90 (line in Coconut source)
                second = _coconut_match_set_name_second  #90 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
                down = imageHeight(first)  #91 (line in Coconut source)
                return (  #92 (line in Coconut source)
                    _rows(first, left, top, width, height)  #93 (line in Coconut source)
                    + _rows(  #94 (line in Coconut source)
                        second, left, max(0, top - down), width, height - max(0, down - top)))  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_h = _coconut.unmatched  #98 (line in Coconut source)
                w = _coconut.unmatched  #98 (line in Coconut source)
                h = _coconut.unmatched  #98 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BGFill if TYPE_CHECKING or _coconut_type(BGFill) is _coconut_type else _coconut_checkable(BGFill)):  #98 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, BGFill, 'BGFill', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_3[1]  #98 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_case_match_check_0:  #98 (line in Coconut source)
                w = _coconut_match_set_name_w  #98 (line in Coconut source)
                h = _coconut_match_set_name_h  #98 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
                return [(Skip(min(w - left, width)),),] * min(h - top, height)  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_over = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_h = _coconut.unmatched  #100 (line in Coconut source)
                inside = _coconut.unmatched  #100 (line in Coconut source)
                skip = _coconut.unmatched  #100 (line in Coconut source)
                over = _coconut.unmatched  #100 (line in Coconut source)
                w = _coconut.unmatched  #100 (line in Coconut source)
                h = _coconut.unmatched  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Crop if TYPE_CHECKING or _coconut_type(Crop) is _coconut_type else _coconut_checkable(Crop)):  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Crop, 'Crop', 5)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #100 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_4[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_match_temp_4[1]  #100 (line in Coconut source)
                    _coconut_match_set_name_over = _coconut_match_temp_4[2]  #100 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_4[3]  #100 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_4[4]  #100 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_case_match_check_0:  #100 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #100 (line in Coconut source)
                skip = _coconut_match_set_name_skip  #100 (line in Coconut source)
                over = _coconut_match_set_name_over  #100 (line in Coconut source)
                w = _coconut_match_set_name_w  #100 (line in Coconut source)
                h = _coconut_match_set_name_h  #100 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
                try:  #101 (line in Coconut source)
                    _coconut_tre_check_0 = _rows is _coconut_recursive_func_0  #101 (line in Coconut source)
                except _coconut.NameError:  #101 (line in Coconut source)
                    _coconut_tre_check_0 = False  #101 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #101 (line in Coconut source)
                    (image, left, top, width, height,) = (  #101 (line in Coconut source)
                        inside,  #102 (line in Coconut source)
                        left + skip,  #103 (line in Coconut source)
                        top + over,  #104 (line in Coconut source)
                        min(w - left, width),  #105 (line in Coconut source)
                        min(h - top, height),)  #106 (line in Coconut source)
                    continue  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    return _coconut_tail_call_of(_rows)(  #101 (line in Coconut source)
                        inside,  #102 (line in Coconut source)
                        left + skip,  #103 (line in Coconut source)
                        top + over,  #104 (line in Coconut source)
                        min(w - left, width),  #105 (line in Coconut source)
                        min(h - top, height))  #106 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, EmptyImage if TYPE_CHECKING or _coconut_type(EmptyImage) is _coconut_type else _coconut_checkable(EmptyImage)):  #108 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, EmptyImage, 'EmptyImage', 0)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #108 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
                return []  #109 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(HorizText, 4)[0] or HorizText) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(HorizJoin, 4)[0] or HorizJoin) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(VertJoin, 4)[0] or VertJoin) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(BGFill, 2)[0] or BGFill) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Crop, 5)[0] or Crop) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(EmptyImage, 0)[0] or EmptyImage):  #75 (line in Coconut source)
                    _coconut.match_already_handled()  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #75 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #75 (line in Coconut source)
                assert not _coconut.isinstance(image, (_coconut.unhandled_data_type(HorizText, 4)[0] or HorizText, _coconut.unhandled_data_type(HorizJoin, 4)[0] or HorizJoin, _coconut.unhandled_data_type(VertJoin, 4)[0] or VertJoin, _coconut.unhandled_data_type(BGFill, 2)[0] or BGFill, _coconut.unhandled_data_type(Crop, 5)[0] or Crop, _coconut.unhandled_data_type(EmptyImage, 0)[0] or EmptyImage))  #75 (line in Coconut source)
        return None  #63 (line in Coconut source)
_coconut_recursive_func_0 = _rows  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #63 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _merge_row(upper: SpanOps, lower: SpanOps) -> SpanOps:  #112 (line in Coconut source)
    """A line in front of another, which is seen through its holes."""  #113 (line in Coconut source)
    if not any(((isinstance)(op, Skip) for op in upper)):  #114 (line in Coconut source)
        return upper  #114 (line in Coconut source)
    return _coconut_tail_call_of(_merged)((), upper, lower)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_row)  #112 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _merged(done: SpanOps, upper: SpanOps, lower: SpanOps) -> SpanOps:  #117 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((upper,)))  #119 (line in Coconut source)
        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) == 0:  #119 (line in Coconut source)
            return done  #119 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((upper,)))  #120 (line in Coconut source)
        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) >= 1 and _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_item_0 = upper[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Skip)  #120 (line in Coconut source)
            width = _coconut.data_fields_tuple(_coconut.fields_of(Skip)(_coconut_case_item_0))[0]  #120 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(upper)[1:]  #120 (line in Coconut source)
            _coconut_where_seen_0, _coconut_where_hidden_0 = splitOpsAt(width, lower)  #121 (line in Coconut source)
            return _merged(done + _coconut_where_seen_0, _coconut_case_rest_0, _coconut_where_hidden_0)  #120 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((upper,)))  #122 (line in Coconut source)
        if _coconut.isinstance(upper, _coconut.abc.Sequence) and not _coconut.isinstance(upper, (_coconut.str, _coconut.bytes)) and _coconut.len(upper) >= 1:  #122 (line in Coconut source)
            op = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(upper)[1:]  #122 (line in Coconut source)
            return _merged(  #122 (line in Coconut source)
                (*done, op), _coconut_case_rest_1, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1])  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('2 done, upper, lower', {"done": 'SpanOps', "upper": 'SpanOps', "lower": 'SpanOps', "return": 'SpanOps'})  #117 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)

        while True:  #117 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
            if not _coconut_match_check_0:  #119 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #119 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #119 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    done = _coconut_match_set_name_done  #119 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #119 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                    return done  #119 (line in Coconut source)

            if not _coconut_match_check_0:  #120 (line in Coconut source)
                if not TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #120 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #120 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("done" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("lower" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #120 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1]  #120 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lower")  #120 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #120 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                            _coconut_match_set_name_lower = _coconut_match_temp_8  #120 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, Skip if TYPE_CHECKING or _coconut_type(Skip) is _coconut_type else _coconut_checkable(Skip)):  #120 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.tuple(_coconut_match_temp_7)[1:]  #120 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #120 (line in Coconut source)
                                    _coconut_match_set_name_width = _coconut_match_temp_10[0]  #120 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_11  #120 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                        _coconut_match_check_0 = True  #120 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #120 (line in Coconut source)
                                    _coconut_match_check_0 = None  #120 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Skip, 'Skip', 1, ())  #120 (line in Coconut source)
                    if _coconut_match_check_0:  #120 (line in Coconut source)
                        done = _coconut_match_set_name_done  #120 (line in Coconut source)
                        width = _coconut_match_set_name_width  #120 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #120 (line in Coconut source)
                        lower = _coconut_match_set_name_lower  #120 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #120 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (Skip(width),) + rest, lower)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                        _coconut_where_seen_0, _coconut_where_hidden_0 = splitOpsAt(width, lower)  #121 (line in Coconut source)
                        try:  #120 (line in Coconut source)
                            _coconut_tre_check_0 = _merged is _coconut_recursive_func_1  #120 (line in Coconut source)
                        except _coconut.NameError:  #120 (line in Coconut source)
                            _coconut_tre_check_0 = False  #120 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #120 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (done + _coconut_where_seen_0, rest, _coconut_where_hidden_0,), {}  #120 (line in Coconut source)
                            continue  #120 (line in Coconut source)
                        else:  #120 (line in Coconut source)
                            return _coconut_tail_call_of(_merged)(done + _coconut_where_seen_0, rest, _coconut_where_hidden_0)  #120 (line in Coconut source)



            if not _coconut_match_check_0:  #122 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #122 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("done" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("lower" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #122 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1]  #122 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lower")  #122 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) >= 1):  #122 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_12[0]  #122 (line in Coconut source)
                            _coconut_match_set_name_lower = _coconut_match_temp_13  #122 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.tuple(_coconut_match_temp_12)[1:]  #122 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_14  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_0 = True  #122 (line in Coconut source)
                    if _coconut_match_check_0:  #122 (line in Coconut source)
                        done = _coconut_match_set_name_done  #122 (line in Coconut source)
                        op = _coconut_match_set_name_op  #122 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #122 (line in Coconut source)
                        lower = _coconut_match_set_name_lower  #122 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #122 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (op,) + rest, lower)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                        try:  #122 (line in Coconut source)
                            _coconut_tre_check_0 = _merged is _coconut_recursive_func_1  #122 (line in Coconut source)
                        except _coconut.NameError:  #122 (line in Coconut source)
                            _coconut_tre_check_0 = False  #122 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #122 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #122 (line in Coconut source)
                                (*done, op), rest, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1],), {}  #123 (line in Coconut source)
                            continue  #122 (line in Coconut source)
                        else:  #122 (line in Coconut source)
                            return _coconut_tail_call_of(_merged)(  #122 (line in Coconut source)
                                (*done, op), rest, splitOpsAt(spanOpsAffectedColumns((op,)), lower)[1])  #123 (line in Coconut source)




            if not _coconut_match_check_0:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #117 (line in Coconut source)
            return None  #117 (line in Coconut source)

    _coconut_recursive_func_1 = _merged  #117 (line in Coconut source)



if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _without_holes(background: Background, row: SpanOps) -> SpanOps:  #127 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, FilledBackground, 'FilledBackground', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ClearBackground, _coconut.typing.cast(ClearBackground, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((row,)))  #129 (line in Coconut source)
        _coconut_case_item_1 = row  #129 (line in Coconut source)
        if _coconut.is_instance(background, _coconut_case_instance_0) and _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #129 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Skip)  #129 (line in Coconut source)
            width = _coconut.data_fields_tuple(_coconut.fields_of(Skip)(_coconut_case_item_2))[0]  #129 (line in Coconut source)
            before = _coconut.tuple(_coconut_case_item_1)[0:-1]  #130 (line in Coconut source)
            return (*map(_coconut_partial(_filled, " ", currentAttr, 1), before), RowEnd(width))  #130 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ClearBackground, _coconut.typing.cast(ClearBackground, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(background, _coconut_case_instance_1):  #132 (line in Coconut source)
            _coconut_case_row_0 = _coconut_sentinel  #132 (line in Coconut source)
            return tuple(_coconut.map(_coconut_partial(_filled, " ", currentAttr, 1), _coconut_case_row_0))  #132 (line in Coconut source)
        if _coconut.isinstance(background, FilledBackground):  #133 (line in Coconut source)
            _coconut_case_row_1 = _coconut_sentinel  #133 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(FilledBackground)(background))[0]  #133 (line in Coconut source)
            attr = _coconut.data_fields_tuple(_coconut.fields_of(FilledBackground)(background))[1]  #133 (line in Coconut source)
            across = safeWcwidth(c)  #134 (line in Coconut source)
            return (  #135 (line in Coconut source)
                tuple(_coconut.map(_coconut_partial(_filled, c, attr, across), _coconut_case_row_1))  #136 (line in Coconut source)
                if across  #137 (line in Coconut source)
                else error(f"invalid background character {c!r}"))  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('1 background, row', {"background": 'Background', "row": 'SpanOps', "return": 'SpanOps'})  #127 (line in Coconut source)
    def _without_holes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_sentinel  #127 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #129 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, ClearBackground if TYPE_CHECKING or _coconut_type(ClearBackground) is _coconut_type else _coconut_checkable(ClearBackground))) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) >= 1):  #129 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_16, ClearBackground, 'ClearBackground', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[-1]  #129 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut.isinstance(_coconut_match_temp_18, Skip if TYPE_CHECKING or _coconut_type(Skip) is _coconut_type else _coconut_checkable(Skip))):  #129 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.tuple(_coconut_match_temp_17)[:-1]  #129 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_19[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_20  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_1 = True  #129 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #129 (line in Coconut source)
                            _coconut_match_check_1 = None  #129 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_18, Skip, 'Skip', 1, ())  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #129 (line in Coconut source)
                        _coconut_match_check_1 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, ClearBackground, 'ClearBackground', 0, ())  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                width = _coconut_match_set_name_width  #129 (line in Coconut source)
                before = _coconut_match_set_name_before  #129 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ClearBackground(), before + (Skip(width),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return (*map(_coconut_partial(_filled, " ", currentAttr, 1), before), RowEnd(width))  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("row" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row")  #132 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_15 is _coconut_match_temp_21 or _coconut.isinstance(_coconut_match_temp_21, ClearBackground if TYPE_CHECKING or _coconut_type(ClearBackground) is _coconut_type else _coconut_checkable(ClearBackground))):  #132 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, ClearBackground, 'ClearBackground', 0) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_22  #132 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #132 (line in Coconut source)
                        _coconut_match_check_1 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, ClearBackground, 'ClearBackground', 0, ())  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                row = _coconut_match_set_name_row  #132 (line in Coconut source)

                return tuple(_coconut.map(_coconut_partial(_filled, " ", currentAttr, 1), row))  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("row" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row")  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FilledBackground if TYPE_CHECKING or _coconut_type(FilledBackground) is _coconut_type else _coconut_checkable(FilledBackground)):  #133 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, FilledBackground, 'FilledBackground', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_25  #133 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_26[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_26[1]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, FilledBackground, 'FilledBackground', 2, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                c = _coconut_match_set_name_c  #133 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #133 (line in Coconut source)
                row = _coconut_match_set_name_row  #133 (line in Coconut source)

                across = safeWcwidth(c)  #134 (line in Coconut source)
                if across:  #137 (line in Coconut source)
                    return tuple(_coconut.map(_coconut_partial(_filled, c, attr, across), row))  #136 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"invalid background character {c!r}")  #138 (line in Coconut source)



        if not _coconut_match_check_1:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_holes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #127 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def _filled(c: str, attr: T.Any, across: int, op: SpanOp) -> SpanOp:  #142 (line in Coconut source)
    _coconut_case_match_to_1 = op  #143 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_match_set_name_width = _coconut.unmatched  #144 (line in Coconut source)
        width = _coconut.unmatched  #144 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Skip if TYPE_CHECKING or _coconut_type(Skip) is _coconut_type else _coconut_checkable(Skip)):  #144 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #144 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_27[0]  #144 (line in Coconut source)
            _coconut_case_match_check_1 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_1:  #144 (line in Coconut source)
        width = _coconut_match_set_name_width  #144 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
        # (half of a wide character can't be shown)
        text = c * (width // across) + "…" * (width % across)  #146 (line in Coconut source)
        return _coconut_tail_call_of(TextSpan)(attr, width, len(text), text)  #147 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            assert not _coconut.isinstance(op, _coconut.unhandled_data_type(Skip, 1)[0] or Skip)  #148 (line in Coconut source)
        return op  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #142 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "displayOpsForPic",]  #153 (line in Coconut source)
