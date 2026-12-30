#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95ea86a4

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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

@_coconut_tco  #117 (line in Coconut source)
def _like(p: Widget[_coconut_typevar_N_0], draw: _coconut.typing.Callable[[Context[_coconut_typevar_N_0], RenderState[_coconut_typevar_N_0]], _Drawn]) -> Widget[_coconut_typevar_N_0]:  #116 (line in Coconut source)
    """Something of the same sizes as a widget."""  #117 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, RenderM(draw))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #116 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _within(change: _coconut.typing.Callable[[Context[_coconut_typevar_N_1]], Context[_coconut_typevar_N_1]], p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #121 (line in Coconut source)
    """A widget, drawn in another context."""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: p.render.run(change(context), state))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #121 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def _after(change: _coconut.typing.Callable[[Result[_coconut_typevar_N_2]], Result[_coconut_typevar_N_2]], p: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #126 (line in Coconut source)
    """A widget, with something done to what it was drawn as."""  #127 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, p.render.__fmap__(change))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #126 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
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
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
    else:  #155 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #155 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #155 (line in Coconut source)
                used = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #155 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
            _coconut_match_set_name_used = _coconut_match_temp_0[1]  #155 (line in Coconut source)
            if _coconut_match_kwargs:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
            used = _coconut_match_set_name_used  #155 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #155 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, used))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
            return used <= width  #157 (line in Coconut source)

    if text.isascii() and text.isprintable():  #155 (line in Coconut source)
        return text[:width]  #155 (line in Coconut source)
    return _coconut_tail_call_of(("".join))(  #159 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #158 (line in Coconut source)
        (takewhile)((((lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #157 (line in Coconut source)
        zip(text, scan((_coconut.operator.add), map(safeWcwidth, text))))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_columns)  #153 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #163 (line in Coconut source)
    return text.split("\n")[  #163 (line in Coconut source)
        :None if text and not text.endswith("\n") else -1]  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _block(attr: Attr, lines: T.List[str]) -> Image:  #168 (line in Coconut source)
    """Lines, padded to the width of the longest."""  #169 (line in Coconut source)
    widths = [textWidth(line) for line in lines]  #170 (line in Coconut source)
    longest = max(widths, default=0)  #171 (line in Coconut source)
    return _coconut_tail_call_of(vertCat)([  #172 (line in Coconut source)
            string(attr, line + " " * (longest - width))  #174 (line in Coconut source)
            for line, width in zip(lines, widths)])  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #168 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def raw(image: Image) -> Widget[T.Any]:  #180 (line in Coconut source)
    """raw :: Image -> Widget n -- an image from vty"""  #181 (line in Coconut source)
    return _coconut_tail_call_of(drawnAs)(emptyResult._replace(image=image))  #182 (line in Coconut source)


#: emptyWidget :: Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #180 (line in Coconut source)


emptyWidget: Widget[T.Any] = raw(emptyImage)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def txt(text: str) -> Widget[T.Any]:  #189 (line in Coconut source)
    """
    txt :: Text -> Widget n
    -- lines of text, as wide as the longest; tabs should be replaced first
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: _block(  #194 (line in Coconut source)
        context.attr, [  #195 (line in Coconut source)
            _take_columns(context.availWidth, line) or " "  #197 (line in Coconut source)
            for line in _lines(text)[:max(0, context.availHeight)]]))  #198 (line in Coconut source)


#: str :: String -> Widget n -- the same as txt here (without the underscore, it would hide Python's str)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txt)  #189 (line in Coconut source)


str_ = txt  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def char(c: str) -> Widget[T.Any]:  #207 (line in Coconut source)
    """char :: Char -> Widget n"""  #208 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: string(context.attr, c))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def txtWrap(text: str) -> Widget[T.Any]:  #212 (line in Coconut source)
    """txtWrap :: Text -> Widget n -- with its lines broken to fit"""  #213 (line in Coconut source)
    return _coconut_tail_call_of(txtWrapWith)(defaultWrapSettings, text)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrap)  #212 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def txtWrapWith(settings: WrapSettings, text: str) -> Widget[T.Any]:  #217 (line in Coconut source)
    """txtWrapWith :: WrapSettings -> Text -> Widget n"""  #218 (line in Coconut source)

    @_coconut_tco  #220 (line in Coconut source)
    def draw(context: Context[T.Any]) -> Image:  #220 (line in Coconut source)
        block = _block(  #221 (line in Coconut source)
            context.attr, [  #222 (line in Coconut source)
                line or " "  #224 (line in Coconut source)
                for line in wrapTextToLines(settings, context.availWidth, text)])  #225 (line in Coconut source)
        padding = charFill(  #228 (line in Coconut source)
            context.attr, " ", context.availWidth - imageWidth(block), imageHeight(block))  #229 (line in Coconut source)
        return _coconut_tail_call_of(horizCat)([block, padding])  #231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "Image": lambda: Image})  #220 (line in Coconut source)


    return _coconut_tail_call_of(_picture)(Greedy(), Fixed(), draw)  #233 (line in Coconut source)


#: strWrap, strWrapWith :: String -> Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrapWith)  #217 (line in Coconut source)


strWrap = txtWrap  #237 (line in Coconut source)
strWrapWith = txtWrapWith  #238 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def fill(c: str) -> Widget[T.Any]:  #241 (line in Coconut source)
    """fill :: Char -> Widget n -- all the room that there is"""  #242 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(  #243 (line in Coconut source)
        Greedy(),  #244 (line in Coconut source)
        Greedy(),  #245 (line in Coconut source)
        lambda context: charFill(context.attr, c, context.availWidth, context.availHeight))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #241 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def hyperlink(url: str, p: Widget[_coconut_typevar_N_4]) -> Widget[_coconut_typevar_N_4]:  #250 (line in Coconut source)
    """hyperlink :: Text -> Widget n -> Widget n -- if the terminal can, with setMode(output, Hyperlink(), True)"""  #251 (line in Coconut source)
    return _coconut_tail_call_of(_within)(  #252 (line in Coconut source)
        lambda context: context._replace(  #253 (line in Coconut source)
            ctxAttrMap=setDefaultAttr((withURL)(context.attr, url), context.ctxAttrMap)),  #254 (line in Coconut source)
        p)  #256 (line in Coconut source)


# How things look:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #250 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def withBorderStyle(borders: BorderStyle, p: Widget[_coconut_typevar_N_5]) -> Widget[_coconut_typevar_N_5]:  #263 (line in Coconut source)
    """withBorderStyle :: BorderStyle -> Widget n -> Widget n -- for the borders in it"""  #264 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxBorderStyle=borders), p)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBorderStyle)  #263 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def joinBorders(p: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #268 (line in Coconut source)
    """joinBorders :: Widget n -> Widget n -- the borders in it that touch become one"""  #269 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=True), p)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBorders)  #268 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def separateBorders(p: Widget[_coconut_typevar_N_7]) -> Widget[_coconut_typevar_N_7]:  #273 (line in Coconut source)
    """separateBorders :: Widget n -> Widget n -- the borders in it don't join"""  #274 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxDynBorders=False), p)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separateBorders)  #273 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def freezeBorders(p: Widget[_coconut_typevar_N_8]) -> Widget[_coconut_typevar_N_8]:  #278 (line in Coconut source)
    """freezeBorders :: Widget n -> Widget n -- the borders in it don't join those outside"""  #279 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(borders=clear(result.borders)), p)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeBorders)  #278 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def withAttr(name: AttrName, p: Widget[_coconut_typevar_N_9]) -> Widget[_coconut_typevar_N_9]:  #283 (line in Coconut source)
    """withAttr :: AttrName -> Widget n -> Widget n -- text in it looks as the name says, if it has no name of its own"""  #284 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrName=name), p)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttr)  #283 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def updateAttrMap(func: _coconut.typing.Callable[[AttrMap], AttrMap], p: Widget[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #288 (line in Coconut source)
    """updateAttrMap :: (AttrMap -> AttrMap) -> Widget n -> Widget n"""  #289 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrMap=func(context.ctxAttrMap)), p)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAttrMap)  #288 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def modifyDefAttr(func: _coconut.typing.Callable[[Attr], Attr], p: Widget[_coconut_typevar_N_11]) -> Widget[_coconut_typevar_N_11]:  #293 (line in Coconut source)
    """modifyDefAttr :: (Attr -> Attr) -> Widget n -> Widget n"""  #294 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(func(getDefaultAttr(attrs)), attrs), p)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDefAttr)  #293 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def withDefAttr(name: AttrName, p: Widget[_coconut_typevar_N_12]) -> Widget[_coconut_typevar_N_12]:  #298 (line in Coconut source)
    """withDefAttr :: AttrName -> Widget n -> Widget n -- the default for everything in it"""  #299 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(attrMapLookup(name, attrs), attrs), p)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefAttr)  #298 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def forceAttr(name: AttrName, p: Widget[_coconut_typevar_N_13]) -> Widget[_coconut_typevar_N_13]:  #303 (line in Coconut source)
    """forceAttr :: AttrName -> Widget n -> Widget n -- everything in it, whatever it says"""  #304 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMap(attrMapLookup(name, attrs)), p)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttr)  #303 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def forceAttrAllowStyle(name: AttrName, p: Widget[_coconut_typevar_N_14]) -> Widget[_coconut_typevar_N_14]:  #308 (line in Coconut source)
    """forceAttrAllowStyle :: AttrName -> Widget n -> Widget n -- everything but its styles"""  #309 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMapAllowStyle(attrMapLookup(name, attrs), attrs), p)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrAllowStyle)  #308 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def overrideAttr(target: AttrName, from_: AttrName, p: Widget[_coconut_typevar_N_15]) -> Widget[_coconut_typevar_N_15]:  #313 (line in Coconut source)
    """overrideAttr :: AttrName -> AttrName -> Widget n -> Widget n -- the first looks as the second does"""  #314 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(_coconut_partial(mapAttrName, from_, target), p)  #315 (line in Coconut source)


# Limits:


#: How large something can be if nothing limits it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(overrideAttr)  #313 (line in Coconut source)


_unrestricted = 100000  #322 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def hLimit(width: int, p: Widget[_coconut_typevar_N_16]) -> Widget[_coconut_typevar_N_16]:  #325 (line in Coconut source)
    """hLimit :: Int -> Widget n -> Widget n -- no wider than this, which makes it Fixed"""  #326 (line in Coconut source)
    if width <= 0:  #327 (line in Coconut source)
        return emptyWidget  #327 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #327 (line in Coconut source)
        lambda context: context._replace(availWidth=min(width, context.availWidth)),  #328 (line in Coconut source)
        cropToContext(p)  #329 (line in Coconut source)
        ).render)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimit)  #325 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def vLimit(height: int, p: Widget[_coconut_typevar_N_17]) -> Widget[_coconut_typevar_N_17]:  #333 (line in Coconut source)
    """vLimit :: Int -> Widget n -> Widget n -- no taller than this"""  #334 (line in Coconut source)
    if height <= 0:  #335 (line in Coconut source)
        return emptyWidget  #335 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #335 (line in Coconut source)
        lambda context: context._replace(availHeight=min(height, context.availHeight)),  #336 (line in Coconut source)
        cropToContext(p)  #337 (line in Coconut source)
        ).render)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimit)  #333 (line in Coconut source)


def _percent(percent: int, available: int) -> int:  #341 (line in Coconut source)
    return min(  #341 (line in Coconut source)
        available, round(available * clamp(0, 100, percent) / 100))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #341 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def hLimitPercent(percent: int, p: Widget[_coconut_typevar_N_18]) -> Widget[_coconut_typevar_N_18]:  #346 (line in Coconut source)
    """hLimitPercent :: Int -> Widget n -> Widget n"""  #347 (line in Coconut source)
    if percent <= 0:  #348 (line in Coconut source)
        return emptyWidget  #348 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #348 (line in Coconut source)
        lambda context: context._replace(availWidth=_percent(percent, context.availWidth)),  #349 (line in Coconut source)
        cropToContext(p)  #350 (line in Coconut source)
        ).render)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimitPercent)  #346 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def vLimitPercent(percent: int, p: Widget[_coconut_typevar_N_19]) -> Widget[_coconut_typevar_N_19]:  #354 (line in Coconut source)
    """vLimitPercent :: Int -> Widget n -> Widget n"""  #355 (line in Coconut source)
    if percent <= 0:  #356 (line in Coconut source)
        return emptyWidget  #356 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #356 (line in Coconut source)
        lambda context: context._replace(availHeight=_percent(percent, context.availHeight)),  #357 (line in Coconut source)
        cropToContext(p)  #358 (line in Coconut source)
        ).render)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimitPercent)  #354 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def setAvailableSize(size: (_coconut.typing.Tuple[int, int]), p: Widget[_coconut_typevar_N_20]) -> Widget[_coconut_typevar_N_20]:  #362 (line in Coconut source)
    """setAvailableSize :: (Int, Int) -> Widget n -> Widget n -- even if it's more than there is"""  #363 (line in Coconut source)
    if min(size) <= 0:  #364 (line in Coconut source)
        return emptyWidget  #364 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), _within(  #364 (line in Coconut source)
        lambda context: context._replace(availWidth=size[0], availHeight=size[1]),  #365 (line in Coconut source)
        cropToContext(p)  #366 (line in Coconut source)
        ).render)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAvailableSize)  #362 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def hRelease(p: Widget[_coconut_typevar_N_21]) -> Maybe[Widget[_coconut_typevar_N_21]]:  #370 (line in Coconut source)
    """hRelease :: Widget n -> Maybe (Widget n) -- as wide as it needs, if it isn't Greedy"""  #371 (line in Coconut source)
    if (isinstance)(p.hSize, Fixed):  #374 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(Greedy(), p.vSize, _within(  #372 (line in Coconut source)
            lambda context: context._replace(availWidth=_unrestricted), p  #373 (line in Coconut source)
            ).render))  #374 (line in Coconut source)
    return nothing  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRelease)  #370 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def vRelease(p: Widget[_coconut_typevar_N_22]) -> Maybe[Widget[_coconut_typevar_N_22]]:  #377 (line in Coconut source)
    """vRelease :: Widget n -> Maybe (Widget n)"""  #378 (line in Coconut source)
    if (isinstance)(p.vSize, Fixed):  #381 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(p.hSize, Greedy(), _within(  #379 (line in Coconut source)
            lambda context: context._replace(availHeight=_unrestricted), p  #380 (line in Coconut source)
            ).render))  #381 (line in Coconut source)
    return nothing  #381 (line in Coconut source)


# Rows and columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vRelease)  #377 (line in Coconut source)


class _Direction(_coconut.NamedTuple("_Direction", [("limit", 'T.Any'), ("size", '_coconut.typing.Callable[[Widget[T.Any]], Size]'), ("available", '_coconut.typing.Callable[[Context[T.Any]], int]'), ("along", '_coconut.typing.Callable[[Image], int]'), ("across", '_coconut.typing.Callable[[Image], int]'), ("join", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("joinAcross", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("pad", '_coconut.typing.Callable[[Attr, int, Image], Image]'), ("place", '_coconut.typing.Callable[[int, int], Location]'), ("before", 'str'), ("after", 'str'), ("cutBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("lookAcross", '_coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]'), ("insertAcross", 'T.Any')])):  #387 (line in Coconut source)
    """
    What's different between a row and a column: along is the way that things
    are put together; the cuts keep, of an image, what's before a place, or
    what's after it.
    """  #410 (line in Coconut source)


    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross')  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        limit: T.Any  #387 (line in Coconut source)
        size: _coconut.typing.Callable[[Widget[T.Any]], Size]  #387 (line in Coconut source)
        available: _coconut.typing.Callable[[Context[T.Any]], int]  #387 (line in Coconut source)
        along: _coconut.typing.Callable[[Image], int]  #387 (line in Coconut source)
        across: _coconut.typing.Callable[[Image], int]  #387 (line in Coconut source)
        join: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #387 (line in Coconut source)
        joinAcross: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #387 (line in Coconut source)
        pad: _coconut.typing.Callable[[Attr, int, Image], Image]  #387 (line in Coconut source)
        place: _coconut.typing.Callable[[int, int], Location]  #387 (line in Coconut source)
        before: str  #387 (line in Coconut source)
        after: str  #387 (line in Coconut source)
        cutBefore: _coconut.typing.Callable[[int, Image], Image]  #387 (line in Coconut source)
        cutAfter: _coconut.typing.Callable[[int, Image], Image]  #387 (line in Coconut source)
        cutAcrossBefore: _coconut.typing.Callable[[int, Image], Image]  #387 (line in Coconut source)
        cutAcrossAfter: _coconut.typing.Callable[[int, Image], Image]  #387 (line in Coconut source)
        lookAcross: _coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]  #387 (line in Coconut source)
        insertAcross: T.Any  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, size, available, along, across, join, joinAcross, pad, place, before, after, cutBefore, cutAfter, cutAcrossBefore, cutAcrossAfter, lookAcross, insertAcross,) = _coconut.data_field_getters(17)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross'))  #387 (line in Coconut source)

_down = _Direction(  #413 (line in Coconut source)
    limit=vLimit,  #414 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.vSize) if TYPE_CHECKING else _coconut.operator.attrgetter("vSize")),  #415 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availHeight) if TYPE_CHECKING else _coconut.operator.attrgetter("availHeight")),  #416 (line in Coconut source)
    along=imageHeight,  #417 (line in Coconut source)
    across=imageWidth,  #418 (line in Coconut source)
    join=vertCat,  #419 (line in Coconut source)
    joinAcross=horizCat,  #420 (line in Coconut source)
    pad=lambda attr, by, image: horizCat(  #421 (line in Coconut source)
        [image, charFill(attr, " ", by, imageHeight(image))]),  #422 (line in Coconut source)
    place=lambda along, across: Location(across, along),  #424 (line in Coconut source)
    before="eTop",  #425 (line in Coconut source)
    after="eBottom",  #426 (line in Coconut source)
    cutBefore=cropBottom,  #427 (line in Coconut source)
    cutAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #428 (line in Coconut source)
    cutAcrossBefore=cropRight,  #429 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #430 (line in Coconut source)
    lookAcross=lookupRow,  #431 (line in Coconut source)
    insertAcross=insertH)  #432 (line in Coconut source)

_right = _Direction(  #435 (line in Coconut source)
    limit=hLimit,  #436 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.hSize) if TYPE_CHECKING else _coconut.operator.attrgetter("hSize")),  #437 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("availWidth")),  #438 (line in Coconut source)
    along=imageWidth,  #439 (line in Coconut source)
    across=imageHeight,  #440 (line in Coconut source)
    join=horizCat,  #441 (line in Coconut source)
    joinAcross=vertCat,  #442 (line in Coconut source)
    pad=lambda attr, by, image: vertCat(  #443 (line in Coconut source)
        [image, charFill(attr, " ", imageWidth(image), by)]),  #444 (line in Coconut source)
    place=lambda along, across: Location(along, across),  #446 (line in Coconut source)
    before="eLeft",  #447 (line in Coconut source)
    after="eRight",  #448 (line in Coconut source)
    cutBefore=cropRight,  #449 (line in Coconut source)
    cutAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #450 (line in Coconut source)
    cutAcrossBefore=cropBottom,  #451 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #452 (line in Coconut source)
    lookAcross=lookupCol,  #453 (line in Coconut source)
    insertAcross=insertV)  #454 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def vBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_23]]) -> Widget[_coconut_typevar_N_23]:  #458 (line in Coconut source)
    """vBox :: [Widget n] -> Widget n -- a column, which is faster than many <=>"""  #459 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_down, list(widgets))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vBox)  #458 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def hBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_24]]) -> Widget[_coconut_typevar_N_24]:  #463 (line in Coconut source)
    """hBox :: [Widget n] -> Widget n -- a row, which is faster than many <+>"""  #464 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_right, list(widgets))  #465 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(hBox)  #463 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(left: Widget[T.Any], right: Widget[T.Any]) -> Widget[T.Any]:  #472 (line in Coconut source)
    """(<+>) :: Widget n -> Widget n -> Widget n -- side by side"""  #473 (line in Coconut source)
    return _coconut_tail_call_of(hBox)([left, right])  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #472 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _coconut_op_U3c_U3d_U3e(top: Widget[T.Any], bottom: Widget[T.Any]) -> Widget[T.Any]:  #477 (line in Coconut source)
    """(<=>) :: Widget n -> Widget n -> Widget n -- one above the other"""  #478 (line in Coconut source)
    return _coconut_tail_call_of(vBox)([top, bottom])  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U3e)  #477 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _largest(sizes: _coconut.typing.Iterable[Size]) -> Size:  #482 (line in Coconut source)
    if any(((isinstance)(s, Greedy) for s in sizes)):  #483 (line in Coconut source)
        return _coconut_tail_call_of(Greedy)()  #483 (line in Coconut source)
    return _coconut_tail_call_of(Fixed)()  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_largest)  #482 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    def _box(way: _Direction, widgets: T.List[Widget[T.Any]]) -> Widget[T.Any]:  #487 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((widgets,)))  #489 (line in Coconut source)
        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 0:  #489 (line in Coconut source)
            return emptyWidget  #489 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((widgets,)))  #490 (line in Coconut source)
        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 1:  #490 (line in Coconut source)
            p = widgets[0]  # pyright: ignore[reportGeneralTypeIssues]  #490 (line in Coconut source)
            return p  #490 (line in Coconut source)
        return Widget(  #491 (line in Coconut source)
            _largest((w.hSize for w in widgets)),  #492 (line in Coconut source)
            _largest((w.vSize for w in widgets)),  #493 (line in Coconut source)
            RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #494 (line in Coconut source)


else:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    @_coconut_match_params('0 way, widgets', {"way": '_Direction', "widgets": 'T.List[Widget[T.Any]]', "return": 'Widget[T.Any]'})  #487 (line in Coconut source)
    def _box(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        if not _coconut_match_check_0:  #489 (line in Coconut source)
            if _coconut_match_args_len == 2:  #489 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #489 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_0 = True  #489 (line in Coconut source)
            if _coconut_match_check_0:  #489 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #489 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #489 (line in Coconut source)

                return emptyWidget  #489 (line in Coconut source)

        if not _coconut_match_check_0:  #490 (line in Coconut source)
            if _coconut_match_args_len == 2:  #490 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #490 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #490 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2[0]  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_0 = True  #490 (line in Coconut source)
            if _coconut_match_check_0:  #490 (line in Coconut source)
                p = _coconut_match_set_name_p  #490 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #490 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [p])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)

                return p  #490 (line in Coconut source)

        if not _coconut_match_check_0:  #491 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("widgets" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #491 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("widgets")  #491 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_3  #491 (line in Coconut source)
                _coconut_match_set_name_widgets = _coconut_match_temp_4  #491 (line in Coconut source)
                if not _coconut_match_kwargs:  #491 (line in Coconut source)
                    _coconut_match_check_0 = True  #491 (line in Coconut source)
            if _coconut_match_check_0:  #491 (line in Coconut source)
                way = _coconut_match_set_name_way  #491 (line in Coconut source)
                widgets = _coconut_match_set_name_widgets  #491 (line in Coconut source)

                return _coconut_tail_call_of(Widget)(  #491 (line in Coconut source)
                    _largest((w.hSize for w in widgets)),  #492 (line in Coconut source)
                    _largest((w.vSize for w in widgets)),  #493 (line in Coconut source)
                    RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #494 (line in Coconut source)



        if _coconut_match_check_0 is False:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _box', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)




def _draw_box(  #498 (line in Coconut source)
    way: _Direction,  #499 (line in Coconut source)
    widgets: T.List[Widget[T.Any]],  #500 (line in Coconut source)
    context: Context[T.Any],  #501 (line in Coconut source)
    state: RenderState[T.Any]  #502 (line in Coconut source)
    ) -> _Drawn:  #503 (line in Coconut source)
    def draw(before: T.Any, item: (_coconut.typing.Tuple[int, Widget[T.Any], _coconut.typing.Optional[int]])) -> T.Any:  #504 (line in Coconut source)
        """In the room that it's given, or in all that's left."""  #505 (line in Coconut source)
        left, so_far, done = before  #506 (line in Coconut source)
        n, p, room = item  #507 (line in Coconut source)
        result, after = way.limit(left if room is None else room, p).render.run(  #508 (line in Coconut source)
            context, so_far)  #509 (line in Coconut source)
        return (  #511 (line in Coconut source)
            (left - way.along(result.image) if room is None else left),  #512 (line in Coconut source)
            after,  #513 (line in Coconut source)
            done + [(n, result),])  #514 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Widget": lambda: Widget})  #504 (line in Coconut source)


    fixed = [  #517 (line in Coconut source)
        (n, p, None) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Fixed)]  #518 (line in Coconut source)
    greedy = [(n, p) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Greedy)]  #520 (line in Coconut source)
    left, state_, done = reduce(draw, fixed, (way.available(context), state, []))  #521 (line in Coconut source)
    each, more = divmod(left, len(greedy)) if greedy and left > 0 else (0, 0)  #522 (line in Coconut source)
    sharing = (  #523 (line in Coconut source)
        [(n, p, each + (1 if k < more else 0)) for k, (n, p) in enumerate(greedy)]  #524 (line in Coconut source)
        if left > 0  #525 (line in Coconut source)
        else [])  #526 (line in Coconut source)
    _, final, everything = reduce(draw, sharing, (left, state_, done))  #528 (line in Coconut source)
    results = [result for _, result in sorted(everything, key=_coconut.operator.itemgetter((0)))]  #529 (line in Coconut source)
    places = (  #530 (line in Coconut source)
        (scan)((_coconut.operator.add),  #533 (line in Coconut source)
        (map)(lambda result: way.along(result.image), results)  #532 (line in Coconut source)
        , 0))  #533 (line in Coconut source)
    moved = [  #535 (line in Coconut source)
        addResultOffset(way.place(at, 0), result) for at, result in zip(places, results)]  #536 (line in Coconut source)
    images, borders = _joined_borders(  #538 (line in Coconut source)
        way, [result.image for result in results], [result.borders for result in moved])  #539 (line in Coconut source)
    widest = max(map(way.across, images), default=0)  #541 (line in Coconut source)
    return _crop_result(context, Result(  #542 (line in Coconut source)
        way.join([  #543 (line in Coconut source)
                way.pad(context.attr, widest - way.across(image), image)  #545 (line in Coconut source)
                for image in images]),  #546 (line in Coconut source)
        tuple((cursor for result in moved for cursor in result.cursors)),  #549 (line in Coconut source)
        tuple((request for result in moved for request in result.visibilityRequests)),  #550 (line in Coconut source)
        tuple((extent for result in moved for extent in result.extents)),  #551 (line in Coconut source)
        borders,  #552 (line in Coconut source)
        extraLayers=tuple((layer for result in moved for layer in result.extraLayers)))), final  #553 (line in Coconut source)


# Joining borders: where two boxes touch, each border that would join one on
#  the other side is drawn again.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_box)  #498 (line in Coconut source)


def _joined_borders(  #561 (line in Coconut source)
    way: _Direction,  #562 (line in Coconut source)
    images: T.List[Image],  #563 (line in Coconut source)
    borders: T.List[BorderMap[DynBorder]]) -> (  #564 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Image], BorderMap[DynBorder]]):  #565 (line in Coconut source)
    def add(before: T.Any, item: (_coconut.typing.Tuple[Image, BorderMap[DynBorder]])) -> T.Any:  #566 (line in Coconut source)
        done, last, so_far = before  #567 (line in Coconut source)
        image, own = item  #568 (line in Coconut source)
        at_end, at_start, joined = _touching(way, so_far, own)  #569 (line in Coconut source)
        return (  #570 (line in Coconut source)
            done + [_redrawn_after(way, at_end, last),],  #571 (line in Coconut source)
            _redrawn_before(way, at_start, image),  #572 (line in Coconut source)
            joined)  #573 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Image": lambda: Image, "BorderMap": lambda: BorderMap, "DynBorder": lambda: DynBorder})  #566 (line in Coconut source)


    if not images:  #576 (line in Coconut source)
        return [], BorderMap(Edges(0, -1, 0, -1), Edges.__pure__(_no_runs))  #577 (line in Coconut source)
    done, last, joined = reduce(  #578 (line in Coconut source)
        add, zip(images[1:], borders[1:]), ([], images[0], borders[0]))  #579 (line in Coconut source)
    return done + [last,], joined  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_borders)  #561 (line in Coconut source)


def _touching(  #584 (line in Coconut source)
    way: _Direction,  #585 (line in Coconut source)
    first: BorderMap[DynBorder],  #586 (line in Coconut source)
    second: BorderMap[DynBorder]) -> (  #587 (line in Coconut source)
    _coconut.typing.Tuple[IMap[Image], IMap[Image], BorderMap[DynBorder]]):  #588 (line in Coconut source)
    """What to draw again at the end of one and the start of the next, and the borders of both."""  #589 (line in Coconut source)
    end, start = (  #590 (line in Coconut source)
        getattr(coordinates(first), way.after), getattr(coordinates(second), way.before))  #591 (line in Coconut source)
    both = unsafeUnion(  #593 (line in Coconut source)
        expand(coordinates(second), first), expand(coordinates(first), second))  #594 (line in Coconut source)
    if end + 1 != start or isEmpty(first) or isEmpty(second):  #596 (line in Coconut source)
        return _no_runs, _no_runs, both  #597 (line in Coconut source)
    at_end, at_start = way.lookAcross(end, first), way.lookAcross(start, second)  #598 (line in Coconut source)
    new_end = _connected(way.before, way.after, at_end, at_start)  #599 (line in Coconut source)
    new_start = _connected(way.after, way.before, at_start, at_end)  #600 (line in Coconut source)
    changes = [(end, item) for item in new_end.runs] + [  #601 (line in Coconut source)
        (start, item) for item in new_start.runs]  #602 (line in Coconut source)
    return new_end.__fmap__(renderDynBorder), new_start.__fmap__(renderDynBorder), reduce(  #604 (line in Coconut source)
        lambda so_far, change: way.insertAcross(  #605 (line in Coconut source)
            way.place(change[0], change[1][0]), change[1][1], so_far),  #606 (line in Coconut source)
        changes,  #608 (line in Coconut source)
        both)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #584 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _connected(  #613 (line in Coconut source)
    back: str,  #614 (line in Coconut source)
    towards: str,  #615 (line in Coconut source)
    own: IMap[DynBorder],  #616 (line in Coconut source)
    others: IMap[DynBorder]  #617 (line in Coconut source)
    ) -> IMap[DynBorder]:  #618 (line in Coconut source)
    return _coconut_tail_call_of((mapMaybe))(ident, intersectionWith(_coconut_partial(_connect, back, towards), own, others))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _connect(  #621 (line in Coconut source)
    back: str,  #622 (line in Coconut source)
    towards: str,  #623 (line in Coconut source)
    own: DynBorder,  #624 (line in Coconut source)
    other: DynBorder  #625 (line in Coconut source)
    ) -> Maybe[DynBorder]:  #626 (line in Coconut source)
    """A border with a segment towards another, if they both would join and it isn't there already."""  #627 (line in Coconut source)
    segment = getattr(own.dbSegments, towards)  #628 (line in Coconut source)
    joins = (  #629 (line in Coconut source)
        segment.bsAccept  #630 (line in Coconut source)
        and not segment.bsDraw  #631 (line in Coconut source)
        and getattr(other.dbSegments, back).bsOffer  #632 (line in Coconut source)
        and own.dbStyle == other.dbStyle  #633 (line in Coconut source)
        and own.dbAttr == other.dbAttr)  #634 (line in Coconut source)
    if joins:  #638 (line in Coconut source)
        return _coconut_tail_call_of(Just)(own._replace(  #636 (line in Coconut source)
            dbSegments=own.dbSegments._replace(**{towards: segment._replace(bsDraw=True)})))  #637 (line in Coconut source)
    return nothing  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #621 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def _redrawn(way: _Direction, changes: IMap[Image], edge: Image) -> Image:  #641 (line in Coconut source)
    """An edge with some of its characters replaced."""  #642 (line in Coconut source)

    def add(before: T.Any, item: (_coconut.typing.Tuple[int, Run[Image]])) -> T.Any:  #644 (line in Coconut source)
        done, rest, at = before  #645 (line in Coconut source)
        k, run = item  #646 (line in Coconut source)
        kept = way.cutAcrossBefore(k - at, rest)  #647 (line in Coconut source)
        return (  #648 (line in Coconut source)
            [*done, kept, *([run.val,] * run.len)],  #649 (line in Coconut source)
            way.cutAcrossAfter(k - at + run.len, rest),  #650 (line in Coconut source)
            k + run.len)  #651 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run, "Image": lambda: Image})  #644 (line in Coconut source)


    done, rest, _ = reduce(add, changes.runs, ([], edge, 0))  #654 (line in Coconut source)
    return _coconut_tail_call_of(way.joinAcross)([*done, rest])  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn)  #641 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def _redrawn_before(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #658 (line in Coconut source)
    if not changes.runs or not way.along(image):  #659 (line in Coconut source)
        return image  #659 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #659 (line in Coconut source)
        _redrawn(way, changes, way.cutBefore(1, image)), way.cutAfter(1, image)])  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_before)  #658 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def _redrawn_after(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #664 (line in Coconut source)
    _coconut_where_size_0 = way.along(image)  #669 (line in Coconut source)


    # Padding:


    if not changes.runs or not _coconut_where_size_0:  #665 (line in Coconut source)
        return image  #665 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #665 (line in Coconut source)
        way.cutBefore(_coconut_where_size_0 - 1, image),  #666 (line in Coconut source)
        _redrawn(way, changes, way.cutAfter(_coconut_where_size_0 - 1, image))])  #667 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_after)  #664 (line in Coconut source)


class _coconut_union_Padding(_coconut.union_base):  #675 (line in Coconut source)
    """data Padding = Pad Int | Max"""  #676 (line in Coconut source)
    __slots__ = ()  #675 (line in Coconut source)
    if TYPE_CHECKING:  #675 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pad], _coconut.typing.Type[Max]], ...]]'  #675 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Padding]]'  #675 (line in Coconut source)
    else:  #675 (line in Coconut source)
        _coconut_union_variants = ('Pad', 'Max')  #675 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Padding = _coconut.class_named(_coconut_py_str('Padding'))(_coconut_union_Padding)  #675 (line in Coconut source)
class Pad(_coconut_union_Padding, _coconut.NamedTuple("Pad", [("amount", 'int')]), _coconut.union_variant):  #677 (line in Coconut source)
    __slots__ = ()  #677 (line in Coconut source)
    _coconut_is_data = True  #677 (line in Coconut source)
    __match_args__ = ('amount',)  #677 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #677 (line in Coconut source)
    def __eq__(self, other):  #677 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #677 (line in Coconut source)
    def __hash__(self):  #677 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #677 (line in Coconut source)
    if not TYPE_CHECKING:  #677 (line in Coconut source)
        amount: int  #677 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #677 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #677 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #677 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #677 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #677 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #677 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #677 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #677 (line in Coconut source)
class Max(_coconut_union_Padding, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #678 (line in Coconut source)
    __slots__ = ()  #678 (line in Coconut source)
    _coconut_is_data = True  #678 (line in Coconut source)
    __match_args__ = ()  #678 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #678 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #678 (line in Coconut source)
    def __eq__(self, other):  #678 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #678 (line in Coconut source)
    def __hash__(self):  #678 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #678 (line in Coconut source)
    if not TYPE_CHECKING:  #678 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #678 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #678 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #678 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #678 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #678 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #678 (line in Coconut source)



if TYPE_CHECKING:  #675 (line in Coconut source)
    Padding: _coconut.typing.TypeAlias = Pad | Max  #675 (line in Coconut source)
else:  #675 (line in Coconut source)
    _coconut_union_Padding.__union_variants__ = (Pad, Max)  #675 (line in Coconut source)
    _coconut_union_Padding.__union__ = _coconut_union_Padding  #675 (line in Coconut source)
    Padding = _coconut_union_Padding  #675 (line in Coconut source)

@_coconut_tco  #681 (line in Coconut source)
def _padded(  #681 (line in Coconut source)
    way: _Direction,  #682 (line in Coconut source)
    before: bool,  #683 (line in Coconut source)
    padding: Padding,  #684 (line in Coconut source)
    p: Widget[T.Any]  #685 (line in Coconut source)
    ) -> Widget[T.Any]:  #686 (line in Coconut source)
    """With space before or after it, as much as is asked for, or all that there is."""  #687 (line in Coconut source)

    @_coconut_tco  #689 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #689 (line in Coconut source)
        width = padding.amount if (isinstance)(padding, Pad) else 0  #690 (line in Coconut source)
        result, after = way.limit(way.available(context) - width, p).render.run(  #691 (line in Coconut source)
            context, state)  #692 (line in Coconut source)
        across = hLimit if way is _down else vLimit  #694 (line in Coconut source)
        space = across(way.across(result.image), fill(" "))  #695 (line in Coconut source)
        blank = way.limit(width, space) if (isinstance)(padding, Pad) else space  #696 (line in Coconut source)
        return _coconut_tail_call_of(_box(  #697 (line in Coconut source)
            way, [blank, drawnAs(result)] if before else [drawnAs(result), blank]  #698 (line in Coconut source)
            ).render.run)(context, after)  #699 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #689 (line in Coconut source)


    h, v = p.hSize, p.vSize  #701 (line in Coconut source)
    size = Greedy() if (isinstance)(padding, Max) else way.size(p)  #702 (line in Coconut source)
    if way is _down:  #705 (line in Coconut source)
        return _coconut_tail_call_of(Widget)(h, size, RenderM(draw))  #704 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(size, v, RenderM(draw))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #681 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #710 (line in Coconut source)

@_coconut_tco  #711 (line in Coconut source)
def padLeft(padding: Padding, p: Widget[_coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #710 (line in Coconut source)
    """padLeft :: Padding -> Widget n -> Widget n"""  #711 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, True, padding, p)  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeft)  #710 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #715 (line in Coconut source)

@_coconut_tco  #716 (line in Coconut source)
def padRight(padding: Padding, p: Widget[_coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #715 (line in Coconut source)
    """padRight :: Padding -> Widget n -> Widget n"""  #716 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, False, padding, p)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padRight)  #715 (line in Coconut source)


_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #720 (line in Coconut source)

@_coconut_tco  #721 (line in Coconut source)
def padTop(padding: Padding, p: Widget[_coconut_typevar_N_27]) -> Widget[_coconut_typevar_N_27]:  #720 (line in Coconut source)
    """padTop :: Padding -> Widget n -> Widget n"""  #721 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, True, padding, p)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTop)  #720 (line in Coconut source)


_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #725 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def padBottom(padding: Padding, p: Widget[_coconut_typevar_N_28]) -> Widget[_coconut_typevar_N_28]:  #725 (line in Coconut source)
    """padBottom :: Padding -> Widget n -> Widget n"""  #726 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, False, padding, p)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padBottom)  #725 (line in Coconut source)


_coconut_typevar_N_29 = _coconut.typing.TypeVar("_coconut_typevar_N_29", infer_variance=True)  #730 (line in Coconut source)

@_coconut_tco  #731 (line in Coconut source)
def padLeftRight(amount: int, p: Widget[_coconut_typevar_N_29]) -> Widget[_coconut_typevar_N_29]:  #730 (line in Coconut source)
    """padLeftRight :: Int -> Widget n -> Widget n"""  #731 (line in Coconut source)
    return _coconut_tail_call_of(padLeft)(Pad(amount), padRight(Pad(amount), p))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeftRight)  #730 (line in Coconut source)


_coconut_typevar_N_30 = _coconut.typing.TypeVar("_coconut_typevar_N_30", infer_variance=True)  #735 (line in Coconut source)

@_coconut_tco  #736 (line in Coconut source)
def padTopBottom(amount: int, p: Widget[_coconut_typevar_N_30]) -> Widget[_coconut_typevar_N_30]:  #735 (line in Coconut source)
    """padTopBottom :: Int -> Widget n -> Widget n"""  #736 (line in Coconut source)
    return _coconut_tail_call_of(padTop)(Pad(amount), padBottom(Pad(amount), p))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTopBottom)  #735 (line in Coconut source)


_coconut_typevar_N_31 = _coconut.typing.TypeVar("_coconut_typevar_N_31", infer_variance=True)  #740 (line in Coconut source)

@_coconut_tco  #741 (line in Coconut source)
def padAll(amount: int, p: Widget[_coconut_typevar_N_31]) -> Widget[_coconut_typevar_N_31]:  #740 (line in Coconut source)
    """padAll :: Int -> Widget n -> Widget n"""  #741 (line in Coconut source)
    return _coconut_tail_call_of(padLeftRight)(amount, padTopBottom(amount, p))  #742 (line in Coconut source)


# Layers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padAll)  #740 (line in Coconut source)


_coconut_typevar_N_32 = _coconut.typing.TypeVar("_coconut_typevar_N_32", infer_variance=True)  #748 (line in Coconut source)

@_coconut_tco  #749 (line in Coconut source)
def translateLayer(by: Location, p: Widget[_coconut_typevar_N_32]) -> Widget[_coconut_typevar_N_32]:  #748 (line in Coconut source)
    """translateLayer :: Location -> Widget n -> Widget n -- moves a layer"""  #749 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(addTranslationOffset, by), p)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateLayer)  #748 (line in Coconut source)


_coconut_typevar_N_33 = _coconut.typing.TypeVar("_coconut_typevar_N_33", infer_variance=True)  #753 (line in Coconut source)

@_coconut_tco  #754 (line in Coconut source)
def clampLayerToScreen(p: Widget[_coconut_typevar_N_33]) -> Widget[_coconut_typevar_N_33]:  #753 (line in Coconut source)
    """clampLayerToScreen :: Widget n -> Widget n -- moves a layer that would be partly off the screen"""  #754 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #755 (line in Coconut source)
        lambda result: result._replace(  #756 (line in Coconut source)
            horizontalClampPolicy=Reposition(), verticalClampPolicy=Reposition()),  #757 (line in Coconut source)
        p)  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampLayerToScreen)  #753 (line in Coconut source)


_coconut_typevar_N_34 = _coconut.typing.TypeVar("_coconut_typevar_N_34", infer_variance=True)  #763 (line in Coconut source)

@_coconut_tco  #768 (line in Coconut source)
def layerRelativeTo(name: _coconut_typevar_N_34, offset: Location, p: Widget[_coconut_typevar_N_34]) -> Widget[_coconut_typevar_N_34]:  #763 (line in Coconut source)
    """
    layerRelativeTo :: Ord n => n -> Location -> Widget n -> Widget n
    -- a layer that's put beside something in a layer below it (that has an
    --  extent, as what's clickable does), if that's on the screen
    """  #768 (line in Coconut source)

    @_coconut_tco  #770 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_34], state: RenderState[_coconut_typevar_N_34]) -> _Drawn:  #770 (line in Coconut source)
        extent = state.reportedExtents.get(name, None)  #771 (line in Coconut source)
        placed = (  #772 (line in Coconut source)
            emptyWidget  #773 (line in Coconut source)
            if extent is None  #774 (line in Coconut source)
            else translateLayer(extent.extentUpperLeft + offset, p))  #775 (line in Coconut source)
        return _coconut_tail_call_of(placed.render.run)(context, state)  #777 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_34": lambda: _coconut_typevar_N_34, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #770 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerRelativeTo)  #763 (line in Coconut source)


_coconut_typevar_N_35 = _coconut.typing.TypeVar("_coconut_typevar_N_35", infer_variance=True)  #782 (line in Coconut source)

@_coconut_tco  #783 (line in Coconut source)
def above(upper: Widget[_coconut_typevar_N_35], lower: Widget[_coconut_typevar_N_35]) -> Widget[_coconut_typevar_N_35]:  #782 (line in Coconut source)
    """above :: Widget n -> Widget n -> Widget n -- a layer of its own, that goes where the second goes"""  #783 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_35], state: RenderState[_coconut_typevar_N_35]) -> _Drawn:  #785 (line in Coconut source)
        whole = context._replace(  #786 (line in Coconut source)
            availWidth=context.windowWidth,  #787 (line in Coconut source)
            availHeight=context.windowHeight,  #788 (line in Coconut source)
            ctxAttrName=attrName(""),  #789 (line in Coconut source)
            ctxAttrMap=context.ctxOrigAttrMap)  #790 (line in Coconut source)
        over, after = upper.render.run(whole, state)  #792 (line in Coconut source)
        under, final = lower.render.run(context, after)  #793 (line in Coconut source)
        return under._replace(extraLayers=(over, *under.extraLayers)), final  #794 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_35": lambda: _coconut_typevar_N_35, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #785 (line in Coconut source)


    return _coconut_tail_call_of(_like)(lower, draw)  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #782 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def _crop_layers(  #799 (line in Coconut source)
    context: Context[T.Any],  #800 (line in Coconut source)
    state: T.Any,  #801 (line in Coconut source)
    result: Result[T.Any]  #802 (line in Coconut source)
    ) -> Result[T.Any]:  #803 (line in Coconut source)
    """With the layers above it only where they're inside."""  #804 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #805 (line in Coconut source)
        extraLayers=tuple(map(_coconut_partial(_crop_layer, context, state), result.extraLayers)))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layers)  #799 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def _crop_layer(  #810 (line in Coconut source)
    context: Context[T.Any],  #811 (line in Coconut source)
    state: T.Any,  #812 (line in Coconut source)
    result: Result[T.Any]  #813 (line in Coconut source)
    ) -> Result[T.Any]:  #814 (line in Coconut source)
    column, row = result.translationOffset.loc  #815 (line in Coconut source)
    left, top = max(0, -column), max(0, -row)  #816 (line in Coconut source)
    right = max(0, column + imageWidth(result.image) - context.availWidth)  #817 (line in Coconut source)
    bottom = max(0, row + imageHeight(result.image) - context.availHeight)  #818 (line in Coconut source)
    cut, _ = cropRightBy(right, cropBottomBy(bottom, cropLeftBy(left, cropTopBy(top, drawnAs(result))))).render.run(  #819 (line in Coconut source)
        context, state)  #820 (line in Coconut source)
    return _coconut_tail_call_of(_crop_layers)(context, state, addTranslationOffset(Location(left, top), cut))  #822 (line in Coconut source)


# Cropping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layer)  #810 (line in Coconut source)


_coconut_typevar_N_36 = _coconut.typing.TypeVar("_coconut_typevar_N_36", infer_variance=True)  #828 (line in Coconut source)

@_coconut_tco  #829 (line in Coconut source)
def cropLeftBy(columns: int, p: Widget[_coconut_typevar_N_36]) -> Widget[_coconut_typevar_N_36]:  #828 (line in Coconut source)
    """cropLeftBy :: Int -> Widget n -> Widget n"""  #829 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(columns, 0, p)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftBy)  #828 (line in Coconut source)


_coconut_typevar_N_37 = _coconut.typing.TypeVar("_coconut_typevar_N_37", infer_variance=True)  #833 (line in Coconut source)

@_coconut_tco  #834 (line in Coconut source)
def cropTopBy(rows: int, p: Widget[_coconut_typevar_N_37]) -> Widget[_coconut_typevar_N_37]:  #833 (line in Coconut source)
    """cropTopBy :: Int -> Widget n -> Widget n"""  #834 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(0, rows, p)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopBy)  #833 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def _cut(columns: int, rows: int, p: Widget[T.Any]) -> Widget[T.Any]:  #838 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #839 (line in Coconut source)
        result, after = p.render.run(context, state)  #840 (line in Coconut source)
        width, height = (  #841 (line in Coconut source)
            imageWidth(result.image) - columns, imageHeight(result.image) - rows)  #842 (line in Coconut source)
        if width <= 0 or height <= 0:  #844 (line in Coconut source)
            return emptyResult, after  #845 (line in Coconut source)
        cut = cropLeft(width, cropTop(height, result.image))  #846 (line in Coconut source)
        # (only what's cut is limited: the other way, it can be larger)
        inside = (  #848 (line in Coconut source)
            context._replace(availWidth=width)  #849 (line in Coconut source)
            if columns  #850 (line in Coconut source)
            else context._replace(availHeight=height))  #851 (line in Coconut source)
        return (  #853 (line in Coconut source)
            _crop_result(  #854 (line in Coconut source)
                inside,  #855 (line in Coconut source)
                addResultOffset(Location(-columns, -rows), result._replace(image=cut))),  #856 (line in Coconut source)
            after)  #858 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #839 (line in Coconut source)


    if columns == rows == 0:  #861 (line in Coconut source)
        return p  #861 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, draw)  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #838 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def _resized(p: Widget[T.Any], change: _coconut.typing.Callable[[Result[T.Any]], Widget[T.Any]]) -> Widget[T.Any]:  #864 (line in Coconut source)
    """Something made from what a widget is drawn as."""  #865 (line in Coconut source)

    @_coconut_tco  #867 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #867 (line in Coconut source)
        result, after = p.render.run(context, state)  #868 (line in Coconut source)
        return _coconut_tail_call_of(change(result).render.run)(context, after)  #869 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #867 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #864 (line in Coconut source)


_coconut_typevar_N_38 = _coconut.typing.TypeVar("_coconut_typevar_N_38", infer_variance=True)  #874 (line in Coconut source)

@_coconut_tco  #875 (line in Coconut source)
def cropRightBy(columns: int, p: Widget[_coconut_typevar_N_38]) -> Widget[_coconut_typevar_N_38]:  #874 (line in Coconut source)
    """cropRightBy :: Int -> Widget n -> Widget n"""  #875 (line in Coconut source)
    if columns == 0:  #878 (line in Coconut source)
        return p  #878 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #879 (line in Coconut source)
            p, lambda result: hLimit(imageWidth(result.image) - columns, drawnAs(result)))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightBy)  #874 (line in Coconut source)


_coconut_typevar_N_39 = _coconut.typing.TypeVar("_coconut_typevar_N_39", infer_variance=True)  #885 (line in Coconut source)

@_coconut_tco  #886 (line in Coconut source)
def cropBottomBy(rows: int, p: Widget[_coconut_typevar_N_39]) -> Widget[_coconut_typevar_N_39]:  #885 (line in Coconut source)
    """cropBottomBy :: Int -> Widget n -> Widget n"""  #886 (line in Coconut source)
    if rows == 0:  #889 (line in Coconut source)
        return p  #889 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #890 (line in Coconut source)
            p, lambda result: vLimit(imageHeight(result.image) - rows, drawnAs(result)))  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomBy)  #885 (line in Coconut source)


_coconut_typevar_N_40 = _coconut.typing.TypeVar("_coconut_typevar_N_40", infer_variance=True)  #896 (line in Coconut source)

@_coconut_tco  #897 (line in Coconut source)
def cropLeftTo(columns: int, p: Widget[_coconut_typevar_N_40]) -> Widget[_coconut_typevar_N_40]:  #896 (line in Coconut source)
    """cropLeftTo :: Int -> Widget n -> Widget n -- to this many columns, at most"""  #897 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #898 (line in Coconut source)
        p,  #899 (line in Coconut source)
        lambda result: cropLeftBy(  #900 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftTo)  #896 (line in Coconut source)


_coconut_typevar_N_41 = _coconut.typing.TypeVar("_coconut_typevar_N_41", infer_variance=True)  #906 (line in Coconut source)

@_coconut_tco  #907 (line in Coconut source)
def cropRightTo(columns: int, p: Widget[_coconut_typevar_N_41]) -> Widget[_coconut_typevar_N_41]:  #906 (line in Coconut source)
    """cropRightTo :: Int -> Widget n -> Widget n"""  #907 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #908 (line in Coconut source)
        p,  #909 (line in Coconut source)
        lambda result: cropRightBy(  #910 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightTo)  #906 (line in Coconut source)


_coconut_typevar_N_42 = _coconut.typing.TypeVar("_coconut_typevar_N_42", infer_variance=True)  #916 (line in Coconut source)

@_coconut_tco  #917 (line in Coconut source)
def cropTopTo(rows: int, p: Widget[_coconut_typevar_N_42]) -> Widget[_coconut_typevar_N_42]:  #916 (line in Coconut source)
    """cropTopTo :: Int -> Widget n -> Widget n"""  #917 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #918 (line in Coconut source)
        p, lambda result: cropTopBy(max(0, imageHeight(result.image) - rows), drawnAs(result)))  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopTo)  #916 (line in Coconut source)


_coconut_typevar_N_43 = _coconut.typing.TypeVar("_coconut_typevar_N_43", infer_variance=True)  #923 (line in Coconut source)

@_coconut_tco  #924 (line in Coconut source)
def cropBottomTo(rows: int, p: Widget[_coconut_typevar_N_43]) -> Widget[_coconut_typevar_N_43]:  #923 (line in Coconut source)
    """cropBottomTo :: Int -> Widget n -> Widget n"""  #924 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #925 (line in Coconut source)
        p,  #926 (line in Coconut source)
        lambda result: cropBottomBy(  #927 (line in Coconut source)
            max(0, imageHeight(result.image) - rows), drawnAs(result)))  #928 (line in Coconut source)


# Names, cursors, and the cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomTo)  #923 (line in Coconut source)


def _image_size(result: Result[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #936 (line in Coconut source)
    return (imageWidth(result.image), imageHeight(result.image))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_image_size)  #936 (line in Coconut source)


_coconut_typevar_N_44 = _coconut.typing.TypeVar("_coconut_typevar_N_44", infer_variance=True)  #941 (line in Coconut source)

@_coconut_tco  #942 (line in Coconut source)
def reportExtent(name: _coconut_typevar_N_44, p: Widget[_coconut_typevar_N_44]) -> Widget[_coconut_typevar_N_44]:  #941 (line in Coconut source)
    """reportExtent :: Ord n => n -> Widget n -> Widget n -- remembers where it's drawn (see lookupExtent)"""  #942 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_44], state: RenderState[_coconut_typevar_N_44]) -> _Drawn:  #944 (line in Coconut source)
        result, after = p.render.run(context, state)  #945 (line in Coconut source)
        size = _image_size(result)  #946 (line in Coconut source)
        wanted = min(size) > 0 and name in after.requestedVisibleNames  #947 (line in Coconut source)
        return result._replace(  #948 (line in Coconut source)
            extents=(Extent(name, Location(0, 0), size), *result.extents),  #949 (line in Coconut source)
            visibilityRequests=(  #950 (line in Coconut source)
                (VisibilityRequest(Location(0, 0), size),) if wanted else ()  #951 (line in Coconut source)
            ) + result.visibilityRequests), after  #952 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_44": lambda: _coconut_typevar_N_44, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #944 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportExtent)  #941 (line in Coconut source)


_coconut_typevar_N_45 = _coconut.typing.TypeVar("_coconut_typevar_N_45", infer_variance=True)  #958 (line in Coconut source)

@_coconut_tco  #959 (line in Coconut source)
def clickable(name: _coconut_typevar_N_45, p: Widget[_coconut_typevar_N_45]) -> Widget[_coconut_typevar_N_45]:  #958 (line in Coconut source)
    """clickable :: Ord n => n -> Widget n -> Widget n -- clicking on it is a MouseDown event with its name"""  #959 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: reportExtent(name, p).render.run(  #960 (line in Coconut source)
        context, state._replace(clickableNames=state.clickableNames | {name})))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickable)  #958 (line in Coconut source)


_coconut_typevar_N_46 = _coconut.typing.TypeVar("_coconut_typevar_N_46", infer_variance=True)  #965 (line in Coconut source)

@_coconut_tco  #966 (line in Coconut source)
def showCursor(name: _coconut_typevar_N_46, at: Location, p: Widget[_coconut_typevar_N_46]) -> Widget[_coconut_typevar_N_46]:  #965 (line in Coconut source)
    """showCursor :: n -> Location -> Widget n -> Widget n -- if appChooseCursor chooses this name"""  #966 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #967 (line in Coconut source)
        lambda result: result._replace(  #968 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), True), *result.cursors)),  #969 (line in Coconut source)
        p)  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #965 (line in Coconut source)


_coconut_typevar_N_47 = _coconut.typing.TypeVar("_coconut_typevar_N_47", infer_variance=True)  #975 (line in Coconut source)

@_coconut_tco  #976 (line in Coconut source)
def putCursor(name: _coconut_typevar_N_47, at: Location, p: Widget[_coconut_typevar_N_47]) -> Widget[_coconut_typevar_N_47]:  #975 (line in Coconut source)
    """putCursor :: n -> Location -> Widget n -> Widget n -- it's there, for screen readers, but isn't shown"""  #976 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #977 (line in Coconut source)
        lambda result: result._replace(  #978 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), False), *result.cursors)),  #979 (line in Coconut source)
        p)  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCursor)  #975 (line in Coconut source)


_coconut_typevar_N_48 = _coconut.typing.TypeVar("_coconut_typevar_N_48", infer_variance=True)  #985 (line in Coconut source)

@_coconut_tco  #986 (line in Coconut source)
def visible(p: Widget[_coconut_typevar_N_48]) -> Widget[_coconut_typevar_N_48]:  #985 (line in Coconut source)
    """visible :: Widget n -> Widget n -- the viewport that it's in scrolls to show it"""  #986 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: _with_request(Location(0, 0), _image_size(result), result), p)  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visible)  #985 (line in Coconut source)


_coconut_typevar_N_49 = _coconut.typing.TypeVar("_coconut_typevar_N_49", infer_variance=True)  #990 (line in Coconut source)

@_coconut_tco  #991 (line in Coconut source)
def visibleRegion(at: Location, size: DisplayRegion, p: Widget[_coconut_typevar_N_49]) -> Widget[_coconut_typevar_N_49]:  #990 (line in Coconut source)
    """visibleRegion :: Location -> DisplayRegion -> Widget n -> Widget n -- only part of it"""  #991 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(_with_request, at, size), p)  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibleRegion)  #990 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def _with_request(  #995 (line in Coconut source)
    at: Location,  #996 (line in Coconut source)
    size: DisplayRegion,  #997 (line in Coconut source)
    result: Result[T.Any]  #998 (line in Coconut source)
    ) -> Result[T.Any]:  #999 (line in Coconut source)
    if min(size) > 0:  #1002 (line in Coconut source)
        return _coconut_tail_call_of(result._replace)(  #1000 (line in Coconut source)
            visibilityRequests=(VisibilityRequest(at, size), *result.visibilityRequests))  #1001 (line in Coconut source)
    return result  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_request)  #995 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def _clickables(names: frozenset[T.Any], result: Result[T.Any]) -> frozenset[T.Any]:  #1005 (line in Coconut source)
    return _coconut_tail_call_of(frozenset((e.extentName for e in result.extents if e.extentName in names)).union)(  #1006 (line in Coconut source)
        *map(_coconut_partial(_clickables, names), result.extraLayers))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clickables)  #1005 (line in Coconut source)


_coconut_typevar_N_50 = _coconut.typing.TypeVar("_coconut_typevar_N_50", infer_variance=True)  #1011 (line in Coconut source)

@_coconut_tco  #1015 (line in Coconut source)
def cached(name: _coconut_typevar_N_50, p: Widget[_coconut_typevar_N_50]) -> Widget[_coconut_typevar_N_50]:  #1011 (line in Coconut source)
    """
    cached :: Ord n => n -> Widget n -> Widget n
    -- only draws it the first time, and after invalidateCacheEntry(name)
    """  #1015 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_50], state: RenderState[_coconut_typevar_N_50]) -> _Drawn:  #1017 (line in Coconut source)
        if name in state.renderCache:  #1018 (line in Coconut source)
            clickables, before = state.renderCache[name]  #1019 (line in Coconut source)
            return (  #1020 (line in Coconut source)
                before, state._replace(clickableNames=state.clickableNames | clickables))  #1021 (line in Coconut source)
        result, after = p.render.run(context, state)  #1023 (line in Coconut source)
        entry = (  #1024 (line in Coconut source)
            _clickables(after.clickableNames, result),  #1025 (line in Coconut source)
            result._replace(visibilityRequests=()))  #1026 (line in Coconut source)
        return result, after._replace(renderCache=after.renderCache | {name: entry})  #1028 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_50": lambda: _coconut_typevar_N_50, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1017 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #1030 (line in Coconut source)


# Viewports:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached)  #1011 (line in Coconut source)


_coconut_typevar_N_51 = _coconut.typing.TypeVar("_coconut_typevar_N_51", infer_variance=True)  #1036 (line in Coconut source)

@_coconut_tco  #1037 (line in Coconut source)
def withVScrollBars(orientation: VScrollBarOrientation, p: Widget[_coconut_typevar_N_51]) -> Widget[_coconut_typevar_N_51]:  #1036 (line in Coconut source)
    """withVScrollBars :: VScrollBarOrientation -> Widget n -> Widget n -- on that side of the viewports in it"""  #1037 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarOrientation=Just(orientation)), p)  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBars)  #1036 (line in Coconut source)


_coconut_typevar_N_52 = _coconut.typing.TypeVar("_coconut_typevar_N_52", infer_variance=True)  #1041 (line in Coconut source)

@_coconut_tco  #1042 (line in Coconut source)
def withHScrollBars(orientation: HScrollBarOrientation, p: Widget[_coconut_typevar_N_52]) -> Widget[_coconut_typevar_N_52]:  #1041 (line in Coconut source)
    """withHScrollBars :: HScrollBarOrientation -> Widget n -> Widget n"""  #1042 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarOrientation=Just(orientation)), p)  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBars)  #1041 (line in Coconut source)


_coconut_typevar_N_53 = _coconut.typing.TypeVar("_coconut_typevar_N_53", infer_variance=True)  #1046 (line in Coconut source)

@_coconut_tco  #1047 (line in Coconut source)
def withVScrollBarHandles(p: Widget[_coconut_typevar_N_53]) -> Widget[_coconut_typevar_N_53]:  #1046 (line in Coconut source)
    """withVScrollBarHandles :: Widget n -> Widget n -- with arrows at the ends"""  #1047 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarShowHandles=True), p)  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarHandles)  #1046 (line in Coconut source)


_coconut_typevar_N_54 = _coconut.typing.TypeVar("_coconut_typevar_N_54", infer_variance=True)  #1051 (line in Coconut source)

@_coconut_tco  #1052 (line in Coconut source)
def withHScrollBarHandles(p: Widget[_coconut_typevar_N_54]) -> Widget[_coconut_typevar_N_54]:  #1051 (line in Coconut source)
    """withHScrollBarHandles :: Widget n -> Widget n"""  #1052 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarShowHandles=True), p)  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarHandles)  #1051 (line in Coconut source)


_coconut_typevar_N_55 = _coconut.typing.TypeVar("_coconut_typevar_N_55", infer_variance=True)  #1056 (line in Coconut source)

@_coconut_tco  #1060 (line in Coconut source)
def withVScrollBarRenderer(  #1056 (line in Coconut source)
    renderer: VScrollbarRenderer[_coconut_typevar_N_55],  #1057 (line in Coconut source)
    p: Widget[_coconut_typevar_N_55]  #1058 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_55]:  #1059 (line in Coconut source)
    """withVScrollBarRenderer :: VScrollbarRenderer n -> Widget n -> Widget n"""  #1060 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarRenderer=Just(renderer)), p)  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarRenderer)  #1056 (line in Coconut source)


_coconut_typevar_N_56 = _coconut.typing.TypeVar("_coconut_typevar_N_56", infer_variance=True)  #1064 (line in Coconut source)

@_coconut_tco  #1068 (line in Coconut source)
def withHScrollBarRenderer(  #1064 (line in Coconut source)
    renderer: HScrollbarRenderer[_coconut_typevar_N_56],  #1065 (line in Coconut source)
    p: Widget[_coconut_typevar_N_56]  #1066 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_56]:  #1067 (line in Coconut source)
    """withHScrollBarRenderer :: HScrollbarRenderer n -> Widget n -> Widget n"""  #1068 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarRenderer=Just(renderer)), p)  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarRenderer)  #1064 (line in Coconut source)


_coconut_typevar_N_57 = _coconut.typing.TypeVar("_coconut_typevar_N_57", infer_variance=True)  #1072 (line in Coconut source)

@_coconut_tco  #1079 (line in Coconut source)
def withClickableVScrollBars(  #1072 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_57], _coconut_typevar_N_57],  #1073 (line in Coconut source)
    p: Widget[_coconut_typevar_N_57]  #1074 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_57]:  #1075 (line in Coconut source)
    """
    withClickableVScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n
    -- the name of each part of a scroll bar, from the viewport's
    """  #1079 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarClickableConstr=Just(func)), p)  #1080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableVScrollBars)  #1072 (line in Coconut source)


_coconut_typevar_N_58 = _coconut.typing.TypeVar("_coconut_typevar_N_58", infer_variance=True)  #1083 (line in Coconut source)

@_coconut_tco  #1087 (line in Coconut source)
def withClickableHScrollBars(  #1083 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_58], _coconut_typevar_N_58],  #1084 (line in Coconut source)
    p: Widget[_coconut_typevar_N_58]  #1085 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_58]:  #1086 (line in Coconut source)
    """withClickableHScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n"""  #1087 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarClickableConstr=Just(func)), p)  #1088 (line in Coconut source)


#: verticalScrollbarRenderer :: VScrollbarRenderer n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableHScrollBars)  #1083 (line in Coconut source)


verticalScrollbarRenderer: VScrollbarRenderer[T.Any] = VScrollbarRenderer(  #1092 (line in Coconut source)
    fill("█"), fill(" "), char("^"), char("v"))  #1093 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1092 (line in Coconut source)

#: horizontalScrollbarRenderer :: HScrollbarRenderer n
horizontalScrollbarRenderer: HScrollbarRenderer[T.Any] = HScrollbarRenderer(  #1097 (line in Coconut source)
    fill("█"), fill(" "), char("<"), char(">"))  #1098 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1097 (line in Coconut source)

#: scrollbarAttr, scrollbarTroughAttr, scrollbarHandleAttr :: AttrName
scrollbarAttr = attrName("scrollbar")  #1102 (line in Coconut source)
scrollbarTroughAttr = scrollbarAttr + attrName("trough")  #1103 (line in Coconut source)
scrollbarHandleAttr = scrollbarAttr + attrName("handle")  #1104 (line in Coconut source)


if TYPE_CHECKING:  #1107 (line in Coconut source)
    def _row_after(request: ScrollRequest, top: int, size: int, content: int) -> int:  #1107 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1114 (line in Coconut source)
        if _coconut.isinstance(request, VScrollBy):  #1110 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(VScrollBy)(request))[0]  #1110 (line in Coconut source)
            return top + _coconut_case_n_0  #1110 (line in Coconut source)
        if _coconut.isinstance(request, VScrollPage):  #1111 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(VScrollPage)(request))[0]  #1111 (line in Coconut source)
            return top + (-size if way == Up() else size)  #1111 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(VScrollToBeginning, _coconut.typing.cast(VScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1112 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_0):  #1112 (line in Coconut source)
            return 0  #1112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VScrollToEnd, _coconut.typing.cast(VScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1113 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_1):  #1113 (line in Coconut source)
            return content - size  #1113 (line in Coconut source)
        if _coconut.isinstance(request, SetTop):  #1114 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetTop)(request))[0]  #1114 (line in Coconut source)
            return _coconut_case_n_1  #1114 (line in Coconut source)
        return top  #1115 (line in Coconut source)


else:  #1107 (line in Coconut source)
    @_coconut_match_params('1 request, top, size, content', {"request": 'ScrollRequest', "top": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1107 (line in Coconut source)
    def _row_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1107 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1107 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #1107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1107 (line in Coconut source)
        if not _coconut_match_check_1:  #1110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #1110 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, VScrollBy):  #1110 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #1110 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #1110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1110 (line in Coconut source)
                            _coconut_match_check_1 = True  #1110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #1110 (line in Coconut source)
                        _coconut_match_check_1 = None  #1110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1, ())  #1110 (line in Coconut source)
            if _coconut_match_check_1:  #1110 (line in Coconut source)
                n = _coconut_match_set_name_n  #1110 (line in Coconut source)
                top = _coconut_match_set_name_top  #1110 (line in Coconut source)

                return top + n  #1110 (line in Coconut source)

        if not _coconut_match_check_1:  #1111 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1111 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1111 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1111 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, VScrollPage):  #1111 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #1111 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_8[0]  #1111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                            _coconut_match_check_1 = True  #1111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #1111 (line in Coconut source)
                        _coconut_match_check_1 = None  #1111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1, ())  #1111 (line in Coconut source)
            if _coconut_match_check_1:  #1111 (line in Coconut source)
                way = _coconut_match_set_name_way  #1111 (line in Coconut source)
                top = _coconut_match_set_name_top  #1111 (line in Coconut source)
                size = _coconut_match_set_name_size  #1111 (line in Coconut source)

                return top + (-size if way == Up() else size)  #1111 (line in Coconut source)

        if not _coconut_match_check_1:  #1112 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1112 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #1112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, VScrollToBeginning):  #1112 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #1112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1112 (line in Coconut source)
                            _coconut_match_check_1 = True  #1112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #1112 (line in Coconut source)
                        _coconut_match_check_1 = None  #1112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0, ())  #1112 (line in Coconut source)
            if _coconut_match_check_1:  #1112 (line in Coconut source)

                return 0  #1112 (line in Coconut source)

        if not _coconut_match_check_1:  #1113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1113 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1113 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #1113 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1113 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, VScrollToEnd):  #1113 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #1113 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_13  #1113 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #1113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1113 (line in Coconut source)
                            _coconut_match_check_1 = True  #1113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #1113 (line in Coconut source)
                        _coconut_match_check_1 = None  #1113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0, ())  #1113 (line in Coconut source)
            if _coconut_match_check_1:  #1113 (line in Coconut source)
                size = _coconut_match_set_name_size  #1113 (line in Coconut source)
                content = _coconut_match_set_name_content  #1113 (line in Coconut source)

                return content - size  #1113 (line in Coconut source)

        if not _coconut_match_check_1:  #1114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1114 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1114 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #1114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SetTop):  #1114 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1114 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #1114 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #1114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1114 (line in Coconut source)
                            _coconut_match_check_1 = True  #1114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #1114 (line in Coconut source)
                        _coconut_match_check_1 = None  #1114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, SetTop, 'SetTop', 1, ())  #1114 (line in Coconut source)
            if _coconut_match_check_1:  #1114 (line in Coconut source)
                n = _coconut_match_set_name_n  #1114 (line in Coconut source)

                return n  #1114 (line in Coconut source)

        if not _coconut_match_check_1:  #1115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1115 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1115 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1115 (line in Coconut source)
                if not _coconut_match_kwargs:  #1115 (line in Coconut source)
                    _coconut_match_check_1 = True  #1115 (line in Coconut source)
            if _coconut_match_check_1:  #1115 (line in Coconut source)
                top = _coconut_match_set_name_top  #1115 (line in Coconut source)

                return top  #1115 (line in Coconut source)



        if not _coconut_match_check_1:  #1107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #1107 (line in Coconut source)




if TYPE_CHECKING:  #1118 (line in Coconut source)
    def _column_after(request: ScrollRequest, left: int, size: int, content: int) -> int:  #1118 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1118 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1121 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1122 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1125 (line in Coconut source)
        if _coconut.isinstance(request, HScrollBy):  #1121 (line in Coconut source)
            _coconut_case_n_2 = _coconut.data_fields_tuple(_coconut.fields_of(HScrollBy)(request))[0]  #1121 (line in Coconut source)
            return left + _coconut_case_n_2  #1121 (line in Coconut source)
        if _coconut.isinstance(request, HScrollPage):  #1122 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(HScrollPage)(request))[0]  #1122 (line in Coconut source)
            return left + (-size if way == Up() else size)  #1122 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(HScrollToBeginning, _coconut.typing.cast(HScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1123 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_2):  #1123 (line in Coconut source)
            return 0  #1123 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(HScrollToEnd, _coconut.typing.cast(HScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1124 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_3):  #1124 (line in Coconut source)
            return content - size  #1124 (line in Coconut source)
        if _coconut.isinstance(request, SetLeft):  #1125 (line in Coconut source)
            _coconut_case_n_3 = _coconut.data_fields_tuple(_coconut.fields_of(SetLeft)(request))[0]  #1125 (line in Coconut source)
            return _coconut_case_n_3  #1125 (line in Coconut source)
        return left  #1126 (line in Coconut source)


else:  #1118 (line in Coconut source)
    @_coconut_match_params('1 request, left, size, content', {"request": 'ScrollRequest', "left": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1118 (line in Coconut source)
    def _column_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1118 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1118 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1118 (line in Coconut source)
        if not _coconut_match_check_2:  #1121 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1121 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #1121 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, HScrollBy):  #1121 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1121 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #1121 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_18[0]  #1121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1121 (line in Coconut source)
                            _coconut_match_check_2 = True  #1121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #1121 (line in Coconut source)
                        _coconut_match_check_2 = None  #1121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1, ())  #1121 (line in Coconut source)
            if _coconut_match_check_2:  #1121 (line in Coconut source)
                n = _coconut_match_set_name_n  #1121 (line in Coconut source)
                left = _coconut_match_set_name_left  #1121 (line in Coconut source)

                return left + n  #1121 (line in Coconut source)

        if not _coconut_match_check_2:  #1122 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1122 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #1122 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1122 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, HScrollPage):  #1122 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1122 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #1122 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_20[0]  #1122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1122 (line in Coconut source)
                            _coconut_match_check_2 = True  #1122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #1122 (line in Coconut source)
                        _coconut_match_check_2 = None  #1122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1, ())  #1122 (line in Coconut source)
            if _coconut_match_check_2:  #1122 (line in Coconut source)
                way = _coconut_match_set_name_way  #1122 (line in Coconut source)
                left = _coconut_match_set_name_left  #1122 (line in Coconut source)
                size = _coconut_match_set_name_size  #1122 (line in Coconut source)

                return left + (-size if way == Up() else size)  #1122 (line in Coconut source)

        if not _coconut_match_check_2:  #1123 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1123 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #1123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, HScrollToBeginning):  #1123 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #1123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1123 (line in Coconut source)
                            _coconut_match_check_2 = True  #1123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #1123 (line in Coconut source)
                        _coconut_match_check_2 = None  #1123 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0, ())  #1123 (line in Coconut source)
            if _coconut_match_check_2:  #1123 (line in Coconut source)

                return 0  #1123 (line in Coconut source)

        if not _coconut_match_check_2:  #1124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1124 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1124 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #1124 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1124 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, HScrollToEnd):  #1124 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_24  #1124 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_25  #1124 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #1124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1124 (line in Coconut source)
                            _coconut_match_check_2 = True  #1124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #1124 (line in Coconut source)
                        _coconut_match_check_2 = None  #1124 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0, ())  #1124 (line in Coconut source)
            if _coconut_match_check_2:  #1124 (line in Coconut source)
                size = _coconut_match_set_name_size  #1124 (line in Coconut source)
                content = _coconut_match_set_name_content  #1124 (line in Coconut source)

                return content - size  #1124 (line in Coconut source)

        if not _coconut_match_check_2:  #1125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1125 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1125 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #1125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SetLeft):  #1125 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1125 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #1125 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #1125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1125 (line in Coconut source)
                            _coconut_match_check_2 = True  #1125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #1125 (line in Coconut source)
                        _coconut_match_check_2 = None  #1125 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, SetLeft, 'SetLeft', 1, ())  #1125 (line in Coconut source)
            if _coconut_match_check_2:  #1125 (line in Coconut source)
                n = _coconut_match_set_name_n  #1125 (line in Coconut source)

                return n  #1125 (line in Coconut source)

        if not _coconut_match_check_2:  #1126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1126 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1126 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1126 (line in Coconut source)
                if not _coconut_match_kwargs:  #1126 (line in Coconut source)
                    _coconut_match_check_2 = True  #1126 (line in Coconut source)
            if _coconut_match_check_2:  #1126 (line in Coconut source)
                left = _coconut_match_set_name_left  #1126 (line in Coconut source)

                return left  #1126 (line in Coconut source)



        if not _coconut_match_check_2:  #1118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _column_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #1118 (line in Coconut source)




@_coconut_tco  #1129 (line in Coconut source)
def _scrolled(  #1129 (line in Coconut source)
    typ: ViewportType,  #1130 (line in Coconut source)
    content: (_coconut.typing.Tuple[int, int]),  #1131 (line in Coconut source)
    vp: Viewport,  #1132 (line in Coconut source)
    request: ScrollRequest  #1133 (line in Coconut source)
    ) -> Viewport:  #1134 (line in Coconut source)
    width, height = vp.vpSize  #1135 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1136 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else clamp(  #1137 (line in Coconut source)
            0, content[0] - width, _column_after(request, vp.vpLeft, width, content[0])),  #1138 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else clamp(  #1140 (line in Coconut source)
            0, content[1] - height, _row_after(request, vp.vpTop, height, content[1])))  #1141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrolled)  #1129 (line in Coconut source)


def _start_to_show(start: int, size: int, wanted: int, wanted_size: int) -> int:  #1146 (line in Coconut source)
    """Where to scroll to, for something to be seen: its start, if there isn't room for all of it."""  #1147 (line in Coconut source)
    return min(wanted, start + max(0, wanted + wanted_size - (start + size)))  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_to_show)  #1146 (line in Coconut source)


@_coconut_tco  #1151 (line in Coconut source)
def _showing(typ: ViewportType, vp: Viewport, request: VisibilityRequest) -> Viewport:  #1151 (line in Coconut source)
    width, height = vp.vpSize  #1152 (line in Coconut source)
    column, row = request.vrPosition.loc  #1153 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1154 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else _start_to_show(  #1155 (line in Coconut source)
            vp.vpLeft, width, column, request.vrSize[0]),  #1156 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else _start_to_show(  #1158 (line in Coconut source)
            vp.vpTop, height, row, request.vrSize[1]))  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_showing)  #1151 (line in Coconut source)


if TYPE_CHECKING:  #1164 (line in Coconut source)
    @_coconut_tco  #1164 (line in Coconut source)
    def _release(typ: ViewportType, width: int, height: int, p: Widget[T.Any]) -> Maybe[Widget[T.Any]]:  #1164 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1164 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1164 (line in Coconut source)
            if _coconut.isinstance(typ, _coconut.unhandled_data_type(Vertical, 0)[0] or Vertical) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Horizontal, 0)[0] or Horizontal) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Both, 0)[0] or Both):  #1164 (line in Coconut source)
                pass  #1164 (line in Coconut source)
            else:  #1164 (line in Coconut source)
                _coconut.match_must_be_total(typ)  #1164 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1172 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1173 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Both, 'Both', 0)  # type: _coconut_matched_fields  #1174 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Vertical, _coconut.typing.cast(Vertical, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1172 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_4):  #1172 (line in Coconut source)
            return vRelease(hLimit(width, p))  #1172 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Horizontal, _coconut.typing.cast(Horizontal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1173 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_5):  #1173 (line in Coconut source)
            return hRelease(vLimit(height, p))  #1173 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Both, _coconut.typing.cast(Both, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1174 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_6):  #1174 (line in Coconut source)
            return vRelease(p).__bind__(hRelease)  #1174 (line in Coconut source)


        raise _coconut.NotImplementedError  #1164 (line in Coconut source)
else:  #1164 (line in Coconut source)
    @_coconut_tco  #1164 (line in Coconut source)
    @_coconut_match_params('1 typ, width, height, p', {"typ": 'ViewportType', "width": 'int', "height": 'int', "p": 'Widget[T.Any]', "return": 'Maybe[Widget[T.Any]]'})  #1164 (line in Coconut source)
    def _release(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1164 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1164 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1164 (line in Coconut source)
        if not _coconut_match_check_3:  #1172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1172 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1172 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #1172 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #1172 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Vertical):  #1172 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1172 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_30  #1172 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #1172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1172 (line in Coconut source)
                            _coconut_match_check_3 = True  #1172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #1172 (line in Coconut source)
                        _coconut_match_check_3 = None  #1172 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, Vertical, 'Vertical', 0, ())  #1172 (line in Coconut source)
            if _coconut_match_check_3:  #1172 (line in Coconut source)
                width = _coconut_match_set_name_width  #1172 (line in Coconut source)
                p = _coconut_match_set_name_p  #1172 (line in Coconut source)

                return _coconut_tail_call_of(vRelease)(hLimit(width, p))  #1172 (line in Coconut source)

        if not _coconut_match_check_3:  #1173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1173 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1173 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #1173 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #1173 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Horizontal):  #1173 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1173 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_33  #1173 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_34  #1173 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #1173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1173 (line in Coconut source)
                            _coconut_match_check_3 = True  #1173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #1173 (line in Coconut source)
                        _coconut_match_check_3 = None  #1173 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, Horizontal, 'Horizontal', 0, ())  #1173 (line in Coconut source)
            if _coconut_match_check_3:  #1173 (line in Coconut source)
                height = _coconut_match_set_name_height  #1173 (line in Coconut source)
                p = _coconut_match_set_name_p  #1173 (line in Coconut source)

                return _coconut_tail_call_of(hRelease)(vLimit(height, p))  #1173 (line in Coconut source)

        if not _coconut_match_check_3:  #1174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1174 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1174 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #1174 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Both):  #1174 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Both, 'Both', 0)  # type: _coconut_matched_fields  #1174 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37  #1174 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #1174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1174 (line in Coconut source)
                            _coconut_match_check_3 = True  #1174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #1174 (line in Coconut source)
                        _coconut_match_check_3 = None  #1174 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, Both, 'Both', 0, ())  #1174 (line in Coconut source)
            if _coconut_match_check_3:  #1174 (line in Coconut source)
                p = _coconut_match_set_name_p  #1174 (line in Coconut source)

                return _coconut_tail_call_of(vRelease(p).__bind__)(hRelease)  #1174 (line in Coconut source)



        if not _coconut_match_check_3:  #1164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #1164 (line in Coconut source)




@_coconut_tco  #1177 (line in Coconut source)
def _with_viewport(  #1177 (line in Coconut source)
    name: T.Any,  #1178 (line in Coconut source)
    vp: Viewport,  #1179 (line in Coconut source)
    state: RenderState[T.Any]  #1180 (line in Coconut source)
    ) -> RenderState[T.Any]:  #1181 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(viewportMap=state.viewportMap | {name: vp})  #1182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_viewport)  #1177 (line in Coconut source)


_coconut_typevar_N_59 = _coconut.typing.TypeVar("_coconut_typevar_N_59", infer_variance=True)  #1185 (line in Coconut source)

@_coconut_tco  #1190 (line in Coconut source)
def viewport(name: _coconut_typevar_N_59, typ: ViewportType, p: Widget[_coconut_typevar_N_59]) -> Widget[_coconut_typevar_N_59]:  #1185 (line in Coconut source)
    """
    viewport :: (Ord n, Show n) => n -> ViewportType -> Widget n -> Widget n
    -- shows part of a widget that may be larger than there's room for; it's
    --  scrolled by viewportScroll(name), or to show what's visible in it
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(  #1191 (line in Coconut source)
        name,  #1192 (line in Coconut source)
        Widget(  #1193 (line in Coconut source)
            Greedy(),  #1194 (line in Coconut source)
            Greedy(),  #1195 (line in Coconut source)
            RenderM(lambda context, state: _draw_viewport(name, typ, p, context, state))))  #1196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewport)  #1185 (line in Coconut source)


@_coconut_tco  #1201 (line in Coconut source)
def _draw_viewport(  #1201 (line in Coconut source)
    name: T.Any,  #1202 (line in Coconut source)
    typ: ViewportType,  #1203 (line in Coconut source)
    p: Widget[T.Any],  #1204 (line in Coconut source)
    context: Context[T.Any],  #1205 (line in Coconut source)
    state: RenderState[T.Any]  #1206 (line in Coconut source)
    ) -> _Drawn:  #1207 (line in Coconut source)
    if name in state.observedNames:  #1208 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #1209 (line in Coconut source)
            f"Error: while rendering the interface, the name {name!r} was seen more than once. "  #1210 (line in Coconut source)
            + "Each of the viewports in an interface has to have a name of its own.")  #1211 (line in Coconut source)
    v_renderer = fromMaybe(verticalScrollbarRenderer, context.ctxVScrollBarRenderer)  #1213 (line in Coconut source)
    h_renderer = fromMaybe(horizontalScrollbarRenderer, context.ctxHScrollBarRenderer)  #1214 (line in Coconut source)
    size = width, height = (  #1215 (line in Coconut source)
        context.availWidth - (  #1216 (line in Coconut source)
            v_renderer.scrollbarWidthAllocation  #1217 (line in Coconut source)
            if (isinstance)(context.ctxVScrollBarOrientation, Just)  #1218 (line in Coconut source)
            else 0),  #1219 (line in Coconut source)
        context.availHeight - (  #1221 (line in Coconut source)
            h_renderer.scrollbarHeightAllocation  #1222 (line in Coconut source)
            if (isinstance)(context.ctxHScrollBarOrientation, Just) else 0))  #1223 (line in Coconut source)
    first = state.viewportMap.get(name, Viewport(0, 0, size, (0, 0)))._replace(  #1227 (line in Coconut source)
        vpSize=size)  #1228 (line in Coconut source)
    _coconut_match_result_0: Widget[T.Any]  #1230 (line in Coconut source)
    _coconut_case_match_to_0 = _release(typ, width, height, p)  #1230 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #1231 (line in Coconut source)
    if TYPE_CHECKING:  #1231 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #1231 (line in Coconut source)
        _coconut_match_set_name_free = _coconut_sentinel  #1231 (line in Coconut source)
        free = _coconut_sentinel  #1231 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #1231 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #1231 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #1231 (line in Coconut source)
            _coconut_match_set_name_free = _coconut_match_temp_39[0]  #1231 (line in Coconut source)
            _coconut_case_match_check_0 = True  #1231 (line in Coconut source)
    if _coconut_case_match_check_0:  #1231 (line in Coconut source)
        free = _coconut_match_set_name_free  #1231 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #1231 (line in Coconut source)
        _coconut_match_result_0 = free  #1231 (line in Coconut source)
    else:  #1232 (line in Coconut source)
        if TYPE_CHECKING:  #1232 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #1232 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1232 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #1232 (line in Coconut source)
                _coconut_case_match_check_0 = True  #1232 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #1232 (line in Coconut source)
            _coconut_match_result_0 = error(f"tried to embed a widget that takes all the room there is in the viewport {name!r}, "  #1232 (line in Coconut source)
                + "in a direction that it scrolls")  #1233 (line in Coconut source)
        else:  #1230 (line in Coconut source)
            if TYPE_CHECKING:  #1230 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1230 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1230 (line in Coconut source)
                    _coconut.match_already_handled()  #1230 (line in Coconut source)
                else:  #1230 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #1230 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #1230 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #1230 (line in Coconut source)
                raise _coconut_MatchError('released: Widget[T.Any] = match _release(typ, width, height, p):', _coconut_case_match_to_0)  #1230 (line in Coconut source)

    released: Widget[T.Any] = _coconut_match_result_0  #1230 (line in Coconut source)

    contents, drawn = released.render.run(  #1234 (line in Coconut source)
        context,  #1235 (line in Coconut source)
        _with_viewport(name, first, state)._replace(  #1236 (line in Coconut source)
            observedNames=state.observedNames | {name}))  #1237 (line in Coconut source)
    content_size = content_width, content_height = _image_size(contents)  #1240 (line in Coconut source)
    # (the last request to be made is the first in the list)
    requests = [request for n, request in reversed(state.rsScrollRequests) if n == name]  #1242 (line in Coconut source)
    scrolled = reduce(_coconut_partial(_scrolled, typ, content_size), requests, first)  #1243 (line in Coconut source)
    shown = reduce(_coconut_partial(_showing, typ), contents.visibilityRequests, scrolled)  #1244 (line in Coconut source)
    vp = shown._replace(  #1245 (line in Coconut source)
        vpTop=0 if content_height < height and not (isinstance)(typ, Horizontal) else shown.vpTop,  #1246 (line in Coconut source)
        vpLeft=0 if content_width < width and not (isinstance)(typ, Vertical) else shown.vpLeft,  #1247 (line in Coconut source)
        vpContentSize=content_size)  #1248 (line in Coconut source)
    after = _with_viewport(name, vp, drawn)  #1250 (line in Coconut source)
    part, final = fromMaybe(emptyWidget, _release(  #1251 (line in Coconut source)
        typ, width, height, cropLeftBy(vp.vpLeft, cropTopBy(vp.vpTop, drawnAs(contents)))  #1252 (line in Coconut source)
        )).render.run(context, after)  #1253 (line in Coconut source)
    if not imageWidth(part.image) and not imageHeight(part.image):  #1254 (line in Coconut source)
        blank = charFill(context.attr, " ", context.availWidth, context.availHeight)  #1255 (line in Coconut source)
        return emptyResult._replace(image=blank), final  #1256 (line in Coconut source)
    inside: Widget[T.Any] = Widget(Fixed(), Fixed(), RenderM(lambda c, s: (  #1257 (line in Coconut source)
        _crop_result(c, _crop_layers(c, s, part._replace(visibilityRequests=()))), s)))  #1258 (line in Coconut source)
    body = vLimit(height, hLimit(width, padBottom(Max(), padRight(Max(), inside))))  #1260 (line in Coconut source)
    _coconut_case_match_to_1 = context.ctxHScrollBarOrientation  #1261 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1262 (line in Coconut source)
    if TYPE_CHECKING:  #1262 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1262 (line in Coconut source)
        _coconut_match_set_name_h_side = _coconut_sentinel  #1262 (line in Coconut source)
        h_side = _coconut_sentinel  #1262 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #1262 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #1262 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #1262 (line in Coconut source)
            _coconut_match_set_name_h_side = _coconut_match_temp_41[0]  #1262 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1262 (line in Coconut source)
    if _coconut_case_match_check_1:  #1262 (line in Coconut source)
        h_side = _coconut_match_set_name_h_side  #1262 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1262 (line in Coconut source)
        if TYPE_CHECKING:  #1262 (line in Coconut source)
            assert _coconut.isinstance(context.ctxHScrollBarOrientation, Just)  #1262 (line in Coconut source)
        h_bar = _h_scrollbar(h_renderer, h_side, name, context, vp)  #1263 (line in Coconut source)
        with_h = vBox([h_bar, body] if h_side == OnTop() else [body, h_bar])  #1264 (line in Coconut source)
    else:  #1265 (line in Coconut source)
        if TYPE_CHECKING:  #1265 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1265 (line in Coconut source)
            assert not _coconut.isinstance(context.ctxHScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1265 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #1265 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1265 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #1265 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1265 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1265 (line in Coconut source)
            if TYPE_CHECKING:  #1265 (line in Coconut source)
                assert _coconut.isinstance(context.ctxHScrollBarOrientation, Nothing)  #1265 (line in Coconut source)
            with_h = body  #1265 (line in Coconut source)
        else:  #1261 (line in Coconut source)
            if TYPE_CHECKING:  #1261 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1261 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1261 (line in Coconut source)
                    _coconut.match_already_handled()  #1261 (line in Coconut source)
                else:  #1261 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #1261 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #1261 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #1261 (line in Coconut source)
                raise _coconut_MatchError('with_h = match context.ctxHScrollBarOrientation:', _coconut_case_match_to_1)  #1261 (line in Coconut source)

    _coconut_case_match_to_2 = context.ctxVScrollBarOrientation  #1266 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1267 (line in Coconut source)
    if TYPE_CHECKING:  #1267 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1267 (line in Coconut source)
        _coconut_match_set_name_v_side = _coconut_sentinel  #1267 (line in Coconut source)
        v_side = _coconut_sentinel  #1267 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #1267 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #1267 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #1267 (line in Coconut source)
            _coconut_match_set_name_v_side = _coconut_match_temp_43[0]  #1267 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1267 (line in Coconut source)
    if _coconut_case_match_check_2:  #1267 (line in Coconut source)
        v_side = _coconut_match_set_name_v_side  #1267 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1267 (line in Coconut source)
        if TYPE_CHECKING:  #1267 (line in Coconut source)
            assert _coconut.isinstance(context.ctxVScrollBarOrientation, Just)  #1267 (line in Coconut source)
        v_bar = _v_scrollbar(v_renderer, v_side, name, context, vp)  #1268 (line in Coconut source)
        with_both = hBox([v_bar, with_h] if v_side == OnLeft() else [with_h, v_bar])  #1269 (line in Coconut source)
    else:  #1270 (line in Coconut source)
        if TYPE_CHECKING:  #1270 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1270 (line in Coconut source)
            assert not _coconut.isinstance(context.ctxVScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #1270 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1270 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #1270 (line in Coconut source)
                _coconut_case_match_check_2 = True  #1270 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1270 (line in Coconut source)
            if TYPE_CHECKING:  #1270 (line in Coconut source)
                assert _coconut.isinstance(context.ctxVScrollBarOrientation, Nothing)  #1270 (line in Coconut source)
            with_both = with_h  #1270 (line in Coconut source)
        else:  #1266 (line in Coconut source)
            if TYPE_CHECKING:  #1266 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1266 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1266 (line in Coconut source)
                    _coconut.match_already_handled()  #1266 (line in Coconut source)
                else:  #1266 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #1266 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #1266 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #1266 (line in Coconut source)
                raise _coconut_MatchError('with_both = match context.ctxVScrollBarOrientation:', _coconut_case_match_to_2)  #1266 (line in Coconut source)

    return _coconut_tail_call_of(with_both.render.run)(context, final)  #1271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_viewport)  #1201 (line in Coconut source)


@_coconut_tco  #1274 (line in Coconut source)
def _part(  #1274 (line in Coconut source)
    name: T.Any,  #1275 (line in Coconut source)
    make: Maybe[T.Any],  #1276 (line in Coconut source)
    element: ClickableScrollbarElement,  #1277 (line in Coconut source)
    p: Widget[T.Any]  #1278 (line in Coconut source)
    ) -> Widget[T.Any]:  #1279 (line in Coconut source)
    """Part of a scroll bar, which can be clicked on if it has a name."""  #1280 (line in Coconut source)
    _coconut_case_match_to_3 = make  #1281 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #1282 (line in Coconut source)
    if TYPE_CHECKING:  #1282 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #1282 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #1282 (line in Coconut source)
        func = _coconut_sentinel  #1282 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #1282 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1282 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #1282 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_45[0]  #1282 (line in Coconut source)
            _coconut_case_match_check_3 = True  #1282 (line in Coconut source)
    if _coconut_case_match_check_3:  #1282 (line in Coconut source)
        func = _coconut_match_set_name_func  #1282 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #1282 (line in Coconut source)
        return _coconut_tail_call_of(clickable)(func(element, name), p)  #1282 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #1283 (line in Coconut source)
        if TYPE_CHECKING:  #1283 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1283 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #1283 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1283 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #1283 (line in Coconut source)
                _coconut_case_match_check_3 = True  #1283 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #1283 (line in Coconut source)
            return p  #1283 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #1281 (line in Coconut source)
        if TYPE_CHECKING:  #1281 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1281 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1281 (line in Coconut source)
                _coconut.match_already_handled()  #1281 (line in Coconut source)
            else:  #1281 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #1281 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #1281 (line in Coconut source)

    raise _coconut_MatchError('match make:', _coconut_case_match_to_3)  #1281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #1274 (line in Coconut source)


@_coconut_tco  #1286 (line in Coconut source)
def _v_scrollbar(  #1286 (line in Coconut source)
    renderer: VScrollbarRenderer[T.Any],  #1287 (line in Coconut source)
    side: VScrollBarOrientation,  #1288 (line in Coconut source)
    name: T.Any,  #1289 (line in Coconut source)
    context: Context[T.Any],  #1290 (line in Coconut source)
    vp: Viewport  #1291 (line in Coconut source)
    ) -> Widget[T.Any]:  #1292 (line in Coconut source)
    """verticalScrollbar"""  #1293 (line in Coconut source)
    return _coconut_tail_call_of(hLimit)(renderer.scrollbarWidthAllocation, (padRight if side == OnLeft() else padLeft)(Max(), _scrollbar(  #1294 (line in Coconut source)
        _down,  #1295 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxVScrollBarClickableConstr), (  #1296 (line in Coconut source)
            renderer.renderVScrollbarHandleBefore, renderer.renderVScrollbarHandleAfter  #1298 (line in Coconut source)
        ) if context.ctxVScrollBarShowHandles else None,  #1299 (line in Coconut source)
        renderer.renderVScrollbar,  #1300 (line in Coconut source)
        renderer.renderVScrollbarTrough,  #1301 (line in Coconut source)
        vp.vpSize[1],  #1302 (line in Coconut source)
        vp.vpTop,  #1303 (line in Coconut source)
        vp.vpContentSize[1])))  #1304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v_scrollbar)  #1286 (line in Coconut source)


@_coconut_tco  #1308 (line in Coconut source)
def _h_scrollbar(  #1308 (line in Coconut source)
    renderer: HScrollbarRenderer[T.Any],  #1309 (line in Coconut source)
    side: HScrollBarOrientation,  #1310 (line in Coconut source)
    name: T.Any,  #1311 (line in Coconut source)
    context: Context[T.Any],  #1312 (line in Coconut source)
    vp: Viewport  #1313 (line in Coconut source)
    ) -> Widget[T.Any]:  #1314 (line in Coconut source)
    """horizontalScrollbar"""  #1315 (line in Coconut source)
    return _coconut_tail_call_of(vLimit)(renderer.scrollbarHeightAllocation, (padBottom if side == OnTop() else padTop)(Max(), _scrollbar(  #1316 (line in Coconut source)
        _right,  #1317 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxHScrollBarClickableConstr), (  #1318 (line in Coconut source)
            renderer.renderHScrollbarHandleBefore, renderer.renderHScrollbarHandleAfter  #1320 (line in Coconut source)
        ) if context.ctxHScrollBarShowHandles else None,  #1321 (line in Coconut source)
        renderer.renderHScrollbar,  #1322 (line in Coconut source)
        renderer.renderHScrollbarTrough,  #1323 (line in Coconut source)
        vp.vpSize[0],  #1324 (line in Coconut source)
        vp.vpLeft,  #1325 (line in Coconut source)
        vp.vpContentSize[0])))  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_h_scrollbar)  #1308 (line in Coconut source)


@_coconut_tco  #1330 (line in Coconut source)
def _scrollbar(  #1330 (line in Coconut source)
    way: _Direction,  #1331 (line in Coconut source)
    part: T.Any,  #1332 (line in Coconut source)
    handles: _coconut.typing.Optional[(_coconut.typing.Tuple[Widget[T.Any], Widget[T.Any]])],  #1333 (line in Coconut source)
    bar: Widget[T.Any],  #1334 (line in Coconut source)
    trough: Widget[T.Any],  #1335 (line in Coconut source)
    size: int,  #1336 (line in Coconut source)
    offset: int,  #1337 (line in Coconut source)
    content: int  #1338 (line in Coconut source)
    ) -> Widget[T.Any]:  #1339 (line in Coconut source)
    @_coconut_tco  #1340 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #1340 (line in Coconut source)
        length = way.available(context)  #1341 (line in Coconut source)
        bar_size = min(length, max(1, round(size / content * length)))  #1342 (line in Coconut source)
        start = (  #1343 (line in Coconut source)
            0 if offset == 0  #1344 (line in Coconut source)
            else length - bar_size if offset == content - size  #1345 (line in Coconut source)
            else min(length - bar_size - 1, max(1, round(length * offset / content))))  #1346 (line in Coconut source)
        whole = way.limit(length, trough) if bar_size == length else _box(way, [  #1348 (line in Coconut source)
            part(  #1349 (line in Coconut source)
                SBTroughBefore(),  #1350 (line in Coconut source)
                withDefAttr(scrollbarTroughAttr, way.limit(start, trough))),  #1351 (line in Coconut source)
            part(SBBar(), withDefAttr(scrollbarAttr, way.limit(bar_size, bar))),  #1353 (line in Coconut source)
            part(  #1354 (line in Coconut source)
                SBTroughAfter(),  #1355 (line in Coconut source)
                withDefAttr(  #1356 (line in Coconut source)
                    scrollbarTroughAttr, way.limit(length - start - bar_size, trough)))])  #1357 (line in Coconut source)
        return _coconut_tail_call_of(whole.render.run)(context, state)  #1361 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1340 (line in Coconut source)


    sizes = (Fixed(), Greedy()) if way is _down else (Greedy(), Fixed())  #1363 (line in Coconut source)
    body = way.limit(size, trough) if content == 0 else Widget(*sizes, RenderM(draw))  #1364 (line in Coconut source)
    if handles is None:  #1365 (line in Coconut source)
        return body  #1366 (line in Coconut source)
    before, after = handles  #1367 (line in Coconut source)
    return _coconut_tail_call_of(_box)(way, [  #1368 (line in Coconut source)
        way.limit(1, part(SBHandleBefore(), withDefAttr(scrollbarHandleAttr, before))),  #1369 (line in Coconut source)
        body,  #1370 (line in Coconut source)
        way.limit(1, part(SBHandleAfter(), withDefAttr(scrollbarHandleAttr, after)))])  #1371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrollbar)  #1330 (line in Coconut source)


_coconut_typevar_N_60 = _coconut.typing.TypeVar("_coconut_typevar_N_60", infer_variance=True)  #1375 (line in Coconut source)

@_coconut_tco  #1379 (line in Coconut source)
def unsafeLookupViewport(name: _coconut_typevar_N_60) -> RenderM[_coconut_typevar_N_60, Maybe[Viewport]]:  #1375 (line in Coconut source)
    """
    unsafeLookupViewport :: Ord n => n -> RenderM n (Maybe Viewport)
    -- as it was in the last frame, unless it's been drawn already in this one
    """  #1379 (line in Coconut source)
    return _coconut_tail_call_of(getsRenderState)(  #1380 (line in Coconut source)
        lambda state: Just(state.viewportMap[name]) if name in state.viewportMap else nothing)  #1381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLookupViewport)  #1375 (line in Coconut source)


__all__ = [  #1385 (line in Coconut source)
    "drawnAs",  #1386 (line in Coconut source)
    "textWidth",  #1387 (line in Coconut source)
    "raw",  #1388 (line in Coconut source)
    "emptyWidget",  #1389 (line in Coconut source)
    "txt",  #1390 (line in Coconut source)
    "str_",  #1391 (line in Coconut source)
    "char",  #1392 (line in Coconut source)
    "txtWrap",  #1393 (line in Coconut source)
    "txtWrapWith",  #1394 (line in Coconut source)
    "strWrap",  #1395 (line in Coconut source)
    "strWrapWith",  #1396 (line in Coconut source)
    "fill",  #1397 (line in Coconut source)
    "hyperlink",  #1398 (line in Coconut source)
    "withBorderStyle",  #1399 (line in Coconut source)
    "joinBorders",  #1400 (line in Coconut source)
    "separateBorders",  #1401 (line in Coconut source)
    "freezeBorders",  #1402 (line in Coconut source)
    "withAttr",  #1403 (line in Coconut source)
    "updateAttrMap",  #1404 (line in Coconut source)
    "modifyDefAttr",  #1405 (line in Coconut source)
    "withDefAttr",  #1406 (line in Coconut source)
    "forceAttr",  #1407 (line in Coconut source)
    "forceAttrAllowStyle",  #1408 (line in Coconut source)
    "overrideAttr",  #1409 (line in Coconut source)
    "hLimit",  #1410 (line in Coconut source)
    "vLimit",  #1411 (line in Coconut source)
    "hLimitPercent",  #1412 (line in Coconut source)
    "vLimitPercent",  #1413 (line in Coconut source)
    "setAvailableSize",  #1414 (line in Coconut source)
    "hRelease",  #1415 (line in Coconut source)
    "vRelease",  #1416 (line in Coconut source)
    "vBox",  #1417 (line in Coconut source)
    "hBox",  #1418 (line in Coconut source)
    "Padding",  #1419 (line in Coconut source)
    "padLeft",  #1420 (line in Coconut source)
    "padRight",  #1421 (line in Coconut source)
    "padTop",  #1422 (line in Coconut source)
    "padBottom",  #1423 (line in Coconut source)
    "padLeftRight",  #1424 (line in Coconut source)
    "padTopBottom",  #1425 (line in Coconut source)
    "padAll",  #1426 (line in Coconut source)
    "translateLayer",  #1427 (line in Coconut source)
    "clampLayerToScreen",  #1428 (line in Coconut source)
    "layerRelativeTo",  #1429 (line in Coconut source)
    "above",  #1430 (line in Coconut source)
    "cropLeftBy",  #1431 (line in Coconut source)
    "cropTopBy",  #1432 (line in Coconut source)
    "cropRightBy",  #1433 (line in Coconut source)
    "cropBottomBy",  #1434 (line in Coconut source)
    "cropLeftTo",  #1435 (line in Coconut source)
    "cropRightTo",  #1436 (line in Coconut source)
    "cropTopTo",  #1437 (line in Coconut source)
    "cropBottomTo",  #1438 (line in Coconut source)
    "reportExtent",  #1439 (line in Coconut source)
    "clickable",  #1440 (line in Coconut source)
    "showCursor",  #1441 (line in Coconut source)
    "putCursor",  #1442 (line in Coconut source)
    "visible",  #1443 (line in Coconut source)
    "visibleRegion",  #1444 (line in Coconut source)
    "cached",  #1445 (line in Coconut source)
    "withVScrollBars",  #1446 (line in Coconut source)
    "withHScrollBars",  #1447 (line in Coconut source)
    "withVScrollBarHandles",  #1448 (line in Coconut source)
    "withHScrollBarHandles",  #1449 (line in Coconut source)
    "withVScrollBarRenderer",  #1450 (line in Coconut source)
    "withHScrollBarRenderer",  #1451 (line in Coconut source)
    "withClickableVScrollBars",  #1452 (line in Coconut source)
    "withClickableHScrollBars",  #1453 (line in Coconut source)
    "verticalScrollbarRenderer",  #1454 (line in Coconut source)
    "horizontalScrollbarRenderer",  #1455 (line in Coconut source)
    "scrollbarAttr",  #1456 (line in Coconut source)
    "scrollbarTroughAttr",  #1457 (line in Coconut source)
    "scrollbarHandleAttr",  #1458 (line in Coconut source)
    "viewport",  #1459 (line in Coconut source)
    "unsafeLookupViewport", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U3d_U3e",  #1460 (line in Coconut source)
    "Pad",  #1463 (line in Coconut source)
    "Max"]  #1464 (line in Coconut source)
