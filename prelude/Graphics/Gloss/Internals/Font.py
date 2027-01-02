#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4ed7215

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Internals/Font.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Internals.Font: the font that gloss draws text in, whose letters
are lines: GLUT's Roman, from freeglut, which has this notice:

Copyright (c) 1999-2000 Pawel W. Olszta. All Rights Reserved.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL PAWEL
W. OLSZTA BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN
ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.Graphics.Gloss.Data.Point import Path  #27 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Point  #27 (line in Coconut source)

#: how far down the next line of text is
_LINE_HEIGHT = 152.381  #30 (line in Coconut source)

#: how big a step of the letters' grid is
_STEP = 100 / 21  #33 (line in Coconut source)

#: for each character, how far on the next one is, where its grid starts, and its
#: lines: two characters for each point, how far right and how far up it is
_ROMAN: T.Dict[str, (_coconut.typing.Tuple[float, float, str])] = {  #37 (line in Coconut source)
    " ": (104.762, 0, ""),  #38 (line in Coconut source)
    "!": (26.6238, 8.62, ")E)7 )2(1)0*1)2"),  #39 (line in Coconut source)
    "\"": (51.4352, 4.02, "(E(> 0E0>"),  #40 (line in Coconut source)
    "#": (79.4886, 3.2, "0I)) 6I/) )<7< (666"),  #41 (line in Coconut source)
    "$": (76.2067, 4.82, "-I-, 1I1, 6B4D1E-E*D(B(@)>*=,<2:495866634110-0*1(3"),  #42 (line in Coconut source)
    "%": (96.5743, 6.36, ":E(0 -E/C/A.?,>*>(@(B)D+E-E/D2C5C8D:E 67463432507091:3:58767"),  #43 (line in Coconut source)
    "&": (  #44 (line in Coconut source)
        101.758,  #45 (line in Coconut source)
        5.98,  #46 (line in Coconut source)
        "<<<=;>:>9=8;66432100,0*1)2(4(6)8*91=2>3@3B2D0E.D-B-@.=0:537190;0<1<2"),  #47 (line in Coconut source)
    "'": (13.62, 4.44, "(E(>"),  #49 (line in Coconut source)
    "(": (47.1733, 7.58, "/I-G+D)@(;(7)2+.-+/)"),  #50 (line in Coconut source)
    ")": (47.5333, 5.28, "(I*G,D.@/;/7.2,.*+()"),  #51 (line in Coconut source)
    "*": (59.439, 6.96, "-?-3 (<26 2<(6"),  #52 (line in Coconut source)
    "+": (97.2543, 5.98, "1B10 (9:9"),  #53 (line in Coconut source)
    ",": (26.0638, 8.76, "*1)0(1)2*1*/)-(,"),  #54 (line in Coconut source)
    "-": (100.754, 7.38, "(9:9"),  #55 (line in Coconut source)
    ".": (26.4838, 8.34, ")2(1)0*1)2"),  #56 (line in Coconut source)
    "/": (82.1067, 7.24, "(-6E"),  #57 (line in Coconut source)
    "0": (77.0667, 4.98, ".E+D)A(<(9)4+1.0003154696<5A3D0E.E"),  #58 (line in Coconut source)
    "1": (66.5295, 11.82, "(A*B-E-0"),  #59 (line in Coconut source)
    "2": (77.6467, 5.42, ")@)A*C+D-E1E3D4C5A5?4=2:(060"),  #60 (line in Coconut source)
    "3": (77.0467, 5, "*E5E/=2=4<5;6866533100-0*1)2(4"),  #61 (line in Coconut source)
    "4": (80.1686, 3.88, "2E(777 2E20"),  #62 (line in Coconut source)
    "5": (77.6867, 4.86, "4E*E)<*=->0>3=5;6866533100-0*1)2(4"),  #63 (line in Coconut source)
    "6": (73.8048, 5.58, "4B3D0E.E+D)A(<(7)3+1.0/0214356574:2</=.=+<):(7"),  #64 (line in Coconut source)
    "7": (77.2267, 5.56, "6E,0 (E6E"),  #65 (line in Coconut source)
    "8": (77.6667, 5.6, "-E*D)B)@*>,=0<3;596764524110-0*1)2(4(7)9+;.<2=4>5@5B4D1E-E"),  #66 (line in Coconut source)
    "9": (74.0648, 6.6, "5>4;29/8.8+9);(>(?)B+D.E/E2D4B5>594421/0-0*1)3"),  #67 (line in Coconut source)
    ":": (26.2238, 9.32, ")>(=)<*=)> )2(1)0*1)2"),  #68 (line in Coconut source)
    ";": (26.3038, 8.2, ")>(=)<*=)> *1)0(1)2*1*/)-(,"),  #69 (line in Coconut source)
    "<": (81.6105, 3.06, "8B(980"),  #70 (line in Coconut source)
    "=": (97.2543, 5.7, "(<:< (6:6"),  #71 (line in Coconut source)
    ">": (81.6105, 2.78, "(B89(0"),  #72 (line in Coconut source)
    "?": (73.9029, 8.42, "(@(A)C*D,E0E2D3C4A4?3=2<.:.7 .2-1.0/1.2"),  #73 (line in Coconut source)
    "@": (74.3648, 6.36, "1;/<-<,:,9-7/718 1<182747595:4=2?/@.@+?)=(:(9)6+4.3/324"),  #74 (line in Coconut source)
    "A": (80.4905, 2.5, "0E(0 0E80 +757"),  #75 (line in Coconut source)
    "B": (83.6267, 11.42, "(E(0 (E1E4D5C6A6?5=4<1; (;1;4:596764524110(0"),  #76 (line in Coconut source)
    "C": (84.4886, 6.66, "7@6B4D2E.E,D*B)@(=(8)5*3,1.020416375"),  #77 (line in Coconut source)
    "D": (85.2867, 11.96, "(E(0 (E/E2D4B5@6=68554321/0(0"),  #78 (line in Coconut source)
    "E": (78.1848, 11.42, "(E(0 (E5E (;0; (050"),  #79 (line in Coconut source)
    "F": (78.7448, 11.42, "(E(0 (E5E (;0;"),  #80 (line in Coconut source)
    "G": (89.7686, 7.06, "7@6B4D2E.E,D*B)@(=(8)5*3,1.02041637578 2878"),  #81 (line in Coconut source)
    "H": (89.0867, 11.42, "(E(0 6E60 (;6;"),  #82 (line in Coconut source)
    "I": (21.3, 10.86, "(E(0"),  #83 (line in Coconut source)
    "J": (59.999, 2.5, "2E251201.0,0*1)2(5(7"),  #84 (line in Coconut source)
    "K": (79.3267, 11.28, "(E(0 6E(7 -<60"),  #85 (line in Coconut source)
    "L": (71.3229, 11.68, "(E(0 (040"),  #86 (line in Coconut source)
    "M": (97.2105, 10.86, "(E(0 (E00 8E00 8E80"),  #87 (line in Coconut source)
    "N": (88.8067, 11.14, "(E(0 (E60 6E60"),  #88 (line in Coconut source)
    "O": (88.8305, 6.24, ".E,D*B)@(=(8)5*3,1.020416375888=7@6B4D2E.E"),  #89 (line in Coconut source)
    "P": (85.6667, 12.1, "(E(0 (E1E4D5C6A6>5<4;1:(:"),  #90 (line in Coconut source)
    "Q": (88.0905, 5.3, ".E,D*B)@(=(8)5*3,1.020416375888=7@6B4D2E.E 147."),  #91 (line in Coconut source)
    "R": (82.3667, 11.68, "(E(0 (E1E4D5C6A6?5=4<1;(; /;60"),  #92 (line in Coconut source)
    "S": (80.8267, 8, "6B4D1E-E*D(B(@)>*=,<2:495866634110-0*1(3"),  #93 (line in Coconut source)
    "T": (71.9467, 2.36, "/E/0 (E6E"),  #94 (line in Coconut source)
    "U": (89.4867, 11.54, "(E(6)3+1.0003153666E"),  #95 (line in Coconut source)
    "V": (81.6105, 2.36, "(E00 8E00"),  #96 (line in Coconut source)
    "W": (100.518, 2.22, "(E-0 2E-0 2E70 <E70"),  #97 (line in Coconut source)
    "X": (72.3667, 2.5, "(E60 6E(0"),  #98 (line in Coconut source)
    "Y": (79.6505, 1.52, "(E0;00 8E0;"),  #99 (line in Coconut source)
    "Z": (73.7467, 2.5, "6E(0 (E6E (060"),  #100 (line in Coconut source)
    "[": (46.1133, 7.78, "(I() )I)) (I/I ()/)"),  #101 (line in Coconut source)
    "\\": (78.2067, 5.84, "(E6-"),  #102 (line in Coconut source)
    "]": (46.3933, 4.44, ".I.) /I/) (I/I ()/)"),  #103 (line in Coconut source)
    "^": (90.2305, 5.98, "0G(9 0G89"),  #104 (line in Coconut source)
    "_": (104.062, -1.1, "()>)>*(*()"),  #105 (line in Coconut source)
    "`": (83.5714, 28.26, ")E.? )E(D.?"),  #106 (line in Coconut source)
    "a": (66.6029, 6.68, "4>40 4;2=0>->+=);(8(6)3+1-0002143"),  #107 (line in Coconut source)
    "b": (70.4629, 8.76, "(E(0 (;*=,>/>1=3;48463311/0,0*1(3"),  #108 (line in Coconut source)
    "c": (68.9229, 5.52, "4;2=0>->+=);(8(6)3+1-0002143"),  #109 (line in Coconut source)
    "d": (70.2629, 4.64, "4E40 4;2=0>->+=);(8(6)3+1-0002143"),  #110 (line in Coconut source)
    "e": (68.5229, 5.72, "(8484:3<2=0>->+=);(8(6)3+1-0002143"),  #111 (line in Coconut source)
    "f": (38.6552, 0.68, "0E.E,D+A+0 (>/>"),  #112 (line in Coconut source)
    "g": (70.9829, 5.36, "4>4.3+2*0)-)+* 4;2=0>->+=);(8(6)3+1-0002143"),  #113 (line in Coconut source)
    "h": (71.021, 9.6, "(E(0 (:+=->0>2=3:30"),  #114 (line in Coconut source)
    "i": (28.8638, 10.02, "(E)D*E)F(E )>)0"),  #115 (line in Coconut source)
    "j": (36.2314, -1.66, ",E-D.E-F,E ->--,**)()"),  #116 (line in Coconut source)
    "k": (62.521, 9.6, "(E(0 2>(4 ,830"),  #117 (line in Coconut source)
    "l": (19.34, 10.02, "(E(0"),  #118 (line in Coconut source)
    "m": (123.962, 9.6, "(>(0 (:+=->0>2=3:30 3:6=8>;>==>:>0"),  #119 (line in Coconut source)
    "n": (70.881, 9.18, "(>(0 (:+=->0>2=3:30"),  #120 (line in Coconut source)
    "o": (71.7448, 4.98, "->+=);(8(6)3+1-000214356584;2=0>->"),  #121 (line in Coconut source)
    "p": (70.8029, 9.46, "(>() (;*=,>/>1=3;48463311/0,0*1(3"),  #122 (line in Coconut source)
    "q": (70.7429, 4.84, "4>4) 4;2=0>->+=);(8(6)3+1-0002143"),  #123 (line in Coconut source)
    "r": (49.4952, 9.46, "(>(0 (8);+=->0>"),  #124 (line in Coconut source)
    "s": (62.321, 4.7, "3;2=/>,>)=(;)9+80726343321/0,0)1(3"),  #125 (line in Coconut source)
    "t": (39.3152, 0.54, "+E+4,1.000 (>/>"),  #126 (line in Coconut source)
    "u": (71.161, 9.46, "(>(4)1+0.00134 3>30"),  #127 (line in Coconut source)
    "v": (60.6029, 1.8, "(>.0 4>.0"),  #128 (line in Coconut source)
    "w": (80.4905, 2.5, "(>,0 0>,0 0>40 8>40"),  #129 (line in Coconut source)
    "x": (56.401, 1.66, "(>30 3>(0"),  #130 (line in Coconut source)
    "y": (66.0648, 1.8, ")>/0 5>/0-,+*))()"),  #131 (line in Coconut source)
    "z": (61.821, 4.44, "3>(0 (>3> (030"),  #132 (line in Coconut source)
    "{": (  #133 (line in Coconut source)
        41.6295,  #134 (line in Coconut source)
        7.38,  #135 (line in Coconut source)
        "-I+H*G)E)C*A+@,>,<*: +H*F*D+B,A-?-=,;(9,7-5-3,1+0*.*,+* *8,6,4+2*1)/)-*++*-)"),  #136 (line in Coconut source)
    "|": (23.78, 11.54, "(I()"),  #138 (line in Coconut source)
    "}": (  #139 (line in Coconut source)
        41.4695,  #140 (line in Coconut source)
        9.18,  #141 (line in Coconut source)
        "(I*H+G,E,C+A*@)>)<+: *H+F+D*B)A(?(=);-9)7(5(3)1*0+.+,** +8)6)4*2+1,/,-++**()"),  #142 (line in Coconut source)
    "~": (91.2743, 2.92, "(6(8);+<-</;38577798:: (8):+;-;/:37567697:::<"),  #144 (line in Coconut source)
    "\x7f": (66.6667, 0, "3E+) .>+=);(8(5)3+1.000315366695;3=0>.>")}  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


def _point(start: float, right: str, up: str) -> Point:  #149 (line in Coconut source)
    return (start + (ord(right) - ord("(")) * _STEP, (ord(up) - ord("0")) * _STEP)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_point)  #149 (line in Coconut source)


@memoize(None)  #153 (line in Coconut source)
@_coconut_lazy_annotated  #154 (line in Coconut source)
def _lines_of(char: str) -> _coconut.typing.Sequence[Path]:  #154 (line in Coconut source)
    """The lines of a character that starts at the origin."""  #155 (line in Coconut source)
    _coconut_where___0, _coconut_where_start_0, _coconut_where_lines_0 = _ROMAN[char]  #160 (line in Coconut source)


    return [  #156 (line in Coconut source)
        [_point(_coconut_where_start_0, right, up) for right, up in groupsof(2, drawn)]  #157 (line in Coconut source)
        for drawn in _coconut_where_lines_0.split()]  #158 (line in Coconut source)


def _moved(dx: float, dy: float, path: Path) -> Path:  #163 (line in Coconut source)
    return [(x + dx, y + dy) for x, y in path]  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #163 (line in Coconut source)


def _row(y: float, s: str) -> _coconut.typing.Sequence[Path]:  #168 (line in Coconut source)
    """The lines of a line of text."""  #169 (line in Coconut source)
    _coconut_where_known_0 = [c for c in s if c in _ROMAN]  #175 (line in Coconut source)


    return [  #170 (line in Coconut source)
        _moved(x, y, path)  #171 (line in Coconut source)
        for x, char in zip(scan((_coconut.operator.add), map(lambda c: _ROMAN[c][0], _coconut_where_known_0), 0.0), _coconut_where_known_0)  #172 (line in Coconut source)
        for path in _lines_of(char)]  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #168 (line in Coconut source)


def strokes(s: str) -> _coconut.typing.Sequence[Path]:  #178 (line in Coconut source)
    """The lines that a text is made of. Characters that aren't in ASCII aren't there."""  #179 (line in Coconut source)
    return [  #180 (line in Coconut source)
        path  #181 (line in Coconut source)
        for i, row in enumerate(s.split("\n"))  #182 (line in Coconut source)
        for path in _row(-i * _LINE_HEIGHT, row)]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokes)  #178 (line in Coconut source)


def textWidth(s: str) -> float:  #187 (line in Coconut source)
    """How wide a line of text is, which Haskell's gloss doesn't tell."""  #188 (line in Coconut source)
    return sum((_ROMAN[c][0] for c in s if c in _ROMAN))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWidth)  #187 (line in Coconut source)


__all__ = ["strokes", "textWidth"]  #192 (line in Coconut source)
