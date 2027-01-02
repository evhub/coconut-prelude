#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b729daa

# Compiled with Coconut version 3.4.0-post_dev144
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
from prelude.Brick.Types.Common import BorderStyle  #37 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #37 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #37 (line in Coconut source)
from prelude.Brick.Types.Internal import Both  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import ClickableScrollbarElement  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Horizontal  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollbarRenderer  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBarOrientation  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollBy  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollPage  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToBeginning  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import HScrollToEnd  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import OnLeft  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import OnTop  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Reposition  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SBBar  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleAfter  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SBHandleBefore  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughAfter  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SBTroughBefore  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import ScrollRequest  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SetLeft  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import SetTop  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Size  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Up  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Vertical  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Viewport  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import ViewportType  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VisibilityRequest  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollbarRenderer  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBarOrientation  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollBy  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollPage  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToBeginning  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import VScrollToEnd  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import addTranslationOffset  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import emptyResult  #38 (line in Coconut source)
from prelude.Brick.Types.Internal import getsRenderState  #38 (line in Coconut source)
from prelude.Brick.Util import clamp  #86 (line in Coconut source)
from prelude.Brick.Widgets.Internal import _crop_result  #87 (line in Coconut source)
from prelude.Brick.Widgets.Internal import cropToContext  #87 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderDynBorder  #87 (line in Coconut source)
from prelude.Data.IMap import IMap  #88 (line in Coconut source)
from prelude.Data.IMap import Run  #88 (line in Coconut source)
from prelude.Data.IMap import intersectionWith  #88 (line in Coconut source)
from prelude.Data.IMap import mapMaybe  #88 (line in Coconut source)
from prelude.Data.IMap import empty as _no_runs  #89 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #90 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcswidth  #91 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #91 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #92 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withURL  #92 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import Image  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropBottom  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropLeft  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropRight  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import cropTop  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import emptyImage  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import horizCat  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import string  #93 (line in Coconut source)
from prelude.Graphics.Vty.Image import vertCat  #93 (line in Coconut source)
from prelude.Text.Wrap import WrapSettings  #106 (line in Coconut source)
from prelude.Text.Wrap import defaultWrapSettings  #106 (line in Coconut source)
from prelude.Text.Wrap import wrapTextToLines  #106 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])', _coconut.globals())  #108 (line in Coconut source)



# (these keep one widget inside another to a few calls, instead of a chain of
#  binds)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def _like(p: Widget[_coconut_typevar_N_0], draw: _coconut.typing.Callable[[Context[_coconut_typevar_N_0], RenderState[_coconut_typevar_N_0]], _Drawn]) -> Widget[_coconut_typevar_N_0]:  #115 (line in Coconut source)
    """Something of the same sizes as a widget."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, RenderM(draw))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #115 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def _within(change: _coconut.typing.Callable[[Context[_coconut_typevar_N_1]], Context[_coconut_typevar_N_1]], p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #120 (line in Coconut source)
    """A widget, drawn in another context."""  #121 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: p.render.run(change(context), state))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #120 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def _after(change: _coconut.typing.Callable[[Result[_coconut_typevar_N_2]], Result[_coconut_typevar_N_2]], p: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #125 (line in Coconut source)
    """A widget, with something done to what it was drawn as."""  #126 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, p.render.__fmap__(change))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #125 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def drawnAs(result: Result[_coconut_typevar_N_3]) -> Widget[_coconut_typevar_N_3]:  #130 (line in Coconut source)
    """Widget Fixed Fixed (return result) -- what's been drawn already"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), RenderM.__pure__(result))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawnAs)  #130 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _picture(h: Size, v: Size, draw: _coconut.typing.Callable[[Context[T.Any]], Image]) -> Widget[T.Any]:  #135 (line in Coconut source)
    """A widget that's only an image."""  #136 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(  #137 (line in Coconut source)
        h,  #138 (line in Coconut source)
        v,  #139 (line in Coconut source)
        RenderM(lambda context, state: (emptyResult._replace(image=draw(context)), state)))  #140 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picture)  #135 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def textWidth(text: str) -> int:  #147 (line in Coconut source)
    """textWidth :: TextWidth a => a -> Int -- how many columns it takes"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(safeWcswidth)(text)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWidth)  #147 (line in Coconut source)


def _take_columns(width: int, text: str) -> str:  #152 (line in Coconut source)
    """As much of a line as fits."""  #153 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #156 (line in Coconut source)
    else:  #154 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #154 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_set_name_used = _coconut.unmatched  #154 (line in Coconut source)
                used = _coconut.unmatched  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #154 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            _coconut_match_set_name_used = _coconut_match_temp_0[1]  #154 (line in Coconut source)
            if _coconut_match_kwargs:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, used))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            used = _coconut_match_set_name_used  #154 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, used))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
            return used <= width  #156 (line in Coconut source)

    return text[:width] if text.isascii() and text.isprintable() else (  #154 (line in Coconut source)
        "".join(  #158 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #157 (line in Coconut source)
        (takewhile)((((lambda _coconut_lambda_arg_0: ([(used <= width) for [_coconut_wildcard, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #156 (line in Coconut source)
        zip(text, scan((_coconut.operator.add), map(safeWcwidth, text))))]))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_columns)  #152 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #162 (line in Coconut source)
    return text.split("\n")[  #162 (line in Coconut source)
        :None if text and not text.endswith("\n") else -1]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #162 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _block(attr: Attr, lines: T.List[str]) -> Image:  #167 (line in Coconut source)
    """Lines, padded to the width of the longest."""  #168 (line in Coconut source)
    widths = [textWidth(line) for line in lines]  #169 (line in Coconut source)
    longest = max(widths, default=0)  #170 (line in Coconut source)
    return _coconut_tail_call_of(vertCat)([  #171 (line in Coconut source)
            string(attr, line + " " * (longest - width))  #173 (line in Coconut source)
            for line, width in zip(lines, widths)])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def raw(image: Image) -> Widget[T.Any]:  #179 (line in Coconut source)
    """raw :: Image -> Widget n -- an image from vty"""  #180 (line in Coconut source)
    return _coconut_tail_call_of(drawnAs)(emptyResult._replace(image=image))  #181 (line in Coconut source)


#: emptyWidget :: Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #179 (line in Coconut source)


emptyWidget: Widget[T.Any] = raw(emptyImage)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def txt(text: str) -> Widget[T.Any]:  #188 (line in Coconut source)
    """
    txt :: Text -> Widget n
    -- lines of text, as wide as the longest; tabs should be replaced first
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: _block(  #193 (line in Coconut source)
        context.attr, [  #194 (line in Coconut source)
            _take_columns(context.availWidth, line) or " "  #196 (line in Coconut source)
            for line in _lines(text)[:max(0, context.availHeight)]]))  #197 (line in Coconut source)


#: str :: String -> Widget n -- the same as txt here (without the underscore, it would hide Python's str)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txt)  #188 (line in Coconut source)


str_ = txt  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def char(c: str) -> Widget[T.Any]:  #206 (line in Coconut source)
    """char :: Char -> Widget n"""  #207 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(Fixed(), Fixed(), lambda context: string(context.attr, c))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #206 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def txtWrap(text: str) -> Widget[T.Any]:  #211 (line in Coconut source)
    """txtWrap :: Text -> Widget n -- with its lines broken to fit"""  #212 (line in Coconut source)
    return _coconut_tail_call_of(txtWrapWith)(defaultWrapSettings, text)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrap)  #211 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def txtWrapWith(settings: WrapSettings, text: str) -> Widget[T.Any]:  #216 (line in Coconut source)
    """txtWrapWith :: WrapSettings -> Text -> Widget n"""  #217 (line in Coconut source)

    @_coconut_tco  #219 (line in Coconut source)
    def draw(context: Context[T.Any]) -> Image:  #219 (line in Coconut source)
        block = _block(  #220 (line in Coconut source)
            context.attr, [  #221 (line in Coconut source)
                line or " "  #223 (line in Coconut source)
                for line in wrapTextToLines(settings, context.availWidth, text)])  #224 (line in Coconut source)
        padding = charFill(  #227 (line in Coconut source)
            context.attr, " ", context.availWidth - imageWidth(block), imageHeight(block))  #228 (line in Coconut source)
        return _coconut_tail_call_of(horizCat)([block, padding])  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "Image": lambda: Image})  #219 (line in Coconut source)


    return _coconut_tail_call_of(_picture)(Greedy(), Fixed(), draw)  #232 (line in Coconut source)


#: strWrap, strWrapWith :: String -> Widget n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(txtWrapWith)  #216 (line in Coconut source)


strWrap = txtWrap  #236 (line in Coconut source)
strWrapWith = txtWrapWith  #237 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def fill(c: str) -> Widget[T.Any]:  #240 (line in Coconut source)
    """fill :: Char -> Widget n -- all the room that there is"""  #241 (line in Coconut source)
    return _coconut_tail_call_of(_picture)(  #242 (line in Coconut source)
        Greedy(),  #243 (line in Coconut source)
        Greedy(),  #244 (line in Coconut source)
        lambda context: charFill(context.attr, c, context.availWidth, context.availHeight))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #240 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def hyperlink(url: str, p: Widget[_coconut_typevar_N_4]) -> Widget[_coconut_typevar_N_4]:  #249 (line in Coconut source)
    """hyperlink :: Text -> Widget n -> Widget n -- if the terminal can, with setMode(output, Hyperlink(), True)"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(_within)(  #251 (line in Coconut source)
        lambda context: context._replace(  #252 (line in Coconut source)
            ctxAttrMap=setDefaultAttr((withURL)(context.attr, url), context.ctxAttrMap)),  #253 (line in Coconut source)
        p)  #255 (line in Coconut source)


# How things look:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #249 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def withBorderStyle(borders: BorderStyle, p: Widget[_coconut_typevar_N_5]) -> Widget[_coconut_typevar_N_5]:  #262 (line in Coconut source)
    """withBorderStyle :: BorderStyle -> Widget n -> Widget n -- for the borders in it"""  #263 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxBorderStyle=borders), p)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBorderStyle)  #262 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def joinBorders(p: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #267 (line in Coconut source)
    """joinBorders :: Widget n -> Widget n -- the borders in it that touch become one"""  #268 (line in Coconut source)
    return _coconut_tail_call_of(_within)(((lambda _coconut_obj: _coconut_obj._replace(ctxDynBorders=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", ctxDynBorders=True)), p)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBorders)  #267 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def separateBorders(p: Widget[_coconut_typevar_N_7]) -> Widget[_coconut_typevar_N_7]:  #272 (line in Coconut source)
    """separateBorders :: Widget n -> Widget n -- the borders in it don't join"""  #273 (line in Coconut source)
    return _coconut_tail_call_of(_within)(((lambda _coconut_obj: _coconut_obj._replace(ctxDynBorders=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", ctxDynBorders=False)), p)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separateBorders)  #272 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def freezeBorders(p: Widget[_coconut_typevar_N_8]) -> Widget[_coconut_typevar_N_8]:  #277 (line in Coconut source)
    """freezeBorders :: Widget n -> Widget n -- the borders in it don't join those outside"""  #278 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: result._replace(borders=clear(result.borders)), p)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeBorders)  #277 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def withAttr(name: AttrName, p: Widget[_coconut_typevar_N_9]) -> Widget[_coconut_typevar_N_9]:  #282 (line in Coconut source)
    """withAttr :: AttrName -> Widget n -> Widget n -- text in it looks as the name says, if it has no name of its own"""  #283 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrName=name), p)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttr)  #282 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def updateAttrMap(func: _coconut.typing.Callable[[AttrMap], AttrMap], p: Widget[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #287 (line in Coconut source)
    """updateAttrMap :: (AttrMap -> AttrMap) -> Widget n -> Widget n"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxAttrMap=func(context.ctxAttrMap)), p)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAttrMap)  #287 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def modifyDefAttr(func: _coconut.typing.Callable[[Attr], Attr], p: Widget[_coconut_typevar_N_11]) -> Widget[_coconut_typevar_N_11]:  #292 (line in Coconut source)
    """modifyDefAttr :: (Attr -> Attr) -> Widget n -> Widget n"""  #293 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(func(getDefaultAttr(attrs)), attrs), p)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDefAttr)  #292 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def withDefAttr(name: AttrName, p: Widget[_coconut_typevar_N_12]) -> Widget[_coconut_typevar_N_12]:  #297 (line in Coconut source)
    """withDefAttr :: AttrName -> Widget n -> Widget n -- the default for everything in it"""  #298 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: setDefaultAttr(attrMapLookup(name, attrs), attrs), p)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefAttr)  #297 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def forceAttr(name: AttrName, p: Widget[_coconut_typevar_N_13]) -> Widget[_coconut_typevar_N_13]:  #302 (line in Coconut source)
    """forceAttr :: AttrName -> Widget n -> Widget n -- everything in it, whatever it says"""  #303 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMap(attrMapLookup(name, attrs)), p)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttr)  #302 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def forceAttrAllowStyle(name: AttrName, p: Widget[_coconut_typevar_N_14]) -> Widget[_coconut_typevar_N_14]:  #307 (line in Coconut source)
    """forceAttrAllowStyle :: AttrName -> Widget n -> Widget n -- everything but its styles"""  #308 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(lambda attrs: forceAttrMapAllowStyle(attrMapLookup(name, attrs), attrs), p)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrAllowStyle)  #307 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def overrideAttr(target: AttrName, from_: AttrName, p: Widget[_coconut_typevar_N_15]) -> Widget[_coconut_typevar_N_15]:  #312 (line in Coconut source)
    """overrideAttr :: AttrName -> AttrName -> Widget n -> Widget n -- the first looks as the second does"""  #313 (line in Coconut source)
    return _coconut_tail_call_of(updateAttrMap)(_coconut_partial(mapAttrName, from_, target), p)  #314 (line in Coconut source)


# Limits:


#: How large something can be if nothing limits it.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(overrideAttr)  #312 (line in Coconut source)


_unrestricted = 100000  #321 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def hLimit(width: int, p: Widget[_coconut_typevar_N_16]) -> Widget[_coconut_typevar_N_16]:  #324 (line in Coconut source)
    """hLimit :: Int -> Widget n -> Widget n -- no wider than this, which makes it Fixed"""  #325 (line in Coconut source)
    if width <= 0:  #326 (line in Coconut source)
        return emptyWidget  #326 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #326 (line in Coconut source)
        lambda context: context._replace(availWidth=min(width, context.availWidth)),  #327 (line in Coconut source)
        cropToContext(p)  #328 (line in Coconut source)
        ).render)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimit)  #324 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def vLimit(height: int, p: Widget[_coconut_typevar_N_17]) -> Widget[_coconut_typevar_N_17]:  #332 (line in Coconut source)
    """vLimit :: Int -> Widget n -> Widget n -- no taller than this"""  #333 (line in Coconut source)
    if height <= 0:  #334 (line in Coconut source)
        return emptyWidget  #334 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #334 (line in Coconut source)
        lambda context: context._replace(availHeight=min(height, context.availHeight)),  #335 (line in Coconut source)
        cropToContext(p)  #336 (line in Coconut source)
        ).render)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimit)  #332 (line in Coconut source)


def _percent(percent: int, available: int) -> int:  #340 (line in Coconut source)
    return min(  #340 (line in Coconut source)
        available, round(available * clamp(0, 100, percent) / 100))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #340 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def hLimitPercent(percent: int, p: Widget[_coconut_typevar_N_18]) -> Widget[_coconut_typevar_N_18]:  #345 (line in Coconut source)
    """hLimitPercent :: Int -> Widget n -> Widget n"""  #346 (line in Coconut source)
    if percent <= 0:  #347 (line in Coconut source)
        return emptyWidget  #347 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), p.vSize, _within(  #347 (line in Coconut source)
        lambda context: context._replace(availWidth=_percent(percent, context.availWidth)),  #348 (line in Coconut source)
        cropToContext(p)  #349 (line in Coconut source)
        ).render)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hLimitPercent)  #345 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def vLimitPercent(percent: int, p: Widget[_coconut_typevar_N_19]) -> Widget[_coconut_typevar_N_19]:  #353 (line in Coconut source)
    """vLimitPercent :: Int -> Widget n -> Widget n"""  #354 (line in Coconut source)
    if percent <= 0:  #355 (line in Coconut source)
        return emptyWidget  #355 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(p.hSize, Fixed(), _within(  #355 (line in Coconut source)
        lambda context: context._replace(availHeight=_percent(percent, context.availHeight)),  #356 (line in Coconut source)
        cropToContext(p)  #357 (line in Coconut source)
        ).render)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vLimitPercent)  #353 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def setAvailableSize(size: (_coconut.typing.Tuple[int, int]), p: Widget[_coconut_typevar_N_20]) -> Widget[_coconut_typevar_N_20]:  #361 (line in Coconut source)
    """setAvailableSize :: (Int, Int) -> Widget n -> Widget n -- even if it's more than there is"""  #362 (line in Coconut source)
    if min(size) <= 0:  #363 (line in Coconut source)
        return emptyWidget  #363 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), _within(  #363 (line in Coconut source)
        lambda context: context._replace(availWidth=size[0], availHeight=size[1]),  #364 (line in Coconut source)
        cropToContext(p)  #365 (line in Coconut source)
        ).render)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAvailableSize)  #361 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def hRelease(p: Widget[_coconut_typevar_N_21]) -> Maybe[Widget[_coconut_typevar_N_21]]:  #369 (line in Coconut source)
    """hRelease :: Widget n -> Maybe (Widget n) -- as wide as it needs, if it isn't Greedy"""  #370 (line in Coconut source)
    if (isinstance)(p.hSize, Fixed):  #373 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(Greedy(), p.vSize, _within(  #371 (line in Coconut source)
            lambda context: context._replace(availWidth=_unrestricted), p  #372 (line in Coconut source)
            ).render))  #373 (line in Coconut source)
    return nothing  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRelease)  #369 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def vRelease(p: Widget[_coconut_typevar_N_22]) -> Maybe[Widget[_coconut_typevar_N_22]]:  #376 (line in Coconut source)
    """vRelease :: Widget n -> Maybe (Widget n)"""  #377 (line in Coconut source)
    if (isinstance)(p.vSize, Fixed):  #380 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Widget(p.hSize, Greedy(), _within(  #378 (line in Coconut source)
            lambda context: context._replace(availHeight=_unrestricted), p  #379 (line in Coconut source)
            ).render))  #380 (line in Coconut source)
    return nothing  #380 (line in Coconut source)


# Rows and columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vRelease)  #376 (line in Coconut source)


class _Direction(_coconut.NamedTuple("_Direction", [("limit", 'T.Any'), ("size", '_coconut.typing.Callable[[Widget[T.Any]], Size]'), ("available", '_coconut.typing.Callable[[Context[T.Any]], int]'), ("along", '_coconut.typing.Callable[[Image], int]'), ("across", '_coconut.typing.Callable[[Image], int]'), ("join", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("joinAcross", '_coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]'), ("pad", '_coconut.typing.Callable[[Attr, int, Image], Image]'), ("place", '_coconut.typing.Callable[[int, int], Location]'), ("before", 'str'), ("after", 'str'), ("cutBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossBefore", '_coconut.typing.Callable[[int, Image], Image]'), ("cutAcrossAfter", '_coconut.typing.Callable[[int, Image], Image]'), ("lookAcross", '_coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]'), ("insertAcross", 'T.Any')])):  #386 (line in Coconut source)
    """
    What's different between a row and a column: along is the way that things
    are put together; the cuts keep, of an image, what's before a place, or
    what's after it.
    """  #409 (line in Coconut source)


    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross')  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        limit: T.Any  #386 (line in Coconut source)
        size: _coconut.typing.Callable[[Widget[T.Any]], Size]  #386 (line in Coconut source)
        available: _coconut.typing.Callable[[Context[T.Any]], int]  #386 (line in Coconut source)
        along: _coconut.typing.Callable[[Image], int]  #386 (line in Coconut source)
        across: _coconut.typing.Callable[[Image], int]  #386 (line in Coconut source)
        join: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #386 (line in Coconut source)
        joinAcross: _coconut.typing.Callable[[_coconut.typing.Iterable[Image]], Image]  #386 (line in Coconut source)
        pad: _coconut.typing.Callable[[Attr, int, Image], Image]  #386 (line in Coconut source)
        place: _coconut.typing.Callable[[int, int], Location]  #386 (line in Coconut source)
        before: str  #386 (line in Coconut source)
        after: str  #386 (line in Coconut source)
        cutBefore: _coconut.typing.Callable[[int, Image], Image]  #386 (line in Coconut source)
        cutAfter: _coconut.typing.Callable[[int, Image], Image]  #386 (line in Coconut source)
        cutAcrossBefore: _coconut.typing.Callable[[int, Image], Image]  #386 (line in Coconut source)
        cutAcrossAfter: _coconut.typing.Callable[[int, Image], Image]  #386 (line in Coconut source)
        lookAcross: _coconut.typing.Callable[[int, BorderMap[DynBorder]], IMap[DynBorder]]  #386 (line in Coconut source)
        insertAcross: T.Any  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, size, available, along, across, join, joinAcross, pad, place, before, after, cutBefore, cutAfter, cutAcrossBefore, cutAcrossAfter, lookAcross, insertAcross,) = _coconut.data_field_getters(17)  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'size', 'available', 'along', 'across', 'join', 'joinAcross', 'pad', 'place', 'before', 'after', 'cutBefore', 'cutAfter', 'cutAcrossBefore', 'cutAcrossAfter', 'lookAcross', 'insertAcross'))  #386 (line in Coconut source)

_down = _Direction(  #412 (line in Coconut source)
    limit=vLimit,  #413 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.vSize) if TYPE_CHECKING else _coconut.operator.attrgetter("vSize")),  #414 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availHeight) if TYPE_CHECKING else _coconut.operator.attrgetter("availHeight")),  #415 (line in Coconut source)
    along=imageHeight,  #416 (line in Coconut source)
    across=imageWidth,  #417 (line in Coconut source)
    join=vertCat,  #418 (line in Coconut source)
    joinAcross=horizCat,  #419 (line in Coconut source)
    pad=lambda attr, by, image: horizCat(  #420 (line in Coconut source)
        [image, charFill(attr, " ", by, imageHeight(image))]),  #421 (line in Coconut source)
    place=lambda along, across: Location(across, along),  #423 (line in Coconut source)
    before="eTop",  #424 (line in Coconut source)
    after="eBottom",  #425 (line in Coconut source)
    cutBefore=cropBottom,  #426 (line in Coconut source)
    cutAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #427 (line in Coconut source)
    cutAcrossBefore=cropRight,  #428 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #429 (line in Coconut source)
    lookAcross=lookupRow,  #430 (line in Coconut source)
    insertAcross=insertH)  #431 (line in Coconut source)

_right = _Direction(  #434 (line in Coconut source)
    limit=hLimit,  #435 (line in Coconut source)
    size=((lambda _coconut_obj: _coconut_obj.hSize) if TYPE_CHECKING else _coconut.operator.attrgetter("hSize")),  #436 (line in Coconut source)
    available=((lambda _coconut_obj: _coconut_obj.availWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("availWidth")),  #437 (line in Coconut source)
    along=imageWidth,  #438 (line in Coconut source)
    across=imageHeight,  #439 (line in Coconut source)
    join=horizCat,  #440 (line in Coconut source)
    joinAcross=vertCat,  #441 (line in Coconut source)
    pad=lambda attr, by, image: vertCat(  #442 (line in Coconut source)
        [image, charFill(attr, " ", imageWidth(image), by)]),  #443 (line in Coconut source)
    place=lambda along, across: Location(along, across),  #445 (line in Coconut source)
    before="eLeft",  #446 (line in Coconut source)
    after="eRight",  #447 (line in Coconut source)
    cutBefore=cropRight,  #448 (line in Coconut source)
    cutAfter=lambda n, image: cropLeft(imageWidth(image) - n, image),  #449 (line in Coconut source)
    cutAcrossBefore=cropBottom,  #450 (line in Coconut source)
    cutAcrossAfter=lambda n, image: cropTop(imageHeight(image) - n, image),  #451 (line in Coconut source)
    lookAcross=lookupCol,  #452 (line in Coconut source)
    insertAcross=insertV)  #453 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def vBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_23]]) -> Widget[_coconut_typevar_N_23]:  #457 (line in Coconut source)
    """vBox :: [Widget n] -> Widget n -- a column, which is faster than many <=>"""  #458 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_down, list(widgets))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vBox)  #457 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #462 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def hBox(widgets: _coconut.typing.Iterable[Widget[_coconut_typevar_N_24]]) -> Widget[_coconut_typevar_N_24]:  #462 (line in Coconut source)
    """hBox :: [Widget n] -> Widget n -- a row, which is faster than many <+>"""  #463 (line in Coconut source)
    return _coconut_tail_call_of(_box)(_right, list(widgets))  #464 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(hBox)  #462 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(left: Widget[T.Any], right: Widget[T.Any]) -> Widget[T.Any]:  #471 (line in Coconut source)
    """(<+>) :: Widget n -> Widget n -> Widget n -- side by side"""  #472 (line in Coconut source)
    return _coconut_tail_call_of(hBox)([left, right])  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #471 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _coconut_op_U3c_U3d_U3e(top: Widget[T.Any], bottom: Widget[T.Any]) -> Widget[T.Any]:  #476 (line in Coconut source)
    """(<=>) :: Widget n -> Widget n -> Widget n -- one above the other"""  #477 (line in Coconut source)
    return _coconut_tail_call_of(vBox)([top, bottom])  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3d_U3e)  #476 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _largest(sizes: _coconut.typing.Iterable[Size]) -> Size:  #481 (line in Coconut source)
    if any(((isinstance)(s, Greedy) for s in sizes)):  #482 (line in Coconut source)
        return _coconut_tail_call_of(Greedy)()  #482 (line in Coconut source)
    return _coconut_tail_call_of(Fixed)()  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_largest)  #481 (line in Coconut source)


if TYPE_CHECKING:  #486 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def _box(way: _Direction, widgets: T.List[Widget[T.Any]]) -> Widget[T.Any]:  #486 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((widgets,)))  #488 (line in Coconut source)
        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 0:  #488 (line in Coconut source)
            return emptyWidget  #488 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((widgets,)))  #489 (line in Coconut source)
        if _coconut.isinstance(widgets, _coconut.abc.Sequence) and _coconut.len(widgets) == 1:  #489 (line in Coconut source)
            p = widgets[0]  # pyright: ignore[reportGeneralTypeIssues]  #489 (line in Coconut source)
            return p  #489 (line in Coconut source)
        return Widget(  #490 (line in Coconut source)
            _largest((w.hSize for w in widgets)),  #491 (line in Coconut source)
            _largest((w.vSize for w in widgets)),  #492 (line in Coconut source)
            RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #493 (line in Coconut source)


else:  #486 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    @_coconut_match_params('0 way, widgets', {"way": '_Direction', "widgets": 'T.List[Widget[T.Any]]', "return": 'Widget[T.Any]'})  #486 (line in Coconut source)
    def _box(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #486 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #486 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #486 (line in Coconut source)
        if not _coconut_match_check_0:  #488 (line in Coconut source)
            if not TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #488 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #488 (line in Coconut source)
                if _coconut_match_args_len == 2:  #488 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #488 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #488 (line in Coconut source)
                        if not _coconut_match_kwargs:  #488 (line in Coconut source)
                            _coconut_match_check_0 = True  #488 (line in Coconut source)
                if _coconut_match_check_0:  #488 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #488 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #488 (line in Coconut source)

                    return emptyWidget  #488 (line in Coconut source)

        if not _coconut_match_check_0:  #489 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #489 (line in Coconut source)
                if _coconut_match_args_len == 2:  #489 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #489 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1):  #489 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_2[0]  #489 (line in Coconut source)
                        if not _coconut_match_kwargs:  #489 (line in Coconut source)
                            _coconut_match_check_0 = True  #489 (line in Coconut source)
                if _coconut_match_check_0:  #489 (line in Coconut source)
                    p = _coconut_match_set_name_p  #489 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #489 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [p])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #489 (line in Coconut source)

                    return p  #489 (line in Coconut source)

        if not _coconut_match_check_0:  #490 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("widgets" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #490 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("widgets")  #490 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_3  #490 (line in Coconut source)
                _coconut_match_set_name_widgets = _coconut_match_temp_4  #490 (line in Coconut source)
                if not _coconut_match_kwargs:  #490 (line in Coconut source)
                    _coconut_match_check_0 = True  #490 (line in Coconut source)
            if _coconut_match_check_0:  #490 (line in Coconut source)
                way = _coconut_match_set_name_way  #490 (line in Coconut source)
                widgets = _coconut_match_set_name_widgets  #490 (line in Coconut source)

                return _coconut_tail_call_of(Widget)(  #490 (line in Coconut source)
                    _largest((w.hSize for w in widgets)),  #491 (line in Coconut source)
                    _largest((w.vSize for w in widgets)),  #492 (line in Coconut source)
                    RenderM(lambda context, state: _draw_box(way, widgets, context, state)))  #493 (line in Coconut source)



        if _coconut_match_check_0 is False:  #486 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _box', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)




def _draw_box(  #497 (line in Coconut source)
    way: _Direction,  #498 (line in Coconut source)
    widgets: T.List[Widget[T.Any]],  #499 (line in Coconut source)
    context: Context[T.Any],  #500 (line in Coconut source)
    state: RenderState[T.Any]  #501 (line in Coconut source)
    ) -> _Drawn:  #502 (line in Coconut source)
    def draw(before: T.Any, item: (_coconut.typing.Tuple[int, Widget[T.Any], _coconut.typing.Optional[int]])) -> T.Any:  #503 (line in Coconut source)
        """In the room that it's given, or in all that's left."""  #504 (line in Coconut source)
        left, so_far, done = before  #505 (line in Coconut source)
        n, p, room = item  #506 (line in Coconut source)
        result, after = way.limit(left if room is None else room, p).render.run(  #507 (line in Coconut source)
            context, so_far)  #508 (line in Coconut source)
        return (  #510 (line in Coconut source)
            (left - way.along(result.image) if room is None else left),  #511 (line in Coconut source)
            after,  #512 (line in Coconut source)
            done + [(n, result),])  #513 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Widget": lambda: Widget})  #503 (line in Coconut source)


    fixed = [  #516 (line in Coconut source)
        (n, p, None) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Fixed)]  #517 (line in Coconut source)
    greedy = [(n, p) for n, p in enumerate(widgets) if (isinstance)(way.size(p), Greedy)]  #519 (line in Coconut source)
    left, state_, done = reduce(draw, fixed, (way.available(context), state, []))  #520 (line in Coconut source)
    each, more = divmod(left, len(greedy)) if greedy and left > 0 else (0, 0)  #521 (line in Coconut source)
    sharing = (  #522 (line in Coconut source)
        [(n, p, each + (1 if k < more else 0)) for k, (n, p) in enumerate(greedy)]  #523 (line in Coconut source)
        if left > 0  #524 (line in Coconut source)
        else [])  #525 (line in Coconut source)
    _, final, everything = reduce(draw, sharing, (left, state_, done))  #527 (line in Coconut source)
    results = [result for _, result in sorted(everything, key=_coconut.operator.itemgetter((0)))]  #528 (line in Coconut source)
    places = (  #529 (line in Coconut source)
        (scan)((_coconut.operator.add),  #532 (line in Coconut source)
        (map)(lambda result: way.along(result.image), results)  #531 (line in Coconut source)
        , 0))  #532 (line in Coconut source)
    moved = [  #534 (line in Coconut source)
        addResultOffset(way.place(at, 0), result) for at, result in zip(places, results)]  #535 (line in Coconut source)
    images, borders = _joined_borders(  #537 (line in Coconut source)
        way, [result.image for result in results], [result.borders for result in moved])  #538 (line in Coconut source)
    widest = max(map(way.across, images), default=0)  #540 (line in Coconut source)
    return _crop_result(context, Result(  #541 (line in Coconut source)
        way.join([  #542 (line in Coconut source)
                way.pad(context.attr, widest - way.across(image), image)  #544 (line in Coconut source)
                for image in images]),  #545 (line in Coconut source)
        tuple((cursor for result in moved for cursor in result.cursors)),  #548 (line in Coconut source)
        tuple((request for result in moved for request in result.visibilityRequests)),  #549 (line in Coconut source)
        tuple((extent for result in moved for extent in result.extents)),  #550 (line in Coconut source)
        borders,  #551 (line in Coconut source)
        extraLayers=tuple((layer for result in moved for layer in result.extraLayers)))), final  #552 (line in Coconut source)


# Joining borders: where two boxes touch, each border that would join one on
#  the other side is drawn again.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_box)  #497 (line in Coconut source)


def _joined_borders(  #560 (line in Coconut source)
    way: _Direction,  #561 (line in Coconut source)
    images: T.List[Image],  #562 (line in Coconut source)
    borders: T.List[BorderMap[DynBorder]]) -> (  #563 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Image], BorderMap[DynBorder]]):  #564 (line in Coconut source)
    def add(before: T.Any, item: (_coconut.typing.Tuple[Image, BorderMap[DynBorder]])) -> T.Any:  #565 (line in Coconut source)
        done, last, so_far = before  #566 (line in Coconut source)
        image, own = item  #567 (line in Coconut source)
        at_end, at_start, joined = _touching(way, so_far, own)  #568 (line in Coconut source)
        return (  #569 (line in Coconut source)
            done + [_redrawn_after(way, at_end, last),],  #570 (line in Coconut source)
            _redrawn_before(way, at_start, image),  #571 (line in Coconut source)
            joined)  #572 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Image": lambda: Image, "BorderMap": lambda: BorderMap, "DynBorder": lambda: DynBorder})  #565 (line in Coconut source)


    if not images:  #575 (line in Coconut source)
        return [], BorderMap(Edges(0, -1, 0, -1), Edges.__pure__(_no_runs))  #576 (line in Coconut source)
    done, last, joined = reduce(  #577 (line in Coconut source)
        add, zip(images[1:], borders[1:]), ([], images[0], borders[0]))  #578 (line in Coconut source)
    return done + [last,], joined  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_borders)  #560 (line in Coconut source)


def _touching(  #583 (line in Coconut source)
    way: _Direction,  #584 (line in Coconut source)
    first: BorderMap[DynBorder],  #585 (line in Coconut source)
    second: BorderMap[DynBorder]) -> (  #586 (line in Coconut source)
    _coconut.typing.Tuple[IMap[Image], IMap[Image], BorderMap[DynBorder]]):  #587 (line in Coconut source)
    """What to draw again at the end of one and the start of the next, and the borders of both."""  #588 (line in Coconut source)
    end, start = (  #589 (line in Coconut source)
        getattr(coordinates(first), way.after), getattr(coordinates(second), way.before))  #590 (line in Coconut source)
    both = unsafeUnion(  #592 (line in Coconut source)
        expand(coordinates(second), first), expand(coordinates(first), second))  #593 (line in Coconut source)
    if end + 1 != start or isEmpty(first) or isEmpty(second):  #595 (line in Coconut source)
        return _no_runs, _no_runs, both  #596 (line in Coconut source)
    at_end, at_start = way.lookAcross(end, first), way.lookAcross(start, second)  #597 (line in Coconut source)
    new_end = _connected(way.before, way.after, at_end, at_start)  #598 (line in Coconut source)
    new_start = _connected(way.after, way.before, at_start, at_end)  #599 (line in Coconut source)
    changes = [(end, item) for item in new_end.runs] + [  #600 (line in Coconut source)
        (start, item) for item in new_start.runs]  #601 (line in Coconut source)
    return new_end.__fmap__(renderDynBorder), new_start.__fmap__(renderDynBorder), reduce(  #603 (line in Coconut source)
        lambda so_far, change: way.insertAcross(  #604 (line in Coconut source)
            way.place(change[0], change[1][0]), change[1][1], so_far),  #605 (line in Coconut source)
        changes,  #607 (line in Coconut source)
        both)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #583 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _connected(  #612 (line in Coconut source)
    back: str,  #613 (line in Coconut source)
    towards: str,  #614 (line in Coconut source)
    own: IMap[DynBorder],  #615 (line in Coconut source)
    others: IMap[DynBorder]  #616 (line in Coconut source)
    ) -> IMap[DynBorder]:  #617 (line in Coconut source)
    return _coconut_tail_call_of((mapMaybe))(ident, intersectionWith(_coconut_partial(_connect, back, towards), own, others))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #612 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def _connect(  #620 (line in Coconut source)
    back: str,  #621 (line in Coconut source)
    towards: str,  #622 (line in Coconut source)
    own: DynBorder,  #623 (line in Coconut source)
    other: DynBorder  #624 (line in Coconut source)
    ) -> Maybe[DynBorder]:  #625 (line in Coconut source)
    """A border with a segment towards another, if they both would join and it isn't there already."""  #626 (line in Coconut source)
    segment = getattr(own.dbSegments, towards)  #627 (line in Coconut source)
    joins = (  #628 (line in Coconut source)
        segment.bsAccept  #629 (line in Coconut source)
        and not segment.bsDraw  #630 (line in Coconut source)
        and getattr(other.dbSegments, back).bsOffer  #631 (line in Coconut source)
        and own.dbStyle == other.dbStyle  #632 (line in Coconut source)
        and own.dbAttr == other.dbAttr)  #633 (line in Coconut source)
    if joins:  #637 (line in Coconut source)
        return _coconut_tail_call_of(Just)(own._replace(  #635 (line in Coconut source)
            dbSegments=own.dbSegments._replace(**{towards: segment._replace(bsDraw=True)})))  #636 (line in Coconut source)
    return nothing  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #620 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def _redrawn(way: _Direction, changes: IMap[Image], edge: Image) -> Image:  #640 (line in Coconut source)
    """An edge with some of its characters replaced."""  #641 (line in Coconut source)

    def add(before: T.Any, item: (_coconut.typing.Tuple[int, Run[Image]])) -> T.Any:  #643 (line in Coconut source)
        done, rest, at = before  #644 (line in Coconut source)
        k, run = item  #645 (line in Coconut source)
        kept = way.cutAcrossBefore(k - at, rest)  #646 (line in Coconut source)
        return (  #647 (line in Coconut source)
            [*done, kept, *([run.val,] * run.len)],  #648 (line in Coconut source)
            way.cutAcrossAfter(k - at + run.len, rest),  #649 (line in Coconut source)
            k + run.len)  #650 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run, "Image": lambda: Image})  #643 (line in Coconut source)


    done, rest, _ = reduce(add, changes.runs, ([], edge, 0))  #653 (line in Coconut source)
    return _coconut_tail_call_of(way.joinAcross)([*done, rest])  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn)  #640 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def _redrawn_before(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #657 (line in Coconut source)
    if not changes.runs or not way.along(image):  #658 (line in Coconut source)
        return image  #658 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #658 (line in Coconut source)
        _redrawn(way, changes, way.cutBefore(1, image)), way.cutAfter(1, image)])  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_before)  #657 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def _redrawn_after(way: _Direction, changes: IMap[Image], image: Image) -> Image:  #663 (line in Coconut source)
    _coconut_where_size_0 = way.along(image)  #668 (line in Coconut source)


    # Padding:


    if not changes.runs or not _coconut_where_size_0:  #664 (line in Coconut source)
        return image  #664 (line in Coconut source)
    return _coconut_tail_call_of(way.join)([  #664 (line in Coconut source)
        way.cutBefore(_coconut_where_size_0 - 1, image),  #665 (line in Coconut source)
        _redrawn(way, changes, way.cutAfter(_coconut_where_size_0 - 1, image))])  #666 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redrawn_after)  #663 (line in Coconut source)


class _coconut_union_Padding(_coconut.union_base):  #674 (line in Coconut source)
    """data Padding = Pad Int | Max"""  #675 (line in Coconut source)
    __slots__ = ()  #674 (line in Coconut source)
    if TYPE_CHECKING:  #674 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pad], _coconut.typing.Type[Max]], ...]]'  #674 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Padding]]'  #674 (line in Coconut source)
    else:  #674 (line in Coconut source)
        _coconut_union_variants = ('Pad', 'Max')  #674 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Padding = _coconut.class_named(_coconut_py_str('Padding'))(_coconut_union_Padding)  #674 (line in Coconut source)
class Pad(_coconut_union_Padding, _coconut.NamedTuple("Pad", [("amount", 'int')]), _coconut.union_variant):  #676 (line in Coconut source)
    __slots__ = ()  #676 (line in Coconut source)
    _coconut_is_data = True  #676 (line in Coconut source)
    __match_args__ = ('amount',)  #676 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #676 (line in Coconut source)
    def __eq__(self, other):  #676 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #676 (line in Coconut source)
    def __hash__(self):  #676 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #676 (line in Coconut source)
    if not TYPE_CHECKING:  #676 (line in Coconut source)
        amount: int  #676 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #676 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #676 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #676 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #676 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #676 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #676 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #676 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #676 (line in Coconut source)
class Max(_coconut_union_Padding, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #677 (line in Coconut source)
    __slots__ = ()  #677 (line in Coconut source)
    _coconut_is_data = True  #677 (line in Coconut source)
    __match_args__ = ()  #677 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #677 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #677 (line in Coconut source)
    def __eq__(self, other):  #677 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #677 (line in Coconut source)
    def __hash__(self):  #677 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #677 (line in Coconut source)
    if not TYPE_CHECKING:  #677 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #677 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #677 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #677 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #677 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #677 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #677 (line in Coconut source)



if TYPE_CHECKING:  #674 (line in Coconut source)
    Padding: _coconut.typing.TypeAlias = Pad | Max  #674 (line in Coconut source)
else:  #674 (line in Coconut source)
    _coconut_union_Padding.__union_variants__ = (Pad, Max)  #674 (line in Coconut source)
    _coconut_union_Padding.__union__ = _coconut_union_Padding  #674 (line in Coconut source)
    Padding = _coconut_union_Padding  #674 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def _padded(  #680 (line in Coconut source)
    way: _Direction,  #681 (line in Coconut source)
    before: bool,  #682 (line in Coconut source)
    padding: Padding,  #683 (line in Coconut source)
    p: Widget[T.Any]  #684 (line in Coconut source)
    ) -> Widget[T.Any]:  #685 (line in Coconut source)
    """With space before or after it, as much as is asked for, or all that there is."""  #686 (line in Coconut source)

    @_coconut_tco  #688 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #688 (line in Coconut source)
        width = padding.amount if (_coconut.isinstance)(padding, Pad) else 0  #689 (line in Coconut source)
        result, after = way.limit(way.available(context) - width, p).render.run(  #690 (line in Coconut source)
            context, state)  #691 (line in Coconut source)
        across = hLimit if way is _down else vLimit  #693 (line in Coconut source)
        space = across(way.across(result.image), fill(" "))  #694 (line in Coconut source)
        blank = way.limit(width, space) if (_coconut.isinstance)(padding, Pad) else space  #695 (line in Coconut source)
        return _coconut_tail_call_of(_box(  #696 (line in Coconut source)
            way, [blank, drawnAs(result)] if before else [drawnAs(result), blank]  #697 (line in Coconut source)
            ).render.run)(context, after)  #698 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #688 (line in Coconut source)


    h, v = p.hSize, p.vSize  #700 (line in Coconut source)
    size = Greedy() if (_coconut.isinstance)(padding, Max) else way.size(p)  #701 (line in Coconut source)
    if way is _down:  #704 (line in Coconut source)
        return _coconut_tail_call_of(Widget)(h, size, RenderM(draw))  #703 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(size, v, RenderM(draw))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #680 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #709 (line in Coconut source)

@_coconut_tco  #710 (line in Coconut source)
def padLeft(padding: Padding, p: Widget[_coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #709 (line in Coconut source)
    """padLeft :: Padding -> Widget n -> Widget n"""  #710 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, True, padding, p)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeft)  #709 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #714 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def padRight(padding: Padding, p: Widget[_coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #714 (line in Coconut source)
    """padRight :: Padding -> Widget n -> Widget n"""  #715 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_right, False, padding, p)  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padRight)  #714 (line in Coconut source)


_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #719 (line in Coconut source)

@_coconut_tco  #720 (line in Coconut source)
def padTop(padding: Padding, p: Widget[_coconut_typevar_N_27]) -> Widget[_coconut_typevar_N_27]:  #719 (line in Coconut source)
    """padTop :: Padding -> Widget n -> Widget n"""  #720 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, True, padding, p)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTop)  #719 (line in Coconut source)


_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #724 (line in Coconut source)

@_coconut_tco  #725 (line in Coconut source)
def padBottom(padding: Padding, p: Widget[_coconut_typevar_N_28]) -> Widget[_coconut_typevar_N_28]:  #724 (line in Coconut source)
    """padBottom :: Padding -> Widget n -> Widget n"""  #725 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(_down, False, padding, p)  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padBottom)  #724 (line in Coconut source)


_coconut_typevar_N_29 = _coconut.typing.TypeVar("_coconut_typevar_N_29", infer_variance=True)  #729 (line in Coconut source)

@_coconut_tco  #730 (line in Coconut source)
def padLeftRight(amount: int, p: Widget[_coconut_typevar_N_29]) -> Widget[_coconut_typevar_N_29]:  #729 (line in Coconut source)
    """padLeftRight :: Int -> Widget n -> Widget n"""  #730 (line in Coconut source)
    return _coconut_tail_call_of(padLeft)(Pad(amount), padRight(Pad(amount), p))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padLeftRight)  #729 (line in Coconut source)


_coconut_typevar_N_30 = _coconut.typing.TypeVar("_coconut_typevar_N_30", infer_variance=True)  #734 (line in Coconut source)

@_coconut_tco  #735 (line in Coconut source)
def padTopBottom(amount: int, p: Widget[_coconut_typevar_N_30]) -> Widget[_coconut_typevar_N_30]:  #734 (line in Coconut source)
    """padTopBottom :: Int -> Widget n -> Widget n"""  #735 (line in Coconut source)
    return _coconut_tail_call_of(padTop)(Pad(amount), padBottom(Pad(amount), p))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padTopBottom)  #734 (line in Coconut source)


_coconut_typevar_N_31 = _coconut.typing.TypeVar("_coconut_typevar_N_31", infer_variance=True)  #739 (line in Coconut source)

@_coconut_tco  #740 (line in Coconut source)
def padAll(amount: int, p: Widget[_coconut_typevar_N_31]) -> Widget[_coconut_typevar_N_31]:  #739 (line in Coconut source)
    """padAll :: Int -> Widget n -> Widget n"""  #740 (line in Coconut source)
    return _coconut_tail_call_of(padLeftRight)(amount, padTopBottom(amount, p))  #741 (line in Coconut source)


# Layers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padAll)  #739 (line in Coconut source)


_coconut_typevar_N_32 = _coconut.typing.TypeVar("_coconut_typevar_N_32", infer_variance=True)  #747 (line in Coconut source)

@_coconut_tco  #748 (line in Coconut source)
def translateLayer(by: Location, p: Widget[_coconut_typevar_N_32]) -> Widget[_coconut_typevar_N_32]:  #747 (line in Coconut source)
    """translateLayer :: Location -> Widget n -> Widget n -- moves a layer"""  #748 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(addTranslationOffset, by), p)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateLayer)  #747 (line in Coconut source)


_coconut_typevar_N_33 = _coconut.typing.TypeVar("_coconut_typevar_N_33", infer_variance=True)  #752 (line in Coconut source)

@_coconut_tco  #753 (line in Coconut source)
def clampLayerToScreen(p: Widget[_coconut_typevar_N_33]) -> Widget[_coconut_typevar_N_33]:  #752 (line in Coconut source)
    """clampLayerToScreen :: Widget n -> Widget n -- moves a layer that would be partly off the screen"""  #753 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #754 (line in Coconut source)
        lambda result: result._replace(  #755 (line in Coconut source)
            horizontalClampPolicy=Reposition(), verticalClampPolicy=Reposition()),  #756 (line in Coconut source)
        p)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampLayerToScreen)  #752 (line in Coconut source)


_coconut_typevar_N_34 = _coconut.typing.TypeVar("_coconut_typevar_N_34", infer_variance=True)  #762 (line in Coconut source)

@_coconut_tco  #767 (line in Coconut source)
def layerRelativeTo(name: _coconut_typevar_N_34, offset: Location, p: Widget[_coconut_typevar_N_34]) -> Widget[_coconut_typevar_N_34]:  #762 (line in Coconut source)
    """
    layerRelativeTo :: Ord n => n -> Location -> Widget n -> Widget n
    -- a layer that's put beside something in a layer below it (that has an
    --  extent, as what's clickable does), if that's on the screen
    """  #767 (line in Coconut source)

    @_coconut_tco  #769 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_34], state: RenderState[_coconut_typevar_N_34]) -> _Drawn:  #769 (line in Coconut source)
        extent = state.reportedExtents.get(name, None)  #770 (line in Coconut source)
        placed = (  #771 (line in Coconut source)
            emptyWidget  #772 (line in Coconut source)
            if extent is None  #773 (line in Coconut source)
            else translateLayer(extent.extentUpperLeft + offset, p))  #774 (line in Coconut source)
        return _coconut_tail_call_of(placed.render.run)(context, state)  #776 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_34": lambda: _coconut_typevar_N_34, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #769 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerRelativeTo)  #762 (line in Coconut source)


_coconut_typevar_N_35 = _coconut.typing.TypeVar("_coconut_typevar_N_35", infer_variance=True)  #781 (line in Coconut source)

@_coconut_tco  #782 (line in Coconut source)
def above(upper: Widget[_coconut_typevar_N_35], lower: Widget[_coconut_typevar_N_35]) -> Widget[_coconut_typevar_N_35]:  #781 (line in Coconut source)
    """above :: Widget n -> Widget n -> Widget n -- a layer of its own, that goes where the second goes"""  #782 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_35], state: RenderState[_coconut_typevar_N_35]) -> _Drawn:  #784 (line in Coconut source)
        whole = context._replace(  #785 (line in Coconut source)
            availWidth=context.windowWidth,  #786 (line in Coconut source)
            availHeight=context.windowHeight,  #787 (line in Coconut source)
            ctxAttrName=attrName(""),  #788 (line in Coconut source)
            ctxAttrMap=context.ctxOrigAttrMap)  #789 (line in Coconut source)
        over, after = upper.render.run(whole, state)  #791 (line in Coconut source)
        under, final = lower.render.run(context, after)  #792 (line in Coconut source)
        return under._replace(extraLayers=(over, *under.extraLayers)), final  #793 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_35": lambda: _coconut_typevar_N_35, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #784 (line in Coconut source)


    return _coconut_tail_call_of(_like)(lower, draw)  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #781 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def _crop_layers(  #798 (line in Coconut source)
    context: Context[T.Any],  #799 (line in Coconut source)
    state: T.Any,  #800 (line in Coconut source)
    result: Result[T.Any]  #801 (line in Coconut source)
    ) -> Result[T.Any]:  #802 (line in Coconut source)
    """With the layers above it only where they're inside."""  #803 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #804 (line in Coconut source)
        extraLayers=tuple(_coconut.map(_coconut_partial(_crop_layer, context, state), result.extraLayers)))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layers)  #798 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def _crop_layer(  #809 (line in Coconut source)
    context: Context[T.Any],  #810 (line in Coconut source)
    state: T.Any,  #811 (line in Coconut source)
    result: Result[T.Any]  #812 (line in Coconut source)
    ) -> Result[T.Any]:  #813 (line in Coconut source)
    column, row = result.translationOffset.loc  #814 (line in Coconut source)
    left, top = max(0, -column), max(0, -row)  #815 (line in Coconut source)
    right = max(0, column + imageWidth(result.image) - context.availWidth)  #816 (line in Coconut source)
    bottom = max(0, row + imageHeight(result.image) - context.availHeight)  #817 (line in Coconut source)
    cut, _ = cropRightBy(right, cropBottomBy(bottom, cropLeftBy(left, cropTopBy(top, drawnAs(result))))).render.run(  #818 (line in Coconut source)
        context, state)  #819 (line in Coconut source)
    return _coconut_tail_call_of(_crop_layers)(context, state, addTranslationOffset(Location(left, top), cut))  #821 (line in Coconut source)


# Cropping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_layer)  #809 (line in Coconut source)


_coconut_typevar_N_36 = _coconut.typing.TypeVar("_coconut_typevar_N_36", infer_variance=True)  #827 (line in Coconut source)

@_coconut_tco  #828 (line in Coconut source)
def cropLeftBy(columns: int, p: Widget[_coconut_typevar_N_36]) -> Widget[_coconut_typevar_N_36]:  #827 (line in Coconut source)
    """cropLeftBy :: Int -> Widget n -> Widget n"""  #828 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(columns, 0, p)  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftBy)  #827 (line in Coconut source)


_coconut_typevar_N_37 = _coconut.typing.TypeVar("_coconut_typevar_N_37", infer_variance=True)  #832 (line in Coconut source)

@_coconut_tco  #833 (line in Coconut source)
def cropTopBy(rows: int, p: Widget[_coconut_typevar_N_37]) -> Widget[_coconut_typevar_N_37]:  #832 (line in Coconut source)
    """cropTopBy :: Int -> Widget n -> Widget n"""  #833 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(0, rows, p)  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopBy)  #832 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def _cut(columns: int, rows: int, p: Widget[T.Any]) -> Widget[T.Any]:  #837 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #838 (line in Coconut source)
        result, after = p.render.run(context, state)  #839 (line in Coconut source)
        width, height = (  #840 (line in Coconut source)
            imageWidth(result.image) - columns, imageHeight(result.image) - rows)  #841 (line in Coconut source)
        if width <= 0 or height <= 0:  #843 (line in Coconut source)
            return emptyResult, after  #844 (line in Coconut source)
        cut = cropLeft(width, cropTop(height, result.image))  #845 (line in Coconut source)
        # (only what's cut is limited: the other way, it can be larger)
        inside = (  #847 (line in Coconut source)
            context._replace(availWidth=width)  #848 (line in Coconut source)
            if columns  #849 (line in Coconut source)
            else context._replace(availHeight=height))  #850 (line in Coconut source)
        return (  #852 (line in Coconut source)
            _crop_result(  #853 (line in Coconut source)
                inside,  #854 (line in Coconut source)
                addResultOffset(Location(-columns, -rows), result._replace(image=cut))),  #855 (line in Coconut source)
            after)  #857 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #838 (line in Coconut source)


    if columns == rows == 0:  #860 (line in Coconut source)
        return p  #860 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, draw)  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #837 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def _resized(p: Widget[T.Any], change: _coconut.typing.Callable[[Result[T.Any]], Widget[T.Any]]) -> Widget[T.Any]:  #863 (line in Coconut source)
    """Something made from what a widget is drawn as."""  #864 (line in Coconut source)

    @_coconut_tco  #866 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #866 (line in Coconut source)
        result, after = p.render.run(context, state)  #867 (line in Coconut source)
        return _coconut_tail_call_of(change(result).render.run)(context, after)  #868 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #866 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #863 (line in Coconut source)


_coconut_typevar_N_38 = _coconut.typing.TypeVar("_coconut_typevar_N_38", infer_variance=True)  #873 (line in Coconut source)

@_coconut_tco  #874 (line in Coconut source)
def cropRightBy(columns: int, p: Widget[_coconut_typevar_N_38]) -> Widget[_coconut_typevar_N_38]:  #873 (line in Coconut source)
    """cropRightBy :: Int -> Widget n -> Widget n"""  #874 (line in Coconut source)
    if columns == 0:  #877 (line in Coconut source)
        return p  #877 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #878 (line in Coconut source)
            p, lambda result: hLimit(imageWidth(result.image) - columns, drawnAs(result)))  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightBy)  #873 (line in Coconut source)


_coconut_typevar_N_39 = _coconut.typing.TypeVar("_coconut_typevar_N_39", infer_variance=True)  #884 (line in Coconut source)

@_coconut_tco  #885 (line in Coconut source)
def cropBottomBy(rows: int, p: Widget[_coconut_typevar_N_39]) -> Widget[_coconut_typevar_N_39]:  #884 (line in Coconut source)
    """cropBottomBy :: Int -> Widget n -> Widget n"""  #885 (line in Coconut source)
    if rows == 0:  #888 (line in Coconut source)
        return p  #888 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #889 (line in Coconut source)
            p, lambda result: vLimit(imageHeight(result.image) - rows, drawnAs(result)))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomBy)  #884 (line in Coconut source)


_coconut_typevar_N_40 = _coconut.typing.TypeVar("_coconut_typevar_N_40", infer_variance=True)  #895 (line in Coconut source)

@_coconut_tco  #896 (line in Coconut source)
def cropLeftTo(columns: int, p: Widget[_coconut_typevar_N_40]) -> Widget[_coconut_typevar_N_40]:  #895 (line in Coconut source)
    """cropLeftTo :: Int -> Widget n -> Widget n -- to this many columns, at most"""  #896 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #897 (line in Coconut source)
        p,  #898 (line in Coconut source)
        lambda result: cropLeftBy(  #899 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropLeftTo)  #895 (line in Coconut source)


_coconut_typevar_N_41 = _coconut.typing.TypeVar("_coconut_typevar_N_41", infer_variance=True)  #905 (line in Coconut source)

@_coconut_tco  #906 (line in Coconut source)
def cropRightTo(columns: int, p: Widget[_coconut_typevar_N_41]) -> Widget[_coconut_typevar_N_41]:  #905 (line in Coconut source)
    """cropRightTo :: Int -> Widget n -> Widget n"""  #906 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #907 (line in Coconut source)
        p,  #908 (line in Coconut source)
        lambda result: cropRightBy(  #909 (line in Coconut source)
            max(0, imageWidth(result.image) - columns), drawnAs(result)))  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropRightTo)  #905 (line in Coconut source)


_coconut_typevar_N_42 = _coconut.typing.TypeVar("_coconut_typevar_N_42", infer_variance=True)  #915 (line in Coconut source)

@_coconut_tco  #916 (line in Coconut source)
def cropTopTo(rows: int, p: Widget[_coconut_typevar_N_42]) -> Widget[_coconut_typevar_N_42]:  #915 (line in Coconut source)
    """cropTopTo :: Int -> Widget n -> Widget n"""  #916 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #917 (line in Coconut source)
        p, lambda result: cropTopBy(max(0, imageHeight(result.image) - rows), drawnAs(result)))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropTopTo)  #915 (line in Coconut source)


_coconut_typevar_N_43 = _coconut.typing.TypeVar("_coconut_typevar_N_43", infer_variance=True)  #922 (line in Coconut source)

@_coconut_tco  #923 (line in Coconut source)
def cropBottomTo(rows: int, p: Widget[_coconut_typevar_N_43]) -> Widget[_coconut_typevar_N_43]:  #922 (line in Coconut source)
    """cropBottomTo :: Int -> Widget n -> Widget n"""  #923 (line in Coconut source)
    return _coconut_tail_call_of(_resized)(  #924 (line in Coconut source)
        p,  #925 (line in Coconut source)
        lambda result: cropBottomBy(  #926 (line in Coconut source)
            max(0, imageHeight(result.image) - rows), drawnAs(result)))  #927 (line in Coconut source)


# Names, cursors, and the cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropBottomTo)  #922 (line in Coconut source)


def _image_size(result: Result[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #935 (line in Coconut source)
    return (imageWidth(result.image), imageHeight(result.image))  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_image_size)  #935 (line in Coconut source)


_coconut_typevar_N_44 = _coconut.typing.TypeVar("_coconut_typevar_N_44", infer_variance=True)  #940 (line in Coconut source)

@_coconut_tco  #941 (line in Coconut source)
def reportExtent(name: _coconut_typevar_N_44, p: Widget[_coconut_typevar_N_44]) -> Widget[_coconut_typevar_N_44]:  #940 (line in Coconut source)
    """reportExtent :: Ord n => n -> Widget n -> Widget n -- remembers where it's drawn (see lookupExtent)"""  #941 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_44], state: RenderState[_coconut_typevar_N_44]) -> _Drawn:  #943 (line in Coconut source)
        result, after = p.render.run(context, state)  #944 (line in Coconut source)
        size = _image_size(result)  #945 (line in Coconut source)
        wanted = min(size) > 0 and name in after.requestedVisibleNames  #946 (line in Coconut source)
        return result._replace(  #947 (line in Coconut source)
            extents=(Extent(name, Location(0, 0), size), *result.extents),  #948 (line in Coconut source)
            visibilityRequests=(  #949 (line in Coconut source)
                (VisibilityRequest(Location(0, 0), size),) if wanted else ()  #950 (line in Coconut source)
            ) + result.visibilityRequests), after  #951 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_44": lambda: _coconut_typevar_N_44, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #943 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportExtent)  #940 (line in Coconut source)


_coconut_typevar_N_45 = _coconut.typing.TypeVar("_coconut_typevar_N_45", infer_variance=True)  #957 (line in Coconut source)

@_coconut_tco  #958 (line in Coconut source)
def clickable(name: _coconut_typevar_N_45, p: Widget[_coconut_typevar_N_45]) -> Widget[_coconut_typevar_N_45]:  #957 (line in Coconut source)
    """clickable :: Ord n => n -> Widget n -> Widget n -- clicking on it is a MouseDown event with its name"""  #958 (line in Coconut source)
    return _coconut_tail_call_of(_like)(p, lambda context, state: reportExtent(name, p).render.run(  #959 (line in Coconut source)
        context, state._replace(clickableNames=state.clickableNames | {name})))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickable)  #957 (line in Coconut source)


_coconut_typevar_N_46 = _coconut.typing.TypeVar("_coconut_typevar_N_46", infer_variance=True)  #964 (line in Coconut source)

@_coconut_tco  #965 (line in Coconut source)
def showCursor(name: _coconut_typevar_N_46, at: Location, p: Widget[_coconut_typevar_N_46]) -> Widget[_coconut_typevar_N_46]:  #964 (line in Coconut source)
    """showCursor :: n -> Location -> Widget n -> Widget n -- if appChooseCursor chooses this name"""  #965 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #966 (line in Coconut source)
        lambda result: result._replace(  #967 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), True), *result.cursors)),  #968 (line in Coconut source)
        p)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #964 (line in Coconut source)


_coconut_typevar_N_47 = _coconut.typing.TypeVar("_coconut_typevar_N_47", infer_variance=True)  #974 (line in Coconut source)

@_coconut_tco  #975 (line in Coconut source)
def putCursor(name: _coconut_typevar_N_47, at: Location, p: Widget[_coconut_typevar_N_47]) -> Widget[_coconut_typevar_N_47]:  #974 (line in Coconut source)
    """putCursor :: n -> Location -> Widget n -> Widget n -- it's there, for screen readers, but isn't shown"""  #975 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #976 (line in Coconut source)
        lambda result: result._replace(  #977 (line in Coconut source)
            cursors=(CursorLocation(at, Just(name), False), *result.cursors)),  #978 (line in Coconut source)
        p)  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCursor)  #974 (line in Coconut source)


_coconut_typevar_N_48 = _coconut.typing.TypeVar("_coconut_typevar_N_48", infer_variance=True)  #984 (line in Coconut source)

@_coconut_tco  #985 (line in Coconut source)
def visible(p: Widget[_coconut_typevar_N_48]) -> Widget[_coconut_typevar_N_48]:  #984 (line in Coconut source)
    """visible :: Widget n -> Widget n -- the viewport that it's in scrolls to show it"""  #985 (line in Coconut source)
    return _coconut_tail_call_of(_after)(lambda result: _with_request(Location(0, 0), _image_size(result), result), p)  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visible)  #984 (line in Coconut source)


_coconut_typevar_N_49 = _coconut.typing.TypeVar("_coconut_typevar_N_49", infer_variance=True)  #989 (line in Coconut source)

@_coconut_tco  #990 (line in Coconut source)
def visibleRegion(at: Location, size: DisplayRegion, p: Widget[_coconut_typevar_N_49]) -> Widget[_coconut_typevar_N_49]:  #989 (line in Coconut source)
    """visibleRegion :: Location -> DisplayRegion -> Widget n -> Widget n -- only part of it"""  #990 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_coconut_partial(_with_request, at, size), p)  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibleRegion)  #989 (line in Coconut source)


@_coconut_tco  #994 (line in Coconut source)
def _with_request(  #994 (line in Coconut source)
    at: Location,  #995 (line in Coconut source)
    size: DisplayRegion,  #996 (line in Coconut source)
    result: Result[T.Any]  #997 (line in Coconut source)
    ) -> Result[T.Any]:  #998 (line in Coconut source)
    if min(size) > 0:  #1001 (line in Coconut source)
        return _coconut_tail_call_of(result._replace)(  #999 (line in Coconut source)
            visibilityRequests=(VisibilityRequest(at, size), *result.visibilityRequests))  #1000 (line in Coconut source)
    return result  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_request)  #994 (line in Coconut source)


@_coconut_tco  #1004 (line in Coconut source)
def _clickables(names: frozenset[T.Any], result: Result[T.Any]) -> frozenset[T.Any]:  #1004 (line in Coconut source)
    return _coconut_tail_call_of(frozenset((e.extentName for e in result.extents if e.extentName in names)).union)(  #1005 (line in Coconut source)
        *map(_coconut_partial(_clickables, names), result.extraLayers))  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clickables)  #1004 (line in Coconut source)


_coconut_typevar_N_50 = _coconut.typing.TypeVar("_coconut_typevar_N_50", infer_variance=True)  #1010 (line in Coconut source)

@_coconut_tco  #1014 (line in Coconut source)
def cached(name: _coconut_typevar_N_50, p: Widget[_coconut_typevar_N_50]) -> Widget[_coconut_typevar_N_50]:  #1010 (line in Coconut source)
    """
    cached :: Ord n => n -> Widget n -> Widget n
    -- only draws it the first time, and after invalidateCacheEntry(name)
    """  #1014 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_50], state: RenderState[_coconut_typevar_N_50]) -> _Drawn:  #1016 (line in Coconut source)
        if name in state.renderCache:  #1017 (line in Coconut source)
            clickables, before = state.renderCache[name]  #1018 (line in Coconut source)
            return (  #1019 (line in Coconut source)
                before, state._replace(clickableNames=state.clickableNames | clickables))  #1020 (line in Coconut source)
        result, after = p.render.run(context, state)  #1022 (line in Coconut source)
        entry = (  #1023 (line in Coconut source)
            _clickables(after.clickableNames, result),  #1024 (line in Coconut source)
            result._replace(visibilityRequests=()))  #1025 (line in Coconut source)
        return result, after._replace(renderCache=after.renderCache | {name: entry})  #1027 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_50": lambda: _coconut_typevar_N_50, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1016 (line in Coconut source)


    return _coconut_tail_call_of(_like)(p, draw)  #1029 (line in Coconut source)


# Viewports:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached)  #1010 (line in Coconut source)


_coconut_typevar_N_51 = _coconut.typing.TypeVar("_coconut_typevar_N_51", infer_variance=True)  #1035 (line in Coconut source)

@_coconut_tco  #1036 (line in Coconut source)
def withVScrollBars(orientation: VScrollBarOrientation, p: Widget[_coconut_typevar_N_51]) -> Widget[_coconut_typevar_N_51]:  #1035 (line in Coconut source)
    """withVScrollBars :: VScrollBarOrientation -> Widget n -> Widget n -- on that side of the viewports in it"""  #1036 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarOrientation=Just(orientation)), p)  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBars)  #1035 (line in Coconut source)


_coconut_typevar_N_52 = _coconut.typing.TypeVar("_coconut_typevar_N_52", infer_variance=True)  #1040 (line in Coconut source)

@_coconut_tco  #1041 (line in Coconut source)
def withHScrollBars(orientation: HScrollBarOrientation, p: Widget[_coconut_typevar_N_52]) -> Widget[_coconut_typevar_N_52]:  #1040 (line in Coconut source)
    """withHScrollBars :: HScrollBarOrientation -> Widget n -> Widget n"""  #1041 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarOrientation=Just(orientation)), p)  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBars)  #1040 (line in Coconut source)


_coconut_typevar_N_53 = _coconut.typing.TypeVar("_coconut_typevar_N_53", infer_variance=True)  #1045 (line in Coconut source)

@_coconut_tco  #1046 (line in Coconut source)
def withVScrollBarHandles(p: Widget[_coconut_typevar_N_53]) -> Widget[_coconut_typevar_N_53]:  #1045 (line in Coconut source)
    """withVScrollBarHandles :: Widget n -> Widget n -- with arrows at the ends"""  #1046 (line in Coconut source)
    return _coconut_tail_call_of(_within)(((lambda _coconut_obj: _coconut_obj._replace(ctxVScrollBarShowHandles=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", ctxVScrollBarShowHandles=True)), p)  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarHandles)  #1045 (line in Coconut source)


_coconut_typevar_N_54 = _coconut.typing.TypeVar("_coconut_typevar_N_54", infer_variance=True)  #1050 (line in Coconut source)

@_coconut_tco  #1051 (line in Coconut source)
def withHScrollBarHandles(p: Widget[_coconut_typevar_N_54]) -> Widget[_coconut_typevar_N_54]:  #1050 (line in Coconut source)
    """withHScrollBarHandles :: Widget n -> Widget n"""  #1051 (line in Coconut source)
    return _coconut_tail_call_of(_within)(((lambda _coconut_obj: _coconut_obj._replace(ctxHScrollBarShowHandles=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", ctxHScrollBarShowHandles=True)), p)  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarHandles)  #1050 (line in Coconut source)


_coconut_typevar_N_55 = _coconut.typing.TypeVar("_coconut_typevar_N_55", infer_variance=True)  #1055 (line in Coconut source)

@_coconut_tco  #1059 (line in Coconut source)
def withVScrollBarRenderer(  #1055 (line in Coconut source)
    renderer: VScrollbarRenderer[_coconut_typevar_N_55],  #1056 (line in Coconut source)
    p: Widget[_coconut_typevar_N_55]  #1057 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_55]:  #1058 (line in Coconut source)
    """withVScrollBarRenderer :: VScrollbarRenderer n -> Widget n -> Widget n"""  #1059 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarRenderer=Just(renderer)), p)  #1060 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVScrollBarRenderer)  #1055 (line in Coconut source)


_coconut_typevar_N_56 = _coconut.typing.TypeVar("_coconut_typevar_N_56", infer_variance=True)  #1063 (line in Coconut source)

@_coconut_tco  #1067 (line in Coconut source)
def withHScrollBarRenderer(  #1063 (line in Coconut source)
    renderer: HScrollbarRenderer[_coconut_typevar_N_56],  #1064 (line in Coconut source)
    p: Widget[_coconut_typevar_N_56]  #1065 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_56]:  #1066 (line in Coconut source)
    """withHScrollBarRenderer :: HScrollbarRenderer n -> Widget n -> Widget n"""  #1067 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarRenderer=Just(renderer)), p)  #1068 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHScrollBarRenderer)  #1063 (line in Coconut source)


_coconut_typevar_N_57 = _coconut.typing.TypeVar("_coconut_typevar_N_57", infer_variance=True)  #1071 (line in Coconut source)

@_coconut_tco  #1078 (line in Coconut source)
def withClickableVScrollBars(  #1071 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_57], _coconut_typevar_N_57],  #1072 (line in Coconut source)
    p: Widget[_coconut_typevar_N_57]  #1073 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_57]:  #1074 (line in Coconut source)
    """
    withClickableVScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n
    -- the name of each part of a scroll bar, from the viewport's
    """  #1078 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxVScrollBarClickableConstr=Just(func)), p)  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableVScrollBars)  #1071 (line in Coconut source)


_coconut_typevar_N_58 = _coconut.typing.TypeVar("_coconut_typevar_N_58", infer_variance=True)  #1082 (line in Coconut source)

@_coconut_tco  #1086 (line in Coconut source)
def withClickableHScrollBars(  #1082 (line in Coconut source)
    func: _coconut.typing.Callable[[ClickableScrollbarElement, _coconut_typevar_N_58], _coconut_typevar_N_58],  #1083 (line in Coconut source)
    p: Widget[_coconut_typevar_N_58]  #1084 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_58]:  #1085 (line in Coconut source)
    """withClickableHScrollBars :: (ClickableScrollbarElement -> n -> n) -> Widget n -> Widget n"""  #1086 (line in Coconut source)
    return _coconut_tail_call_of(_within)(lambda context: context._replace(ctxHScrollBarClickableConstr=Just(func)), p)  #1087 (line in Coconut source)


#: verticalScrollbarRenderer :: VScrollbarRenderer n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClickableHScrollBars)  #1082 (line in Coconut source)


verticalScrollbarRenderer: VScrollbarRenderer[T.Any] = VScrollbarRenderer(  #1091 (line in Coconut source)
    fill("█"), fill(" "), char("^"), char("v"))  #1092 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1091 (line in Coconut source)

#: horizontalScrollbarRenderer :: HScrollbarRenderer n
horizontalScrollbarRenderer: HScrollbarRenderer[T.Any] = HScrollbarRenderer(  #1096 (line in Coconut source)
    fill("█"), fill(" "), char("<"), char(">"))  #1097 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1096 (line in Coconut source)

#: scrollbarAttr, scrollbarTroughAttr, scrollbarHandleAttr :: AttrName
scrollbarAttr = attrName("scrollbar")  #1101 (line in Coconut source)
scrollbarTroughAttr = scrollbarAttr + attrName("trough")  #1102 (line in Coconut source)
scrollbarHandleAttr = scrollbarAttr + attrName("handle")  #1103 (line in Coconut source)


if TYPE_CHECKING:  #1106 (line in Coconut source)
    def _row_after(request: ScrollRequest, top: int, size: int, content: int) -> int:  #1106 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1106 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
        if _coconut.isinstance(request, VScrollBy):  #1109 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(VScrollBy)(request))[0]  #1109 (line in Coconut source)
            return top + _coconut_case_n_0  #1109 (line in Coconut source)
        if _coconut.isinstance(request, VScrollPage):  #1110 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(VScrollPage)(request))[0]  #1110 (line in Coconut source)
            return top + (-size if way == Up() else size)  #1110 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(VScrollToBeginning, _coconut.typing.cast(VScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1111 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_0):  #1111 (line in Coconut source)
            return 0  #1111 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VScrollToEnd, _coconut.typing.cast(VScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1112 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_1):  #1112 (line in Coconut source)
            return content - size  #1112 (line in Coconut source)
        if _coconut.isinstance(request, SetTop):  #1113 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetTop)(request))[0]  #1113 (line in Coconut source)
            return _coconut_case_n_1  #1113 (line in Coconut source)
        return top  #1114 (line in Coconut source)


else:  #1106 (line in Coconut source)
    @_coconut_match_params('1 request, top, size, content', {"request": 'ScrollRequest', "top": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1106 (line in Coconut source)
    def _row_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1106 (line in Coconut source)
        """Where a viewport's top is after a request."""  #1106 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #1106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1106 (line in Coconut source)
        if not _coconut_match_check_1:  #1109 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1109 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #1109 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, VScrollBy if TYPE_CHECKING or _coconut_type(VScrollBy) is _coconut_type else _coconut_checkable(VScrollBy)):  #1109 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1)  # type: _coconut_matched_fields  #1109 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #1109 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #1109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1109 (line in Coconut source)
                            _coconut_match_check_1 = True  #1109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #1109 (line in Coconut source)
                        _coconut_match_check_1 = None  #1109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, VScrollBy, 'VScrollBy', 1, ())  #1109 (line in Coconut source)
            if _coconut_match_check_1:  #1109 (line in Coconut source)
                n = _coconut_match_set_name_n  #1109 (line in Coconut source)
                top = _coconut_match_set_name_top  #1109 (line in Coconut source)

                return top + n  #1109 (line in Coconut source)

        if not _coconut_match_check_1:  #1110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1110 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1110 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1110 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, VScrollPage if TYPE_CHECKING or _coconut_type(VScrollPage) is _coconut_type else _coconut_checkable(VScrollPage)):  #1110 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #1110 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_8[0]  #1110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1110 (line in Coconut source)
                            _coconut_match_check_1 = True  #1110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #1110 (line in Coconut source)
                        _coconut_match_check_1 = None  #1110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, VScrollPage, 'VScrollPage', 1, ())  #1110 (line in Coconut source)
            if _coconut_match_check_1:  #1110 (line in Coconut source)
                way = _coconut_match_set_name_way  #1110 (line in Coconut source)
                top = _coconut_match_set_name_top  #1110 (line in Coconut source)
                size = _coconut_match_set_name_size  #1110 (line in Coconut source)

                return top + (-size if way == Up() else size)  #1110 (line in Coconut source)

        if not _coconut_match_check_1:  #1111 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1111 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #1111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, VScrollToBeginning if TYPE_CHECKING or _coconut_type(VScrollToBeginning) is _coconut_type else _coconut_checkable(VScrollToBeginning)):  #1111 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #1111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                            _coconut_match_check_1 = True  #1111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #1111 (line in Coconut source)
                        _coconut_match_check_1 = None  #1111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, VScrollToBeginning, 'VScrollToBeginning', 0, ())  #1111 (line in Coconut source)
            if _coconut_match_check_1:  #1111 (line in Coconut source)

                return 0  #1111 (line in Coconut source)

        if not _coconut_match_check_1:  #1112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1112 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #1112 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1112 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, VScrollToEnd if TYPE_CHECKING or _coconut_type(VScrollToEnd) is _coconut_type else _coconut_checkable(VScrollToEnd)):  #1112 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #1112 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_13  #1112 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #1112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1112 (line in Coconut source)
                            _coconut_match_check_1 = True  #1112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #1112 (line in Coconut source)
                        _coconut_match_check_1 = None  #1112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, VScrollToEnd, 'VScrollToEnd', 0, ())  #1112 (line in Coconut source)
            if _coconut_match_check_1:  #1112 (line in Coconut source)
                size = _coconut_match_set_name_size  #1112 (line in Coconut source)
                content = _coconut_match_set_name_content  #1112 (line in Coconut source)

                return content - size  #1112 (line in Coconut source)

        if not _coconut_match_check_1:  #1113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1113 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1113 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #1113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SetTop if TYPE_CHECKING or _coconut_type(SetTop) is _coconut_type else _coconut_checkable(SetTop)):  #1113 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SetTop, 'SetTop', 1)  # type: _coconut_matched_fields  #1113 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #1113 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #1113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1113 (line in Coconut source)
                            _coconut_match_check_1 = True  #1113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #1113 (line in Coconut source)
                        _coconut_match_check_1 = None  #1113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, SetTop, 'SetTop', 1, ())  #1113 (line in Coconut source)
            if _coconut_match_check_1:  #1113 (line in Coconut source)
                n = _coconut_match_set_name_n  #1113 (line in Coconut source)

                return n  #1113 (line in Coconut source)

        if not _coconut_match_check_1:  #1114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1114 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #1114 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[1]  #1114 (line in Coconut source)
                if not _coconut_match_kwargs:  #1114 (line in Coconut source)
                    _coconut_match_check_1 = True  #1114 (line in Coconut source)
            if _coconut_match_check_1:  #1114 (line in Coconut source)
                top = _coconut_match_set_name_top  #1114 (line in Coconut source)

                return top  #1114 (line in Coconut source)



        if not _coconut_match_check_1:  #1106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #1106 (line in Coconut source)




if TYPE_CHECKING:  #1117 (line in Coconut source)
    def _column_after(request: ScrollRequest, left: int, size: int, content: int) -> int:  #1117 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1117 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1120 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1121 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1122 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
        if _coconut.isinstance(request, HScrollBy):  #1120 (line in Coconut source)
            _coconut_case_n_2 = _coconut.data_fields_tuple(_coconut.fields_of(HScrollBy)(request))[0]  #1120 (line in Coconut source)
            return left + _coconut_case_n_2  #1120 (line in Coconut source)
        if _coconut.isinstance(request, HScrollPage):  #1121 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(HScrollPage)(request))[0]  #1121 (line in Coconut source)
            return left + (-size if way == Up() else size)  #1121 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(HScrollToBeginning, _coconut.typing.cast(HScrollToBeginning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1122 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_2):  #1122 (line in Coconut source)
            return 0  #1122 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(HScrollToEnd, _coconut.typing.cast(HScrollToEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1123 (line in Coconut source)
        if _coconut.is_instance(request, _coconut_case_instance_3):  #1123 (line in Coconut source)
            return content - size  #1123 (line in Coconut source)
        if _coconut.isinstance(request, SetLeft):  #1124 (line in Coconut source)
            _coconut_case_n_3 = _coconut.data_fields_tuple(_coconut.fields_of(SetLeft)(request))[0]  #1124 (line in Coconut source)
            return _coconut_case_n_3  #1124 (line in Coconut source)
        return left  #1125 (line in Coconut source)


else:  #1117 (line in Coconut source)
    @_coconut_match_params('1 request, left, size, content', {"request": 'ScrollRequest', "left": 'int', "size": 'int', "content": 'int', "return": 'int'})  #1117 (line in Coconut source)
    def _column_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1117 (line in Coconut source)
        """Where a viewport's left is after a request."""  #1117 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1117 (line in Coconut source)
        if not _coconut_match_check_2:  #1120 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1120 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #1120 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, HScrollBy if TYPE_CHECKING or _coconut_type(HScrollBy) is _coconut_type else _coconut_checkable(HScrollBy)):  #1120 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1)  # type: _coconut_matched_fields  #1120 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #1120 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_18[0]  #1120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1120 (line in Coconut source)
                            _coconut_match_check_2 = True  #1120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #1120 (line in Coconut source)
                        _coconut_match_check_2 = None  #1120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, HScrollBy, 'HScrollBy', 1, ())  #1120 (line in Coconut source)
            if _coconut_match_check_2:  #1120 (line in Coconut source)
                n = _coconut_match_set_name_n  #1120 (line in Coconut source)
                left = _coconut_match_set_name_left  #1120 (line in Coconut source)

                return left + n  #1120 (line in Coconut source)

        if not _coconut_match_check_2:  #1121 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #1121 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #1121 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1121 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[2]  #1121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, HScrollPage if TYPE_CHECKING or _coconut_type(HScrollPage) is _coconut_type else _coconut_checkable(HScrollPage)):  #1121 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1)  # type: _coconut_matched_fields  #1121 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #1121 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_20[0]  #1121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1121 (line in Coconut source)
                            _coconut_match_check_2 = True  #1121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #1121 (line in Coconut source)
                        _coconut_match_check_2 = None  #1121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, HScrollPage, 'HScrollPage', 1, ())  #1121 (line in Coconut source)
            if _coconut_match_check_2:  #1121 (line in Coconut source)
                way = _coconut_match_set_name_way  #1121 (line in Coconut source)
                left = _coconut_match_set_name_left  #1121 (line in Coconut source)
                size = _coconut_match_set_name_size  #1121 (line in Coconut source)

                return left + (-size if way == Up() else size)  #1121 (line in Coconut source)

        if not _coconut_match_check_2:  #1122 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1122 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #1122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, HScrollToBeginning if TYPE_CHECKING or _coconut_type(HScrollToBeginning) is _coconut_type else _coconut_checkable(HScrollToBeginning)):  #1122 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0)  # type: _coconut_matched_fields  #1122 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #1122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1122 (line in Coconut source)
                            _coconut_match_check_2 = True  #1122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #1122 (line in Coconut source)
                        _coconut_match_check_2 = None  #1122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, HScrollToBeginning, 'HScrollToBeginning', 0, ())  #1122 (line in Coconut source)
            if _coconut_match_check_2:  #1122 (line in Coconut source)

                return 0  #1122 (line in Coconut source)

        if not _coconut_match_check_2:  #1123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1123 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)):  #1123 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #1123 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #1123 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #1123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, HScrollToEnd if TYPE_CHECKING or _coconut_type(HScrollToEnd) is _coconut_type else _coconut_checkable(HScrollToEnd)):  #1123 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_24  #1123 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_25  #1123 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #1123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1123 (line in Coconut source)
                            _coconut_match_check_2 = True  #1123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #1123 (line in Coconut source)
                        _coconut_match_check_2 = None  #1123 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, HScrollToEnd, 'HScrollToEnd', 0, ())  #1123 (line in Coconut source)
            if _coconut_match_check_2:  #1123 (line in Coconut source)
                size = _coconut_match_set_name_size  #1123 (line in Coconut source)
                content = _coconut_match_set_name_content  #1123 (line in Coconut source)

                return content - size  #1123 (line in Coconut source)

        if not _coconut_match_check_2:  #1124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1124 (line in Coconut source)
            if _coconut_match_args_len == 4:  #1124 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #1124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SetLeft if TYPE_CHECKING or _coconut_type(SetLeft) is _coconut_type else _coconut_checkable(SetLeft)):  #1124 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SetLeft, 'SetLeft', 1)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #1124 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #1124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1124 (line in Coconut source)
                            _coconut_match_check_2 = True  #1124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #1124 (line in Coconut source)
                        _coconut_match_check_2 = None  #1124 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, SetLeft, 'SetLeft', 1, ())  #1124 (line in Coconut source)
            if _coconut_match_check_2:  #1124 (line in Coconut source)
                n = _coconut_match_set_name_n  #1124 (line in Coconut source)

                return n  #1124 (line in Coconut source)

        if not _coconut_match_check_2:  #1125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1125 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("left" not in _coconut_match_kwargs):  #1125 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #1125 (line in Coconut source)
                if not _coconut_match_kwargs:  #1125 (line in Coconut source)
                    _coconut_match_check_2 = True  #1125 (line in Coconut source)
            if _coconut_match_check_2:  #1125 (line in Coconut source)
                left = _coconut_match_set_name_left  #1125 (line in Coconut source)

                return left  #1125 (line in Coconut source)



        if not _coconut_match_check_2:  #1117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _column_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #1117 (line in Coconut source)




@_coconut_tco  #1128 (line in Coconut source)
def _scrolled(  #1128 (line in Coconut source)
    typ: ViewportType,  #1129 (line in Coconut source)
    content: (_coconut.typing.Tuple[int, int]),  #1130 (line in Coconut source)
    vp: Viewport,  #1131 (line in Coconut source)
    request: ScrollRequest  #1132 (line in Coconut source)
    ) -> Viewport:  #1133 (line in Coconut source)
    width, height = vp.vpSize  #1134 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1135 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else clamp(  #1136 (line in Coconut source)
            0, content[0] - width, _column_after(request, vp.vpLeft, width, content[0])),  #1137 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else clamp(  #1139 (line in Coconut source)
            0, content[1] - height, _row_after(request, vp.vpTop, height, content[1])))  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrolled)  #1128 (line in Coconut source)


def _start_to_show(start: int, size: int, wanted: int, wanted_size: int) -> int:  #1145 (line in Coconut source)
    """Where to scroll to, for something to be seen: its start, if there isn't room for all of it."""  #1146 (line in Coconut source)
    return min(wanted, start + max(0, wanted + wanted_size - (start + size)))  #1147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_to_show)  #1145 (line in Coconut source)


@_coconut_tco  #1150 (line in Coconut source)
def _showing(typ: ViewportType, vp: Viewport, request: VisibilityRequest) -> Viewport:  #1150 (line in Coconut source)
    width, height = vp.vpSize  #1151 (line in Coconut source)
    column, row = request.vrPosition.loc  #1152 (line in Coconut source)
    return _coconut_tail_call_of(vp._replace)(  #1153 (line in Coconut source)
        vpLeft=vp.vpLeft if (isinstance)(typ, Vertical) else _start_to_show(  #1154 (line in Coconut source)
            vp.vpLeft, width, column, request.vrSize[0]),  #1155 (line in Coconut source)
        vpTop=vp.vpTop if (isinstance)(typ, Horizontal) else _start_to_show(  #1157 (line in Coconut source)
            vp.vpTop, height, row, request.vrSize[1]))  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_showing)  #1150 (line in Coconut source)


if TYPE_CHECKING:  #1163 (line in Coconut source)
    @_coconut_tco  #1163 (line in Coconut source)
    def _release(typ: ViewportType, width: int, height: int, p: Widget[T.Any]) -> Maybe[Widget[T.Any]]:  #1163 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1163 (line in Coconut source)
            if _coconut.isinstance(typ, _coconut.unhandled_data_type(Vertical, 0)[0] or Vertical) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Horizontal, 0)[0] or Horizontal) or _coconut.isinstance(typ, _coconut.unhandled_data_type(Both, 0)[0] or Both):  #1163 (line in Coconut source)
                pass  #1163 (line in Coconut source)
            else:  #1163 (line in Coconut source)
                _coconut.match_must_be_total(typ)  #1163 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1171 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1172 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Both, 'Both', 0)  # type: _coconut_matched_fields  #1173 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Vertical, _coconut.typing.cast(Vertical, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1171 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_4):  #1171 (line in Coconut source)
            return vRelease(hLimit(width, p))  #1171 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Horizontal, _coconut.typing.cast(Horizontal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1172 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_5):  #1172 (line in Coconut source)
            return hRelease(vLimit(height, p))  #1172 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Both, _coconut.typing.cast(Both, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1173 (line in Coconut source)
        if _coconut.is_instance(typ, _coconut_case_instance_6):  #1173 (line in Coconut source)
            return vRelease(p).__bind__(hRelease)  #1173 (line in Coconut source)


        raise _coconut.NotImplementedError  #1163 (line in Coconut source)
else:  #1163 (line in Coconut source)
    @_coconut_tco  #1163 (line in Coconut source)
    @_coconut_match_params('1 typ, width, height, p', {"typ": 'ViewportType', "width": 'int', "height": 'int', "p": 'Widget[T.Any]', "return": 'Maybe[Widget[T.Any]]'})  #1163 (line in Coconut source)
    def _release(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1163 (line in Coconut source)
        """Without a limit, the way that the viewport scrolls."""  #1163 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1163 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1163 (line in Coconut source)
        if not _coconut_match_check_3:  #1171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1171 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("width" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1171 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #1171 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #1171 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Vertical if TYPE_CHECKING or _coconut_type(Vertical) is _coconut_type else _coconut_checkable(Vertical)):  #1171 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Vertical, 'Vertical', 0)  # type: _coconut_matched_fields  #1171 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_30  #1171 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #1171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1171 (line in Coconut source)
                            _coconut_match_check_3 = True  #1171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #1171 (line in Coconut source)
                        _coconut_match_check_3 = None  #1171 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, Vertical, 'Vertical', 0, ())  #1171 (line in Coconut source)
            if _coconut_match_check_3:  #1171 (line in Coconut source)
                width = _coconut_match_set_name_width  #1171 (line in Coconut source)
                p = _coconut_match_set_name_p  #1171 (line in Coconut source)

                return _coconut_tail_call_of(vRelease)(hLimit(width, p))  #1171 (line in Coconut source)

        if not _coconut_match_check_3:  #1172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1172 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1172 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #1172 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("height")  #1172 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Horizontal if TYPE_CHECKING or _coconut_type(Horizontal) is _coconut_type else _coconut_checkable(Horizontal)):  #1172 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, Horizontal, 'Horizontal', 0)  # type: _coconut_matched_fields  #1172 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_33  #1172 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_34  #1172 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #1172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1172 (line in Coconut source)
                            _coconut_match_check_3 = True  #1172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #1172 (line in Coconut source)
                        _coconut_match_check_3 = None  #1172 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, Horizontal, 'Horizontal', 0, ())  #1172 (line in Coconut source)
            if _coconut_match_check_3:  #1172 (line in Coconut source)
                height = _coconut_match_set_name_height  #1172 (line in Coconut source)
                p = _coconut_match_set_name_p  #1172 (line in Coconut source)

                return _coconut_tail_call_of(hRelease)(vLimit(height, p))  #1172 (line in Coconut source)

        if not _coconut_match_check_3:  #1173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1173 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #1173 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #1173 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #1173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both)):  #1173 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Both, 'Both', 0)  # type: _coconut_matched_fields  #1173 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37  #1173 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #1173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1173 (line in Coconut source)
                            _coconut_match_check_3 = True  #1173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #1173 (line in Coconut source)
                        _coconut_match_check_3 = None  #1173 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, Both, 'Both', 0, ())  #1173 (line in Coconut source)
            if _coconut_match_check_3:  #1173 (line in Coconut source)
                p = _coconut_match_set_name_p  #1173 (line in Coconut source)

                return _coconut_tail_call_of(vRelease(p).__bind__)(hRelease)  #1173 (line in Coconut source)



        if not _coconut_match_check_3:  #1163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #1163 (line in Coconut source)




@_coconut_tco  #1176 (line in Coconut source)
def _with_viewport(  #1176 (line in Coconut source)
    name: T.Any,  #1177 (line in Coconut source)
    vp: Viewport,  #1178 (line in Coconut source)
    state: RenderState[T.Any]  #1179 (line in Coconut source)
    ) -> RenderState[T.Any]:  #1180 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(viewportMap=state.viewportMap | {name: vp})  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_viewport)  #1176 (line in Coconut source)


_coconut_typevar_N_59 = _coconut.typing.TypeVar("_coconut_typevar_N_59", infer_variance=True)  #1184 (line in Coconut source)

@_coconut_tco  #1189 (line in Coconut source)
def viewport(name: _coconut_typevar_N_59, typ: ViewportType, p: Widget[_coconut_typevar_N_59]) -> Widget[_coconut_typevar_N_59]:  #1184 (line in Coconut source)
    """
    viewport :: (Ord n, Show n) => n -> ViewportType -> Widget n -> Widget n
    -- shows part of a widget that may be larger than there's room for; it's
    --  scrolled by viewportScroll(name), or to show what's visible in it
    """  #1189 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(  #1190 (line in Coconut source)
        name,  #1191 (line in Coconut source)
        Widget(  #1192 (line in Coconut source)
            Greedy(),  #1193 (line in Coconut source)
            Greedy(),  #1194 (line in Coconut source)
            RenderM(lambda context, state: _draw_viewport(name, typ, p, context, state))))  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewport)  #1184 (line in Coconut source)


@_coconut_tco  #1200 (line in Coconut source)
def _draw_viewport(  #1200 (line in Coconut source)
    name: T.Any,  #1201 (line in Coconut source)
    typ: ViewportType,  #1202 (line in Coconut source)
    p: Widget[T.Any],  #1203 (line in Coconut source)
    context: Context[T.Any],  #1204 (line in Coconut source)
    state: RenderState[T.Any]  #1205 (line in Coconut source)
    ) -> _Drawn:  #1206 (line in Coconut source)
    if name in state.observedNames:  #1207 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #1208 (line in Coconut source)
            f"Error: while rendering the interface, the name {name!r} was seen more than once. "  #1209 (line in Coconut source)
            + "Each of the viewports in an interface has to have a name of its own.")  #1210 (line in Coconut source)
    v_renderer = fromMaybe(verticalScrollbarRenderer, context.ctxVScrollBarRenderer)  #1212 (line in Coconut source)
    h_renderer = fromMaybe(horizontalScrollbarRenderer, context.ctxHScrollBarRenderer)  #1213 (line in Coconut source)
    size = width, height = (  #1214 (line in Coconut source)
        context.availWidth - (  #1215 (line in Coconut source)
            v_renderer.scrollbarWidthAllocation  #1216 (line in Coconut source)
            if (isinstance)(context.ctxVScrollBarOrientation, Just)  #1217 (line in Coconut source)
            else 0),  #1218 (line in Coconut source)
        context.availHeight - (  #1220 (line in Coconut source)
            h_renderer.scrollbarHeightAllocation  #1221 (line in Coconut source)
            if (isinstance)(context.ctxHScrollBarOrientation, Just) else 0))  #1222 (line in Coconut source)
    first = state.viewportMap.get(name, Viewport(0, 0, size, (0, 0)))._replace(  #1226 (line in Coconut source)
        vpSize=size)  #1227 (line in Coconut source)
    _coconut_match_result_0: Widget[T.Any]  #1229 (line in Coconut source)
    _coconut_case_match_to_0 = _release(typ, width, height, p)  #1229 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #1230 (line in Coconut source)
    if TYPE_CHECKING:  #1230 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #1230 (line in Coconut source)
        _coconut_match_set_name_free = _coconut.unmatched  #1230 (line in Coconut source)
        free = _coconut.unmatched  #1230 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1230 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #1230 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #1230 (line in Coconut source)
            _coconut_match_set_name_free = _coconut_match_temp_39[0]  #1230 (line in Coconut source)
            _coconut_case_match_check_0 = True  #1230 (line in Coconut source)
    if _coconut_case_match_check_0:  #1230 (line in Coconut source)
        free = _coconut_match_set_name_free  #1230 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #1230 (line in Coconut source)
        _coconut_match_result_0 = free  #1230 (line in Coconut source)
    else:  #1231 (line in Coconut source)
        if TYPE_CHECKING:  #1231 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1231 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1231 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #1231 (line in Coconut source)
                _coconut_case_match_check_0 = True  #1231 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #1231 (line in Coconut source)
            _coconut_match_result_0 = error(f"tried to embed a widget that takes all the room there is in the viewport {name!r}, "  #1231 (line in Coconut source)
                + "in a direction that it scrolls")  #1232 (line in Coconut source)
        else:  #1229 (line in Coconut source)
            if TYPE_CHECKING:  #1229 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #1229 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1229 (line in Coconut source)
                    _coconut.match_already_handled()  #1229 (line in Coconut source)
                else:  #1229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #1229 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #1229 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #1229 (line in Coconut source)
                raise _coconut_MatchError('released: Widget[T.Any] = match _release(typ, width, height, p):', _coconut_case_match_to_0)  #1229 (line in Coconut source)

    released: Widget[T.Any] = _coconut_match_result_0  #1229 (line in Coconut source)

    contents, drawn = released.render.run(  #1233 (line in Coconut source)
        context,  #1234 (line in Coconut source)
        _with_viewport(name, first, state)._replace(  #1235 (line in Coconut source)
            observedNames=state.observedNames | {name}))  #1236 (line in Coconut source)
    content_size = content_width, content_height = _image_size(contents)  #1239 (line in Coconut source)
    # (the last request to be made is the first in the list)
    requests = [request for n, request in reversed(state.rsScrollRequests) if n == name]  #1241 (line in Coconut source)
    scrolled = reduce(_coconut_partial(_scrolled, typ, content_size), requests, first)  #1242 (line in Coconut source)
    shown = reduce(_coconut_partial(_showing, typ), contents.visibilityRequests, scrolled)  #1243 (line in Coconut source)
    vp = shown._replace(  #1244 (line in Coconut source)
        vpTop=0 if content_height < height and not (isinstance)(typ, Horizontal) else shown.vpTop,  #1245 (line in Coconut source)
        vpLeft=0 if content_width < width and not (isinstance)(typ, Vertical) else shown.vpLeft,  #1246 (line in Coconut source)
        vpContentSize=content_size)  #1247 (line in Coconut source)
    after = _with_viewport(name, vp, drawn)  #1249 (line in Coconut source)
    part, final = fromMaybe(emptyWidget, _release(  #1250 (line in Coconut source)
        typ, width, height, cropLeftBy(vp.vpLeft, cropTopBy(vp.vpTop, drawnAs(contents)))  #1251 (line in Coconut source)
        )).render.run(context, after)  #1252 (line in Coconut source)
    if not imageWidth(part.image) and not imageHeight(part.image):  #1253 (line in Coconut source)
        blank = charFill(context.attr, " ", context.availWidth, context.availHeight)  #1254 (line in Coconut source)
        return emptyResult._replace(image=blank), final  #1255 (line in Coconut source)
    inside: Widget[T.Any] = Widget(Fixed(), Fixed(), RenderM(lambda c, s: (  #1256 (line in Coconut source)
        _crop_result(c, _crop_layers(c, s, part._replace(visibilityRequests=()))), s)))  #1257 (line in Coconut source)
    body = vLimit(height, hLimit(width, padBottom(Max(), padRight(Max(), inside))))  #1259 (line in Coconut source)
    _coconut_case_match_to_1 = context.ctxHScrollBarOrientation  #1260 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1261 (line in Coconut source)
    if TYPE_CHECKING:  #1261 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1261 (line in Coconut source)
        _coconut_match_set_name_h_side = _coconut.unmatched  #1261 (line in Coconut source)
        h_side = _coconut.unmatched  #1261 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1261 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #1261 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #1261 (line in Coconut source)
            _coconut_match_set_name_h_side = _coconut_match_temp_41[0]  #1261 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1261 (line in Coconut source)
    if _coconut_case_match_check_1:  #1261 (line in Coconut source)
        h_side = _coconut_match_set_name_h_side  #1261 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1261 (line in Coconut source)
        if TYPE_CHECKING:  #1261 (line in Coconut source)
            assert _coconut.isinstance(context.ctxHScrollBarOrientation, Just)  #1261 (line in Coconut source)
        h_bar = _h_scrollbar(h_renderer, h_side, name, context, vp)  #1262 (line in Coconut source)
        with_h = vBox([h_bar, body] if h_side == OnTop() else [body, h_bar])  #1263 (line in Coconut source)
    else:  #1264 (line in Coconut source)
        if TYPE_CHECKING:  #1264 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1264 (line in Coconut source)
            assert not _coconut.isinstance(context.ctxHScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1264 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1264 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1264 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #1264 (line in Coconut source)
                _coconut_case_match_check_1 = True  #1264 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1264 (line in Coconut source)
            if TYPE_CHECKING:  #1264 (line in Coconut source)
                assert _coconut.isinstance(context.ctxHScrollBarOrientation, Nothing)  #1264 (line in Coconut source)
            with_h = body  #1264 (line in Coconut source)
        else:  #1260 (line in Coconut source)
            if TYPE_CHECKING:  #1260 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1260 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1260 (line in Coconut source)
                    _coconut.match_already_handled()  #1260 (line in Coconut source)
                else:  #1260 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #1260 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #1260 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #1260 (line in Coconut source)
                raise _coconut_MatchError('with_h = match context.ctxHScrollBarOrientation:', _coconut_case_match_to_1)  #1260 (line in Coconut source)

    _coconut_case_match_to_2 = context.ctxVScrollBarOrientation  #1265 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1266 (line in Coconut source)
    if TYPE_CHECKING:  #1266 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1266 (line in Coconut source)
        _coconut_match_set_name_v_side = _coconut.unmatched  #1266 (line in Coconut source)
        v_side = _coconut.unmatched  #1266 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1266 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #1266 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #1266 (line in Coconut source)
            _coconut_match_set_name_v_side = _coconut_match_temp_43[0]  #1266 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1266 (line in Coconut source)
    if _coconut_case_match_check_2:  #1266 (line in Coconut source)
        v_side = _coconut_match_set_name_v_side  #1266 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1266 (line in Coconut source)
        if TYPE_CHECKING:  #1266 (line in Coconut source)
            assert _coconut.isinstance(context.ctxVScrollBarOrientation, Just)  #1266 (line in Coconut source)
        v_bar = _v_scrollbar(v_renderer, v_side, name, context, vp)  #1267 (line in Coconut source)
        with_both = hBox([v_bar, with_h] if v_side == OnLeft() else [with_h, v_bar])  #1268 (line in Coconut source)
    else:  #1269 (line in Coconut source)
        if TYPE_CHECKING:  #1269 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1269 (line in Coconut source)
            assert not _coconut.isinstance(context.ctxVScrollBarOrientation, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1269 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1269 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #1269 (line in Coconut source)
                _coconut_case_match_check_2 = True  #1269 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1269 (line in Coconut source)
            if TYPE_CHECKING:  #1269 (line in Coconut source)
                assert _coconut.isinstance(context.ctxVScrollBarOrientation, Nothing)  #1269 (line in Coconut source)
            with_both = with_h  #1269 (line in Coconut source)
        else:  #1265 (line in Coconut source)
            if TYPE_CHECKING:  #1265 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1265 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1265 (line in Coconut source)
                    _coconut.match_already_handled()  #1265 (line in Coconut source)
                else:  #1265 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #1265 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #1265 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #1265 (line in Coconut source)
                raise _coconut_MatchError('with_both = match context.ctxVScrollBarOrientation:', _coconut_case_match_to_2)  #1265 (line in Coconut source)

    return _coconut_tail_call_of(with_both.render.run)(context, final)  #1270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_viewport)  #1200 (line in Coconut source)


@_coconut_tco  #1273 (line in Coconut source)
def _part(  #1273 (line in Coconut source)
    name: T.Any,  #1274 (line in Coconut source)
    make: Maybe[T.Any],  #1275 (line in Coconut source)
    element: ClickableScrollbarElement,  #1276 (line in Coconut source)
    p: Widget[T.Any]  #1277 (line in Coconut source)
    ) -> Widget[T.Any]:  #1278 (line in Coconut source)
    """Part of a scroll bar, which can be clicked on if it has a name."""  #1279 (line in Coconut source)
    _coconut_case_match_to_3 = make  #1280 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #1281 (line in Coconut source)
    if TYPE_CHECKING:  #1281 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #1281 (line in Coconut source)
        _coconut_match_set_name_func = _coconut.unmatched  #1281 (line in Coconut source)
        func = _coconut.unmatched  #1281 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1281 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1281 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #1281 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_45[0]  #1281 (line in Coconut source)
            _coconut_case_match_check_3 = True  #1281 (line in Coconut source)
    if _coconut_case_match_check_3:  #1281 (line in Coconut source)
        func = _coconut_match_set_name_func  #1281 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #1281 (line in Coconut source)
        return _coconut_tail_call_of(clickable)(func(element, name), p)  #1281 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #1282 (line in Coconut source)
        if TYPE_CHECKING:  #1282 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1282 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1282 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1282 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #1282 (line in Coconut source)
                _coconut_case_match_check_3 = True  #1282 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #1282 (line in Coconut source)
            return p  #1282 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #1280 (line in Coconut source)
        if TYPE_CHECKING:  #1280 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1280 (line in Coconut source)
                _coconut.match_already_handled()  #1280 (line in Coconut source)
            else:  #1280 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #1280 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #1280 (line in Coconut source)

    raise _coconut_MatchError('match make:', _coconut_case_match_to_3)  #1280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #1273 (line in Coconut source)


@_coconut_tco  #1285 (line in Coconut source)
def _v_scrollbar(  #1285 (line in Coconut source)
    renderer: VScrollbarRenderer[T.Any],  #1286 (line in Coconut source)
    side: VScrollBarOrientation,  #1287 (line in Coconut source)
    name: T.Any,  #1288 (line in Coconut source)
    context: Context[T.Any],  #1289 (line in Coconut source)
    vp: Viewport  #1290 (line in Coconut source)
    ) -> Widget[T.Any]:  #1291 (line in Coconut source)
    """verticalScrollbar"""  #1292 (line in Coconut source)
    return _coconut_tail_call_of(hLimit)(renderer.scrollbarWidthAllocation, (padRight if side == OnLeft() else padLeft)(Max(), _scrollbar(  #1293 (line in Coconut source)
        _down,  #1294 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxVScrollBarClickableConstr), (  #1295 (line in Coconut source)
            renderer.renderVScrollbarHandleBefore, renderer.renderVScrollbarHandleAfter  #1297 (line in Coconut source)
        ) if context.ctxVScrollBarShowHandles else None,  #1298 (line in Coconut source)
        renderer.renderVScrollbar,  #1299 (line in Coconut source)
        renderer.renderVScrollbarTrough,  #1300 (line in Coconut source)
        vp.vpSize[1],  #1301 (line in Coconut source)
        vp.vpTop,  #1302 (line in Coconut source)
        vp.vpContentSize[1])))  #1303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v_scrollbar)  #1285 (line in Coconut source)


@_coconut_tco  #1307 (line in Coconut source)
def _h_scrollbar(  #1307 (line in Coconut source)
    renderer: HScrollbarRenderer[T.Any],  #1308 (line in Coconut source)
    side: HScrollBarOrientation,  #1309 (line in Coconut source)
    name: T.Any,  #1310 (line in Coconut source)
    context: Context[T.Any],  #1311 (line in Coconut source)
    vp: Viewport  #1312 (line in Coconut source)
    ) -> Widget[T.Any]:  #1313 (line in Coconut source)
    """horizontalScrollbar"""  #1314 (line in Coconut source)
    return _coconut_tail_call_of(vLimit)(renderer.scrollbarHeightAllocation, (padBottom if side == OnTop() else padTop)(Max(), _scrollbar(  #1315 (line in Coconut source)
        _right,  #1316 (line in Coconut source)
        _coconut_partial(_part, name, context.ctxHScrollBarClickableConstr), (  #1317 (line in Coconut source)
            renderer.renderHScrollbarHandleBefore, renderer.renderHScrollbarHandleAfter  #1319 (line in Coconut source)
        ) if context.ctxHScrollBarShowHandles else None,  #1320 (line in Coconut source)
        renderer.renderHScrollbar,  #1321 (line in Coconut source)
        renderer.renderHScrollbarTrough,  #1322 (line in Coconut source)
        vp.vpSize[0],  #1323 (line in Coconut source)
        vp.vpLeft,  #1324 (line in Coconut source)
        vp.vpContentSize[0])))  #1325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_h_scrollbar)  #1307 (line in Coconut source)


@_coconut_tco  #1329 (line in Coconut source)
def _scrollbar(  #1329 (line in Coconut source)
    way: _Direction,  #1330 (line in Coconut source)
    part: T.Any,  #1331 (line in Coconut source)
    handles: _coconut.typing.Optional[(_coconut.typing.Tuple[Widget[T.Any], Widget[T.Any]])],  #1332 (line in Coconut source)
    bar: Widget[T.Any],  #1333 (line in Coconut source)
    trough: Widget[T.Any],  #1334 (line in Coconut source)
    size: int,  #1335 (line in Coconut source)
    offset: int,  #1336 (line in Coconut source)
    content: int  #1337 (line in Coconut source)
    ) -> Widget[T.Any]:  #1338 (line in Coconut source)
    @_coconut_tco  #1339 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #1339 (line in Coconut source)
        length = way.available(context)  #1340 (line in Coconut source)
        bar_size = min(length, max(1, round(size / content * length)))  #1341 (line in Coconut source)
        start = (  #1342 (line in Coconut source)
            0 if offset == 0  #1343 (line in Coconut source)
            else length - bar_size if offset == content - size  #1344 (line in Coconut source)
            else min(length - bar_size - 1, max(1, round(length * offset / content))))  #1345 (line in Coconut source)
        whole = way.limit(length, trough) if bar_size == length else _box(way, [  #1347 (line in Coconut source)
            part(  #1348 (line in Coconut source)
                SBTroughBefore(),  #1349 (line in Coconut source)
                withDefAttr(scrollbarTroughAttr, way.limit(start, trough))),  #1350 (line in Coconut source)
            part(SBBar(), withDefAttr(scrollbarAttr, way.limit(bar_size, bar))),  #1352 (line in Coconut source)
            part(  #1353 (line in Coconut source)
                SBTroughAfter(),  #1354 (line in Coconut source)
                withDefAttr(  #1355 (line in Coconut source)
                    scrollbarTroughAttr, way.limit(length - start - bar_size, trough)))])  #1356 (line in Coconut source)
        return _coconut_tail_call_of(whole.render.run)(context, state)  #1360 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #1339 (line in Coconut source)


    sizes = (Fixed(), Greedy()) if way is _down else (Greedy(), Fixed())  #1362 (line in Coconut source)
    body = way.limit(size, trough) if content == 0 else Widget(*sizes, RenderM(draw))  #1363 (line in Coconut source)
    if handles is None:  #1364 (line in Coconut source)
        return body  #1365 (line in Coconut source)
    before, after = handles  #1366 (line in Coconut source)
    return _coconut_tail_call_of(_box)(way, [  #1367 (line in Coconut source)
        way.limit(1, part(SBHandleBefore(), withDefAttr(scrollbarHandleAttr, before))),  #1368 (line in Coconut source)
        body,  #1369 (line in Coconut source)
        way.limit(1, part(SBHandleAfter(), withDefAttr(scrollbarHandleAttr, after)))])  #1370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrollbar)  #1329 (line in Coconut source)


_coconut_typevar_N_60 = _coconut.typing.TypeVar("_coconut_typevar_N_60", infer_variance=True)  #1374 (line in Coconut source)

@_coconut_tco  #1378 (line in Coconut source)
def unsafeLookupViewport(name: _coconut_typevar_N_60) -> RenderM[_coconut_typevar_N_60, Maybe[Viewport]]:  #1374 (line in Coconut source)
    """
    unsafeLookupViewport :: Ord n => n -> RenderM n (Maybe Viewport)
    -- as it was in the last frame, unless it's been drawn already in this one
    """  #1378 (line in Coconut source)
    return _coconut_tail_call_of(getsRenderState)(  #1379 (line in Coconut source)
        lambda state: Just(state.viewportMap[name]) if name in state.viewportMap else nothing)  #1380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLookupViewport)  #1374 (line in Coconut source)


__all__ = [  #1384 (line in Coconut source)
    "drawnAs",  #1385 (line in Coconut source)
    "textWidth",  #1386 (line in Coconut source)
    "raw",  #1387 (line in Coconut source)
    "emptyWidget",  #1388 (line in Coconut source)
    "txt",  #1389 (line in Coconut source)
    "str_",  #1390 (line in Coconut source)
    "char",  #1391 (line in Coconut source)
    "txtWrap",  #1392 (line in Coconut source)
    "txtWrapWith",  #1393 (line in Coconut source)
    "strWrap",  #1394 (line in Coconut source)
    "strWrapWith",  #1395 (line in Coconut source)
    "fill",  #1396 (line in Coconut source)
    "hyperlink",  #1397 (line in Coconut source)
    "withBorderStyle",  #1398 (line in Coconut source)
    "joinBorders",  #1399 (line in Coconut source)
    "separateBorders",  #1400 (line in Coconut source)
    "freezeBorders",  #1401 (line in Coconut source)
    "withAttr",  #1402 (line in Coconut source)
    "updateAttrMap",  #1403 (line in Coconut source)
    "modifyDefAttr",  #1404 (line in Coconut source)
    "withDefAttr",  #1405 (line in Coconut source)
    "forceAttr",  #1406 (line in Coconut source)
    "forceAttrAllowStyle",  #1407 (line in Coconut source)
    "overrideAttr",  #1408 (line in Coconut source)
    "hLimit",  #1409 (line in Coconut source)
    "vLimit",  #1410 (line in Coconut source)
    "hLimitPercent",  #1411 (line in Coconut source)
    "vLimitPercent",  #1412 (line in Coconut source)
    "setAvailableSize",  #1413 (line in Coconut source)
    "hRelease",  #1414 (line in Coconut source)
    "vRelease",  #1415 (line in Coconut source)
    "vBox",  #1416 (line in Coconut source)
    "hBox",  #1417 (line in Coconut source)
    "Padding",  #1418 (line in Coconut source)
    "padLeft",  #1419 (line in Coconut source)
    "padRight",  #1420 (line in Coconut source)
    "padTop",  #1421 (line in Coconut source)
    "padBottom",  #1422 (line in Coconut source)
    "padLeftRight",  #1423 (line in Coconut source)
    "padTopBottom",  #1424 (line in Coconut source)
    "padAll",  #1425 (line in Coconut source)
    "translateLayer",  #1426 (line in Coconut source)
    "clampLayerToScreen",  #1427 (line in Coconut source)
    "layerRelativeTo",  #1428 (line in Coconut source)
    "above",  #1429 (line in Coconut source)
    "cropLeftBy",  #1430 (line in Coconut source)
    "cropTopBy",  #1431 (line in Coconut source)
    "cropRightBy",  #1432 (line in Coconut source)
    "cropBottomBy",  #1433 (line in Coconut source)
    "cropLeftTo",  #1434 (line in Coconut source)
    "cropRightTo",  #1435 (line in Coconut source)
    "cropTopTo",  #1436 (line in Coconut source)
    "cropBottomTo",  #1437 (line in Coconut source)
    "reportExtent",  #1438 (line in Coconut source)
    "clickable",  #1439 (line in Coconut source)
    "showCursor",  #1440 (line in Coconut source)
    "putCursor",  #1441 (line in Coconut source)
    "visible",  #1442 (line in Coconut source)
    "visibleRegion",  #1443 (line in Coconut source)
    "cached",  #1444 (line in Coconut source)
    "withVScrollBars",  #1445 (line in Coconut source)
    "withHScrollBars",  #1446 (line in Coconut source)
    "withVScrollBarHandles",  #1447 (line in Coconut source)
    "withHScrollBarHandles",  #1448 (line in Coconut source)
    "withVScrollBarRenderer",  #1449 (line in Coconut source)
    "withHScrollBarRenderer",  #1450 (line in Coconut source)
    "withClickableVScrollBars",  #1451 (line in Coconut source)
    "withClickableHScrollBars",  #1452 (line in Coconut source)
    "verticalScrollbarRenderer",  #1453 (line in Coconut source)
    "horizontalScrollbarRenderer",  #1454 (line in Coconut source)
    "scrollbarAttr",  #1455 (line in Coconut source)
    "scrollbarTroughAttr",  #1456 (line in Coconut source)
    "scrollbarHandleAttr",  #1457 (line in Coconut source)
    "viewport",  #1458 (line in Coconut source)
    "unsafeLookupViewport", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U3d_U3e",  #1459 (line in Coconut source)
    "Pad",  #1462 (line in Coconut source)
    "Max"]  #1463 (line in Coconut source)
