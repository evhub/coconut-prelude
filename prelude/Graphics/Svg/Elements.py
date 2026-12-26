#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x734199c

# Compiled with Coconut version 3.4.0-post_dev75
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



from prelude.Graphics.Svg.Core import Attribute  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import Element  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeAttribute  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeElementDoctype  #6 (line in Coconut source)
from prelude.Graphics.Svg.Core import term  #6 (line in Coconut source)


#: doctype :: Element
#: -- which goes before the svg element
doctype = makeElementDoctype(  #17 (line in Coconut source)
    '?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"\n'  #18 (line in Coconut source)
    + '    "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd"')  #19 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def svg11_(*inside: _coconut.typing.Union[str, Element]) -> Element:  #23 (line in Coconut source)
    """
    svg11_ :: Element -> Element
    -- an svg element, with the attributes that a document has to have
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(svg_)([  #28 (line in Coconut source)
        makeAttribute("xmlns", "http://www.w3.org/2000/svg"),  #29 (line in Coconut source)
        makeAttribute("xmlns:xlink", "http://www.w3.org/1999/xlink"),  #30 (line in Coconut source)
        makeAttribute("version", "1.1")]  #31 (line in Coconut source)
        , *inside)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svg11_)  #23 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def a_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #35 (line in Coconut source)
    """
    a_ :: Term result => [Attribute] -> result
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(term)("a", attributes, *inside)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(a_)  #35 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def altGlyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #42 (line in Coconut source)
    """
    altGlyph_ :: Term result => [Attribute] -> result
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyph", attributes, *inside)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyph_)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def altGlyphDef_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #49 (line in Coconut source)
    """
    altGlyphDef_ :: Term result => [Attribute] -> result
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyphDef", attributes, *inside)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyphDef_)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def altGlyphItem_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #56 (line in Coconut source)
    """
    altGlyphItem_ :: Term result => [Attribute] -> result
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(term)("altGlyphItem", attributes, *inside)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGlyphItem_)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def animate_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #63 (line in Coconut source)
    """
    animate_ :: Term result => [Attribute] -> result
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(term)("animate", attributes, *inside)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animate_)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def animateColor_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #70 (line in Coconut source)
    """
    animateColor_ :: Term result => [Attribute] -> result
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateColor", attributes, *inside)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateColor_)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def animateMotion_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #77 (line in Coconut source)
    """
    animateMotion_ :: Term result => [Attribute] -> result
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateMotion", attributes, *inside)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateMotion_)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def animateTransform_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #84 (line in Coconut source)
    """
    animateTransform_ :: Term result => [Attribute] -> result
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(term)("animateTransform", attributes, *inside)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animateTransform_)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def circle_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #91 (line in Coconut source)
    """
    circle_ :: Term result => [Attribute] -> result
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(term)("circle", attributes, *inside)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circle_)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def clipPath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #98 (line in Coconut source)
    """
    clipPath_ :: Term result => [Attribute] -> result
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(term)("clipPath", attributes, *inside)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipPath_)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def colorProfile_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #105 (line in Coconut source)
    """
    colorProfile_ :: Term result => [Attribute] -> result
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(term)("color-profile", attributes, *inside)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorProfile_)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def cursor_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #112 (line in Coconut source)
    """
    cursor_ :: Term result => [Attribute] -> result
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(term)("cursor", attributes, *inside)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursor_)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def defs_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #119 (line in Coconut source)
    """
    defs_ :: Term result => [Attribute] -> result
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(term)("defs", attributes, *inside)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defs_)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def desc_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #126 (line in Coconut source)
    """
    desc_ :: Term result => [Attribute] -> result
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(term)("desc", attributes, *inside)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc_)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def ellipse_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #133 (line in Coconut source)
    """
    ellipse_ :: Term result => [Attribute] -> result
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(term)("ellipse", attributes, *inside)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ellipse_)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def feBlend_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #140 (line in Coconut source)
    """
    feBlend_ :: Term result => [Attribute] -> result
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(term)("feBlend", attributes, *inside)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feBlend_)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def feColorMatrix_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #147 (line in Coconut source)
    """
    feColorMatrix_ :: Term result => [Attribute] -> result
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(term)("feColorMatrix", attributes, *inside)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feColorMatrix_)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def feComponentTransfer_(  #154 (line in Coconut source)
    attributes: _coconut.typing.Iterable[Attribute]=(),  #155 (line in Coconut source)
    *inside: _coconut.typing.Union[str, Element]  #156 (line in Coconut source)
    ) -> Element:  #157 (line in Coconut source)
    """
    feComponentTransfer_ :: Term result => [Attribute] -> result
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(term)("feComponentTransfer", attributes, *inside)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feComponentTransfer_)  #154 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def feComposite_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #164 (line in Coconut source)
    """
    feComposite_ :: Term result => [Attribute] -> result
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(term)("feComposite", attributes, *inside)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feComposite_)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def feConvolveMatrix_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #171 (line in Coconut source)
    """
    feConvolveMatrix_ :: Term result => [Attribute] -> result
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(term)("feConvolveMatrix", attributes, *inside)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feConvolveMatrix_)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def feDiffuseLighting_(  #178 (line in Coconut source)
    attributes: _coconut.typing.Iterable[Attribute]=(),  #179 (line in Coconut source)
    *inside: _coconut.typing.Union[str, Element]  #180 (line in Coconut source)
    ) -> Element:  #181 (line in Coconut source)
    """
    feDiffuseLighting_ :: Term result => [Attribute] -> result
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDiffuseLighting", attributes, *inside)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDiffuseLighting_)  #178 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def feDisplacementMap_(  #188 (line in Coconut source)
    attributes: _coconut.typing.Iterable[Attribute]=(),  #189 (line in Coconut source)
    *inside: _coconut.typing.Union[str, Element]  #190 (line in Coconut source)
    ) -> Element:  #191 (line in Coconut source)
    """
    feDisplacementMap_ :: Term result => [Attribute] -> result
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDisplacementMap", attributes, *inside)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDisplacementMap_)  #188 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def feDistantLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #198 (line in Coconut source)
    """
    feDistantLight_ :: Term result => [Attribute] -> result
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(term)("feDistantLight", attributes, *inside)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feDistantLight_)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def feFlood_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #205 (line in Coconut source)
    """
    feFlood_ :: Term result => [Attribute] -> result
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFlood", attributes, *inside)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFlood_)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def feFuncA_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #212 (line in Coconut source)
    """
    feFuncA_ :: Term result => [Attribute] -> result
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncA", attributes, *inside)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncA_)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def feFuncB_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #219 (line in Coconut source)
    """
    feFuncB_ :: Term result => [Attribute] -> result
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncB", attributes, *inside)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncB_)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def feFuncG_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #226 (line in Coconut source)
    """
    feFuncG_ :: Term result => [Attribute] -> result
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncG", attributes, *inside)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncG_)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def feFuncR_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #233 (line in Coconut source)
    """
    feFuncR_ :: Term result => [Attribute] -> result
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(term)("feFuncR", attributes, *inside)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feFuncR_)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def feGaussianBlur_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #240 (line in Coconut source)
    """
    feGaussianBlur_ :: Term result => [Attribute] -> result
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(term)("feGaussianBlur", attributes, *inside)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feGaussianBlur_)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def feImage_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #247 (line in Coconut source)
    """
    feImage_ :: Term result => [Attribute] -> result
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(term)("feImage", attributes, *inside)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feImage_)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def feMerge_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #254 (line in Coconut source)
    """
    feMerge_ :: Term result => [Attribute] -> result
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMerge", attributes, *inside)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMerge_)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def feMergeNode_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #261 (line in Coconut source)
    """
    feMergeNode_ :: Term result => [Attribute] -> result
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMergeNode", attributes, *inside)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMergeNode_)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def feMorphology_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #268 (line in Coconut source)
    """
    feMorphology_ :: Term result => [Attribute] -> result
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(term)("feMorphology", attributes, *inside)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feMorphology_)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def feOffset_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #275 (line in Coconut source)
    """
    feOffset_ :: Term result => [Attribute] -> result
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(term)("feOffset", attributes, *inside)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feOffset_)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def fePointLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #282 (line in Coconut source)
    """
    fePointLight_ :: Term result => [Attribute] -> result
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(term)("fePointLight", attributes, *inside)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fePointLight_)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def feSpecularLighting_(  #289 (line in Coconut source)
    attributes: _coconut.typing.Iterable[Attribute]=(),  #290 (line in Coconut source)
    *inside: _coconut.typing.Union[str, Element]  #291 (line in Coconut source)
    ) -> Element:  #292 (line in Coconut source)
    """
    feSpecularLighting_ :: Term result => [Attribute] -> result
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(term)("feSpecularLighting", attributes, *inside)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feSpecularLighting_)  #289 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def feSpotLight_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #299 (line in Coconut source)
    """
    feSpotLight_ :: Term result => [Attribute] -> result
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(term)("feSpotLight", attributes, *inside)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feSpotLight_)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def feTile_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #306 (line in Coconut source)
    """
    feTile_ :: Term result => [Attribute] -> result
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(term)("feTile", attributes, *inside)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feTile_)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def feTurbulence_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #313 (line in Coconut source)
    """
    feTurbulence_ :: Term result => [Attribute] -> result
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(term)("feTurbulence", attributes, *inside)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feTurbulence_)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def filter_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #320 (line in Coconut source)
    """
    filter_ :: Term result => [Attribute] -> result
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(term)("filter", attributes, *inside)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def font_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #327 (line in Coconut source)
    """
    font_ :: Term result => [Attribute] -> result
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(term)("font", attributes, *inside)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(font_)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def fontFace_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #334 (line in Coconut source)
    """
    fontFace_ :: Term result => [Attribute] -> result
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face", attributes, *inside)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFace_)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def fontFaceFormat_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #341 (line in Coconut source)
    """
    fontFaceFormat_ :: [Attribute] -> Element
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-format", attributes)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceFormat_)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def fontFaceName_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #348 (line in Coconut source)
    """
    fontFaceName_ :: [Attribute] -> Element
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-name", attributes)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceName_)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def fontFaceSrc_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #355 (line in Coconut source)
    """
    fontFaceSrc_ :: Term result => [Attribute] -> result
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-src", attributes, *inside)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceSrc_)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def fontFaceUri_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #362 (line in Coconut source)
    """
    fontFaceUri_ :: Term result => [Attribute] -> result
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(term)("font-face-uri", attributes, *inside)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFaceUri_)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def foreignObject_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #369 (line in Coconut source)
    """
    foreignObject_ :: Term result => [Attribute] -> result
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(term)("foreignObject", attributes, *inside)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreignObject_)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def g_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #376 (line in Coconut source)
    """
    g_ :: Term result => [Attribute] -> result
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(term)("g", attributes, *inside)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(g_)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def glyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #383 (line in Coconut source)
    """
    glyph_ :: Term result => [Attribute] -> result
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(term)("glyph", attributes, *inside)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glyph_)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def glyphRef_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #390 (line in Coconut source)
    """
    glyphRef_ :: [Attribute] -> Element
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(term)("glyphRef", attributes)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glyphRef_)  #390 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def hkern_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #397 (line in Coconut source)
    """
    hkern_ :: [Attribute] -> Element
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(term)("hkern", attributes)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hkern_)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def image_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #404 (line in Coconut source)
    """
    image_ :: Term result => [Attribute] -> result
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(term)("image", attributes, *inside)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image_)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def line_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #411 (line in Coconut source)
    """
    line_ :: Term result => [Attribute] -> result
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(term)("line", attributes, *inside)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_)  #411 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def linearGradient_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #418 (line in Coconut source)
    """
    linearGradient_ :: Term result => [Attribute] -> result
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(term)("linearGradient", attributes, *inside)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearGradient_)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def marker_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #425 (line in Coconut source)
    """
    marker_ :: Term result => [Attribute] -> result
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(term)("marker", attributes, *inside)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marker_)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def mask_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #432 (line in Coconut source)
    """
    mask_ :: Term result => [Attribute] -> result
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(term)("mask", attributes, *inside)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def metadata_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #439 (line in Coconut source)
    """
    metadata_ :: Term result => [Attribute] -> result
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(term)("metadata", attributes, *inside)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadata_)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def missingGlyph_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #446 (line in Coconut source)
    """
    missingGlyph_ :: Term result => [Attribute] -> result
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(term)("missing-glyph", attributes, *inside)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingGlyph_)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def mpath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #453 (line in Coconut source)
    """
    mpath_ :: Term result => [Attribute] -> result
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(term)("mpath", attributes, *inside)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mpath_)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def path_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #460 (line in Coconut source)
    """
    path_ :: Term result => [Attribute] -> result
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(term)("path", attributes, *inside)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path_)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def pattern_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #467 (line in Coconut source)
    """
    pattern_ :: Term result => [Attribute] -> result
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(term)("pattern", attributes, *inside)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pattern_)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def polygon_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #474 (line in Coconut source)
    """
    polygon_ :: Term result => [Attribute] -> result
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(term)("polygon", attributes, *inside)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon_)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def polyline_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #481 (line in Coconut source)
    """
    polyline_ :: Term result => [Attribute] -> result
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(term)("polyline", attributes, *inside)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyline_)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def radialGradient_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #488 (line in Coconut source)
    """
    radialGradient_ :: Term result => [Attribute] -> result
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(term)("radialGradient", attributes, *inside)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialGradient_)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def rect_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #495 (line in Coconut source)
    """
    rect_ :: Term result => [Attribute] -> result
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(term)("rect", attributes, *inside)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect_)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def script_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #502 (line in Coconut source)
    """
    script_ :: Term result => [Attribute] -> result
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(term)("script", attributes, *inside)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(script_)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def set_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #509 (line in Coconut source)
    """
    set_ :: Term result => [Attribute] -> result
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(term)("set", attributes, *inside)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def stop_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #516 (line in Coconut source)
    """
    stop_ :: Term result => [Attribute] -> result
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(term)("stop", attributes, *inside)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop_)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def style_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #523 (line in Coconut source)
    """
    style_ :: Term result => [Attribute] -> result
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(term)("style", attributes, *inside)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(style_)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def svg_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #530 (line in Coconut source)
    """
    svg_ :: Term result => [Attribute] -> result
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(term)("svg", attributes, *inside)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svg_)  #530 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def switch_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #537 (line in Coconut source)
    """
    switch_ :: Term result => [Attribute] -> result
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(term)("switch", attributes, *inside)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch_)  #537 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def symbol_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #544 (line in Coconut source)
    """
    symbol_ :: Term result => [Attribute] -> result
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(term)("symbol", attributes, *inside)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol_)  #544 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def text_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #551 (line in Coconut source)
    """
    text_ :: Term result => [Attribute] -> result
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(term)("text", attributes, *inside)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_)  #551 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def textPath_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #558 (line in Coconut source)
    """
    textPath_ :: Term result => [Attribute] -> result
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(term)("textPath", attributes, *inside)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textPath_)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def title_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #565 (line in Coconut source)
    """
    title_ :: Term result => [Attribute] -> result
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(term)("title", attributes, *inside)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(title_)  #565 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def tref_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #572 (line in Coconut source)
    """
    tref_ :: Term result => [Attribute] -> result
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(term)("tref", attributes, *inside)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tref_)  #572 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def tspan_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #579 (line in Coconut source)
    """
    tspan_ :: Term result => [Attribute] -> result
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(term)("tspan", attributes, *inside)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tspan_)  #579 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def use_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #586 (line in Coconut source)
    """
    use_ :: Term result => [Attribute] -> result
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(term)("use", attributes, *inside)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(use_)  #586 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def view_(attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #593 (line in Coconut source)
    """
    view_ :: Term result => [Attribute] -> result
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(term)("view", attributes, *inside)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view_)  #593 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def vkern_(attributes: _coconut.typing.Iterable[Attribute]=()) -> Element:  #600 (line in Coconut source)
    """
    vkern_ :: [Attribute] -> Element
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(term)("vkern", attributes)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vkern_)  #600 (line in Coconut source)


__all__ = [  #607 (line in Coconut source)
    "doctype",  #608 (line in Coconut source)
    "svg11_",  #609 (line in Coconut source)
    "a_",  #610 (line in Coconut source)
    "altGlyph_",  #611 (line in Coconut source)
    "altGlyphDef_",  #612 (line in Coconut source)
    "altGlyphItem_",  #613 (line in Coconut source)
    "animate_",  #614 (line in Coconut source)
    "animateColor_",  #615 (line in Coconut source)
    "animateMotion_",  #616 (line in Coconut source)
    "animateTransform_",  #617 (line in Coconut source)
    "circle_",  #618 (line in Coconut source)
    "clipPath_",  #619 (line in Coconut source)
    "colorProfile_",  #620 (line in Coconut source)
    "cursor_",  #621 (line in Coconut source)
    "defs_",  #622 (line in Coconut source)
    "desc_",  #623 (line in Coconut source)
    "ellipse_",  #624 (line in Coconut source)
    "feBlend_",  #625 (line in Coconut source)
    "feColorMatrix_",  #626 (line in Coconut source)
    "feComponentTransfer_",  #627 (line in Coconut source)
    "feComposite_",  #628 (line in Coconut source)
    "feConvolveMatrix_",  #629 (line in Coconut source)
    "feDiffuseLighting_",  #630 (line in Coconut source)
    "feDisplacementMap_",  #631 (line in Coconut source)
    "feDistantLight_",  #632 (line in Coconut source)
    "feFlood_",  #633 (line in Coconut source)
    "feFuncA_",  #634 (line in Coconut source)
    "feFuncB_",  #635 (line in Coconut source)
    "feFuncG_",  #636 (line in Coconut source)
    "feFuncR_",  #637 (line in Coconut source)
    "feGaussianBlur_",  #638 (line in Coconut source)
    "feImage_",  #639 (line in Coconut source)
    "feMerge_",  #640 (line in Coconut source)
    "feMergeNode_",  #641 (line in Coconut source)
    "feMorphology_",  #642 (line in Coconut source)
    "feOffset_",  #643 (line in Coconut source)
    "fePointLight_",  #644 (line in Coconut source)
    "feSpecularLighting_",  #645 (line in Coconut source)
    "feSpotLight_",  #646 (line in Coconut source)
    "feTile_",  #647 (line in Coconut source)
    "feTurbulence_",  #648 (line in Coconut source)
    "filter_",  #649 (line in Coconut source)
    "font_",  #650 (line in Coconut source)
    "fontFace_",  #651 (line in Coconut source)
    "fontFaceFormat_",  #652 (line in Coconut source)
    "fontFaceName_",  #653 (line in Coconut source)
    "fontFaceSrc_",  #654 (line in Coconut source)
    "fontFaceUri_",  #655 (line in Coconut source)
    "foreignObject_",  #656 (line in Coconut source)
    "g_",  #657 (line in Coconut source)
    "glyph_",  #658 (line in Coconut source)
    "glyphRef_",  #659 (line in Coconut source)
    "hkern_",  #660 (line in Coconut source)
    "image_",  #661 (line in Coconut source)
    "line_",  #662 (line in Coconut source)
    "linearGradient_",  #663 (line in Coconut source)
    "marker_",  #664 (line in Coconut source)
    "mask_",  #665 (line in Coconut source)
    "metadata_",  #666 (line in Coconut source)
    "missingGlyph_",  #667 (line in Coconut source)
    "mpath_",  #668 (line in Coconut source)
    "path_",  #669 (line in Coconut source)
    "pattern_",  #670 (line in Coconut source)
    "polygon_",  #671 (line in Coconut source)
    "polyline_",  #672 (line in Coconut source)
    "radialGradient_",  #673 (line in Coconut source)
    "rect_",  #674 (line in Coconut source)
    "script_",  #675 (line in Coconut source)
    "set_",  #676 (line in Coconut source)
    "stop_",  #677 (line in Coconut source)
    "style_",  #678 (line in Coconut source)
    "svg_",  #679 (line in Coconut source)
    "switch_",  #680 (line in Coconut source)
    "symbol_",  #681 (line in Coconut source)
    "text_",  #682 (line in Coconut source)
    "textPath_",  #683 (line in Coconut source)
    "title_",  #684 (line in Coconut source)
    "tref_",  #685 (line in Coconut source)
    "tspan_",  #686 (line in Coconut source)
    "use_",  #687 (line in Coconut source)
    "view_",  #688 (line in Coconut source)
    "vkern_"]  #689 (line in Coconut source)
