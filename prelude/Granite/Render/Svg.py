#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb1f47c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Render/Svg.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Render.Svg: scenes as SVG, and the elements that they're made of.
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



import math  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Granite.Color import colorHex  #8 (line in Coconut source)
from prelude.Granite.Internal.Util import escXml  #9 (line in Coconut source)
from prelude.Granite.Internal.Util import showD  #9 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorEnd  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorMiddle  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorStart  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Mark  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MArc  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MAxisLine  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MCircle  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MGroup  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MPath  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolygon  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolyline  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MText  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import MTranslate  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Point  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #10 (line in Coconut source)
from prelude.Granite.Render.Scene import TextAnchor  #10 (line in Coconut source)


def attr(name: str, value: _coconut.typing.Union[str, float]) -> str:  #33 (line in Coconut source)
    """
    attr :: Text -> Text -> Text
    -- with a space before it (and numbers as SVG has them)
    """  #37 (line in Coconut source)
    return f' {name}="{value if (_coconut.isinstance)(value, str) else showD(value)}"'  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #33 (line in Coconut source)


def _tag(name: str, *attributes: (_coconut.typing.Tuple[str, _coconut.typing.Union[str, float]]), extra: str="") -> str:  #41 (line in Coconut source)
    return f"<{name}{''.join([attr(k, v) for k, v in attributes])}{extra}/>\n"  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def svgDoc(w: float, h: float, content: str) -> str:  #45 (line in Coconut source)
    """
    svgDoc :: Double -> Double -> Text -> Text
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(svgDocWith)(False, w, h, content)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgDoc)  #45 (line in Coconut source)


def svgDocWith(responsive: bool, w: float, h: float, content: str) -> str:  #52 (line in Coconut source)
    """
    svgDocWith :: Bool -> Double -> Double -> Text -> Text
    -- as wide as there's room for, if it's responsive
    """  #56 (line in Coconut source)
    return (  #57 (line in Coconut source)
        '<svg xmlns="http://www.w3.org/2000/svg"'  #58 (line in Coconut source)
        + attr("viewBox", f"0 0 {showD(w)} {showD(h)}")  #59 (line in Coconut source)
        + (  #60 (line in Coconut source)
            attr("preserveAspectRatio", "xMidYMid meet")  #61 (line in Coconut source)
            + attr("width", "100%")  #62 (line in Coconut source)
            + attr("style", "height:auto")  #63 (line in Coconut source)
            if responsive  #64 (line in Coconut source)
            else attr("width", w) + attr("height", h))  #65 (line in Coconut source)
        + attr("font-family", "system-ui, -apple-system, sans-serif")  #67 (line in Coconut source)
        + '>\n<rect width="100%" height="100%" fill="white"/>\n'  #68 (line in Coconut source)
        + content  #69 (line in Coconut source)
        + "</svg>\n")  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgDocWith)  #52 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def svgRect(  #74 (line in Coconut source)
    x: float,  #75 (line in Coconut source)
    y: float,  #76 (line in Coconut source)
    w: float,  #77 (line in Coconut source)
    h: float,  #78 (line in Coconut source)
    fill: str,  #79 (line in Coconut source)
    extra: str=""  #80 (line in Coconut source)
    ) -> str:  #81 (line in Coconut source)
    """
    svgRect :: Double -> Double -> Double -> Double -> Text -> Text -> Text
    -- with more attributes at the end
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_tag)(  #86 (line in Coconut source)
        "rect",  #87 (line in Coconut source)
        ("x", x),  #88 (line in Coconut source)
        ("y", y),  #89 (line in Coconut source)
        ("width", w),  #90 (line in Coconut source)
        ("height", h),  #91 (line in Coconut source)
        ("fill", fill),  #92 (line in Coconut source)
        extra=extra)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgRect)  #74 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def svgCircle(cx: float, cy: float, r: float, fill: str, extra: str="") -> str:  #97 (line in Coconut source)
    """
    svgCircle :: Double -> Double -> Double -> Text -> Text
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_tag)("circle", ("cx", cx), ("cy", cy), ("r", r), ("fill", fill), extra=extra)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgCircle)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def svgLine(  #104 (line in Coconut source)
    x1: float,  #105 (line in Coconut source)
    y1: float,  #106 (line in Coconut source)
    x2: float,  #107 (line in Coconut source)
    y2: float,  #108 (line in Coconut source)
    stroke: str,  #109 (line in Coconut source)
    width: float,  #110 (line in Coconut source)
    extra: str=""  #111 (line in Coconut source)
    ) -> str:  #112 (line in Coconut source)
    """
    svgLine :: Double -> Double -> Double -> Double -> Text -> Double -> Text
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_tag)(  #116 (line in Coconut source)
        "line",  #117 (line in Coconut source)
        ("x1", x1),  #118 (line in Coconut source)
        ("y1", y1),  #119 (line in Coconut source)
        ("x2", x2),  #120 (line in Coconut source)
        ("y2", y2),  #121 (line in Coconut source)
        ("stroke", stroke),  #122 (line in Coconut source)
        ("stroke-width", width),  #123 (line in Coconut source)
        extra=extra)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgLine)  #104 (line in Coconut source)


def _points(points: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> str:  #128 (line in Coconut source)
    return " ".join([f"{showD(x)},{showD(y)}" for x, y in points])  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_points)  #128 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def svgPolyline(points: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])], stroke: str, width: float) -> str:  #132 (line in Coconut source)
    """
    svgPolyline :: [(Double, Double)] -> Text -> Double -> Text
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_tag)(  #136 (line in Coconut source)
        "polyline",  #137 (line in Coconut source)
        ("points", _points(points)),  #138 (line in Coconut source)
        ("fill", "none"),  #139 (line in Coconut source)
        ("stroke", stroke),  #140 (line in Coconut source)
        ("stroke-width", width),  #141 (line in Coconut source)
        ("stroke-linejoin", "round"),  #142 (line in Coconut source)
        ("stroke-linecap", "round"))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgPolyline)  #132 (line in Coconut source)


def svgText(  #147 (line in Coconut source)
    x: float,  #148 (line in Coconut source)
    y: float,  #149 (line in Coconut source)
    anchor: str,  #150 (line in Coconut source)
    fill: str,  #151 (line in Coconut source)
    size: float,  #152 (line in Coconut source)
    content: str,  #153 (line in Coconut source)
    rotate: float=0,  #154 (line in Coconut source)
    title: Maybe[str]=nothing  #155 (line in Coconut source)
    ) -> str:  #156 (line in Coconut source)
    """
    svgText :: Double -> Double -> Text -> Text -> Double -> Text -> Text
    """  #159 (line in Coconut source)
    return (  #160 (line in Coconut source)
        "<text"  #161 (line in Coconut source)
        + attr("x", x)  #162 (line in Coconut source)
        + attr("y", y)  #163 (line in Coconut source)
        + attr("text-anchor", anchor)  #164 (line in Coconut source)
        + attr("fill", fill)  #165 (line in Coconut source)
        + attr("font-size", size)  #166 (line in Coconut source)
        + (  #167 (line in Coconut source)
            attr("transform", f"rotate({showD(rotate)} {showD(x)} {showD(y)})")  #168 (line in Coconut source)
            if rotate  #169 (line in Coconut source)
            else "")  #170 (line in Coconut source)
        + ">"  #172 (line in Coconut source)
        + maybe("", lambda t: f"<title>{escXml(t)}</title>", title)  #173 (line in Coconut source)
        + escXml(content)  #174 (line in Coconut source)
        + "</text>\n")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgText)  #147 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def svgPath(d: str, fill: str, extra: str="") -> str:  #179 (line in Coconut source)
    """
    svgPath :: Text -> Text -> Text -> Text
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_tag)("path", ("d", d), ("fill", fill), extra=extra)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgPath)  #179 (line in Coconut source)


def slicePath(  #186 (line in Coconut source)
    center: (_coconut.typing.Tuple[float, float]),  #187 (line in Coconut source)
    r: float,  #188 (line in Coconut source)
    start: (_coconut.typing.Tuple[float, float]),  #189 (line in Coconut source)
    end: (_coconut.typing.Tuple[float, float]),  #190 (line in Coconut source)
    large: bool  #191 (line in Coconut source)
    ) -> str:  #192 (line in Coconut source)
    """The path of a slice of a pie."""  #193 (line in Coconut source)
    return " ".join([  #194 (line in Coconut source)
            *("M", *map(showD, center)),  #196 (line in Coconut source)
            *("L", *map(showD, start)), *(  #197 (line in Coconut source)
                "A",  #199 (line in Coconut source)
                showD(r),  #200 (line in Coconut source)
                showD(r),  #201 (line in Coconut source)
                "0",  #202 (line in Coconut source)
                "1" if large else "0",  #203 (line in Coconut source)
                "0",  #204 (line in Coconut source)
                *map(showD, end)),  #205 (line in Coconut source)
            "Z"])  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slicePath)  #186 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def renderScene(scene: Scene) -> str:  #212 (line in Coconut source)
    """
    renderScene :: Scene -> Text
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(svgDoc)(scene.sceneWidth, scene.sceneHeight, _marks(scene.sceneMarks))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderScene)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def renderSceneResponsive(scene: Scene) -> str:  #219 (line in Coconut source)
    """
    renderSceneResponsive :: Scene -> Text
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(svgDocWith)(True, scene.sceneWidth, scene.sceneHeight, _marks(scene.sceneMarks))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSceneResponsive)  #219 (line in Coconut source)


def _marks(marks: _coconut.typing.Sequence[Mark]) -> str:  #226 (line in Coconut source)
    return "".join(map(_mark, marks))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #226 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def _mark(mark: Mark) -> str:  #229 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #229 (line in Coconut source)
            if _coconut.isinstance(mark, _coconut.unhandled_data_type(MPolyline, 2)[0] or MPolyline) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MPolygon, 2)[0] or MPolygon) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MPath, 2)[0] or MPath) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MGroup, 1)[0] or MGroup) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MTranslate, 3)[0] or MTranslate) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MRect, 2)[0] or MRect) and (_coconut.isinstance(mark, _coconut.unhandled_data_type(MCircle, 3)[0] or MCircle) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc)) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MCircle, 3)[0] or MCircle) and (_coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc)) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText) and (_coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc)) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) and _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc):  #229 (line in Coconut source)
                pass  #229 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MRect, 2)[0] or MRect):  #229 (line in Coconut source)
                _coconut.match_unhandled(mark)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Rect, 4)[0] or Rect):  #229 (line in Coconut source)
                    pass  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #229 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MCircle, 3)[0] or MCircle):  #229 (line in Coconut source)
                _coconut.match_unhandled(mark)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #229 (line in Coconut source)
                    pass  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #229 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText):  #229 (line in Coconut source)
                _coconut.match_unhandled(mark)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #229 (line in Coconut source)
                    pass  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #229 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine):  #229 (line in Coconut source)
                _coconut.match_unhandled(mark)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[0]  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[1]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #229 (line in Coconut source)
                        pass  #229 (line in Coconut source)
                    else:  #229 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #229 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc):  #229 (line in Coconut source)
                _coconut.match_unhandled(mark)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #229 (line in Coconut source)
                    pass  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #229 (line in Coconut source)
            else:  #229 (line in Coconut source)
                _coconut.match_must_be_total(mark)  #229 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, MRect, 'MRect', 2)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Rect, 'Rect', 4)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MCircle, 'MCircle', 3)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, MText, 'MText', 3)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MPolyline, 'MPolyline', 2)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MPolygon, 'MPolygon', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, MAxisLine, 'MAxisLine', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MPath, 'MPath', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, MArc, 'MArc', 5)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, MGroup, 'MGroup', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, MTranslate, 'MTranslate', 3)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        if _coconut.isinstance(mark, MRect) and _coconut.bool():  #231 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[0]  #231 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Rect)  #231 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_0))[0]  #231 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_0))[1]  #231 (line in Coconut source)
            w = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_0))[2]  #231 (line in Coconut source)
            h = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_0))[3]  #231 (line in Coconut source)
            _coconut_case_sty_0 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[1]  #231 (line in Coconut source)
            return svgRect(_coconut_case_x_0, _coconut_case_y_0, w, h, _fill(_coconut_case_sty_0), _stroke(_coconut_case_sty_0) + _opacity(_coconut_case_sty_0))  #232 (line in Coconut source)
        if _coconut.isinstance(mark, MCircle) and _coconut.bool():  #233 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[0]  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Point)  #233 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_1))[0]  #233 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_1))[1]  #233 (line in Coconut source)
            _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[1]  #233 (line in Coconut source)
            _coconut_case_sty_1 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[2]  #233 (line in Coconut source)
            return svgCircle(_coconut_case_x_1, _coconut_case_y_1, _coconut_case_r_0, _fill(_coconut_case_sty_1), _stroke(_coconut_case_sty_1) + _opacity(_coconut_case_sty_1))  #234 (line in Coconut source)
        if _coconut.isinstance(mark, MText) and _coconut.bool():  #235 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[0]  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Point)  #235 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_2))[0]  #235 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_2))[1]  #235 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[1]  #235 (line in Coconut source)
            _coconut_case_sty_2 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[2]  #235 (line in Coconut source)
            return svgText(  #236 (line in Coconut source)
                _coconut_case_x_2, _coconut_case_y_2,  #238 (line in Coconut source)
                _anchor(_coconut_case_sty_2.textAnchor),  #239 (line in Coconut source)
                colorHex(_coconut_case_sty_2.textFill),  #240 (line in Coconut source)
                _coconut_case_sty_2.textSize,  #241 (line in Coconut source)
                text,  #242 (line in Coconut source)
                _coconut_case_sty_2.textRotate,  #243 (line in Coconut source)
                _coconut_case_sty_2.textTitle)  #244 (line in Coconut source)
        if _coconut.isinstance(mark, MPolyline):  #246 (line in Coconut source)
            _coconut_case_points_0 = _coconut_sentinel  #246 (line in Coconut source)
            _coconut_case_sty_3 = _coconut.data_fields_tuple(_coconut.fields_of(MPolyline)(mark))[1]  #246 (line in Coconut source)
            return svgPolyline([(p.x, p.y) for p in _coconut_case_points_0], _line(_coconut_case_sty_3), _coconut_case_sty_3.styleStrokeWidth)  #247 (line in Coconut source)
        if _coconut.isinstance(mark, MPolygon):  #248 (line in Coconut source)
            _coconut_case_points_1 = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_case_sty_4 = _coconut.data_fields_tuple(_coconut.fields_of(MPolygon)(mark))[1]  #248 (line in Coconut source)
            return _tag(  #249 (line in Coconut source)
                "polygon",  #250 (line in Coconut source)
                ("points", _points([(p.x, p.y) for p in _coconut_case_points_1])),  #251 (line in Coconut source)
                ("fill", _fill(_coconut_case_sty_4)),  #252 (line in Coconut source)
                extra=_stroke(_coconut_case_sty_4) + _opacity(_coconut_case_sty_4))  #253 (line in Coconut source)
        if _coconut.isinstance(mark, MAxisLine) and _coconut.bool():  #255 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[0]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Point)  #255 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[1]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Point)  #255 (line in Coconut source)
            x1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_3))[0]  #255 (line in Coconut source)
            y1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_3))[1]  #255 (line in Coconut source)
            x2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_4))[0]  #255 (line in Coconut source)
            y2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_4))[1]  #255 (line in Coconut source)
            _coconut_case_sty_5 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[2]  #255 (line in Coconut source)
            return svgLine(x1, y1, x2, y2, _line(_coconut_case_sty_5), _coconut_case_sty_5.styleStrokeWidth)  #256 (line in Coconut source)
        if _coconut.isinstance(mark, MPath):  #257 (line in Coconut source)
            d = _coconut_case_sty_6 = _coconut_sentinel  #257 (line in Coconut source)
            return svgPath(d, _fill(_coconut_case_sty_6), _stroke(_coconut_case_sty_6))  #257 (line in Coconut source)
        if _coconut.isinstance(mark, MArc) and _coconut.bool():  #258 (line in Coconut source)
            _coconut_case_r_1 = _coconut_sentinel  #258 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[0]  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Point)  #258 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_5))[0]  #258 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_5))[1]  #258 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[2]  #258 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[3]  #258 (line in Coconut source)
            _coconut_case_sty_7 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[4]  #258 (line in Coconut source)
            return svgPath(  #259 (line in Coconut source)
                slicePath(  #260 (line in Coconut source)
                    (_coconut_case_x_3, _coconut_case_y_3),  #261 (line in Coconut source)
                    _coconut_case_r_1, (_coconut_case_x_3 + _coconut_case_r_1 * math.cos(start), _coconut_case_y_3 + _coconut_case_r_1 * math.sin(start)),  #263 (line in Coconut source)
                    (_coconut_case_x_3 + _coconut_case_r_1 * math.cos(end), _coconut_case_y_3 + _coconut_case_r_1 * math.sin(end)),  #264 (line in Coconut source)
                    end - start > math.pi),  #265 (line in Coconut source)
                _fill(_coconut_case_sty_7),  #267 (line in Coconut source)
                _stroke(_coconut_case_sty_7))  #268 (line in Coconut source)
        if _coconut.isinstance(mark, MGroup):  #270 (line in Coconut source)
            _coconut_case_marks_0 = _coconut_sentinel  #270 (line in Coconut source)
            return f"<g>{_marks(_coconut_case_marks_0)}</g>\n"  #270 (line in Coconut source)
        if _coconut.isinstance(mark, MTranslate):  #271 (line in Coconut source)
            dx = dy = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_case_marks_1 = _coconut.data_fields_tuple(_coconut.fields_of(MTranslate)(mark))[2]  #271 (line in Coconut source)
            return f'<g transform="translate({showD(dx)},{showD(dy)})">\n{_marks(_coconut_case_marks_1)}</g>\n'  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('1 mark', {"mark": 'Mark', "return": 'str'})  #229 (line in Coconut source)
    def _mark(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        if not TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #229 (line in Coconut source)
        if not _coconut_match_check_0:  #231 (line in Coconut source)
            if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, MRect if TYPE_CHECKING or _coconut_type(MRect) is _coconut_type else _coconut_checkable(MRect)):  #231 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, MRect, 'MRect', 2)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #231 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #231 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_2[1]  #231 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Rect if TYPE_CHECKING or _coconut_type(Rect) is _coconut_type else _coconut_checkable(Rect)):  #231 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Rect, 'Rect', 4)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #231 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #231 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_4[1]  #231 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_4[2]  #231 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_4[3]  #231 (line in Coconut source)
                                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                    _coconut_match_check_0 = True  #231 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #231 (line in Coconut source)
                                _coconut_match_check_0 = None  #231 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_3, Rect, 'Rect', 4, ())  #231 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #231 (line in Coconut source)
                        _coconut_match_check_0 = None  #231 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, MRect, 'MRect', 2, ())  #231 (line in Coconut source)
            if _coconut_match_check_0:  #231 (line in Coconut source)
                x = _coconut_match_set_name_x  #231 (line in Coconut source)
                y = _coconut_match_set_name_y  #231 (line in Coconut source)
                w = _coconut_match_set_name_w  #231 (line in Coconut source)
                h = _coconut_match_set_name_h  #231 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #231 (line in Coconut source)

                return _coconut_tail_call_of(svgRect)(x, y, w, h, _fill(sty), _stroke(sty) + _opacity(sty))  #232 (line in Coconut source)

        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, MCircle if TYPE_CHECKING or _coconut_type(MCircle) is _coconut_type else _coconut_checkable(MCircle)):  #233 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, MCircle, 'MCircle', 3)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #233 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #233 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_6[1]  #233 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_6[2]  #233 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #233 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_7, Point, 'Point', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #233 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #233 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_0[1]  #233 (line in Coconut source)
                                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                    _coconut_match_check_0 = True  #233 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #233 (line in Coconut source)
                                _coconut_match_check_0 = None  #233 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_7, Point, 'Point', 2, ())  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #233 (line in Coconut source)
                        _coconut_match_check_0 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, MCircle, 'MCircle', 3, ())  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
                y = _coconut_match_set_name_y  #233 (line in Coconut source)
                r = _coconut_match_set_name_r  #233 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #233 (line in Coconut source)

                return _coconut_tail_call_of(svgCircle)(x, y, r, _fill(sty), _stroke(sty) + _opacity(sty))  #234 (line in Coconut source)

        if not _coconut_match_check_0:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, MText if TYPE_CHECKING or _coconut_type(MText) is _coconut_type else _coconut_checkable(MText)):  #235 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, MText, 'MText', 3)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #235 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_9[1]  #235 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_9[2]  #235 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #235 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Point, 'Point', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #235 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #235 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #235 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_11[1]  #235 (line in Coconut source)
                                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                    _coconut_match_check_0 = True  #235 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #235 (line in Coconut source)
                                _coconut_match_check_0 = None  #235 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Point, 'Point', 2, ())  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #235 (line in Coconut source)
                        _coconut_match_check_0 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, MText, 'MText', 3, ())  #235 (line in Coconut source)
            if _coconut_match_check_0:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)
                y = _coconut_match_set_name_y  #235 (line in Coconut source)
                text = _coconut_match_set_name_text  #235 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #235 (line in Coconut source)

                return _coconut_tail_call_of(svgText)(  #236 (line in Coconut source)
                    x,  #237 (line in Coconut source)
                    y,  #238 (line in Coconut source)
                    _anchor(sty.textAnchor),  #239 (line in Coconut source)
                    colorHex(sty.textFill),  #240 (line in Coconut source)
                    sty.textSize,  #241 (line in Coconut source)
                    text,  #242 (line in Coconut source)
                    sty.textRotate,  #243 (line in Coconut source)
                    sty.textTitle)  #244 (line in Coconut source)

        if not _coconut_match_check_0:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, MPolyline if TYPE_CHECKING or _coconut_type(MPolyline) is _coconut_type else _coconut_checkable(MPolyline)):  #246 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, MPolyline, 'MPolyline', 2)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_points = _coconut_match_temp_13[0]  #246 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_13[1]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_0 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #246 (line in Coconut source)
                        _coconut_match_check_0 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, MPolyline, 'MPolyline', 2, ())  #246 (line in Coconut source)
            if _coconut_match_check_0:  #246 (line in Coconut source)
                points = _coconut_match_set_name_points  #246 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #246 (line in Coconut source)

                return _coconut_tail_call_of(svgPolyline)([(p.x, p.y) for p in points], _line(sty), sty.styleStrokeWidth)  #247 (line in Coconut source)

        if not _coconut_match_check_0:  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MPolygon if TYPE_CHECKING or _coconut_type(MPolygon) is _coconut_type else _coconut_checkable(MPolygon)):  #248 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, MPolygon, 'MPolygon', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_points = _coconut_match_temp_15[0]  #248 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_15[1]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_0 = True  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #248 (line in Coconut source)
                        _coconut_match_check_0 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, MPolygon, 'MPolygon', 2, ())  #248 (line in Coconut source)
            if _coconut_match_check_0:  #248 (line in Coconut source)
                points = _coconut_match_set_name_points  #248 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #248 (line in Coconut source)

                return _coconut_tail_call_of(_tag)(  #249 (line in Coconut source)
                    "polygon",  #250 (line in Coconut source)
                    ("points", _points([(p.x, p.y) for p in points])),  #251 (line in Coconut source)
                    ("fill", _fill(sty)),  #252 (line in Coconut source)
                    extra=_stroke(sty) + _opacity(sty))  #253 (line in Coconut source)

        if not _coconut_match_check_0:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, MAxisLine if TYPE_CHECKING or _coconut_type(MAxisLine) is _coconut_type else _coconut_checkable(MAxisLine)):  #255 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, MAxisLine, 'MAxisLine', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #255 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #255 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17[1]  #255 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_17[2]  #255 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)))) and (_coconut.isinstance(_coconut_match_temp_19, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #255 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Point, 'Point', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #255 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Point, 'Point', 2)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                            if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #255 (line in Coconut source)
                                _coconut_match_set_name_x1 = _coconut_match_temp_20[0]  #255 (line in Coconut source)
                                _coconut_match_set_name_y1 = _coconut_match_temp_20[1]  #255 (line in Coconut source)
                                _coconut_match_set_name_x2 = _coconut_match_temp_21[0]  #255 (line in Coconut source)
                                _coconut_match_set_name_y2 = _coconut_match_temp_21[1]  #255 (line in Coconut source)
                                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                    _coconut_match_check_0 = True  #255 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #255 (line in Coconut source)
                                _coconut_match_check_0 = None  #255 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, Point, 'Point', 2, ())  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #255 (line in Coconut source)
                        _coconut_match_check_0 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, MAxisLine, 'MAxisLine', 3, ())  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #255 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #255 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #255 (line in Coconut source)
                y2 = _coconut_match_set_name_y2  #255 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #255 (line in Coconut source)

                return _coconut_tail_call_of(svgLine)(x1, y1, x2, y2, _line(sty), sty.styleStrokeWidth)  #256 (line in Coconut source)

        if not _coconut_match_check_0:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MPath if TYPE_CHECKING or _coconut_type(MPath) is _coconut_type else _coconut_checkable(MPath)):  #257 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, MPath, 'MPath', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_23[0]  #257 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_23[1]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_0 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #257 (line in Coconut source)
                        _coconut_match_check_0 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, MPath, 'MPath', 2, ())  #257 (line in Coconut source)
            if _coconut_match_check_0:  #257 (line in Coconut source)
                d = _coconut_match_set_name_d  #257 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #257 (line in Coconut source)

                return _coconut_tail_call_of(svgPath)(d, _fill(sty), _stroke(sty))  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, MArc if TYPE_CHECKING or _coconut_type(MArc) is _coconut_type else _coconut_checkable(MArc)):  #258 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, MArc, 'MArc', 5)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #258 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #258 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_25[1]  #258 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_25[2]  #258 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_25[3]  #258 (line in Coconut source)
                        _coconut_match_set_name_sty = _coconut_match_temp_25[4]  #258 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_26 or _coconut.isinstance(_coconut_match_temp_26, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #258 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Point, 'Point', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #258 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #258 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_27[0]  #258 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_27[1]  #258 (line in Coconut source)
                                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                    _coconut_match_check_0 = True  #258 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #258 (line in Coconut source)
                                _coconut_match_check_0 = None  #258 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_26, Point, 'Point', 2, ())  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #258 (line in Coconut source)
                        _coconut_match_check_0 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, MArc, 'MArc', 5, ())  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                y = _coconut_match_set_name_y  #258 (line in Coconut source)
                r = _coconut_match_set_name_r  #258 (line in Coconut source)
                start = _coconut_match_set_name_start  #258 (line in Coconut source)
                end = _coconut_match_set_name_end  #258 (line in Coconut source)
                sty = _coconut_match_set_name_sty  #258 (line in Coconut source)

                return _coconut_tail_call_of(svgPath)(  #259 (line in Coconut source)
                    slicePath(  #260 (line in Coconut source)
                        (x, y),  #261 (line in Coconut source)
                        r,  #262 (line in Coconut source)
                        (x + r * math.cos(start), y + r * math.sin(start)),  #263 (line in Coconut source)
                        (x + r * math.cos(end), y + r * math.sin(end)),  #264 (line in Coconut source)
                        end - start > math.pi),  #265 (line in Coconut source)
                    _fill(sty),  #267 (line in Coconut source)
                    _stroke(sty))  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, MGroup if TYPE_CHECKING or _coconut_type(MGroup) is _coconut_type else _coconut_checkable(MGroup)):  #270 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, MGroup, 'MGroup', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_marks = _coconut_match_temp_29[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #270 (line in Coconut source)
                        _coconut_match_check_0 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, MGroup, 'MGroup', 1, ())  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                marks = _coconut_match_set_name_marks  #270 (line in Coconut source)

                return f"<g>{_marks(marks)}</g>\n"  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, MTranslate if TYPE_CHECKING or _coconut_type(MTranslate) is _coconut_type else _coconut_checkable(MTranslate)):  #271 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, MTranslate, 'MTranslate', 3)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_dx = _coconut_match_temp_31[0]  #271 (line in Coconut source)
                        _coconut_match_set_name_dy = _coconut_match_temp_31[1]  #271 (line in Coconut source)
                        _coconut_match_set_name_marks = _coconut_match_temp_31[2]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #271 (line in Coconut source)
                        _coconut_match_check_0 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, MTranslate, 'MTranslate', 3, ())  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                dx = _coconut_match_set_name_dx  #271 (line in Coconut source)
                dy = _coconut_match_set_name_dy  #271 (line in Coconut source)
                marks = _coconut_match_set_name_marks  #271 (line in Coconut source)

                return f'<g transform="translate({showD(dx)},{showD(dy)})">\n{_marks(marks)}</g>\n'  #272 (line in Coconut source)



        if not _coconut_match_check_0:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mark', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #229 (line in Coconut source)




if TYPE_CHECKING:  #275 (line in Coconut source)
    def _anchor(anchor: TextAnchor) -> str:  #275 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #275 (line in Coconut source)
            if _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorStart, 0)[0] or AnchorStart) or _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorMiddle, 0)[0] or AnchorMiddle) or _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorEnd, 0)[0] or AnchorEnd):  #275 (line in Coconut source)
                pass  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(anchor)  #275 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AnchorStart, 'AnchorStart', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, AnchorMiddle, 'AnchorMiddle', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, AnchorEnd, 'AnchorEnd', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AnchorStart, _coconut.typing.cast(AnchorStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #277 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_0):  #277 (line in Coconut source)
            return "start"  #277 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(AnchorMiddle, _coconut.typing.cast(AnchorMiddle, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_1):  #278 (line in Coconut source)
            return "middle"  #278 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(AnchorEnd, _coconut.typing.cast(AnchorEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #279 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_2):  #279 (line in Coconut source)
            return "end"  #279 (line in Coconut source)


        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_match_params('1 anchor', {"anchor": 'TextAnchor', "return": 'str'})  #275 (line in Coconut source)
    def _anchor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_1:  #277 (line in Coconut source)
            if _coconut_match_args_len == 1:  #277 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, AnchorStart if TYPE_CHECKING or _coconut_type(AnchorStart) is _coconut_type else _coconut_checkable(AnchorStart)):  #277 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, AnchorStart, 'AnchorStart', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_1 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #277 (line in Coconut source)
                        _coconut_match_check_1 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, AnchorStart, 'AnchorStart', 0, ())  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)

                return "start"  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, AnchorMiddle if TYPE_CHECKING or _coconut_type(AnchorMiddle) is _coconut_type else _coconut_checkable(AnchorMiddle)):  #278 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, AnchorMiddle, 'AnchorMiddle', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_1 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #278 (line in Coconut source)
                        _coconut_match_check_1 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, AnchorMiddle, 'AnchorMiddle', 0, ())  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)

                return "middle"  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, AnchorEnd if TYPE_CHECKING or _coconut_type(AnchorEnd) is _coconut_type else _coconut_checkable(AnchorEnd)):  #279 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, AnchorEnd, 'AnchorEnd', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_1 = True  #279 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #279 (line in Coconut source)
                        _coconut_match_check_1 = None  #279 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, AnchorEnd, 'AnchorEnd', 0, ())  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)

                return "end"  #279 (line in Coconut source)



        if not _coconut_match_check_1:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _anchor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #275 (line in Coconut source)




@_coconut_tco  #282 (line in Coconut source)
def _fill(sty: Style) -> str:  #282 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("none", colorHex, sty.styleFill)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #282 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _line(sty: Style) -> str:  #285 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("#000000", colorHex, sty.styleStroke)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #285 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _stroke(sty: Style) -> str:  #288 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #289 (line in Coconut source)
        "",  #290 (line in Coconut source)
        lambda c: attr("stroke", colorHex(c)) + attr("stroke-width", sty.styleStrokeWidth),  #291 (line in Coconut source)
        sty.styleStroke)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stroke)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _opacity(sty: Style) -> str:  #296 (line in Coconut source)
    if sty.styleFillOpacity < 1:  #297 (line in Coconut source)
        return _coconut_tail_call_of(attr)("fill-opacity", sty.styleFillOpacity)  #297 (line in Coconut source)
    return ""  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opacity)  #296 (line in Coconut source)


__all__ = [  #300 (line in Coconut source)
    "attr",  #301 (line in Coconut source)
    "renderScene",  #302 (line in Coconut source)
    "renderSceneResponsive",  #303 (line in Coconut source)
    "slicePath",  #304 (line in Coconut source)
    "svgCircle",  #305 (line in Coconut source)
    "svgDoc",  #306 (line in Coconut source)
    "svgDocWith",  #307 (line in Coconut source)
    "svgLine",  #308 (line in Coconut source)
    "svgPath",  #309 (line in Coconut source)
    "svgPolyline",  #310 (line in Coconut source)
    "svgRect",  #311 (line in Coconut source)
    "svgText"]  #312 (line in Coconut source)
