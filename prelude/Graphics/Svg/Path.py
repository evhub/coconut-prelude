#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c12bc21

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Svg/Path.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Svg.Path (the svg-builder package): the text of paths, which is for
the D_ attribute, and of transformations, which is for Transform_.

    mA(0, 0) + lR(10, 10) + z

A capital A is for places, and a capital R for distances from where the pen is.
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




def toText(x: float) -> str:  #11 (line in Coconut source)
    """
    toText :: RealFloat a => a -> Text
    -- with four digits after the point
    """  #15 (line in Coconut source)
    return f"{x:.4f}"  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toText)  #11 (line in Coconut source)


def mA(x: float, y: float) -> str:  #19 (line in Coconut source)
    """
    mA :: RealFloat a => a -> a -> Text
    -- moves the pen to a place
    """  #23 (line in Coconut source)
    return f"M {toText(x)},{toText(y)} "  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mA)  #19 (line in Coconut source)


def mR(dx: float, dy: float) -> str:  #27 (line in Coconut source)
    """
    mR :: RealFloat a => a -> a -> Text
    -- moves the pen
    """  #31 (line in Coconut source)
    return f"m {toText(dx)},{toText(dy)} "  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mR)  #27 (line in Coconut source)


def lA(x: float, y: float) -> str:  #35 (line in Coconut source)
    """
    lA :: RealFloat a => a -> a -> Text
    -- draws a line
    """  #39 (line in Coconut source)
    return f"L {toText(x)},{toText(y)} "  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lA)  #35 (line in Coconut source)


def lR(dx: float, dy: float) -> str:  #43 (line in Coconut source)
    """
    lR :: RealFloat a => a -> a -> Text
    """  #46 (line in Coconut source)
    return f"l {toText(dx)},{toText(dy)} "  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lR)  #43 (line in Coconut source)


def hA(x: float) -> str:  #50 (line in Coconut source)
    """
    hA :: RealFloat a => a -> Text
    -- draws a horizontal line
    """  #54 (line in Coconut source)
    return f"H {toText(x)} "  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hA)  #50 (line in Coconut source)


def hR(dx: float) -> str:  #58 (line in Coconut source)
    """
    hR :: RealFloat a => a -> Text
    """  #61 (line in Coconut source)
    return f"h {toText(dx)} "  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hR)  #58 (line in Coconut source)


def vA(y: float) -> str:  #65 (line in Coconut source)
    """
    vA :: RealFloat a => a -> Text
    -- draws a vertical line
    """  #69 (line in Coconut source)
    return f"V {toText(y)} "  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vA)  #65 (line in Coconut source)


def vR(dy: float) -> str:  #73 (line in Coconut source)
    """
    vR :: RealFloat a => a -> Text
    """  #76 (line in Coconut source)
    return f"v {toText(dy)} "  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vR)  #73 (line in Coconut source)


def cA(c1x: float, c1y: float, c2x: float, c2y: float, x: float, y: float) -> str:  #80 (line in Coconut source)
    """
    cA :: RealFloat a => a -> a -> a -> a -> a -> a -> Text
    -- draws a cubic Bézier curve
    """  #84 (line in Coconut source)
    return f"C {toText(c1x)},{toText(c1y)} {toText(c2x)},{toText(c2y)} {toText(x)} {toText(y)}"  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cA)  #80 (line in Coconut source)


def cR(dc1x: float, dc1y: float, dc2x: float, dc2y: float, dx: float, dy: float) -> str:  #88 (line in Coconut source)
    """
    cR :: RealFloat a => a -> a -> a -> a -> a -> a -> Text
    """  #91 (line in Coconut source)
    return f"c {toText(dc1x)},{toText(dc1y)} {toText(dc2x)},{toText(dc2y)} {toText(dx)} {toText(dy)}"  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cR)  #88 (line in Coconut source)


def sA(c2x: float, c2y: float, x: float, y: float) -> str:  #95 (line in Coconut source)
    """
    sA :: RealFloat a => a -> a -> a -> a -> Text
    -- draws one that goes smoothly on from the last one
    """  #99 (line in Coconut source)
    return f"S {toText(c2x)},{toText(c2y)} {toText(x)},{toText(y)} "  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sA)  #95 (line in Coconut source)


def sR(dc2x: float, dc2y: float, dx: float, dy: float) -> str:  #103 (line in Coconut source)
    """
    sR :: RealFloat a => a -> a -> a -> a -> Text
    """  #106 (line in Coconut source)
    return f"s {toText(dc2x)},{toText(dc2y)} {toText(dx)},{toText(dy)} "  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sR)  #103 (line in Coconut source)


def qA(cx: float, cy: float, x: float, y: float) -> str:  #110 (line in Coconut source)
    """
    qA :: RealFloat a => a -> a -> a -> a -> Text
    -- draws a quadratic Bézier curve
    """  #114 (line in Coconut source)
    return f"Q {toText(cx)},{toText(cy)} {toText(x)},{toText(y)} "  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qA)  #110 (line in Coconut source)


def qR(dcx: float, dcy: float, dx: float, dy: float) -> str:  #118 (line in Coconut source)
    """
    qR :: RealFloat a => a -> a -> a -> a -> Text
    """  #121 (line in Coconut source)
    return f"q {toText(dcx)},{toText(dcy)} {toText(dx)},{toText(dy)} "  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qR)  #118 (line in Coconut source)


def tA(x: float, y: float) -> str:  #125 (line in Coconut source)
    """
    tA :: RealFloat a => a -> a -> Text
    -- draws one that goes smoothly on from the last one
    """  #129 (line in Coconut source)
    return f"T  {toText(x)},{toText(y)} "  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tA)  #125 (line in Coconut source)


def tR(dx: float, dy: float) -> str:  #133 (line in Coconut source)
    """
    tR :: RealFloat a => a -> a -> Text
    """  #136 (line in Coconut source)
    return f"t {toText(dx)},{toText(dy)} "  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tR)  #133 (line in Coconut source)


def aA(  #140 (line in Coconut source)
    rx: float,  #141 (line in Coconut source)
    ry: float,  #142 (line in Coconut source)
    xrot: float,  #143 (line in Coconut source)
    largeFlag: float,  #144 (line in Coconut source)
    sweepFlag: float,  #145 (line in Coconut source)
    x: float,  #146 (line in Coconut source)
    y: float  #147 (line in Coconut source)
    ) -> str:  #148 (line in Coconut source)
    """
    aA :: RealFloat a => a -> a -> a -> a -> a -> a -> a -> Text
    -- draws an arc of an ellipse
    """  #152 (line in Coconut source)
    return f"A {toText(rx)},{toText(ry)} {toText(xrot)} {toText(largeFlag)} {toText(sweepFlag)} {toText(x)} {toText(y)} "  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aA)  #140 (line in Coconut source)


def aR(  #156 (line in Coconut source)
    rx: float,  #157 (line in Coconut source)
    ry: float,  #158 (line in Coconut source)
    xrot: float,  #159 (line in Coconut source)
    largeFlag: float,  #160 (line in Coconut source)
    sweepFlag: float,  #161 (line in Coconut source)
    dx: float,  #162 (line in Coconut source)
    dy: float  #163 (line in Coconut source)
    ) -> str:  #164 (line in Coconut source)
    """
    aR :: RealFloat a => a -> a -> a -> a -> a -> a -> a -> Text
    """  #167 (line in Coconut source)
    return f"a {toText(rx)},{toText(ry)} {toText(xrot)} {toText(largeFlag)} {toText(sweepFlag)} {toText(dx)} {toText(dy)} "  #168 (line in Coconut source)


#: z :: Text
#: -- goes back to where a path started
if not TYPE_CHECKING: _coconut_lazy_annotate_def(aR)  #156 (line in Coconut source)


z = "Z"  #173 (line in Coconut source)


def translate(x: float, y: float) -> str:  #176 (line in Coconut source)
    """
    translate :: RealFloat a => a -> a -> Text
    """  #179 (line in Coconut source)
    return f"translate({toText(x)} {toText(y)})"  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #176 (line in Coconut source)


def scale(x: float, y: float) -> str:  #183 (line in Coconut source)
    """
    scale :: RealFloat a => a -> a -> Text
    """  #186 (line in Coconut source)
    return f"scale({toText(x)} {toText(y)})"  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #183 (line in Coconut source)


def rotate(angle: float) -> str:  #190 (line in Coconut source)
    """
    rotate :: RealFloat a => a -> Text
    -- by degrees
    """  #194 (line in Coconut source)
    return f"rotate({toText(angle)})"  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #190 (line in Coconut source)


def rotateAround(angle: float, rx: float, ry: float) -> str:  #198 (line in Coconut source)
    """
    rotateAround :: RealFloat a => a -> a -> a -> Text
    -- by degrees, around a point
    """  #202 (line in Coconut source)
    return f"rotate({toText(angle)},{toText(rx)},{toText(ry)})"  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateAround)  #198 (line in Coconut source)


def skewX(angle: float) -> str:  #206 (line in Coconut source)
    """
    skewX :: RealFloat a => a -> Text
    """  #209 (line in Coconut source)
    return f"skewX({toText(angle)})"  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewX)  #206 (line in Coconut source)


def skewY(angle: float) -> str:  #213 (line in Coconut source)
    """
    skewY :: RealFloat a => a -> Text
    """  #216 (line in Coconut source)
    return f"skewY({toText(angle)})"  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewY)  #213 (line in Coconut source)


def matrix(a: float, b: float, c: float, d: float, e: float, f: float) -> str:  #220 (line in Coconut source)
    """
    matrix :: RealFloat a => a -> a -> a -> a -> a -> a -> Text
    """  #223 (line in Coconut source)
    return f"matrix({toText(a)},{toText(b)},{toText(c)},{toText(d)},{toText(e)},{toText(f)})"  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix)  #220 (line in Coconut source)


__all__ = [  #227 (line in Coconut source)
    "toText",  #228 (line in Coconut source)
    "mA",  #229 (line in Coconut source)
    "mR",  #230 (line in Coconut source)
    "lA",  #231 (line in Coconut source)
    "lR",  #232 (line in Coconut source)
    "hA",  #233 (line in Coconut source)
    "hR",  #234 (line in Coconut source)
    "vA",  #235 (line in Coconut source)
    "vR",  #236 (line in Coconut source)
    "cA",  #237 (line in Coconut source)
    "cR",  #238 (line in Coconut source)
    "sA",  #239 (line in Coconut source)
    "sR",  #240 (line in Coconut source)
    "qA",  #241 (line in Coconut source)
    "qR",  #242 (line in Coconut source)
    "tA",  #243 (line in Coconut source)
    "tR",  #244 (line in Coconut source)
    "aA",  #245 (line in Coconut source)
    "aR",  #246 (line in Coconut source)
    "z",  #247 (line in Coconut source)
    "translate",  #248 (line in Coconut source)
    "scale",  #249 (line in Coconut source)
    "rotate",  #250 (line in Coconut source)
    "rotateAround",  #251 (line in Coconut source)
    "skewX",  #252 (line in Coconut source)
    "skewY",  #253 (line in Coconut source)
    "matrix"]  #254 (line in Coconut source)
