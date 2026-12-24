#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f925282

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Brick/Widgets/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Core: text, and putting widgets together.

A widget is Fixed if it takes as much room as it needs, or Greedy if it takes
as much as there is, in each direction. In a row (<+>) or a column (<=>), the
Fixed ones get their room first, and the Greedy ones share the rest:

    str_("Name: ") <+> hLimit(20, renderEditor(draw, True, editor))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Brick.AttrMap import AttrMap  #14 (line in Coconut source)
from prelude.Brick.AttrMap import AttrName  #14 (line in Coconut source)
from prelude.Brick.AttrMap import attrMapLookup  #14 (line in Coconut source)
from prelude.Brick.AttrMap import attrName  #14 (line in Coconut source)
from prelude.Brick.AttrMap import forceAttrMap  #14 (line in Coconut source)
from prelude.Brick.AttrMap import forceAttrMapAllowStyle  #14 (line in Coconut source)
from prelude.Brick.AttrMap import getDefaultAttr  #14 (line in Coconut source)
from prelude.Brick.AttrMap import mapAttrName  #14 (line in Coconut source)
from prelude.Brick.AttrMap import setDefaultAttr  #14 (line in Coconut source)
from prelude.Brick.BorderMap import BorderMap  #25 (line in Coconut source)
from prelude.Brick.BorderMap import clear  #25 (line in Coconut source)
from prelude.Brick.BorderMap import expand  #25 (line in Coconut source)
from prelude.Brick.BorderMap import coordinates  #25 (line in Coconut source)
from prelude.Brick.BorderMap import insertH  #25 (line in Coconut source)
from prelude.Brick.BorderMap import insertV  #25 (line in Coconut source)
from prelude.Brick.BorderMap import isEmpty  #25 (line in Coconut source)
from prelude.Brick.BorderMap import lookupCol  #25 (line in Coconut source)
from prelude.Brick.BorderMap import lookupRow  #25 (line in Coconut source)
from prelude.Brick.BorderMap import unsafeUnion  #25 (line in Coconut source)
from prelude.Brick.Focus import getName  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Brick.Types.Common import BorderStyle  #38 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #38 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Both  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import ClickableScrollbarElement  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Horizontal  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollbarRenderer  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBarOrientation  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBy  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollPage  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToBeginning  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToEnd  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import OnLeft  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import OnTop  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Reposition  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SBBar  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleAfter  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleBefore  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughAfter  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughBefore  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import ScrollRequest  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SetLeft  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import SetTop  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Size  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Up  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Vertical  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import ViewportType  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VisibilityRequest  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollbarRenderer  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBarOrientation  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBy  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollPage  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToBeginning  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToEnd  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import addTranslationOffset  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import emptyResult  #39 (line in Coconut source)
from prelude.Brick.Types.Internal import getsRenderState  #39 (line in Coconut source)
from prelude.Brick.Util import clamp  #87 (line in Coconut source)
from prelude.Brick.Widgets.Internal import _crop_result  #88 (line in Coconut source)
from prelude.Brick.Widgets.Internal import cropToContext  #88 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderDynBorder  #88 (line in Coconut source)
from prelude.Data.IMap import IMap  #89 (line in Coconut source)
from prelude.Data.IMap import Run  #89 (line in Coconut source)
from prelude.Data.IMap import intersectionWith  #89 (line in Coconut source)
from prelude.Data.IMap import mapMaybe  #89 (line in Coconut source)
from prelude.Data.IMap import empty as _no_runs  #90 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #91 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcswidth  #92 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #92 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #93 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withURL  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import Image  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropBottom  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropLeft  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropRight  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropTop  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import emptyImage  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import horizCat  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import string  #94 (line in Coconut source)
from prelude.Graphics.Vty.Image import vertCat  #94 (line in Coconut source)
from prelude.Text.Wrap import WrapSettings  #107 (line in Coconut source)
from prelude.Text.Wrap import defaultWrapSettings  #107 (line in Coconut source)
from prelude.Text.Wrap import wrapTextToLines  #107 (line in Coconut source)

if TYPE_CHECKING:  #109 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])')  # type: _coconut.typing.TypeAlias  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])', _coconut.globals())  #109 (line in Coconut source)



# (these keep one widget inside another to a few calls, instead of a chain of
#  binds)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def _like(p: Widget[_coconut_typevar_N_0], draw: _coconut.typing.Callable[[Context[_coconut_typevar_N_0], RenderState[_coconut_typevar_N_0]], _Drawn]) -> Widget[_coconut_typevar_N_0]:  #116 (line in Coconut source)
    """Something of the same sizes as a widget."""  #117 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, RenderM(draw))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #116 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def _within(change: _coconut.typing.Callable[[Context[_coconut_typevar_N_1]], Context[_coconut_typevar_N_1]], p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #121 (line in Coconut source)
    """A widget, drawn in another context."""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: p.render.run(change(context), state))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #121 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def _after(change: _coconut.typing.Callable[[Result[_coconut_typevar_N_2]], Result[_coconut_typevar_N_2]], p: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #126 (line in Coconut source)
    """A widget, with something done to what it was drawn as."""  #127 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, p.render.__fmap__(change))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #126 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def drawnAs(result: Result[_coconut_typevar_N_3]) -> Widget[_coconut_typevar_N_3]:  #131 (line in Coconut source)
    """Widget Fixed Fixed (return result) -- what's been drawn already"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), RenderM.__pure__(result))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawnAs)  #131 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _picture(h: Size, v: Size, draw: _coconut.typing.Callable[[Context[T.Any]], Image]) -> Widget[T.Any]:  #136 (line in Coconut source)
    """A widget that's only an image."""  #137 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(  #138 (line in Coconut source)
        h,  #139 (line in Coconut source)
        v,  #140 (line in Coconut source)
        RenderM(lambda context, state: (emptyResult._replace(image=draw(context)), state)))  #141 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picture)  #136 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def textWidth(text: str) -> int:  #148 (line in Coconut source)
    """textWidth :: TextWidth a => a -> Int -- how many columns it takes"""  #149 (line in Coconut source)
    return _coconut_tail_call_of(safeWcswidth)(text)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWidth)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _take_columns(width: int, text: str) -> str:  #153 (line in Coconut source)
    """As much of a line as fits."""  #154 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #156 (line in Coconut source)
    else:  #155 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #155 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
            _coconut_match_check_0 = False  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #155 (line in Coconut source)
                used = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #155 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #155 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_0[1]  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                used = _coconut_match_set_name_used  #155 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #155 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'zip(text, scan((+), map(safeWcwidth, text))) |> takewhile$((def ((_, used)) => used <= width)) |> map$(.[0]) |> "".join\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
            if _coconut_match_check_0 is False:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('zip(text, scan((+), map(safeWcwidth, text))) |> takewhile$((def ((_, used)) => used <= width)) |> map$(.[0]) |> "".join', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
            return used <= width  #156 (line in Coconut source)

    if text.isascii() and text.isprintable():  #155 (line in Coconut source)
        return text[:width]  #155 (line in Coconut source)
    return _coconut_tail_call_of(("".join))((map)(_coconut.operator.itemgetter((0)), (takewhile)((((lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(text, scan((_coconut.operator.add), map(safeWcwidth, text))))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_columns)  #153 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #160 (line in Coconut source)
    return text.split("\n")[  #160 (line in Coconut source)
        :None if text and not text.endswith("\n") else -1]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _block(attr: Attr, lines: T.List[str]) -> Image:  #165 (line in Coconut source)
    """Lines, padded to the width of the longest."""  #166 (line in Coconut source)
    widths = [textWidth(line) for line in lines]  #167 (line in Coconut source)
    longest = max(widths, default=0)  #168 (line in Coconut source)
    return _coconut_tail_call_of(vertCat)([  #169 (line in Coconut source)
            string(attr, line + " " * (longest - width))  #171 (line in Coconut source)
            for line, width in zip(lines, widths)])  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def raw(image: Image) -> Widget[T.Any]:  #177 (line in Coconut source)
    """raw :: Image -> Widget n -- an image from vty"""  #178 (line in Coconut source)
    return _coconut_tail_call_of(drawnAs)(emptyResult._replace(image=image))  #179 (line in Coconut source)


#: emptyWidget :: Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #177 (line in Coconut source)


emptyWidget: Widget[T.Any] = raw(emptyImage)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def txt(text: str) -> Widget[T.Any]:  #186 (line in Coconut source)
    """
    txt :: Text -> Widget n
    -- lines of text, as wide as the longest; tabs should be replaced first
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: _block(  #191 (line in Coconut source)
        context.attr, [  #192 (line in Coconut source)
            _take_columns(context.availWidth, line) or " "  #194 (line in Coconut source)
            for line in _lines(text)[:max(0, context.availHeight)]]))  #195 (line in Coconut source)


#: str :: String -> Widget n -- the same as txt here (without the underscore, it would hide Python's str)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txt)  #186 (line in Coconut source)


str_ = txt  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def char(c: str) -> Widget[T.Any]:  #204 (line in Coconut source)
    """char :: Char -> Widget n"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: string(context.attr, c))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def txtWrap(text: str) -> Widget[T.Any]:  #209 (line in Coconut source)
    """txtWrap :: Text -> Widget n -- with its lines broken to fit"""  #210 (line in Coconut source)
    return _coconut_tail_call_of(txtWrapWith)(defaultWrapSettings, text)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrap)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def txtWrapWith(settings: WrapSettings, text: str) -> Widget[T.Any]:  #214 (line in Coconut source)
    """txtWrapWith :: WrapSettings -> Text -> Widget n"""  #215 (line in Coconut source)

    @_coconut_tco  #217 (line in Coconut source)
    def draw(context: Context[T.Any]) -> Image:  #217 (line in Coconut source)
        block = _block(  #218 (line in Coconut source)
            context.attr, [  #219 (line in Coconut source)
                line or " "  #221 (line in Coconut source)
                for line in wrapTextToLines(settings, context.availWidth, text)])  #222 (line in Coconut source)
        padding = charFill(  #225 (line in Coconut source)
            context.attr, " ", context.availWidth - imageWidth(block), imageHeight(block))  #226 (line in Coconut source)
        return _coconut_tail_call_of(horizCat)([block, padding])  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "Image": lambda: Image})  #217 (line in Coconut source)


    return _coconut_tail_call_of(_picture)(Greedy(), Fixed(), draw)  #230 (line in Coconut source)


#: strWrap, strWrapWith :: String -> Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrapWith)  #214 (line in Coconut source)


strWrap = txtWrap  #234 (line in Coconut source)
strWrapWith = txtWrapWith  #235 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def fill(c: str) -> Widget[T.Any]:  #238 (line in Coconut source)
    """fill :: Char -> Widget n -- all the room that there is"""  #239 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(  #240 (line in Coconut source)
        Greedy(),  #241 (line in Coconut source)
        Greedy(),  #242 (line in Coconut source)
        lambda context: charFill(context.attr, c, context.availWidth, context.availHeight))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #238 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def hyperlink(url: str, p: Widget[_coconut_typevar_N_4]) -> Widget[_coconut_typevar_N_4]:  #247 (line in Coconut source)
    """hyperlink :: Text -> Widget n -> Widget n -- if the terminal can, with setMode(output, Hyperlink(), True)"""  #248 (line in Coconut source)
    return _coconut_tail_call_of(_within)(  #249 (line in Coconut source)
        lambda context: context._replace(  #250 (line in Coconut source)
            ctxAttrMap=setDefaultAttr((withURL)(context.attr, url), context.ctxAttrMap)),  #251 (line in Coconut source)
        p)  #253 (line in Coconut source)


# How things look:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #247 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def withBorderStyle(borders: BorderStyle, p: Widget[_coconut_typevar_N_5]) -> Widget[_coconut_typevar_N_5]:  #260 (line in Coconut source)
    """withBorderStyle :: BorderStyle -> Widget n -> Widget n -- for the borders in it"""  #261 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxBorderStyle=borders), p)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBorderStyle)  #260 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def joinBorders(p: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #265 (line in Coconut source)
    """joinBorders :: Widget n -> Widget n -- the borders in it that touch become one"""  #266 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=True), p)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBorders)  #265 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def separateBorders(p: Widget[_coconut_typevar_N_7]) -> Widget[_coconut_typevar_N_7]:  #270 (line in Coconut source)
    """separateBorders :: Widget n -> Widget n -- the borders in it don't join"""  #271 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=False), p)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separateBorders)  #270 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def freezeBorders(p: Widget[_coconut_typevar_N_8]) -> Widget[_coconut_typevar_N_8]:  #275 (line in Coconut source)
    """freezeBorders :: Widget n -> Widget n -- the borders in it don't join those outside"""  #276 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(borders=clear(result.borders)), p)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeBorders)  #275 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def withAttr(name: AttrName, p: Widget[_coconut_typevar_N_9]) -> Widget[_coconut_typevar_N_9]:  #280 (line in Coconut source)
    """withAttr :: AttrName -> Widget n -> Widget n -- text in it looks as the name says, if it has no name of its own"""  #281 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrName=name), p)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttr)  #280 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def updateAttrMap(func: _coconut.typing.Callable[[AttrMap], AttrMap], p: Widget[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #285 (line in Coconut source)
    """updateAttrMap :: (AttrMap -> AttrMap) -> Widget n -> Widget n"""  #286 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrMap=func(context.ctxAttrMap)), p)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAttrMap)  #285 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def modifyDefAttr(func: _coconut.typing.Callable[[Attr], Attr], p: Widget[_coconut_typevar_N_11]) -> Widget[_coconut_typevar_N_11]:  #290 (line in Coconut source)
    """modifyDefAttr :: (Attr -> Attr) -> Widget n -> Widget n"""  #291 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(func(getDefaultAttr(attrs)), attrs), p)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDefAttr)  #290 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def withDefAttr(name: AttrName, p: Widget[_coconut_typevar_N_12]) -> Widget[_coconut_typevar_N_12]:  #295 (line in Coconut source)
    """withDefAttr :: AttrName -> Widget n -> Widget n -- the default for everything in it"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(attrMapLookup(name, attrs), attrs), p)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefAttr)  #295 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def forceAttr(name: AttrName, p: Widget[_coconut_typevar_N_13]) -> Widget[_coconut_typevar_N_13]:  #300 (line in Coconut source)
    """forceAttr :: AttrName -> Widget n -> Widget n -- everything in it, whatever it says"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMap(attrMapLookup(name, attrs)), p)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttr)  #300 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def forceAttrAllowStyle(name: AttrName, p: Widget[_coconut_typevar_N_14]) -> Widget[_coconut_typevar_N_14]:  #305 (line in Coconut source)
    """forceAttrAllowStyle :: AttrName -> Widget n -> Widget n -- everything but its styles"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMapAllowStyle(attrMapLookup(name, attrs), attrs), p)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrAllowStyle)  #305 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def overrideAttr(target: AttrName, from_: AttrName, p: Widget[_coconut_typevar_N_15]) -> Widget[_coconut_typevar_N_15]:  #310 (line in Coconut source)
    """overrideAttr :: AttrName -> AttrName -> Widget n -> Widget n -- the first looks as the second does"""  #311 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(_coconut_partial(mapAttrName, from_, target), p)  #312 (line in Coconut source)


# Limits:


#: How large something can be if nothing limits it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(overrideAttr)  #310 (line in Coconut source)


_unrestricted = 100000  #319 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def hLimit(width: int, p: Widget[_coconut_typevar_N_16]) -> Widget[_coconut_typevar_N_16]:  #322 (line in Coconut source)
    """hLimit :: Int -> Widget n -> Widget n -- no wider than this, which makes it Fixed"""  #323 (line in Coconut source)
    if width <= 0:  #324 (line in Coconut source)
        return emptyWidget  #324 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #324 (line in Coconut source)
        lambda context: context._replace(availWidth=min(width, context.availWidth)),  #325 (line in Coconut source)
        cropToContext(p)  #326 (line in Coconut source)
        ).render)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimit)  #322 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def vLimit(height: int, p: Widget[_coconut_typevar_N_17]) -> Widget[_coconut_typevar_N_17]:  #330 (line in Coconut source)
    """vLimit :: Int -> Widget n -> Widget n -- no taller than this"""  #331 (line in Coconut source)
    if height <= 0:  #332 (line in Coconut source)
        return emptyWidget  #332 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #332 (line in Coconut source)
        lambda context: context._replace(availHeight=min(height, context.availHeight)),  #333 (line in Coconut source)
        cropToContext(p)  #334 (line in Coconut source)
        ).render)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimit)  #330 (line in Coconut source)


def _percent(percent: int, available: int) -> int:  #338 (line in Coconut source)
    return min(  #338 (line in Coconut source)
        available, round(available * clamp(0, 100, percent) / 100))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #338 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def hLimitPercent(percent: int, p: Widget[_coconut_typevar_N_18]) -> Widget[_coconut_typevar_N_18]:  #343 (line in Coconut source)
    """hLimitPercent :: Int -> Widget n -> Widget n"""  #344 (line in Coconut source)
    if percent <= 0:  #345 (line in Coconut source)
        return emptyWidget  #345 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #345 (line in Coconut source)
        lambda context: context._replace(availWidth=_percent(percent, context.availWidth)),  #346 (line in Coconut source)
        cropToContext(p)  #347 (line in Coconut source)
        ).render)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimitPercent)  #343 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def vLimitPercent(percent: int, p: Widget[_coconut_typevar_N_19]) -> Widget[_coconut_typevar_N_19]:  #351 (line in Coconut source)
    """vLimitPercent :: Int -> Widget n -> Widget n"""  #352 (line in Coconut source)
    if percent <= 0:  #353 (line in Coconut source)
        return emptyWidget  #353 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #353 (line in Coconut source)
        lambda context: context._replace(availHeight=_percent(percent, context.availHeight)),  #354 (line in Coconut source)
        cropToContext(p)  #355 (line in Coconut source)
        ).render)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimitPercent)  #351 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def setAvailableSize(size: (_coconut.typing.Tuple[int, int]), p: Widget[_coconut_typevar_N_20]) -> Widget[_coconut_typevar_N_20]:  #359 (line in Coconut source)
    """setAvailableSize :: (Int, Int) -> Widget n -> Widget n -- even if it's more than there is"""  #360 (line in Coconut source)
    if min(size) <= 0:  #361 (line in Coconut source)
        return emptyWidget  #361 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), _within(  #361 (line in Coconut source)
        lambda context: context._replace(availWidth=size[0], availHeight=size[1]),  #362 (line in Coconut source)
        cropToContext(p)  #363 (line in Coconut source)
        ).render)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAvailableSize)  #359 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def hRelease(p: Widget[_coconut_typevar_N_21]) -> Maybe[Widget[_coconut_typevar_N_21]]:  #367 (line in Coconut source)
    """hRelease :: Widget n -> Maybe (Widget n) -- as wide as it needs, if it isn't Greedy"""  #368 (line in Coconut source)
    if (isinstance)(p.hSize, Fixed):  #371 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(Greedy(), p.vSize, _within(  #369 (line in Coconut source)
            lambda context: context._replace(availWidth=_unrestricted), p  #370 (line in Coconut source)
            ).render))  #371 (line in Coconut source)
    return nothing  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRelease)  #367 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #374 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def vRelease(p: Widget[_coconut_typevar_N_22]) -> Maybe[Widget[_coconut_typevar_N_22]]:  #374 (line in Coconut source)
    """vRelease :: Widget n -> Maybe (Widget n)"""  #375 (line in Coconut source)
    if (isinstance)(p.vSize, Fixed):  #378 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(p.hSize, Greedy(), _within(  #376 (line in Coconut source)
            lambda context: context._replace(availHeight=_unrestricted), p  #377 (line in Coconut source)
            ).render))  #378 (line in Coconut source)
    return nothing  #378 (line in Coconut source)


# Rows and columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vRelease)  #374 (line in Coconut source)


class _Direction(_coconut.typing.NamedTuple("_Direction", [("limit", 'T.Any'), ("size", '_coconut.typing.Callable[[Widget[T.Any]], Size]'), ("available", '_coconut.typing.Callable[[Context[T.Any]], int]'), ("along", '_coconut.typing.Callable[[Image], int]'), ("across", '_coconut.typing.Callable[[Image], int]'), ("join", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("joinAcross", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("pad", '_coconut.typing.Callable[[Attr, int, Image], Image]'), ("place", '_coconut.typing.Callable[[int, int], Location]'), ("before", 'str'), ("after", 'str'), ("cutBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("lookAcross", '_coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]'), ("insertAcross", 'T.Any')])):  #384 (line in Coconut source)
    """
    What's different between a row and a column: along is the way that things
    are put together; the cuts keep, of an image, what's before a place, or
    what's after it.
    """  #407 (line in Coconut source)


    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross')  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        limit: T.Any  #384 (line in Coconut source)
        size: _coconut.typing.Callable[[Widget[T.Any]], Size]  #384 (line in Coconut source)
        available: _coconut.typing.Callable[[Context[T.Any]], int]  #384 (line in Coconut source)
        along: _coconut.typing.Callable[[Image], int]  #384 (line in Coconut source)
        across: _coconut.typing.Callable[[Image], int]  #384 (line in Coconut source)
        join: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #384 (line in Coconut source)
        joinAcross: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #384 (line in Coconut source)
        pad: _coconut.typing.Callable[[Attr, int, Image], Image]  #384 (line in Coconut source)
        place: _coconut.typing.Callable[[int, int], Location]  #384 (line in Coconut source)
        before: str  #384 (line in Coconut source)
        after: str  #384 (line in Coconut source)
        cutBefore: _coconut.typing.Callable[[int, Image], Image]  #384 (line in Coconut source)
        cutAfter: _coconut.typing.Callable[[int, Image], Image]  #384 (line in Coconut source)
        cutAcrossBefore: _coconut.typing.Callable[[int, Image], Image]  #384 (line in Coconut source)
        cutAcrossAfter: _coconut.typing.Callable[[int, Image], Image]  #384 (line in Coconut source)
        lookAcross: _coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]  #384 (line in Coconut source)
        insertAcross: T.Any  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, size, available, along, across, join, joinAcross, pad, place, before, after, cutBefore, cutAfter, cutAcrossBefore, cutAcrossAfter, lookAcross, insertAcross,) = _coconut.data_field_getters(17)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross'))  #384 (line in Coconut source)

_down = _Direction(  #410 (line in Coconut source)
    limit=vLimit,  #411 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.vSize) if TYPE_CHECKING else _coconut.operator.attrgetter("vSize")),  #412 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availHeight) if TYPE_CHECKING else _coconut.operator.attrgetter("availHeight")),  #413 (line in Coconut source)
    along=imageHeight,  #414 (line in Coconut source)
    across=imageWidth,  #415 (line in Coconut source)
    join=vertCat,  #416 (line in Coconut source)
    joinAcross=horizCat,  #417 (line in Coconut source)
    pad=lambda attr, by, image: horizCat(  #418 (line in Coconut source)
        [image, charFill(attr, " ", by, imageHeight(image))]),  #419 (line in Coconut source)
    place=lambda along, across: Location(across, along),  #421 (line in Coconut source)
    before="eTop",  #422 (line in Coconut source)
    after="eBottom",  #423 (line in Coconut source)
    cutBefore=cropBottom,  #424 (line in Coconut source)
    cutAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #425 (line in Coconut source)
    cutAcrossBefore=cropRight,  #426 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #427 (line in Coconut source)
    lookAcross=lookupRow,  #428 (line in Coconut source)
    insertAcross=insertH)  #429 (line in Coconut source)

_right = _Direction(  #432 (line in Coconut source)
    limit=hLimit,  #433 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.hSize) if TYPE_CHECKING else _coconut.operator.attrgetter("hSize")),  #434 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("availWidth")),  #435 (line in Coconut source)
    along=imageWidth,  #436 (line in Coconut source)
    across=imageHeight,  #437 (line in Coconut source)
    join=horizCat,  #438 (line in Coconut source)
    joinAcross=vertCat,  #439 (line in Coconut source)
    pad=lambda attr, by, image: vertCat(  #440 (line in Coconut source)
        [image, charFill(attr, " ", imageWidth(image), by)]),  #441 (line in Coconut source)
    place=lambda along, across: Location(along, across),  #443 (line in Coconut source)
    before="eLeft",  #444 (line in Coconut source)
    after="eRight",  #445 (line in Coconut source)
    cutBefore=cropRight,  #446 (line in Coconut source)
    cutAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #447 (line in Coconut source)
    cutAcrossBefore=cropBottom,  #448 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #449 (line in Coconut source)
    lookAcross=lookupCol,  #450 (line in Coconut source)
    insertAcross=insertV)  #451 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #455 (line in Coconut source)
def vBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_23]]) -> Widget[_coconut_typevar_N_23]:  #455 (line in Coconut source)
    """vBox :: [Widget n] -> Widget n -- a column, which is faster than many <=>"""  #456 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_down, list(widgets))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vBox)  #455 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def hBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_24]]) -> Widget[_coconut_typevar_N_24]:  #460 (line in Coconut source)
    """hBox :: [Widget n] -> Widget n -- a row, which is faster than many <+>"""  #461 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_right, list(widgets))  #462 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(hBox)  #460 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(left: Widget[T.Any], right: Widget[T.Any]) -> Widget[T.Any]:  #469 (line in Coconut source)
    """(<+>) :: Widget n -> Widget n -> Widget n -- side by side"""  #470 (line in Coconut source)
    return _coconut_tail_call_of(hBox)([left, right])  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #469 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _coconut_op_U3c_U3d_U3e(top: Widget[T.Any], bottom: Widget[T.Any]) -> Widget[T.Any]:  #474 (line in Coconut source)
    """(<=>) :: Widget n -> Widget n -> Widget n -- one above the other"""  #475 (line in Coconut source)
    return _coconut_tail_call_of(vBox)([top, bottom])  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U3e)  #474 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def _largest(sizes: _coconut.typing.Iterable[Size]) -> Size:  #479 (line in Coconut source)
    if any(((isinstance)(s, Greedy) for s in sizes)):  #480 (line in Coconut source)
        return _coconut_tail_call_of(Greedy)()  #480 (line in Coconut source)
    return _coconut_tail_call_of(Fixed)()  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_largest)  #479 (line in Coconut source)


if TYPE_CHECKING:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def _box(way: _Direction, widgets: T.List[Widget[T.Any]]) -> Widget[T.Any]:  #484 (line in Coconut source)

        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 0:  #486 (line in Coconut source)
            return emptyWidget  #486 (line in Coconut source)
        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 1:  #487 (line in Coconut source)
            p = widgets[0]  # pyright: ignore[reportGeneralTypeIssues]  #487 (line in Coconut source)
            return p  #487 (line in Coconut source)
        return Widget(  #488 (line in Coconut source)
            _largest((w.hSize for w in widgets)),  #489 (line in Coconut source)
            _largest((w.vSize for w in widgets)),  #490 (line in Coconut source)
            RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #491 (line in Coconut source)


else:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    @_coconut_match_params('0 way, widgets', {"way": '_Direction', "widgets": 'T.List[Widget[T.Any]]', "return": 'Widget[T.Any]'})  #485 (line in Coconut source)
    def _box(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #484 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #484 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #484 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #484 (line in Coconut source)
        if not _coconut_match_check_1:  #486 (line in Coconut source)
            if _coconut_match_args_len == 2:  #486 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #486 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_1 = True  #486 (line in Coconut source)
            if _coconut_match_check_1:  #486 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #486 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _box:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #486 (line in Coconut source)

                return emptyWidget  #486 (line in Coconut source)

        if not _coconut_match_check_1:  #487 (line in Coconut source)
            if _coconut_match_args_len == 2:  #487 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #487 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #487 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2[0]  #487 (line in Coconut source)
                    if not _coconut_match_kwargs:  #487 (line in Coconut source)
                        _coconut_match_check_1 = True  #487 (line in Coconut source)
            if _coconut_match_check_1:  #487 (line in Coconut source)
                p = _coconut_match_set_name_p  #487 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #487 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _box:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #487 (line in Coconut source)

                return p  #487 (line in Coconut source)

        if not _coconut_match_check_1:  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("widgets" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #488 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("widgets")  #488 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_3  #488 (line in Coconut source)
                _coconut_match_set_name_widgets = _coconut_match_temp_4  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_1 = True  #488 (line in Coconut source)
            if _coconut_match_check_1:  #488 (line in Coconut source)
                way = _coconut_match_set_name_way  #488 (line in Coconut source)
                widgets = _coconut_match_set_name_widgets  #488 (line in Coconut source)

                return _coconut_tail_call_of(Widget)(  #488 (line in Coconut source)
                    _largest((w.hSize for w in widgets)),  #489 (line in Coconut source)
                    _largest((w.vSize for w in widgets)),  #490 (line in Coconut source)
                    RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #491 (line in Coconut source)



        if _coconut_match_check_1 is False:  #484 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _box:', _coconut_match_args, _coconut_match_kwargs)  #484 (line in Coconut source)




def _draw_box(  #495 (line in Coconut source)
    way: _Direction,  #496 (line in Coconut source)
    widgets: T.List[Widget[T.Any]],  #497 (line in Coconut source)
    context: Context[T.Any],  #498 (line in Coconut source)
    state: RenderState[T.Any]  #499 (line in Coconut source)
    ) -> _Drawn:  #500 (line in Coconut source)
    def draw(before: T.Any, item: (_coconut.typing.Tuple[int, Widget[T.Any], _coconut.typing.Optional[int]])) -> T.Any:  #501 (line in Coconut source)
        """In the room that it's given, or in all that's left."""  #502 (line in Coconut source)
        left, so_far, done = before  #503 (line in Coconut source)
        n, p, room = item  #504 (line in Coconut source)
        result, after = way.limit(left if room is None else room, p).render.run(  #505 (line in Coconut source)
            context, so_far)  #506 (line in Coconut source)
        return (  #508 (line in Coconut source)
            (left - way.along(result.image) if room is None else left),  #509 (line in Coconut source)
            after,  #510 (line in Coconut source)
            done + [(n, result),])  #511 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Widget": lambda: Widget})  #501 (line in Coconut source)


    fixed = [  #514 (line in Coconut source)
        (n, p, None) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Fixed)]  #515 (line in Coconut source)
    greedy = [(n, p) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Greedy)]  #517 (line in Coconut source)
    left, state_, done = reduce(draw, fixed, (way.available(context), state, []))  #518 (line in Coconut source)
    each, more = divmod(left, len(greedy)) if greedy and left > 0 else (0, 0)  #519 (line in Coconut source)
    sharing = (  #520 (line in Coconut source)
        [(n, p, each + (1 if k < more else 0)) for k, (n, p) in enumerate(greedy)]  #521 (line in Coconut source)
        if left > 0  #522 (line in Coconut source)
        else [])  #523 (line in Coconut source)
    _, final, everything = reduce(draw, sharing, (left, state_, done))  #525 (line in Coconut source)
    results = [result for _, result in sorted(everything, key=_coconut.operator.itemgetter((0)))]  #526 (line in Coconut source)
    places = (  #527 (line in Coconut source)
        (scan)((_coconut.operator.add),  #530 (line in Coconut source)
        (map)(lambda result: way.along(result.image), results)  #529 (line in Coconut source)
        , 0))  #530 (line in Coconut source)
    moved = [  #532 (line in Coconut source)
        addResultOffset(way.place(at, 0), result) for at, result in zip(places, results)]  #533 (line in Coconut source)
    images, borders = _joined_borders(  #535 (line in Coconut source)
        way, [result.image for result in results], [result.borders for result in moved])  #536 (line in Coconut source)
    widest = max(map(way.across, images), default=0)  #538 (line in Coconut source)
    return _crop_result(context, Result(  #539 (line in Coconut source)
        way.join([  #540 (line in Coconut source)
                way.pad(context.attr, widest - way.across(image), image)  #542 (line in Coconut source)
                for image in images]),  #543 (line in Coconut source)
        tuple((cursor for result in moved for cursor in result.cursors)),  #546 (line in Coconut source)
        tuple((request for result in moved for request in result.visibilityRequests)),  #547 (line in Coconut source)
        tuple((extent for result in moved for extent in result.extents)),  #548 (line in Coconut source)
        borders,  #549 (line in Coconut source)
        extraLayers=tuple((layer for result in moved for layer in result.extraLayers)))), final  #550 (line in Coconut source)


# Joining borders: where two boxes touch, each border that would join one on
#  the other side is drawn again.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_box)  #495 (line in Coconut source)


def _joined_borders(  #558 (line in Coconut source)
    way: _Direction, images: T.List[Image], borders: T.List[BorderMap[DynBorder]]  #559 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.List[Image], BorderMap[DynBorder]]):  #560 (line in Coconut source)
    def add(before: T.Any, item: (_coconut.typing.Tuple[Image, BorderMap[DynBorder]])) -> T.Any:  #561 (line in Coconut source)
        done, last, so_far = before  #562 (line in Coconut source)
        image, own = item  #563 (line in Coconut source)
        at_end, at_start, joined = _touching(way, so_far, own)  #564 (line in Coconut source)
        return (  #565 (line in Coconut source)
            done + [_redrawn_after(way, at_end, last),],  #566 (line in Coconut source)
            _redrawn_before(way, at_start, image),  #567 (line in Coconut source)
            joined)  #568 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Image": lambda: Image, "BorderMap": lambda: BorderMap, "DynBorder": lambda: DynBorder})  #561 (line in Coconut source)


    if not images:  #571 (line in Coconut source)
        return [], BorderMap(Edges(0, -1, 0, -1), Edges.__pure__(_no_runs))  #572 (line in Coconut source)
    done, last, joined = reduce(  #573 (line in Coconut source)
        add, zip(images[1:], borders[1:]), ([], images[0], borders[0]))  #574 (line in Coconut source)
    return done + [last,], joined  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_borders)  #558 (line in Coconut source)


def _touching(  #579 (line in Coconut source)
    way: _Direction, first: BorderMap[DynBorder], second: BorderMap[DynBorder]  #580 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[IMap[Image], IMap[Image], BorderMap[DynBorder]]):  #581 (line in Coconut source)
    """What to draw again at the end of one and the start of the next, and the borders of both."""  #582 (line in Coconut source)
    end, start = (  #583 (line in Coconut source)
        getattr(coordinates(first), way.after), getattr(coordinates(second), way.before))  #584 (line in Coconut source)
    both = unsafeUnion(  #586 (line in Coconut source)
        expand(coordinates(second), first), expand(coordinates(first), second))  #587 (line in Coconut source)
    if end + 1 != start or isEmpty(first) or isEmpty(second):  #589 (line in Coconut source)
        return _no_runs, _no_runs, both  #590 (line in Coconut source)
    at_end, at_start = way.lookAcross(end, first), way.lookAcross(start, second)  #591 (line in Coconut source)
    new_end = _connected(way.before, way.after, at_end, at_start)  #592 (line in Coconut source)
    new_start = _connected(way.after, way.before, at_start, at_end)  #593 (line in Coconut source)
    changes = [(end, item) for item in new_end.runs] + [  #594 (line in Coconut source)
        (start, item) for item in new_start.runs]  #595 (line in Coconut source)
    return new_end.__fmap__(renderDynBorder), new_start.__fmap__(renderDynBorder), reduce(  #597 (line in Coconut source)
        lambda so_far, change: way.insertAcross(  #598 (line in Coconut source)
            way.place(change[0], change[1][0]), change[1][1], so_far),  #599 (line in Coconut source)
        changes,  #601 (line in Coconut source)
        both)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #579 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def _connected(  #606 (line in Coconut source)
    back: str,  #607 (line in Coconut source)
    towards: str,  #608 (line in Coconut source)
    own: IMap[DynBorder],  #609 (line in Coconut source)
    others: IMap[DynBorder]  #610 (line in Coconut source)
    ) -> IMap[DynBorder]:  #611 (line in Coconut source)
    return _coconut_tail_call_of((mapMaybe))(ident, intersectionWith(_coconut_partial(_connect, back, towards), own, others))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #606 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def _connect(  #614 (line in Coconut source)
    back: str,  #615 (line in Coconut source)
    towards: str,  #616 (line in Coconut source)
    own: DynBorder,  #617 (line in Coconut source)
    other: DynBorder  #618 (line in Coconut source)
    ) -> Maybe[DynBorder]:  #619 (line in Coconut source)
    """A border with a segment towards another, if they both would join and it isn't there already."""  #620 (line in Coconut source)
    segment = getattr(own.dbSegments, towards)  #621 (line in Coconut source)
    joins = (  #622 (line in Coconut source)
        segment.bsAccept  #623 (line in Coconut source)
        and not segment.bsDraw  #624 (line in Coconut source)
        and getattr(other.dbSegments, back).bsOffer  #625 (line in Coconut source)
        and own.dbStyle == other.dbStyle  #626 (line in Coconut source)
        and own.dbAttr == other.dbAttr)  #627 (line in Coconut source)
    if joins:  #631 (line in Coconut source)
        return _coconut_tail_call_of(Just)(own._replace(  #629 (line in Coconut source)
            dbSegments=own.dbSegments._replace(**{towards: segment._replace(bsDraw=True)})))  #630 (line in Coconut source)
    return nothing  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #614 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def _redrawn(way: _Direction, changes: IMap[Image], edge: Image) -> Image:  #634 (line in Coconut source)
    """An edge with some of its characters replaced."""  #635 (line in Coconut source)

    def add(before: T.Any, item: (_coconut.typing.Tuple[int, Run[Image]])) -> T.Any:  #637 (line in Coconut source)
        done, rest, at = before  #638 (line in Coconut source)
        k, run = item  #639 (line in Coconut source)
        kept = way.cutAcrossBefore(k - at, rest)  #640 (line in Coconut source)
        return (  #641 (line in Coconut source)
            [*done, kept, *([run.val,] * run.len)],  #642 (line in Coconut source)
            way.cutAcrossAfter(k - at + run.len, rest),  #643 (line in Coconut source)
            k + run.len)  #644 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run, "Image": lambda: Image})  #637 (line in Coconut source)


    done, rest, _ = reduce(add, changes.runs, ([], edge, 0))  #647 (line in Coconut source)
    return _coconut_tail_call_of(way.joinAcross)([*done, rest])  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn)  #634 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def _redrawn_before(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #651 (line in Coconut source)
    if not changes.runs or not way.along(image):  #652 (line in Coconut source)
        return image  #652 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #652 (line in Coconut source)
        _redrawn(way, changes, way.cutBefore(1, image)), way.cutAfter(1, image)])  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_before)  #651 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def _redrawn_after(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #657 (line in Coconut source)
    _coconut_where_size_0 = way.along(image)  #661 (line in Coconut source)


# Padding:


    if not changes.runs or not _coconut_where_size_0:  #658 (line in Coconut source)
        return image  #658 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #658 (line in Coconut source)
        way.cutBefore(_coconut_where_size_0 - 1, image), _redrawn(way, changes, way.cutAfter(_coconut_where_size_0 - 1, image))])  #659 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_after)  #657 (line in Coconut source)


class _coconut_union_Padding(_coconut.union_base):  #667 (line in Coconut source)
    """data Padding = Pad Int | Max"""  #668 (line in Coconut source)
    __slots__ = ()  #667 (line in Coconut source)
    if TYPE_CHECKING:  #667 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pad], _coconut.typing.Type[Max]], ...]]'  #667 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Padding]]'  #667 (line in Coconut source)
    else:  #667 (line in Coconut source)
        _coconut_union_variants = ('Pad', 'Max')  #667 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Padding'))(_coconut_union_Padding)  #667 (line in Coconut source)
class Pad(_coconut_union_Padding, _coconut.typing.NamedTuple("Pad", [("amount", 'int')]), _coconut.union_variant):  #669 (line in Coconut source)
    __slots__ = ()  #669 (line in Coconut source)
    _coconut_is_data = True  #669 (line in Coconut source)
    __match_args__ = ('amount',)  #669 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #669 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #669 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #669 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #669 (line in Coconut source)
    def __eq__(self, other):  #669 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #669 (line in Coconut source)
    def __hash__(self):  #669 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #669 (line in Coconut source)
    if not TYPE_CHECKING:  #669 (line in Coconut source)
        amount: int  #669 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #669 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #669 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #669 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #669 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #669 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #669 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #669 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #669 (line in Coconut source)
class Max(_coconut_union_Padding, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #670 (line in Coconut source)
    __slots__ = ()  #670 (line in Coconut source)
    _coconut_is_data = True  #670 (line in Coconut source)
    __match_args__ = ()  #670 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #670 (line in Coconut source)
    def __eq__(self, other):  #670 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #670 (line in Coconut source)
    def __hash__(self):  #670 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #670 (line in Coconut source)
    if not TYPE_CHECKING:  #670 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #670 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #670 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #670 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #670 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #670 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #670 (line in Coconut source)



if TYPE_CHECKING:  #667 (line in Coconut source)
    Padding = Pad | Max  #667 (line in Coconut source)
else:  #667 (line in Coconut source)
    _coconut_union_Padding.__union_variants__ = (Pad, Max)  #667 (line in Coconut source)
    _coconut_union_Padding.__union__ = _coconut_union_Padding  #667 (line in Coconut source)
    Padding = _coconut_union_Padding  #667 (line in Coconut source)

@_coconut_tco  #673 (line in Coconut source)
def _padded(  #673 (line in Coconut source)
    way: _Direction,  #674 (line in Coconut source)
    before: bool,  #675 (line in Coconut source)
    padding: Padding,  #676 (line in Coconut source)
    p: Widget[T.Any]  #677 (line in Coconut source)
    ) -> Widget[T.Any]:  #678 (line in Coconut source)
    """With space before or after it, as much as is asked for, or all that there is."""  #679 (line in Coconut source)

    @_coconut_tco  #681 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #681 (line in Coconut source)
        width = padding.amount if (isinstance)(padding, Pad) else 0  #682 (line in Coconut source)
        result, after = way.limit(way.available(context) - width, p).render.run(  #683 (line in Coconut source)
            context, state)  #684 (line in Coconut source)
        across = hLimit if way is _down else vLimit  #686 (line in Coconut source)
        space = across(way.across(result.image), fill(" "))  #687 (line in Coconut source)
        blank = way.limit(width, space) if (isinstance)(padding, Pad) else space  #688 (line in Coconut source)
        return _coconut_tail_call_of(_box(  #689 (line in Coconut source)
            way, [blank, drawnAs(result)] if before else [drawnAs(result), blank]  #690 (line in Coconut source)
            ).render.run)(context, after)  #691 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #681 (line in Coconut source)


    h, v = p.hSize, p.vSize  #693 (line in Coconut source)
    size = Greedy() if (isinstance)(padding, Max) else way.size(p)  #694 (line in Coconut source)
    if way is _down:  #697 (line in Coconut source)
        return _coconut_tail_call_of(Widget)(h, size, RenderM(draw))  #696 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(size, v, RenderM(draw))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #673 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #702 (line in Coconut source)

@_coconut_tco  #702 (line in Coconut source)
def padLeft(padding: Padding, p: Widget[_coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #702 (line in Coconut source)
    """padLeft :: Padding -> Widget n -> Widget n"""  #703 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, True, padding, p)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeft)  #702 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #707 (line in Coconut source)

@_coconut_tco  #707 (line in Coconut source)
def padRight(padding: Padding, p: Widget[_coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #707 (line in Coconut source)
    """padRight :: Padding -> Widget n -> Widget n"""  #708 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, False, padding, p)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padRight)  #707 (line in Coconut source)


_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #712 (line in Coconut source)

@_coconut_tco  #712 (line in Coconut source)
def padTop(padding: Padding, p: Widget[_coconut_typevar_N_27]) -> Widget[_coconut_typevar_N_27]:  #712 (line in Coconut source)
    """padTop :: Padding -> Widget n -> Widget n"""  #713 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, True, padding, p)  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTop)  #712 (line in Coconut source)


_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #717 (line in Coconut source)

@_coconut_tco  #717 (line in Coconut source)
def padBottom(padding: Padding, p: Widget[_coconut_typevar_N_28]) -> Widget[_coconut_typevar_N_28]:  #717 (line in Coconut source)
    """padBottom :: Padding -> Widget n -> Widget n"""  #718 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, False, padding, p)  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padBottom)  #717 (line in Coconut source)


_coconut_typevar_N_29 = _coconut.typing.TypeVar("_coconut_typevar_N_29", infer_variance=True)  #722 (line in Coconut source)

@_coconut_tco  #722 (line in Coconut source)
def padLeftRight(amount: int, p: Widget[_coconut_typevar_N_29]) -> Widget[_coconut_typevar_N_29]:  #722 (line in Coconut source)
    """padLeftRight :: Int -> Widget n -> Widget n"""  #723 (line in Coconut source)
    return _coconut_tail_call_of(padLeft)(Pad(amount), padRight(Pad(amount), p))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeftRight)  #722 (line in Coconut source)


_coconut_typevar_N_30 = _coconut.typing.TypeVar("_coconut_typevar_N_30", infer_variance=True)  #727 (line in Coconut source)

@_coconut_tco  #727 (line in Coconut source)
def padTopBottom(amount: int, p: Widget[_coconut_typevar_N_30]) -> Widget[_coconut_typevar_N_30]:  #727 (line in Coconut source)
    """padTopBottom :: Int -> Widget n -> Widget n"""  #728 (line in Coconut source)
    return _coconut_tail_call_of(padTop)(Pad(amount), padBottom(Pad(amount), p))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTopBottom)  #727 (line in Coconut source)


_coconut_typevar_N_31 = _coconut.typing.TypeVar("_coconut_typevar_N_31", infer_variance=True)  #732 (line in Coconut source)

@_coconut_tco  #732 (line in Coconut source)
def padAll(amount: int, p: Widget[_coconut_typevar_N_31]) -> Widget[_coconut_typevar_N_31]:  #732 (line in Coconut source)
    """padAll :: Int -> Widget n -> Widget n"""  #733 (line in Coconut source)
    return _coconut_tail_call_of(padLeftRight)(amount, padTopBottom(amount, p))  #734 (line in Coconut source)


# Layers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padAll)  #732 (line in Coconut source)


_coconut_typevar_N_32 = _coconut.typing.TypeVar("_coconut_typevar_N_32", infer_variance=True)  #740 (line in Coconut source)

@_coconut_tco  #740 (line in Coconut source)
def translateLayer(by: Location, p: Widget[_coconut_typevar_N_32]) -> Widget[_coconut_typevar_N_32]:  #740 (line in Coconut source)
    """translateLayer :: Location -> Widget n -> Widget n -- moves a layer"""  #741 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(addTranslationOffset, by), p)  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateLayer)  #740 (line in Coconut source)


_coconut_typevar_N_33 = _coconut.typing.TypeVar("_coconut_typevar_N_33", infer_variance=True)  #745 (line in Coconut source)

@_coconut_tco  #745 (line in Coconut source)
def clampLayerToScreen(p: Widget[_coconut_typevar_N_33]) -> Widget[_coconut_typevar_N_33]:  #745 (line in Coconut source)
    """clampLayerToScreen :: Widget n -> Widget n -- moves a layer that would be partly off the screen"""  #746 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #747 (line in Coconut source)
        lambda result: result._replace(  #748 (line in Coconut source)
            horizontalClampPolicy=Reposition(), verticalClampPolicy=Reposition()),  #749 (line in Coconut source)
        p)  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampLayerToScreen)  #745 (line in Coconut source)


_coconut_typevar_N_34 = _coconut.typing.TypeVar("_coconut_typevar_N_34", infer_variance=True)  #755 (line in Coconut source)

@_coconut_tco  #755 (line in Coconut source)
def layerRelativeTo(name: _coconut_typevar_N_34, offset: Location, p: Widget[_coconut_typevar_N_34]) -> Widget[_coconut_typevar_N_34]:  #755 (line in Coconut source)
    """
    layerRelativeTo :: Ord n => n -> Location -> Widget n -> Widget n
    -- a layer that's put beside something in a layer below it (that has an
    --  extent, as what's clickable does), if that's on the screen
    """  #760 (line in Coconut source)

    @_coconut_tco  #762 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_34], state: RenderState[_coconut_typevar_N_34]) -> _Drawn:  #762 (line in Coconut source)
        extent = state.reportedExtents.get(name, None)  #763 (line in Coconut source)
        placed = (  #764 (line in Coconut source)
            emptyWidget  #765 (line in Coconut source)
            if extent is None  #766 (line in Coconut source)
            else translateLayer(extent.extentUpperLeft + offset, p))  #767 (line in Coconut source)
        return _coconut_tail_call_of(placed.render.run)(context, state)  #769 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_34": lambda: _coconut_typevar_N_34, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #762 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerRelativeTo)  #755 (line in Coconut source)


_coconut_typevar_N_35 = _coconut.typing.TypeVar("_coconut_typevar_N_35", infer_variance=True)  #774 (line in Coconut source)

@_coconut_tco  #774 (line in Coconut source)
def above(upper: Widget[_coconut_typevar_N_35], lower: Widget[_coconut_typevar_N_35]) -> Widget[_coconut_typevar_N_35]:  #774 (line in Coconut source)
    """above :: Widget n -> Widget n -> Widget n -- a layer of its own, that goes where the second goes"""  #775 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_35], state: RenderState[_coconut_typevar_N_35]) -> _Drawn:  #777 (line in Coconut source)
        whole = context._replace(  #778 (line in Coconut source)
            availWidth=context.windowWidth,  #779 (line in Coconut source)
            availHeight=context.windowHeight,  #780 (line in Coconut source)
            ctxAttrName=attrName(""),  #781 (line in Coconut source)
            ctxAttrMap=context.ctxOrigAttrMap)  #782 (line in Coconut source)
        over, after = upper.render.run(whole, state)  #784 (line in Coconut source)
        under, final = lower.render.run(context, after)  #785 (line in Coconut source)
        return under._replace(extraLayers=(over, *under.extraLayers)), final  #786 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_35": lambda: _coconut_typevar_N_35, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #777 (line in Coconut source)


    return _coconut_tail_call_of(_like)(lower, draw)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #774 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def _crop_layers(  #791 (line in Coconut source)
    context: Context[T.Any],  #792 (line in Coconut source)
    state: T.Any,  #793 (line in Coconut source)
    result: Result[T.Any]  #794 (line in Coconut source)
    ) -> Result[T.Any]:  #795 (line in Coconut source)
    """With the layers above it only where they're inside."""  #796 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #797 (line in Coconut source)
        extraLayers=tuple(map(_coconut_partial(_crop_layer, context, state), result.extraLayers)))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layers)  #791 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def _crop_layer(  #802 (line in Coconut source)
    context: Context[T.Any],  #803 (line in Coconut source)
    state: T.Any,  #804 (line in Coconut source)
    result: Result[T.Any]  #805 (line in Coconut source)
    ) -> Result[T.Any]:  #806 (line in Coconut source)
    column, row = result.translationOffset.loc  #807 (line in Coconut source)
    left, top = max(0, -column), max(0, -row)  #808 (line in Coconut source)
    right = max(0, column + imageWidth(result.image) - context.availWidth)  #809 (line in Coconut source)
    bottom = max(0, row + imageHeight(result.image) - context.availHeight)  #810 (line in Coconut source)
    cut, _ = cropRightBy(right, cropBottomBy(bottom, cropLeftBy(left, cropTopBy(top, drawnAs(result))))).render.run(  #811 (line in Coconut source)
        context, state)  #812 (line in Coconut source)
    return _coconut_tail_call_of(_crop_layers)(context, state, addTranslationOffset(Location(left, top), cut))  #814 (line in Coconut source)


# Cropping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layer)  #802 (line in Coconut source)


_coconut_typevar_N_36 = _coconut.typing.TypeVar("_coconut_typevar_N_36", infer_variance=True)  #820 (line in Coconut source)

@_coconut_tco  #820 (line in Coconut source)
def cropLeftBy(columns: int, p: Widget[_coconut_typevar_N_36]) -> Widget[_coconut_typevar_N_36]:  #820 (line in Coconut source)
    """cropLeftBy :: Int -> Widget n -> Widget n"""  #821 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(columns, 0, p)  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftBy)  #820 (line in Coconut source)


_coconut_typevar_N_37 = _coconut.typing.TypeVar("_coconut_typevar_N_37", infer_variance=True)  #825 (line in Coconut source)

@_coconut_tco  #825 (line in Coconut source)
def cropTopBy(rows: int, p: Widget[_coconut_typevar_N_37]) -> Widget[_coconut_typevar_N_37]:  #825 (line in Coconut source)
    """cropTopBy :: Int -> Widget n -> Widget n"""  #826 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(0, rows, p)  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopBy)  #825 (line in Coconut source)


@_coconut_tco  #830 (line in Coconut source)
def _cut(columns: int, rows: int, p: Widget[T.Any]) -> Widget[T.Any]:  #830 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #831 (line in Coconut source)
        result, after = p.render.run(context, state)  #832 (line in Coconut source)
        width, height = (  #833 (line in Coconut source)
            imageWidth(result.image) - columns, imageHeight(result.image) - rows)  #834 (line in Coconut source)
        if width <= 0 or height <= 0:  #836 (line in Coconut source)
            return emptyResult, after  #837 (line in Coconut source)
        cut = cropLeft(width, cropTop(height, result.image))  #838 (line in Coconut source)
# (only what's cut is limited: the other way, it can be larger)
        inside = (  #840 (line in Coconut source)
            context._replace(availWidth=width)  #841 (line in Coconut source)
            if columns  #842 (line in Coconut source)
            else context._replace(availHeight=height))  #843 (line in Coconut source)
        return (  #845 (line in Coconut source)
            _crop_result(  #846 (line in Coconut source)
                inside,  #847 (line in Coconut source)
                addResultOffset(Location(-columns, -rows), result._replace(image=cut))),  #848 (line in Coconut source)
            after)  #850 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #831 (line in Coconut source)


    if columns == rows == 0:  #853 (line in Coconut source)
        return p  #853 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, draw)  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #830 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def _resized(p: Widget[T.Any], change: _coconut.typing.Callable[[Result[T.Any]], Widget[T.Any]]) -> Widget[T.Any]:  #856 (line in Coconut source)
    """Something made from what a widget is drawn as."""  #857 (line in Coconut source)

    @_coconut_tco  #859 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #859 (line in Coconut source)
        result, after = p.render.run(context, state)  #860 (line in Coconut source)
        return _coconut_tail_call_of(change(result).render.run)(context, after)  #861 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #859 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #856 (line in Coconut source)


_coconut_typevar_N_38 = _coconut.typing.TypeVar("_coconut_typevar_N_38", infer_variance=True)  #866 (line in Coconut source)

@_coconut_tco  #866 (line in Coconut source)
def cropRightBy(columns: int, p: Widget[_coconut_typevar_N_38]) -> Widget[_coconut_typevar_N_38]:  #866 (line in Coconut source)
    """cropRightBy :: Int -> Widget n -> Widget n"""  #867 (line in Coconut source)
    if columns == 0:  #870 (line in Coconut source)
        return p  #870 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #871 (line in Coconut source)
            p, lambda result: hLimit(imageWidth(result.image) - columns, drawnAs(result)))  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightBy)  #866 (line in Coconut source)


_coconut_typevar_N_39 = _coconut.typing.TypeVar("_coconut_typevar_N_39", infer_variance=True)  #877 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def cropBottomBy(rows: int, p: Widget[_coconut_typevar_N_39]) -> Widget[_coconut_typevar_N_39]:  #877 (line in Coconut source)
    """cropBottomBy :: Int -> Widget n -> Widget n"""  #878 (line in Coconut source)
    if rows == 0:  #881 (line in Coconut source)
        return p  #881 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #882 (line in Coconut source)
            p, lambda result: vLimit(imageHeight(result.image) - rows, drawnAs(result)))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomBy)  #877 (line in Coconut source)


_coconut_typevar_N_40 = _coconut.typing.TypeVar("_coconut_typevar_N_40", infer_variance=True)  #888 (line in Coconut source)

@_coconut_tco  #888 (line in Coconut source)
def cropLeftTo(columns: int, p: Widget[_coconut_typevar_N_40]) -> Widget[_coconut_typevar_N_40]:  #888 (line in Coconut source)
    """cropLeftTo :: Int -> Widget n -> Widget n -- to this many columns, at most"""  #889 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #890 (line in Coconut source)
        p,  #891 (line in Coconut source)
        lambda result: cropLeftBy(  #892 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftTo)  #888 (line in Coconut source)


_coconut_typevar_N_41 = _coconut.typing.TypeVar("_coconut_typevar_N_41", infer_variance=True)  #898 (line in Coconut source)

@_coconut_tco  #898 (line in Coconut source)
def cropRightTo(columns: int, p: Widget[_coconut_typevar_N_41]) -> Widget[_coconut_typevar_N_41]:  #898 (line in Coconut source)
    """cropRightTo :: Int -> Widget n -> Widget n"""  #899 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #900 (line in Coconut source)
        p,  #901 (line in Coconut source)
        lambda result: cropRightBy(  #902 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightTo)  #898 (line in Coconut source)


_coconut_typevar_N_42 = _coconut.typing.TypeVar("_coconut_typevar_N_42", infer_variance=True)  #908 (line in Coconut source)

@_coconut_tco  #908 (line in Coconut source)
def cropTopTo(rows: int, p: Widget[_coconut_typevar_N_42]) -> Widget[_coconut_typevar_N_42]:  #908 (line in Coconut source)
    """cropTopTo :: Int -> Widget n -> Widget n"""  #909 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #910 (line in Coconut source)
        p, lambda result: cropTopBy(max(0, imageHeight(result.image) - rows), drawnAs(result)))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopTo)  #908 (line in Coconut source)


_coconut_typevar_N_43 = _coconut.typing.TypeVar("_coconut_typevar_N_43", infer_variance=True)  #915 (line in Coconut source)

@_coconut_tco  #915 (line in Coconut source)
def cropBottomTo(rows: int, p: Widget[_coconut_typevar_N_43]) -> Widget[_coconut_typevar_N_43]:  #915 (line in Coconut source)
    """cropBottomTo :: Int -> Widget n -> Widget n"""  #916 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #917 (line in Coconut source)
        p,  #918 (line in Coconut source)
        lambda result: cropBottomBy(  #919 (line in Coconut source)
            max(0, imageHeight(result.image) - rows), drawnAs(result)))  #920 (line in Coconut source)


# Names, cursors, and the cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomTo)  #915 (line in Coconut source)


def _image_size(result: Result[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #928 (line in Coconut source)
    return (imageWidth(result.image), imageHeight(result.image))  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_image_size)  #928 (line in Coconut source)


_coconut_typevar_N_44 = _coconut.typing.TypeVar("_coconut_typevar_N_44", infer_variance=True)  #931 (line in Coconut source)

@_coconut_tco  #931 (line in Coconut source)
def reportExtent(name: _coconut_typevar_N_44, p: Widget[_coconut_typevar_N_44]) -> Widget[_coconut_typevar_N_44]:  #931 (line in Coconut source)
    """reportExtent :: Ord n => n -> Widget n -> Widget n -- remembers where it's drawn (see lookupExtent)"""  #932 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_44], state: RenderState[_coconut_typevar_N_44]) -> _Drawn:  #934 (line in Coconut source)
        result, after = p.render.run(context, state)  #935 (line in Coconut source)
        size = _image_size(result)  #936 (line in Coconut source)
        wanted = min(size) > 0 and name in after.requestedVisibleNames  #937 (line in Coconut source)
        return result._replace(  #938 (line in Coconut source)
            extents=(Extent(name, Location(0, 0), size), *result.extents),  #939 (line in Coconut source)
            visibilityRequests=(  #940 (line in Coconut source)
                (VisibilityRequest(Location(0, 0), size),) if wanted else ()  #941 (line in Coconut source)
            ) + result.visibilityRequests), after  #942 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_44": lambda: _coconut_typevar_N_44, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #934 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportExtent)  #931 (line in Coconut source)


_coconut_typevar_N_45 = _coconut.typing.TypeVar("_coconut_typevar_N_45", infer_variance=True)  #948 (line in Coconut source)

@_coconut_tco  #948 (line in Coconut source)
def clickable(name: _coconut_typevar_N_45, p: Widget[_coconut_typevar_N_45]) -> Widget[_coconut_typevar_N_45]:  #948 (line in Coconut source)
    """clickable :: Ord n => n -> Widget n -> Widget n -- clicking on it is a MouseDown event with its name"""  #949 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: reportExtent(name, p).render.run(  #950 (line in Coconut source)
        context, state._replace(clickableNames=state.clickableNames | {name})))  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickable)  #948 (line in Coconut source)


_coconut_typevar_N_46 = _coconut.typing.TypeVar("_coconut_typevar_N_46", infer_variance=True)  #955 (line in Coconut source)

@_coconut_tco  #955 (line in Coconut source)
def showCursor(name: _coconut_typevar_N_46, at: Location, p: Widget[_coconut_typevar_N_46]) -> Widget[_coconut_typevar_N_46]:  #955 (line in Coconut source)
    """showCursor :: n -> Location -> Widget n -> Widget n -- if appChooseCursor chooses this name"""  #956 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #957 (line in Coconut source)
        lambda result: result._replace(  #958 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), True), *result.cursors)),  #959 (line in Coconut source)
        p)  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #955 (line in Coconut source)


_coconut_typevar_N_47 = _coconut.typing.TypeVar("_coconut_typevar_N_47", infer_variance=True)  #965 (line in Coconut source)

@_coconut_tco  #965 (line in Coconut source)
def putCursor(name: _coconut_typevar_N_47, at: Location, p: Widget[_coconut_typevar_N_47]) -> Widget[_coconut_typevar_N_47]:  #965 (line in Coconut source)
    """putCursor :: n -> Location -> Widget n -> Widget n -- it's there, for screen readers, but isn't shown"""  #966 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #967 (line in Coconut source)
        lambda result: result._replace(  #968 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), False), *result.cursors)),  #969 (line in Coconut source)
        p)  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCursor)  #965 (line in Coconut source)


_coconut_typevar_N_48 = _coconut.typing.TypeVar("_coconut_typevar_N_48", infer_variance=True)  #975 (line in Coconut source)

@_coconut_tco  #975 (line in Coconut source)
def visible(p: Widget[_coconut_typevar_N_48]) -> Widget[_coconut_typevar_N_48]:  #975 (line in Coconut source)
    """visible :: Widget n -> Widget n -- the viewport that it's in scrolls to show it"""  #976 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: _with_request(Location(0, 0), _image_size(result), result), p)  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visible)  #975 (line in Coconut source)


_coconut_typevar_N_49 = _coconut.typing.TypeVar("_coconut_typevar_N_49", infer_variance=True)  #980 (line in Coconut source)

@_coconut_tco  #980 (line in Coconut source)
def visibleRegion(at: Location, size: DisplayRegion, p: Widget[_coconut_typevar_N_49]) -> Widget[_coconut_typevar_N_49]:  #980 (line in Coconut source)
    """visibleRegion :: Location -> DisplayRegion -> Widget n -> Widget n -- only part of it"""  #981 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(_with_request, at, size), p)  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibleRegion)  #980 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def _with_request(  #985 (line in Coconut source)
    at: Location,  #986 (line in Coconut source)
    size: DisplayRegion,  #987 (line in Coconut source)
    result: Result[T.Any]  #988 (line in Coconut source)
    ) -> Result[T.Any]:  #989 (line in Coconut source)
    if min(size) > 0:  #992 (line in Coconut source)
        return _coconut_tail_call_of(result._replace)(  #990 (line in Coconut source)
            visibilityRequests=(VisibilityRequest(at, size), *result.visibilityRequests))  #991 (line in Coconut source)
    return result  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_request)  #985 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def _clickables(names: frozenset[T.Any], result: Result[T.Any]) -> frozenset[T.Any]:  #995 (line in Coconut source)
    return _coconut_tail_call_of(frozenset((e.extentName for e in result.extents if e.extentName in names)).union)(  #996 (line in Coconut source)
        *map(_coconut_partial(_clickables, names), result.extraLayers))  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clickables)  #995 (line in Coconut source)


_coconut_typevar_N_50 = _coconut.typing.TypeVar("_coconut_typevar_N_50", infer_variance=True)  #1001 (line in Coconut source)

@_coconut_tco  #1001 (line in Coconut source)
def cached(name: _coconut_typevar_N_50, p: Widget[_coconut_typevar_N_50]) -> Widget[_coconut_typevar_N_50]:  #1001 (line in Coconut source)
    """
    cached :: Ord n => n -> Widget n -> Widget n
    -- only draws it the first time, and after invalidateCacheEntry(name)
    """  #1005 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_50], state: RenderState[_coconut_typevar_N_50]) -> _Drawn:  #1007 (line in Coconut source)
        if name in state.renderCache:  #1008 (line in Coconut source)
            clickables, before = state.renderCache[name]  #1009 (line in Coconut source)
            return (  #1010 (line in Coconut source)
                before, state._replace(clickableNames=state.clickableNames | clickables))  #1011 (line in Coconut source)
        result, after = p.render.run(context, state)  #1013 (line in Coconut source)
        entry = (  #1014 (line in Coconut source)
            _clickables(after.clickableNames, result),  #1015 (line in Coconut source)
            result._replace(visibilityRequests=()))  #1016 (line in Coconut source)
        return result, after._replace(renderCache=after.renderCache | {name: entry})  #1018 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_50": lambda: _coconut_typevar_N_50, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1007 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #1020 (line in Coconut source)


# Viewports:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached)  #1001 (line in Coconut source)


_coconut_typevar_N_51 = _coconut.typing.TypeVar("_coconut_typevar_N_51", infer_variance=True)  #1026 (line in Coconut source)

@_coconut_tco  #1026 (line in Coconut source)
def withVScrollBars(orientation: VScrollBarOrientation, p: Widget[_coconut_typevar_N_51]) -> Widget[_coconut_typevar_N_51]:  #1026 (line in Coconut source)
    """withVScrollBars :: VScrollBarOrientation -> Widget n -> Widget n -- on that side of the viewports in it"""  #1027 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarOrientation=Just(orientation)), p)  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBars)  #1026 (line in Coconut source)


_coconut_typevar_N_52 = _coconut.typing.TypeVar("_coconut_typevar_N_52", infer_variance=True)  #1031 (line in Coconut source)

@_coconut_tco  #1031 (line in Coconut source)
def withHScrollBars(orientation: HScrollBarOrientation, p: Widget[_coconut_typevar_N_52]) -> Widget[_coconut_typevar_N_52]:  #1031 (line in Coconut source)
    """withHScrollBars :: HScrollBarOrientation -> Widget n -> Widget n"""  #1032 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarOrientation=Just(orientation)), p)  #1033 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBars)  #1031 (line in Coconut source)


_coconut_typevar_N_53 = _coconut.typing.TypeVar("_coconut_typevar_N_53", infer_variance=True)  #1036 (line in Coconut source)

@_coconut_tco  #1036 (line in Coconut source)
def withVScrollBarHandles(p: Widget[_coconut_typevar_N_53]) -> Widget[_coconut_typevar_N_53]:  #1036 (line in Coconut source)
    """withVScrollBarHandles :: Widget n -> Widget n -- with arrows at the ends"""  #1037 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarShowHandles=True), p)  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarHandles)  #1036 (line in Coconut source)


_coconut_typevar_N_54 = _coconut.typing.TypeVar("_coconut_typevar_N_54", infer_variance=True)  #1041 (line in Coconut source)

@_coconut_tco  #1041 (line in Coconut source)
def withHScrollBarHandles(p: Widget[_coconut_typevar_N_54]) -> Widget[_coconut_typevar_N_54]:  #1041 (line in Coconut source)
    """withHScrollBarHandles :: Widget n -> Widget n"""  #1042 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarShowHandles=True), p)  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarHandles)  #1041 (line in Coconut source)


_coconut_typevar_N_55 = _coconut.typing.TypeVar("_coconut_typevar_N_55", infer_variance=True)  #1046 (line in Coconut source)

@_coconut_tco  #1046 (line in Coconut source)
def withVScrollBarRenderer(  #1046 (line in Coconut source)
    renderer: VScrollbarRenderer[_coconut_typevar_N_55],  #1047 (line in Coconut source)
    p: Widget[_coconut_typevar_N_55]  #1048 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_55]:  #1049 (line in Coconut source)
    """withVScrollBarRenderer :: VScrollbarRenderer n -> Widget n -> Widget n"""  #1050 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarRenderer=Just(renderer)), p)  #1051 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarRenderer)  #1046 (line in Coconut source)


_coconut_typevar_N_56 = _coconut.typing.TypeVar("_coconut_typevar_N_56", infer_variance=True)  #1054 (line in Coconut source)

@_coconut_tco  #1054 (line in Coconut source)
def withHScrollBarRenderer(  #1054 (line in Coconut source)
    renderer: HScrollbarRenderer[_coconut_typevar_N_56],  #1055 (line in Coconut source)
    p: Widget[_coconut_typevar_N_56]  #1056 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_56]:  #1057 (line in Coconut source)
    """withHScrollBarRenderer :: HScrollbarRenderer n -> Widget n -> Widget n"""  #1058 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarRenderer=Just(renderer)), p)  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarRenderer)  #1054 (line in Coconut source)


_coconut_typevar_N_57 = _coconut.typing.TypeVar("_coconut_typevar_N_57", infer_variance=True)  #1062 (line in Coconut source)

@_coconut_tco  #1062 (line in Coconut source)
def withClickableVScrollBars(  #1062 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_57], _coconut_typevar_N_57],  #1063 (line in Coconut source)
    p: Widget[_coconut_typevar_N_57]  #1064 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_57]:  #1065 (line in Coconut source)
    """
    withClickableVScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n
    -- the name of each part of a scroll bar, from the viewport's
    """  #1069 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarClickableConstr=Just(func)), p)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableVScrollBars)  #1062 (line in Coconut source)


_coconut_typevar_N_58 = _coconut.typing.TypeVar("_coconut_typevar_N_58", infer_variance=True)  #1073 (line in Coconut source)

@_coconut_tco  #1073 (line in Coconut source)
def withClickableHScrollBars(  #1073 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_58], _coconut_typevar_N_58],  #1074 (line in Coconut source)
    p: Widget[_coconut_typevar_N_58]  #1075 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_58]:  #1076 (line in Coconut source)
    """withClickableHScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n"""  #1077 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarClickableConstr=Just(func)), p)  #1078 (line in Coconut source)


#: verticalScrollbarRenderer :: VScrollbarRenderer n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableHScrollBars)  #1073 (line in Coconut source)


verticalScrollbarRenderer: VScrollbarRenderer[T.Any] = VScrollbarRenderer(  #1082 (line in Coconut source)
    fill("█"), fill(" "), char("^"), char("v"))  #1083 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1082 (line in Coconut source)

#: horizontalScrollbarRenderer :: HScrollbarRenderer n
horizontalScrollbarRenderer: HScrollbarRenderer[T.Any] = HScrollbarRenderer(  #1087 (line in Coconut source)
    fill("█"), fill(" "), char("<"), char(">"))  #1088 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1087 (line in Coconut source)

#: scrollbarAttr, scrollbarTroughAttr, scrollbarHandleAttr :: AttrName
scrollbarAttr = attrName("scrollbar")  #1092 (line in Coconut source)
scrollbarTroughAttr = scrollbarAttr + attrName("trough")  #1093 (line in Coconut source)
scrollbarHandleAttr = scrollbarAttr + attrName("handle")  #1094 (line in Coconut source)


if TYPE_CHECKING:  #1097 (line in Coconut source)
    def _row_after(request: ScrollRequest, top: int, size: int, content: int) -> int:  #1097 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1097 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1102 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1103 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1104 (line in Coconut source)
        if _coconut.isinstance(request, VScrollBy):  #1100 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(VScrollBy)(request)[0]  #1100 (line in Coconut source)
            return top + _coconut_case_n_0  #1100 (line in Coconut source)
        if _coconut.isinstance(request, VScrollPage):  #1101 (line in Coconut source)
            way = _coconut.fields_of(VScrollPage)(request)[0]  #1101 (line in Coconut source)
            return top + (-size if way == Up() else size)  #1101 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(VScrollToBeginning, _coconut.typing.cast(VScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1102 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_0):  #1102 (line in Coconut source)
            return 0  #1102 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VScrollToEnd, _coconut.typing.cast(VScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1103 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_1):  #1103 (line in Coconut source)
            return content - size  #1103 (line in Coconut source)
        if _coconut.isinstance(request, SetTop):  #1104 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(SetTop)(request)[0]  #1104 (line in Coconut source)
            return _coconut_case_n_1  #1104 (line in Coconut source)
        return top  #1105 (line in Coconut source)


else:  #1097 (line in Coconut source)
    @_coconut_match_params('1 request, top, size, content', {"request": 'ScrollRequest', "top": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1097 (line in Coconut source)
    def _row_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1097 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1097 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1097 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1097 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1097 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1097 (line in Coconut source)
        if not _coconut_match_check_2:  #1100 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1100 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #1100 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, VScrollBy):  #1100 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #1100 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #1100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1100 (line in Coconut source)
                            _coconut_match_check_2 = True  #1100 (line in Coconut source)
            if _coconut_match_check_2:  #1100 (line in Coconut source)
                n = _coconut_match_set_name_n  #1100 (line in Coconut source)
                top = _coconut_match_set_name_top  #1100 (line in Coconut source)

                return top + n  #1100 (line in Coconut source)

        if not _coconut_match_check_2:  #1101 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1101 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1101 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1101 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, VScrollPage):  #1101 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #1101 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_8[0]  #1101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                            _coconut_match_check_2 = True  #1101 (line in Coconut source)
            if _coconut_match_check_2:  #1101 (line in Coconut source)
                way = _coconut_match_set_name_way  #1101 (line in Coconut source)
                top = _coconut_match_set_name_top  #1101 (line in Coconut source)
                size = _coconut_match_set_name_size  #1101 (line in Coconut source)

                return top + (-size if way == Up() else size)  #1101 (line in Coconut source)

        if not _coconut_match_check_2:  #1102 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1102 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #1102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, VScrollToBeginning):  #1102 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1102 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #1102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1102 (line in Coconut source)
                            _coconut_match_check_2 = True  #1102 (line in Coconut source)
            if _coconut_match_check_2:  #1102 (line in Coconut source)

                return 0  #1102 (line in Coconut source)

        if not _coconut_match_check_2:  #1103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1103 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1103 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #1103 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1103 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, VScrollToEnd):  #1103 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1103 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #1103 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_13  #1103 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #1103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1103 (line in Coconut source)
                            _coconut_match_check_2 = True  #1103 (line in Coconut source)
            if _coconut_match_check_2:  #1103 (line in Coconut source)
                size = _coconut_match_set_name_size  #1103 (line in Coconut source)
                content = _coconut_match_set_name_content  #1103 (line in Coconut source)

                return content - size  #1103 (line in Coconut source)

        if not _coconut_match_check_2:  #1104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1104 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1104 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #1104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SetTop):  #1104 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1104 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #1104 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #1104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1104 (line in Coconut source)
                            _coconut_match_check_2 = True  #1104 (line in Coconut source)
            if _coconut_match_check_2:  #1104 (line in Coconut source)
                n = _coconut_match_set_name_n  #1104 (line in Coconut source)

                return n  #1104 (line in Coconut source)

        if not _coconut_match_check_2:  #1105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1105 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1105 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1105 (line in Coconut source)
                if not _coconut_match_kwargs:  #1105 (line in Coconut source)
                    _coconut_match_check_2 = True  #1105 (line in Coconut source)
            if _coconut_match_check_2:  #1105 (line in Coconut source)
                top = _coconut_match_set_name_top  #1105 (line in Coconut source)

                return top  #1105 (line in Coconut source)



        if _coconut_match_check_2 is False:  #1097 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_after:', _coconut_match_args, _coconut_match_kwargs)  #1097 (line in Coconut source)




if TYPE_CHECKING:  #1108 (line in Coconut source)
    def _column_after(request: ScrollRequest, left: int, size: int, content: int) -> int:  #1108 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1108 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1114 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1115 (line in Coconut source)
        if _coconut.isinstance(request, HScrollBy):  #1111 (line in Coconut source)
            _coconut_case_n_2 = _coconut.fields_of(HScrollBy)(request)[0]  #1111 (line in Coconut source)
            return left + _coconut_case_n_2  #1111 (line in Coconut source)
        if _coconut.isinstance(request, HScrollPage):  #1112 (line in Coconut source)
            way = _coconut.fields_of(HScrollPage)(request)[0]  #1112 (line in Coconut source)
            return left + (-size if way == Up() else size)  #1112 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(HScrollToBeginning, _coconut.typing.cast(HScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1113 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_2):  #1113 (line in Coconut source)
            return 0  #1113 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(HScrollToEnd, _coconut.typing.cast(HScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1114 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_3):  #1114 (line in Coconut source)
            return content - size  #1114 (line in Coconut source)
        if _coconut.isinstance(request, SetLeft):  #1115 (line in Coconut source)
            _coconut_case_n_3 = _coconut.fields_of(SetLeft)(request)[0]  #1115 (line in Coconut source)
            return _coconut_case_n_3  #1115 (line in Coconut source)
        return left  #1116 (line in Coconut source)


else:  #1108 (line in Coconut source)
    @_coconut_match_params('1 request, left, size, content', {"request": 'ScrollRequest', "left": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1108 (line in Coconut source)
    def _column_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1108 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1108 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1108 (line in Coconut source)
        if not _coconut_match_check_3:  #1111 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1111 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #1111 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, HScrollBy):  #1111 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #1111 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_18[0]  #1111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                            _coconut_match_check_3 = True  #1111 (line in Coconut source)
            if _coconut_match_check_3:  #1111 (line in Coconut source)
                n = _coconut_match_set_name_n  #1111 (line in Coconut source)
                left = _coconut_match_set_name_left  #1111 (line in Coconut source)

                return left + n  #1111 (line in Coconut source)

        if not _coconut_match_check_3:  #1112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1112 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #1112 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1112 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, HScrollPage):  #1112 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #1112 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_20[0]  #1112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1112 (line in Coconut source)
                            _coconut_match_check_3 = True  #1112 (line in Coconut source)
            if _coconut_match_check_3:  #1112 (line in Coconut source)
                way = _coconut_match_set_name_way  #1112 (line in Coconut source)
                left = _coconut_match_set_name_left  #1112 (line in Coconut source)
                size = _coconut_match_set_name_size  #1112 (line in Coconut source)

                return left + (-size if way == Up() else size)  #1112 (line in Coconut source)

        if not _coconut_match_check_3:  #1113 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1113 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #1113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, HScrollToBeginning):  #1113 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #1113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1113 (line in Coconut source)
                            _coconut_match_check_3 = True  #1113 (line in Coconut source)
            if _coconut_match_check_3:  #1113 (line in Coconut source)

                return 0  #1113 (line in Coconut source)

        if not _coconut_match_check_3:  #1114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1114 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1114 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #1114 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1114 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, HScrollToEnd):  #1114 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1114 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_24  #1114 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_25  #1114 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #1114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1114 (line in Coconut source)
                            _coconut_match_check_3 = True  #1114 (line in Coconut source)
            if _coconut_match_check_3:  #1114 (line in Coconut source)
                size = _coconut_match_set_name_size  #1114 (line in Coconut source)
                content = _coconut_match_set_name_content  #1114 (line in Coconut source)

                return content - size  #1114 (line in Coconut source)

        if not _coconut_match_check_3:  #1115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1115 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1115 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #1115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SetLeft):  #1115 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1115 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #1115 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #1115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1115 (line in Coconut source)
                            _coconut_match_check_3 = True  #1115 (line in Coconut source)
            if _coconut_match_check_3:  #1115 (line in Coconut source)
                n = _coconut_match_set_name_n  #1115 (line in Coconut source)

                return n  #1115 (line in Coconut source)

        if not _coconut_match_check_3:  #1116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1116 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1116 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1116 (line in Coconut source)
                if not _coconut_match_kwargs:  #1116 (line in Coconut source)
                    _coconut_match_check_3 = True  #1116 (line in Coconut source)
            if _coconut_match_check_3:  #1116 (line in Coconut source)
                left = _coconut_match_set_name_left  #1116 (line in Coconut source)

                return left  #1116 (line in Coconut source)



        if _coconut_match_check_3 is False:  #1108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _column_after:', _coconut_match_args, _coconut_match_kwargs)  #1108 (line in Coconut source)




@_coconut_tco  #1119 (line in Coconut source)
def _scrolled(typ: ViewportType, content: (_coconut.typing.Tuple[int, int]), vp: Viewport, request: ScrollRequest) -> Viewport:  #1119 (line in Coconut source)
    width, height = vp.vpSize  #1120 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1121 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else clamp(  #1122 (line in Coconut source)
            0, content[0] - width, _column_after(request, vp.vpLeft, width, content[0])),  #1123 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else clamp(  #1125 (line in Coconut source)
            0, content[1] - height, _row_after(request, vp.vpTop, height, content[1])))  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrolled)  #1119 (line in Coconut source)


def _start_to_show(start: int, size: int, wanted: int, wanted_size: int) -> int:  #1131 (line in Coconut source)
    """Where to scroll to, for something to be seen: its start, if there isn't room for all of it."""  #1132 (line in Coconut source)
    return min(wanted, start + max(0, wanted + wanted_size - (start + size)))  #1133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_to_show)  #1131 (line in Coconut source)


@_coconut_tco  #1136 (line in Coconut source)
def _showing(typ: ViewportType, vp: Viewport, request: VisibilityRequest) -> Viewport:  #1136 (line in Coconut source)
    width, height = vp.vpSize  #1137 (line in Coconut source)
    column, row = request.vrPosition.loc  #1138 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1139 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else _start_to_show(  #1140 (line in Coconut source)
            vp.vpLeft, width, column, request.vrSize[0]),  #1141 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else _start_to_show(  #1143 (line in Coconut source)
            vp.vpTop, height, row, request.vrSize[1]))  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_showing)  #1136 (line in Coconut source)


if TYPE_CHECKING:  #1149 (line in Coconut source)
    @_coconut_tco  #1149 (line in Coconut source)
    def _release(typ: ViewportType, width: int, height: int, p: Widget[T.Any]) -> Maybe[Widget[T.Any]]:  #1149 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1149 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1149 (line in Coconut source)
            if _coconut.isinstance(typ, _coconut.unhandled_data_type(Vertical, 0)[0] or Vertical) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Horizontal, 0)[0] or Horizontal) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Both, 0)[0] or Both):  #1149 (line in Coconut source)
                pass  #1149 (line in Coconut source)
            else:  #1149 (line in Coconut source)
                _coconut.match_must_be_total(typ)  #1149 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1158 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Both, 'Both', 0)  # type: _coconut_matched_fields  #1159 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Vertical, _coconut.typing.cast(Vertical, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1157 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_4):  #1157 (line in Coconut source)
            return vRelease(hLimit(width, p))  #1157 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Horizontal, _coconut.typing.cast(Horizontal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1158 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_5):  #1158 (line in Coconut source)
            return hRelease(vLimit(height, p))  #1158 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Both, _coconut.typing.cast(Both, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1159 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_6):  #1159 (line in Coconut source)
            return vRelease(p).__bind__(hRelease)  #1159 (line in Coconut source)


        raise _coconut.NotImplementedError  #1149 (line in Coconut source)
else:  #1149 (line in Coconut source)
    @_coconut_tco  #1149 (line in Coconut source)
    @_coconut_match_params('1 typ, width, height, p', {"typ": 'ViewportType', "width": 'int', "height": 'int', "p": 'Widget[T.Any]', "return": 'Maybe[Widget[T.Any]]'})  #1150 (line in Coconut source)
    def _release(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1149 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1149 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1149 (line in Coconut source)
        if not _coconut_match_check_4:  #1157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1157 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #1157 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #1157 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Vertical):  #1157 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_30  #1157 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #1157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1157 (line in Coconut source)
                            _coconut_match_check_4 = True  #1157 (line in Coconut source)
            if _coconut_match_check_4:  #1157 (line in Coconut source)
                width = _coconut_match_set_name_width  #1157 (line in Coconut source)
                p = _coconut_match_set_name_p  #1157 (line in Coconut source)

                return _coconut_tail_call_of(vRelease)(hLimit(width, p))  #1157 (line in Coconut source)

        if not _coconut_match_check_4:  #1158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1158 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1158 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #1158 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #1158 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Horizontal):  #1158 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1158 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_33  #1158 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_34  #1158 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #1158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1158 (line in Coconut source)
                            _coconut_match_check_4 = True  #1158 (line in Coconut source)
            if _coconut_match_check_4:  #1158 (line in Coconut source)
                height = _coconut_match_set_name_height  #1158 (line in Coconut source)
                p = _coconut_match_set_name_p  #1158 (line in Coconut source)

                return _coconut_tail_call_of(hRelease)(vLimit(height, p))  #1158 (line in Coconut source)

        if not _coconut_match_check_4:  #1159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1159 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1159 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #1159 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Both):  #1159 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Both, 'Both', 0)  # type: _coconut_matched_fields  #1159 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37  #1159 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #1159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1159 (line in Coconut source)
                            _coconut_match_check_4 = True  #1159 (line in Coconut source)
            if _coconut_match_check_4:  #1159 (line in Coconut source)
                p = _coconut_match_set_name_p  #1159 (line in Coconut source)

                return _coconut_tail_call_of(vRelease(p).__bind__)(hRelease)  #1159 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release:', _coconut_match_args, _coconut_match_kwargs)  #1149 (line in Coconut source)




@_coconut_tco  #1162 (line in Coconut source)
def _with_viewport(  #1162 (line in Coconut source)
    name: T.Any,  #1163 (line in Coconut source)
    vp: Viewport,  #1164 (line in Coconut source)
    state: RenderState[T.Any]  #1165 (line in Coconut source)
    ) -> RenderState[T.Any]:  #1166 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(viewportMap=state.viewportMap | {name: vp})  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_viewport)  #1162 (line in Coconut source)


_coconut_typevar_N_59 = _coconut.typing.TypeVar("_coconut_typevar_N_59", infer_variance=True)  #1170 (line in Coconut source)

@_coconut_tco  #1170 (line in Coconut source)
def viewport(name: _coconut_typevar_N_59, typ: ViewportType, p: Widget[_coconut_typevar_N_59]) -> Widget[_coconut_typevar_N_59]:  #1170 (line in Coconut source)
    """
    viewport :: (Ord n, Show n) => n -> ViewportType -> Widget n -> Widget n
    -- shows part of a widget that may be larger than there's room for; it's
    --  scrolled by viewportScroll(name), or to show what's visible in it
    """  #1175 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(  #1176 (line in Coconut source)
        name,  #1177 (line in Coconut source)
        Widget(  #1178 (line in Coconut source)
            Greedy(),  #1179 (line in Coconut source)
            Greedy(),  #1180 (line in Coconut source)
            RenderM(lambda context, state: _draw_viewport(name, typ, p, context, state))))  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewport)  #1170 (line in Coconut source)


@_coconut_tco  #1186 (line in Coconut source)
def _draw_viewport(  #1186 (line in Coconut source)
    name: T.Any,  #1187 (line in Coconut source)
    typ: ViewportType,  #1188 (line in Coconut source)
    p: Widget[T.Any],  #1189 (line in Coconut source)
    context: Context[T.Any],  #1190 (line in Coconut source)
    state: RenderState[T.Any]  #1191 (line in Coconut source)
    ) -> _Drawn:  #1192 (line in Coconut source)
    if name in state.observedNames:  #1193 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #1194 (line in Coconut source)
            f"Error: while rendering the interface, the name {name!r} was seen more than once. "  #1195 (line in Coconut source)
            + "Each of the viewports in an interface has to have a name of its own.")  #1196 (line in Coconut source)
    v_renderer = fromMaybe(verticalScrollbarRenderer, context.ctxVScrollBarRenderer)  #1198 (line in Coconut source)
    h_renderer = fromMaybe(horizontalScrollbarRenderer, context.ctxHScrollBarRenderer)  #1199 (line in Coconut source)
    size = width, height = (  #1200 (line in Coconut source)
        context.availWidth - (  #1201 (line in Coconut source)
            v_renderer.scrollbarWidthAllocation  #1202 (line in Coconut source)
            if (isinstance)(context.ctxVScrollBarOrientation, Just)  #1203 (line in Coconut source)
            else 0),  #1204 (line in Coconut source)
        context.availHeight - (  #1206 (line in Coconut source)
            h_renderer.scrollbarHeightAllocation  #1207 (line in Coconut source)
            if (isinstance)(context.ctxHScrollBarOrientation, Just) else 0))  #1208 (line in Coconut source)
    first = state.viewportMap.get(name, Viewport(0, 0, size, (0, 0)))._replace(  #1212 (line in Coconut source)
        vpSize=size)  #1213 (line in Coconut source)
    _coconut_match_result_0: Widget[T.Any]  #1215 (line in Coconut source)
    _coconut_case_match_to_0 = _release(typ, width, height, p)  #1215 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #1216 (line in Coconut source)
    if TYPE_CHECKING:  #1216 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #1216 (line in Coconut source)
        _coconut_match_set_name_free = _coconut_sentinel  #1216 (line in Coconut source)
        free = _coconut_sentinel  #1216 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #1216 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #1216 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #1216 (line in Coconut source)
            _coconut_match_set_name_free = _coconut_match_temp_39[0]  #1216 (line in Coconut source)
            _coconut_case_match_check_0 = True  #1216 (line in Coconut source)
    if _coconut_case_match_check_0:  #1216 (line in Coconut source)
        free = _coconut_match_set_name_free  #1216 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #1216 (line in Coconut source)
        _coconut_match_result_0 = free  #1216 (line in Coconut source)
    else:  #1217 (line in Coconut source)
        if TYPE_CHECKING:  #1217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #1217 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1217 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #1217 (line in Coconut source)
                _coconut_case_match_check_0 = True  #1217 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #1217 (line in Coconut source)
            _coconut_match_result_0 = error(f"tried to embed a widget that takes all the room there is in the viewport {name!r}, "  #1217 (line in Coconut source)
                + "in a direction that it scrolls")  #1218 (line in Coconut source)
        else:  #1215 (line in Coconut source)
            if TYPE_CHECKING:  #1215 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1215 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1215 (line in Coconut source)
                    _coconut.match_already_handled()  #1215 (line in Coconut source)
                else:  #1215 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #1215 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #1215 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #1215 (line in Coconut source)
                raise _coconut_MatchError('released: Widget[T.Any] = match _release(typ, width, height, p):', _coconut_case_match_to_0)  #1215 (line in Coconut source)

    released: Widget[T.Any] = _coconut_match_result_0  #1215 (line in Coconut source)

    contents, drawn = released.render.run(  #1219 (line in Coconut source)
        context,  #1220 (line in Coconut source)
        _with_viewport(name, first, state)._replace(  #1221 (line in Coconut source)
            observedNames=state.observedNames | {name}))  #1222 (line in Coconut source)
    content_size = content_width, content_height = _image_size(contents)  #1225 (line in Coconut source)
# (the last request to be made is the first in the list)
    requests = [request for n, request in reversed(state.rsScrollRequests) if n == name]  #1227 (line in Coconut source)
    scrolled = reduce(_coconut_partial(_scrolled, typ, content_size), requests, first)  #1228 (line in Coconut source)
    shown = reduce(_coconut_partial(_showing, typ), contents.visibilityRequests, scrolled)  #1229 (line in Coconut source)
    vp = shown._replace(  #1230 (line in Coconut source)
        vpTop=0 if content_height < height and not (isinstance)(typ, Horizontal) else shown.vpTop,  #1231 (line in Coconut source)
        vpLeft=0 if content_width < width and not (isinstance)(typ, Vertical) else shown.vpLeft,  #1232 (line in Coconut source)
        vpContentSize=content_size)  #1233 (line in Coconut source)
    after = _with_viewport(name, vp, drawn)  #1235 (line in Coconut source)
    part, final = fromMaybe(emptyWidget, _release(  #1236 (line in Coconut source)
        typ, width, height, cropLeftBy(vp.vpLeft, cropTopBy(vp.vpTop, drawnAs(contents)))  #1237 (line in Coconut source)
        )).render.run(context, after)  #1238 (line in Coconut source)
    if not imageWidth(part.image) and not imageHeight(part.image):  #1239 (line in Coconut source)
        blank = charFill(context.attr, " ", context.availWidth, context.availHeight)  #1240 (line in Coconut source)
        return emptyResult._replace(image=blank), final  #1241 (line in Coconut source)
    inside: Widget[T.Any] = Widget(Fixed(), Fixed(), RenderM(lambda c, s: (  #1242 (line in Coconut source)
        _crop_result(c, _crop_layers(c, s, part._replace(visibilityRequests=()))), s)))  #1243 (line in Coconut source)
    body = vLimit(height, hLimit(width, padBottom(Max(), padRight(Max(), inside))))  #1245 (line in Coconut source)
    _coconut_case_match_to_1 = context.ctxHScrollBarOrientation  #1246 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1247 (line in Coconut source)
    if TYPE_CHECKING:  #1247 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1247 (line in Coconut source)
        _coconut_match_set_name_h_side = _coconut_sentinel  #1247 (line in Coconut source)
        h_side = _coconut_sentinel  #1247 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #1247 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #1247 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #1247 (line in Coconut source)
            _coconut_match_set_name_h_side = _coconut_match_temp_41[0]  #1247 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1247 (line in Coconut source)
    if _coconut_case_match_check_1:  #1247 (line in Coconut source)
        h_side = _coconut_match_set_name_h_side  #1247 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1247 (line in Coconut source)
        if TYPE_CHECKING:  #1247 (line in Coconut source)
            try: assert _coconut.isinstance(context.ctxHScrollBarOrientation, Just)  #1247 (line in Coconut source)
            finally: pass  #1247 (line in Coconut source)
        h_bar = _h_scrollbar(h_renderer, h_side, name, context, vp)  #1248 (line in Coconut source)
        with_h = vBox([h_bar, body] if h_side == OnTop() else [body, h_bar])  #1249 (line in Coconut source)
    else:  #1250 (line in Coconut source)
        if TYPE_CHECKING:  #1250 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1250 (line in Coconut source)
            try: assert not _coconut.isinstance(context.ctxHScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1250 (line in Coconut source)
            finally: pass  #1250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #1250 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1250 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #1250 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1250 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1250 (line in Coconut source)
            if TYPE_CHECKING:  #1250 (line in Coconut source)
                try: assert _coconut.isinstance(context.ctxHScrollBarOrientation, Nothing)  #1250 (line in Coconut source)
                finally: pass  #1250 (line in Coconut source)
            with_h = body  #1250 (line in Coconut source)
        else:  #1246 (line in Coconut source)
            if TYPE_CHECKING:  #1246 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1246 (line in Coconut source)
                    _coconut.match_already_handled()  #1246 (line in Coconut source)
                else:  #1246 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #1246 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #1246 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #1246 (line in Coconut source)
                raise _coconut_MatchError('with_h = match context.ctxHScrollBarOrientation:', _coconut_case_match_to_1)  #1246 (line in Coconut source)

    _coconut_case_match_to_2 = context.ctxVScrollBarOrientation  #1251 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1252 (line in Coconut source)
    if TYPE_CHECKING:  #1252 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1252 (line in Coconut source)
        _coconut_match_set_name_v_side = _coconut_sentinel  #1252 (line in Coconut source)
        v_side = _coconut_sentinel  #1252 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #1252 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #1252 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #1252 (line in Coconut source)
            _coconut_match_set_name_v_side = _coconut_match_temp_43[0]  #1252 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1252 (line in Coconut source)
    if _coconut_case_match_check_2:  #1252 (line in Coconut source)
        v_side = _coconut_match_set_name_v_side  #1252 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1252 (line in Coconut source)
        if TYPE_CHECKING:  #1252 (line in Coconut source)
            try: assert _coconut.isinstance(context.ctxVScrollBarOrientation, Just)  #1252 (line in Coconut source)
            finally: pass  #1252 (line in Coconut source)
        v_bar = _v_scrollbar(v_renderer, v_side, name, context, vp)  #1253 (line in Coconut source)
        with_both = hBox([v_bar, with_h] if v_side == OnLeft() else [with_h, v_bar])  #1254 (line in Coconut source)
    else:  #1255 (line in Coconut source)
        if TYPE_CHECKING:  #1255 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1255 (line in Coconut source)
            try: assert not _coconut.isinstance(context.ctxVScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1255 (line in Coconut source)
            finally: pass  #1255 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #1255 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1255 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #1255 (line in Coconut source)
                _coconut_case_match_check_2 = True  #1255 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1255 (line in Coconut source)
            if TYPE_CHECKING:  #1255 (line in Coconut source)
                try: assert _coconut.isinstance(context.ctxVScrollBarOrientation, Nothing)  #1255 (line in Coconut source)
                finally: pass  #1255 (line in Coconut source)
            with_both = with_h  #1255 (line in Coconut source)
        else:  #1251 (line in Coconut source)
            if TYPE_CHECKING:  #1251 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1251 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1251 (line in Coconut source)
                    _coconut.match_already_handled()  #1251 (line in Coconut source)
                else:  #1251 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #1251 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #1251 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #1251 (line in Coconut source)
                raise _coconut_MatchError('with_both = match context.ctxVScrollBarOrientation:', _coconut_case_match_to_2)  #1251 (line in Coconut source)

    return _coconut_tail_call_of(with_both.render.run)(context, final)  #1256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_viewport)  #1186 (line in Coconut source)


@_coconut_tco  #1259 (line in Coconut source)
def _part(  #1259 (line in Coconut source)
    name: T.Any,  #1260 (line in Coconut source)
    make: Maybe[T.Any],  #1261 (line in Coconut source)
    element: ClickableScrollbarElement,  #1262 (line in Coconut source)
    p: Widget[T.Any]  #1263 (line in Coconut source)
    ) -> Widget[T.Any]:  #1264 (line in Coconut source)
    """Part of a scroll bar, which can be clicked on if it has a name."""  #1265 (line in Coconut source)
    _coconut_case_match_to_3 = make  #1266 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #1267 (line in Coconut source)
    if TYPE_CHECKING:  #1267 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #1267 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #1267 (line in Coconut source)
        func = _coconut_sentinel  #1267 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #1267 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1267 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #1267 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_45[0]  #1267 (line in Coconut source)
            _coconut_case_match_check_3 = True  #1267 (line in Coconut source)
    if _coconut_case_match_check_3:  #1267 (line in Coconut source)
        func = _coconut_match_set_name_func  #1267 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #1267 (line in Coconut source)
        return _coconut_tail_call_of(clickable)(func(element, name), p)  #1267 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #1268 (line in Coconut source)
        if TYPE_CHECKING:  #1268 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #1268 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1268 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #1268 (line in Coconut source)
                _coconut_case_match_check_3 = True  #1268 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #1268 (line in Coconut source)
            return p  #1268 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #1266 (line in Coconut source)
        if TYPE_CHECKING:  #1266 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1266 (line in Coconut source)
                _coconut.match_already_handled()  #1266 (line in Coconut source)
            else:  #1266 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #1266 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #1266 (line in Coconut source)

    raise _coconut_MatchError('match make:', _coconut_case_match_to_3)  #1266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #1259 (line in Coconut source)


@_coconut_tco  #1271 (line in Coconut source)
def _v_scrollbar(  #1271 (line in Coconut source)
    renderer: VScrollbarRenderer[T.Any],  #1272 (line in Coconut source)
    side: VScrollBarOrientation,  #1273 (line in Coconut source)
    name: T.Any,  #1274 (line in Coconut source)
    context: Context[T.Any],  #1275 (line in Coconut source)
    vp: Viewport  #1276 (line in Coconut source)
    ) -> Widget[T.Any]:  #1277 (line in Coconut source)
    """verticalScrollbar"""  #1278 (line in Coconut source)
    return _coconut_tail_call_of(hLimit)(renderer.scrollbarWidthAllocation, (padRight if side == OnLeft() else padLeft)(Max(), _scrollbar(  #1279 (line in Coconut source)
        _down,  #1280 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxVScrollBarClickableConstr), (  #1281 (line in Coconut source)
            renderer.renderVScrollbarHandleBefore, renderer.renderVScrollbarHandleAfter  #1283 (line in Coconut source)
        ) if context.ctxVScrollBarShowHandles else None,  #1284 (line in Coconut source)
        renderer.renderVScrollbar,  #1285 (line in Coconut source)
        renderer.renderVScrollbarTrough,  #1286 (line in Coconut source)
        vp.vpSize[1],  #1287 (line in Coconut source)
        vp.vpTop,  #1288 (line in Coconut source)
        vp.vpContentSize[1])))  #1289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v_scrollbar)  #1271 (line in Coconut source)


@_coconut_tco  #1293 (line in Coconut source)
def _h_scrollbar(  #1293 (line in Coconut source)
    renderer: HScrollbarRenderer[T.Any],  #1294 (line in Coconut source)
    side: HScrollBarOrientation,  #1295 (line in Coconut source)
    name: T.Any,  #1296 (line in Coconut source)
    context: Context[T.Any],  #1297 (line in Coconut source)
    vp: Viewport  #1298 (line in Coconut source)
    ) -> Widget[T.Any]:  #1299 (line in Coconut source)
    """horizontalScrollbar"""  #1300 (line in Coconut source)
    return _coconut_tail_call_of(vLimit)(renderer.scrollbarHeightAllocation, (padBottom if side == OnTop() else padTop)(Max(), _scrollbar(  #1301 (line in Coconut source)
        _right,  #1302 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxHScrollBarClickableConstr), (  #1303 (line in Coconut source)
            renderer.renderHScrollbarHandleBefore, renderer.renderHScrollbarHandleAfter  #1305 (line in Coconut source)
        ) if context.ctxHScrollBarShowHandles else None,  #1306 (line in Coconut source)
        renderer.renderHScrollbar,  #1307 (line in Coconut source)
        renderer.renderHScrollbarTrough,  #1308 (line in Coconut source)
        vp.vpSize[0],  #1309 (line in Coconut source)
        vp.vpLeft,  #1310 (line in Coconut source)
        vp.vpContentSize[0])))  #1311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_h_scrollbar)  #1293 (line in Coconut source)


@_coconut_tco  #1315 (line in Coconut source)
def _scrollbar(  #1315 (line in Coconut source)
    way: _Direction,  #1316 (line in Coconut source)
    part: T.Any,  #1317 (line in Coconut source)
    handles: _coconut.typing.Optional[(_coconut.typing.Tuple[Widget[T.Any], Widget[T.Any]])],  #1318 (line in Coconut source)
    bar: Widget[T.Any],  #1319 (line in Coconut source)
    trough: Widget[T.Any],  #1320 (line in Coconut source)
    size: int,  #1321 (line in Coconut source)
    offset: int,  #1322 (line in Coconut source)
    content: int  #1323 (line in Coconut source)
    ) -> Widget[T.Any]:  #1324 (line in Coconut source)
    @_coconut_tco  #1325 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #1325 (line in Coconut source)
        length = way.available(context)  #1326 (line in Coconut source)
        bar_size = min(length, max(1, round(size / content * length)))  #1327 (line in Coconut source)
        start = (  #1328 (line in Coconut source)
            0 if offset == 0  #1329 (line in Coconut source)
            else length - bar_size if offset == content - size  #1330 (line in Coconut source)
            else min(length - bar_size - 1, max(1, round(length * offset / content))))  #1331 (line in Coconut source)
        whole = way.limit(length, trough) if bar_size == length else _box(way, [  #1333 (line in Coconut source)
            part(  #1334 (line in Coconut source)
                SBTroughBefore(),  #1335 (line in Coconut source)
                withDefAttr(scrollbarTroughAttr, way.limit(start, trough))),  #1336 (line in Coconut source)
            part(SBBar(), withDefAttr(scrollbarAttr, way.limit(bar_size, bar))),  #1338 (line in Coconut source)
            part(  #1339 (line in Coconut source)
                SBTroughAfter(),  #1340 (line in Coconut source)
                withDefAttr(  #1341 (line in Coconut source)
                    scrollbarTroughAttr, way.limit(length - start - bar_size, trough)))])  #1342 (line in Coconut source)
        return _coconut_tail_call_of(whole.render.run)(context, state)  #1346 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1325 (line in Coconut source)


    sizes = (Fixed(), Greedy()) if way is _down else (Greedy(), Fixed())  #1348 (line in Coconut source)
    body = way.limit(size, trough) if content == 0 else Widget(*sizes, RenderM(draw))  #1349 (line in Coconut source)
    if handles is None:  #1350 (line in Coconut source)
        return body  #1351 (line in Coconut source)
    before, after = handles  #1352 (line in Coconut source)
    return _coconut_tail_call_of(_box)(way, [  #1353 (line in Coconut source)
        way.limit(1, part(SBHandleBefore(), withDefAttr(scrollbarHandleAttr, before))),  #1354 (line in Coconut source)
        body,  #1355 (line in Coconut source)
        way.limit(1, part(SBHandleAfter(), withDefAttr(scrollbarHandleAttr, after)))])  #1356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrollbar)  #1315 (line in Coconut source)


_coconut_typevar_N_60 = _coconut.typing.TypeVar("_coconut_typevar_N_60", infer_variance=True)  #1360 (line in Coconut source)

@_coconut_tco  #1360 (line in Coconut source)
def unsafeLookupViewport(name: _coconut_typevar_N_60) -> RenderM[_coconut_typevar_N_60, Maybe[Viewport]]:  #1360 (line in Coconut source)
    """
    unsafeLookupViewport :: Ord n => n -> RenderM n (Maybe Viewport)
    -- as it was in the last frame, unless it's been drawn already in this one
    """  #1364 (line in Coconut source)
    return _coconut_tail_call_of(getsRenderState)(  #1365 (line in Coconut source)
        lambda state: Just(state.viewportMap[name]) if name in state.viewportMap else nothing)  #1366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLookupViewport)  #1360 (line in Coconut source)


__all__ = [  #1370 (line in Coconut source)
    "drawnAs",  #1371 (line in Coconut source)
    "textWidth",  #1372 (line in Coconut source)
    "raw",  #1373 (line in Coconut source)
    "emptyWidget",  #1374 (line in Coconut source)
    "txt",  #1375 (line in Coconut source)
    "str_",  #1376 (line in Coconut source)
    "char",  #1377 (line in Coconut source)
    "txtWrap",  #1378 (line in Coconut source)
    "txtWrapWith",  #1379 (line in Coconut source)
    "strWrap",  #1380 (line in Coconut source)
    "strWrapWith",  #1381 (line in Coconut source)
    "fill",  #1382 (line in Coconut source)
    "hyperlink",  #1383 (line in Coconut source)
    "withBorderStyle",  #1384 (line in Coconut source)
    "joinBorders",  #1385 (line in Coconut source)
    "separateBorders",  #1386 (line in Coconut source)
    "freezeBorders",  #1387 (line in Coconut source)
    "withAttr",  #1388 (line in Coconut source)
    "updateAttrMap",  #1389 (line in Coconut source)
    "modifyDefAttr",  #1390 (line in Coconut source)
    "withDefAttr",  #1391 (line in Coconut source)
    "forceAttr",  #1392 (line in Coconut source)
    "forceAttrAllowStyle",  #1393 (line in Coconut source)
    "overrideAttr",  #1394 (line in Coconut source)
    "hLimit",  #1395 (line in Coconut source)
    "vLimit",  #1396 (line in Coconut source)
    "hLimitPercent",  #1397 (line in Coconut source)
    "vLimitPercent",  #1398 (line in Coconut source)
    "setAvailableSize",  #1399 (line in Coconut source)
    "hRelease",  #1400 (line in Coconut source)
    "vRelease",  #1401 (line in Coconut source)
    "vBox",  #1402 (line in Coconut source)
    "hBox",  #1403 (line in Coconut source)
    "Padding",  #1404 (line in Coconut source)
    "padLeft",  #1405 (line in Coconut source)
    "padRight",  #1406 (line in Coconut source)
    "padTop",  #1407 (line in Coconut source)
    "padBottom",  #1408 (line in Coconut source)
    "padLeftRight",  #1409 (line in Coconut source)
    "padTopBottom",  #1410 (line in Coconut source)
    "padAll",  #1411 (line in Coconut source)
    "translateLayer",  #1412 (line in Coconut source)
    "clampLayerToScreen",  #1413 (line in Coconut source)
    "layerRelativeTo",  #1414 (line in Coconut source)
    "above",  #1415 (line in Coconut source)
    "cropLeftBy",  #1416 (line in Coconut source)
    "cropTopBy",  #1417 (line in Coconut source)
    "cropRightBy",  #1418 (line in Coconut source)
    "cropBottomBy",  #1419 (line in Coconut source)
    "cropLeftTo",  #1420 (line in Coconut source)
    "cropRightTo",  #1421 (line in Coconut source)
    "cropTopTo",  #1422 (line in Coconut source)
    "cropBottomTo",  #1423 (line in Coconut source)
    "reportExtent",  #1424 (line in Coconut source)
    "clickable",  #1425 (line in Coconut source)
    "showCursor",  #1426 (line in Coconut source)
    "putCursor",  #1427 (line in Coconut source)
    "visible",  #1428 (line in Coconut source)
    "visibleRegion",  #1429 (line in Coconut source)
    "cached",  #1430 (line in Coconut source)
    "withVScrollBars",  #1431 (line in Coconut source)
    "withHScrollBars",  #1432 (line in Coconut source)
    "withVScrollBarHandles",  #1433 (line in Coconut source)
    "withHScrollBarHandles",  #1434 (line in Coconut source)
    "withVScrollBarRenderer",  #1435 (line in Coconut source)
    "withHScrollBarRenderer",  #1436 (line in Coconut source)
    "withClickableVScrollBars",  #1437 (line in Coconut source)
    "withClickableHScrollBars",  #1438 (line in Coconut source)
    "verticalScrollbarRenderer",  #1439 (line in Coconut source)
    "horizontalScrollbarRenderer",  #1440 (line in Coconut source)
    "scrollbarAttr",  #1441 (line in Coconut source)
    "scrollbarTroughAttr",  #1442 (line in Coconut source)
    "scrollbarHandleAttr",  #1443 (line in Coconut source)
    "viewport",  #1444 (line in Coconut source)
    "unsafeLookupViewport", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U3d_U3e",  #1445 (line in Coconut source)
    "Pad",  #1448 (line in Coconut source)
    "Max"]  #1449 (line in Coconut source)
