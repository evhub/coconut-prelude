#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6113607a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Graphics/Svg/Elements.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Svg.Elements (the svg-builder package): a function for each of SVG's
elements, which takes a list of attributes, and then what's inside.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



from prelude.Graphics.Svg.Core import Attribute  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import Element  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeAttribute  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeElementDoctype  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import term  #6 (line in Coconut source)


#: doctype :: Element
#: -- which goes before the svg element
doctype = makeElementDoctype(  #11 (line in Coconut source)
    '?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"\n'  #12 (line in Coconut source)
    + '    "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd"')  #13 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def svg11_(*inside: _coconut.typing.Union[str, Element]) -> Element:  #17 (line in Coconut source)
    """
    svg11_ :: Element -> Element
    -- an svg element, with the attributes that a document has to have
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(svg_)([  #22 (line in Coconut source)
        makeAttribute("xmlns", "http://www.w3.org/2000/svg"),  #23 (line in Coconut source)
        makeAttribute("xmlns:xlink", "http://www.w3.org/1999/xlink"),  #24 (line in Coconut source)
        makeAttribute("version", "1.1")]  #25 (line in Coconut source)
        , *inside)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svg11_)  #17 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def a_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #29 (line in Coconut source)
    """
    a_ :: Term result => [Attribute] -> result
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(term)("a", attributes, *inside)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(a_)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def altGlyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #36 (line in Coconut source)
    """
    altGlyph_ :: Term result => [Attribute] -> result
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyph", attributes, *inside)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyph_)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def altGlyphDef_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #43 (line in Coconut source)
    """
    altGlyphDef_ :: Term result => [Attribute] -> result
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyphDef", attributes, *inside)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyphDef_)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def altGlyphItem_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #50 (line in Coconut source)
    """
    altGlyphItem_ :: Term result => [Attribute] -> result
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyphItem", attributes, *inside)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyphItem_)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def animate_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #57 (line in Coconut source)
    """
    animate_ :: Term result => [Attribute] -> result
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(term)("animate", attributes, *inside)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animate_)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def animateColor_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #64 (line in Coconut source)
    """
    animateColor_ :: Term result => [Attribute] -> result
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateColor", attributes, *inside)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateColor_)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def animateMotion_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #71 (line in Coconut source)
    """
    animateMotion_ :: Term result => [Attribute] -> result
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateMotion", attributes, *inside)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateMotion_)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def animateTransform_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #78 (line in Coconut source)
    """
    animateTransform_ :: Term result => [Attribute] -> result
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateTransform", attributes, *inside)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateTransform_)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def circle_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #85 (line in Coconut source)
    """
    circle_ :: Term result => [Attribute] -> result
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(term)("circle", attributes, *inside)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circle_)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def clipPath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #92 (line in Coconut source)
    """
    clipPath_ :: Term result => [Attribute] -> result
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(term)("clipPath", attributes, *inside)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipPath_)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def colorProfile_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #99 (line in Coconut source)
    """
    colorProfile_ :: Term result => [Attribute] -> result
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(term)("color-profile", attributes, *inside)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorProfile_)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def cursor_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #106 (line in Coconut source)
    """
    cursor_ :: Term result => [Attribute] -> result
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(term)("cursor", attributes, *inside)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursor_)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def defs_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #113 (line in Coconut source)
    """
    defs_ :: Term result => [Attribute] -> result
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(term)("defs", attributes, *inside)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defs_)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def desc_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #120 (line in Coconut source)
    """
    desc_ :: Term result => [Attribute] -> result
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(term)("desc", attributes, *inside)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc_)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def ellipse_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #127 (line in Coconut source)
    """
    ellipse_ :: Term result => [Attribute] -> result
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(term)("ellipse", attributes, *inside)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ellipse_)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def feBlend_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #134 (line in Coconut source)
    """
    feBlend_ :: Term result => [Attribute] -> result
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(term)("feBlend", attributes, *inside)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feBlend_)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def feColorMatrix_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #141 (line in Coconut source)
    """
    feColorMatrix_ :: Term result => [Attribute] -> result
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(term)("feColorMatrix", attributes, *inside)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feColorMatrix_)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def feComponentTransfer_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #148 (line in Coconut source)
    """
    feComponentTransfer_ :: Term result => [Attribute] -> result
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(term)("feComponentTransfer", attributes, *inside)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feComponentTransfer_)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def feComposite_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #155 (line in Coconut source)
    """
    feComposite_ :: Term result => [Attribute] -> result
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(term)("feComposite", attributes, *inside)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feComposite_)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def feConvolveMatrix_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #162 (line in Coconut source)
    """
    feConvolveMatrix_ :: Term result => [Attribute] -> result
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(term)("feConvolveMatrix", attributes, *inside)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feConvolveMatrix_)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def feDiffuseLighting_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #169 (line in Coconut source)
    """
    feDiffuseLighting_ :: Term result => [Attribute] -> result
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDiffuseLighting", attributes, *inside)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDiffuseLighting_)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def feDisplacementMap_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #176 (line in Coconut source)
    """
    feDisplacementMap_ :: Term result => [Attribute] -> result
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDisplacementMap", attributes, *inside)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDisplacementMap_)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def feDistantLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #183 (line in Coconut source)
    """
    feDistantLight_ :: Term result => [Attribute] -> result
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDistantLight", attributes, *inside)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDistantLight_)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def feFlood_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #190 (line in Coconut source)
    """
    feFlood_ :: Term result => [Attribute] -> result
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFlood", attributes, *inside)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFlood_)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def feFuncA_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #197 (line in Coconut source)
    """
    feFuncA_ :: Term result => [Attribute] -> result
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncA", attributes, *inside)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncA_)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def feFuncB_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #204 (line in Coconut source)
    """
    feFuncB_ :: Term result => [Attribute] -> result
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncB", attributes, *inside)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncB_)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def feFuncG_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #211 (line in Coconut source)
    """
    feFuncG_ :: Term result => [Attribute] -> result
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncG", attributes, *inside)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncG_)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def feFuncR_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #218 (line in Coconut source)
    """
    feFuncR_ :: Term result => [Attribute] -> result
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncR", attributes, *inside)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncR_)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def feGaussianBlur_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #225 (line in Coconut source)
    """
    feGaussianBlur_ :: Term result => [Attribute] -> result
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(term)("feGaussianBlur", attributes, *inside)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feGaussianBlur_)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def feImage_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #232 (line in Coconut source)
    """
    feImage_ :: Term result => [Attribute] -> result
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(term)("feImage", attributes, *inside)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feImage_)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def feMerge_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #239 (line in Coconut source)
    """
    feMerge_ :: Term result => [Attribute] -> result
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMerge", attributes, *inside)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMerge_)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def feMergeNode_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #246 (line in Coconut source)
    """
    feMergeNode_ :: Term result => [Attribute] -> result
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMergeNode", attributes, *inside)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMergeNode_)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def feMorphology_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #253 (line in Coconut source)
    """
    feMorphology_ :: Term result => [Attribute] -> result
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMorphology", attributes, *inside)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMorphology_)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def feOffset_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #260 (line in Coconut source)
    """
    feOffset_ :: Term result => [Attribute] -> result
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(term)("feOffset", attributes, *inside)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feOffset_)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def fePointLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #267 (line in Coconut source)
    """
    fePointLight_ :: Term result => [Attribute] -> result
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(term)("fePointLight", attributes, *inside)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fePointLight_)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def feSpecularLighting_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #274 (line in Coconut source)
    """
    feSpecularLighting_ :: Term result => [Attribute] -> result
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(term)("feSpecularLighting", attributes, *inside)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feSpecularLighting_)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def feSpotLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #281 (line in Coconut source)
    """
    feSpotLight_ :: Term result => [Attribute] -> result
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(term)("feSpotLight", attributes, *inside)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feSpotLight_)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def feTile_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #288 (line in Coconut source)
    """
    feTile_ :: Term result => [Attribute] -> result
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(term)("feTile", attributes, *inside)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feTile_)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def feTurbulence_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #295 (line in Coconut source)
    """
    feTurbulence_ :: Term result => [Attribute] -> result
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(term)("feTurbulence", attributes, *inside)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feTurbulence_)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def filter_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #302 (line in Coconut source)
    """
    filter_ :: Term result => [Attribute] -> result
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(term)("filter", attributes, *inside)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def font_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #309 (line in Coconut source)
    """
    font_ :: Term result => [Attribute] -> result
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(term)("font", attributes, *inside)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(font_)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def fontFace_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #316 (line in Coconut source)
    """
    fontFace_ :: Term result => [Attribute] -> result
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face", attributes, *inside)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFace_)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def fontFaceFormat_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #323 (line in Coconut source)
    """
    fontFaceFormat_ :: [Attribute] -> Element
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-format", attributes)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceFormat_)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def fontFaceName_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #330 (line in Coconut source)
    """
    fontFaceName_ :: [Attribute] -> Element
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-name", attributes)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceName_)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def fontFaceSrc_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #337 (line in Coconut source)
    """
    fontFaceSrc_ :: Term result => [Attribute] -> result
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-src", attributes, *inside)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceSrc_)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def fontFaceUri_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #344 (line in Coconut source)
    """
    fontFaceUri_ :: Term result => [Attribute] -> result
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-uri", attributes, *inside)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceUri_)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def foreignObject_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #351 (line in Coconut source)
    """
    foreignObject_ :: Term result => [Attribute] -> result
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(term)("foreignObject", attributes, *inside)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreignObject_)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def g_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #358 (line in Coconut source)
    """
    g_ :: Term result => [Attribute] -> result
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(term)("g", attributes, *inside)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(g_)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def glyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #365 (line in Coconut source)
    """
    glyph_ :: Term result => [Attribute] -> result
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(term)("glyph", attributes, *inside)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glyph_)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def glyphRef_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #372 (line in Coconut source)
    """
    glyphRef_ :: [Attribute] -> Element
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(term)("glyphRef", attributes)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glyphRef_)  #372 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def hkern_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #379 (line in Coconut source)
    """
    hkern_ :: [Attribute] -> Element
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(term)("hkern", attributes)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hkern_)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def image_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #386 (line in Coconut source)
    """
    image_ :: Term result => [Attribute] -> result
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(term)("image", attributes, *inside)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image_)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def line_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #393 (line in Coconut source)
    """
    line_ :: Term result => [Attribute] -> result
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(term)("line", attributes, *inside)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_)  #393 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def linearGradient_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #400 (line in Coconut source)
    """
    linearGradient_ :: Term result => [Attribute] -> result
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(term)("linearGradient", attributes, *inside)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearGradient_)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def marker_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #407 (line in Coconut source)
    """
    marker_ :: Term result => [Attribute] -> result
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(term)("marker", attributes, *inside)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marker_)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def mask_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #414 (line in Coconut source)
    """
    mask_ :: Term result => [Attribute] -> result
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(term)("mask", attributes, *inside)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def metadata_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #421 (line in Coconut source)
    """
    metadata_ :: Term result => [Attribute] -> result
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(term)("metadata", attributes, *inside)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadata_)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def missingGlyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #428 (line in Coconut source)
    """
    missingGlyph_ :: Term result => [Attribute] -> result
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(term)("missing-glyph", attributes, *inside)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingGlyph_)  #428 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def mpath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #435 (line in Coconut source)
    """
    mpath_ :: Term result => [Attribute] -> result
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(term)("mpath", attributes, *inside)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mpath_)  #435 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def path_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #442 (line in Coconut source)
    """
    path_ :: Term result => [Attribute] -> result
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(term)("path", attributes, *inside)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path_)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def pattern_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #449 (line in Coconut source)
    """
    pattern_ :: Term result => [Attribute] -> result
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(term)("pattern", attributes, *inside)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pattern_)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def polygon_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #456 (line in Coconut source)
    """
    polygon_ :: Term result => [Attribute] -> result
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(term)("polygon", attributes, *inside)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon_)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def polyline_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #463 (line in Coconut source)
    """
    polyline_ :: Term result => [Attribute] -> result
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(term)("polyline", attributes, *inside)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyline_)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def radialGradient_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #470 (line in Coconut source)
    """
    radialGradient_ :: Term result => [Attribute] -> result
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(term)("radialGradient", attributes, *inside)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialGradient_)  #470 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def rect_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #477 (line in Coconut source)
    """
    rect_ :: Term result => [Attribute] -> result
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(term)("rect", attributes, *inside)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect_)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def script_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #484 (line in Coconut source)
    """
    script_ :: Term result => [Attribute] -> result
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(term)("script", attributes, *inside)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(script_)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def set_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #491 (line in Coconut source)
    """
    set_ :: Term result => [Attribute] -> result
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(term)("set", attributes, *inside)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #491 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def stop_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #498 (line in Coconut source)
    """
    stop_ :: Term result => [Attribute] -> result
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(term)("stop", attributes, *inside)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop_)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def style_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #505 (line in Coconut source)
    """
    style_ :: Term result => [Attribute] -> result
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(term)("style", attributes, *inside)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(style_)  #505 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def svg_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #512 (line in Coconut source)
    """
    svg_ :: Term result => [Attribute] -> result
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(term)("svg", attributes, *inside)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svg_)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def switch_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #519 (line in Coconut source)
    """
    switch_ :: Term result => [Attribute] -> result
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(term)("switch", attributes, *inside)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch_)  #519 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def symbol_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #526 (line in Coconut source)
    """
    symbol_ :: Term result => [Attribute] -> result
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(term)("symbol", attributes, *inside)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol_)  #526 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def text_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #533 (line in Coconut source)
    """
    text_ :: Term result => [Attribute] -> result
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(term)("text", attributes, *inside)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def textPath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #540 (line in Coconut source)
    """
    textPath_ :: Term result => [Attribute] -> result
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(term)("textPath", attributes, *inside)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textPath_)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def title_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #547 (line in Coconut source)
    """
    title_ :: Term result => [Attribute] -> result
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(term)("title", attributes, *inside)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(title_)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def tref_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #554 (line in Coconut source)
    """
    tref_ :: Term result => [Attribute] -> result
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(term)("tref", attributes, *inside)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tref_)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def tspan_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #561 (line in Coconut source)
    """
    tspan_ :: Term result => [Attribute] -> result
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(term)("tspan", attributes, *inside)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tspan_)  #561 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def use_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #568 (line in Coconut source)
    """
    use_ :: Term result => [Attribute] -> result
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(term)("use", attributes, *inside)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(use_)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def view_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #575 (line in Coconut source)
    """
    view_ :: Term result => [Attribute] -> result
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(term)("view", attributes, *inside)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view_)  #575 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def vkern_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #582 (line in Coconut source)
    """
    vkern_ :: [Attribute] -> Element
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(term)("vkern", attributes)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vkern_)  #582 (line in Coconut source)


__all__ = [  #589 (line in Coconut source)
    "doctype",  #590 (line in Coconut source)
    "svg11_",  #591 (line in Coconut source)
    "a_",  #592 (line in Coconut source)
    "altGlyph_",  #593 (line in Coconut source)
    "altGlyphDef_",  #594 (line in Coconut source)
    "altGlyphItem_",  #595 (line in Coconut source)
    "animate_",  #596 (line in Coconut source)
    "animateColor_",  #597 (line in Coconut source)
    "animateMotion_",  #598 (line in Coconut source)
    "animateTransform_",  #599 (line in Coconut source)
    "circle_",  #600 (line in Coconut source)
    "clipPath_",  #601 (line in Coconut source)
    "colorProfile_",  #602 (line in Coconut source)
    "cursor_",  #603 (line in Coconut source)
    "defs_",  #604 (line in Coconut source)
    "desc_",  #605 (line in Coconut source)
    "ellipse_",  #606 (line in Coconut source)
    "feBlend_",  #607 (line in Coconut source)
    "feColorMatrix_",  #608 (line in Coconut source)
    "feComponentTransfer_",  #609 (line in Coconut source)
    "feComposite_",  #610 (line in Coconut source)
    "feConvolveMatrix_",  #611 (line in Coconut source)
    "feDiffuseLighting_",  #612 (line in Coconut source)
    "feDisplacementMap_",  #613 (line in Coconut source)
    "feDistantLight_",  #614 (line in Coconut source)
    "feFlood_",  #615 (line in Coconut source)
    "feFuncA_",  #616 (line in Coconut source)
    "feFuncB_",  #617 (line in Coconut source)
    "feFuncG_",  #618 (line in Coconut source)
    "feFuncR_",  #619 (line in Coconut source)
    "feGaussianBlur_",  #620 (line in Coconut source)
    "feImage_",  #621 (line in Coconut source)
    "feMerge_",  #622 (line in Coconut source)
    "feMergeNode_",  #623 (line in Coconut source)
    "feMorphology_",  #624 (line in Coconut source)
    "feOffset_",  #625 (line in Coconut source)
    "fePointLight_",  #626 (line in Coconut source)
    "feSpecularLighting_",  #627 (line in Coconut source)
    "feSpotLight_",  #628 (line in Coconut source)
    "feTile_",  #629 (line in Coconut source)
    "feTurbulence_",  #630 (line in Coconut source)
    "filter_",  #631 (line in Coconut source)
    "font_",  #632 (line in Coconut source)
    "fontFace_",  #633 (line in Coconut source)
    "fontFaceFormat_",  #634 (line in Coconut source)
    "fontFaceName_",  #635 (line in Coconut source)
    "fontFaceSrc_",  #636 (line in Coconut source)
    "fontFaceUri_",  #637 (line in Coconut source)
    "foreignObject_",  #638 (line in Coconut source)
    "g_",  #639 (line in Coconut source)
    "glyph_",  #640 (line in Coconut source)
    "glyphRef_",  #641 (line in Coconut source)
    "hkern_",  #642 (line in Coconut source)
    "image_",  #643 (line in Coconut source)
    "line_",  #644 (line in Coconut source)
    "linearGradient_",  #645 (line in Coconut source)
    "marker_",  #646 (line in Coconut source)
    "mask_",  #647 (line in Coconut source)
    "metadata_",  #648 (line in Coconut source)
    "missingGlyph_",  #649 (line in Coconut source)
    "mpath_",  #650 (line in Coconut source)
    "path_",  #651 (line in Coconut source)
    "pattern_",  #652 (line in Coconut source)
    "polygon_",  #653 (line in Coconut source)
    "polyline_",  #654 (line in Coconut source)
    "radialGradient_",  #655 (line in Coconut source)
    "rect_",  #656 (line in Coconut source)
    "script_",  #657 (line in Coconut source)
    "set_",  #658 (line in Coconut source)
    "stop_",  #659 (line in Coconut source)
    "style_",  #660 (line in Coconut source)
    "svg_",  #661 (line in Coconut source)
    "switch_",  #662 (line in Coconut source)
    "symbol_",  #663 (line in Coconut source)
    "text_",  #664 (line in Coconut source)
    "textPath_",  #665 (line in Coconut source)
    "title_",  #666 (line in Coconut source)
    "tref_",  #667 (line in Coconut source)
    "tspan_",  #668 (line in Coconut source)
    "use_",  #669 (line in Coconut source)
    "view_",  #670 (line in Coconut source)
    "vkern_"]  #671 (line in Coconut source)
