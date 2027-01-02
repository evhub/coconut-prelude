#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a5bb072

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Color.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Color: the sixteen colors of a terminal, and any others, which a terminal
shows as the one that's nearest.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import string  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)


@deriving(Read)  #13 (line in Coconut source)
class Color(_coconut.NamedTuple("Color", [("red", 'int'), ("green", 'int'), ("blue", 'int')])):  #14 (line in Coconut source)
    """
    data Color = Color Word8 Word8 Word8
    """  #17 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        red: int  #14 (line in Coconut source)
        green: int  #14 (line in Coconut source)
        blue: int  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #14 (line in Coconut source)

Black = Color(0x2C, 0x3E, 0x50)  #20 (line in Coconut source)
Red = Color(0xC0, 0x39, 0x2B)  #21 (line in Coconut source)
Green = Color(0x27, 0xAE, 0x60)  #22 (line in Coconut source)
Yellow = Color(0xF3, 0x9C, 0x12)  #23 (line in Coconut source)
Blue = Color(0x29, 0x80, 0xB9)  #24 (line in Coconut source)
Magenta = Color(0x8E, 0x44, 0xAD)  #25 (line in Coconut source)
Cyan = Color(0x16, 0xA0, 0x85)  #26 (line in Coconut source)
White = Color(0xEC, 0xF0, 0xF1)  #27 (line in Coconut source)
BrightBlack = Color(0x7F, 0x8C, 0x8D)  #28 (line in Coconut source)
BrightRed = Color(0xE7, 0x4C, 0x3C)  #29 (line in Coconut source)
BrightGreen = Color(0x2E, 0xCC, 0x71)  #30 (line in Coconut source)
BrightYellow = Color(0xF1, 0xC4, 0x0F)  #31 (line in Coconut source)
BrightBlue = Color(0x34, 0x98, 0xDB)  #32 (line in Coconut source)
BrightMagenta = Color(0x9B, 0x59, 0xB6)  #33 (line in Coconut source)
BrightCyan = Color(0x1A, 0xBC, 0x9C)  #34 (line in Coconut source)
BrightWhite = Color(0xBD, 0xC3, 0xC7)  #35 (line in Coconut source)
Default = Color(0x55, 0x55, 0x55)  #36 (line in Coconut source)

_NORMAL = (Black, Red, Green, Yellow, Blue, Magenta, Cyan, White)  #38 (line in Coconut source)
_BRIGHT = (  #39 (line in Coconut source)
    BrightBlack,  #40 (line in Coconut source)
    BrightRed,  #41 (line in Coconut source)
    BrightGreen,  #42 (line in Coconut source)
    BrightYellow,  #43 (line in Coconut source)
    BrightBlue,  #44 (line in Coconut source)
    BrightMagenta,  #45 (line in Coconut source)
    BrightCyan,  #46 (line in Coconut source)
    BrightWhite)  #47 (line in Coconut source)
_CODES = _coconut_frozendict({**dict(zip(_NORMAL, range(30, 38))),  #49 (line in Coconut source)
    **dict(zip(_BRIGHT, range(90, 98))),  #51 (line in Coconut source)
    Default: 39})  #52 (line in Coconut source)

# what terminals usually show for each
_SHOWN: T.Mapping[Color, (_coconut.typing.Tuple[int, int, int])] = _coconut_frozendict({Black: (0, 0, 0),  #56 (line in Coconut source)
    Red: (170, 0, 0),  #58 (line in Coconut source)
    Green: (0, 170, 0),  #59 (line in Coconut source)
    Yellow: (170, 85, 0),  #60 (line in Coconut source)
    Blue: (0, 0, 170),  #61 (line in Coconut source)
    Magenta: (170, 0, 170),  #62 (line in Coconut source)
    Cyan: (0, 170, 170),  #63 (line in Coconut source)
    White: (170, 170, 170),  #64 (line in Coconut source)
    BrightBlack: (85, 85, 85),  #65 (line in Coconut source)
    BrightRed: (255, 85, 85),  #66 (line in Coconut source)
    BrightGreen: (85, 255, 85),  #67 (line in Coconut source)
    BrightYellow: (255, 255, 85),  #68 (line in Coconut source)
    BrightBlue: (85, 85, 255),  #69 (line in Coconut source)
    BrightMagenta: (255, 85, 255),  #70 (line in Coconut source)
    BrightCyan: (85, 255, 255),  #71 (line in Coconut source)
    BrightWhite: (255, 255, 255)})  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


def ansiCode(color: Color) -> int:  #76 (line in Coconut source)
    """
    ansiCode :: Color -> Int
    -- the number that sets it as a terminal's foreground color
    """  #80 (line in Coconut source)
    return (_CODES[nearestColor(color)] if (__coconut_none_coalesce_0__ := _CODES.get(color)) is None else __coconut_none_coalesce_0__)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ansiCode)  #76 (line in Coconut source)


def nearestColor(color: Color) -> Color:  #84 (line in Coconut source)
    """The terminal's color that looks most like one."""  #85 (line in Coconut source)
    return min(_SHOWN, key=lambda c: sum(((a - b)**2 for a, b in zip(_SHOWN[c], color))))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearestColor)  #84 (line in Coconut source)


def ansiOn(color: Color) -> str:  #89 (line in Coconut source)
    """
    ansiOn :: Color -> Text
    """  #92 (line in Coconut source)
    return f"\x1b[{ansiCode(color)}m"  #93 (line in Coconut source)


#: ansiOff :: Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ansiOn)  #89 (line in Coconut source)


ansiOff = "\x1b[0m"  #97 (line in Coconut source)


def paint(color: Color, char: str) -> str:  #100 (line in Coconut source)
    """
    paint :: Color -> Char -> Text
    """  #103 (line in Coconut source)
    return " " if char == " " else ansiOn(color) + char + ansiOff  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paint)  #100 (line in Coconut source)


def colorHex(color: Color) -> str:  #107 (line in Coconut source)
    """
    colorHex :: Color -> Text
    -- such as "#3498db"
    """  #111 (line in Coconut source)
    return "#" + "".join([f"{c:02x}" for c in color])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorHex)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def parseHex(text: str) -> Maybe[Color]:  #115 (line in Coconut source)
    """
    parseHex :: Text -> Maybe Color
    """  #118 (line in Coconut source)
    _coconut_where_digits_0 = text.lstrip("#")  #124 (line in Coconut source)


    #: paletteColors :: [Color]
    #: -- for series, one after the other
    if len(_coconut_where_digits_0) == 6 and all((c in string.hexdigits for c in _coconut_where_digits_0)):  #121 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Color(*(int(_coconut_where_digits_0[i:i + 2], 16) for i in (0, 2, 4))))  #120 (line in Coconut source)
    return nothing  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHex)  #115 (line in Coconut source)


paletteColors: _coconut.typing.Sequence[Color] = (  #129 (line in Coconut source)
    BrightBlue,  #130 (line in Coconut source)
    BrightMagenta,  #131 (line in Coconut source)
    BrightCyan,  #132 (line in Coconut source)
    BrightGreen,  #133 (line in Coconut source)
    BrightYellow,  #134 (line in Coconut source)
    BrightRed,  #135 (line in Coconut source)
    BrightWhite,  #136 (line in Coconut source)
    BrightBlack)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

#: pieColors :: [Color]
pieColors: _coconut.typing.Sequence[Color] = (  #141 (line in Coconut source)
    BrightRed,  #142 (line in Coconut source)
    BrightGreen,  #143 (line in Coconut source)
    BrightYellow,  #144 (line in Coconut source)
    BrightBlue,  #145 (line in Coconut source)
    BrightMagenta,  #146 (line in Coconut source)
    BrightCyan,  #147 (line in Coconut source)
    BrightWhite,  #148 (line in Coconut source)
    BrightBlack)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "ansiCode",  #154 (line in Coconut source)
    "ansiOff",  #155 (line in Coconut source)
    "ansiOn",  #156 (line in Coconut source)
    "Black",  #157 (line in Coconut source)
    "Blue",  #158 (line in Coconut source)
    "BrightBlack",  #159 (line in Coconut source)
    "BrightBlue",  #160 (line in Coconut source)
    "BrightCyan",  #161 (line in Coconut source)
    "BrightGreen",  #162 (line in Coconut source)
    "BrightMagenta",  #163 (line in Coconut source)
    "BrightRed",  #164 (line in Coconut source)
    "BrightWhite",  #165 (line in Coconut source)
    "BrightYellow",  #166 (line in Coconut source)
    "Color",  #167 (line in Coconut source)
    "colorHex",  #168 (line in Coconut source)
    "Cyan",  #169 (line in Coconut source)
    "Default",  #170 (line in Coconut source)
    "Green",  #171 (line in Coconut source)
    "Magenta",  #172 (line in Coconut source)
    "nearestColor",  #173 (line in Coconut source)
    "paint",  #174 (line in Coconut source)
    "paletteColors",  #175 (line in Coconut source)
    "parseHex",  #176 (line in Coconut source)
    "pieColors",  #177 (line in Coconut source)
    "Red",  #178 (line in Coconut source)
    "White",  #179 (line in Coconut source)
    "Yellow"]  #180 (line in Coconut source)
