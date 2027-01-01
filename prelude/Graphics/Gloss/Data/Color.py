#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e6128e1

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/Color.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.Color (the gloss package): colors, from 0 to 1 in red,
green, blue, and alpha.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)


def _clamped(x: float) -> float:  #10 (line in Coconut source)
    return min(max(x, 0.0), 1.0)  #10 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamped)  #10 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Color(_coconut.data_ops, _coconut.NamedTuple("Color", [("red", 'float'), ("green", 'float'), ("blue", 'float'), ("alpha", 'float')])):  #13 (line in Coconut source)
        pass  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_data_fields_Color = _coconut.NamedTuple("Color", [("red", 'float'), ("green", 'float'), ("blue", 'float'), ("alpha", 'float')])  #13 (line in Coconut source)
class Color(_coconut_data_fields_Color):  #13 (line in Coconut source)
    """
    data Color = RGBA Float Float Float Float
    -- made by makeColor, which keeps its parts between 0 and 1, and a number
    --  for + and the like, which don't
    """  #18 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue', 'alpha')  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        red: float  #13 (line in Coconut source)
        green: float  #13 (line in Coconut source)
        blue: float  #13 (line in Coconut source)
        alpha: float  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue, alpha,) = _coconut.data_field_getters(4)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @_coconut_tco  #20 (line in Coconut source)
    def __add__(self, other: Color) -> Color:  #20 (line in Coconut source)
        return _coconut_tail_call_of(_each)((_coconut.operator.add), self, other)  #20 (line in Coconut source)


    @_coconut_tco  #22 (line in Coconut source)
    def __sub__(self, other: Color) -> Color:  #22 (line in Coconut source)
        return _coconut_tail_call_of(_each)((_coconut_minus), self, other)  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Color:  #24 (line in Coconut source)
        return _coconut_tail_call_of(_each)((_coconut.operator.mul), self, other)  #24 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue', 'alpha'))  #24 (line in Coconut source)

def _each(op: _coconut.typing.Callable[[float, float], float], x: Color, y: Color) -> Color:  #27 (line in Coconut source)
    return Color(op(x.red, y.red), op(x.green, y.green), op(x.blue, y.blue), 1.0)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #27 (line in Coconut source)


def makeColor(r: float, g: float, b: float, a: float=1.0) -> Color:  #31 (line in Coconut source)
    """
    makeColor :: Float -> Float -> Float -> Float -> Color
    """  #34 (line in Coconut source)
    return Color(_clamped(r), _clamped(g), _clamped(b), _clamped(a))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeColor)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def makeColorI(r: int, g: int, b: int, a: int=255) -> Color:  #38 (line in Coconut source)
    """
    makeColorI :: Int -> Int -> Int -> Int -> Color
    -- from parts that go from 0 to 255
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(r / 255, g / 255, b / 255, a / 255)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeColorI)  #38 (line in Coconut source)


def rgbaOfColor(c: Color) -> (_coconut.typing.Tuple[float, float, float, float]):  #46 (line in Coconut source)
    """
    rgbaOfColor :: Color -> (Float, Float, Float, Float)
    """  #49 (line in Coconut source)
    return (c.red, c.green, c.blue, c.alpha)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rgbaOfColor)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def mixColors(m1: float, m2: float, c1: Color, c2: Color) -> Color:  #53 (line in Coconut source)
    """
    mixColors :: Float -> Float -> Color -> Color -> Color
    -- so much of one and so much of the other. They're mixed as light is, by
    --  their squares, or the result would be too dark
    """  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _coconut_where_mixed_0(x: float, y: float) -> float:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_math.sqrt)((m1 * x * x + m2 * y * y) / (m1 + m2))  #66 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_mixed_0, None, lambda: {"float": lambda: float})  #65 (line in Coconut source)


    return _coconut_tail_call_of(makeColor)(  #59 (line in Coconut source)
        _coconut_where_mixed_0(c1.red, c2.red),  #60 (line in Coconut source)
        _coconut_where_mixed_0(c1.green, c2.green),  #61 (line in Coconut source)
        _coconut_where_mixed_0(c1.blue, c2.blue),  #62 (line in Coconut source)
        (m1 * c1.alpha + m2 * c2.alpha) / (m1 + m2))  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixColors)  #53 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def addColors(c1: Color, c2: Color) -> Color:  #69 (line in Coconut source)
    """
    addColors :: Color -> Color -> Color
    -- added, and then made as bright as they can be
    """  #73 (line in Coconut source)
    _coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0 = c1.red + c2.red, c1.green + c2.green, c1.blue + c2.blue  #75 (line in Coconut source)
    _coconut_where_most_0 = max(_coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0) or 1.0  #76 (line in Coconut source)


    return _coconut_tail_call_of(makeColor)(_coconut_where_r_0 / _coconut_where_most_0, _coconut_where_g_0 / _coconut_where_most_0, _coconut_where_b_0 / _coconut_where_most_0, (c1.alpha + c2.alpha) / 2)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addColors)  #69 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _changed(func: _coconut.typing.Callable[[float], float], c: Color) -> Color:  #79 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(func(c.red), func(c.green), func(c.blue), c.alpha)  #80 (line in Coconut source)


#: dim :: Color -> Color
#: -- closer to black
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #79 (line in Coconut source)


dim: _coconut.typing.Callable[[Color], Color] = _coconut_partial(_changed, (_coconut_complex_partial(_coconut.operator.truediv, {1: 1.2}, 2, ())))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: bright :: Color -> Color
#: -- further from black
bright: _coconut.typing.Callable[[Color], Color] = _coconut_partial(_changed, (_coconut_complex_partial(_coconut.operator.mul, {1: 1.2}, 2, ())))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)

#: light :: Color -> Color
#: -- with white added
light: _coconut.typing.Callable[[Color], Color] = _coconut_partial(_changed, (_coconut_complex_partial(_coconut.operator.add, {1: 0.2}, 2, ())))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: dark :: Color -> Color
#: -- with black added
dark: _coconut.typing.Callable[[Color], Color] = _coconut_partial(_changed, (_coconut_complex_partial(_coconut_minus, {1: 0.2}, 2, ())))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def withRed(r: float, c: Color) -> Color:  #100 (line in Coconut source)
    """
    withRed :: Float -> Color -> Color
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(r, c.green, c.blue, c.alpha)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRed)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def withGreen(g: float, c: Color) -> Color:  #107 (line in Coconut source)
    """
    withGreen :: Float -> Color -> Color
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(c.red, g, c.blue, c.alpha)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withGreen)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def withBlue(b: float, c: Color) -> Color:  #114 (line in Coconut source)
    """
    withBlue :: Float -> Color -> Color
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(c.red, c.green, b, c.alpha)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBlue)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def withAlpha(a: float, c: Color) -> Color:  #121 (line in Coconut source)
    """
    withAlpha :: Float -> Color -> Color
    -- 0 is transparent
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(makeColor)(c.red, c.green, c.blue, a)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAlpha)  #121 (line in Coconut source)


def greyN(n: float) -> Color:  #129 (line in Coconut source)
    """
    greyN :: Float -> Color
    -- from 0, black, to 1, white
    """  #133 (line in Coconut source)
    return Color(n, n, n, 1.0)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(greyN)  #129 (line in Coconut source)


black, white = greyN(0.0), greyN(1.0)  #137 (line in Coconut source)

red, green, blue = (  #139 (line in Coconut source)
    Color(1.0, 0.0, 0.0, 1.0),  #140 (line in Coconut source)
    Color(0.0, 1.0, 0.0, 1.0),  #141 (line in Coconut source)
    Color(0.0, 0.0, 1.0, 1.0))  #142 (line in Coconut source)

yellow, cyan, magenta = (  #145 (line in Coconut source)
    addColors(red, green), addColors(green, blue), addColors(red, blue))  #146 (line in Coconut source)

rose, violet, azure = (  #149 (line in Coconut source)
    addColors(red, magenta), addColors(magenta, blue), addColors(blue, cyan))  #150 (line in Coconut source)

aquamarine, chartreuse, orange = (  #153 (line in Coconut source)
    addColors(cyan, green), addColors(green, yellow), addColors(yellow, red))  #154 (line in Coconut source)

__all__ = [  #157 (line in Coconut source)
    "Color",  #158 (line in Coconut source)
    "makeColor",  #159 (line in Coconut source)
    "makeColorI",  #160 (line in Coconut source)
    "rgbaOfColor",  #161 (line in Coconut source)
    "mixColors",  #162 (line in Coconut source)
    "addColors",  #163 (line in Coconut source)
    "dim",  #164 (line in Coconut source)
    "bright",  #165 (line in Coconut source)
    "light",  #166 (line in Coconut source)
    "dark",  #167 (line in Coconut source)
    "withRed",  #168 (line in Coconut source)
    "withGreen",  #169 (line in Coconut source)
    "withBlue",  #170 (line in Coconut source)
    "withAlpha",  #171 (line in Coconut source)
    "greyN",  #172 (line in Coconut source)
    "black",  #173 (line in Coconut source)
    "white",  #174 (line in Coconut source)
    "red",  #175 (line in Coconut source)
    "green",  #176 (line in Coconut source)
    "blue",  #177 (line in Coconut source)
    "yellow",  #178 (line in Coconut source)
    "cyan",  #179 (line in Coconut source)
    "magenta",  #180 (line in Coconut source)
    "rose",  #181 (line in Coconut source)
    "violet",  #182 (line in Coconut source)
    "azure",  #183 (line in Coconut source)
    "aquamarine",  #184 (line in Coconut source)
    "chartreuse",  #185 (line in Coconut source)
    "orange"]  #186 (line in Coconut source)
