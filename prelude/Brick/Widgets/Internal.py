#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62089bfd

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Brick/Widgets/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Internal: from the widgets of each layer to a picture.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Brick.AttrMap import AttrMap  #8 (line in Coconut source)
from prelude.Brick.AttrMap import AttrName  #8 (line in Coconut source)
from prelude.Brick.AttrMap import attrMap  #8 (line in Coconut source)
from prelude.Brick.BorderMap import crop as _crop_borders  #9 (line in Coconut source)
from prelude.Brick.Types.Common import BorderStyle  #10 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #10 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #10 (line in Coconut source)
from prelude.Brick.Types.Common import defaultBorderStyle  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import CursorLocation  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import Extent  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import LayerExtents  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import Reposition  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #11 (line in Coconut source)
from prelude.Brick.Types.Internal import getContext  #11 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #24 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defAttr  #25 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import Image  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import char  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import resize  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import translate  #26 (line in Coconut source)
from prelude.Graphics.Vty.Image import crop as _crop_image  #35 (line in Coconut source)
from prelude.Graphics.Vty.Picture import FilledBackground  #36 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Picture  #36 (line in Coconut source)
from prelude.Graphics.Vty.Picture import picForLayers  #36 (line in Coconut source)


def resultSize(result: Result[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #39 (line in Coconut source)
    return (imageWidth(result.image), imageHeight(result.image))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultSize)  #39 (line in Coconut source)


def _correction(offset: int, size: int, limit: int) -> int:  #42 (line in Coconut source)
    """How far to move something for it to be on the screen."""  #43 (line in Coconut source)
    return -offset if offset < 0 else min(0, limit - (offset + size))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_correction)  #42 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _translated(region: DisplayRegion, result: Result[T.Any]) -> Result[T.Any]:  #47 (line in Coconut source)
    """A layer, where it's going to be."""  #48 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = resultSize(result)  #50 (line in Coconut source)
    _coconut_where_by_0 = result.translationOffset  #51 (line in Coconut source)
    _coconut_where_offset_0 = Location(  #52 (line in Coconut source)
        _coconut_where_by_0.column + (  #53 (line in Coconut source)
            _correction(_coconut_where_by_0.column, _coconut_where_w_0, region[0])  #54 (line in Coconut source)
            if result.horizontalClampPolicy == Reposition()  #55 (line in Coconut source)
            else 0),  #56 (line in Coconut source)
        _coconut_where_by_0.row + (  #58 (line in Coconut source)
            _correction(_coconut_where_by_0.row, _coconut_where_h_0, region[1])  #59 (line in Coconut source)
            if result.verticalClampPolicy == Reposition()  #60 (line in Coconut source)
            else 0))  #61 (line in Coconut source)


    return _coconut_tail_call_of(addResultOffset)(_coconut_where_offset_0, result._replace(image=translate(_coconut_where_offset_0.column, _coconut_where_offset_0.row, result.image)))  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_translated)  #47 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    _Layer = _coconut.TypeAliasType("_Layer", '(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), Result[T.Any]])')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _Layer = _coconut_type_alias('_Layer', '(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), Result[T.Any]])', _coconut.globals())  #66 (line in Coconut source)



def _extra_layers(region: DisplayRegion, result: Result[T.Any]) -> T.List[_Layer]:  #69 (line in Coconut source)
    """The layers above one, with the topmost first, and their sizes before they were moved."""  #70 (line in Coconut source)
    return [  #71 (line in Coconut source)
        layer  #72 (line in Coconut source)
        for extra in result.extraLayers  #73 (line in Coconut source)
        for moved in [_translated(region, extra),]  #74 (line in Coconut source)
        for layer in [*_extra_layers(region, moved), (resultSize(extra), moved)]]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extra_layers)  #69 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #79 (line in Coconut source)

def renderFinal(  #79 (line in Coconut source)
    attrs: AttrMap,  #80 (line in Coconut source)
    layers: _coconut.typing.Iterable[Widget[_coconut_typevar_N_0]],  #81 (line in Coconut source)
    region: DisplayRegion,  #82 (line in Coconut source)
    choose_cursor: _coconut.typing.Callable[[T.List[CursorLocation[_coconut_typevar_N_0]]], Maybe[CursorLocation[_coconut_typevar_N_0]]],  #83 (line in Coconut source)
    state: RenderState[_coconut_typevar_N_0]) -> (  #84 (line in Coconut source)
    _coconut.typing.Tuple[RenderState[_coconut_typevar_N_0], Picture, Maybe[CursorLocation[_coconut_typevar_N_0]], T.Tuple[LayerExtents[_coconut_typevar_N_0], ...]]):  #85 (line in Coconut source)
    """
    renderFinal :: Ord n => AttrMap -> [Widget n] -> DisplayRegion ->
        ([CursorLocation n] -> Maybe (CursorLocation n)) -> RenderState n ->
        (RenderState n, Picture, Maybe (CursorLocation n), [LayerExtents n])
    -- the topmost layer is first
    """  #91 (line in Coconut source)
    width, height = region  #92 (line in Coconut source)
    context: Context[_coconut_typevar_N_0] = Context(  #93 (line in Coconut source)
        AttrName(()), width, height, width, height, defaultBorderStyle, attrs, attrs)  #94 (line in Coconut source)

    def draw(before: (_coconut.typing.Tuple[RenderState[_coconut_typevar_N_0], T.List[_Layer]]), layer: Widget[_coconut_typevar_N_0]) -> (_coconut.typing.Tuple[RenderState[_coconut_typevar_N_0], T.List[_Layer]]):  #97 (line in Coconut source)
        so_far, above = before  #98 (line in Coconut source)
        drawn, after = cropToContext(layer).render.run(context, so_far)  #99 (line in Coconut source)
        main = _translated(region, drawn)  #100 (line in Coconut source)
        found = [*_extra_layers(region, main), (resultSize(drawn), main)]  #101 (line in Coconut source)
# (so that layers above can be put relative to what's in this one)
        reported = after.reportedExtents | {  #103 (line in Coconut source)
            e.extentName: e for _, r in found for e in r.extents}  #104 (line in Coconut source)
        return after._replace(reportedExtents=reported), found + above  #106 (line in Coconut source)

# (what's below is drawn first, for layerRelativeTo)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"_coconut": lambda: _coconut, "RenderState": lambda: RenderState, "_coconut_typevar_N_0": lambda: _coconut_typevar_N_0, "T": lambda: T, "_Layer": lambda: _Layer, "Widget": lambda: Widget})  #97 (line in Coconut source)


    after, drawn = reduce(draw, reversed(list(layers)), (state._replace(  #109 (line in Coconut source)
        reportedExtents=frozendict(),  #110 (line in Coconut source)
        observedNames=frozenset(),  #111 (line in Coconut source)
        clickableNames=frozenset()),  #112 (line in Coconut source)
        T.cast(T.List[_Layer], [])))  #113 (line in Coconut source)
    picture = picForLayers([resize(width, height, result.image) for _, result in drawn])  #114 (line in Coconut source)
    return (  #115 (line in Coconut source)
        after,  #116 (line in Coconut source)
        picture._replace(picBackground=FilledBackground(" ", defAttr)),  #117 (line in Coconut source)
        choose_cursor([cursor for _, result in drawn for cursor in result.cursors]),  #118 (line in Coconut source)
        tuple(  #119 (line in Coconut source)
            (LayerExtents(result.translationOffset, size, result.extents)  #120 (line in Coconut source)
            for size, result in drawn)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFinal)  #79 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def cropToContext(p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #126 (line in Coconut source)
    """cropToContext :: Widget n -> Widget n -- to as much room as there is"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(  #128 (line in Coconut source)
        p.hSize,  #129 (line in Coconut source)
        p.vSize,  #130 (line in Coconut source)
        RenderM(lambda context, state: _cropped(context, *p.render.run(context, state))))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropToContext)  #126 (line in Coconut source)


def _cropped(context: Context[T.Any], result: Result[T.Any], state: T.Any) -> (_coconut.typing.Tuple[Result[T.Any], T.Any]):  #135 (line in Coconut source)
    return (_crop_result(context, result), state)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cropped)  #135 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def cropResultToContext(result: Result[_coconut_typevar_N_2]) -> RenderM[_coconut_typevar_N_2, Result[_coconut_typevar_N_2]]:  #139 (line in Coconut source)
    """cropResultToContext :: Result n -> RenderM n (Result n)"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(getContext.__fmap__)(_coconut_complex_partial(_crop_result, {1: result}, 2, ()))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cropResultToContext)  #139 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _crop_result(context: Context[T.Any], result: Result[T.Any]) -> Result[T.Any]:  #144 (line in Coconut source)
    width, height = context.availWidth, context.availHeight  #145 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #146 (line in Coconut source)
        image=_crop_image(max(0, width), max(0, height), result.image),  #147 (line in Coconut source)
        cursors=tuple(  #148 (line in Coconut source)
            (c for c in result.cursors  #149 (line in Coconut source)
            if 0 <= c.cursorLocation.row < height and 0 <= c.cursorLocation.column < width)),  #150 (line in Coconut source)
        extents=tuple(  #152 (line in Coconut source)
            (e for extent in result.extents for e in _crop_extent(width, height, extent))),  #153 (line in Coconut source)
        borders=_crop_borders(Edges(0, height - 1, 0, width - 1), result.borders))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_result)  #144 (line in Coconut source)


def _crop_extent(  #159 (line in Coconut source)
    width: int,  #160 (line in Coconut source)
    height: int,  #161 (line in Coconut source)
    extent: Extent[T.Any]  #162 (line in Coconut source)
    ) -> T.List[Extent[T.Any]]:  #163 (line in Coconut source)
    """None, if it's all outside."""  #164 (line in Coconut source)
    (column, row), (w, h) = extent.extentUpperLeft.loc, extent.extentSize  #165 (line in Coconut source)
    left, right = (min(width, max(0, x)) for x in (column, column + w))  #166 (line in Coconut source)
    top, bottom = (min(height, max(0, y)) for y in (row, row + h))  #167 (line in Coconut source)
    return [  #168 (line in Coconut source)
        Extent(extent.extentName, Location(left, top), (right - left, bottom - top)),  #169 (line in Coconut source)
        ] if right > left and bottom > top else []  #170 (line in Coconut source)


# (from which sides something is drawn on: the top, bottom, left, and right)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crop_extent)  #159 (line in Coconut source)


_border_chars: T.Dict[T.Any, _coconut.typing.Callable[[BorderStyle], str]] = {  #174 (line in Coconut source)
    (False, False, False, False): const(" "),  #175 (line in Coconut source)
    (False, True, False, True): ((lambda _coconut_obj: _coconut_obj.bsCornerTL) if TYPE_CHECKING else _coconut.operator.attrgetter("bsCornerTL")),  #176 (line in Coconut source)
    (False, True, True, False): ((lambda _coconut_obj: _coconut_obj.bsCornerTR) if TYPE_CHECKING else _coconut.operator.attrgetter("bsCornerTR")),  #177 (line in Coconut source)
    (True, False, False, True): ((lambda _coconut_obj: _coconut_obj.bsCornerBL) if TYPE_CHECKING else _coconut.operator.attrgetter("bsCornerBL")),  #178 (line in Coconut source)
    (True, False, True, False): ((lambda _coconut_obj: _coconut_obj.bsCornerBR) if TYPE_CHECKING else _coconut.operator.attrgetter("bsCornerBR")),  #179 (line in Coconut source)
    (False, True, True, True): ((lambda _coconut_obj: _coconut_obj.bsIntersectT) if TYPE_CHECKING else _coconut.operator.attrgetter("bsIntersectT")),  #180 (line in Coconut source)
    (True, False, True, True): ((lambda _coconut_obj: _coconut_obj.bsIntersectB) if TYPE_CHECKING else _coconut.operator.attrgetter("bsIntersectB")),  #181 (line in Coconut source)
    (True, True, False, True): ((lambda _coconut_obj: _coconut_obj.bsIntersectL) if TYPE_CHECKING else _coconut.operator.attrgetter("bsIntersectL")),  #182 (line in Coconut source)
    (True, True, True, False): ((lambda _coconut_obj: _coconut_obj.bsIntersectR) if TYPE_CHECKING else _coconut.operator.attrgetter("bsIntersectR")),  #183 (line in Coconut source)
    (True, True, True, True): ((lambda _coconut_obj: _coconut_obj.bsIntersectFull) if TYPE_CHECKING else _coconut.operator.attrgetter("bsIntersectFull"))}  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def renderDynBorder(border: DynBorder) -> Image:  #188 (line in Coconut source)
    """renderDynBorder :: DynBorder -> Image"""  #189 (line in Coconut source)
    sides = tuple((segment.bsDraw for segment in border.dbSegments))  #190 (line in Coconut source)
    default: _coconut.typing.Callable[[BorderStyle], str] = ((lambda _coconut_obj: _coconut_obj.bsVertical) if TYPE_CHECKING else _coconut.operator.attrgetter("bsVertical")) if sides[0] or sides[1] else ((lambda _coconut_obj: _coconut_obj.bsHorizontal) if TYPE_CHECKING else _coconut.operator.attrgetter("bsHorizontal"))  #191 (line in Coconut source)
    return _coconut_tail_call_of(char)(border.dbAttr, _border_chars.get(sides, default)(border.dbStyle))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDynBorder)  #188 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #195 (line in Coconut source)

def renderWidget(  #195 (line in Coconut source)
    attrs: Maybe[AttrMap],  #196 (line in Coconut source)
    layers: _coconut.typing.Iterable[Widget[_coconut_typevar_N_3]],  #197 (line in Coconut source)
    region: DisplayRegion  #198 (line in Coconut source)
    ) -> Picture:  #199 (line in Coconut source)
    """
    renderWidget :: Ord n => Maybe AttrMap -> [Widget n] -> DisplayRegion -> Picture
    -- without a terminal, for tests
    """  #203 (line in Coconut source)
    return renderFinal(  #204 (line in Coconut source)
        fromMaybe(attrMap(defAttr, []), attrs),  #205 (line in Coconut source)
        layers,  #206 (line in Coconut source)
        region,  #207 (line in Coconut source)
        const(nothing),  #208 (line in Coconut source)
        RenderState()  #209 (line in Coconut source)
        )[1]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderWidget)  #195 (line in Coconut source)


__all__ = [  #213 (line in Coconut source)
    "resultSize",  #214 (line in Coconut source)
    "renderFinal",  #215 (line in Coconut source)
    "cropToContext",  #216 (line in Coconut source)
    "cropResultToContext",  #217 (line in Coconut source)
    "renderDynBorder",  #218 (line in Coconut source)
    "renderWidget"]  #219 (line in Coconut source)
