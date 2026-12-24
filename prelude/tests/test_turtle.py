#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20a668e5

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_turtle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Turtle, whose patterns and file paths are tested as the turtle
package's documentation and own tests do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import os  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)
import threading  #8 (line in Coconut source)
import time as python_time  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

import pytest  #12 (line in Coconut source)

from prelude import IO  #14 (line in Coconut source)
from prelude import Just  #14 (line in Coconut source)
from prelude import Left  #14 (line in Coconut source)
from prelude import Right  #14 (line in Coconut source)
from prelude import Unit  #14 (line in Coconut source)
from prelude import nothing  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.Control.Monad.Managed import runManaged  #15 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)
from prelude.Turtle import *  # NOQA  #20 (line in Coconut source)
from prelude.Turtle import testdir as is_dir  #21 (line in Coconut source)
from prelude.Turtle import testfile as is_file  #21 (line in Coconut source)
from prelude.Turtle import testpath as is_there  #21 (line in Coconut source)
from prelude.Turtle import _coconut_op_U2e_U26_U26_U2e  #22 (line in Coconut source)
from prelude.Turtle import _coconut_op_U2e_U7c_U7c_U2e  #22 (line in Coconut source)
from prelude.Control import Foldl  #23 (line in Coconut source)
import prelude.Turtle as Sh  #24 (line in Coconut source)


# (pytest takes these for tests)
testdir.__test__ = testfile.__test__ = testpath.__test__ = False  # type: ignore  # NOQA (pytest reads it)  #28 (line in Coconut source)

run = unsafePerformIO  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _values(s):  #33 (line in Coconut source)
    return _coconut_tail_call_of(run)(Sh.fold(s, Foldl.list))  #33 (line in Coconut source)



_cat = text("cat")  #36 (line in Coconut source)


@pytest.mark.parametrize("p, t, found", [  #39 (line in Coconut source)
    (text("can") + "cat", "cat", ["cat",]),  #40 (line in Coconut source)
    ("can" + text("cat"), "can", ["can",]),  #41 (line in Coconut source)
    (text("can") + "cat", "dog", []),  #42 (line in Coconut source)
    (sepBy(decimal, ","), "1,2,3", [[1, 2, 3],]),  #43 (line in Coconut source)
    (sepBy(decimal, char(",")), "", [[],]),  #44 (line in Coconut source)
    (sepBy1(decimal, ","), "1,2,3", [[1, 2, 3],]),  #45 (line in Coconut source)
    (sepBy1(decimal, ","), "", []),  #46 (line in Coconut source)
    (prefix(star(anyChar)), "123", ["123", "12", "1", ""]),  #47 (line in Coconut source)
    (anyChar, "1", ["1",]),  #48 (line in Coconut source)
    (anyChar, "", []),  #49 (line in Coconut source)
    (eof, "1", []),  #50 (line in Coconut source)
    (eof, "", [(),]),  #51 (line in Coconut source)
    (satisfy(_coconut_complex_partial(_coconut.operator.eq, {1: "1"}, 2, ())), "1", ["1",]),  #52 (line in Coconut source)
    (satisfy(_coconut_complex_partial(_coconut.operator.eq, {1: "2"}, 2, ())), "1", []),  #53 (line in Coconut source)
    (notChar("2"), "1", ["1",]),  #54 (line in Coconut source)
    (notChar("1"), "1", []),  #55 (line in Coconut source)
    ("123", "123", ["123",]),  #56 (line in Coconut source)
    (asciiCI("abc"), "ABC", ["ABC",]),  #57 (line in Coconut source)
    (asciiCI("é"), "É", []),  #58 (line in Coconut source)
    (oneOf("1a"), "1", ["1",]),  #59 (line in Coconut source)
    (oneOf("2a"), "1", []),  #60 (line in Coconut source)
    (noneOf("2a"), "1", ["1",]),  #61 (line in Coconut source)
    (noneOf("1a"), "1", []),  #62 (line in Coconut source)
    (space, " ", [" ",]),  #63 (line in Coconut source)
    (spaces, "  ", ["  ",]),  #64 (line in Coconut source)
    (spaces, "", ["",]),  #65 (line in Coconut source)
    (spaces1, "  ", ["  ",]),  #66 (line in Coconut source)
    (spaces1, "", []),  #67 (line in Coconut source)
    (tab, "\t", ["\t",]),  #68 (line in Coconut source)
    (newline, "\n", ["\n",]),  #69 (line in Coconut source)
    (crlf, "\r\n", ["\r\n",]),  #70 (line in Coconut source)
    (crlf, "\n\r", []),  #71 (line in Coconut source)
    (upper, "a", []),  #72 (line in Coconut source)
    (lower, "a", ["a",]),  #73 (line in Coconut source)
    (alphaNum, ".", []),  #74 (line in Coconut source)
    (letter, "1", []),  #75 (line in Coconut source)
    (digit, "1", ["1",]),  #76 (line in Coconut source)
    (digit, "a", []),  #77 (line in Coconut source)
    (hexDigit, "F", ["F",]),  #78 (line in Coconut source)
    (hexDigit, "g", []),  #79 (line in Coconut source)
    (octDigit, "9", []),  #80 (line in Coconut source)
    (decimal, "123", [123,]),  #81 (line in Coconut source)
    (decimal, "-123", []),  #82 (line in Coconut source)
    (signed(decimal), "+123", [123,]),  #83 (line in Coconut source)
    (signed(decimal), "-123", [-123,]),  #84 (line in Coconut source)
    (signed(decimal), "123", [123,]),  #85 (line in Coconut source)
    (invert("A"), "A", []),  #86 (line in Coconut source)
    (invert("A"), "B", [(),]),  #87 (line in Coconut source)
    (invert("A"), "AA", [(),]),  #88 (line in Coconut source)
    (once(char("1")), "1", ["1",]),  #89 (line in Coconut source)
    (once(char("1")), "", []),  #90 (line in Coconut source)
    ("A", "ABC", []),  #91 (line in Coconut source)
    (prefix("A"), "ABC", ["A",]),  #92 (line in Coconut source)
    (suffix("C"), "ABC", ["C",]),  #93 (line in Coconut source)
    (has("B"), "ABC", ["B",]),  #94 (line in Coconut source)
    (begins("A"), "ABC", ["ABC",]),  #95 (line in Coconut source)
    (begins(fmap(const("1"), text("A"))), "ABC", ["1BC",]),  #96 (line in Coconut source)
    (ends("C"), "ABC", ["ABC",]),  #97 (line in Coconut source)
    (ends(fmap(const("1"), text("C"))), "ABC", ["AB1",]),  #98 (line in Coconut source)
    (contains("B"), "ABC", ["ABC",]),  #99 (line in Coconut source)
    (contains(fmap(const("1"), text("B"))), "ABC", ["A1C",]),  #100 (line in Coconut source)
    (star(anyChar), "123", ["123",]),  #101 (line in Coconut source)
    (star(anyChar), "", ["",]),  #102 (line in Coconut source)
    (plus(digit), "123", ["123",]),  #103 (line in Coconut source)
    (plus(digit), "", []),  #104 (line in Coconut source)
    (star(text("ab") + "c"), "abcab", ["abcab",]),  #105 (line in Coconut source)
    (prefix(selfless(some(anyChar))), "123", [["1",], ["1", "2"], ["1", "2", "3"]]),  #106 (line in Coconut source)
    (prefix(some(anyChar)), "123", [["1", "2", "3"], ["1", "2"], ["1",]]),  #107 (line in Coconut source)
    (choice(["cat", "dog", "egg"]), "egg", ["egg",]),  #108 (line in Coconut source)
    (choice(["cat", "dog", "egg"]), "fan", []),  #109 (line in Coconut source)
    (count(3, anyChar), "123", [["1", "2", "3"],]),  #110 (line in Coconut source)
    (count(4, anyChar), "123", []),  #111 (line in Coconut source)
    (lowerBounded(5, dot), "123", []),  #112 (line in Coconut source)
    (lowerBounded(2, dot), "123", [["1", "2", "3"],]),  #113 (line in Coconut source)
    (upperBounded(5, dot), "123", [["1", "2", "3"],]),  #114 (line in Coconut source)
    (upperBounded(2, dot), "123", []),  #115 (line in Coconut source)
    (liftA2((_coconut_comma_op), upperBounded(2, dot), chars), "123", [(["1", "2"], "3"), (["1",], "23")]),  #116 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat" * 3, [["cat",] * 3,]),  #117 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat", []),  #118 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat" * 6, []),  #119 (line in Coconut source)
    (bounded(3, 2, "cat"), "cat" * 3, []),  #120 (line in Coconut source)
    (option("1") * "2", "12", ["12",]),  #121 (line in Coconut source)
    (option("1") * "2", "2", ["2",]),  #122 (line in Coconut source)
    (option("1"), "", ["",]),  #123 (line in Coconut source)
    (between("(", char(")"), star(anyChar)), "(123)", ["123",]),  #124 (line in Coconut source)
    (between("(", ")", star(anyChar)), "(123", []),  #125 (line in Coconut source)
    (skip(anyChar), "1", [(),]),  #126 (line in Coconut source)
    (skip(anyChar), "", []),  #127 (line in Coconut source)
    (within(2, decimal), "12", [12,]),  #128 (line in Coconut source)
    (within(2, decimal), "1", [1,]),  #129 (line in Coconut source)
    (within(2, decimal), "123", []),  #130 (line in Coconut source)
    (fixed(2, decimal), "12", [12,]),  #131 (line in Coconut source)
    (fixed(2, decimal), "1", []),  #132 (line in Coconut source)
    (many(fmap(const(()), chars)), "", [[],]),  #133 (line in Coconut source)
    (chars1, "", []),  #134 (line in Coconut source)
    ((_coconut_op_U3c_U3e)(chars, "b"), "ab", ["ab",])])  #135 (line in Coconut source)
def test_match(p, t, found):  #137 (line in Coconut source)
    assert match_(p, t) == found  #138 (line in Coconut source)



def test_pattern_blocks():  #141 (line in Coconut source)
    @do  #142 (line in Coconut source)
    async def bitmap() -> Pattern[(_coconut.typing.Tuple[int, int, T.List[T.List[int]]])]:  #143 (line in Coconut source)
        await text("P1\n")  #144 (line in Coconut source)
        width = await decimal  #145 (line in Coconut source)
        await space  #146 (line in Coconut source)
        height = await decimal  #147 (line in Coconut source)
        await newline  #148 (line in Coconut source)
        rows = await count(height, (count(width, fixed(1, decimal))).__bind__(lambda row: fmap(const(row), newline)))  #149 (line in Coconut source)
        return pure((width, height, rows))  #150 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmap, None, lambda: {"Pattern": lambda: Pattern, "_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #142 (line in Coconut source)


    assert match_(bitmap(), "P1\n3 2\n010\n101\n") == [(3, 2, [[0, 1, 0], [1, 0, 1]]),]  #152 (line in Coconut source)



def test_long_text():  #155 (line in Coconut source)
# (without a frame for each character)
    assert (  #157 (line in Coconut source)
        matches(has("needle"), "hay" * 10000 + "needle")  #158 (line in Coconut source)
        and len(match_(many(text("a") + "b"), "ab" * 5000)[0]) == 10000)  #159 (line in Coconut source)



@pytest.mark.parametrize("path, before, after", [("", "", nothing), ("foo", "foo", nothing), ("foo.", "foo", Just(""))] + [  #163 (line in Coconut source)
    ("foo.a", "foo", Just("a")), ("foo.a/", "foo.a/", nothing), ("foo.a/bar", "foo.a/bar", nothing),  #164 (line in Coconut source)
    ("foo.a/bar.b", "foo.a/bar", Just("b")), ("foo.a/bar.b.c", "foo.a/bar.b", Just("c"))])  #165 (line in Coconut source)
def test_split_extension(path, before, after):  #167 (line in Coconut source)
    assert splitExtension(path) == (before, after)  #168 (line in Coconut source)



@pytest.mark.parametrize("func, cases", [  #171 (line in Coconut source)
    (root, {"": "", "/": "/", "/foo": "/", "foo": ""}),  #172 (line in Coconut source)
    (directory, {  #173 (line in Coconut source)
        "": "./", "/": "/", "/foo/bar": "/foo/", "/foo/bar/": "/foo/bar/", ".": "./", "..": "../", "../foo": "../",  #174 (line in Coconut source)
        "../foo/": "../foo/", "foo": "./", "foo/bar": "foo/"}),  #175 (line in Coconut source)
    (parent, {  #177 (line in Coconut source)
        "": "./",  #178 (line in Coconut source)
        ".": "./",  #179 (line in Coconut source)
        "..": "./",  #180 (line in Coconut source)
        "/..": "/",  #181 (line in Coconut source)
        "/.": "/",  #182 (line in Coconut source)
        "./.": "./",  #183 (line in Coconut source)
        "./..": "./",  #184 (line in Coconut source)
        "../..": "../",  #185 (line in Coconut source)
        "../.": "../",  #186 (line in Coconut source)
        "/": "/", "foo": "./", "./foo": "./", "foo/bar": "./foo/", "foo/bar/": "./foo/", "./foo/bar": "./foo/",  #187 (line in Coconut source)
        "/foo": "/", "/foo/bar": "/foo/"}),  #188 (line in Coconut source)
    (filename, {  #190 (line in Coconut source)
        "": "", ".": "", "..": "", "/": "", "/foo/": "", "/foo/bar": "bar", "/foo/bar.txt": "bar.txt"}),  #191 (line in Coconut source)
    (dirname, {  #193 (line in Coconut source)
        "": "", "/": "", "foo": "", "..": "..", "foo/bar": "foo", "foo/bar/": "bar", "foo/bar/baz.txt": "bar",  #194 (line in Coconut source)
        "foo.d/bar": "foo.d"}),  #195 (line in Coconut source)
    (basename, {  #197 (line in Coconut source)
        "..": "", "/": "", ".": "", ".txt": ".txt", "foo.txt": "foo", "foo/bar.txt": "bar", "/foo/bar": "bar",  #198 (line in Coconut source)
        "/foo/bar.txt": "bar"}),  #199 (line in Coconut source)
    (absolute, {"/": True, "/foo/bar": True, "": False, "foo/bar": False}),  #201 (line in Coconut source)
    (relative, {"/": False, "/foo/bar": False, "": True, "foo/bar": True}),  #202 (line in Coconut source)
    (collapse, {"foo/../bar": "foo/../bar", "foo/bar": "foo/bar", "foo/./bar": "foo/bar"}),  #203 (line in Coconut source)
    (splitDirectories, {  #204 (line in Coconut source)
        "": [], ".": ["./",], "..": ["../",], "foo/..": ["foo/", "../"], "foo/.": ["foo/", "./"], "/": ["/",],  #205 (line in Coconut source)
        "/a": ["/", "a"], "/ab/cd": ["/", "ab/", "cd"], "/ab/cd/": ["/", "ab/", "cd/"], "ab/cd": ["ab/", "cd"],  #206 (line in Coconut source)
        "ab/cd/": ["ab/", "cd/"], "ab/cd.txt": ["ab/", "cd.txt"], "ab/cd/.txt": ["ab/", "cd/", ".txt"],  #207 (line in Coconut source)
        "ab/./cd": ["ab/", "./", "cd"]})])  #208 (line in Coconut source)
def test_paths(func, cases):  #211 (line in Coconut source)
    assert {path: func(path) for path in cases} == cases  #212 (line in Coconut source)



@pytest.mark.parametrize("paths, prefix_", [  #215 (line in Coconut source)
    ([], ""), ([".", "."], "./"), ([".", ".."], ""), (["foo/bar", "foo/baz"], "foo/"),  #216 (line in Coconut source)
    (["foo/a.b.c", "foo/a.b.d"], "foo/a.b"), (["foo/", "bar/"], "")])  #217 (line in Coconut source)
def test_common_prefix(paths, prefix_):  #219 (line in Coconut source)
    assert commonPrefix(paths) == prefix_  #220 (line in Coconut source)



@pytest.mark.parametrize("before, path, rest", [  #223 (line in Coconut source)
    ("", "", Just("")), ("", "/", Just("/")), ("/", "/", Just("")), ("/", "/foo", Just("foo")),  #224 (line in Coconut source)
    ("./", "./foo", Just("foo")), ("./", "./foo.ext", Just("foo.ext")), ("/", "/foo/bar", Just("foo/bar")),  #225 (line in Coconut source)
    ("/foo/", "/foo/bar", Just("bar")), ("/foo/", "/foo/bar/baz", Just("bar/baz")),  #226 (line in Coconut source)
    ("/foo/bar", "/foo/bar.txt", Just(".txt")), ("/foo/bar.txt", "/foo/bar.txt.gz", Just(".gz")),  #227 (line in Coconut source)
    ("/foo", "/foo/bar", nothing), ("/foo/bar/baz", "/foo", nothing), ("/foo/baz/", "/foo/bar/qux", nothing),  #228 (line in Coconut source)
    ("/foo/bar/baz", "/foo/bar/qux", nothing)])  #229 (line in Coconut source)
def test_strip_prefix(before, path, rest):  #231 (line in Coconut source)
    assert stripPrefix(before, path) == rest  #232 (line in Coconut source)



def test_format(capsys):  #235 (line in Coconut source)
    assert Sh.format("This is a " + s % " string that takes " % d % " arguments", "format", 2) == (  #236 (line in Coconut source)
        "This is a format string that takes 2 arguments")  #237 (line in Coconut source)
    assert [Sh.format(fmt, x_) for fmt, x_ in [  #239 (line in Coconut source)
        (w, Just("a")),  #240 (line in Coconut source)
        (d, -25),  #241 (line in Coconut source)
        (u, 25),  #242 (line in Coconut source)
        (o, 25),  #243 (line in Coconut source)
        (x, 25),  #244 (line in Coconut source)
        (f, 25.1),  #245 (line in Coconut source)
        (e, 25.1),  #246 (line in Coconut source)
        (g, 25.1),  #247 (line in Coconut source)
        (g, 123456789.0),  #248 (line in Coconut source)
        (fp, "a/b")  #249 (line in Coconut source)
        ]] == ['Just "a"', "-25", "25", "31", "19", "25.100000", "2.510000e1", "25.100000", "1.234568e8", "a/b"]  #250 (line in Coconut source)
    run(printf("Hello, " + s % "!\n", "world"))  #251 (line in Coconut source)
    run(eprintf(d % "\n", 1))  #252 (line in Coconut source)
    assert capsys.readouterr() == ("Hello, world!\n", "1\n")  #253 (line in Coconut source)
    assert [Sh.format(sz, n) for n in (B(3), KB(1) + B(30), MB(2) + KB(387), TB(5), KiB(1))] == [  #254 (line in Coconut source)
        "3 B", "1.030 KB", "2.387 MB", "5.000 TB", "1.024 KB"]  #255 (line in Coconut source)



def test_lines():  #259 (line in Coconut source)
    assert textToLines("a\nb\n") == ["a", "b", ""] and linesToText(["a", "b"]) == "a\nb\n"  #260 (line in Coconut source)
    assert textToLine("a\nb") == nothing and textToLine("a") == Just("a")  #261 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Sh.line("a\nb"))), NewlineForbidden)  #262 (line in Coconut source)



def test_shell():  #265 (line in Coconut source)
    @do  #266 (line in Coconut source)
    async def pairs() -> Shell[(_coconut.typing.Tuple[int, str])]:  #267 (line in Coconut source)
        n = await select([1, 2])  #268 (line in Coconut source)
        c = await ((alt)(select("ab"), pure("z")))  #269 (line in Coconut source)
        await guard(not (n == 2 and c == "a"))  #270 (line in Coconut source)
        return pure((n, c))  #271 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, lambda: {"Shell": lambda: Shell, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #266 (line in Coconut source)


    assert _values(pairs()) == [(1, "a"), (1, "b"), (1, "z"), (2, "b"), (2, "z")]  #273 (line in Coconut source)
    assert _values((_coconut_op_U3c_U3e)(select(["a", "b"]), select(["x", "y"]))) == ["ax", "ay", "bx", "by"]  #274 (line in Coconut source)
    assert _values(cat([select([1,]), empty, pure(2)])) == [1, 2]  #275 (line in Coconut source)
    assert run(Sh.fold(select(range(5)), liftA2((_coconut_comma_op), Foldl.sum, Foldl.length))) == (10, 5)  #276 (line in Coconut source)
    assert run(foldIO(select([1, 2]), Foldl.generalize(Foldl.sum))) == 3  #277 (line in Coconut source)



def test_view(capsys):  #280 (line in Coconut source)
    run(view(select([Just("a"), nothing])))  #281 (line in Coconut source)
    run(stdout(select(["x", "y"])))  #282 (line in Coconut source)
    run(stderr(pure("z")))  #283 (line in Coconut source)
    assert capsys.readouterr() == ('Just "a"\nNothing\nx\ny\n', "z\n")  #284 (line in Coconut source)



def test_stopping():  #287 (line in Coconut source)
# only as much as is asked for is done
    seen: T.List[int] = []  #289 (line in Coconut source)
    numbers = select(range(10**9)).__bind__(lambda n: liftIO(IO(lambda: seen.append(n) or n)))  #290 (line in Coconut source)
    assert _values(limit(3, numbers)) == [0, 1, 2] == seen  #291 (line in Coconut source)
    assert _values(limitWhile(((lambda _: _ < 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ < 2)), select(range(10**9)))) == [0, 1]  #292 (line in Coconut source)
# the outer Shell goes on
    twice = select("ab").__bind__(lambda c: limit(2, yes).__fmap__(lambda y: c + y))  #294 (line in Coconut source)
    assert _values(twice) == ["ay", "ay", "by", "by"] == _values(limit(4, (alt)(twice, yes)))  #295 (line in Coconut source)
    assert _values(limit(0, yes)) == []  #296 (line in Coconut source)



def test_changing_shells():  #299 (line in Coconut source)
    xs = select([1, 1, 2, 1, 3, 3])  #300 (line in Coconut source)
    assert _values(uniq(xs)) == [1, 2, 1, 3] and _values(nub(xs)) == [1, 2, 3]  #301 (line in Coconut source)
    assert _values(uniqOn(((lambda _: _ // 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ // 2)), xs)) == [1, 2, 1, 3] and _values(nubOn(((lambda _: _ % 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ % 2)), xs)) == [1, 2]  #302 (line in Coconut source)
    assert _values(nl(select("ab"))) == [(0, "a"), (1, "b")]  #303 (line in Coconut source)
    assert run(Sh.sort(xs)) == [1, 1, 1, 2, 3, 3] and run(sortOn((_coconut_minus), uniq(xs))) == [3, 2, 1, 1]  #304 (line in Coconut source)
    assert _values(header(select("abc"))) == [Sh.Header("a"), Row("a", "b"), Row("a", "c")]  #305 (line in Coconut source)
    assert _values(toLines(select(["a", "b\nc", "", "d\n", "\ne"]))) == ["ab", "cd", "", "e"]  #306 (line in Coconut source)
    assert run(single(pure(1))) == 1 and "there were 2" in str(raised(_coconut_implicit_lambda(lambda _=None: run(single(select([1, 2]))))))  #307 (line in Coconut source)
    assert [run(Sh.fold(select(["a b", "c"]), count_)) for count_ in (countChars, countWords, countLines)] == [6, 3, 2]  #308 (line in Coconut source)
    assert cut(plus(space), "a  b c") == ["a", "b", "c"] and cut(",", "a,,b,") == ["a", "", "b", ""]  #309 (line in Coconut source)



def test_grep_and_sed():  #312 (line in Coconut source)
    lines = select(["concatenate", "dog"])  #313 (line in Coconut source)
    assert _values(grep(has("cat"), lines)) == ["concatenate",] and _values(grep("dog", lines)) == ["dog",]  #314 (line in Coconut source)
    dog = fmap(const("dog"), _cat)  #315 (line in Coconut source)
    assert _values(sed(dog, pure("cat concatenate"))) == ["dog condogenate",]  #316 (line in Coconut source)
    assert _values(sed(fmap(const("\n"), _cat), pure("a cat"))) == ["a ", ""]  #317 (line in Coconut source)
    assert _values(sedPrefix(dog, select(["cats", "a cat"]))) == ["dogs", "a cat"]  #318 (line in Coconut source)
    assert _values(sedSuffix(dog, select(["cats", "a cat"]))) == ["cats", "a dog"]  #319 (line in Coconut source)
    assert _values(sedEntire(dog, select(["cats", "cat"]))) == ["cats", "dog"]  #320 (line in Coconut source)
    assert "empty string" in str(raised(_coconut_implicit_lambda(lambda _=None: _values(sed(chars, lines)))))  #321 (line in Coconut source)



def test_paste():  #324 (line in Coconut source)
    assert _values(paste(select([1, 2, 3]), select("ab"))) == [(1, "a"), (2, "b")]  #325 (line in Coconut source)
    assert _values(paste(select([1,]), yes)) == [(1, "y"),] == _values(limit(1, paste(endless.__fmap__(const(1)), yes)))  #326 (line in Coconut source)
    fails = (alt)(select([1,]), liftIO(IO(lambda: 1 / 0)))  #327 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: _values(paste(select([1, 2, 3]), fails)))), ZeroDivisionError)  #328 (line in Coconut source)



def test_parallel():  #331 (line in Coconut source)
    barrier = threading.Barrier(3, timeout=10)  #332 (line in Coconut source)
    assert _values(parallel(map(lambda n: IO(lambda: barrier.wait() and n or n), range(3)))) == [0, 1, 2]  #333 (line in Coconut source)


# Files:



@pytest.fixture  #339 (line in Coconut source)
def here(tmp_path):  #340 (line in Coconut source)
    before = os.getcwd()  #341 (line in Coconut source)
    os.chdir(tmp_path)  #342 (line in Coconut source)
    yield str(tmp_path)  #343 (line in Coconut source)
    os.chdir(before)  #344 (line in Coconut source)



def test_files(here):  #347 (line in Coconut source)
    run(output("a.txt", select(["one", "two"])))  #348 (line in Coconut source)
    run(append("a.txt", pure("three")))  #349 (line in Coconut source)
    assert open("a.txt").read() == "one\ntwo\nthree\n" == run(strict(Sh.input("a.txt")))  #350 (line in Coconut source)
    assert _values(limit(1, Sh.input("a.txt"))) == ["one",]  #351 (line in Coconut source)
    run(cp("a.txt", "b.txt"))  #352 (line in Coconut source)
    run(mv("b.txt", "c.txt"))  #353 (line in Coconut source)
    assert [run(is_file(path)) for path in ("a.txt", "b.txt", "c.txt", ".")] == [True, False, True, False]  #354 (line in Coconut source)
    run(inplace(fmap(const("2"), text("two")), "a.txt"))  #355 (line in Coconut source)
    assert open("a.txt").read() == "one\n2\nthree\n" and sorted(os.listdir()) == ["a.txt", "c.txt"]  #356 (line in Coconut source)
    run(rm("c.txt"))  #357 (line in Coconut source)
    assert not run(is_there("c.txt")) and run(is_there(".")) and run(is_dir("."))  #358 (line in Coconut source)
    assert run(du("a.txt")) == B(12)  #359 (line in Coconut source)
    run(touch("new"))  #360 (line in Coconut source)
    os.utime("new", (0, 0))  #361 (line in Coconut source)
    run(touch("new"))  #362 (line in Coconut source)
    now = run(date)  #363 (line in Coconut source)
    assert (now - run(datefile("new"))).total_seconds() < 10  #364 (line in Coconut source)
    os.utime("new", (0, 0))  #365 (line in Coconut source)
    assert run(cmax(now, "new")) and not run(cmin(now, "new"))  #366 (line in Coconut source)
    assert (nominalDiffTimeToSeconds)(Sh.modificationTime(run(stat("new")))) == 0  #367 (line in Coconut source)



def test_directories(here):  #370 (line in Coconut source)
    run(mktree("src/directory/deep"))  #371 (line in Coconut source)
    run(touch("src/directory/file.py"))  #372 (line in Coconut source)
    run(touch("src/top.txt"))  #373 (line in Coconut source)
    run(symlink("top.txt", "src/link"))  #374 (line in Coconut source)
    run(symlink("directory", "src/linked"))  #375 (line in Coconut source)
    run(symlink("nowhere", "src/broken"))  #376 (line in Coconut source)
    assert sorted(_values(ls("src"))) == ["src/broken", "src/directory", "src/link", "src/linked", "src/top.txt"]  #377 (line in Coconut source)
    assert len(_values(lstree("src"))) == 9  #378 (line in Coconut source)
    assert sorted(_values(lsdepth(2, 2, "src"))) == sorted(  #379 (line in Coconut source)
        (os.path.join("src", d_, name) for d_ in ("directory", "linked") for name in ("deep", "file.py")))  #380 (line in Coconut source)
    assert _values(Sh.find(suffix(".py"), "src")) == ["src/directory/file.py",]  #382 (line in Coconut source)
    assert sorted(_values(findtree(ends(".py"), lstree("src")))) == ["src/directory/file.py", "src/linked/file.py"]  #383 (line in Coconut source)
    run(cptree("src", "dest"))  #384 (line in Coconut source)
    assert os.readlink("dest/link") == "top.txt" and os.path.isdir("dest/directory/deep")  #385 (line in Coconut source)
    assert os.readlink("dest/linked") == "directory" and os.readlink("dest/broken") == "nowhere"  #386 (line in Coconut source)
    os.remove("src/broken")  #387 (line in Coconut source)
    run(cptreeL("src/", "copied"))  #388 (line in Coconut source)
    assert not os.path.islink("copied/link") and os.path.isfile("copied/linked/file.py")  #389 (line in Coconut source)
    run(rmtree("dest"))  #390 (line in Coconut source)
    assert run(is_dir("src")) and not run(is_there("dest"))  #391 (line in Coconut source)
    run(mkdir("empty"))  #392 (line in Coconut source)
    run(rmdir("empty"))  #393 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: _values(ls("empty")))), FileNotFoundError)  #394 (line in Coconut source)
    assert run(readlink("src/link")) == "top.txt" and run(realpath("src/link")) == os.path.realpath("src/top.txt")  #395 (line in Coconut source)



def test_permissions(here):  #398 (line in Coconut source)
    run(touch("a"))  #399 (line in Coconut source)
    assert run(chmod(rox, "a")) == Permissions(True, False, True) and os.stat("a").st_mode & 0o700 == 0o500  #400 (line in Coconut source)
# (root can write to it anyway)
    run(chmod(_coconut_base_compose(nonwritable, (nonexecutable, 0, False)), "a"))  #402 (line in Coconut source)
    run(touch("b"))  #403 (line in Coconut source)
    run(copymod("a", "b"))  #404 (line in Coconut source)
    assert os.stat("b").st_mode & 0o700 == 0o400  #405 (line in Coconut source)
    run(setmod(Permissions(True, True, False), "b"))  #406 (line in Coconut source)
    assert os.stat("b").st_mode & 0o700 == 0o600  #407 (line in Coconut source)



def test_resources(here):  #410 (line in Coconut source)
    @do  #411 (line in Coconut source)
    async def script() -> Shell[str]:  #412 (line in Coconut source)
        directory_ = await mktempdir(".", "work")  #413 (line in Coconut source)
        await pushd(directory_)  #414 (line in Coconut source)
        await output("x", select(["1", "2"]))  #415 (line in Coconut source)
        line_ = await Sh.input("x")  #416 (line in Coconut source)
        return pure(line_ + os.path.basename(os.getcwd())[:4])  #417 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(script, None, lambda: {"Shell": lambda: Shell, "str": lambda: str})  #411 (line in Coconut source)


    assert _values(script()) == ["1work", "2work"] and os.getcwd() == os.path.realpath(here) and os.listdir() == []  #419 (line in Coconut source)



def test_environment(monkeypatch):  #422 (line in Coconut source)
    monkeypatch.setenv("TURTLE_TEST", "x")  #423 (line in Coconut source)
    run(export("TURTLE_TEST", "y"))  #424 (line in Coconut source)
    assert run(need("TURTLE_TEST")) == Just("y") and ("TURTLE_TEST", "y") in run(env)  #425 (line in Coconut source)
    run(unset("TURTLE_TEST"))  #426 (line in Coconut source)
    assert run(need("TURTLE_TEST")) == nothing  #427 (line in Coconut source)
    assert run(pwd) == os.getcwd() and run(hostname)  #428 (line in Coconut source)



def test_cache(here):  #431 (line in Coconut source)
    made: T.List[int] = []  #432 (line in Coconut source)
    numbers = cache("numbers", select([1, 2]).__bind__(lambda n: liftIO(IO(lambda: made.append(n) or n))))  #433 (line in Coconut source)
# (an incomplete one isn't used)
    assert _values(limit(1, numbers)) == [1,] and _values(numbers) == [1, 2] == _values(numbers)  #435 (line in Coconut source)
    assert made == [1, 1, 2] and open("numbers").read() == "Just 1\nJust 2\nNothing\n"  #436 (line in Coconut source)
    open("numbers", "w").write("what\n")  #437 (line in Coconut source)
    assert "Invalid data" in str(raised(_coconut_implicit_lambda(lambda _=None: _values(numbers))))  #438 (line in Coconut source)


# Programs:



def test_commands(here):  #444 (line in Coconut source)
    assert run(proc("true", [], empty)) == ExitSuccess() and run(shell("exit 3", empty)) == ExitFailure(3)  #445 (line in Coconut source)
    assert run(procStrict("cat", [], select(["a", "b"]))) == (ExitSuccess(), "a\nb\n")  #446 (line in Coconut source)
    assert run(shellStrict("cat; exit 2", pure("x"))) == (ExitFailure(2), "x\n")  #447 (line in Coconut source)
    assert run(shellStrictWithErr("echo out; echo err >&2", empty)) == (ExitSuccess(), "out\n", "err\n")  #448 (line in Coconut source)
    assert _values(inproc("sort", ["-r",], select(["a", "c", "b"]))) == ["c", "b", "a"]  #449 (line in Coconut source)
    assert sorted(_values(inshellWithErr("echo out; echo err >&2", empty)), key=repr) == [Left("err"), Right("out")]  #450 (line in Coconut source)
    assert _values(inshell("cat", inshell("cat", select(map(str, range(5000)))))) == [str(n) for n in range(5000)]  #451 (line in Coconut source)



def test_failing_commands():  #454 (line in Coconut source)
    failed = raised(_coconut_implicit_lambda(lambda _=None: run(procs("false", ["x",], empty))))  #455 (line in Coconut source)
    assert (isinstance)(failed, ProcFailed) and failed.args == ("false", ["x",], ExitFailure(1))  #456 (line in Coconut source)
    failed_shell = raised(_coconut_implicit_lambda(lambda _=None: run(shells("exit 4", empty))))  #457 (line in Coconut source)
    assert (isinstance)(failed_shell, ShellFailed) and failed_shell.shellExitCode == ExitFailure(4)  #458 (line in Coconut source)
    got: T.List[str] = []  #459 (line in Coconut source)
    with pytest.raises(SystemExit):  #460 (line in Coconut source)
        run(sh(inshell("echo a; exit 5", empty).__fmap__(got.append)))  #461 (line in Coconut source)
    assert got == ["a",]  #462 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: run(proc("cat", [], liftIO(IO(lambda: 1 / 0)))))), ZeroDivisionError)  #463 (line in Coconut source)



def test_commands_that_stop():  #466 (line in Coconut source)
# one that doesn't read its input, and input that never ends
    assert run(proc("true", [], yes)) == ExitSuccess()  #468 (line in Coconut source)
    assert run(procStrict("head", ["-n", "2"], yes)) == (ExitSuccess(), "y\ny\n")  #469 (line in Coconut source)
    start = python_time.monotonic()  #470 (line in Coconut source)
    assert _values(limit(1, inshell("echo a; exec sleep 60", empty))) == ["a",]  #471 (line in Coconut source)
    assert _values(limit(2, inproc("yes", [], empty))) == ["y", "y"]  #472 (line in Coconut source)
    assert _values(limit(1, inshellWithErr("echo a; exec sleep 60", empty))) == [Right("a"),]  #473 (line in Coconut source)
    run(runManaged(with_sleeper()))  #474 (line in Coconut source)
    assert python_time.monotonic() - start < 30  #475 (line in Coconut source)



@do  #478 (line in Coconut source)
async def with_sleeper() -> Managed[Unit]:  #479 (line in Coconut source)
    await fork(shells("while true; do sleep 1; done", empty))  #480 (line in Coconut source)
    await sleep(0.2)  #481 (line in Coconut source)
    return pure(())  #482 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_sleeper)  #478 (line in Coconut source)


def test_fork():  #485 (line in Coconut source)
    @do  #486 (line in Coconut source)
    async def block() -> Managed[Unit]:  #487 (line in Coconut source)
        a = await fork(IO(lambda: 1))  #488 (line in Coconut source)
        await sleep(0.01)  #489 (line in Coconut source)
        return liftIO(wait(a).__fmap__(lambda n: ()))  #490 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(block, None, lambda: {"Managed": lambda: Managed, "Unit": lambda: Unit})  #486 (line in Coconut source)


    run(runManaged(block()))  #492 (line in Coconut source)



def test_exit_codes():  #495 (line in Coconut source)
    ok, bad = IO(lambda: ExitSuccess()), IO(lambda: ExitFailure(1))  #496 (line in Coconut source)
    assert [run(c) for c in ((_coconut_op_U2e_U26_U26_U2e)(ok, bad), (_coconut_op_U2e_U26_U26_U2e)(bad, ok), (_coconut_op_U2e_U7c_U7c_U2e)(ok, bad), (_coconut_op_U2e_U7c_U7c_U2e)(bad, ok))] == [  #497 (line in Coconut source)
        ExitFailure(1), ExitFailure(1), ExitSuccess(), ExitSuccess()]  #498 (line in Coconut source)



def test_which(here, monkeypatch):  #502 (line in Coconut source)
    run(mktree("one"))  #503 (line in Coconut source)
    run(mktree("two"))  #504 (line in Coconut source)
    consume(map(lambda path: open(path, "w").close() or os.chmod(path, 0o755), ["one/tool", "two/tool"]))  #505 (line in Coconut source)
    open("one/plain", "w").close()  #506 (line in Coconut source)
    monkeypatch.setenv("PATH", "missing:one:two")  #507 (line in Coconut source)
    assert _values(whichAll("tool")) == ["one/tool", "two/tool"] and run(which("tool")) == Just("one/tool")  #508 (line in Coconut source)
    assert run(which("plain")) == nothing  #509 (line in Coconut source)



def test_time_and_errors():  #512 (line in Coconut source)
    result, took = run(Sh.time(IO(lambda: python_time.sleep(0.02) or 1)))  #513 (line in Coconut source)
    assert result == 1 and 0.02 <= nominalDiffTimeToSeconds(took) < 5  #514 (line in Coconut source)
    assert "help" in str(raised(_coconut_implicit_lambda(lambda _=None: run(die("help")))))  #515 (line in Coconut source)
    with pytest.raises(SystemExit):  #516 (line in Coconut source)
        run(Sh.exit(ExitFailure(2)))  #517 (line in Coconut source)



def test_options(monkeypatch, capsys):  #520 (line in Coconut source)
    parser = liftA2((_coconut_comma_op), optText("name", "n", "Whom to greet"), argInt("times", "How many times"))  #521 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "--name", "Ann", "3"])  #522 (line in Coconut source)
    assert run(options("Greets somebody", parser)) == ("Ann", 3)  #523 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "-nAnn", "x"])  #524 (line in Coconut source)
    with pytest.raises(SystemExit):  #525 (line in Coconut source)
        run(options("Greets somebody", parser))  #526 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "--help"])  #527 (line in Coconut source)
    with pytest.raises(SystemExit):  #528 (line in Coconut source)
        run(optionsExt("Head", "Foot", "What it does", "1.2", parser))  #529 (line in Coconut source)
    shown = capsys.readouterr().out  #530 (line in Coconut source)
    assert all((part in shown for part in ("Head", "Foot", "What it does", "--version", "NAME", "Whom to greet")))  #531 (line in Coconut source)
    commands = subcommandGroup("Commands:", [  #532 (line in Coconut source)
        ("add", "Adds", fmap(_coconut_partial((_coconut_comma_op), "add"), argText("what"))), ("drop", "Drops", fmap(_coconut_partial((_coconut_comma_op), "drop"), switch("all", "a")))])  #533 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["tool", "drop", "-a"])  #535 (line in Coconut source)
    assert run(options("A tool", commands)) == ("drop", True)  #536 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["tool", "add", "x"])  #537 (line in Coconut source)
    assert run(options("A tool", subcommand("add", "Adds", argText("what")))) == "x"  #538 (line in Coconut source)
