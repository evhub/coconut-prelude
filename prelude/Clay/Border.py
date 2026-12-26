#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf63352a7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Border.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Border (from the clay package): borders and outlines.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from prelude.Clay.Color import Colored  #5 (line in Coconut source)
from prelude.Clay.Display import Visibility  #6 (line in Coconut source)
from prelude.Clay.Property import Value  #7 (line in Coconut source)
from prelude.Clay.Size import _length  #8 (line in Coconut source)
from prelude.Clay.Size import Length  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #9 (line in Coconut source)


class Stroke(Value):  #12 (line in Coconut source)
    """
    newtype Stroke = Stroke Value
    -- it can be inherit, auto, none too
    """  #16 (line in Coconut source)


#: solid, dotted, dashed, double, wavy, groove, ridge, inset, outset :: Stroke
solid: Stroke = Stroke("solid")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
dotted: Stroke = Stroke("dotted")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
dashed: Stroke = Stroke("dashed")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
double: Stroke = Stroke("double")  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
wavy: Stroke = Stroke("wavy")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
groove: Stroke = Stroke("groove")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
ridge: Stroke = Stroke("ridge")  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
inset: Stroke = Stroke("inset")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
outset: Stroke = Stroke("outset")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def border(a: Length, b: Stroke, c: Colored) -> Css:  #31 (line in Coconut source)
    """
    border :: Size LengthUnit -> Stroke -> Color -> Css
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(key)("border", _length(a), b, c)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(border)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def borderTop(a: Length, b: Stroke, c: Colored) -> Css:  #38 (line in Coconut source)
    """
    borderTop :: Size LengthUnit -> Stroke -> Color -> Css
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-top", _length(a), b, c)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderTop)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def borderLeft(a: Length, b: Stroke, c: Colored) -> Css:  #45 (line in Coconut source)
    """
    borderLeft :: Size LengthUnit -> Stroke -> Color -> Css
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-left", _length(a), b, c)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderLeft)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def borderBottom(a: Length, b: Stroke, c: Colored) -> Css:  #52 (line in Coconut source)
    """
    borderBottom :: Size LengthUnit -> Stroke -> Color -> Css
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-bottom", _length(a), b, c)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderBottom)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def borderRight(a: Length, b: Stroke, c: Colored) -> Css:  #59 (line in Coconut source)
    """
    borderRight :: Size LengthUnit -> Stroke -> Color -> Css
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-right", _length(a), b, c)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderRight)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def borderColor4(a: Colored, b: Colored, c: Colored, d: Colored) -> Css:  #66 (line in Coconut source)
    """
    borderColor4 :: Color -> Color -> Color -> Color -> Css
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-color", a, b, c, d)  #70 (line in Coconut source)


#: borderColor, borderLeftColor, borderRightColor, borderTopColor, borderBottomColor ::
#:     Color -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderColor4)  #66 (line in Coconut source)


borderColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "border-color")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
borderLeftColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "border-left-color")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
borderRightColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "border-right-color")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
borderTopColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "border-top-color")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
borderBottomColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "border-bottom-color")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def borderStyle4(a: Stroke, b: Stroke, c: Stroke, d: Stroke) -> Css:  #82 (line in Coconut source)
    """
    borderStyle4 :: Stroke -> Stroke -> Stroke -> Stroke -> Css
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-style", a, b, c, d)  #86 (line in Coconut source)


#: borderStyle, borderLeftStyle, borderRightStyle, borderTopStyle, borderBottomStyle ::
#:     Stroke -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderStyle4)  #82 (line in Coconut source)


borderStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "border-style")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
borderLeftStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "border-left-style")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
borderRightStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "border-right-style")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
borderTopStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "border-top-style")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
borderBottomStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "border-bottom-style")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def borderWidth4(a: Length, b: Length, c: Length, d: Length) -> Css:  #98 (line in Coconut source)
    """
    borderWidth4 :: Size LengthUnit -> Size LengthUnit -> Size LengthUnit -> Size LengthUnit -> Css
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-width", _length(a), _length(b), _length(c), _length(d))  #102 (line in Coconut source)


#: borderWidth, borderLeftWidth, borderRightWidth, borderTopWidth, borderBottomWidth ::
#:     Size LengthUnit -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderWidth4)  #98 (line in Coconut source)


borderWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "border-width"), 0, False))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
borderLeftWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "border-left-width"), 0, False))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
borderRightWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "border-right-width"), 0, False))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
borderTopWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "border-top-width"), 0, False))  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
borderBottomWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "border-bottom-width"), 0, False))  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def outline(a: Stroke, b: Length, c: Colored) -> Css:  #114 (line in Coconut source)
    """
    outline :: Stroke -> Size LengthUnit -> Color -> Css
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline", a, _length(b), c)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outline)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def outlineTop(a: Stroke, b: Length, c: Colored) -> Css:  #121 (line in Coconut source)
    """
    outlineTop :: Stroke -> Size LengthUnit -> Color -> Css
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-top", a, _length(b), c)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineTop)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def outlineLeft(a: Stroke, b: Length, c: Colored) -> Css:  #128 (line in Coconut source)
    """
    outlineLeft :: Stroke -> Size LengthUnit -> Color -> Css
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-left", a, _length(b), c)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineLeft)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def outlineBottom(a: Stroke, b: Length, c: Colored) -> Css:  #135 (line in Coconut source)
    """
    outlineBottom :: Stroke -> Size LengthUnit -> Color -> Css
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-bottom", a, _length(b), c)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineBottom)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def outlineRight(a: Stroke, b: Length, c: Colored) -> Css:  #142 (line in Coconut source)
    """
    outlineRight :: Stroke -> Size LengthUnit -> Color -> Css
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-right", a, _length(b), c)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineRight)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def outlineColor4(a: Colored, b: Colored, c: Colored, d: Colored) -> Css:  #149 (line in Coconut source)
    """
    outlineColor4 :: Color -> Color -> Color -> Color -> Css
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-color", a, b, c, d)  #153 (line in Coconut source)


#: outlineColor, outlineLeftColor, outlineRightColor, outlineTopColor,
#:     outlineBottomColor :: Color -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineColor4)  #149 (line in Coconut source)


outlineColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "outline-color")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)
outlineLeftColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "outline-left-color")  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
outlineRightColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "outline-right-color")  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
outlineTopColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "outline-top-color")  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
outlineBottomColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "outline-bottom-color")  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def outlineStyle4(a: Stroke, b: Stroke, c: Stroke, d: Stroke) -> Css:  #165 (line in Coconut source)
    """
    outlineStyle4 :: Stroke -> Stroke -> Stroke -> Stroke -> Css
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-style", a, b, c, d)  #169 (line in Coconut source)


#: outlineStyle, outlineLeftStyle, outlineRightStyle, outlineTopStyle,
#:     outlineBottomStyle :: Stroke -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineStyle4)  #165 (line in Coconut source)


outlineStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "outline-style")  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)
outlineLeftStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "outline-left-style")  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
outlineRightStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "outline-right-style")  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)
outlineTopStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "outline-top-style")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)
outlineBottomStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "outline-bottom-style")  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def outlineWidth4(a: Length, b: Length, c: Length, d: Length) -> Css:  #181 (line in Coconut source)
    """
    outlineWidth4 :: Size LengthUnit -> Size LengthUnit -> Size LengthUnit -> Size LengthUnit -> Css
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(key)("outline-width", _length(a), _length(b), _length(c), _length(d))  #185 (line in Coconut source)


#: outlineWidth, outlineLeftWidth, outlineRightWidth, outlineTopWidth,
#:     outlineBottomWidth :: Size LengthUnit -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlineWidth4)  #181 (line in Coconut source)


outlineWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-width"), 0, False))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
outlineLeftWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-left-width"), 0, False))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
outlineRightWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-right-width"), 0, False))  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)
outlineTopWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-top-width"), 0, False))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
outlineBottomWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-bottom-width"), 0, False))  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: outlineOffset :: Size LengthUnit -> Css
outlineOffset: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "outline-offset"), 0, False))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def borderRadius(a: Length, b: Length, c: Length, d: Length) -> Css:  #200 (line in Coconut source)
    """
    borderRadius :: Size a -> Size a -> Size a -> Size a -> Css
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-radius", _length(a), _length(b), _length(c), _length(d))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderRadius)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def borderTopLeftRadius(a: Length, b: Length) -> Css:  #207 (line in Coconut source)
    """
    borderTopLeftRadius :: Size a -> Size a -> Css
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-top-left-radius", _length(a), _length(b))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderTopLeftRadius)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def borderTopRightRadius(a: Length, b: Length) -> Css:  #214 (line in Coconut source)
    """
    borderTopRightRadius :: Size a -> Size a -> Css
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-top-right-radius", _length(a), _length(b))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderTopRightRadius)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def borderBottomLeftRadius(a: Length, b: Length) -> Css:  #221 (line in Coconut source)
    """
    borderBottomLeftRadius :: Size a -> Size a -> Css
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-bottom-left-radius", _length(a), _length(b))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderBottomLeftRadius)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def borderBottomRightRadius(a: Length, b: Length) -> Css:  #228 (line in Coconut source)
    """
    borderBottomRightRadius :: Size a -> Size a -> Css
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-bottom-right-radius", _length(a), _length(b))  #232 (line in Coconut source)


#: borderCollapse :: Visibility -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderBottomRightRadius)  #228 (line in Coconut source)


borderCollapse: _coconut.typing.Callable[[Visibility], Css] = _coconut_partial(key, "border-collapse")  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def borderSpacing(a: Length) -> Css:  #239 (line in Coconut source)
    """
    borderSpacing :: Size a -> Css
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-spacing", _length(a))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderSpacing)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def borderSpacing2(a: Length, b: Length) -> Css:  #246 (line in Coconut source)
    """
    borderSpacing2 :: Size a -> Size a -> Css
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(key)("border-spacing", _length(a), _length(b))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderSpacing2)  #246 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "solid",  #254 (line in Coconut source)
    "dotted",  #255 (line in Coconut source)
    "dashed",  #256 (line in Coconut source)
    "double",  #257 (line in Coconut source)
    "wavy",  #258 (line in Coconut source)
    "groove",  #259 (line in Coconut source)
    "ridge",  #260 (line in Coconut source)
    "inset",  #261 (line in Coconut source)
    "outset",  #262 (line in Coconut source)
    "borderColor",  #263 (line in Coconut source)
    "borderLeftColor",  #264 (line in Coconut source)
    "borderRightColor",  #265 (line in Coconut source)
    "borderTopColor",  #266 (line in Coconut source)
    "borderBottomColor",  #267 (line in Coconut source)
    "borderStyle",  #268 (line in Coconut source)
    "borderLeftStyle",  #269 (line in Coconut source)
    "borderRightStyle",  #270 (line in Coconut source)
    "borderTopStyle",  #271 (line in Coconut source)
    "borderBottomStyle",  #272 (line in Coconut source)
    "borderWidth",  #273 (line in Coconut source)
    "borderLeftWidth",  #274 (line in Coconut source)
    "borderRightWidth",  #275 (line in Coconut source)
    "borderTopWidth",  #276 (line in Coconut source)
    "borderBottomWidth",  #277 (line in Coconut source)
    "outlineColor",  #278 (line in Coconut source)
    "outlineLeftColor",  #279 (line in Coconut source)
    "outlineRightColor",  #280 (line in Coconut source)
    "outlineTopColor",  #281 (line in Coconut source)
    "outlineBottomColor",  #282 (line in Coconut source)
    "outlineStyle",  #283 (line in Coconut source)
    "outlineLeftStyle",  #284 (line in Coconut source)
    "outlineRightStyle",  #285 (line in Coconut source)
    "outlineTopStyle",  #286 (line in Coconut source)
    "outlineBottomStyle",  #287 (line in Coconut source)
    "outlineWidth",  #288 (line in Coconut source)
    "outlineLeftWidth",  #289 (line in Coconut source)
    "outlineRightWidth",  #290 (line in Coconut source)
    "outlineTopWidth",  #291 (line in Coconut source)
    "outlineBottomWidth",  #292 (line in Coconut source)
    "outlineOffset",  #293 (line in Coconut source)
    "borderCollapse",  #294 (line in Coconut source)
    "Stroke",  #295 (line in Coconut source)
    "border",  #296 (line in Coconut source)
    "borderTop",  #297 (line in Coconut source)
    "borderLeft",  #298 (line in Coconut source)
    "borderBottom",  #299 (line in Coconut source)
    "borderRight",  #300 (line in Coconut source)
    "borderColor4",  #301 (line in Coconut source)
    "borderStyle4",  #302 (line in Coconut source)
    "borderWidth4",  #303 (line in Coconut source)
    "outline",  #304 (line in Coconut source)
    "outlineTop",  #305 (line in Coconut source)
    "outlineLeft",  #306 (line in Coconut source)
    "outlineBottom",  #307 (line in Coconut source)
    "outlineRight",  #308 (line in Coconut source)
    "outlineColor4",  #309 (line in Coconut source)
    "outlineStyle4",  #310 (line in Coconut source)
    "outlineWidth4",  #311 (line in Coconut source)
    "borderRadius",  #312 (line in Coconut source)
    "borderTopLeftRadius",  #313 (line in Coconut source)
    "borderTopRightRadius",  #314 (line in Coconut source)
    "borderBottomLeftRadius",  #315 (line in Coconut source)
    "borderBottomRightRadius",  #316 (line in Coconut source)
    "borderSpacing",  #317 (line in Coconut source)
    "borderSpacing2"]  #318 (line in Coconut source)
