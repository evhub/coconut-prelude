#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ab0d029

# Compiled with Coconut version 3.4.0-post_dev144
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
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
from prelude.tests.helpers import needs_posix_paths  #19 (line in Coconut source)
from prelude.tests.helpers import needs_sh  #19 (line in Coconut source)
from prelude.tests.helpers import posix  #19 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Turtle")  # NOQA  #20 (line in Coconut source)
from prelude.Turtle import *  # NOQA  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #20 (line in Coconut source)
from prelude.Turtle import testdir as is_dir  #21 (line in Coconut source)
from prelude.Turtle import testfile as is_file  #21 (line in Coconut source)
from prelude.Turtle import testpath as is_there  #21 (line in Coconut source)
from prelude.Turtle import _coconut_op_U2e_U26_U26_U2e  #22 (line in Coconut source)
from prelude.Turtle import _coconut_op_U2e_U7c_U7c_U2e  #22 (line in Coconut source)
import prelude.Control.Foldl as Foldl  #23 (line in Coconut source)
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
    (upperBounded(2, dot), "123", []), (  #115 (line in Coconut source)
        liftA2((_coconut_comma_op), upperBounded(2, dot), chars),  #117 (line in Coconut source)
        "123",  #118 (line in Coconut source)
        [(["1", "2"], "3"), (["1",], "23")]),  #119 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat" * 3, [["cat",] * 3,]),  #121 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat", []),  #122 (line in Coconut source)
    (bounded(2, 5, "cat"), "cat" * 6, []),  #123 (line in Coconut source)
    (bounded(3, 2, "cat"), "cat" * 3, []),  #124 (line in Coconut source)
    (option("1") * "2", "12", ["12",]),  #125 (line in Coconut source)
    (option("1") * "2", "2", ["2",]),  #126 (line in Coconut source)
    (option("1"), "", ["",]),  #127 (line in Coconut source)
    (between("(", char(")"), star(anyChar)), "(123)", ["123",]),  #128 (line in Coconut source)
    (between("(", ")", star(anyChar)), "(123", []),  #129 (line in Coconut source)
    (skip(anyChar), "1", [(),]),  #130 (line in Coconut source)
    (skip(anyChar), "", []),  #131 (line in Coconut source)
    (within(2, decimal), "12", [12,]),  #132 (line in Coconut source)
    (within(2, decimal), "1", [1,]),  #133 (line in Coconut source)
    (within(2, decimal), "123", []),  #134 (line in Coconut source)
    (fixed(2, decimal), "12", [12,]),  #135 (line in Coconut source)
    (fixed(2, decimal), "1", []),  #136 (line in Coconut source)
    (many(fmap(const(()), chars)), "", [[],]),  #137 (line in Coconut source)
    (chars1, "", []),  #138 (line in Coconut source)
    ((_coconut_op_U3c_U3e)(chars, "b"), "ab", ["ab",])])  #139 (line in Coconut source)
def test_match(p, t, found):  #141 (line in Coconut source)
    assert match_(p, t) == found  #142 (line in Coconut source)



def test_pattern_blocks():  #145 (line in Coconut source)
    @do  #146 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Pattern": lambda: not TYPE_CHECKING and Pattern, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #147 (line in Coconut source)
    async def bitmap() -> Pattern[(_coconut.typing.Tuple[int, int, T.List[T.List[int]]])]:  #147 (line in Coconut source)
        await text("P1\n")  #148 (line in Coconut source)
        width = await decimal  #149 (line in Coconut source)
        await space  #150 (line in Coconut source)
        height = await decimal  #151 (line in Coconut source)
        await newline  #152 (line in Coconut source)
        rows = await count(  #153 (line in Coconut source)
            height,  #154 (line in Coconut source)
            (count(width, fixed(1, decimal))).__bind__(  #155 (line in Coconut source)
                lambda row: fmap(const(row), newline)))  #156 (line in Coconut source)
        return pure((width, height, rows))  #159 (line in Coconut source)


    assert match_(bitmap(), "P1\n3 2\n010\n101\n") == [(3, 2, [[0, 1, 0], [1, 0, 1]]),]  #161 (line in Coconut source)



def test_long_text():  #164 (line in Coconut source)
    # (without a frame for each character)
    assert (  #166 (line in Coconut source)
        matches(has("needle"), "hay" * 10000 + "needle")  #167 (line in Coconut source)
        and len(match_(many(text("a") + "b"), "ab" * 5000)[0]) == 10000)  #168 (line in Coconut source)



@pytest.mark.parametrize("path, before, after", [("", "", nothing), ("foo", "foo", nothing), ("foo.", "foo", Just(""))] + [  #172 (line in Coconut source)
    ("foo.a", "foo", Just("a")),  #173 (line in Coconut source)
    ("foo.a/", "foo.a/", nothing),  #174 (line in Coconut source)
    ("foo.a/bar", "foo.a/bar", nothing),  #175 (line in Coconut source)
    ("foo.a/bar.b", "foo.a/bar", Just("b")), ("foo.a/bar.b.c", "foo.a/bar.b", Just("c"))])  #176 (line in Coconut source)
def test_split_extension(path, before, after):  #178 (line in Coconut source)
    assert splitExtension(path) == (before, after)  #179 (line in Coconut source)



@needs_posix_paths  #182 (line in Coconut source)
@pytest.mark.parametrize("func, cases", [  #183 (line in Coconut source)
    (root, {"": "", "/": "/", "/foo": "/", "foo": ""}),  #184 (line in Coconut source)
    (directory, {  #185 (line in Coconut source)
        "": "./",  #186 (line in Coconut source)
        "/": "/",  #187 (line in Coconut source)
        "/foo/bar": "/foo/",  #188 (line in Coconut source)
        "/foo/bar/": "/foo/bar/",  #189 (line in Coconut source)
        ".": "./",  #190 (line in Coconut source)
        "..": "../",  #191 (line in Coconut source)
        "../foo": "../",  #192 (line in Coconut source)
        "../foo/": "../foo/", "foo": "./", "foo/bar": "foo/"}),  #193 (line in Coconut source)
    (parent, {  #195 (line in Coconut source)
        "": "./",  #196 (line in Coconut source)
        ".": "./",  #197 (line in Coconut source)
        "..": "./",  #198 (line in Coconut source)
        "/..": "/",  #199 (line in Coconut source)
        "/.": "/",  #200 (line in Coconut source)
        "./.": "./",  #201 (line in Coconut source)
        "./..": "./",  #202 (line in Coconut source)
        "../..": "../",  #203 (line in Coconut source)
        "../.": "../",  #204 (line in Coconut source)
        "/": "/",  #205 (line in Coconut source)
        "foo": "./",  #206 (line in Coconut source)
        "./foo": "./",  #207 (line in Coconut source)
        "foo/bar": "./foo/",  #208 (line in Coconut source)
        "foo/bar/": "./foo/",  #209 (line in Coconut source)
        "./foo/bar": "./foo/",  #210 (line in Coconut source)
        "/foo": "/", "/foo/bar": "/foo/"}),  #211 (line in Coconut source)
    (filename, {  #213 (line in Coconut source)
        "": "",  #214 (line in Coconut source)
        ".": "",  #215 (line in Coconut source)
        "..": "",  #216 (line in Coconut source)
        "/": "",  #217 (line in Coconut source)
        "/foo/": "",  #218 (line in Coconut source)
        "/foo/bar": "bar",  #219 (line in Coconut source)
        "/foo/bar.txt": "bar.txt"}),  #220 (line in Coconut source)
    (dirname, {  #222 (line in Coconut source)
        "": "",  #223 (line in Coconut source)
        "/": "",  #224 (line in Coconut source)
        "foo": "",  #225 (line in Coconut source)
        "..": "..",  #226 (line in Coconut source)
        "foo/bar": "foo",  #227 (line in Coconut source)
        "foo/bar/": "bar",  #228 (line in Coconut source)
        "foo/bar/baz.txt": "bar",  #229 (line in Coconut source)
        "foo.d/bar": "foo.d"}),  #230 (line in Coconut source)
    (basename, {  #232 (line in Coconut source)
        "..": "",  #233 (line in Coconut source)
        "/": "",  #234 (line in Coconut source)
        ".": "",  #235 (line in Coconut source)
        ".txt": ".txt",  #236 (line in Coconut source)
        "foo.txt": "foo",  #237 (line in Coconut source)
        "foo/bar.txt": "bar",  #238 (line in Coconut source)
        "/foo/bar": "bar",  #239 (line in Coconut source)
        "/foo/bar.txt": "bar"}),  #240 (line in Coconut source)
    (absolute, {"/": True, "/foo/bar": True, "": False, "foo/bar": False}),  #242 (line in Coconut source)
    (relative, {"/": False, "/foo/bar": False, "": True, "foo/bar": True}), (  #243 (line in Coconut source)
        collapse,  #245 (line in Coconut source)
        {"foo/../bar": "foo/../bar", "foo/bar": "foo/bar", "foo/./bar": "foo/bar"}),  #246 (line in Coconut source)
    (splitDirectories, {  #248 (line in Coconut source)
        "": [],  #249 (line in Coconut source)
        ".": ["./",],  #250 (line in Coconut source)
        "..": ["../",],  #251 (line in Coconut source)
        "foo/..": ["foo/", "../"],  #252 (line in Coconut source)
        "foo/.": ["foo/", "./"],  #253 (line in Coconut source)
        "/": ["/",],  #254 (line in Coconut source)
        "/a": ["/", "a"],  #255 (line in Coconut source)
        "/ab/cd": ["/", "ab/", "cd"],  #256 (line in Coconut source)
        "/ab/cd/": ["/", "ab/", "cd/"],  #257 (line in Coconut source)
        "ab/cd": ["ab/", "cd"],  #258 (line in Coconut source)
        "ab/cd/": ["ab/", "cd/"],  #259 (line in Coconut source)
        "ab/cd.txt": ["ab/", "cd.txt"],  #260 (line in Coconut source)
        "ab/cd/.txt": ["ab/", "cd/", ".txt"],  #261 (line in Coconut source)
        "ab/./cd": ["ab/", "./", "cd"]})])  #262 (line in Coconut source)
def test_paths(func, cases):  #265 (line in Coconut source)
    assert {path: func(path) for path in cases} == cases  #266 (line in Coconut source)



@pytest.mark.parametrize("paths, prefix_", [  #269 (line in Coconut source)
    ([], ""), ([".", "."], "./"), ([".", ".."], ""), (["foo/bar", "foo/baz"], "foo/"),  #270 (line in Coconut source)
    (["foo/a.b.c", "foo/a.b.d"], "foo/a.b"), (["foo/", "bar/"], "")])  #271 (line in Coconut source)
def test_common_prefix(paths, prefix_):  #273 (line in Coconut source)
    assert commonPrefix(paths) == prefix_  #274 (line in Coconut source)



@needs_posix_paths  #277 (line in Coconut source)
@pytest.mark.parametrize("before, path, rest", [  #278 (line in Coconut source)
    ("", "", Just("")),  #279 (line in Coconut source)
    ("", "/", Just("/")),  #280 (line in Coconut source)
    ("/", "/", Just("")),  #281 (line in Coconut source)
    ("/", "/foo", Just("foo")),  #282 (line in Coconut source)
    ("./", "./foo", Just("foo")),  #283 (line in Coconut source)
    ("./", "./foo.ext", Just("foo.ext")),  #284 (line in Coconut source)
    ("/", "/foo/bar", Just("foo/bar")),  #285 (line in Coconut source)
    ("/foo/", "/foo/bar", Just("bar")), ("/foo/", "/foo/bar/baz", Just("bar/baz")),  #286 (line in Coconut source)
    ("/foo/bar", "/foo/bar.txt", Just(".txt")),  #287 (line in Coconut source)
    ("/foo/bar.txt", "/foo/bar.txt.gz", Just(".gz")),  #288 (line in Coconut source)
    ("/foo", "/foo/bar", nothing),  #289 (line in Coconut source)
    ("/foo/bar/baz", "/foo", nothing),  #290 (line in Coconut source)
    ("/foo/baz/", "/foo/bar/qux", nothing),  #291 (line in Coconut source)
    ("/foo/bar/baz", "/foo/bar/qux", nothing)])  #292 (line in Coconut source)
def test_strip_prefix(before, path, rest):  #294 (line in Coconut source)
    assert stripPrefix(before, path) == rest  #295 (line in Coconut source)



def test_format(capsys):  #298 (line in Coconut source)
    assert Sh.format("This is a " + s % " string that takes " % d % " arguments", "format", 2) == (  #299 (line in Coconut source)
        "This is a format string that takes 2 arguments")  #300 (line in Coconut source)
    assert [Sh.format(fmt, x_) for fmt, x_ in [  #302 (line in Coconut source)
        (w, Just("a")),  #303 (line in Coconut source)
        (d, -25),  #304 (line in Coconut source)
        (u, 25),  #305 (line in Coconut source)
        (o, 25),  #306 (line in Coconut source)
        (x, 25),  #307 (line in Coconut source)
        (f, 25.1),  #308 (line in Coconut source)
        (e, 25.1),  #309 (line in Coconut source)
        (g, 25.1),  #310 (line in Coconut source)
        (g, 123456789.0),  #311 (line in Coconut source)
        (fp, "a/b")  #312 (line in Coconut source)
        ]] == ['Just "a"', "-25", "25", "31", "19", "25.100000", "2.510000e1", "25.100000", "1.234568e8", "a/b"]  #313 (line in Coconut source)
    run(printf("Hello, " + s % "!\n", "world"))  #314 (line in Coconut source)
    run(eprintf(d % "\n", 1))  #315 (line in Coconut source)
    assert capsys.readouterr() == ("Hello, world!\n", "1\n")  #316 (line in Coconut source)
    assert [Sh.format(sz, n) for n in (B(3), KB(1) + B(30), MB(2) + KB(387), TB(5), KiB(1))] == [  #317 (line in Coconut source)
        "3 B", "1.030 KB", "2.387 MB", "5.000 TB", "1.024 KB"]  #318 (line in Coconut source)



def test_lines():  #322 (line in Coconut source)
    assert (  #323 (line in Coconut source)
        textToLines("a\nb\n") == ["a", "b", ""] and linesToText(["a", "b"]) == "a\nb\n")  #324 (line in Coconut source)
    assert textToLine("a\nb") == nothing and textToLine("a") == Just("a")  #326 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Sh.line("a\nb"))), NewlineForbidden)  #327 (line in Coconut source)



def test_shell():  #330 (line in Coconut source)
    @do  #331 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Shell": lambda: not TYPE_CHECKING and Shell, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #332 (line in Coconut source)
    async def pairs() -> Shell[(_coconut.typing.Tuple[int, str])]:  #332 (line in Coconut source)
        n = await select([1, 2])  #333 (line in Coconut source)
        c = await ((alt)(select("ab"), pure("z")))  #334 (line in Coconut source)
        await guard(not (n == 2 and c == "a"))  #335 (line in Coconut source)
        return pure((n, c))  #336 (line in Coconut source)


    assert _values(pairs()) == [(1, "a"), (1, "b"), (1, "z"), (2, "b"), (2, "z")]  #338 (line in Coconut source)
    assert _values((_coconut_op_U3c_U3e)(select(["a", "b"]), select(["x", "y"]))) == ["ax", "ay", "bx", "by"]  #339 (line in Coconut source)
    assert _values(cat([select([1,]), empty, pure(2)])) == [1, 2]  #340 (line in Coconut source)
    assert run(Sh.fold(select(range(5)), liftA2((_coconut_comma_op), Foldl.sum, Foldl.length))) == (  #341 (line in Coconut source)
        10, 5)  #342 (line in Coconut source)
    assert run(foldIO(select([1, 2]), Foldl.generalize(Foldl.sum))) == 3  #344 (line in Coconut source)



def test_view(capsys):  #347 (line in Coconut source)
    run(view(select([Just("a"), nothing])))  #348 (line in Coconut source)
    run(stdout(select(["x", "y"])))  #349 (line in Coconut source)
    run(stderr(pure("z")))  #350 (line in Coconut source)
    assert capsys.readouterr() == ('Just "a"\nNothing\nx\ny\n', "z\n")  #351 (line in Coconut source)



def test_stopping():  #354 (line in Coconut source)
    # only as much as is asked for is done
    seen: T.List[int] = []  #356 (line in Coconut source)
    numbers = select(range(10**9)).__bind__(lambda n: liftIO(IO(lambda: seen.append(n) or n)))  #357 (line in Coconut source)
    assert _values(limit(3, numbers)) == [0, 1, 2] == seen  #358 (line in Coconut source)
    assert _values(limitWhile(((lambda _: _ < 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ < 2)), select(range(10**9)))) == [0, 1]  #359 (line in Coconut source)
    # the outer Shell goes on
    twice = select("ab").__bind__(lambda c: limit(2, yes).__fmap__(lambda y: c + y))  #361 (line in Coconut source)
    assert (  #362 (line in Coconut source)
        _values(twice) == ["ay", "ay", "by", "by"] == _values(limit(4, (alt)(twice, yes))))  #363 (line in Coconut source)
    assert _values(limit(0, yes)) == []  #365 (line in Coconut source)



def test_changing_shells():  #368 (line in Coconut source)
    xs = select([1, 1, 2, 1, 3, 3])  #369 (line in Coconut source)
    assert _values(uniq(xs)) == [1, 2, 1, 3] and _values(nub(xs)) == [1, 2, 3]  #370 (line in Coconut source)
    assert (  #371 (line in Coconut source)
        _values(uniqOn(((lambda _: _ // 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ // 2)), xs)) == [1, 2, 1, 3]  #372 (line in Coconut source)
        and _values(nubOn(((lambda _: _ % 2) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ % 2)), xs)) == [1, 2])  #373 (line in Coconut source)
    assert _values(nl(select("ab"))) == [(0, "a"), (1, "b")]  #375 (line in Coconut source)
    assert run(Sh.sort(xs)) == [1, 1, 1, 2, 3, 3] and run(sortOn((_coconut_minus), uniq(xs))) == [  #376 (line in Coconut source)
        3, 2, 1, 1]  #377 (line in Coconut source)
    assert _values(header(select("abc"))) == [  #379 (line in Coconut source)
        Sh.Header("a"), Row("a", "b"), Row("a", "c")]  #380 (line in Coconut source)
    assert _values(toLines(select(["a", "b\nc", "", "d\n", "\ne"]))) == [  #382 (line in Coconut source)
        "ab", "cd", "", "e"]  #383 (line in Coconut source)
    assert run(single(pure(1))) == 1 and "there were 2" in str(  #385 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: run(single(select([1, 2]))))))  #386 (line in Coconut source)
    assert ([  #388 (line in Coconut source)
            run(Sh.fold(select(["a b", "c"]), count_))  #390 (line in Coconut source)
            for count_ in (countChars, countWords, countLines)]  #391 (line in Coconut source)
        == [6, 3, 2])  #393 (line in Coconut source)
    assert cut(plus(space), "a  b c") == ["a", "b", "c"] and cut(",", "a,,b,") == [  #395 (line in Coconut source)
        "a", "", "b", ""]  #396 (line in Coconut source)



def test_grep_and_sed():  #400 (line in Coconut source)
    lines = select(["concatenate", "dog"])  #401 (line in Coconut source)
    assert (  #402 (line in Coconut source)
        _values(grep(has("cat"), lines)) == ["concatenate",]  #403 (line in Coconut source)
        and _values(grep("dog", lines)) == ["dog",])  #404 (line in Coconut source)
    dog = fmap(const("dog"), _cat)  #406 (line in Coconut source)
    assert _values(sed(dog, pure("cat concatenate"))) == ["dog condogenate",]  #407 (line in Coconut source)
    assert _values(sed(fmap(const("\n"), _cat), pure("a cat"))) == ["a ", ""]  #408 (line in Coconut source)
    assert _values(sedPrefix(dog, select(["cats", "a cat"]))) == ["dogs", "a cat"]  #409 (line in Coconut source)
    assert _values(sedSuffix(dog, select(["cats", "a cat"]))) == ["cats", "a dog"]  #410 (line in Coconut source)
    assert _values(sedEntire(dog, select(["cats", "cat"]))) == ["cats", "dog"]  #411 (line in Coconut source)
    assert "empty string" in str(raised(_coconut_implicit_lambda(lambda _=None: _values(sed(chars, lines)))))  #412 (line in Coconut source)



def test_paste():  #415 (line in Coconut source)
    assert _values(paste(select([1, 2, 3]), select("ab"))) == [(1, "a"), (2, "b")]  #416 (line in Coconut source)
    assert (  #417 (line in Coconut source)
        _values(paste(select([1,]), yes))  #418 (line in Coconut source)
        == [(1, "y"),]  #419 (line in Coconut source)
        == _values(limit(1, paste(endless.__fmap__(const(1)), yes))))  #420 (line in Coconut source)
    fails = (alt)(select([1,]), liftIO(IO(lambda: 1 / 0)))  #422 (line in Coconut source)
    assert (  #423 (line in Coconut source)
        (isinstance)(  #425 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: _values(paste(select([1, 2, 3]), fails)))),  #424 (line in Coconut source)
        ZeroDivisionError))  #425 (line in Coconut source)



def test_parallel():  #429 (line in Coconut source)
    barrier = threading.Barrier(3, timeout=10)  #430 (line in Coconut source)
    assert (  #431 (line in Coconut source)
        _values(parallel(map(lambda n: IO(lambda: barrier.wait() and n or n), range(3))))  #432 (line in Coconut source)
        == [0, 1, 2])  #433 (line in Coconut source)


# Files:



@pytest.fixture  #440 (line in Coconut source)
def here(tmp_path):  #441 (line in Coconut source)
    before = os.getcwd()  #442 (line in Coconut source)
    os.chdir(tmp_path)  #443 (line in Coconut source)
    yield str(tmp_path)  #444 (line in Coconut source)
    os.chdir(before)  #445 (line in Coconut source)



def test_files(here):  #448 (line in Coconut source)
    run(output("a.txt", select(["one", "two"])))  #449 (line in Coconut source)
    run(append("a.txt", pure("three")))  #450 (line in Coconut source)
    assert open("a.txt").read() == "one\ntwo\nthree\n" == run(strict(Sh.input("a.txt")))  #451 (line in Coconut source)
    assert _values(limit(1, Sh.input("a.txt"))) == ["one",]  #452 (line in Coconut source)
    run(cp("a.txt", "b.txt"))  #453 (line in Coconut source)
    run(mv("b.txt", "c.txt"))  #454 (line in Coconut source)
    assert [run(is_file(path)) for path in ("a.txt", "b.txt", "c.txt", ".")] == [  #455 (line in Coconut source)
        True, False, True, False]  #456 (line in Coconut source)
    run(inplace(fmap(const("2"), text("two")), "a.txt"))  #458 (line in Coconut source)
    assert open("a.txt").read() == "one\n2\nthree\n" and sorted(os.listdir()) == [  #459 (line in Coconut source)
        "a.txt", "c.txt"]  #460 (line in Coconut source)
    run(rm("c.txt"))  #462 (line in Coconut source)
    assert not run(is_there("c.txt")) and run(is_there(".")) and run(is_dir("."))  #463 (line in Coconut source)
    assert run(du("a.txt")) == B(os.path.getsize("a.txt"))  #464 (line in Coconut source)
    run(touch("new"))  #465 (line in Coconut source)
    os.utime("new", (0, 0))  #466 (line in Coconut source)
    run(touch("new"))  #467 (line in Coconut source)
    now = run(date)  #468 (line in Coconut source)
    assert (now - run(datefile("new"))).total_seconds() < 10  #469 (line in Coconut source)
    os.utime("new", (0, 0))  #470 (line in Coconut source)
    assert run(cmax(now, "new")) and not run(cmin(now, "new"))  #471 (line in Coconut source)
    assert (nominalDiffTimeToSeconds)(Sh.modificationTime(run(stat("new")))) == 0  #472 (line in Coconut source)



def test_directories(here):  #475 (line in Coconut source)
    run(mktree("src/directory/deep"))  #476 (line in Coconut source)
    run(touch("src/directory/file.py"))  #477 (line in Coconut source)
    run(touch("src/top.txt"))  #478 (line in Coconut source)
    run(symlink("top.txt", "src/link"))  #479 (line in Coconut source)
    run(symlink("directory", "src/linked"))  #480 (line in Coconut source)
    run(symlink("nowhere", "src/broken"))  #481 (line in Coconut source)
    assert sorted(map(posix, _values(ls("src")))) == [  #482 (line in Coconut source)
        "src/broken", "src/directory", "src/link", "src/linked", "src/top.txt"]  #483 (line in Coconut source)
    assert len(_values(lstree("src"))) == 9  #485 (line in Coconut source)
    assert sorted(_values(lsdepth(2, 2, "src"))) == sorted(  #486 (line in Coconut source)
        (os.path.join("src", d_, name)  #487 (line in Coconut source)
        for d_ in ("directory", "linked")  #488 (line in Coconut source)
        for name in ("deep", "file.py")))  #489 (line in Coconut source)
    assert list(map(posix, _values(Sh.find(suffix(".py"), "src")))) == [  #491 (line in Coconut source)
        "src/directory/file.py",]  #492 (line in Coconut source)
    assert sorted(map(posix, _values(findtree(ends(".py"), lstree("src"))))) == [  #494 (line in Coconut source)
        "src/directory/file.py", "src/linked/file.py"]  #495 (line in Coconut source)
    run(cptree("src", "dest"))  #497 (line in Coconut source)
    assert os.readlink("dest/link") == "top.txt" and os.path.isdir("dest/directory/deep")  #498 (line in Coconut source)
    assert (  #499 (line in Coconut source)
        os.readlink("dest/linked") == "directory"  #500 (line in Coconut source)
        and os.readlink("dest/broken") == "nowhere")  #501 (line in Coconut source)
    os.remove("src/broken")  #503 (line in Coconut source)
    run(cptreeL("src/", "copied"))  #504 (line in Coconut source)
    assert not os.path.islink("copied/link") and os.path.isfile("copied/linked/file.py")  #505 (line in Coconut source)
    run(rmtree("dest"))  #506 (line in Coconut source)
    assert run(is_dir("src")) and not run(is_there("dest"))  #507 (line in Coconut source)
    run(mkdir("empty"))  #508 (line in Coconut source)
    run(rmdir("empty"))  #509 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: _values(ls("empty")))), FileNotFoundError)  #510 (line in Coconut source)
    assert (  #511 (line in Coconut source)
        run(readlink("src/link")) == "top.txt"  #512 (line in Coconut source)
        and run(realpath("src/link")) == os.path.realpath("src/top.txt"))  #513 (line in Coconut source)



@pytest.mark.skipif(  #517 (line in Coconut source)
    os.name == "nt", reason="files there aren't executable by their mode")  #518 (line in Coconut source)
def test_permissions(here):  #520 (line in Coconut source)
    run(touch("a"))  #521 (line in Coconut source)
    assert (  #522 (line in Coconut source)
        run(chmod(rox, "a")) == Permissions(True, False, True)  #523 (line in Coconut source)
        and os.stat("a").st_mode & 0o700 == 0o500)  #524 (line in Coconut source)
    # (root can write to it anyway)
    run(chmod(_coconut_base_compose(nonwritable, (nonexecutable, 0, False)), "a"))  #527 (line in Coconut source)
    run(touch("b"))  #528 (line in Coconut source)
    run(copymod("a", "b"))  #529 (line in Coconut source)
    assert os.stat("b").st_mode & 0o700 == 0o400  #530 (line in Coconut source)
    run(setmod(Permissions(True, True, False), "b"))  #531 (line in Coconut source)
    assert os.stat("b").st_mode & 0o700 == 0o600  #532 (line in Coconut source)



def test_resources(here):  #535 (line in Coconut source)
    @do  #536 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Shell": lambda: not TYPE_CHECKING and Shell, "str": lambda: not TYPE_CHECKING and str})  #537 (line in Coconut source)
    async def script() -> Shell[str]:  #537 (line in Coconut source)
        directory_ = await mktempdir(".", "work")  #538 (line in Coconut source)
        await pushd(directory_)  #539 (line in Coconut source)
        await output("x", select(["1", "2"]))  #540 (line in Coconut source)
        line_ = await Sh.input("x")  #541 (line in Coconut source)
        return pure(line_ + os.path.basename(os.getcwd())[:4])  #542 (line in Coconut source)


    assert (  #544 (line in Coconut source)
        _values(script()) == ["1work", "2work"]  #545 (line in Coconut source)
        and os.getcwd() == os.path.realpath(here)  #546 (line in Coconut source)
        and os.listdir() == [])  #547 (line in Coconut source)



def test_environment(monkeypatch):  #551 (line in Coconut source)
    monkeypatch.setenv("TURTLE_TEST", "x")  #552 (line in Coconut source)
    run(export("TURTLE_TEST", "y"))  #553 (line in Coconut source)
    assert run(need("TURTLE_TEST")) == Just("y") and ("TURTLE_TEST", "y") in run(env)  #554 (line in Coconut source)
    run(unset("TURTLE_TEST"))  #555 (line in Coconut source)
    assert run(need("TURTLE_TEST")) == nothing  #556 (line in Coconut source)
    assert run(pwd) == os.getcwd() and run(hostname)  #557 (line in Coconut source)



def test_cache(here):  #560 (line in Coconut source)
    made: T.List[int] = []  #561 (line in Coconut source)
    numbers = cache(  #562 (line in Coconut source)
        "numbers", select([1, 2]).__bind__(lambda n: liftIO(IO(lambda: made.append(n) or n))))  #563 (line in Coconut source)
    # (an incomplete one isn't used)
    assert _values(limit(1, numbers)) == [1,] and _values(numbers) == [1, 2] == _values(  #566 (line in Coconut source)
        numbers)  #567 (line in Coconut source)
    assert made == [1, 1, 2] and open("numbers").read() == "Just 1\nJust 2\nNothing\n"  #569 (line in Coconut source)
    open("numbers", "w").write("what\n")  #570 (line in Coconut source)
    assert "Invalid data" in str(raised(_coconut_implicit_lambda(lambda _=None: _values(numbers))))  #571 (line in Coconut source)


# Programs:



@needs_sh  #577 (line in Coconut source)
def test_commands(here):  #578 (line in Coconut source)
    assert (  #579 (line in Coconut source)
        run(proc("true", [], empty)) == ExitSuccess()  #580 (line in Coconut source)
        and run(shell("exit 3", empty)) == ExitFailure(3))  #581 (line in Coconut source)
    assert run(procStrict("cat", [], select(["a", "b"]))) == (ExitSuccess(), "a\nb\n")  #583 (line in Coconut source)
    assert run(shellStrict("cat; exit 2", pure("x"))) == (ExitFailure(2), "x\n")  #584 (line in Coconut source)
    assert run(shellStrictWithErr("echo out; echo err >&2", empty)) == (  #585 (line in Coconut source)
        ExitSuccess(), "out\n", "err\n")  #586 (line in Coconut source)
    assert _values(inproc("sort", ["-r",], select(["a", "c", "b"]))) == ["c", "b", "a"]  #588 (line in Coconut source)
    assert (  #589 (line in Coconut source)
        sorted(_values(inshellWithErr("echo out; echo err >&2", empty)), key=repr)  #590 (line in Coconut source)
        == [Left("err"), Right("out")])  #591 (line in Coconut source)
    assert _values(inshell("cat", inshell("cat", select(map(str, range(5000)))))) == [  #593 (line in Coconut source)
        str(n) for n in range(5000)]  #594 (line in Coconut source)



@needs_sh  #598 (line in Coconut source)
def test_failing_commands():  #599 (line in Coconut source)
    failed = raised(_coconut_implicit_lambda(lambda _=None: run(procs("false", ["x",], empty))))  #600 (line in Coconut source)
    assert (isinstance)(failed, ProcFailed) and failed.args == (  #601 (line in Coconut source)
        "false", ["x",], ExitFailure(1))  #602 (line in Coconut source)
    failed_shell = raised(_coconut_implicit_lambda(lambda _=None: run(shells("exit 4", empty))))  #604 (line in Coconut source)
    assert (  #605 (line in Coconut source)
        (isinstance)(failed_shell, ShellFailed)  #606 (line in Coconut source)
        and failed_shell.shellExitCode == ExitFailure(4))  #607 (line in Coconut source)
    got: T.List[str] = []  #609 (line in Coconut source)
    with pytest.raises(SystemExit):  #610 (line in Coconut source)
        run(sh(inshell("echo a; exit 5", empty).__fmap__(got.append)))  #611 (line in Coconut source)
    assert got == ["a",]  #612 (line in Coconut source)
    # (the command can be done before the thread that gives it its input is)
    broken = [  #614 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: run(proc("cat", [], liftIO(IO(lambda: 1 / 0)))))) for _ in range(50)]  #615 (line in Coconut source)
    assert all(((isinstance)(exc, ZeroDivisionError) for exc in broken))  #617 (line in Coconut source)



def test_commands_that_stop():  #620 (line in Coconut source)
    # one that doesn't read its input, and input that never ends
    assert run(proc("true", [], yes)) == ExitSuccess()  #622 (line in Coconut source)
    assert run(procStrict("head", ["-n", "2"], yes)) == (ExitSuccess(), "y\ny\n")  #623 (line in Coconut source)
    assert _values(limit(2, inproc("yes", [], empty))) == ["y", "y"]  #624 (line in Coconut source)



@needs_sh  #627 (line in Coconut source)
def test_shell_commands_that_stop():  #628 (line in Coconut source)
    start = python_time.monotonic()  #629 (line in Coconut source)
    assert _values(limit(1, inshell("echo a; exec sleep 60", empty))) == ["a",]  #630 (line in Coconut source)
    assert _values(limit(1, inshellWithErr("echo a; exec sleep 60", empty))) == [  #631 (line in Coconut source)
        Right("a"),]  #632 (line in Coconut source)
    run(runManaged(with_sleeper()))  #634 (line in Coconut source)
    assert python_time.monotonic() - start < 30  #635 (line in Coconut source)



@do  #638 (line in Coconut source)
@_coconut_lazy_annotated  #639 (line in Coconut source)
async def with_sleeper() -> Managed[Unit]:  #639 (line in Coconut source)
    await fork(shells("while true; do sleep 1; done", empty))  #640 (line in Coconut source)
    await sleep(0.2)  #641 (line in Coconut source)
    return pure(())  #642 (line in Coconut source)



def test_fork():  #645 (line in Coconut source)
    @do  #646 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Managed": lambda: not TYPE_CHECKING and Managed, "Unit": lambda: not TYPE_CHECKING and Unit})  #647 (line in Coconut source)
    async def block() -> Managed[Unit]:  #647 (line in Coconut source)
        a = await fork(IO(lambda: 1))  #648 (line in Coconut source)
        await sleep(0.01)  #649 (line in Coconut source)
        return liftIO(wait(a).__fmap__(lambda n: ()))  #650 (line in Coconut source)


    run(runManaged(block()))  #652 (line in Coconut source)



def test_exit_codes():  #655 (line in Coconut source)
    ok, bad = IO(lambda: ExitSuccess()), IO(lambda: ExitFailure(1))  #656 (line in Coconut source)
    assert [run(c) for c in ((_coconut_op_U2e_U26_U26_U2e)(ok, bad), (_coconut_op_U2e_U26_U26_U2e)(bad, ok), (_coconut_op_U2e_U7c_U7c_U2e)(ok, bad), (_coconut_op_U2e_U7c_U7c_U2e)(bad, ok))] == [  #657 (line in Coconut source)
        ExitFailure(1), ExitFailure(1), ExitSuccess(), ExitSuccess()]  #658 (line in Coconut source)



@_coconut_tco  #662 (line in Coconut source)
def _tool(directory_: str) -> str:  #662 (line in Coconut source)
    """A program's path."""  #663 (line in Coconut source)
    return _coconut_tail_call_of(os.path.join)(directory_, _tool_name)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tool)  #662 (line in Coconut source)


_tool_name = "tool.exe" if os.name == "nt" else "tool"  #667 (line in Coconut source)


def test_which(here, monkeypatch):  #670 (line in Coconut source)
    run(mktree("one"))  #671 (line in Coconut source)
    run(mktree("two"))  #672 (line in Coconut source)
    (  #673 (line in Coconut source)
        (consume)(  #676 (line in Coconut source)
        (map)(lambda path: open(path, "w").close() or os.chmod(path, 0o755),  #675 (line in Coconut source)
        [_tool("one"), _tool("two")])))  #674 (line in Coconut source)
    open("one/plain", "w").close()  #678 (line in Coconut source)
    monkeypatch.setenv("PATH", os.pathsep.join(["missing", "one", "two"]))  #679 (line in Coconut source)
    assert (  #680 (line in Coconut source)
        _values(whichAll(_tool_name)) == [_tool("one"), _tool("two")]  #681 (line in Coconut source)
        and run(which(_tool_name)) == Just(_tool("one")))  #682 (line in Coconut source)
    assert run(which("plain")) == nothing  #684 (line in Coconut source)



def test_time_and_errors():  #687 (line in Coconut source)
    result, took = run(Sh.time(IO(lambda: python_time.sleep(0.02) or 1)))  #688 (line in Coconut source)
    assert result == 1 and 0.02 <= nominalDiffTimeToSeconds(took) < 5  #689 (line in Coconut source)
    assert "help" in str(raised(_coconut_implicit_lambda(lambda _=None: run(die("help")))))  #690 (line in Coconut source)
    with pytest.raises(SystemExit):  #691 (line in Coconut source)
        run(Sh.exit(ExitFailure(2)))  #692 (line in Coconut source)



def test_options(monkeypatch, capsys):  #695 (line in Coconut source)
    parser = liftA2(  #696 (line in Coconut source)
        (_coconut_comma_op), optText("name", "n", "Whom to greet"), argInt("times", "How many times"))  #697 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "--name", "Ann", "3"])  #699 (line in Coconut source)
    assert run(options("Greets somebody", parser)) == ("Ann", 3)  #700 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "-nAnn", "x"])  #701 (line in Coconut source)
    with pytest.raises(SystemExit):  #702 (line in Coconut source)
        run(options("Greets somebody", parser))  #703 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["greet", "--help"])  #704 (line in Coconut source)
    with pytest.raises(SystemExit):  #705 (line in Coconut source)
        run(optionsExt("Head", "Foot", "What it does", "1.2", parser))  #706 (line in Coconut source)
    shown = capsys.readouterr().out  #707 (line in Coconut source)
    assert all(  #708 (line in Coconut source)
        (part in shown  #709 (line in Coconut source)
        for part in (  #710 (line in Coconut source)
            "Head", "Foot", "What it does", "--version", "NAME", "Whom to greet")))  #711 (line in Coconut source)
    commands = subcommandGroup("Commands:", [  #714 (line in Coconut source)
        ("add", "Adds", fmap(_coconut_partial((_coconut_comma_op), "add"), argText("what"))),  #715 (line in Coconut source)
        ("drop", "Drops", fmap(_coconut_partial((_coconut_comma_op), "drop"), switch("all", "a")))])  #716 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["tool", "drop", "-a"])  #718 (line in Coconut source)
    assert run(options("A tool", commands)) == ("drop", True)  #719 (line in Coconut source)
    monkeypatch.setattr(sys, "argv", ["tool", "add", "x"])  #720 (line in Coconut source)
    assert run(options("A tool", subcommand("add", "Adds", argText("what")))) == "x"  #721 (line in Coconut source)
