#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e03595

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Brick/Widgets/Border/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Border: borders, which joinBorders makes into one where they
touch.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Brick.AttrMap import attrName  #8 (line in Coconut source)
from prelude.Brick.BorderMap import BorderMap  #9 (line in Coconut source)
from prelude.Brick.BorderMap import emptyCoordinates  #9 (line in Coconut source)
from prelude.Brick.BorderMap import insertH  #9 (line in Coconut source)
from prelude.Brick.BorderMap import insertV  #9 (line in Coconut source)
from prelude.Brick.BorderMap import singleton  #9 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  #16 (line in Coconut source)
from prelude.Brick.Types.Common import origin  #16 (line in Coconut source)
from prelude.Brick.Types.Internal import BorderSegment  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import DynBorder  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #17 (line in Coconut source)
from prelude.Brick.Widgets.Border.Style import BorderStyle  #28 (line in Coconut source)
from prelude.Brick.Widgets.Core import char  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import drawnAs  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import fill  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import hLimit  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import raw  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import vLimit  #29 (line in Coconut source)
from prelude.Brick.Widgets.Core import withAttr  #29 (line in Coconut source)
from prelude.Brick.Widgets.Internal import renderDynBorder  #40 (line in Coconut source)
from prelude.Data.IMap import Run  #41 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #42 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #42 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    _Drawn = _coconut.TypeAliasType("_Drawn", '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Drawn = _coconut_type_alias('_Drawn', '(_coconut.typing.Tuple[Result[T.Any], RenderState[T.Any]])', _coconut.globals())  #44 (line in Coconut source)


#: borderAttr, hBorderAttr, vBorderAttr :: AttrName
borderAttr = attrName("border")  #47 (line in Coconut source)
hBorderAttr = borderAttr + attrName("horizontal")  #48 (line in Coconut source)
vBorderAttr = borderAttr + attrName("vertical")  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def borderElem(choose: _coconut.typing.Callable[[BorderStyle], str]) -> Widget[T.Any]:  #52 (line in Coconut source)
    """borderElem :: (BorderStyle -> Char) -> Widget n -- borderElem(.bsCornerTL)"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Fixed(), Fixed(), RenderM(lambda context, state: withAttr(  #54 (line in Coconut source)
        borderAttr, char(choose(context.ctxBorderStyle))  #55 (line in Coconut source)
        ).render.run(context, state)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderElem)  #52 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def border(p: Widget[_coconut_typevar_N_0]) -> Widget[_coconut_typevar_N_0]:  #59 (line in Coconut source)
    """border :: Widget n -> Widget n -- a border around it"""  #60 (line in Coconut source)
    return _coconut_tail_call_of(_bordered)(hBorder, p)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(border)  #59 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def borderWithLabel(label: Widget[_coconut_typevar_N_1], p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #64 (line in Coconut source)
    """borderWithLabel :: Widget n -> Widget n -> Widget n -- with a title at the top"""  #65 (line in Coconut source)
    return _coconut_tail_call_of(_bordered)(hBorderWithLabel(label), p)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderWithLabel)  #64 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _bordered(top: Widget[T.Any], p: Widget[T.Any]) -> Widget[T.Any]:  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #70 (line in Coconut source)
        result, after = hLimit(  #71 (line in Coconut source)
            context.availWidth - 2, vLimit(context.availHeight - 2, p)  #72 (line in Coconut source)
            ).render.run(context, state)  #73 (line in Coconut source)
        whole = vBox([  #74 (line in Coconut source)
            hBox([  #75 (line in Coconut source)
                    _corner(False, True, False, True),  #77 (line in Coconut source)
                    top,  #78 (line in Coconut source)
                    _corner(False, True, True, False)]),  #79 (line in Coconut source)
            hBox([vBorder, drawnAs(result), vBorder]),  #82 (line in Coconut source)
            hBox([  #83 (line in Coconut source)
                    _corner(True, False, False, True),  #85 (line in Coconut source)
                    hBorder,  #86 (line in Coconut source)
                    _corner(True, False, True, False)])])  #87 (line in Coconut source)
        return _coconut_tail_call_of(hLimit(imageWidth(result.image) + 2, vLimit(imageHeight(result.image) + 2, whole)).render.run)(  #91 (line in Coconut source)
            context, after)  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #70 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(p.hSize, p.vSize, RenderM(draw))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bordered)  #69 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _corner(top: bool, bottom: bool, left: bool, right: bool) -> Widget[T.Any]:  #98 (line in Coconut source)
    return _coconut_tail_call_of(joinableBorder)(Edges(top, bottom, left, right))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _dynamic(context: Context[T.Any], sides: Edges[bool]) -> DynBorder:  #102 (line in Coconut source)
    return _coconut_tail_call_of(DynBorder)(  #103 (line in Coconut source)
        context.ctxBorderStyle,  #104 (line in Coconut source)
        context.attr,  #105 (line in Coconut source)
        sides.__fmap__(lambda drawn: BorderSegment(True, drawn, drawn)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dynamic)  #102 (line in Coconut source)


def _with_borders(  #110 (line in Coconut source)
    context: Context[T.Any],  #111 (line in Coconut source)
    borders: BorderMap[DynBorder],  #112 (line in Coconut source)
    drawn: _Drawn  #113 (line in Coconut source)
    ) -> _Drawn:  #114 (line in Coconut source)
    return (drawn[0]._replace(borders=borders), drawn[1]) if context.ctxDynBorders else drawn  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_borders)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def joinableBorder(sides: Edges[bool]) -> Widget[T.Any]:  #118 (line in Coconut source)
    """joinableBorder :: Edges Bool -> Widget n -- one character, drawn from those sides to the middle"""  #119 (line in Coconut source)

    @_coconut_tco  #121 (line in Coconut source)
    def draw(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #121 (line in Coconut source)
        dynamic = _dynamic(context, sides)  #122 (line in Coconut source)
        return _coconut_tail_call_of(_with_borders)(  #123 (line in Coconut source)
            context,  #124 (line in Coconut source)
            singleton(origin, dynamic),  #125 (line in Coconut source)
            raw(renderDynBorder(dynamic)).render.run(context, state))  #126 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "T": lambda: T, "RenderState": lambda: RenderState, "_Drawn": lambda: _Drawn})  #121 (line in Coconut source)


    return _coconut_tail_call_of(withAttr)(borderAttr, Widget(Fixed(), Fixed(), RenderM(draw)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinableBorder)  #118 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _draw_h_border(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #132 (line in Coconut source)
    width = context.availWidth  #133 (line in Coconut source)
    borders = (insertH)(  #134 (line in Coconut source)
        origin, Run(width, _dynamic(context, Edges(False, False, True, True))),  #135 (line in Coconut source)
        emptyCoordinates(Edges(0, 0, 0, width - 1)))  #134 (line in Coconut source)
    line = withAttr(hBorderAttr, vLimit(1, fill(context.ctxBorderStyle.bsHorizontal)))  #137 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(context, borders, line.render.run(context, state))  #138 (line in Coconut source)


#: hBorder :: Widget n -- all the way across
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_h_border)  #132 (line in Coconut source)


hBorder: Widget[T.Any] = withAttr(  #142 (line in Coconut source)
    borderAttr, Widget(Greedy(), Fixed(), RenderM(_draw_h_border)))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def hBorderWithLabel(label: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #147 (line in Coconut source)
    """hBorderWithLabel :: Widget n -> Widget n"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(Widget)(Greedy(), Fixed(), hBox([hBorder, vLimit(1, label), hBorder]).render)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hBorderWithLabel)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _draw_v_border(context: Context[T.Any], state: RenderState[T.Any]) -> _Drawn:  #152 (line in Coconut source)
    height = context.availHeight  #153 (line in Coconut source)
    borders = (insertV)(  #154 (line in Coconut source)
        origin, Run(height, _dynamic(context, Edges(True, True, False, False))),  #155 (line in Coconut source)
        emptyCoordinates(Edges(0, height - 1, 0, 0)))  #154 (line in Coconut source)
    line = withAttr(vBorderAttr, hLimit(1, fill(context.ctxBorderStyle.bsVertical)))  #157 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(context, borders, line.render.run(context, state))  #158 (line in Coconut source)


#: vBorder :: Widget n -- all the way down
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_v_border)  #152 (line in Coconut source)


vBorder: Widget[T.Any] = withAttr(  #162 (line in Coconut source)
    borderAttr, Widget(Fixed(), Greedy(), RenderM(_draw_v_border)))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "borderAttr",  #168 (line in Coconut source)
    "hBorderAttr",  #169 (line in Coconut source)
    "vBorderAttr",  #170 (line in Coconut source)
    "borderElem",  #171 (line in Coconut source)
    "border",  #172 (line in Coconut source)
    "borderWithLabel",  #173 (line in Coconut source)
    "joinableBorder",  #174 (line in Coconut source)
    "hBorder",  #175 (line in Coconut source)
    "hBorderWithLabel",  #176 (line in Coconut source)
    "vBorder"]  #177 (line in Coconut source)
