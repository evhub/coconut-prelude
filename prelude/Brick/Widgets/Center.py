#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98f43604

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Brick/Widgets/Center.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Center: widgets in the middle of all the room there is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.Brick.Types.Common import Location  #5 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #6 (line in Coconut source)
from prelude.Brick.Types.Internal import addResultOffset  #6 (line in Coconut source)
from prelude.Brick.Widgets.Core import Pad  #15 (line in Coconut source)
from prelude.Brick.Widgets.Core import drawnAs  #15 (line in Coconut source)
from prelude.Brick.Widgets.Core import padLeft  #15 (line in Coconut source)
from prelude.Brick.Widgets.Core import padTop  #15 (line in Coconut source)
from prelude.Brick.Widgets.Core import translateLayer  #15 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #16 (line in Coconut source)
from prelude.Graphics.Vty.Image import horizCat  #16 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #16 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #16 (line in Coconut source)
from prelude.Graphics.Vty.Image import vertCat  #16 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def hCenter(p: Widget[_coconut_typevar_N_0]) -> Widget[_coconut_typevar_N_0]:  #25 (line in Coconut source)
    """hCenter :: Widget n -> Widget n"""  #26 (line in Coconut source)
    return _coconut_tail_call_of(hCenterWith)(" ", p)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCenter)  #25 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #30 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def hCenterWith(c: str, p: Widget[_coconut_typevar_N_1]) -> Widget[_coconut_typevar_N_1]:  #30 (line in Coconut source)
    """hCenterWith :: Maybe Char -> Widget n -> Widget n -- with this on both sides"""  #31 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_1], state: RenderState[_coconut_typevar_N_1]) -> (_coconut.typing.Tuple[Result[_coconut_typevar_N_1], RenderState[_coconut_typevar_N_1]]):  #33 (line in Coconut source)
        result, after = p.render.run(context, state)  #34 (line in Coconut source)
        width, height = imageWidth(result.image), imageHeight(result.image)  #35 (line in Coconut source)
        left = max(0, (context.availWidth - width) // 2)  #36 (line in Coconut source)
        right = max(0, context.availWidth - width - left)  #37 (line in Coconut source)
        return addResultOffset(Location(left, 0), result._replace(image=horizCat([  #38 (line in Coconut source)
            charFill(context.attr, c, left, height),  #39 (line in Coconut source)
            result.image,  #40 (line in Coconut source)
            charFill(context.attr, c, right, height)]))), after  #41 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_1": lambda: _coconut_typevar_N_1, "RenderState": lambda: RenderState, "_coconut": lambda: _coconut, "Result": lambda: Result})  #33 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(Greedy(), p.vSize, RenderM(draw))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCenterWith)  #30 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def vCenter(p: Widget[_coconut_typevar_N_2]) -> Widget[_coconut_typevar_N_2]:  #47 (line in Coconut source)
    """vCenter :: Widget n -> Widget n"""  #48 (line in Coconut source)
    return _coconut_tail_call_of(vCenterWith)(" ", p)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCenter)  #47 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def vCenterWith(c: str, p: Widget[_coconut_typevar_N_3]) -> Widget[_coconut_typevar_N_3]:  #52 (line in Coconut source)
    """vCenterWith :: Maybe Char -> Widget n -> Widget n"""  #53 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_3], state: RenderState[_coconut_typevar_N_3]) -> (_coconut.typing.Tuple[Result[_coconut_typevar_N_3], RenderState[_coconut_typevar_N_3]]):  #55 (line in Coconut source)
        result, after = p.render.run(context, state)  #56 (line in Coconut source)
        width, height = imageWidth(result.image), imageHeight(result.image)  #57 (line in Coconut source)
        top = max(0, (context.availHeight - height) // 2)  #58 (line in Coconut source)
        bottom = max(0, context.availHeight - height - top)  #59 (line in Coconut source)
        return addResultOffset(Location(0, top), result._replace(image=vertCat([  #60 (line in Coconut source)
            charFill(context.attr, c, width, top),  #61 (line in Coconut source)
            result.image,  #62 (line in Coconut source)
            charFill(context.attr, c, width, bottom)]))), after  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_3": lambda: _coconut_typevar_N_3, "RenderState": lambda: RenderState, "_coconut": lambda: _coconut, "Result": lambda: Result})  #55 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(p.hSize, Greedy(), RenderM(draw))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCenterWith)  #52 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def center(p: Widget[_coconut_typevar_N_4]) -> Widget[_coconut_typevar_N_4]:  #69 (line in Coconut source)
    """center :: Widget n -> Widget n"""  #70 (line in Coconut source)
    return _coconut_tail_call_of(centerWith)(" ", p)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #69 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def centerWith(c: str, p: Widget[_coconut_typevar_N_5]) -> Widget[_coconut_typevar_N_5]:  #74 (line in Coconut source)
    """centerWith :: Maybe Char -> Widget n -> Widget n"""  #75 (line in Coconut source)
    return _coconut_tail_call_of(vCenterWith)(c, hCenterWith(c, p))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerWith)  #74 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def hCenterLayer(p: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #79 (line in Coconut source)
    """hCenterLayer :: Widget n -> Widget n -- what's in the layers below can be seen on both sides"""  #80 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_6], state: RenderState[_coconut_typevar_N_6]) -> (_coconut.typing.Tuple[Result[_coconut_typevar_N_6], RenderState[_coconut_typevar_N_6]]):  #82 (line in Coconut source)
        result, after = p.render.run(context, state)  #83 (line in Coconut source)
        left = max(0, (context.availWidth - imageWidth(result.image)) // 2)  #84 (line in Coconut source)
        return _coconut_tail_call_of(translateLayer(Location(left, 0), drawnAs(result)).render.run)(  #85 (line in Coconut source)
            context, after)  #86 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_6": lambda: _coconut_typevar_N_6, "RenderState": lambda: RenderState, "_coconut": lambda: _coconut, "Result": lambda: Result})  #82 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(Greedy(), p.vSize, RenderM(draw))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCenterLayer)  #79 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def vCenterLayer(p: Widget[_coconut_typevar_N_7]) -> Widget[_coconut_typevar_N_7]:  #92 (line in Coconut source)
    """vCenterLayer :: Widget n -> Widget n"""  #93 (line in Coconut source)

    @_coconut_tco  #95 (line in Coconut source)
    def draw(context: Context[_coconut_typevar_N_7], state: RenderState[_coconut_typevar_N_7]) -> (_coconut.typing.Tuple[Result[_coconut_typevar_N_7], RenderState[_coconut_typevar_N_7]]):  #95 (line in Coconut source)
        result, after = p.render.run(context, state)  #96 (line in Coconut source)
        top = max(0, (context.availHeight - imageHeight(result.image)) // 2)  #97 (line in Coconut source)
        return _coconut_tail_call_of(translateLayer(Location(0, top), drawnAs(result)).render.run)(  #98 (line in Coconut source)
            context, after)  #99 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_7": lambda: _coconut_typevar_N_7, "RenderState": lambda: RenderState, "_coconut": lambda: _coconut, "Result": lambda: Result})  #95 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(p.hSize, Greedy(), RenderM(draw))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCenterLayer)  #92 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def centerLayer(p: Widget[_coconut_typevar_N_8]) -> Widget[_coconut_typevar_N_8]:  #105 (line in Coconut source)
    """centerLayer :: Widget n -> Widget n"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(vCenterLayer)(hCenterLayer(p))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerLayer)  #105 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def centerAbout(at: Location, p: Widget[_coconut_typevar_N_9]) -> Widget[_coconut_typevar_N_9]:  #110 (line in Coconut source)
    """centerAbout :: Location -> Widget n -> Widget n -- so that this place in it is in the middle"""  #111 (line in Coconut source)

    def draw(context: Context[_coconut_typevar_N_9], state: RenderState[_coconut_typevar_N_9]) -> (_coconut.typing.Tuple[Result[_coconut_typevar_N_9], RenderState[_coconut_typevar_N_9]]):  #113 (line in Coconut source)
        left, top = (  #114 (line in Coconut source)
            context.availWidth // 2 - at.column, context.availHeight // 2 - at.row)  #115 (line in Coconut source)
        result, after = padLeft(Pad(left), padTop(Pad(top), p)).render.run(  #117 (line in Coconut source)
            context, state)  #118 (line in Coconut source)
        width, height = imageWidth(result.image), imageHeight(result.image)  #120 (line in Coconut source)
        below = charFill(context.attr, " ", width, max(0, context.availHeight - height))  #121 (line in Coconut source)
        beside = charFill(  #122 (line in Coconut source)
            context.attr, " ", max(0, context.availWidth - width), context.availHeight)  #123 (line in Coconut source)
        return (  #125 (line in Coconut source)
            result._replace(image=horizCat([vertCat([result.image, below]), beside])),  #126 (line in Coconut source)
            after)  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"Context": lambda: Context, "_coconut_typevar_N_9": lambda: _coconut_typevar_N_9, "RenderState": lambda: RenderState, "_coconut": lambda: _coconut, "Result": lambda: Result})  #113 (line in Coconut source)


    return _coconut_tail_call_of(Widget)(Greedy(), Greedy(), RenderM(draw))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerAbout)  #110 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "hCenter",  #134 (line in Coconut source)
    "hCenterWith",  #135 (line in Coconut source)
    "vCenter",  #136 (line in Coconut source)
    "vCenterWith",  #137 (line in Coconut source)
    "center",  #138 (line in Coconut source)
    "centerWith",  #139 (line in Coconut source)
    "hCenterLayer",  #140 (line in Coconut source)
    "vCenterLayer",  #141 (line in Coconut source)
    "centerLayer",  #142 (line in Coconut source)
    "centerAbout"]  #143 (line in Coconut source)
