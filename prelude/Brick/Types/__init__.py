#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a8ed57e

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Brick/Types/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Types: the types of widgets, of events, and of what handles them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

from prelude.Brick.AttrMap import AttrName  #7 (line in Coconut source)
from prelude.Brick.AttrMap import attrMapLookup  #7 (line in Coconut source)
from prelude.Control.Lens.Zoom import zoom  #8 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #9 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #10 (line in Coconut source)
from prelude.Brick.Types.Common import origin  #10 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #10 (line in Coconut source)
from prelude.Brick.Types.Common import zipEdges  #10 (line in Coconut source)
from prelude.Brick.Types.Common import eTopL  #10 (line in Coconut source)
from prelude.Brick.Types.Common import eBottomL  #10 (line in Coconut source)
from prelude.Brick.Types.Common import eLeftL  #10 (line in Coconut source)
from prelude.Brick.Types.Common import eRightL  #10 (line in Coconut source)
from prelude.Brick.Types.EventM import gets  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import put  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import modify  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import get  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import nestEventM  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import nestEventM_  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #20 (line in Coconut source)
from prelude.Brick.Types.Internal import Direction  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Size  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ViewportType  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import VisibilityRequest  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import BorderSegment  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ClampPolicy  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import emptyResult  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBarOrientation  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBarOrientation  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ClickableScrollbarElement  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollbarRenderer  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollbarRenderer  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import getContext  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import lookupReportedExtent  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import addTranslationOffset  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import clOffset  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import attrL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxAttrNameL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import availWidthL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import availHeightL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import windowWidthL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import windowHeightL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxBorderStyleL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxAttrMapL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxDynBordersL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxVScrollBarOrientationL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxVScrollBarRendererL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxHScrollBarOrientationL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import ctxHScrollBarRendererL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import imageL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import cursorsL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import visibilityRequestsL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import extentsL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import bordersL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vrPositionL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vrSizeL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vpLeft  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vpTop  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vpSize  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import vpContentSize  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import cursorLocationL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import cursorLocationNameL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import cursorLocationVisibleL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import dbStyleL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import dbAttrL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import dbSegmentsL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import bsAcceptL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import bsOfferL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import bsDrawL  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import locationColumn  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import locationRow  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Up  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Down  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Vertical  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Horizontal  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Both  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Truncate  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import Reposition  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import OnLeft  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import OnRight  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import OnBottom  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import OnTop  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleBefore  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleAfter  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import SBBar  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughBefore  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughAfter  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import AppEvent  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseUp  #29 (line in Coconut source)
from prelude.Brick.Types.Common import BorderStyle  #115 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def lookupAttrName(name: AttrName) -> RenderM[T.Any, Attr]:  #120 (line in Coconut source)
    """lookupAttrName :: AttrName -> RenderM n Attr"""  #121 (line in Coconut source)
    return _coconut_tail_call_of(getContext.__fmap__)(lambda context: attrMapLookup(name, context.ctxAttrMap))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAttrName)  #120 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "lookupAttrName",  #126 (line in Coconut source)
    "zoom",  #127 (line in Coconut source)
    "Location",  #128 (line in Coconut source)
    "origin",  #129 (line in Coconut source)
    "Edges",  #130 (line in Coconut source)
    "zipEdges",  #131 (line in Coconut source)
    "eTopL",  #132 (line in Coconut source)
    "eBottomL",  #133 (line in Coconut source)
    "eLeftL",  #134 (line in Coconut source)
    "eRightL",  #135 (line in Coconut source)
    "gets",  #136 (line in Coconut source)
    "put",  #137 (line in Coconut source)
    "modify",  #138 (line in Coconut source)
    "get",  #139 (line in Coconut source)
    "nestEventM",  #140 (line in Coconut source)
    "nestEventM_",  #141 (line in Coconut source)
    "EventM",  #142 (line in Coconut source)
    "Direction",  #143 (line in Coconut source)
    "Size",  #144 (line in Coconut source)
    "ViewportType",  #145 (line in Coconut source)
    "Viewport",  #146 (line in Coconut source)
    "VisibilityRequest",  #147 (line in Coconut source)
    "Extent",  #148 (line in Coconut source)
    "CursorLocation",  #149 (line in Coconut source)
    "BorderSegment",  #150 (line in Coconut source)
    "DynBorder",  #151 (line in Coconut source)
    "ClampPolicy",  #152 (line in Coconut source)
    "Result",  #153 (line in Coconut source)
    "emptyResult",  #154 (line in Coconut source)
    "RenderState",  #155 (line in Coconut source)
    "VScrollBarOrientation",  #156 (line in Coconut source)
    "HScrollBarOrientation",  #157 (line in Coconut source)
    "ClickableScrollbarElement",  #158 (line in Coconut source)
    "RenderM",  #159 (line in Coconut source)
    "Widget",  #160 (line in Coconut source)
    "VScrollbarRenderer",  #161 (line in Coconut source)
    "HScrollbarRenderer",  #162 (line in Coconut source)
    "Context",  #163 (line in Coconut source)
    "getContext",  #164 (line in Coconut source)
    "lookupReportedExtent",  #165 (line in Coconut source)
    "BrickEvent",  #166 (line in Coconut source)
    "addResultOffset",  #167 (line in Coconut source)
    "addTranslationOffset",  #168 (line in Coconut source)
    "clOffset",  #169 (line in Coconut source)
    "attrL",  #170 (line in Coconut source)
    "ctxAttrNameL",  #171 (line in Coconut source)
    "availWidthL",  #172 (line in Coconut source)
    "availHeightL",  #173 (line in Coconut source)
    "windowWidthL",  #174 (line in Coconut source)
    "windowHeightL",  #175 (line in Coconut source)
    "ctxBorderStyleL",  #176 (line in Coconut source)
    "ctxAttrMapL",  #177 (line in Coconut source)
    "ctxDynBordersL",  #178 (line in Coconut source)
    "ctxVScrollBarOrientationL",  #179 (line in Coconut source)
    "ctxVScrollBarRendererL",  #180 (line in Coconut source)
    "ctxHScrollBarOrientationL",  #181 (line in Coconut source)
    "ctxHScrollBarRendererL",  #182 (line in Coconut source)
    "imageL",  #183 (line in Coconut source)
    "cursorsL",  #184 (line in Coconut source)
    "visibilityRequestsL",  #185 (line in Coconut source)
    "extentsL",  #186 (line in Coconut source)
    "bordersL",  #187 (line in Coconut source)
    "vrPositionL",  #188 (line in Coconut source)
    "vrSizeL",  #189 (line in Coconut source)
    "vpLeft",  #190 (line in Coconut source)
    "vpTop",  #191 (line in Coconut source)
    "vpSize",  #192 (line in Coconut source)
    "vpContentSize",  #193 (line in Coconut source)
    "cursorLocationL",  #194 (line in Coconut source)
    "cursorLocationNameL",  #195 (line in Coconut source)
    "cursorLocationVisibleL",  #196 (line in Coconut source)
    "dbStyleL",  #197 (line in Coconut source)
    "dbAttrL",  #198 (line in Coconut source)
    "dbSegmentsL",  #199 (line in Coconut source)
    "bsAcceptL",  #200 (line in Coconut source)
    "bsOfferL",  #201 (line in Coconut source)
    "bsDrawL",  #202 (line in Coconut source)
    "locationColumn",  #203 (line in Coconut source)
    "locationRow",  #204 (line in Coconut source)
    "Up",  #205 (line in Coconut source)
    "Down",  #206 (line in Coconut source)
    "Fixed",  #207 (line in Coconut source)
    "Greedy",  #208 (line in Coconut source)
    "Vertical",  #209 (line in Coconut source)
    "Horizontal",  #210 (line in Coconut source)
    "Both",  #211 (line in Coconut source)
    "Truncate",  #212 (line in Coconut source)
    "Reposition",  #213 (line in Coconut source)
    "OnLeft",  #214 (line in Coconut source)
    "OnRight",  #215 (line in Coconut source)
    "OnBottom",  #216 (line in Coconut source)
    "OnTop",  #217 (line in Coconut source)
    "SBHandleBefore",  #218 (line in Coconut source)
    "SBHandleAfter",  #219 (line in Coconut source)
    "SBBar",  #220 (line in Coconut source)
    "SBTroughBefore",  #221 (line in Coconut source)
    "SBTroughAfter",  #222 (line in Coconut source)
    "VtyEvent",  #223 (line in Coconut source)
    "AppEvent",  #224 (line in Coconut source)
    "MouseDown",  #225 (line in Coconut source)
    "MouseUp",  #226 (line in Coconut source)
    "BorderStyle"]  #227 (line in Coconut source)
