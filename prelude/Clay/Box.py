#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeea0c208

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Box.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Box (from the clay package): boxes and their shadows.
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



from prelude.Clay.Border import Stroke  #5 (line in Coconut source)
from prelude.Clay.Color import Colored  #6 (line in Coconut source)
from prelude.Clay.Property import noCommas  #7 (line in Coconut source)
from prelude.Clay.Property import Value  #7 (line in Coconut source)
from prelude.Clay.Size import _length  #8 (line in Coconut source)
from prelude.Clay.Size import Length  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import _prefixed  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #9 (line in Coconut source)


class BoxType(Value):  #12 (line in Coconut source)
    """
    newtype BoxType = BoxType Value
    -- it can be inherit too
    """  #16 (line in Coconut source)


#: paddingBox, borderBox, contentBox :: BoxType
paddingBox: BoxType = BoxType("padding-box")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
borderBox: BoxType = BoxType("border-box")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
contentBox: BoxType = BoxType("content-box")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)

#: boxSizing :: BoxType -> Css
boxSizing: _coconut.typing.Callable[[BoxType], Css] = _coconut_partial(_prefixed, "box-sizing")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


class BoxShadow(Value):  #28 (line in Coconut source)
    """
    newtype BoxShadow = BoxShadow Value
    -- it can be inherit, initial, unset, none too
    """  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def boxShadow_(x: Length, y: Length, w: Length, c: Colored) -> Css:  #35 (line in Coconut source)
    """
    boxShadow' :: Size a -> Size a -> Size a -> Color -> Css
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("box-shadow", _length(x), _length(y), _length(w), c)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxShadow_)  #35 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def boxShadowWithSpread(  #42 (line in Coconut source)
    x: Length,  #43 (line in Coconut source)
    y: Length,  #44 (line in Coconut source)
    blurRadius: Length,  #45 (line in Coconut source)
    spreadRadius: Length,  #46 (line in Coconut source)
    color: Colored  #47 (line in Coconut source)
    ) -> Css:  #48 (line in Coconut source)
    """
    boxShadowWithSpread :: Size a -> Size a -> Size a -> Size a -> Color -> Css
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)(  #52 (line in Coconut source)
        "box-shadow",  #53 (line in Coconut source)
        _length(x),  #54 (line in Coconut source)
        _length(y),  #55 (line in Coconut source)
        _length(blurRadius),  #56 (line in Coconut source)
        _length(spreadRadius),  #57 (line in Coconut source)
        color)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxShadowWithSpread)  #42 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def insetBoxShadow(x: Stroke, y: Length, w: Length, c: Length, z: Colored) -> Css:  #62 (line in Coconut source)
    """
    insetBoxShadow :: Stroke -> Size a -> Size a -> Size a -> Color -> Css
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("box-shadow", x, _length(y), _length(w), _length(c), z)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insetBoxShadow)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def boxShadow(*shadows: BoxShadow) -> Css:  #69 (line in Coconut source)
    """
    boxShadow :: NonEmpty BoxShadow -> Css
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("box-shadow", list(shadows))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxShadow)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def shadow(x: Length, y: Length) -> BoxShadow:  #76 (line in Coconut source)
    """
    shadow :: Size a -> Size a -> BoxShadow
    -- how far to the right and down it is
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_shadow)(x, y)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shadow)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def shadowWithBlur(x: Length, y: Length, blur: Length) -> BoxShadow:  #84 (line in Coconut source)
    """
    shadowWithBlur :: Size a -> Size a -> Size a -> BoxShadow
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_shadow)(x, y, blur)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shadowWithBlur)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def shadowWithSpread(x: Length, y: Length, blur: Length, spread: Length) -> BoxShadow:  #91 (line in Coconut source)
    """
    shadowWithSpread :: Size a -> Size a -> Size a -> Size a -> BoxShadow
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_shadow)(x, y, blur, spread)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shadowWithSpread)  #91 (line in Coconut source)


def _shadow(*sizes: Length) -> BoxShadow:  #98 (line in Coconut source)
    return BoxShadow(noCommas(map(_length, sizes)).unValue)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shadow)  #98 (line in Coconut source)


def bsInset(shadow: BoxShadow) -> BoxShadow:  #102 (line in Coconut source)
    """
    bsInset :: BoxShadow -> BoxShadow
    -- inside of the box
    """  #106 (line in Coconut source)
    return BoxShadow(noCommas(("inset", shadow)).unValue)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsInset)  #102 (line in Coconut source)


def bsColor(c: Colored, shadow: BoxShadow) -> BoxShadow:  #110 (line in Coconut source)
    """
    bsColor :: Color -> BoxShadow -> BoxShadow
    """  #113 (line in Coconut source)
    return BoxShadow(noCommas((shadow, c)).unValue)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsColor)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def boxShadows(shadows: _coconut.typing.Sequence[(_coconut.typing.Tuple[Length, Length, Length, Colored])]) -> Css:  #117 (line in Coconut source)
    """
    boxShadows :: [(Size a, Size a, Size a, Color)] -> Css
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(boxShadow)(*(bsColor(c, _shadow(x, y, blur)) for x, y, blur, c in shadows))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxShadows)  #117 (line in Coconut source)


__all__ = [  #124 (line in Coconut source)
    "paddingBox",  #125 (line in Coconut source)
    "borderBox",  #126 (line in Coconut source)
    "contentBox",  #127 (line in Coconut source)
    "boxSizing",  #128 (line in Coconut source)
    "BoxType",  #129 (line in Coconut source)
    "BoxShadow",  #130 (line in Coconut source)
    "boxShadow_",  #131 (line in Coconut source)
    "boxShadowWithSpread",  #132 (line in Coconut source)
    "insetBoxShadow",  #133 (line in Coconut source)
    "boxShadow",  #134 (line in Coconut source)
    "shadow",  #135 (line in Coconut source)
    "shadowWithBlur",  #136 (line in Coconut source)
    "shadowWithSpread",  #137 (line in Coconut source)
    "bsInset",  #138 (line in Coconut source)
    "bsColor",  #139 (line in Coconut source)
    "boxShadows"]  #140 (line in Coconut source)
