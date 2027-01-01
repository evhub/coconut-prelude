#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xefaf2b79

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../../prelude-source/Data/GraphViz/Attributes/Colors/SVG.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Attributes.Colors.SVG: the colors that SVG has names for, such as
Red and LightSteelBlue. The type of these names is SVGName, since SVGColor(Red)
is a Color. Many of these have the same names as X11's but not the same colors, so import
this module qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.Data.Colour import Colour  #11 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #12 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #13 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import stringValue  #13 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #14 (line in Coconut source)
from prelude.Data.GraphViz.Printing import text  #14 (line in Coconut source)


@deriving(Ord)  #17 (line in Coconut source)
class SVGName(_coconut.NamedTuple("SVGName", [("position", 'int'), ("name", 'str'), ("rgb", 'int')])):  #18 (line in Coconut source)
    """
    data SVGColor = AliceBlue | AntiqueWhite | ...
    -- an Enum, and Bounded
    """  #22 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('position', 'name', 'rgb')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        position: int  #18 (line in Coconut source)
        name: str  #18 (line in Coconut source)
        rgb: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (position, name, rgb,) = _coconut.data_field_getters(3)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    def __repr__(self) -> str:  #24 (line in Coconut source)
        return self.name  #24 (line in Coconut source)


    def __show__(self) -> str:  #26 (line in Coconut source)
        return self.name  #26 (line in Coconut source)


    def __fromEnum__(self) -> int:  #28 (line in Coconut source)
        return self.position  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    def __toEnum__(n: int) -> SVGName:  #31 (line in Coconut source)
        return svgNames[n]  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __minBound__() -> SVGName:  #34 (line in Coconut source)
        return svgNames[0]  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __maxBound__() -> SVGName:  #37 (line in Coconut source)
        return svgNames[-1]  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #39 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.name.lower())  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __parseUnqt__() -> Parse[SVGName]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_parse_name)()  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('position', 'name', 'rgb'))  #42 (line in Coconut source)

AliceBlue = SVGName(0, "AliceBlue", 0xF0F8FF)  #45 (line in Coconut source)
AntiqueWhite = SVGName(1, "AntiqueWhite", 0xFAEBD7)  #46 (line in Coconut source)
Aqua = SVGName(2, "Aqua", 0x00FFFF)  #47 (line in Coconut source)
Aquamarine = SVGName(3, "Aquamarine", 0x7FFFD4)  #48 (line in Coconut source)
Azure = SVGName(4, "Azure", 0xF0FFFF)  #49 (line in Coconut source)
Beige = SVGName(5, "Beige", 0xF5F5DC)  #50 (line in Coconut source)
Bisque = SVGName(6, "Bisque", 0xFFE4C4)  #51 (line in Coconut source)
Black = SVGName(7, "Black", 0x000000)  #52 (line in Coconut source)
BlanchedAlmond = SVGName(8, "BlanchedAlmond", 0xFFEBCD)  #53 (line in Coconut source)
Blue = SVGName(9, "Blue", 0x0000FF)  #54 (line in Coconut source)
BlueViolet = SVGName(10, "BlueViolet", 0x8A2BE2)  #55 (line in Coconut source)
Brown = SVGName(11, "Brown", 0xA52A2A)  #56 (line in Coconut source)
Burlywood = SVGName(12, "Burlywood", 0xDEB887)  #57 (line in Coconut source)
CadetBlue = SVGName(13, "CadetBlue", 0x5F9EA0)  #58 (line in Coconut source)
Chartreuse = SVGName(14, "Chartreuse", 0x7FFF00)  #59 (line in Coconut source)
Chocolate = SVGName(15, "Chocolate", 0xD2691E)  #60 (line in Coconut source)
Coral = SVGName(16, "Coral", 0xFF7F50)  #61 (line in Coconut source)
CornflowerBlue = SVGName(17, "CornflowerBlue", 0x6495ED)  #62 (line in Coconut source)
Cornsilk = SVGName(18, "Cornsilk", 0xFFF8DC)  #63 (line in Coconut source)
Crimson = SVGName(19, "Crimson", 0xDC143C)  #64 (line in Coconut source)
Cyan = SVGName(20, "Cyan", 0x00FFFF)  #65 (line in Coconut source)
DarkBlue = SVGName(21, "DarkBlue", 0x00008B)  #66 (line in Coconut source)
DarkCyan = SVGName(22, "DarkCyan", 0x008B8B)  #67 (line in Coconut source)
DarkGoldenrod = SVGName(23, "DarkGoldenrod", 0xB8860B)  #68 (line in Coconut source)
DarkGray = SVGName(24, "DarkGray", 0xA9A9A9)  #69 (line in Coconut source)
DarkGreen = SVGName(25, "DarkGreen", 0x006400)  #70 (line in Coconut source)
DarkKhaki = SVGName(26, "DarkKhaki", 0xBDB76B)  #71 (line in Coconut source)
DarkMagenta = SVGName(27, "DarkMagenta", 0x8B008B)  #72 (line in Coconut source)
DarkOliveGreen = SVGName(28, "DarkOliveGreen", 0x556B2F)  #73 (line in Coconut source)
DarkOrange = SVGName(29, "DarkOrange", 0xFF8C00)  #74 (line in Coconut source)
DarkOrchid = SVGName(30, "DarkOrchid", 0x9932CC)  #75 (line in Coconut source)
DarkRed = SVGName(31, "DarkRed", 0x8B0000)  #76 (line in Coconut source)
DarkSalmon = SVGName(32, "DarkSalmon", 0xE9967A)  #77 (line in Coconut source)
DarkSeaGreen = SVGName(33, "DarkSeaGreen", 0x8FBC8F)  #78 (line in Coconut source)
DarkSlateBlue = SVGName(34, "DarkSlateBlue", 0x483D8B)  #79 (line in Coconut source)
DarkSlateGray = SVGName(35, "DarkSlateGray", 0x2F4F4F)  #80 (line in Coconut source)
DarkTurquoise = SVGName(36, "DarkTurquoise", 0x00CED1)  #81 (line in Coconut source)
DarkViolet = SVGName(37, "DarkViolet", 0x9400D3)  #82 (line in Coconut source)
DeepPink = SVGName(38, "DeepPink", 0xFF1493)  #83 (line in Coconut source)
DeepSkyBlue = SVGName(39, "DeepSkyBlue", 0x00BFFF)  #84 (line in Coconut source)
DimGray = SVGName(40, "DimGray", 0x696969)  #85 (line in Coconut source)
DodgerBlue = SVGName(41, "DodgerBlue", 0x1E90FF)  #86 (line in Coconut source)
Firebrick = SVGName(42, "Firebrick", 0xB22222)  #87 (line in Coconut source)
FloralWhite = SVGName(43, "FloralWhite", 0xFFFAF0)  #88 (line in Coconut source)
ForestGreen = SVGName(44, "ForestGreen", 0x228B22)  #89 (line in Coconut source)
Fuchsia = SVGName(45, "Fuchsia", 0xFF00FF)  #90 (line in Coconut source)
Gainsboro = SVGName(46, "Gainsboro", 0xDCDCDC)  #91 (line in Coconut source)
GhostWhite = SVGName(47, "GhostWhite", 0xF8F8FF)  #92 (line in Coconut source)
Gold = SVGName(48, "Gold", 0xFFD700)  #93 (line in Coconut source)
Goldenrod = SVGName(49, "Goldenrod", 0xDAA520)  #94 (line in Coconut source)
Gray = SVGName(50, "Gray", 0x808080)  #95 (line in Coconut source)
Green = SVGName(51, "Green", 0x008000)  #96 (line in Coconut source)
GreenYellow = SVGName(52, "GreenYellow", 0xADFF2F)  #97 (line in Coconut source)
Honeydew = SVGName(53, "Honeydew", 0xF0FFF0)  #98 (line in Coconut source)
HotPink = SVGName(54, "HotPink", 0xFF69B4)  #99 (line in Coconut source)
IndianRed = SVGName(55, "IndianRed", 0xCD5C5C)  #100 (line in Coconut source)
Indigo = SVGName(56, "Indigo", 0x4B0082)  #101 (line in Coconut source)
Ivory = SVGName(57, "Ivory", 0xFFFFF0)  #102 (line in Coconut source)
Khaki = SVGName(58, "Khaki", 0xF0E68C)  #103 (line in Coconut source)
Lavender = SVGName(59, "Lavender", 0xE6E6FA)  #104 (line in Coconut source)
LavenderBlush = SVGName(60, "LavenderBlush", 0xFFF0F5)  #105 (line in Coconut source)
LawnGreen = SVGName(61, "LawnGreen", 0x7CFC00)  #106 (line in Coconut source)
LemonChiffon = SVGName(62, "LemonChiffon", 0xFFFACD)  #107 (line in Coconut source)
LightBlue = SVGName(63, "LightBlue", 0xADD8E6)  #108 (line in Coconut source)
LightCoral = SVGName(64, "LightCoral", 0xF08080)  #109 (line in Coconut source)
LightCyan = SVGName(65, "LightCyan", 0xE0FFFF)  #110 (line in Coconut source)
LightGoldenrodYellow = SVGName(66, "LightGoldenrodYellow", 0xFAFAD2)  #111 (line in Coconut source)
LightGray = SVGName(67, "LightGray", 0xD3D3D3)  #112 (line in Coconut source)
LightGreen = SVGName(68, "LightGreen", 0x90EE90)  #113 (line in Coconut source)
LightPink = SVGName(69, "LightPink", 0xFFB6C1)  #114 (line in Coconut source)
LightSalmon = SVGName(70, "LightSalmon", 0xFFA07A)  #115 (line in Coconut source)
LightSeaGreen = SVGName(71, "LightSeaGreen", 0x20B2AA)  #116 (line in Coconut source)
LightSkyBlue = SVGName(72, "LightSkyBlue", 0x87CEFA)  #117 (line in Coconut source)
LightSlateGray = SVGName(73, "LightSlateGray", 0x778899)  #118 (line in Coconut source)
LightSteelBlue = SVGName(74, "LightSteelBlue", 0xB0C4DE)  #119 (line in Coconut source)
LightYellow = SVGName(75, "LightYellow", 0xFFFFE0)  #120 (line in Coconut source)
Lime = SVGName(76, "Lime", 0x00FF00)  #121 (line in Coconut source)
LimeGreen = SVGName(77, "LimeGreen", 0x32CD32)  #122 (line in Coconut source)
Linen = SVGName(78, "Linen", 0xFAF0E6)  #123 (line in Coconut source)
Magenta = SVGName(79, "Magenta", 0xFF00FF)  #124 (line in Coconut source)
Maroon = SVGName(80, "Maroon", 0x800000)  #125 (line in Coconut source)
MediumAquamarine = SVGName(81, "MediumAquamarine", 0x66CDAA)  #126 (line in Coconut source)
MediumBlue = SVGName(82, "MediumBlue", 0x0000CD)  #127 (line in Coconut source)
MediumOrchid = SVGName(83, "MediumOrchid", 0xBA55D3)  #128 (line in Coconut source)
MediumPurple = SVGName(84, "MediumPurple", 0x9370DB)  #129 (line in Coconut source)
MediumSeaGreen = SVGName(85, "MediumSeaGreen", 0x3CB371)  #130 (line in Coconut source)
MediumSlateBlue = SVGName(86, "MediumSlateBlue", 0x7B68EE)  #131 (line in Coconut source)
MediumSpringGreen = SVGName(87, "MediumSpringGreen", 0x00FA9A)  #132 (line in Coconut source)
MediumTurquoise = SVGName(88, "MediumTurquoise", 0x48D1CC)  #133 (line in Coconut source)
MediumVioletRed = SVGName(89, "MediumVioletRed", 0xC71585)  #134 (line in Coconut source)
MidnightBlue = SVGName(90, "MidnightBlue", 0x191970)  #135 (line in Coconut source)
MintCream = SVGName(91, "MintCream", 0xF5FFFA)  #136 (line in Coconut source)
MistyRose = SVGName(92, "MistyRose", 0xFFE4E1)  #137 (line in Coconut source)
Moccasin = SVGName(93, "Moccasin", 0xFFE4B5)  #138 (line in Coconut source)
NavajoWhite = SVGName(94, "NavajoWhite", 0xFFDEAD)  #139 (line in Coconut source)
Navy = SVGName(95, "Navy", 0x000080)  #140 (line in Coconut source)
OldLace = SVGName(96, "OldLace", 0xFDF5E6)  #141 (line in Coconut source)
Olive = SVGName(97, "Olive", 0x808000)  #142 (line in Coconut source)
OliveDrab = SVGName(98, "OliveDrab", 0x6B8E23)  #143 (line in Coconut source)
Orange = SVGName(99, "Orange", 0xFFA500)  #144 (line in Coconut source)
OrangeRed = SVGName(100, "OrangeRed", 0xFF4500)  #145 (line in Coconut source)
Orchid = SVGName(101, "Orchid", 0xDA70D6)  #146 (line in Coconut source)
PaleGoldenrod = SVGName(102, "PaleGoldenrod", 0xEEE8AA)  #147 (line in Coconut source)
PaleGreen = SVGName(103, "PaleGreen", 0x98FB98)  #148 (line in Coconut source)
PaleTurquoise = SVGName(104, "PaleTurquoise", 0xAFEEEE)  #149 (line in Coconut source)
PaleVioletRed = SVGName(105, "PaleVioletRed", 0xDB7093)  #150 (line in Coconut source)
PapayaWhip = SVGName(106, "PapayaWhip", 0xFFEFD5)  #151 (line in Coconut source)
PeachPuff = SVGName(107, "PeachPuff", 0xFFDAB9)  #152 (line in Coconut source)
Peru = SVGName(108, "Peru", 0xCD853F)  #153 (line in Coconut source)
Pink = SVGName(109, "Pink", 0xFFC0CB)  #154 (line in Coconut source)
Plum = SVGName(110, "Plum", 0xDDA0DD)  #155 (line in Coconut source)
PowderBlue = SVGName(111, "PowderBlue", 0xB0E0E6)  #156 (line in Coconut source)
Purple = SVGName(112, "Purple", 0x800080)  #157 (line in Coconut source)
Red = SVGName(113, "Red", 0xFF0000)  #158 (line in Coconut source)
RosyBrown = SVGName(114, "RosyBrown", 0xBC8F8F)  #159 (line in Coconut source)
RoyalBlue = SVGName(115, "RoyalBlue", 0x4169E1)  #160 (line in Coconut source)
SaddleBrown = SVGName(116, "SaddleBrown", 0x8B4513)  #161 (line in Coconut source)
Salmon = SVGName(117, "Salmon", 0xFA8072)  #162 (line in Coconut source)
SandyBrown = SVGName(118, "SandyBrown", 0xF4A460)  #163 (line in Coconut source)
SeaGreen = SVGName(119, "SeaGreen", 0x2E8B57)  #164 (line in Coconut source)
SeaShell = SVGName(120, "SeaShell", 0xFFF5EE)  #165 (line in Coconut source)
Sienna = SVGName(121, "Sienna", 0xA0522D)  #166 (line in Coconut source)
Silver = SVGName(122, "Silver", 0xC0C0C0)  #167 (line in Coconut source)
SkyBlue = SVGName(123, "SkyBlue", 0x87CEEB)  #168 (line in Coconut source)
SlateBlue = SVGName(124, "SlateBlue", 0x6A5ACD)  #169 (line in Coconut source)
SlateGray = SVGName(125, "SlateGray", 0x708090)  #170 (line in Coconut source)
Snow = SVGName(126, "Snow", 0xFFFAFA)  #171 (line in Coconut source)
SpringGreen = SVGName(127, "SpringGreen", 0x00FF7F)  #172 (line in Coconut source)
SteelBlue = SVGName(128, "SteelBlue", 0x4682B4)  #173 (line in Coconut source)
Tan = SVGName(129, "Tan", 0xD2B48C)  #174 (line in Coconut source)
Teal = SVGName(130, "Teal", 0x008080)  #175 (line in Coconut source)
Thistle = SVGName(131, "Thistle", 0xD8BFD8)  #176 (line in Coconut source)
Tomato = SVGName(132, "Tomato", 0xFF6347)  #177 (line in Coconut source)
Turquoise = SVGName(133, "Turquoise", 0x40E0D0)  #178 (line in Coconut source)
Violet = SVGName(134, "Violet", 0xEE82EE)  #179 (line in Coconut source)
Wheat = SVGName(135, "Wheat", 0xF5DEB3)  #180 (line in Coconut source)
White = SVGName(136, "White", 0xFFFFFF)  #181 (line in Coconut source)
WhiteSmoke = SVGName(137, "WhiteSmoke", 0xF5F5F5)  #182 (line in Coconut source)
Yellow = SVGName(138, "Yellow", 0xFFFF00)  #183 (line in Coconut source)
YellowGreen = SVGName(139, "YellowGreen", 0x9ACD32)  #184 (line in Coconut source)

#: all of the names, in order
svgNames: T.Tuple[SVGName, ...] = ((tuple)((filter)(_coconut_complex_partial(isinstance, {1: SVGName}, 2, ()), globals().values())))  # type: ignore  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #187 (line in Coconut source)


@memoize(None)  #192 (line in Coconut source)
@_coconut_tco  #193 (line in Coconut source)
@_coconut_lazy_annotated  #193 (line in Coconut source)
def _parse_name() -> Parse[SVGName]:  #193 (line in Coconut source)
    """Names in any case, with either spelling of gray."""  #194 (line in Coconut source)
    return _coconut_tail_call_of(stringValue)(  #195 (line in Coconut source)
        ((spelling, name) for name in svgNames for spelling in _spellings(name)))  #196 (line in Coconut source)



def _spellings(name: SVGName) -> T.List[str]:  #200 (line in Coconut source)
    return [name.name,  #201 (line in Coconut source)
        name.name.replace("Gray", "Grey")]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spellings)  #200 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def svgColour(name: SVGName) -> Colour:  #206 (line in Coconut source)
    """
    svgColour :: SVGColor -> Colour Double
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(sRGB24)(*name.rgb.to_bytes(3, "big"))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgColour)  #206 (line in Coconut source)


__all__ = [  #213 (line in Coconut source)
    "SVGName",  #214 (line in Coconut source)
    "AliceBlue",  #215 (line in Coconut source)
    "AntiqueWhite",  #216 (line in Coconut source)
    "Aqua",  #217 (line in Coconut source)
    "Aquamarine",  #218 (line in Coconut source)
    "Azure",  #219 (line in Coconut source)
    "Beige",  #220 (line in Coconut source)
    "Bisque",  #221 (line in Coconut source)
    "Black",  #222 (line in Coconut source)
    "BlanchedAlmond",  #223 (line in Coconut source)
    "Blue",  #224 (line in Coconut source)
    "BlueViolet",  #225 (line in Coconut source)
    "Brown",  #226 (line in Coconut source)
    "Burlywood",  #227 (line in Coconut source)
    "CadetBlue",  #228 (line in Coconut source)
    "Chartreuse",  #229 (line in Coconut source)
    "Chocolate",  #230 (line in Coconut source)
    "Coral",  #231 (line in Coconut source)
    "CornflowerBlue",  #232 (line in Coconut source)
    "Cornsilk",  #233 (line in Coconut source)
    "Crimson",  #234 (line in Coconut source)
    "Cyan",  #235 (line in Coconut source)
    "DarkBlue",  #236 (line in Coconut source)
    "DarkCyan",  #237 (line in Coconut source)
    "DarkGoldenrod",  #238 (line in Coconut source)
    "DarkGray",  #239 (line in Coconut source)
    "DarkGreen",  #240 (line in Coconut source)
    "DarkKhaki",  #241 (line in Coconut source)
    "DarkMagenta",  #242 (line in Coconut source)
    "DarkOliveGreen",  #243 (line in Coconut source)
    "DarkOrange",  #244 (line in Coconut source)
    "DarkOrchid",  #245 (line in Coconut source)
    "DarkRed",  #246 (line in Coconut source)
    "DarkSalmon",  #247 (line in Coconut source)
    "DarkSeaGreen",  #248 (line in Coconut source)
    "DarkSlateBlue",  #249 (line in Coconut source)
    "DarkSlateGray",  #250 (line in Coconut source)
    "DarkTurquoise",  #251 (line in Coconut source)
    "DarkViolet",  #252 (line in Coconut source)
    "DeepPink",  #253 (line in Coconut source)
    "DeepSkyBlue",  #254 (line in Coconut source)
    "DimGray",  #255 (line in Coconut source)
    "DodgerBlue",  #256 (line in Coconut source)
    "Firebrick",  #257 (line in Coconut source)
    "FloralWhite",  #258 (line in Coconut source)
    "ForestGreen",  #259 (line in Coconut source)
    "Fuchsia",  #260 (line in Coconut source)
    "Gainsboro",  #261 (line in Coconut source)
    "GhostWhite",  #262 (line in Coconut source)
    "Gold",  #263 (line in Coconut source)
    "Goldenrod",  #264 (line in Coconut source)
    "Gray",  #265 (line in Coconut source)
    "Green",  #266 (line in Coconut source)
    "GreenYellow",  #267 (line in Coconut source)
    "Honeydew",  #268 (line in Coconut source)
    "HotPink",  #269 (line in Coconut source)
    "IndianRed",  #270 (line in Coconut source)
    "Indigo",  #271 (line in Coconut source)
    "Ivory",  #272 (line in Coconut source)
    "Khaki",  #273 (line in Coconut source)
    "Lavender",  #274 (line in Coconut source)
    "LavenderBlush",  #275 (line in Coconut source)
    "LawnGreen",  #276 (line in Coconut source)
    "LemonChiffon",  #277 (line in Coconut source)
    "LightBlue",  #278 (line in Coconut source)
    "LightCoral",  #279 (line in Coconut source)
    "LightCyan",  #280 (line in Coconut source)
    "LightGoldenrodYellow",  #281 (line in Coconut source)
    "LightGray",  #282 (line in Coconut source)
    "LightGreen",  #283 (line in Coconut source)
    "LightPink",  #284 (line in Coconut source)
    "LightSalmon",  #285 (line in Coconut source)
    "LightSeaGreen",  #286 (line in Coconut source)
    "LightSkyBlue",  #287 (line in Coconut source)
    "LightSlateGray",  #288 (line in Coconut source)
    "LightSteelBlue",  #289 (line in Coconut source)
    "LightYellow",  #290 (line in Coconut source)
    "Lime",  #291 (line in Coconut source)
    "LimeGreen",  #292 (line in Coconut source)
    "Linen",  #293 (line in Coconut source)
    "Magenta",  #294 (line in Coconut source)
    "Maroon",  #295 (line in Coconut source)
    "MediumAquamarine",  #296 (line in Coconut source)
    "MediumBlue",  #297 (line in Coconut source)
    "MediumOrchid",  #298 (line in Coconut source)
    "MediumPurple",  #299 (line in Coconut source)
    "MediumSeaGreen",  #300 (line in Coconut source)
    "MediumSlateBlue",  #301 (line in Coconut source)
    "MediumSpringGreen",  #302 (line in Coconut source)
    "MediumTurquoise",  #303 (line in Coconut source)
    "MediumVioletRed",  #304 (line in Coconut source)
    "MidnightBlue",  #305 (line in Coconut source)
    "MintCream",  #306 (line in Coconut source)
    "MistyRose",  #307 (line in Coconut source)
    "Moccasin",  #308 (line in Coconut source)
    "NavajoWhite",  #309 (line in Coconut source)
    "Navy",  #310 (line in Coconut source)
    "OldLace",  #311 (line in Coconut source)
    "Olive",  #312 (line in Coconut source)
    "OliveDrab",  #313 (line in Coconut source)
    "Orange",  #314 (line in Coconut source)
    "OrangeRed",  #315 (line in Coconut source)
    "Orchid",  #316 (line in Coconut source)
    "PaleGoldenrod",  #317 (line in Coconut source)
    "PaleGreen",  #318 (line in Coconut source)
    "PaleTurquoise",  #319 (line in Coconut source)
    "PaleVioletRed",  #320 (line in Coconut source)
    "PapayaWhip",  #321 (line in Coconut source)
    "PeachPuff",  #322 (line in Coconut source)
    "Peru",  #323 (line in Coconut source)
    "Pink",  #324 (line in Coconut source)
    "Plum",  #325 (line in Coconut source)
    "PowderBlue",  #326 (line in Coconut source)
    "Purple",  #327 (line in Coconut source)
    "Red",  #328 (line in Coconut source)
    "RosyBrown",  #329 (line in Coconut source)
    "RoyalBlue",  #330 (line in Coconut source)
    "SaddleBrown",  #331 (line in Coconut source)
    "Salmon",  #332 (line in Coconut source)
    "SandyBrown",  #333 (line in Coconut source)
    "SeaGreen",  #334 (line in Coconut source)
    "SeaShell",  #335 (line in Coconut source)
    "Sienna",  #336 (line in Coconut source)
    "Silver",  #337 (line in Coconut source)
    "SkyBlue",  #338 (line in Coconut source)
    "SlateBlue",  #339 (line in Coconut source)
    "SlateGray",  #340 (line in Coconut source)
    "Snow",  #341 (line in Coconut source)
    "SpringGreen",  #342 (line in Coconut source)
    "SteelBlue",  #343 (line in Coconut source)
    "Tan",  #344 (line in Coconut source)
    "Teal",  #345 (line in Coconut source)
    "Thistle",  #346 (line in Coconut source)
    "Tomato",  #347 (line in Coconut source)
    "Turquoise",  #348 (line in Coconut source)
    "Violet",  #349 (line in Coconut source)
    "Wheat",  #350 (line in Coconut source)
    "White",  #351 (line in Coconut source)
    "WhiteSmoke",  #352 (line in Coconut source)
    "Yellow",  #353 (line in Coconut source)
    "YellowGreen",  #354 (line in Coconut source)
    "svgNames",  #355 (line in Coconut source)
    "svgColour"]  #356 (line in Coconut source)
