#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67d91ff3

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.Brick.BorderMap import BorderMap  #18 (line in Coconut source)
from prelude.Brick.BorderMap import clear  #18 (line in Coconut source)
from prelude.Brick.BorderMap import expand  #18 (line in Coconut source)
from prelude.Brick.BorderMap import coordinates  #18 (line in Coconut source)
from prelude.Brick.BorderMap import insertH  #18 (line in Coconut source)
from prelude.Brick.BorderMap import insertV  #18 (line in Coconut source)
from prelude.Brick.BorderMap import isEmpty  #18 (line in Coconut source)
from prelude.Brick.BorderMap import lookupCol  #18 (line in Coconut source)
from prelude.Brick.BorderMap import lookupRow  #18 (line in Coconut source)
from prelude.Brick.BorderMap import unsafeUnion  #18 (line in Coconut source)
from prelude.Brick.Focus import getName  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Brick.Types.Common import BorderStyle  #22 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #22 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #22 (line in Coconut source)
from prelude.Brick.Types.Internal import Both  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import ClickableScrollbarElement  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Horizontal  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollbarRenderer  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBarOrientation  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBy  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollPage  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToBeginning  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToEnd  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import OnLeft  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import OnTop  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Reposition  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SBBar  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleAfter  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleBefore  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughAfter  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughBefore  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import ScrollRequest  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SetLeft  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import SetTop  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Size  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Up  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Vertical  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import ViewportType  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VisibilityRequest  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollbarRenderer  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBarOrientation  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBy  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollPage  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToBeginning  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToEnd  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import addTranslationOffset  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import emptyResult  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import getsRenderState  #23 (line in Coconut source)
from prelude.Brick.Util import clamp  #71 (line in Coconut source)
from prelude.Brick.Widgets.Internal import _crop_result  #72 (line in Coconut source)
from prelude.Brick.Widgets.Internal import cropToContext  #72 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderDynBorder  #72 (line in Coconut source)
from prelude.Data.IMap import IMap  #73 (line in Coconut source)
from prelude.Data.IMap import Run  #73 (line in Coconut source)
from prelude.Data.IMap import intersectionWith  #73 (line in Coconut source)
from prelude.Data.IMap import mapMaybe  #73 (line in Coconut source)
from prelude.Data.IMap import empty as _no_runs  #74 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #75 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcswidth  #76 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #76 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #77 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withURL  #77 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import Image  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropBottom  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropLeft  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropRight  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropTop  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import emptyImage  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import horizCat  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import string  #78 (line in Coconut source)
from prelude.Graphics.Vty.Image import vertCat  #78 (line in Coconut source)
from prelude.Text.Wrap import WrapSettings  #82 (line in Coconut source)
from prelude.Text.Wrap import defaultWrapSettings  #82 (line in Coconut source)
from prelude.Text.Wrap import wrapTextToLines  #82 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])', _coconut.globals())  #84 (line in Coconut source)



# (these keep one widget inside another to a few calls, instead of a chain of
#  binds)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def _like(p: Widget[_coconut_typevar_N_0], draw: _coconut.typing.Callable[[Context[_coconut_typevar_N_0], RenderState[_coconut_typevar_N_0]], _Drawn]) -> Widget[_coconut_typevar_N_0]:  #91 (line in Coconut source)
    """Something of the same sizes as a widget."""  #92 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, RenderM(draw))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #91 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def _within(change: _coconut.typing.Callable[[Context[_coconut_typevar_N_1]], Context[_coconut_typevar_N_1]], p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #96 (line in Coconut source)
    """A widget, drawn in another context."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: p.render.run(change(context), state))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #96 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def _after(change: _coconut.typing.Callable[[Result[_coconut_typevar_N_2]], Result[_coconut_typevar_N_2]], p: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #101 (line in Coconut source)
    """A widget, with something done to what it was drawn as."""  #102 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, p.render.__fmap__(change))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #101 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def drawnAs(result: Result[_coconut_typevar_N_3]) -> Widget[_coconut_typevar_N_3]:  #106 (line in Coconut source)
    """Widget Fixed Fixed (return result) -- what's been drawn already"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), RenderM.__pure__(result))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawnAs)  #106 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _picture(h: Size, v: Size, draw: _coconut.typing.Callable[[Context[T.Any]], Image]) -> Widget[T.Any]:  #111 (line in Coconut source)
    """A widget that's only an image."""  #112 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(h, v, RenderM(lambda context, state: (emptyResult._replace(image=draw(context)), state)))  #113 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picture)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def textWidth(text: str) -> int:  #119 (line in Coconut source)
    """textWidth :: TextWidth a => a -> Int -- how many columns it takes"""  #120 (line in Coconut source)
    return _coconut_tail_call_of(safeWcswidth)(text)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWidth)  #119 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _take_columns(width: int, text: str) -> str:  #124 (line in Coconut source)
    """As much of a line as fits."""  #125 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #127 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            _coconut_match_check_0 = False  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #126 (line in Coconut source)
                used = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #126 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_0[1]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                used = _coconut_match_set_name_used  #126 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'zip(text, scan((+), map(safeWcwidth, text))) |> takewhile$((def ((_, used)) => used <= width)) |> map$(.[0]) |> "".join\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('zip(text, scan((+), map(safeWcwidth, text))) |> takewhile$((def ((_, used)) => used <= width)) |> map$(.[0]) |> "".join', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            return used <= width  #127 (line in Coconut source)

    if text.isascii() and text.isprintable():  #126 (line in Coconut source)
        return text[:width]  #126 (line in Coconut source)
    return _coconut_tail_call_of(("".join))((map)(_coconut.operator.itemgetter((0)), (takewhile)((((lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(text, scan((_coconut.operator.add), map(safeWcwidth, text))))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_columns)  #124 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #131 (line in Coconut source)
    return text.split("\n")[:None if text and not text.endswith("\n") else -1]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _block(attr: Attr, lines: T.List[str]) -> Image:  #134 (line in Coconut source)
    """Lines, padded to the width of the longest."""  #135 (line in Coconut source)
    widths = [textWidth(line) for line in lines]  #136 (line in Coconut source)
    longest = max(widths, default=0)  #137 (line in Coconut source)
    return _coconut_tail_call_of(vertCat)([string(attr, line + " " * (longest - width)) for line, width in zip(lines, widths)])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def raw(image: Image) -> Widget[T.Any]:  #141 (line in Coconut source)
    """raw :: Image -> Widget n -- an image from vty"""  #142 (line in Coconut source)
    return _coconut_tail_call_of(drawnAs)(emptyResult._replace(image=image))  #143 (line in Coconut source)


#: emptyWidget :: Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #141 (line in Coconut source)


emptyWidget: Widget[T.Any] = raw(emptyImage)  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def txt(text: str) -> Widget[T.Any]:  #150 (line in Coconut source)
    """
    txt :: Text -> Widget n
    -- lines of text, as wide as the longest; tabs should be replaced first
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: _block(  #155 (line in Coconut source)
        context.attr,  #156 (line in Coconut source)
        [_take_columns(context.availWidth, line) or " " for line in _lines(text)[:max(0, context.availHeight)]]))  #157 (line in Coconut source)


#: str :: String -> Widget n -- the same as txt here (without the underscore, it would hide Python's str)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txt)  #150 (line in Coconut source)


str_ = txt  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def char(c: str) -> Widget[T.Any]:  #165 (line in Coconut source)
    """char :: Char -> Widget n"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: string(context.attr, c))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def txtWrap(text: str) -> Widget[T.Any]:  #170 (line in Coconut source)
    """txtWrap :: Text -> Widget n -- with its lines broken to fit"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(txtWrapWith)(defaultWrapSettings, text)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrap)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def txtWrapWith(settings: WrapSettings, text: str) -> Widget[T.Any]:  #175 (line in Coconut source)
    """txtWrapWith :: WrapSettings -> Text -> Widget n"""  #176 (line in Coconut source)

    @_coconut_tco  #178 (line in Coconut source)
    def draw(context: Context[T.Any]) -> Image:  #178 (line in Coconut source)
        block = _block(context.attr, [line or " " for line in wrapTextToLines(settings, context.availWidth, text)])  #179 (line in Coconut source)
        padding = charFill(context.attr, " ", context.availWidth - imageWidth(block), imageHeight(block))  #180 (line in Coconut source)
        return _coconut_tail_call_of(horizCat)([block, padding])  #181 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "Image": lambda: Image})  #178 (line in Coconut source)


    return _coconut_tail_call_of(_picture)(Greedy(), Fixed(), draw)  #183 (line in Coconut source)


#: strWrap, strWrapWith :: String -> Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrapWith)  #175 (line in Coconut source)


strWrap = txtWrap  #187 (line in Coconut source)
strWrapWith = txtWrapWith  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def fill(c: str) -> Widget[T.Any]:  #191 (line in Coconut source)
    """fill :: Char -> Widget n -- all the room that there is"""  #192 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Greedy(), Greedy(), lambda context: charFill(context.attr, c, context.availWidth, context.availHeight))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #191 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def hyperlink(url: str, p: Widget[_coconut_typevar_N_4]) -> Widget[_coconut_typevar_N_4]:  #196 (line in Coconut source)
    """hyperlink :: Text -> Widget n -> Widget n -- if the terminal can, with setMode(output, Hyperlink(), True)"""  #197 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrMap=setDefaultAttr((withURL)(context.attr, url), context.ctxAttrMap)), p)  #198 (line in Coconut source)


# How things look:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #196 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def withBorderStyle(borders: BorderStyle, p: Widget[_coconut_typevar_N_5]) -> Widget[_coconut_typevar_N_5]:  #204 (line in Coconut source)
    """withBorderStyle :: BorderStyle -> Widget n -> Widget n -- for the borders in it"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxBorderStyle=borders), p)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBorderStyle)  #204 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def joinBorders(p: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #209 (line in Coconut source)
    """joinBorders :: Widget n -> Widget n -- the borders in it that touch become one"""  #210 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=True), p)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBorders)  #209 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def separateBorders(p: Widget[_coconut_typevar_N_7]) -> Widget[_coconut_typevar_N_7]:  #214 (line in Coconut source)
    """separateBorders :: Widget n -> Widget n -- the borders in it don't join"""  #215 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=False), p)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separateBorders)  #214 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def freezeBorders(p: Widget[_coconut_typevar_N_8]) -> Widget[_coconut_typevar_N_8]:  #219 (line in Coconut source)
    """freezeBorders :: Widget n -> Widget n -- the borders in it don't join those outside"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(borders=clear(result.borders)), p)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeBorders)  #219 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def withAttr(name: AttrName, p: Widget[_coconut_typevar_N_9]) -> Widget[_coconut_typevar_N_9]:  #224 (line in Coconut source)
    """withAttr :: AttrName -> Widget n -> Widget n -- text in it looks as the name says, if it has no name of its own"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrName=name), p)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttr)  #224 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def updateAttrMap(func: _coconut.typing.Callable[[AttrMap], AttrMap], p: Widget[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #229 (line in Coconut source)
    """updateAttrMap :: (AttrMap -> AttrMap) -> Widget n -> Widget n"""  #230 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrMap=func(context.ctxAttrMap)), p)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAttrMap)  #229 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def modifyDefAttr(func: _coconut.typing.Callable[[Attr], Attr], p: Widget[_coconut_typevar_N_11]) -> Widget[_coconut_typevar_N_11]:  #234 (line in Coconut source)
    """modifyDefAttr :: (Attr -> Attr) -> Widget n -> Widget n"""  #235 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(func(getDefaultAttr(attrs)), attrs), p)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDefAttr)  #234 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def withDefAttr(name: AttrName, p: Widget[_coconut_typevar_N_12]) -> Widget[_coconut_typevar_N_12]:  #239 (line in Coconut source)
    """withDefAttr :: AttrName -> Widget n -> Widget n -- the default for everything in it"""  #240 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(attrMapLookup(name, attrs), attrs), p)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefAttr)  #239 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def forceAttr(name: AttrName, p: Widget[_coconut_typevar_N_13]) -> Widget[_coconut_typevar_N_13]:  #244 (line in Coconut source)
    """forceAttr :: AttrName -> Widget n -> Widget n -- everything in it, whatever it says"""  #245 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMap(attrMapLookup(name, attrs)), p)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttr)  #244 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def forceAttrAllowStyle(name: AttrName, p: Widget[_coconut_typevar_N_14]) -> Widget[_coconut_typevar_N_14]:  #249 (line in Coconut source)
    """forceAttrAllowStyle :: AttrName -> Widget n -> Widget n -- everything but its styles"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMapAllowStyle(attrMapLookup(name, attrs), attrs), p)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrAllowStyle)  #249 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def overrideAttr(target: AttrName, from_: AttrName, p: Widget[_coconut_typevar_N_15]) -> Widget[_coconut_typevar_N_15]:  #254 (line in Coconut source)
    """overrideAttr :: AttrName -> AttrName -> Widget n -> Widget n -- the first looks as the second does"""  #255 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(_coconut_partial(mapAttrName, from_, target), p)  #256 (line in Coconut source)


# Limits:


#: How large something can be if nothing limits it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(overrideAttr)  #254 (line in Coconut source)


_unrestricted = 100000  #263 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def hLimit(width: int, p: Widget[_coconut_typevar_N_16]) -> Widget[_coconut_typevar_N_16]:  #266 (line in Coconut source)
    """hLimit :: Int -> Widget n -> Widget n -- no wider than this, which makes it Fixed"""  #267 (line in Coconut source)
    if width <= 0:  #268 (line in Coconut source)
        return emptyWidget  #268 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #268 (line in Coconut source)
        lambda context: context._replace(availWidth=min(width, context.availWidth)), cropToContext(p)  #269 (line in Coconut source)
        ).render)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimit)  #266 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def vLimit(height: int, p: Widget[_coconut_typevar_N_17]) -> Widget[_coconut_typevar_N_17]:  #273 (line in Coconut source)
    """vLimit :: Int -> Widget n -> Widget n -- no taller than this"""  #274 (line in Coconut source)
    if height <= 0:  #275 (line in Coconut source)
        return emptyWidget  #275 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #275 (line in Coconut source)
        lambda context: context._replace(availHeight=min(height, context.availHeight)), cropToContext(p)  #276 (line in Coconut source)
        ).render)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimit)  #273 (line in Coconut source)


def _percent(percent: int, available: int) -> int:  #280 (line in Coconut source)
    return min(available, round(available * clamp(0, 100, percent) / 100))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #280 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def hLimitPercent(percent: int, p: Widget[_coconut_typevar_N_18]) -> Widget[_coconut_typevar_N_18]:  #283 (line in Coconut source)
    """hLimitPercent :: Int -> Widget n -> Widget n"""  #284 (line in Coconut source)
    if percent <= 0:  #285 (line in Coconut source)
        return emptyWidget  #285 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #285 (line in Coconut source)
        lambda context: context._replace(availWidth=_percent(percent, context.availWidth)), cropToContext(p)  #286 (line in Coconut source)
        ).render)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimitPercent)  #283 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def vLimitPercent(percent: int, p: Widget[_coconut_typevar_N_19]) -> Widget[_coconut_typevar_N_19]:  #290 (line in Coconut source)
    """vLimitPercent :: Int -> Widget n -> Widget n"""  #291 (line in Coconut source)
    if percent <= 0:  #292 (line in Coconut source)
        return emptyWidget  #292 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #292 (line in Coconut source)
        lambda context: context._replace(availHeight=_percent(percent, context.availHeight)), cropToContext(p)  #293 (line in Coconut source)
        ).render)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimitPercent)  #290 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def setAvailableSize(size: (_coconut.typing.Tuple[int, int]), p: Widget[_coconut_typevar_N_20]) -> Widget[_coconut_typevar_N_20]:  #297 (line in Coconut source)
    """setAvailableSize :: (Int, Int) -> Widget n -> Widget n -- even if it's more than there is"""  #298 (line in Coconut source)
    if min(size) <= 0:  #299 (line in Coconut source)
        return emptyWidget  #299 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), _within(  #299 (line in Coconut source)
        lambda context: context._replace(availWidth=size[0], availHeight=size[1]), cropToContext(p)  #300 (line in Coconut source)
        ).render)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAvailableSize)  #297 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def hRelease(p: Widget[_coconut_typevar_N_21]) -> Maybe[Widget[_coconut_typevar_N_21]]:  #304 (line in Coconut source)
    """hRelease :: Widget n -> Maybe (Widget n) -- as wide as it needs, if it isn't Greedy"""  #305 (line in Coconut source)
    if (isinstance)(p.hSize, Fixed):  #308 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(Greedy(), p.vSize, _within(  #306 (line in Coconut source)
            lambda context: context._replace(availWidth=_unrestricted), p  #307 (line in Coconut source)
            ).render))  #308 (line in Coconut source)
    return nothing  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRelease)  #304 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def vRelease(p: Widget[_coconut_typevar_N_22]) -> Maybe[Widget[_coconut_typevar_N_22]]:  #311 (line in Coconut source)
    """vRelease :: Widget n -> Maybe (Widget n)"""  #312 (line in Coconut source)
    if (isinstance)(p.vSize, Fixed):  #315 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(p.hSize, Greedy(), _within(  #313 (line in Coconut source)
            lambda context: context._replace(availHeight=_unrestricted), p  #314 (line in Coconut source)
            ).render))  #315 (line in Coconut source)
    return nothing  #315 (line in Coconut source)


# Rows and columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vRelease)  #311 (line in Coconut source)


class _Direction(_coconut.typing.NamedTuple("_Direction", [("limit", 'T.Any'), ("size", '_coconut.typing.Callable[[Widget[T.Any]], Size]'), ("available", '_coconut.typing.Callable[[Context[T.Any]], int]'), ("along", '_coconut.typing.Callable[[Image], int]'), ("across", '_coconut.typing.Callable[[Image], int]'), ("join", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("joinAcross", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("pad", '_coconut.typing.Callable[[Attr, int, Image], Image]'), ("place", '_coconut.typing.Callable[[int, int], Location]'), ("before", 'str'), ("after", 'str'), ("cutBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("lookAcross", '_coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]'), ("insertAcross", 'T.Any')])):  #321 (line in Coconut source)
    """
    What's different between a row and a column: along is the way that things
    are put together; the cuts keep, of an image, what's before a place, or
    what's after it.
    """  #344 (line in Coconut source)


    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross')  #321 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        limit: T.Any  #321 (line in Coconut source)
        size: _coconut.typing.Callable[[Widget[T.Any]], Size]  #321 (line in Coconut source)
        available: _coconut.typing.Callable[[Context[T.Any]], int]  #321 (line in Coconut source)
        along: _coconut.typing.Callable[[Image], int]  #321 (line in Coconut source)
        across: _coconut.typing.Callable[[Image], int]  #321 (line in Coconut source)
        join: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #321 (line in Coconut source)
        joinAcross: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #321 (line in Coconut source)
        pad: _coconut.typing.Callable[[Attr, int, Image], Image]  #321 (line in Coconut source)
        place: _coconut.typing.Callable[[int, int], Location]  #321 (line in Coconut source)
        before: str  #321 (line in Coconut source)
        after: str  #321 (line in Coconut source)
        cutBefore: _coconut.typing.Callable[[int, Image], Image]  #321 (line in Coconut source)
        cutAfter: _coconut.typing.Callable[[int, Image], Image]  #321 (line in Coconut source)
        cutAcrossBefore: _coconut.typing.Callable[[int, Image], Image]  #321 (line in Coconut source)
        cutAcrossAfter: _coconut.typing.Callable[[int, Image], Image]  #321 (line in Coconut source)
        lookAcross: _coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]  #321 (line in Coconut source)
        insertAcross: T.Any  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, size, available, along, across, join, joinAcross, pad, place, before, after, cutBefore, cutAfter, cutAcrossBefore, cutAcrossAfter, lookAcross, insertAcross,) = _coconut.data_field_getters(17)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross'))  #321 (line in Coconut source)

_down = _Direction(  #347 (line in Coconut source)
    limit=vLimit,  #348 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.vSize) if TYPE_CHECKING else _coconut.operator.attrgetter("vSize")),  #349 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availHeight) if TYPE_CHECKING else _coconut.operator.attrgetter("availHeight")),  #350 (line in Coconut source)
    along=imageHeight,  #351 (line in Coconut source)
    across=imageWidth,  #352 (line in Coconut source)
    join=vertCat,  #353 (line in Coconut source)
    joinAcross=horizCat,  #354 (line in Coconut source)
    pad=lambda attr, by, image: horizCat([image, charFill(attr, " ", by, imageHeight(image))]),  #355 (line in Coconut source)
    place=lambda along, across: Location(across, along),  #356 (line in Coconut source)
    before="eTop",  #357 (line in Coconut source)
    after="eBottom",  #358 (line in Coconut source)
    cutBefore=cropBottom,  #359 (line in Coconut source)
    cutAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #360 (line in Coconut source)
    cutAcrossBefore=cropRight,  #361 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #362 (line in Coconut source)
    lookAcross=lookupRow,  #363 (line in Coconut source)
    insertAcross=insertH)  #364 (line in Coconut source)

_right = _Direction(  #367 (line in Coconut source)
    limit=hLimit,  #368 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.hSize) if TYPE_CHECKING else _coconut.operator.attrgetter("hSize")),  #369 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("availWidth")),  #370 (line in Coconut source)
    along=imageWidth,  #371 (line in Coconut source)
    across=imageHeight,  #372 (line in Coconut source)
    join=horizCat,  #373 (line in Coconut source)
    joinAcross=vertCat,  #374 (line in Coconut source)
    pad=lambda attr, by, image: vertCat([image, charFill(attr, " ", imageWidth(image), by)]),  #375 (line in Coconut source)
    place=lambda along, across: Location(along, across),  #376 (line in Coconut source)
    before="eLeft",  #377 (line in Coconut source)
    after="eRight",  #378 (line in Coconut source)
    cutBefore=cropRight,  #379 (line in Coconut source)
    cutAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #380 (line in Coconut source)
    cutAcrossBefore=cropBottom,  #381 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #382 (line in Coconut source)
    lookAcross=lookupCol,  #383 (line in Coconut source)
    insertAcross=insertV)  #384 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def vBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_23]]) -> Widget[_coconut_typevar_N_23]:  #388 (line in Coconut source)
    """vBox :: [Widget n] -> Widget n -- a column, which is faster than many <=>"""  #389 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_down, list(widgets))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vBox)  #388 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def hBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_24]]) -> Widget[_coconut_typevar_N_24]:  #393 (line in Coconut source)
    """hBox :: [Widget n] -> Widget n -- a row, which is faster than many <+>"""  #394 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_right, list(widgets))  #395 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(hBox)  #393 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(left: Widget[T.Any], right: Widget[T.Any]) -> Widget[T.Any]:  #402 (line in Coconut source)
    """(<+>) :: Widget n -> Widget n -> Widget n -- side by side"""  #403 (line in Coconut source)
    return _coconut_tail_call_of(hBox)([left, right])  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #402 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _coconut_op_U3c_U3d_U3e(top: Widget[T.Any], bottom: Widget[T.Any]) -> Widget[T.Any]:  #407 (line in Coconut source)
    """(<=>) :: Widget n -> Widget n -> Widget n -- one above the other"""  #408 (line in Coconut source)
    return _coconut_tail_call_of(vBox)([top, bottom])  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U3e)  #407 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _largest(sizes: _coconut.typing.Iterable[Size]) -> Size:  #412 (line in Coconut source)
    if any(((isinstance)(s, Greedy) for s in sizes)):  #412 (line in Coconut source)
        return _coconut_tail_call_of(Greedy)()  #412 (line in Coconut source)
    return _coconut_tail_call_of(Fixed)()  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_largest)  #412 (line in Coconut source)


if TYPE_CHECKING:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    def _box(way: _Direction, widgets: T.List[Widget[T.Any]]) -> Widget[T.Any]:  #415 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    @_coconut_match_params('0 way, widgets', {"way": '_Direction', "widgets": 'T.List[Widget[T.Any]]', "return": 'Widget[T.Any]'})  #416 (line in Coconut source)
    def _box(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #415 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        if not _coconut_match_check_1:  #417 (line in Coconut source)
            if _coconut_match_args_len == 2:  #417 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #417 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #417 (line in Coconut source)
                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                        _coconut_match_check_1 = True  #417 (line in Coconut source)
            if _coconut_match_check_1:  #417 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #417 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _box:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)

                return emptyWidget  #417 (line in Coconut source)

        if not _coconut_match_check_1:  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #418 (line in Coconut source)
                p = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut_match_args_len == 2:  #418 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #418 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #418 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2[0]  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_1 = True  #418 (line in Coconut source)
            if _coconut_match_check_1:  #418 (line in Coconut source)
                p = _coconut_match_set_name_p  #418 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #418 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _box:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #418 (line in Coconut source)

                return p  #418 (line in Coconut source)

        if not _coconut_match_check_1:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #419 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_sentinel  #419 (line in Coconut source)
                _coconut_match_set_name_widgets = _coconut_sentinel  #419 (line in Coconut source)
                way = _coconut_sentinel  #419 (line in Coconut source)
                widgets = _coconut_sentinel  #419 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("widgets" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #419 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("widgets")  #419 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_3  #419 (line in Coconut source)
                _coconut_match_set_name_widgets = _coconut_match_temp_4  #419 (line in Coconut source)
                if not _coconut_match_kwargs:  #419 (line in Coconut source)
                    _coconut_match_check_1 = True  #419 (line in Coconut source)
            if _coconut_match_check_1:  #419 (line in Coconut source)
                way = _coconut_match_set_name_way  #419 (line in Coconut source)
                widgets = _coconut_match_set_name_widgets  #419 (line in Coconut source)

                return _coconut_tail_call_of(Widget)(  #419 (line in Coconut source)
                    _largest((w.hSize for w in widgets)),  #420 (line in Coconut source)
                    _largest((w.vSize for w in widgets)),  #421 (line in Coconut source)
                    RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #422 (line in Coconut source)



        if _coconut_match_check_1 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _box:', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)




def _draw_box(  #426 (line in Coconut source)
    way: _Direction, widgets: T.List[Widget[T.Any]], context: Context[T.Any], state: RenderState[T.Any]  #427 (line in Coconut source)
    ) -> _Drawn:  #428 (line in Coconut source)
    def draw(before: T.Any, item: (_coconut.typing.Tuple[int, Widget[T.Any], _coconut.typing.Optional[int]])) -> T.Any:  #429 (line in Coconut source)
        """In the room that it's given, or in all that's left."""  #430 (line in Coconut source)
        left, so_far, done = before  #431 (line in Coconut source)
        n, p, room = item  #432 (line in Coconut source)
        result, after = way.limit(left if room is None else room, p).render.run(context, so_far)  #433 (line in Coconut source)
        return (left - way.along(result.image) if room is None else left), after, done + [(n, result),]  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Widget": lambda: Widget})  #429 (line in Coconut source)


    fixed = [(n, p, None) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Fixed)]  #436 (line in Coconut source)
    greedy = [(n, p) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Greedy)]  #437 (line in Coconut source)
    left, state_, done = reduce(draw, fixed, (way.available(context), state, []))  #438 (line in Coconut source)
    each, more = divmod(left, len(greedy)) if greedy and left > 0 else (0, 0)  #439 (line in Coconut source)
    sharing = [(n, p, each + (1 if k < more else 0)) for k, (n, p) in enumerate(greedy)] if left > 0 else []  #440 (line in Coconut source)
    _, final, everything = reduce(draw, sharing, (left, state_, done))  #441 (line in Coconut source)
    results = [result for _, result in sorted(everything, key=_coconut.operator.itemgetter((0)))]  #442 (line in Coconut source)
    places = (  #443 (line in Coconut source)
        (scan)((_coconut.operator.add),  #446 (line in Coconut source)
        (map)(lambda result: way.along(result.image), results)  #445 (line in Coconut source)
        , 0))  #446 (line in Coconut source)
    moved = [addResultOffset(way.place(at, 0), result) for at, result in zip(places, results)]  #448 (line in Coconut source)
    images, borders = _joined_borders(way, [result.image for result in results], [result.borders for result in moved])  #449 (line in Coconut source)
    widest = max(map(way.across, images), default=0)  #450 (line in Coconut source)
    return _crop_result(context, Result(  #451 (line in Coconut source)
        way.join([way.pad(context.attr, widest - way.across(image), image) for image in images]),  #452 (line in Coconut source)
        tuple((cursor for result in moved for cursor in result.cursors)),  #453 (line in Coconut source)
        tuple((request for result in moved for request in result.visibilityRequests)),  #454 (line in Coconut source)
        tuple((extent for result in moved for extent in result.extents)),  #455 (line in Coconut source)
        borders,  #456 (line in Coconut source)
        extraLayers=tuple((layer for result in moved for layer in result.extraLayers)))), final  #457 (line in Coconut source)


# Joining borders: where two boxes touch, each border that would join one on
#  the other side is drawn again.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_box)  #426 (line in Coconut source)


def _joined_borders(  #465 (line in Coconut source)
    way: _Direction, images: T.List[Image], borders: T.List[BorderMap[DynBorder]]  #466 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.List[Image], BorderMap[DynBorder]]):  #467 (line in Coconut source)
    def add(before: T.Any, item: (_coconut.typing.Tuple[Image, BorderMap[DynBorder]])) -> T.Any:  #468 (line in Coconut source)
        done, last, so_far = before  #469 (line in Coconut source)
        image, own = item  #470 (line in Coconut source)
        at_end, at_start, joined = _touching(way, so_far, own)  #471 (line in Coconut source)
        return done + [_redrawn_after(way, at_end, last),], _redrawn_before(way, at_start, image), joined  #472 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Image": lambda: Image, "BorderMap": lambda: BorderMap, "DynBorder": lambda: DynBorder})  #468 (line in Coconut source)


    if not images:  #474 (line in Coconut source)
        return [], BorderMap(Edges(0, -1, 0, -1), Edges.__pure__(_no_runs))  #475 (line in Coconut source)
    done, last, joined = reduce(add, zip(images[1:], borders[1:]), ([], images[0], borders[0]))  #476 (line in Coconut source)
    return done + [last,], joined  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_borders)  #465 (line in Coconut source)


def _touching(  #480 (line in Coconut source)
    way: _Direction, first: BorderMap[DynBorder], second: BorderMap[DynBorder]  #481 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[IMap[Image], IMap[Image], BorderMap[DynBorder]]):  #482 (line in Coconut source)
    """What to draw again at the end of one and the start of the next, and the borders of both."""  #483 (line in Coconut source)
    end, start = getattr(coordinates(first), way.after), getattr(coordinates(second), way.before)  #484 (line in Coconut source)
    both = unsafeUnion(expand(coordinates(second), first), expand(coordinates(first), second))  #485 (line in Coconut source)
    if end + 1 != start or isEmpty(first) or isEmpty(second):  #486 (line in Coconut source)
        return _no_runs, _no_runs, both  #487 (line in Coconut source)
    at_end, at_start = way.lookAcross(end, first), way.lookAcross(start, second)  #488 (line in Coconut source)
    new_end = _connected(way.before, way.after, at_end, at_start)  #489 (line in Coconut source)
    new_start = _connected(way.after, way.before, at_start, at_end)  #490 (line in Coconut source)
    changes = [(end, item) for item in new_end.runs] + [(start, item) for item in new_start.runs]  #491 (line in Coconut source)
    return new_end.__fmap__(renderDynBorder), new_start.__fmap__(renderDynBorder), reduce(  #492 (line in Coconut source)
        lambda so_far, change: way.insertAcross(way.place(change[0], change[1][0]), change[1][1], so_far), changes, both)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #480 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _connected(  #497 (line in Coconut source)
    back: str, towards: str, own: IMap[DynBorder], others: IMap[DynBorder]  #498 (line in Coconut source)
    ) -> IMap[DynBorder]:  #499 (line in Coconut source)
    return _coconut_tail_call_of((mapMaybe))(ident, intersectionWith(_coconut_partial(_connect, back, towards), own, others))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #497 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _connect(back: str, towards: str, own: DynBorder, other: DynBorder) -> Maybe[DynBorder]:  #502 (line in Coconut source)
    """A border with a segment towards another, if they both would join and it isn't there already."""  #503 (line in Coconut source)
    segment = getattr(own.dbSegments, towards)  #504 (line in Coconut source)
    joins = (  #505 (line in Coconut source)
        segment.bsAccept  #506 (line in Coconut source)
        and not segment.bsDraw  #507 (line in Coconut source)
        and getattr(other.dbSegments, back).bsOffer  #508 (line in Coconut source)
        and own.dbStyle == other.dbStyle  #509 (line in Coconut source)
        and own.dbAttr == other.dbAttr)  #510 (line in Coconut source)
    if joins:  #514 (line in Coconut source)
        return _coconut_tail_call_of(Just)(own._replace(  #512 (line in Coconut source)
            dbSegments=own.dbSegments._replace(**{towards: segment._replace(bsDraw=True)})))  #513 (line in Coconut source)
    return nothing  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #502 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _redrawn(way: _Direction, changes: IMap[Image], edge: Image) -> Image:  #517 (line in Coconut source)
    """An edge with some of its characters replaced."""  #518 (line in Coconut source)

    def add(before: T.Any, item: (_coconut.typing.Tuple[int, Run[Image]])) -> T.Any:  #520 (line in Coconut source)
        done, rest, at = before  #521 (line in Coconut source)
        k, run = item  #522 (line in Coconut source)
        kept = way.cutAcrossBefore(k - at, rest)  #523 (line in Coconut source)
        return [*done, kept, *([run.val,] * run.len)], way.cutAcrossAfter(k - at + run.len, rest), k + run.len  #524 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run, "Image": lambda: Image})  #520 (line in Coconut source)


    done, rest, _ = reduce(add, changes.runs, ([], edge, 0))  #526 (line in Coconut source)
    return _coconut_tail_call_of(way.joinAcross)([*done, rest])  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn)  #517 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def _redrawn_before(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #530 (line in Coconut source)
    if not changes.runs or not way.along(image):  #531 (line in Coconut source)
        return image  #531 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #531 (line in Coconut source)
        _redrawn(way, changes, way.cutBefore(1, image)), way.cutAfter(1, image)])  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_before)  #530 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _redrawn_after(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #536 (line in Coconut source)
    _coconut_where_size_0 = way.along(image)  #540 (line in Coconut source)


# Padding:


    if not changes.runs or not _coconut_where_size_0:  #537 (line in Coconut source)
        return image  #537 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #537 (line in Coconut source)
        way.cutBefore(_coconut_where_size_0 - 1, image), _redrawn(way, changes, way.cutAfter(_coconut_where_size_0 - 1, image))])  #538 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_after)  #536 (line in Coconut source)


class _coconut_union_Padding(_coconut.union_base):  #546 (line in Coconut source)
    """data Padding = Pad Int | Max"""  #547 (line in Coconut source)
    __slots__ = ()  #546 (line in Coconut source)
    if TYPE_CHECKING:  #546 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pad], _coconut.typing.Type[Max]], ...]]'  #546 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Padding]]'  #546 (line in Coconut source)
    else:  #546 (line in Coconut source)
        _coconut_union_variants = ('Pad', 'Max')  #546 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Padding'))(_coconut_union_Padding)  #546 (line in Coconut source)
class Pad(_coconut_union_Padding, _coconut.typing.NamedTuple("Pad", [("amount", 'int')]), _coconut.union_variant):  #548 (line in Coconut source)
    __slots__ = ()  #548 (line in Coconut source)
    _coconut_is_data = True  #548 (line in Coconut source)
    __match_args__ = ('amount',)  #548 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #548 (line in Coconut source)
    def __eq__(self, other):  #548 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #548 (line in Coconut source)
    def __hash__(self):  #548 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #548 (line in Coconut source)
    if not TYPE_CHECKING:  #548 (line in Coconut source)
        amount: int  #548 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #548 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #548 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #548 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #548 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #548 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #548 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #548 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #548 (line in Coconut source)
class Max(_coconut_union_Padding, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #549 (line in Coconut source)
    __slots__ = ()  #549 (line in Coconut source)
    _coconut_is_data = True  #549 (line in Coconut source)
    __match_args__ = ()  #549 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #549 (line in Coconut source)
    def __eq__(self, other):  #549 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #549 (line in Coconut source)
    def __hash__(self):  #549 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #549 (line in Coconut source)
    if not TYPE_CHECKING:  #549 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #549 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #549 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #549 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #549 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #549 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #549 (line in Coconut source)



if TYPE_CHECKING:  #546 (line in Coconut source)
    Padding = Pad | Max  #546 (line in Coconut source)
else:  #546 (line in Coconut source)
    _coconut_union_Padding.__union_variants__ = (Pad, Max)  #546 (line in Coconut source)
    _coconut_union_Padding.__union__ = _coconut_union_Padding  #546 (line in Coconut source)
    Padding = _coconut_union_Padding  #546 (line in Coconut source)

@_coconut_tco  #552 (line in Coconut source)
def _padded(way: _Direction, before: bool, padding: Padding, p: Widget[T.Any]) -> Widget[T.Any]:  #552 (line in Coconut source)
    """With space before or after it, as much as is asked for, or all that there is."""  #553 (line in Coconut source)

    @_coconut_tco  #555 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #555 (line in Coconut source)
        width = padding.amount if (isinstance)(padding, Pad) else 0  #556 (line in Coconut source)
        result, after = way.limit(way.available(context) - width, p).render.run(context, state)  #557 (line in Coconut source)
        across = hLimit if way is _down else vLimit  #558 (line in Coconut source)
        space = across(way.across(result.image), fill(" "))  #559 (line in Coconut source)
        blank = way.limit(width, space) if (isinstance)(padding, Pad) else space  #560 (line in Coconut source)
        return _coconut_tail_call_of(_box(way, [blank, drawnAs(result)] if before else [drawnAs(result), blank]).render.run)(context, after)  #561 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #555 (line in Coconut source)


    h, v = p.hSize, p.vSize  #563 (line in Coconut source)
    size = Greedy() if (isinstance)(padding, Max) else way.size(p)  #564 (line in Coconut source)
    if way is _down:  #565 (line in Coconut source)
        return _coconut_tail_call_of(Widget)(h, size, RenderM(draw))  #565 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(size, v, RenderM(draw))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #552 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #568 (line in Coconut source)

@_coconut_tco  #568 (line in Coconut source)
def padLeft(padding: Padding, p: Widget[_coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #568 (line in Coconut source)
    """padLeft :: Padding -> Widget n -> Widget n"""  #569 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, True, padding, p)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeft)  #568 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #573 (line in Coconut source)

@_coconut_tco  #573 (line in Coconut source)
def padRight(padding: Padding, p: Widget[_coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #573 (line in Coconut source)
    """padRight :: Padding -> Widget n -> Widget n"""  #574 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, False, padding, p)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padRight)  #573 (line in Coconut source)


_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def padTop(padding: Padding, p: Widget[_coconut_typevar_N_27]) -> Widget[_coconut_typevar_N_27]:  #578 (line in Coconut source)
    """padTop :: Padding -> Widget n -> Widget n"""  #579 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, True, padding, p)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTop)  #578 (line in Coconut source)


_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #583 (line in Coconut source)

@_coconut_tco  #583 (line in Coconut source)
def padBottom(padding: Padding, p: Widget[_coconut_typevar_N_28]) -> Widget[_coconut_typevar_N_28]:  #583 (line in Coconut source)
    """padBottom :: Padding -> Widget n -> Widget n"""  #584 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, False, padding, p)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padBottom)  #583 (line in Coconut source)


_coconut_typevar_N_29 = _coconut.typing.TypeVar("_coconut_typevar_N_29", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #588 (line in Coconut source)
def padLeftRight(amount: int, p: Widget[_coconut_typevar_N_29]) -> Widget[_coconut_typevar_N_29]:  #588 (line in Coconut source)
    """padLeftRight :: Int -> Widget n -> Widget n"""  #589 (line in Coconut source)
    return _coconut_tail_call_of(padLeft)(Pad(amount), padRight(Pad(amount), p))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeftRight)  #588 (line in Coconut source)


_coconut_typevar_N_30 = _coconut.typing.TypeVar("_coconut_typevar_N_30", infer_variance=True)  #593 (line in Coconut source)

@_coconut_tco  #593 (line in Coconut source)
def padTopBottom(amount: int, p: Widget[_coconut_typevar_N_30]) -> Widget[_coconut_typevar_N_30]:  #593 (line in Coconut source)
    """padTopBottom :: Int -> Widget n -> Widget n"""  #594 (line in Coconut source)
    return _coconut_tail_call_of(padTop)(Pad(amount), padBottom(Pad(amount), p))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTopBottom)  #593 (line in Coconut source)


_coconut_typevar_N_31 = _coconut.typing.TypeVar("_coconut_typevar_N_31", infer_variance=True)  #598 (line in Coconut source)

@_coconut_tco  #598 (line in Coconut source)
def padAll(amount: int, p: Widget[_coconut_typevar_N_31]) -> Widget[_coconut_typevar_N_31]:  #598 (line in Coconut source)
    """padAll :: Int -> Widget n -> Widget n"""  #599 (line in Coconut source)
    return _coconut_tail_call_of(padLeftRight)(amount, padTopBottom(amount, p))  #600 (line in Coconut source)


# Layers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padAll)  #598 (line in Coconut source)


_coconut_typevar_N_32 = _coconut.typing.TypeVar("_coconut_typevar_N_32", infer_variance=True)  #606 (line in Coconut source)

@_coconut_tco  #606 (line in Coconut source)
def translateLayer(by: Location, p: Widget[_coconut_typevar_N_32]) -> Widget[_coconut_typevar_N_32]:  #606 (line in Coconut source)
    """translateLayer :: Location -> Widget n -> Widget n -- moves a layer"""  #607 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(addTranslationOffset, by), p)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateLayer)  #606 (line in Coconut source)


_coconut_typevar_N_33 = _coconut.typing.TypeVar("_coconut_typevar_N_33", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def clampLayerToScreen(p: Widget[_coconut_typevar_N_33]) -> Widget[_coconut_typevar_N_33]:  #611 (line in Coconut source)
    """clampLayerToScreen :: Widget n -> Widget n -- moves a layer that would be partly off the screen"""  #612 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(horizontalClampPolicy=Reposition(), verticalClampPolicy=Reposition()), p)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampLayerToScreen)  #611 (line in Coconut source)


_coconut_typevar_N_34 = _coconut.typing.TypeVar("_coconut_typevar_N_34", infer_variance=True)  #616 (line in Coconut source)

@_coconut_tco  #616 (line in Coconut source)
def layerRelativeTo(name: _coconut_typevar_N_34, offset: Location, p: Widget[_coconut_typevar_N_34]) -> Widget[_coconut_typevar_N_34]:  #616 (line in Coconut source)
    """
    layerRelativeTo :: Ord n => n -> Location -> Widget n -> Widget n
    -- a layer that's put beside something in a layer below it (that has an
    --  extent, as what's clickable does), if that's on the screen
    """  #621 (line in Coconut source)

    @_coconut_tco  #623 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_34], state: RenderState[_coconut_typevar_N_34]) -> _Drawn:  #623 (line in Coconut source)
        extent = state.reportedExtents.get(name, None)  #624 (line in Coconut source)
        placed = emptyWidget if extent is None else translateLayer(extent.extentUpperLeft + offset, p)  #625 (line in Coconut source)
        return _coconut_tail_call_of(placed.render.run)(context, state)  #626 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_34": lambda: _coconut_typevar_N_34, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #623 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerRelativeTo)  #616 (line in Coconut source)


_coconut_typevar_N_35 = _coconut.typing.TypeVar("_coconut_typevar_N_35", infer_variance=True)  #631 (line in Coconut source)

@_coconut_tco  #631 (line in Coconut source)
def above(upper: Widget[_coconut_typevar_N_35], lower: Widget[_coconut_typevar_N_35]) -> Widget[_coconut_typevar_N_35]:  #631 (line in Coconut source)
    """above :: Widget n -> Widget n -> Widget n -- a layer of its own, that goes where the second goes"""  #632 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_35], state: RenderState[_coconut_typevar_N_35]) -> _Drawn:  #634 (line in Coconut source)
        whole = context._replace(  #635 (line in Coconut source)
            availWidth=context.windowWidth,  #636 (line in Coconut source)
            availHeight=context.windowHeight,  #637 (line in Coconut source)
            ctxAttrName=attrName(""),  #638 (line in Coconut source)
            ctxAttrMap=context.ctxOrigAttrMap)  #639 (line in Coconut source)
        over, after = upper.render.run(whole, state)  #641 (line in Coconut source)
        under, final = lower.render.run(context, after)  #642 (line in Coconut source)
        return under._replace(extraLayers=(over, *under.extraLayers)), final  #643 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_35": lambda: _coconut_typevar_N_35, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #634 (line in Coconut source)


    return _coconut_tail_call_of(_like)(lower, draw)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #631 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def _crop_layers(context: Context[T.Any], state: T.Any, result: Result[T.Any]) -> Result[T.Any]:  #648 (line in Coconut source)
    """With the layers above it only where they're inside."""  #649 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(extraLayers=tuple(map(_coconut_partial(_crop_layer, context, state), result.extraLayers)))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layers)  #648 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def _crop_layer(context: Context[T.Any], state: T.Any, result: Result[T.Any]) -> Result[T.Any]:  #653 (line in Coconut source)
    column, row = result.translationOffset.loc  #654 (line in Coconut source)
    left, top = max(0, -column), max(0, -row)  #655 (line in Coconut source)
    right = max(0, column + imageWidth(result.image) - context.availWidth)  #656 (line in Coconut source)
    bottom = max(0, row + imageHeight(result.image) - context.availHeight)  #657 (line in Coconut source)
    cut, _ = cropRightBy(right, cropBottomBy(bottom, cropLeftBy(left, cropTopBy(top, drawnAs(result))))).render.run(  #658 (line in Coconut source)
        context, state)  #659 (line in Coconut source)
    return _coconut_tail_call_of(_crop_layers)(context, state, addTranslationOffset(Location(left, top), cut))  #661 (line in Coconut source)


# Cropping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layer)  #653 (line in Coconut source)


_coconut_typevar_N_36 = _coconut.typing.TypeVar("_coconut_typevar_N_36", infer_variance=True)  #667 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def cropLeftBy(columns: int, p: Widget[_coconut_typevar_N_36]) -> Widget[_coconut_typevar_N_36]:  #667 (line in Coconut source)
    """cropLeftBy :: Int -> Widget n -> Widget n"""  #668 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(columns, 0, p)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftBy)  #667 (line in Coconut source)


_coconut_typevar_N_37 = _coconut.typing.TypeVar("_coconut_typevar_N_37", infer_variance=True)  #672 (line in Coconut source)

@_coconut_tco  #672 (line in Coconut source)
def cropTopBy(rows: int, p: Widget[_coconut_typevar_N_37]) -> Widget[_coconut_typevar_N_37]:  #672 (line in Coconut source)
    """cropTopBy :: Int -> Widget n -> Widget n"""  #673 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(0, rows, p)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopBy)  #672 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def _cut(columns: int, rows: int, p: Widget[T.Any]) -> Widget[T.Any]:  #677 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #678 (line in Coconut source)
        result, after = p.render.run(context, state)  #679 (line in Coconut source)
        width, height = imageWidth(result.image) - columns, imageHeight(result.image) - rows  #680 (line in Coconut source)
        if width <= 0 or height <= 0:  #681 (line in Coconut source)
            return emptyResult, after  #682 (line in Coconut source)
        cut = cropLeft(width, cropTop(height, result.image))  #683 (line in Coconut source)
# (only what's cut is limited: the other way, it can be larger)
        inside = context._replace(availWidth=width) if columns else context._replace(availHeight=height)  #685 (line in Coconut source)
        return _crop_result(inside, addResultOffset(Location(-columns, -rows), result._replace(image=cut))), after  #686 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #678 (line in Coconut source)


    if columns == rows == 0:  #688 (line in Coconut source)
        return p  #688 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, draw)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #677 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def _resized(p: Widget[T.Any], change: _coconut.typing.Callable[[Result[T.Any]], Widget[T.Any]]) -> Widget[T.Any]:  #691 (line in Coconut source)
    """Something made from what a widget is drawn as."""  #692 (line in Coconut source)

    @_coconut_tco  #694 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #694 (line in Coconut source)
        result, after = p.render.run(context, state)  #695 (line in Coconut source)
        return _coconut_tail_call_of(change(result).render.run)(context, after)  #696 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #694 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #691 (line in Coconut source)


_coconut_typevar_N_38 = _coconut.typing.TypeVar("_coconut_typevar_N_38", infer_variance=True)  #701 (line in Coconut source)

@_coconut_tco  #701 (line in Coconut source)
def cropRightBy(columns: int, p: Widget[_coconut_typevar_N_38]) -> Widget[_coconut_typevar_N_38]:  #701 (line in Coconut source)
    """cropRightBy :: Int -> Widget n -> Widget n"""  #702 (line in Coconut source)
    if columns == 0:  #703 (line in Coconut source)
        return p  #703 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: hLimit(imageWidth(result.image) - columns, drawnAs(result)))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightBy)  #701 (line in Coconut source)


_coconut_typevar_N_39 = _coconut.typing.TypeVar("_coconut_typevar_N_39", infer_variance=True)  #706 (line in Coconut source)

@_coconut_tco  #706 (line in Coconut source)
def cropBottomBy(rows: int, p: Widget[_coconut_typevar_N_39]) -> Widget[_coconut_typevar_N_39]:  #706 (line in Coconut source)
    """cropBottomBy :: Int -> Widget n -> Widget n"""  #707 (line in Coconut source)
    if rows == 0:  #708 (line in Coconut source)
        return p  #708 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: vLimit(imageHeight(result.image) - rows, drawnAs(result)))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomBy)  #706 (line in Coconut source)


_coconut_typevar_N_40 = _coconut.typing.TypeVar("_coconut_typevar_N_40", infer_variance=True)  #711 (line in Coconut source)

@_coconut_tco  #711 (line in Coconut source)
def cropLeftTo(columns: int, p: Widget[_coconut_typevar_N_40]) -> Widget[_coconut_typevar_N_40]:  #711 (line in Coconut source)
    """cropLeftTo :: Int -> Widget n -> Widget n -- to this many columns, at most"""  #712 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: cropLeftBy(max(0, imageWidth(result.image) - columns), drawnAs(result)))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftTo)  #711 (line in Coconut source)


_coconut_typevar_N_41 = _coconut.typing.TypeVar("_coconut_typevar_N_41", infer_variance=True)  #716 (line in Coconut source)

@_coconut_tco  #716 (line in Coconut source)
def cropRightTo(columns: int, p: Widget[_coconut_typevar_N_41]) -> Widget[_coconut_typevar_N_41]:  #716 (line in Coconut source)
    """cropRightTo :: Int -> Widget n -> Widget n"""  #717 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: cropRightBy(max(0, imageWidth(result.image) - columns), drawnAs(result)))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightTo)  #716 (line in Coconut source)


_coconut_typevar_N_42 = _coconut.typing.TypeVar("_coconut_typevar_N_42", infer_variance=True)  #721 (line in Coconut source)

@_coconut_tco  #721 (line in Coconut source)
def cropTopTo(rows: int, p: Widget[_coconut_typevar_N_42]) -> Widget[_coconut_typevar_N_42]:  #721 (line in Coconut source)
    """cropTopTo :: Int -> Widget n -> Widget n"""  #722 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: cropTopBy(max(0, imageHeight(result.image) - rows), drawnAs(result)))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopTo)  #721 (line in Coconut source)


_coconut_typevar_N_43 = _coconut.typing.TypeVar("_coconut_typevar_N_43", infer_variance=True)  #726 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def cropBottomTo(rows: int, p: Widget[_coconut_typevar_N_43]) -> Widget[_coconut_typevar_N_43]:  #726 (line in Coconut source)
    """cropBottomTo :: Int -> Widget n -> Widget n"""  #727 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(p, lambda result: cropBottomBy(max(0, imageHeight(result.image) - rows), drawnAs(result)))  #728 (line in Coconut source)


# Names, cursors, and the cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomTo)  #726 (line in Coconut source)


def _image_size(result: Result[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #734 (line in Coconut source)
    return (imageWidth(result.image), imageHeight(result.image))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_image_size)  #734 (line in Coconut source)


_coconut_typevar_N_44 = _coconut.typing.TypeVar("_coconut_typevar_N_44", infer_variance=True)  #737 (line in Coconut source)

@_coconut_tco  #737 (line in Coconut source)
def reportExtent(name: _coconut_typevar_N_44, p: Widget[_coconut_typevar_N_44]) -> Widget[_coconut_typevar_N_44]:  #737 (line in Coconut source)
    """reportExtent :: Ord n => n -> Widget n -> Widget n -- remembers where it's drawn (see lookupExtent)"""  #738 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_44], state: RenderState[_coconut_typevar_N_44]) -> _Drawn:  #740 (line in Coconut source)
        result, after = p.render.run(context, state)  #741 (line in Coconut source)
        size = _image_size(result)  #742 (line in Coconut source)
        wanted = min(size) > 0 and name in after.requestedVisibleNames  #743 (line in Coconut source)
        return result._replace(  #744 (line in Coconut source)
            extents=(Extent(name, Location(0, 0), size), *result.extents),  #745 (line in Coconut source)
            visibilityRequests=(  #746 (line in Coconut source)
                (VisibilityRequest(Location(0, 0), size),) if wanted else ()  #747 (line in Coconut source)
            ) + result.visibilityRequests), after  #748 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_44": lambda: _coconut_typevar_N_44, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #740 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportExtent)  #737 (line in Coconut source)


_coconut_typevar_N_45 = _coconut.typing.TypeVar("_coconut_typevar_N_45", infer_variance=True)  #754 (line in Coconut source)

@_coconut_tco  #754 (line in Coconut source)
def clickable(name: _coconut_typevar_N_45, p: Widget[_coconut_typevar_N_45]) -> Widget[_coconut_typevar_N_45]:  #754 (line in Coconut source)
    """clickable :: Ord n => n -> Widget n -> Widget n -- clicking on it is a MouseDown event with its name"""  #755 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: reportExtent(name, p).render.run(  #756 (line in Coconut source)
        context, state._replace(clickableNames=state.clickableNames | {name})))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickable)  #754 (line in Coconut source)


_coconut_typevar_N_46 = _coconut.typing.TypeVar("_coconut_typevar_N_46", infer_variance=True)  #761 (line in Coconut source)

@_coconut_tco  #761 (line in Coconut source)
def showCursor(name: _coconut_typevar_N_46, at: Location, p: Widget[_coconut_typevar_N_46]) -> Widget[_coconut_typevar_N_46]:  #761 (line in Coconut source)
    """showCursor :: n -> Location -> Widget n -> Widget n -- if appChooseCursor chooses this name"""  #762 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(cursors=(CursorLocation(at, Just(name), True), *result.cursors)), p)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #761 (line in Coconut source)


_coconut_typevar_N_47 = _coconut.typing.TypeVar("_coconut_typevar_N_47", infer_variance=True)  #766 (line in Coconut source)

@_coconut_tco  #766 (line in Coconut source)
def putCursor(name: _coconut_typevar_N_47, at: Location, p: Widget[_coconut_typevar_N_47]) -> Widget[_coconut_typevar_N_47]:  #766 (line in Coconut source)
    """putCursor :: n -> Location -> Widget n -> Widget n -- it's there, for screen readers, but isn't shown"""  #767 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(cursors=(CursorLocation(at, Just(name), False), *result.cursors)), p)  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCursor)  #766 (line in Coconut source)


_coconut_typevar_N_48 = _coconut.typing.TypeVar("_coconut_typevar_N_48", infer_variance=True)  #771 (line in Coconut source)

@_coconut_tco  #771 (line in Coconut source)
def visible(p: Widget[_coconut_typevar_N_48]) -> Widget[_coconut_typevar_N_48]:  #771 (line in Coconut source)
    """visible :: Widget n -> Widget n -- the viewport that it's in scrolls to show it"""  #772 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: _with_request(Location(0, 0), _image_size(result), result), p)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visible)  #771 (line in Coconut source)


_coconut_typevar_N_49 = _coconut.typing.TypeVar("_coconut_typevar_N_49", infer_variance=True)  #776 (line in Coconut source)

@_coconut_tco  #776 (line in Coconut source)
def visibleRegion(at: Location, size: DisplayRegion, p: Widget[_coconut_typevar_N_49]) -> Widget[_coconut_typevar_N_49]:  #776 (line in Coconut source)
    """visibleRegion :: Location -> DisplayRegion -> Widget n -> Widget n -- only part of it"""  #777 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(_with_request, at, size), p)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibleRegion)  #776 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def _with_request(at: Location, size: DisplayRegion, result: Result[T.Any]) -> Result[T.Any]:  #781 (line in Coconut source)
    if min(size) > 0:  #784 (line in Coconut source)
        return _coconut_tail_call_of(result._replace)(  #782 (line in Coconut source)
            visibilityRequests=(VisibilityRequest(at, size), *result.visibilityRequests))  #783 (line in Coconut source)
    return result  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_request)  #781 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def _clickables(names: frozenset[T.Any], result: Result[T.Any]) -> frozenset[T.Any]:  #787 (line in Coconut source)
    return _coconut_tail_call_of(frozenset((e.extentName for e in result.extents if e.extentName in names)).union)(  #788 (line in Coconut source)
        *map(_coconut_partial(_clickables, names), result.extraLayers))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clickables)  #787 (line in Coconut source)


_coconut_typevar_N_50 = _coconut.typing.TypeVar("_coconut_typevar_N_50", infer_variance=True)  #793 (line in Coconut source)

@_coconut_tco  #793 (line in Coconut source)
def cached(name: _coconut_typevar_N_50, p: Widget[_coconut_typevar_N_50]) -> Widget[_coconut_typevar_N_50]:  #793 (line in Coconut source)
    """
    cached :: Ord n => n -> Widget n -> Widget n
    -- only draws it the first time, and after invalidateCacheEntry(name)
    """  #797 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_50], state: RenderState[_coconut_typevar_N_50]) -> _Drawn:  #799 (line in Coconut source)
        if name in state.renderCache:  #800 (line in Coconut source)
            clickables, before = state.renderCache[name]  #801 (line in Coconut source)
            return before, state._replace(clickableNames=state.clickableNames | clickables)  #802 (line in Coconut source)
        result, after = p.render.run(context, state)  #803 (line in Coconut source)
        entry = (_clickables(after.clickableNames, result), result._replace(visibilityRequests=()))  #804 (line in Coconut source)
        return result, after._replace(renderCache=after.renderCache | {name: entry})  #805 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_50": lambda: _coconut_typevar_N_50, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #799 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #807 (line in Coconut source)


# Viewports:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached)  #793 (line in Coconut source)


_coconut_typevar_N_51 = _coconut.typing.TypeVar("_coconut_typevar_N_51", infer_variance=True)  #813 (line in Coconut source)

@_coconut_tco  #813 (line in Coconut source)
def withVScrollBars(orientation: VScrollBarOrientation, p: Widget[_coconut_typevar_N_51]) -> Widget[_coconut_typevar_N_51]:  #813 (line in Coconut source)
    """withVScrollBars :: VScrollBarOrientation -> Widget n -> Widget n -- on that side of the viewports in it"""  #814 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarOrientation=Just(orientation)), p)  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBars)  #813 (line in Coconut source)


_coconut_typevar_N_52 = _coconut.typing.TypeVar("_coconut_typevar_N_52", infer_variance=True)  #818 (line in Coconut source)

@_coconut_tco  #818 (line in Coconut source)
def withHScrollBars(orientation: HScrollBarOrientation, p: Widget[_coconut_typevar_N_52]) -> Widget[_coconut_typevar_N_52]:  #818 (line in Coconut source)
    """withHScrollBars :: HScrollBarOrientation -> Widget n -> Widget n"""  #819 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarOrientation=Just(orientation)), p)  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBars)  #818 (line in Coconut source)


_coconut_typevar_N_53 = _coconut.typing.TypeVar("_coconut_typevar_N_53", infer_variance=True)  #823 (line in Coconut source)

@_coconut_tco  #823 (line in Coconut source)
def withVScrollBarHandles(p: Widget[_coconut_typevar_N_53]) -> Widget[_coconut_typevar_N_53]:  #823 (line in Coconut source)
    """withVScrollBarHandles :: Widget n -> Widget n -- with arrows at the ends"""  #824 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarShowHandles=True), p)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarHandles)  #823 (line in Coconut source)


_coconut_typevar_N_54 = _coconut.typing.TypeVar("_coconut_typevar_N_54", infer_variance=True)  #828 (line in Coconut source)

@_coconut_tco  #828 (line in Coconut source)
def withHScrollBarHandles(p: Widget[_coconut_typevar_N_54]) -> Widget[_coconut_typevar_N_54]:  #828 (line in Coconut source)
    """withHScrollBarHandles :: Widget n -> Widget n"""  #829 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarShowHandles=True), p)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarHandles)  #828 (line in Coconut source)


_coconut_typevar_N_55 = _coconut.typing.TypeVar("_coconut_typevar_N_55", infer_variance=True)  #833 (line in Coconut source)

@_coconut_tco  #833 (line in Coconut source)
def withVScrollBarRenderer(renderer: VScrollbarRenderer[_coconut_typevar_N_55], p: Widget[_coconut_typevar_N_55]) -> Widget[_coconut_typevar_N_55]:  #833 (line in Coconut source)
    """withVScrollBarRenderer :: VScrollbarRenderer n -> Widget n -> Widget n"""  #834 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarRenderer=Just(renderer)), p)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarRenderer)  #833 (line in Coconut source)


_coconut_typevar_N_56 = _coconut.typing.TypeVar("_coconut_typevar_N_56", infer_variance=True)  #838 (line in Coconut source)

@_coconut_tco  #838 (line in Coconut source)
def withHScrollBarRenderer(renderer: HScrollbarRenderer[_coconut_typevar_N_56], p: Widget[_coconut_typevar_N_56]) -> Widget[_coconut_typevar_N_56]:  #838 (line in Coconut source)
    """withHScrollBarRenderer :: HScrollbarRenderer n -> Widget n -> Widget n"""  #839 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarRenderer=Just(renderer)), p)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarRenderer)  #838 (line in Coconut source)


_coconut_typevar_N_57 = _coconut.typing.TypeVar("_coconut_typevar_N_57", infer_variance=True)  #843 (line in Coconut source)

@_coconut_tco  #843 (line in Coconut source)
def withClickableVScrollBars(func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_57], _coconut_typevar_N_57], p: Widget[_coconut_typevar_N_57]) -> Widget[_coconut_typevar_N_57]:  #843 (line in Coconut source)
    """
    withClickableVScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n
    -- the name of each part of a scroll bar, from the viewport's
    """  #847 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarClickableConstr=Just(func)), p)  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableVScrollBars)  #843 (line in Coconut source)


_coconut_typevar_N_58 = _coconut.typing.TypeVar("_coconut_typevar_N_58", infer_variance=True)  #851 (line in Coconut source)

@_coconut_tco  #851 (line in Coconut source)
def withClickableHScrollBars(func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_58], _coconut_typevar_N_58], p: Widget[_coconut_typevar_N_58]) -> Widget[_coconut_typevar_N_58]:  #851 (line in Coconut source)
    """withClickableHScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n"""  #852 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarClickableConstr=Just(func)), p)  #853 (line in Coconut source)


#: verticalScrollbarRenderer :: VScrollbarRenderer n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableHScrollBars)  #851 (line in Coconut source)


verticalScrollbarRenderer: VScrollbarRenderer[T.Any] = VScrollbarRenderer(fill("█"), fill(" "), char("^"), char("v"))  #857 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #857 (line in Coconut source)

#: horizontalScrollbarRenderer :: HScrollbarRenderer n
horizontalScrollbarRenderer: HScrollbarRenderer[T.Any] = HScrollbarRenderer(fill("█"), fill(" "), char("<"), char(">"))  #860 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #860 (line in Coconut source)

#: scrollbarAttr, scrollbarTroughAttr, scrollbarHandleAttr :: AttrName
scrollbarAttr = attrName("scrollbar")  #863 (line in Coconut source)
scrollbarTroughAttr = scrollbarAttr + attrName("trough")  #864 (line in Coconut source)
scrollbarHandleAttr = scrollbarAttr + attrName("handle")  #865 (line in Coconut source)


if TYPE_CHECKING:  #868 (line in Coconut source)
    def _row_after(request: ScrollRequest, top: int, size: int, content: int) -> int:  #868 (line in Coconut source)
        """Where a viewport's top is after a request."""  #868 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #868 (line in Coconut source)
else:  #868 (line in Coconut source)
    @_coconut_match_params('1 request, top, size, content', {"request": 'ScrollRequest', "top": 'int', "size": 'int', "content": 'int', "return": 'int'})  #868 (line in Coconut source)
    def _row_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #868 (line in Coconut source)
        """Where a viewport's top is after a request."""  #868 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #868 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #868 (line in Coconut source)

        if TYPE_CHECKING:  #868 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #868 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #868 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #868 (line in Coconut source)
        if not _coconut_match_check_2:  #871 (line in Coconut source)
            if TYPE_CHECKING:  #871 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #871 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_sentinel  #871 (line in Coconut source)
                n = _coconut_sentinel  #871 (line in Coconut source)
                top = _coconut_sentinel  #871 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #871 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #871 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #871 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, VScrollBy):  #871 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #871 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #871 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #871 (line in Coconut source)
                        if not _coconut_match_kwargs:  #871 (line in Coconut source)
                            _coconut_match_check_2 = True  #871 (line in Coconut source)
            if _coconut_match_check_2:  #871 (line in Coconut source)
                n = _coconut_match_set_name_n  #871 (line in Coconut source)
                top = _coconut_match_set_name_top  #871 (line in Coconut source)

                return top + n  #871 (line in Coconut source)

        if not _coconut_match_check_2:  #872 (line in Coconut source)
            if TYPE_CHECKING:  #872 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #872 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_sentinel  #872 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_sentinel  #872 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #872 (line in Coconut source)
                way = _coconut_sentinel  #872 (line in Coconut source)
                top = _coconut_sentinel  #872 (line in Coconut source)
                size = _coconut_sentinel  #872 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #872 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #872 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #872 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #872 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, VScrollPage):  #872 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #872 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #872 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_8[0]  #872 (line in Coconut source)
                        if not _coconut_match_kwargs:  #872 (line in Coconut source)
                            _coconut_match_check_2 = True  #872 (line in Coconut source)
            if _coconut_match_check_2:  #872 (line in Coconut source)
                way = _coconut_match_set_name_way  #872 (line in Coconut source)
                top = _coconut_match_set_name_top  #872 (line in Coconut source)
                size = _coconut_match_set_name_size  #872 (line in Coconut source)

                return top + (-size if way == Up() else size)  #872 (line in Coconut source)

        if not _coconut_match_check_2:  #873 (line in Coconut source)
            if TYPE_CHECKING:  #873 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #873 (line in Coconut source)
            if _coconut_match_args_len == 4:  #873 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #873 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, VScrollToBeginning):  #873 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #873 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #873 (line in Coconut source)
                        if not _coconut_match_kwargs:  #873 (line in Coconut source)
                            _coconut_match_check_2 = True  #873 (line in Coconut source)
            if _coconut_match_check_2:  #873 (line in Coconut source)

                return 0  #873 (line in Coconut source)

        if not _coconut_match_check_2:  #874 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #874 (line in Coconut source)
            if TYPE_CHECKING:  #874 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #874 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #874 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #874 (line in Coconut source)
                size = _coconut_sentinel  #874 (line in Coconut source)
                content = _coconut_sentinel  #874 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #874 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #874 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #874 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #874 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, VScrollToEnd):  #874 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #874 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #874 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_13  #874 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #874 (line in Coconut source)
                        if not _coconut_match_kwargs:  #874 (line in Coconut source)
                            _coconut_match_check_2 = True  #874 (line in Coconut source)
            if _coconut_match_check_2:  #874 (line in Coconut source)
                size = _coconut_match_set_name_size  #874 (line in Coconut source)
                content = _coconut_match_set_name_content  #874 (line in Coconut source)

                return content - size  #874 (line in Coconut source)

        if not _coconut_match_check_2:  #875 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #875 (line in Coconut source)
            if TYPE_CHECKING:  #875 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #875 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #875 (line in Coconut source)
                n = _coconut_sentinel  #875 (line in Coconut source)
            if _coconut_match_args_len == 4:  #875 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #875 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SetTop):  #875 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #875 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #875 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #875 (line in Coconut source)
                        if not _coconut_match_kwargs:  #875 (line in Coconut source)
                            _coconut_match_check_2 = True  #875 (line in Coconut source)
            if _coconut_match_check_2:  #875 (line in Coconut source)
                n = _coconut_match_set_name_n  #875 (line in Coconut source)

                return n  #875 (line in Coconut source)

        if not _coconut_match_check_2:  #876 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #876 (line in Coconut source)
            if TYPE_CHECKING:  #876 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #876 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_sentinel  #876 (line in Coconut source)
                top = _coconut_sentinel  #876 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #876 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #876 (line in Coconut source)
                if not _coconut_match_kwargs:  #876 (line in Coconut source)
                    _coconut_match_check_2 = True  #876 (line in Coconut source)
            if _coconut_match_check_2:  #876 (line in Coconut source)
                top = _coconut_match_set_name_top  #876 (line in Coconut source)

                return top  #876 (line in Coconut source)



        if _coconut_match_check_2 is False:  #868 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_after:', _coconut_match_args, _coconut_match_kwargs)  #868 (line in Coconut source)




if TYPE_CHECKING:  #879 (line in Coconut source)
    def _column_after(request: ScrollRequest, left: int, size: int, content: int) -> int:  #879 (line in Coconut source)
        """Where a viewport's left is after a request."""  #879 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #879 (line in Coconut source)
else:  #879 (line in Coconut source)
    @_coconut_match_params('1 request, left, size, content', {"request": 'ScrollRequest', "left": 'int', "size": 'int', "content": 'int', "return": 'int'})  #879 (line in Coconut source)
    def _column_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #879 (line in Coconut source)
        """Where a viewport's left is after a request."""  #879 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #879 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #879 (line in Coconut source)

        if TYPE_CHECKING:  #879 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #879 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #879 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #879 (line in Coconut source)
        if not _coconut_match_check_3:  #882 (line in Coconut source)
            if TYPE_CHECKING:  #882 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #882 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #882 (line in Coconut source)
                n = _coconut_sentinel  #882 (line in Coconut source)
                left = _coconut_sentinel  #882 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #882 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #882 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #882 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, HScrollBy):  #882 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #882 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #882 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_18[0]  #882 (line in Coconut source)
                        if not _coconut_match_kwargs:  #882 (line in Coconut source)
                            _coconut_match_check_3 = True  #882 (line in Coconut source)
            if _coconut_match_check_3:  #882 (line in Coconut source)
                n = _coconut_match_set_name_n  #882 (line in Coconut source)
                left = _coconut_match_set_name_left  #882 (line in Coconut source)

                return left + n  #882 (line in Coconut source)

        if not _coconut_match_check_3:  #883 (line in Coconut source)
            if TYPE_CHECKING:  #883 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #883 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_sentinel  #883 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #883 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #883 (line in Coconut source)
                way = _coconut_sentinel  #883 (line in Coconut source)
                left = _coconut_sentinel  #883 (line in Coconut source)
                size = _coconut_sentinel  #883 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #883 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #883 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #883 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #883 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, HScrollPage):  #883 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #883 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #883 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_20[0]  #883 (line in Coconut source)
                        if not _coconut_match_kwargs:  #883 (line in Coconut source)
                            _coconut_match_check_3 = True  #883 (line in Coconut source)
            if _coconut_match_check_3:  #883 (line in Coconut source)
                way = _coconut_match_set_name_way  #883 (line in Coconut source)
                left = _coconut_match_set_name_left  #883 (line in Coconut source)
                size = _coconut_match_set_name_size  #883 (line in Coconut source)

                return left + (-size if way == Up() else size)  #883 (line in Coconut source)

        if not _coconut_match_check_3:  #884 (line in Coconut source)
            if TYPE_CHECKING:  #884 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #884 (line in Coconut source)
            if _coconut_match_args_len == 4:  #884 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #884 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, HScrollToBeginning):  #884 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #884 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #884 (line in Coconut source)
                        if not _coconut_match_kwargs:  #884 (line in Coconut source)
                            _coconut_match_check_3 = True  #884 (line in Coconut source)
            if _coconut_match_check_3:  #884 (line in Coconut source)

                return 0  #884 (line in Coconut source)

        if not _coconut_match_check_3:  #885 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #885 (line in Coconut source)
            if TYPE_CHECKING:  #885 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #885 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #885 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #885 (line in Coconut source)
                size = _coconut_sentinel  #885 (line in Coconut source)
                content = _coconut_sentinel  #885 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #885 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #885 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #885 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #885 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, HScrollToEnd):  #885 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #885 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_24  #885 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_25  #885 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #885 (line in Coconut source)
                        if not _coconut_match_kwargs:  #885 (line in Coconut source)
                            _coconut_match_check_3 = True  #885 (line in Coconut source)
            if _coconut_match_check_3:  #885 (line in Coconut source)
                size = _coconut_match_set_name_size  #885 (line in Coconut source)
                content = _coconut_match_set_name_content  #885 (line in Coconut source)

                return content - size  #885 (line in Coconut source)

        if not _coconut_match_check_3:  #886 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #886 (line in Coconut source)
            if TYPE_CHECKING:  #886 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #886 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #886 (line in Coconut source)
                n = _coconut_sentinel  #886 (line in Coconut source)
            if _coconut_match_args_len == 4:  #886 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #886 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SetLeft):  #886 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #886 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #886 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #886 (line in Coconut source)
                        if not _coconut_match_kwargs:  #886 (line in Coconut source)
                            _coconut_match_check_3 = True  #886 (line in Coconut source)
            if _coconut_match_check_3:  #886 (line in Coconut source)
                n = _coconut_match_set_name_n  #886 (line in Coconut source)

                return n  #886 (line in Coconut source)

        if not _coconut_match_check_3:  #887 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #887 (line in Coconut source)
            if TYPE_CHECKING:  #887 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #887 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #887 (line in Coconut source)
                left = _coconut_sentinel  #887 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #887 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #887 (line in Coconut source)
                if not _coconut_match_kwargs:  #887 (line in Coconut source)
                    _coconut_match_check_3 = True  #887 (line in Coconut source)
            if _coconut_match_check_3:  #887 (line in Coconut source)
                left = _coconut_match_set_name_left  #887 (line in Coconut source)

                return left  #887 (line in Coconut source)



        if _coconut_match_check_3 is False:  #879 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _column_after:', _coconut_match_args, _coconut_match_kwargs)  #879 (line in Coconut source)




@_coconut_tco  #890 (line in Coconut source)
def _scrolled(typ: ViewportType, content: (_coconut.typing.Tuple[int, int]), vp: Viewport, request: ScrollRequest) -> Viewport:  #890 (line in Coconut source)
    width, height = vp.vpSize  #891 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #892 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else clamp(  #893 (line in Coconut source)
            0, content[0] - width, _column_after(request, vp.vpLeft, width, content[0])),  #894 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else clamp(  #896 (line in Coconut source)
            0, content[1] - height, _row_after(request, vp.vpTop, height, content[1])))  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrolled)  #890 (line in Coconut source)


def _start_to_show(start: int, size: int, wanted: int, wanted_size: int) -> int:  #902 (line in Coconut source)
    """Where to scroll to, for something to be seen: its start, if there isn't room for all of it."""  #903 (line in Coconut source)
    return min(wanted, start + max(0, wanted + wanted_size - (start + size)))  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_to_show)  #902 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def _showing(typ: ViewportType, vp: Viewport, request: VisibilityRequest) -> Viewport:  #907 (line in Coconut source)
    width, height = vp.vpSize  #908 (line in Coconut source)
    column, row = request.vrPosition.loc  #909 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #910 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else _start_to_show(vp.vpLeft, width, column, request.vrSize[0]),  #911 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else _start_to_show(vp.vpTop, height, row, request.vrSize[1]))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_showing)  #907 (line in Coconut source)


if TYPE_CHECKING:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    def _release(typ: ViewportType, width: int, height: int, p: Widget[T.Any]) -> Maybe[Widget[T.Any]]:  #916 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #916 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #916 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(typ: ViewportType, width: int, height: int, p: Widget[T.Any]) -> None:  #916 (line in Coconut source)
        if _coconut.isinstance(typ, _coconut.unhandled_data_type(Vertical, 0)[0] or Vertical) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Horizontal, 0)[0] or Horizontal) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Both, 0)[0] or Both):  #916 (line in Coconut source)
            pass  #916 (line in Coconut source)
        else:  #916 (line in Coconut source)
            _coconut.match_must_be_total(typ)  #916 (line in Coconut source)

else:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    @_coconut_match_params('1 typ, width, height, p', {"typ": 'ViewportType', "width": 'int', "height": 'int', "p": 'Widget[T.Any]', "return": 'Maybe[Widget[T.Any]]'})  #917 (line in Coconut source)
    def _release(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #916 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #916 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #916 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #916 (line in Coconut source)

        if TYPE_CHECKING:  #916 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #916 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #916 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #916 (line in Coconut source)
        if not _coconut_match_check_4:  #919 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #919 (line in Coconut source)
            if TYPE_CHECKING:  #919 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #919 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #919 (line in Coconut source)
                width = _coconut_sentinel  #919 (line in Coconut source)
                p = _coconut_sentinel  #919 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #919 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #919 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #919 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #919 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Vertical):  #919 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #919 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_30  #919 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #919 (line in Coconut source)
                        if not _coconut_match_kwargs:  #919 (line in Coconut source)
                            _coconut_match_check_4 = True  #919 (line in Coconut source)
            if _coconut_match_check_4:  #919 (line in Coconut source)
                width = _coconut_match_set_name_width  #919 (line in Coconut source)
                p = _coconut_match_set_name_p  #919 (line in Coconut source)

                return _coconut_tail_call_of(vRelease)(hLimit(width, p))  #919 (line in Coconut source)

        if not _coconut_match_check_4:  #920 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #920 (line in Coconut source)
            if TYPE_CHECKING:  #920 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #920 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_sentinel  #920 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #920 (line in Coconut source)
                height = _coconut_sentinel  #920 (line in Coconut source)
                p = _coconut_sentinel  #920 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #920 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #920 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #920 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #920 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Horizontal):  #920 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #920 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_33  #920 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_34  #920 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #920 (line in Coconut source)
                        if not _coconut_match_kwargs:  #920 (line in Coconut source)
                            _coconut_match_check_4 = True  #920 (line in Coconut source)
            if _coconut_match_check_4:  #920 (line in Coconut source)
                height = _coconut_match_set_name_height  #920 (line in Coconut source)
                p = _coconut_match_set_name_p  #920 (line in Coconut source)

                return _coconut_tail_call_of(hRelease)(vLimit(height, p))  #920 (line in Coconut source)

        if not _coconut_match_check_4:  #921 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #921 (line in Coconut source)
            if TYPE_CHECKING:  #921 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #921 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #921 (line in Coconut source)
                p = _coconut_sentinel  #921 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #921 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #921 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #921 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Both):  #921 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Both, 'Both', 0)  # type: _coconut_matched_fields  #921 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37  #921 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #921 (line in Coconut source)
                        if not _coconut_match_kwargs:  #921 (line in Coconut source)
                            _coconut_match_check_4 = True  #921 (line in Coconut source)
            if _coconut_match_check_4:  #921 (line in Coconut source)
                p = _coconut_match_set_name_p  #921 (line in Coconut source)

                return _coconut_tail_call_of(vRelease(p).__bind__)(hRelease)  #921 (line in Coconut source)



        if _coconut_match_check_4 is False:  #916 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release:', _coconut_match_args, _coconut_match_kwargs)  #916 (line in Coconut source)




@_coconut_tco  #924 (line in Coconut source)
def _with_viewport(name: T.Any, vp: Viewport, state: RenderState[T.Any]) -> RenderState[T.Any]:  #924 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(viewportMap=state.viewportMap | {name: vp})  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_viewport)  #924 (line in Coconut source)


_coconut_typevar_N_59 = _coconut.typing.TypeVar("_coconut_typevar_N_59", infer_variance=True)  #928 (line in Coconut source)

@_coconut_tco  #928 (line in Coconut source)
def viewport(name: _coconut_typevar_N_59, typ: ViewportType, p: Widget[_coconut_typevar_N_59]) -> Widget[_coconut_typevar_N_59]:  #928 (line in Coconut source)
    """
    viewport :: (Ord n, Show n) => n -> ViewportType -> Widget n -> Widget n
    -- shows part of a widget that may be larger than there's room for; it's
    --  scrolled by viewportScroll(name), or to show what's visible in it
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(  #934 (line in Coconut source)
        name, Widget(Greedy(), Greedy(), RenderM(lambda context, state: _draw_viewport(name, typ, p, context, state))))  #935 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewport)  #928 (line in Coconut source)


@_coconut_tco  #939 (line in Coconut source)
def _draw_viewport(  #939 (line in Coconut source)
    name: T.Any, typ: ViewportType, p: Widget[T.Any], context: Context[T.Any], state: RenderState[T.Any]  #940 (line in Coconut source)
    ) -> _Drawn:  #941 (line in Coconut source)
    if name in state.observedNames:  #942 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #943 (line in Coconut source)
            f"Error: while rendering the interface, the name {name!r} was seen more than once. "  #944 (line in Coconut source)
            + "Each of the viewports in an interface has to have a name of its own.")  #945 (line in Coconut source)
    v_renderer = fromMaybe(verticalScrollbarRenderer, context.ctxVScrollBarRenderer)  #947 (line in Coconut source)
    h_renderer = fromMaybe(horizontalScrollbarRenderer, context.ctxHScrollBarRenderer)  #948 (line in Coconut source)
    size = width, height = (  #949 (line in Coconut source)
        context.availWidth - (  #950 (line in Coconut source)
            v_renderer.scrollbarWidthAllocation if (isinstance)(context.ctxVScrollBarOrientation, Just) else 0),  #951 (line in Coconut source)
        context.availHeight - (  #953 (line in Coconut source)
            h_renderer.scrollbarHeightAllocation if (isinstance)(context.ctxHScrollBarOrientation, Just) else 0))  #954 (line in Coconut source)
    first = state.viewportMap.get(name, Viewport(0, 0, size, (0, 0)))._replace(vpSize=size)  #957 (line in Coconut source)
    _coconut_match_result_0: Widget[T.Any]  #958 (line in Coconut source)
    _coconut_case_match_to_0 = _release(typ, width, height, p)  #958 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #959 (line in Coconut source)
    if TYPE_CHECKING:  #959 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #959 (line in Coconut source)
        _coconut_match_set_name_free = _coconut_sentinel  #959 (line in Coconut source)
        free = _coconut_sentinel  #959 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #959 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #959 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #959 (line in Coconut source)
            _coconut_match_set_name_free = _coconut_match_temp_39[0]  #959 (line in Coconut source)
            _coconut_case_match_check_0 = True  #959 (line in Coconut source)
    if _coconut_case_match_check_0:  #959 (line in Coconut source)
        free = _coconut_match_set_name_free  #959 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #959 (line in Coconut source)
        _coconut_match_result_0 = free  #959 (line in Coconut source)
    else:  #960 (line in Coconut source)
        if TYPE_CHECKING:  #960 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #960 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #960 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #960 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #960 (line in Coconut source)
                _coconut_case_match_check_0 = True  #960 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #960 (line in Coconut source)
            _coconut_match_result_0 = error(f"tried to embed a widget that takes all the room there is in the viewport {name!r}, "  #960 (line in Coconut source)
                + "in a direction that it scrolls")  #961 (line in Coconut source)
        else:  #958 (line in Coconut source)
            if TYPE_CHECKING:  #958 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #958 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #958 (line in Coconut source)
                    _coconut.match_already_handled()  #958 (line in Coconut source)
                else:  #958 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #958 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #958 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #958 (line in Coconut source)
                raise _coconut_MatchError('released: Widget[T.Any] = match _release(typ, width, height, p):', _coconut_case_match_to_0)  #958 (line in Coconut source)

    released: Widget[T.Any] = _coconut_match_result_0  #958 (line in Coconut source)

    contents, drawn = released.render.run(  #962 (line in Coconut source)
        context, _with_viewport(name, first, state)._replace(observedNames=state.observedNames | {name}))  #963 (line in Coconut source)
    content_size = content_width, content_height = _image_size(contents)  #965 (line in Coconut source)
# (the last request to be made is the first in the list)
    requests = [request for n, request in reversed(state.rsScrollRequests) if n == name]  #967 (line in Coconut source)
    scrolled = reduce(_coconut_partial(_scrolled, typ, content_size), requests, first)  #968 (line in Coconut source)
    shown = reduce(_coconut_partial(_showing, typ), contents.visibilityRequests, scrolled)  #969 (line in Coconut source)
    vp = shown._replace(  #970 (line in Coconut source)
        vpTop=0 if content_height < height and not (isinstance)(typ, Horizontal) else shown.vpTop,  #971 (line in Coconut source)
        vpLeft=0 if content_width < width and not (isinstance)(typ, Vertical) else shown.vpLeft,  #972 (line in Coconut source)
        vpContentSize=content_size)  #973 (line in Coconut source)
    after = _with_viewport(name, vp, drawn)  #975 (line in Coconut source)
    part, final = fromMaybe(emptyWidget, _release(  #976 (line in Coconut source)
        typ, width, height, cropLeftBy(vp.vpLeft, cropTopBy(vp.vpTop, drawnAs(contents)))  #977 (line in Coconut source)
        )).render.run(context, after)  #978 (line in Coconut source)
    if not imageWidth(part.image) and not imageHeight(part.image):  #979 (line in Coconut source)
        blank = charFill(context.attr, " ", context.availWidth, context.availHeight)  #980 (line in Coconut source)
        return emptyResult._replace(image=blank), final  #981 (line in Coconut source)
    inside: Widget[T.Any] = Widget(Fixed(), Fixed(), RenderM(lambda c, s: (  #982 (line in Coconut source)
        _crop_result(c, _crop_layers(c, s, part._replace(visibilityRequests=()))), s)))  #983 (line in Coconut source)
    body = vLimit(height, hLimit(width, padBottom(Max(), padRight(Max(), inside))))  #985 (line in Coconut source)
    _coconut_case_match_to_1 = context.ctxHScrollBarOrientation  #986 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #987 (line in Coconut source)
    if TYPE_CHECKING:  #987 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #987 (line in Coconut source)
        _coconut_match_set_name_h_side = _coconut_sentinel  #987 (line in Coconut source)
        h_side = _coconut_sentinel  #987 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #987 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #987 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #987 (line in Coconut source)
            _coconut_match_set_name_h_side = _coconut_match_temp_41[0]  #987 (line in Coconut source)
            _coconut_case_match_check_1 = True  #987 (line in Coconut source)
    if _coconut_case_match_check_1:  #987 (line in Coconut source)
        h_side = _coconut_match_set_name_h_side  #987 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #987 (line in Coconut source)
        if TYPE_CHECKING:  #987 (line in Coconut source)
            try: assert _coconut.isinstance(context.ctxHScrollBarOrientation, Just)  #987 (line in Coconut source)
            finally: pass  #987 (line in Coconut source)
        h_bar = _h_scrollbar(h_renderer, h_side, name, context, vp)  #988 (line in Coconut source)
        with_h = vBox([h_bar, body] if h_side == OnTop() else [body, h_bar])  #989 (line in Coconut source)
    else:  #990 (line in Coconut source)
        if TYPE_CHECKING:  #990 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #990 (line in Coconut source)
            try: assert not _coconut.isinstance(context.ctxHScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #990 (line in Coconut source)
            finally: pass  #990 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #990 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #990 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #990 (line in Coconut source)
                _coconut_case_match_check_1 = True  #990 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #990 (line in Coconut source)
            if TYPE_CHECKING:  #990 (line in Coconut source)
                try: assert _coconut.isinstance(context.ctxHScrollBarOrientation, Nothing)  #990 (line in Coconut source)
                finally: pass  #990 (line in Coconut source)
            with_h = body  #990 (line in Coconut source)
        else:  #986 (line in Coconut source)
            if TYPE_CHECKING:  #986 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #986 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #986 (line in Coconut source)
                    _coconut.match_already_handled()  #986 (line in Coconut source)
                else:  #986 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #986 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #986 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #986 (line in Coconut source)
                raise _coconut_MatchError('with_h = match context.ctxHScrollBarOrientation:', _coconut_case_match_to_1)  #986 (line in Coconut source)

    _coconut_case_match_to_2 = context.ctxVScrollBarOrientation  #991 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #992 (line in Coconut source)
    if TYPE_CHECKING:  #992 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #992 (line in Coconut source)
        _coconut_match_set_name_v_side = _coconut_sentinel  #992 (line in Coconut source)
        v_side = _coconut_sentinel  #992 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #992 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #992 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #992 (line in Coconut source)
            _coconut_match_set_name_v_side = _coconut_match_temp_43[0]  #992 (line in Coconut source)
            _coconut_case_match_check_2 = True  #992 (line in Coconut source)
    if _coconut_case_match_check_2:  #992 (line in Coconut source)
        v_side = _coconut_match_set_name_v_side  #992 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #992 (line in Coconut source)
        if TYPE_CHECKING:  #992 (line in Coconut source)
            try: assert _coconut.isinstance(context.ctxVScrollBarOrientation, Just)  #992 (line in Coconut source)
            finally: pass  #992 (line in Coconut source)
        v_bar = _v_scrollbar(v_renderer, v_side, name, context, vp)  #993 (line in Coconut source)
        with_both = hBox([v_bar, with_h] if v_side == OnLeft() else [with_h, v_bar])  #994 (line in Coconut source)
    else:  #995 (line in Coconut source)
        if TYPE_CHECKING:  #995 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #995 (line in Coconut source)
            try: assert not _coconut.isinstance(context.ctxVScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #995 (line in Coconut source)
            finally: pass  #995 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #995 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #995 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #995 (line in Coconut source)
                _coconut_case_match_check_2 = True  #995 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #995 (line in Coconut source)
            if TYPE_CHECKING:  #995 (line in Coconut source)
                try: assert _coconut.isinstance(context.ctxVScrollBarOrientation, Nothing)  #995 (line in Coconut source)
                finally: pass  #995 (line in Coconut source)
            with_both = with_h  #995 (line in Coconut source)
        else:  #991 (line in Coconut source)
            if TYPE_CHECKING:  #991 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #991 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #991 (line in Coconut source)
                    _coconut.match_already_handled()  #991 (line in Coconut source)
                else:  #991 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #991 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #991 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #991 (line in Coconut source)
                raise _coconut_MatchError('with_both = match context.ctxVScrollBarOrientation:', _coconut_case_match_to_2)  #991 (line in Coconut source)

    return _coconut_tail_call_of(with_both.render.run)(context, final)  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_viewport)  #939 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def _part(name: T.Any, make: Maybe[T.Any], element: ClickableScrollbarElement, p: Widget[T.Any]) -> Widget[T.Any]:  #999 (line in Coconut source)
    """Part of a scroll bar, which can be clicked on if it has a name."""  #1000 (line in Coconut source)
    _coconut_case_match_to_3 = make  #1001 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #1002 (line in Coconut source)
    if TYPE_CHECKING:  #1002 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #1002 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #1002 (line in Coconut source)
        func = _coconut_sentinel  #1002 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #1002 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1002 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #1002 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_45[0]  #1002 (line in Coconut source)
            _coconut_case_match_check_3 = True  #1002 (line in Coconut source)
    if _coconut_case_match_check_3:  #1002 (line in Coconut source)
        func = _coconut_match_set_name_func  #1002 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #1002 (line in Coconut source)
        return _coconut_tail_call_of(clickable)(func(element, name), p)  #1002 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #1003 (line in Coconut source)
        if TYPE_CHECKING:  #1003 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1003 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #1003 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1003 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #1003 (line in Coconut source)
                _coconut_case_match_check_3 = True  #1003 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #1003 (line in Coconut source)
            return p  #1003 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #1001 (line in Coconut source)
        if TYPE_CHECKING:  #1001 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1001 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1001 (line in Coconut source)
                _coconut.match_already_handled()  #1001 (line in Coconut source)
            else:  #1001 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #1001 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #1001 (line in Coconut source)

    raise _coconut_MatchError('match make:', _coconut_case_match_to_3)  #1001 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #999 (line in Coconut source)


@_coconut_tco  #1006 (line in Coconut source)
def _v_scrollbar(  #1006 (line in Coconut source)
    renderer: VScrollbarRenderer[T.Any],  #1007 (line in Coconut source)
    side: VScrollBarOrientation,  #1008 (line in Coconut source)
    name: T.Any,  #1009 (line in Coconut source)
    context: Context[T.Any],  #1010 (line in Coconut source)
    vp: Viewport  #1011 (line in Coconut source)
    ) -> Widget[T.Any]:  #1012 (line in Coconut source)
    """verticalScrollbar"""  #1013 (line in Coconut source)
    return _coconut_tail_call_of(hLimit)(renderer.scrollbarWidthAllocation, (padRight if side == OnLeft() else padLeft)(Max(), _scrollbar(  #1014 (line in Coconut source)
        _down,  #1015 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxVScrollBarClickableConstr), (  #1016 (line in Coconut source)
            renderer.renderVScrollbarHandleBefore, renderer.renderVScrollbarHandleAfter  #1018 (line in Coconut source)
        ) if context.ctxVScrollBarShowHandles else None,  #1019 (line in Coconut source)
        renderer.renderVScrollbar,  #1020 (line in Coconut source)
        renderer.renderVScrollbarTrough,  #1021 (line in Coconut source)
        vp.vpSize[1],  #1022 (line in Coconut source)
        vp.vpTop,  #1023 (line in Coconut source)
        vp.vpContentSize[1])))  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v_scrollbar)  #1006 (line in Coconut source)


@_coconut_tco  #1028 (line in Coconut source)
def _h_scrollbar(  #1028 (line in Coconut source)
    renderer: HScrollbarRenderer[T.Any],  #1029 (line in Coconut source)
    side: HScrollBarOrientation,  #1030 (line in Coconut source)
    name: T.Any,  #1031 (line in Coconut source)
    context: Context[T.Any],  #1032 (line in Coconut source)
    vp: Viewport  #1033 (line in Coconut source)
    ) -> Widget[T.Any]:  #1034 (line in Coconut source)
    """horizontalScrollbar"""  #1035 (line in Coconut source)
    return _coconut_tail_call_of(vLimit)(renderer.scrollbarHeightAllocation, (padBottom if side == OnTop() else padTop)(Max(), _scrollbar(  #1036 (line in Coconut source)
        _right,  #1037 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxHScrollBarClickableConstr), (  #1038 (line in Coconut source)
            renderer.renderHScrollbarHandleBefore, renderer.renderHScrollbarHandleAfter  #1040 (line in Coconut source)
        ) if context.ctxHScrollBarShowHandles else None,  #1041 (line in Coconut source)
        renderer.renderHScrollbar,  #1042 (line in Coconut source)
        renderer.renderHScrollbarTrough,  #1043 (line in Coconut source)
        vp.vpSize[0],  #1044 (line in Coconut source)
        vp.vpLeft,  #1045 (line in Coconut source)
        vp.vpContentSize[0])))  #1046 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_h_scrollbar)  #1028 (line in Coconut source)


@_coconut_tco  #1050 (line in Coconut source)
def _scrollbar(  #1050 (line in Coconut source)
    way: _Direction,  #1051 (line in Coconut source)
    part: T.Any,  #1052 (line in Coconut source)
    handles: _coconut.typing.Optional[(_coconut.typing.Tuple[Widget[T.Any], Widget[T.Any]])],  #1053 (line in Coconut source)
    bar: Widget[T.Any],  #1054 (line in Coconut source)
    trough: Widget[T.Any],  #1055 (line in Coconut source)
    size: int,  #1056 (line in Coconut source)
    offset: int,  #1057 (line in Coconut source)
    content: int,  #1058 (line in Coconut source)
    ) -> Widget[T.Any]:  #1059 (line in Coconut source)
    @_coconut_tco  #1060 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #1060 (line in Coconut source)
        length = way.available(context)  #1061 (line in Coconut source)
        bar_size = min(length, max(1, round(size / content * length)))  #1062 (line in Coconut source)
        start = (  #1063 (line in Coconut source)
            0 if offset == 0  #1064 (line in Coconut source)
            else length - bar_size if offset == content - size  #1065 (line in Coconut source)
            else min(length - bar_size - 1, max(1, round(length * offset / content))))  #1066 (line in Coconut source)
        whole = way.limit(length, trough) if bar_size == length else _box(way, [  #1068 (line in Coconut source)
            part(SBTroughBefore(), withDefAttr(scrollbarTroughAttr, way.limit(start, trough))),  #1069 (line in Coconut source)
            part(SBBar(), withDefAttr(scrollbarAttr, way.limit(bar_size, bar))),  #1070 (line in Coconut source)
            part(SBTroughAfter(), withDefAttr(scrollbarTroughAttr, way.limit(length - start - bar_size, trough)))])  #1071 (line in Coconut source)
        return _coconut_tail_call_of(whole.render.run)(context, state)  #1073 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1060 (line in Coconut source)


    sizes = (Fixed(), Greedy()) if way is _down else (Greedy(), Fixed())  #1075 (line in Coconut source)
    body = way.limit(size, trough) if content == 0 else Widget(*sizes, RenderM(draw))  #1076 (line in Coconut source)
    if handles is None:  #1077 (line in Coconut source)
        return body  #1078 (line in Coconut source)
    before, after = handles  #1079 (line in Coconut source)
    return _coconut_tail_call_of(_box)(way, [  #1080 (line in Coconut source)
        way.limit(1, part(SBHandleBefore(), withDefAttr(scrollbarHandleAttr, before))),  #1081 (line in Coconut source)
        body,  #1082 (line in Coconut source)
        way.limit(1, part(SBHandleAfter(), withDefAttr(scrollbarHandleAttr, after)))])  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrollbar)  #1050 (line in Coconut source)


_coconut_typevar_N_60 = _coconut.typing.TypeVar("_coconut_typevar_N_60", infer_variance=True)  #1087 (line in Coconut source)

@_coconut_tco  #1087 (line in Coconut source)
def unsafeLookupViewport(name: _coconut_typevar_N_60) -> RenderM[_coconut_typevar_N_60, Maybe[Viewport]]:  #1087 (line in Coconut source)
    """
    unsafeLookupViewport :: Ord n => n -> RenderM n (Maybe Viewport)
    -- as it was in the last frame, unless it's been drawn already in this one
    """  #1091 (line in Coconut source)
    return _coconut_tail_call_of(getsRenderState)(lambda state: Just(state.viewportMap[name]) if name in state.viewportMap else nothing)  #1092 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLookupViewport)  #1087 (line in Coconut source)


__all__ = [  #1095 (line in Coconut source)
    "drawnAs",  #1096 (line in Coconut source)
    "textWidth",  #1097 (line in Coconut source)
    "raw",  #1098 (line in Coconut source)
    "emptyWidget",  #1099 (line in Coconut source)
    "txt",  #1100 (line in Coconut source)
    "str_",  #1101 (line in Coconut source)
    "char",  #1102 (line in Coconut source)
    "txtWrap",  #1103 (line in Coconut source)
    "txtWrapWith",  #1104 (line in Coconut source)
    "strWrap",  #1105 (line in Coconut source)
    "strWrapWith",  #1106 (line in Coconut source)
    "fill",  #1107 (line in Coconut source)
    "hyperlink",  #1108 (line in Coconut source)
    "withBorderStyle",  #1109 (line in Coconut source)
    "joinBorders",  #1110 (line in Coconut source)
    "separateBorders",  #1111 (line in Coconut source)
    "freezeBorders",  #1112 (line in Coconut source)
    "withAttr",  #1113 (line in Coconut source)
    "updateAttrMap",  #1114 (line in Coconut source)
    "modifyDefAttr",  #1115 (line in Coconut source)
    "withDefAttr",  #1116 (line in Coconut source)
    "forceAttr",  #1117 (line in Coconut source)
    "forceAttrAllowStyle",  #1118 (line in Coconut source)
    "overrideAttr",  #1119 (line in Coconut source)
    "hLimit",  #1120 (line in Coconut source)
    "vLimit",  #1121 (line in Coconut source)
    "hLimitPercent",  #1122 (line in Coconut source)
    "vLimitPercent",  #1123 (line in Coconut source)
    "setAvailableSize",  #1124 (line in Coconut source)
    "hRelease",  #1125 (line in Coconut source)
    "vRelease",  #1126 (line in Coconut source)
    "vBox",  #1127 (line in Coconut source)
    "hBox",  #1128 (line in Coconut source)
    "Padding",  #1129 (line in Coconut source)
    "padLeft",  #1130 (line in Coconut source)
    "padRight",  #1131 (line in Coconut source)
    "padTop",  #1132 (line in Coconut source)
    "padBottom",  #1133 (line in Coconut source)
    "padLeftRight",  #1134 (line in Coconut source)
    "padTopBottom",  #1135 (line in Coconut source)
    "padAll",  #1136 (line in Coconut source)
    "translateLayer",  #1137 (line in Coconut source)
    "clampLayerToScreen",  #1138 (line in Coconut source)
    "layerRelativeTo",  #1139 (line in Coconut source)
    "above",  #1140 (line in Coconut source)
    "cropLeftBy",  #1141 (line in Coconut source)
    "cropTopBy",  #1142 (line in Coconut source)
    "cropRightBy",  #1143 (line in Coconut source)
    "cropBottomBy",  #1144 (line in Coconut source)
    "cropLeftTo",  #1145 (line in Coconut source)
    "cropRightTo",  #1146 (line in Coconut source)
    "cropTopTo",  #1147 (line in Coconut source)
    "cropBottomTo",  #1148 (line in Coconut source)
    "reportExtent",  #1149 (line in Coconut source)
    "clickable",  #1150 (line in Coconut source)
    "showCursor",  #1151 (line in Coconut source)
    "putCursor",  #1152 (line in Coconut source)
    "visible",  #1153 (line in Coconut source)
    "visibleRegion",  #1154 (line in Coconut source)
    "cached",  #1155 (line in Coconut source)
    "withVScrollBars",  #1156 (line in Coconut source)
    "withHScrollBars",  #1157 (line in Coconut source)
    "withVScrollBarHandles",  #1158 (line in Coconut source)
    "withHScrollBarHandles",  #1159 (line in Coconut source)
    "withVScrollBarRenderer",  #1160 (line in Coconut source)
    "withHScrollBarRenderer",  #1161 (line in Coconut source)
    "withClickableVScrollBars",  #1162 (line in Coconut source)
    "withClickableHScrollBars",  #1163 (line in Coconut source)
    "verticalScrollbarRenderer",  #1164 (line in Coconut source)
    "horizontalScrollbarRenderer",  #1165 (line in Coconut source)
    "scrollbarAttr",  #1166 (line in Coconut source)
    "scrollbarTroughAttr",  #1167 (line in Coconut source)
    "scrollbarHandleAttr",  #1168 (line in Coconut source)
    "viewport",  #1169 (line in Coconut source)
    "unsafeLookupViewport", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U3d_U3e",  #1170 (line in Coconut source)
    "Pad",  #1173 (line in Coconut source)
    "Max"]  #1174 (line in Coconut source)
