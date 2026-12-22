#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d08f441

# Compiled with Coconut version 3.4.0-post_dev16
# This file was compiled from ../../../prelude-source/Data/Colour/Names.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Colour.Names: the colours that SVG and CSS have names for.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Colour import Colour  #8 (line in Coconut source)
from prelude.Data.Colour import black  #8 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #9 (line in Coconut source)


aliceblue = sRGB24(240, 248, 255)  #12 (line in Coconut source)
antiquewhite = sRGB24(250, 235, 215)  #13 (line in Coconut source)
aqua = sRGB24(0, 255, 255)  #14 (line in Coconut source)
aquamarine = sRGB24(127, 255, 212)  #15 (line in Coconut source)
azure = sRGB24(240, 255, 255)  #16 (line in Coconut source)
beige = sRGB24(245, 245, 220)  #17 (line in Coconut source)
bisque = sRGB24(255, 228, 196)  #18 (line in Coconut source)
blanchedalmond = sRGB24(255, 235, 205)  #19 (line in Coconut source)
blue = sRGB24(0, 0, 255)  #20 (line in Coconut source)
blueviolet = sRGB24(138, 43, 226)  #21 (line in Coconut source)
brown = sRGB24(165, 42, 42)  #22 (line in Coconut source)
burlywood = sRGB24(222, 184, 135)  #23 (line in Coconut source)
cadetblue = sRGB24(95, 158, 160)  #24 (line in Coconut source)
chartreuse = sRGB24(127, 255, 0)  #25 (line in Coconut source)
chocolate = sRGB24(210, 105, 30)  #26 (line in Coconut source)
coral = sRGB24(255, 127, 80)  #27 (line in Coconut source)
cornflowerblue = sRGB24(100, 149, 237)  #28 (line in Coconut source)
cornsilk = sRGB24(255, 248, 220)  #29 (line in Coconut source)
crimson = sRGB24(220, 20, 60)  #30 (line in Coconut source)
cyan = sRGB24(0, 255, 255)  #31 (line in Coconut source)
darkblue = sRGB24(0, 0, 139)  #32 (line in Coconut source)
darkcyan = sRGB24(0, 139, 139)  #33 (line in Coconut source)
darkgoldenrod = sRGB24(184, 134, 11)  #34 (line in Coconut source)
darkgray = sRGB24(169, 169, 169)  #35 (line in Coconut source)
darkgreen = sRGB24(0, 100, 0)  #36 (line in Coconut source)
darkgrey = sRGB24(169, 169, 169)  #37 (line in Coconut source)
darkkhaki = sRGB24(189, 183, 107)  #38 (line in Coconut source)
darkmagenta = sRGB24(139, 0, 139)  #39 (line in Coconut source)
darkolivegreen = sRGB24(85, 107, 47)  #40 (line in Coconut source)
darkorange = sRGB24(255, 140, 0)  #41 (line in Coconut source)
darkorchid = sRGB24(153, 50, 204)  #42 (line in Coconut source)
darkred = sRGB24(139, 0, 0)  #43 (line in Coconut source)
darksalmon = sRGB24(233, 150, 122)  #44 (line in Coconut source)
darkseagreen = sRGB24(143, 188, 143)  #45 (line in Coconut source)
darkslateblue = sRGB24(72, 61, 139)  #46 (line in Coconut source)
darkslategray = sRGB24(47, 79, 79)  #47 (line in Coconut source)
darkslategrey = sRGB24(47, 79, 79)  #48 (line in Coconut source)
darkturquoise = sRGB24(0, 206, 209)  #49 (line in Coconut source)
darkviolet = sRGB24(148, 0, 211)  #50 (line in Coconut source)
deeppink = sRGB24(255, 20, 147)  #51 (line in Coconut source)
deepskyblue = sRGB24(0, 191, 255)  #52 (line in Coconut source)
dimgray = sRGB24(105, 105, 105)  #53 (line in Coconut source)
dimgrey = sRGB24(105, 105, 105)  #54 (line in Coconut source)
dodgerblue = sRGB24(30, 144, 255)  #55 (line in Coconut source)
firebrick = sRGB24(178, 34, 34)  #56 (line in Coconut source)
floralwhite = sRGB24(255, 250, 240)  #57 (line in Coconut source)
forestgreen = sRGB24(34, 139, 34)  #58 (line in Coconut source)
fuchsia = sRGB24(255, 0, 255)  #59 (line in Coconut source)
gainsboro = sRGB24(220, 220, 220)  #60 (line in Coconut source)
ghostwhite = sRGB24(248, 248, 255)  #61 (line in Coconut source)
gold = sRGB24(255, 215, 0)  #62 (line in Coconut source)
goldenrod = sRGB24(218, 165, 32)  #63 (line in Coconut source)
gray = sRGB24(128, 128, 128)  #64 (line in Coconut source)
grey = sRGB24(128, 128, 128)  #65 (line in Coconut source)
green = sRGB24(0, 128, 0)  #66 (line in Coconut source)
greenyellow = sRGB24(173, 255, 47)  #67 (line in Coconut source)
honeydew = sRGB24(240, 255, 240)  #68 (line in Coconut source)
hotpink = sRGB24(255, 105, 180)  #69 (line in Coconut source)
indianred = sRGB24(205, 92, 92)  #70 (line in Coconut source)
indigo = sRGB24(75, 0, 130)  #71 (line in Coconut source)
ivory = sRGB24(255, 255, 240)  #72 (line in Coconut source)
khaki = sRGB24(240, 230, 140)  #73 (line in Coconut source)
lavender = sRGB24(230, 230, 250)  #74 (line in Coconut source)
lavenderblush = sRGB24(255, 240, 245)  #75 (line in Coconut source)
lawngreen = sRGB24(124, 252, 0)  #76 (line in Coconut source)
lemonchiffon = sRGB24(255, 250, 205)  #77 (line in Coconut source)
lightblue = sRGB24(173, 216, 230)  #78 (line in Coconut source)
lightcoral = sRGB24(240, 128, 128)  #79 (line in Coconut source)
lightcyan = sRGB24(224, 255, 255)  #80 (line in Coconut source)
lightgoldenrodyellow = sRGB24(250, 250, 210)  #81 (line in Coconut source)
lightgray = sRGB24(211, 211, 211)  #82 (line in Coconut source)
lightgreen = sRGB24(144, 238, 144)  #83 (line in Coconut source)
lightgrey = sRGB24(211, 211, 211)  #84 (line in Coconut source)
lightpink = sRGB24(255, 182, 193)  #85 (line in Coconut source)
lightsalmon = sRGB24(255, 160, 122)  #86 (line in Coconut source)
lightseagreen = sRGB24(32, 178, 170)  #87 (line in Coconut source)
lightskyblue = sRGB24(135, 206, 250)  #88 (line in Coconut source)
lightslategray = sRGB24(119, 136, 153)  #89 (line in Coconut source)
lightslategrey = sRGB24(119, 136, 153)  #90 (line in Coconut source)
lightsteelblue = sRGB24(176, 196, 222)  #91 (line in Coconut source)
lightyellow = sRGB24(255, 255, 224)  #92 (line in Coconut source)
lime = sRGB24(0, 255, 0)  #93 (line in Coconut source)
limegreen = sRGB24(50, 205, 50)  #94 (line in Coconut source)
linen = sRGB24(250, 240, 230)  #95 (line in Coconut source)
magenta = sRGB24(255, 0, 255)  #96 (line in Coconut source)
maroon = sRGB24(128, 0, 0)  #97 (line in Coconut source)
mediumaquamarine = sRGB24(102, 205, 170)  #98 (line in Coconut source)
mediumblue = sRGB24(0, 0, 205)  #99 (line in Coconut source)
mediumorchid = sRGB24(186, 85, 211)  #100 (line in Coconut source)
mediumpurple = sRGB24(147, 112, 219)  #101 (line in Coconut source)
mediumseagreen = sRGB24(60, 179, 113)  #102 (line in Coconut source)
mediumslateblue = sRGB24(123, 104, 238)  #103 (line in Coconut source)
mediumspringgreen = sRGB24(0, 250, 154)  #104 (line in Coconut source)
mediumturquoise = sRGB24(72, 209, 204)  #105 (line in Coconut source)
mediumvioletred = sRGB24(199, 21, 133)  #106 (line in Coconut source)
midnightblue = sRGB24(25, 25, 112)  #107 (line in Coconut source)
mintcream = sRGB24(245, 255, 250)  #108 (line in Coconut source)
mistyrose = sRGB24(255, 228, 225)  #109 (line in Coconut source)
moccasin = sRGB24(255, 228, 181)  #110 (line in Coconut source)
navajowhite = sRGB24(255, 222, 173)  #111 (line in Coconut source)
navy = sRGB24(0, 0, 128)  #112 (line in Coconut source)
oldlace = sRGB24(253, 245, 230)  #113 (line in Coconut source)
olive = sRGB24(128, 128, 0)  #114 (line in Coconut source)
olivedrab = sRGB24(107, 142, 35)  #115 (line in Coconut source)
orange = sRGB24(255, 165, 0)  #116 (line in Coconut source)
orangered = sRGB24(255, 69, 0)  #117 (line in Coconut source)
orchid = sRGB24(218, 112, 214)  #118 (line in Coconut source)
palegoldenrod = sRGB24(238, 232, 170)  #119 (line in Coconut source)
palegreen = sRGB24(152, 251, 152)  #120 (line in Coconut source)
paleturquoise = sRGB24(175, 238, 238)  #121 (line in Coconut source)
palevioletred = sRGB24(219, 112, 147)  #122 (line in Coconut source)
papayawhip = sRGB24(255, 239, 213)  #123 (line in Coconut source)
peachpuff = sRGB24(255, 218, 185)  #124 (line in Coconut source)
peru = sRGB24(205, 133, 63)  #125 (line in Coconut source)
pink = sRGB24(255, 192, 203)  #126 (line in Coconut source)
plum = sRGB24(221, 160, 221)  #127 (line in Coconut source)
powderblue = sRGB24(176, 224, 230)  #128 (line in Coconut source)
purple = sRGB24(128, 0, 128)  #129 (line in Coconut source)
red = sRGB24(255, 0, 0)  #130 (line in Coconut source)
rosybrown = sRGB24(188, 143, 143)  #131 (line in Coconut source)
royalblue = sRGB24(65, 105, 225)  #132 (line in Coconut source)
saddlebrown = sRGB24(139, 69, 19)  #133 (line in Coconut source)
salmon = sRGB24(250, 128, 114)  #134 (line in Coconut source)
sandybrown = sRGB24(244, 164, 96)  #135 (line in Coconut source)
seagreen = sRGB24(46, 139, 87)  #136 (line in Coconut source)
seashell = sRGB24(255, 245, 238)  #137 (line in Coconut source)
sienna = sRGB24(160, 82, 45)  #138 (line in Coconut source)
silver = sRGB24(192, 192, 192)  #139 (line in Coconut source)
skyblue = sRGB24(135, 206, 235)  #140 (line in Coconut source)
slateblue = sRGB24(106, 90, 205)  #141 (line in Coconut source)
slategray = sRGB24(112, 128, 144)  #142 (line in Coconut source)
slategrey = sRGB24(112, 128, 144)  #143 (line in Coconut source)
snow = sRGB24(255, 250, 250)  #144 (line in Coconut source)
springgreen = sRGB24(0, 255, 127)  #145 (line in Coconut source)
steelblue = sRGB24(70, 130, 180)  #146 (line in Coconut source)
tan = sRGB24(210, 180, 140)  #147 (line in Coconut source)
teal = sRGB24(0, 128, 128)  #148 (line in Coconut source)
thistle = sRGB24(216, 191, 216)  #149 (line in Coconut source)
tomato = sRGB24(255, 99, 71)  #150 (line in Coconut source)
turquoise = sRGB24(64, 224, 208)  #151 (line in Coconut source)
violet = sRGB24(238, 130, 238)  #152 (line in Coconut source)
wheat = sRGB24(245, 222, 179)  #153 (line in Coconut source)
white = sRGB24(255, 255, 255)  #154 (line in Coconut source)
whitesmoke = sRGB24(245, 245, 245)  #155 (line in Coconut source)
yellow = sRGB24(255, 255, 0)  #156 (line in Coconut source)
yellowgreen = sRGB24(154, 205, 50)  #157 (line in Coconut source)

_NAMED: T.Dict[str, Colour] = {"aliceblue": aliceblue, "antiquewhite": antiquewhite, "aqua": aqua, "aquamarine": aquamarine, "azure": azure, "beige": beige, "bisque": bisque, "black": black, "blanchedalmond": blanchedalmond, "blue": blue, "blueviolet": blueviolet, "brown": brown, "burlywood": burlywood, "cadetblue": cadetblue, "chartreuse": chartreuse, "chocolate": chocolate, "coral": coral, "cornflowerblue": cornflowerblue, "cornsilk": cornsilk, "crimson": crimson, "cyan": cyan, "darkblue": darkblue, "darkcyan": darkcyan, "darkgoldenrod": darkgoldenrod, "darkgray": darkgray, "darkgreen": darkgreen, "darkgrey": darkgrey, "darkkhaki": darkkhaki, "darkmagenta": darkmagenta, "darkolivegreen": darkolivegreen, "darkorange": darkorange, "darkorchid": darkorchid, "darkred": darkred, "darksalmon": darksalmon, "darkseagreen": darkseagreen, "darkslateblue": darkslateblue, "darkslategray": darkslategray, "darkslategrey": darkslategrey, "darkturquoise": darkturquoise, "darkviolet": darkviolet, "deeppink": deeppink, "deepskyblue": deepskyblue, "dimgray": dimgray, "dimgrey": dimgrey, "dodgerblue": dodgerblue, "firebrick": firebrick, "floralwhite": floralwhite, "forestgreen": forestgreen, "fuchsia": fuchsia, "gainsboro": gainsboro, "ghostwhite": ghostwhite, "gold": gold, "goldenrod": goldenrod, "gray": gray, "green": green, "greenyellow": greenyellow, "grey": grey, "honeydew": honeydew, "hotpink": hotpink, "indianred": indianred, "indigo": indigo, "ivory": ivory, "khaki": khaki, "lavender": lavender, "lavenderblush": lavenderblush, "lawngreen": lawngreen, "lemonchiffon": lemonchiffon, "lightblue": lightblue, "lightcoral": lightcoral, "lightcyan": lightcyan, "lightgoldenrodyellow": lightgoldenrodyellow, "lightgray": lightgray, "lightgreen": lightgreen, "lightgrey": lightgrey, "lightpink": lightpink, "lightsalmon": lightsalmon, "lightseagreen": lightseagreen, "lightskyblue": lightskyblue, "lightslategray": lightslategray, "lightslategrey": lightslategrey, "lightsteelblue": lightsteelblue, "lightyellow": lightyellow, "lime": lime, "limegreen": limegreen, "linen": linen, "magenta": magenta, "maroon": maroon, "mediumaquamarine": mediumaquamarine, "mediumblue": mediumblue, "mediumorchid": mediumorchid, "mediumpurple": mediumpurple, "mediumseagreen": mediumseagreen, "mediumslateblue": mediumslateblue, "mediumspringgreen": mediumspringgreen, "mediumturquoise": mediumturquoise, "mediumvioletred": mediumvioletred, "midnightblue": midnightblue, "mintcream": mintcream, "mistyrose": mistyrose, "moccasin": moccasin, "navajowhite": navajowhite, "navy": navy, "oldlace": oldlace, "olive": olive, "olivedrab": olivedrab, "orange": orange, "orangered": orangered, "orchid": orchid, "palegoldenrod": palegoldenrod, "palegreen": palegreen, "paleturquoise": paleturquoise, "palevioletred": palevioletred, "papayawhip": papayawhip, "peachpuff": peachpuff, "peru": peru, "pink": pink, "plum": plum, "powderblue": powderblue, "purple": purple, "red": red, "rosybrown": rosybrown, "royalblue": royalblue, "saddlebrown": saddlebrown, "salmon": salmon, "sandybrown": sandybrown, "seagreen": seagreen, "seashell": seashell, "sienna": sienna, "silver": silver, "skyblue": skyblue, "slateblue": slateblue, "slategray": slategray, "slategrey": slategrey, "snow": snow, "springgreen": springgreen, "steelblue": steelblue, "tan": tan, "teal": teal, "thistle": thistle, "tomato": tomato, "turquoise": turquoise, "violet": violet, "wheat": wheat, "white": white, "whitesmoke": whitesmoke, "yellow": yellow, "yellowgreen": yellowgreen}  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def readColourName(name: str) -> Maybe[Colour]:  #310 (line in Coconut source)
    """
    readColourName :: MonadFail m => String -> m (Colour a)
    """  #313 (line in Coconut source)
    if name in _NAMED:  #314 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_NAMED[name])  #314 (line in Coconut source)
    return nothing  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readColourName)  #310 (line in Coconut source)


__all__ = ["readColourName", "aliceblue", "antiquewhite", "aqua", "aquamarine", "azure", "beige", "bisque", "black", "blanchedalmond", "blue", "blueviolet", "brown", "burlywood", "cadetblue", "chartreuse", "chocolate", "coral", "cornflowerblue", "cornsilk", "crimson", "cyan", "darkblue", "darkcyan", "darkgoldenrod", "darkgray", "darkgreen", "darkgrey", "darkkhaki", "darkmagenta", "darkolivegreen", "darkorange", "darkorchid", "darkred", "darksalmon", "darkseagreen", "darkslateblue", "darkslategray", "darkslategrey", "darkturquoise", "darkviolet", "deeppink", "deepskyblue", "dimgray", "dimgrey", "dodgerblue", "firebrick", "floralwhite", "forestgreen", "fuchsia", "gainsboro", "ghostwhite", "gold", "goldenrod", "gray", "green", "greenyellow", "grey", "honeydew", "hotpink", "indianred", "indigo", "ivory", "khaki", "lavender", "lavenderblush", "lawngreen", "lemonchiffon", "lightblue", "lightcoral", "lightcyan", "lightgoldenrodyellow", "lightgray", "lightgreen", "lightgrey", "lightpink", "lightsalmon", "lightseagreen", "lightskyblue", "lightslategray", "lightslategrey", "lightsteelblue", "lightyellow", "lime", "limegreen", "linen", "magenta", "maroon", "mediumaquamarine", "mediumblue", "mediumorchid", "mediumpurple", "mediumseagreen", "mediumslateblue", "mediumspringgreen", "mediumturquoise", "mediumvioletred", "midnightblue", "mintcream", "mistyrose", "moccasin", "navajowhite", "navy", "oldlace", "olive", "olivedrab", "orange", "orangered", "orchid", "palegoldenrod", "palegreen", "paleturquoise", "palevioletred", "papayawhip", "peachpuff", "peru", "pink", "plum", "powderblue", "purple", "red", "rosybrown", "royalblue", "saddlebrown", "salmon", "sandybrown", "seagreen", "seashell", "sienna", "silver", "skyblue", "slateblue", "slategray", "slategrey", "snow", "springgreen", "steelblue", "tan", "teal", "thistle", "tomato", "turquoise", "violet", "wheat", "white", "whitesmoke", "yellow", "yellowgreen"]  #317 (line in Coconut source)
