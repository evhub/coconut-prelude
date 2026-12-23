#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31299259

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_hspec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Hspec, against what hspec itself prints."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import re  #3 (line in Coconut source)
import sys  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Nothing  #8 (line in Coconut source)
from prelude import bind  #8 (line in Coconut source)
from prelude import error  #8 (line in Coconut source)
from prelude import mapM_  #8 (line in Coconut source)
from prelude import mconcat  #8 (line in Coconut source)
from prelude import return_  #8 (line in Coconut source)
from prelude import seqM  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #11 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #11 (line in Coconut source)
from prelude.Data.IORef import readIORef  #11 (line in Coconut source)
from prelude.System.Environment import withArgs  #12 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #13 (line in Coconut source)
from prelude.Test.QuickCheck import property as qc_property  #14 (line in Coconut source)
from prelude.Test.QuickCheck import ioProperty  #14 (line in Coconut source)
import prelude.Text.Megaparsec as M  #15 (line in Coconut source)
import prelude.Text.Megaparsec.Char as C  #16 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #17 (line in Coconut source)

from prelude.Test.Hspec import *  # NOQA  #19 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import modifyMaxSuccess  #20 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import xprop  #20 (line in Coconut source)
from prelude.Test.Hspec.Runner import runSpec  #21 (line in Coconut source)
from prelude.Test.Hspec.Runner import hspecWith  #21 (line in Coconut source)
from prelude.Test.Hspec.Runner import hspecResult  #21 (line in Coconut source)
from prelude.Test.Hspec.Runner import defaultConfig  #21 (line in Coconut source)
from prelude.Test.Hspec.Runner import Summary  #21 (line in Coconut source)
from prelude.Test.Hspec.Formatters import specdoc  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import progress  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import silent  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import getFailCount  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import getTotalCount  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import writeLine  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import formatRequirement  #22 (line in Coconut source)
from prelude.Test.Hspec.Formatters import joinPath  #22 (line in Coconut source)
import prelude.Test.Hspec.Megaparsec as HM  #25 (line in Coconut source)

from prelude.tests.helpers import raised  #27 (line in Coconut source)


plain = defaultConfig._replace(configColorMode=Just(False), configUnicodeMode=Just(True), configSeed=Just(0))  #30 (line in Coconut source)


def normalized(out: str) -> list[str]:  #33 (line in Coconut source)
    """The lines of some output, without times or this file's line numbers."""  #34 (line in Coconut source)
    return re.sub(r"(?<=test_hspec\.coco:)\d+", "N", re.sub(r"\S*(?=test_hspec\.coco)", "", re.sub(  #35 (line in Coconut source)
        r"\d\.\d{4} seconds", "0.0000 seconds", out  #36 (line in Coconut source)
        ))).split("\n")[:-1]  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalized)  #33 (line in Coconut source)


@pytest.fixture  #40 (line in Coconut source)
def run(capsys):  #41 (line in Coconut source)
    """Runs a spec, giving the lines that it prints."""  #42 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def go(spec, config=plain):  #44 (line in Coconut source)
        unIO(runSpec(spec, config))  #45 (line in Coconut source)
        return _coconut_tail_call_of(normalized)(capsys.readouterr().out)  #46 (line in Coconut source)


    return go  #48 (line in Coconut source)



@_coconut_tco  #51 (line in Coconut source)
def failure(action):  #51 (line in Coconut source)
    """The message that an expectation fails with."""  #52 (line in Coconut source)
    exc = raised(lambda: unIO(action))  #53 (line in Coconut source)
    assert (isinstance)(exc, HUnitFailure)  #54 (line in Coconut source)
    return _coconut_tail_call_of(str)(exc)  #55 (line in Coconut source)


# Expectations:



def test_expectations():  #61 (line in Coconut source)
    passing = [  #62 (line in Coconut source)
        (shouldBe)(1, 1),  #63 (line in Coconut source)
        (shouldSatisfy)(3, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))),  #64 (line in Coconut source)
        (shouldStartWith)("abc", "ab"),  #65 (line in Coconut source)
        (shouldEndWith)([1, 2, 3], [3,]),  #66 (line in Coconut source)
        (shouldContain)("abcd", "bc"),  #67 (line in Coconut source)
        (shouldContain)([1, 2, 3, 4], [2, 3]),  #68 (line in Coconut source)
        (shouldMatchList)([1, 2, 2], [2, 1, 2]),  #69 (line in Coconut source)
        (shouldReturn)(IO(lambda: 3), 3),  #70 (line in Coconut source)
        (shouldNotBe)(1, 2),  #71 (line in Coconut source)
        (shouldNotSatisfy)(1, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))),  #72 (line in Coconut source)
        (shouldNotContain)([1, 2], [2, 1]),  #73 (line in Coconut source)
        (shouldNotReturn)(IO(lambda: 3), 4)]  #74 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #76 (line in Coconut source)
    assert failure((shouldBe)(1, 2)) == "expected: 2\n but got: 1"  #77 (line in Coconut source)
    assert failure((shouldBe)("a", "b")) == 'expected: "b"\n but got: "a"'  #78 (line in Coconut source)
    assert failure((shouldSatisfy)(1, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())))) == "predicate failed on: 1"  #79 (line in Coconut source)
    assert failure((shouldStartWith)([1, 2], [2,])) == "[1,2] does not start with [2]"  #80 (line in Coconut source)
    assert failure((shouldEndWith)([1, 2], [1,])) == "[1,2] does not end with [1]"  #81 (line in Coconut source)
    assert failure((shouldContain)("abc", "x")) == '"abc" does not contain "x"'  #82 (line in Coconut source)
    assert failure((shouldNotContain)("abc", "b")) == '"abc" does contain "b"'  #83 (line in Coconut source)
    assert failure((shouldReturn)(IO(lambda: 3), 4)) == "expected: 4\n but got: 3"  #84 (line in Coconut source)
    assert failure((shouldNotReturn)(IO(lambda: 3), 3)) == "not expected: 3"  #85 (line in Coconut source)
    assert failure((shouldNotSatisfy)(1, (_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ())))) == "predicate succeeded on: 1"  #86 (line in Coconut source)
    assert failure((shouldMatchList)([1, 2], [2, 3, 3])) == "\n".join([  #87 (line in Coconut source)
        "Actual list is not a permutation of expected list!",  #88 (line in Coconut source)
        "  expected elements: [2,3,3]",  #89 (line in Coconut source)
        "  actual elements:   [1,2]",  #90 (line in Coconut source)
        "  missing elements:  [3,3]",  #91 (line in Coconut source)
        "  extra elements:    [1]"])  #92 (line in Coconut source)



def test_should_throw():  #96 (line in Coconut source)
    passing = [  #97 (line in Coconut source)
        (shouldThrow)((lambda: int("x")), ValueError),  #98 (line in Coconut source)
        (shouldThrow)((lambda: error("oh no")), errorCall("oh no")),  #99 (line in Coconut source)
        (shouldThrow)((lambda: error("oh no")), anyErrorCall),  #100 (line in Coconut source)
        (shouldThrow)(IO(lambda: 1 // 0), anyArithException),  #101 (line in Coconut source)
        (shouldThrow)((lambda: open("/nonexistent")), anyIOException),  #102 (line in Coconut source)
        (shouldThrow)((lambda: {}["k"]), KeyError("k")),  #103 (line in Coconut source)
        (shouldThrow)((lambda: {}["k"]), (lambda e: e.args == ("k",))),  #104 (line in Coconut source)
        (shouldThrow)((lambda: 1 // 0), anyException)]  #105 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #107 (line in Coconut source)
    assert failure((shouldThrow)((lambda: 1), ValueError)) == "did not get expected exception: ValueError"  #108 (line in Coconut source)
    assert failure((shouldThrow)((lambda: error("a")), errorCall("b"))) == (  #109 (line in Coconut source)
        "predicate failed on expected exception: ErrorCall\na")  #110 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO((shouldThrow)((lambda: 1 // 0), ValueError))), ZeroDivisionError)  #112 (line in Coconut source)


# Output:



nested = mconcat([  #118 (line in Coconut source)
    describe("List as a Monoid",  #119 (line in Coconut source)
        describe("mappend", it("is associative", True)),  #120 (line in Coconut source)
        describe("mempty", it("is a left identity", True), it("is a right identity", True))),  #121 (line in Coconut source)
    describe("Maybe as a Monoid", describe("mappend", it("is associative", True)))])  #123 (line in Coconut source)


def test_checks(run):  #127 (line in Coconut source)
    assert run(it("foo", True)) == [  #128 (line in Coconut source)
        "", "foo [✔]", "", "Finished in 0.0000 seconds", "1 example, 0 failures"]  #129 (line in Coconut source)
    assert run(it("foo", True), plain._replace(configUnicodeMode=Just(False)))[1] == "foo [v]"  #131 (line in Coconut source)
    assert run(it("foo", False), plain._replace(configUnicodeMode=Just(False)))[1] == "foo [x]"  #132 (line in Coconut source)
    assert run(it("foo", pendingWith("later")))[1:3] == ["foo [‐]", "  # PENDING: later"]  #133 (line in Coconut source)
    assert run(it("foo", pending)) == [  #134 (line in Coconut source)
        "", "foo [‐]", "  # PENDING: No reason given", "",  #135 (line in Coconut source)
        "Finished in 0.0000 seconds", "1 example, 0 failures, 1 pending"]  #136 (line in Coconut source)



def test_specdoc(run):  #140 (line in Coconut source)
    assert run(nested, plain._replace(configFormatter=Just(specdoc))) == [  #141 (line in Coconut source)
        "",  #142 (line in Coconut source)
        "List as a Monoid",  #143 (line in Coconut source)
        "  mappend",  #144 (line in Coconut source)
        "    is associative",  #145 (line in Coconut source)
        "  mempty",  #146 (line in Coconut source)
        "    is a left identity",  #147 (line in Coconut source)
        "    is a right identity",  #148 (line in Coconut source)
        "Maybe as a Monoid",  #149 (line in Coconut source)
        "  mappend",  #150 (line in Coconut source)
        "    is associative",  #151 (line in Coconut source)
        "",  #152 (line in Coconut source)
        "Finished in 0.0000 seconds",  #153 (line in Coconut source)
        "4 examples, 0 failures"]  #154 (line in Coconut source)



def test_empty_groups_are_left_out(run):  #158 (line in Coconut source)
    spec = mconcat([describe("foo", it("a", True)), describe("bar"), describe("baz", it("b", True))])  #159 (line in Coconut source)
    assert run(spec)[1:5] == ["foo", "  a [✔]", "baz", "  b [✔]"]  #160 (line in Coconut source)



def test_failures(run):  #163 (line in Coconut source)
    spec = describe("Example",  #164 (line in Coconut source)
        it("compares", (shouldBe)("foo bar", "foo baz")),  #165 (line in Coconut source)
        it("raises", lambda: {}["key"]),  #166 (line in Coconut source)
        it("asserts", lambda: assert_equal(1, 2)),  #167 (line in Coconut source)
        it("is false", False))  #168 (line in Coconut source)
    assert run(spec) == [  #170 (line in Coconut source)
        "",  #171 (line in Coconut source)
        "Example",  #172 (line in Coconut source)
        "  compares [✘]",  #173 (line in Coconut source)
        "  raises [✘]",  #174 (line in Coconut source)
        "  asserts [✘]",  #175 (line in Coconut source)
        "  is false [✘]",  #176 (line in Coconut source)
        "",  #177 (line in Coconut source)
        "Failures:",  #178 (line in Coconut source)
        "",  #179 (line in Coconut source)
        "  test_hspec.coco:N: ",  #180 (line in Coconut source)
        "  1) Example compares",  #181 (line in Coconut source)
        '       expected: "foo baz"',  #182 (line in Coconut source)
        '        but got: "foo bar"',  #183 (line in Coconut source)
        "",  #184 (line in Coconut source)
        '  To rerun use: --match "/Example/compares/" --seed 0',  #185 (line in Coconut source)
        "",  #186 (line in Coconut source)
        "  test_hspec.coco:N: ",  #187 (line in Coconut source)
        "  2) Example raises",  #188 (line in Coconut source)
        "       uncaught exception: KeyError",  #189 (line in Coconut source)
        "       'key'",  #190 (line in Coconut source)
        "",  #191 (line in Coconut source)
        '  To rerun use: --match "/Example/raises/" --seed 0',  #192 (line in Coconut source)
        "",  #193 (line in Coconut source)
        "  test_hspec.coco:N: ",  #194 (line in Coconut source)
        "  3) Example asserts",  #195 (line in Coconut source)
        "       1 isn't 2",  #196 (line in Coconut source)
        "",  #197 (line in Coconut source)
        '  To rerun use: --match "/Example/asserts/" --seed 0',  #198 (line in Coconut source)
        "",  #199 (line in Coconut source)
        "  test_hspec.coco:N: ",  #200 (line in Coconut source)
        "  4) Example is false",  #201 (line in Coconut source)
        "",  #202 (line in Coconut source)
        '  To rerun use: --match "/Example/is false/" --seed 0',  #203 (line in Coconut source)
        "",  #204 (line in Coconut source)
        "Randomized with seed 0",  #205 (line in Coconut source)
        "",  #206 (line in Coconut source)
        "Finished in 0.0000 seconds",  #207 (line in Coconut source)
        "4 examples, 4 failures"]  #208 (line in Coconut source)



def assert_equal(x, y):  #212 (line in Coconut source)
# (not an assert, since pytest changes those)
    if x != y:  #214 (line in Coconut source)
        raise AssertionError(f"{x} isn't {y}")  #215 (line in Coconut source)



def test_locations(capsys):  #218 (line in Coconut source)
    line = sys._getframe().f_code.co_firstlineno  #219 (line in Coconut source)
    first = it("a", (shouldBe)(1, 2))  #220 (line in Coconut source)
    second = it("b", lambda: assert_equal(1, 2))  #221 (line in Coconut source)
    unIO(runSpec(describe("x", first, second), plain))  #222 (line in Coconut source)
    found = [int(n) for n in re.findall(r"test_hspec\.coco:(\d+)", capsys.readouterr().out)]  #223 (line in Coconut source)
    with open(__file__.replace("/prelude/", "/prelude-source/").removesuffix(".py") + ".coco") as file:  #224 (line in Coconut source)
        source = file.read().splitlines()  #225 (line in Coconut source)
    assert line > 0 and len(found) == 2  #226 (line in Coconut source)
    assert "shouldBe" in source[found[0] - 1] and "raise AssertionError" in source[found[1] - 1]  #227 (line in Coconut source)



def test_colors(capsys):  #230 (line in Coconut source)
    unIO(runSpec(it("x", (shouldBe)("foo bar", "foo baz")), plain._replace(configColorMode=Just(True))))  #231 (line in Coconut source)
    out = capsys.readouterr().out  #232 (line in Coconut source)
    assert "x [\x1b[31m✘\x1b[0m]" in out, _coconut_assert_msg('"x [\\x1b[31m\u2718\\x1b[0m]" in out', 'out', out)  #233 (line in Coconut source)
    assert '\x1b[31m       expected: \x1b[0m"foo \x1b[32mbaz\x1b[0m"' in out, _coconut_assert_msg('\'\\x1b[31m       expected: \\x1b[0m"foo \\x1b[32mbaz\\x1b[0m"\' in out', 'out', out)  #234 (line in Coconut source)
    assert '\x1b[31m        but got: \x1b[0m"foo \x1b[31mbar\x1b[0m"' in out, _coconut_assert_msg('\'\\x1b[31m        but got: \\x1b[0m"foo \\x1b[31mbar\\x1b[0m"\' in out', 'out', out)  #235 (line in Coconut source)
    assert "\x1b[31m1 example, 1 failure\n\x1b[0m" in out, _coconut_assert_msg('"\\x1b[31m1 example, 1 failure\\n\\x1b[0m" in out', 'out', out)  #236 (line in Coconut source)



def test_long_diffs(run):  #239 (line in Coconut source)
    lines = [str(n) for n in range(20)]  #240 (line in Coconut source)
    spec = it("x", expectationFailureOf("\n".join(lines), "\n".join(lines[:10] + ["ten",] + lines[11:])))  #241 (line in Coconut source)
    out = run(spec)  #242 (line in Coconut source)
    start = out.index("       expected: @@ 7 lines omitted @@")  #243 (line in Coconut source)
    indent = " " * 17  #244 (line in Coconut source)
    assert out[start + 1:start + 9] == [  #245 (line in Coconut source)
        indent + x for x in ["7", "8", "9", "10", "11", "12", "13", "@@ 6 lines omitted @@"]]  #246 (line in Coconut source)



def expectationFailureOf(expected, actual):  #250 (line in Coconut source)
    from prelude.Test.HUnit import ExpectedButGot  #251 (line in Coconut source)

    def fail():  #253 (line in Coconut source)
        raise HUnitFailure(ExpectedButGot(Nothing(), expected, actual))  #254 (line in Coconut source)


    return fail  #256 (line in Coconut source)



def test_other_formatters(run):  #259 (line in Coconut source)
    spec = mconcat([it("a", True), it("b", False), it("c", pending)])  #260 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(progress)))[0] == ".F."  #261 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(silent))) == []  #262 (line in Coconut source)
    counts = silent._replace(formatterDone=(bind)(getFailCount,  #263 (line in Coconut source)
        (lambda n: (bind)(getTotalCount, (lambda m: writeLine(f"{n} of {m}"))))))  #264 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(counts))) == ["1 of 3",]  #266 (line in Coconut source)



def test_requirements():  #269 (line in Coconut source)
    assert formatRequirement((("Data", "List"), "works")) == "Data.List works"  #270 (line in Coconut source)
    assert formatRequirement(((), "works")) == "works"  #271 (line in Coconut source)
    assert formatRequirement((("reverse", "of a list"), "works")) == "reverse, of a list, works"  #272 (line in Coconut source)
    assert joinPath((("a", "b"), "c")) == "/a/b/c/"  #273 (line in Coconut source)


# Examples:



@_coconut_tco  #279 (line in Coconut source)
def summary(spec, config=plain):  #279 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSpec(spec, config._replace(configFormatter=Just(silent))))  #279 (line in Coconut source)



def test_kinds_of_examples():  #282 (line in Coconut source)
    def _coconut_lambda_0(x: int):  #285 (line in Coconut source)
        return x == x  #285 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #283 (line in Coconut source)
        lambda: {"int": lambda: int})  #285 (line in Coconut source)



    good = [  #283 (line in Coconut source)
        True, (shouldBe)(1, 1), lambda: None, lambda: True, lambda: (shouldBe)(1, 1), [(shouldBe)(1, 1), (shouldBe)(2, 2)], [],  #284 (line in Coconut source)
        qc_property(_coconut_lambda_0), IO(lambda: 3)]  #285 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #289 (line in Coconut source)
        return x < 5  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #287 (line in Coconut source)
        lambda: {"int": lambda: int})  #289 (line in Coconut source)



    bad = [  #287 (line in Coconut source)
        False, (shouldBe)(1, 2), lambda: False, lambda: (shouldBe)(1, 2), [(shouldBe)(1, 1), (shouldBe)(2, 1)],  #288 (line in Coconut source)
        qc_property(_coconut_lambda_1), lambda: 1 // 0]  #289 (line in Coconut source)
    assert summary(mconcat([it("x", e) for e in good])) == Summary(len(good), 0)  #291 (line in Coconut source)
    assert summary(mconcat([it("x", e) for e in bad])) == Summary(len(bad), len(bad))  #292 (line in Coconut source)



def small(x: int):  #295 (line in Coconut source)
    return x < 10  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #295 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def equals(x: int):  #296 (line in Coconut source)
    return _coconut_tail_call_of((shouldBe))((x + 1), x)  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(equals)  #296 (line in Coconut source)


def divides(x: int):  #297 (line in Coconut source)
    return 1 // x == x  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divides)  #297 (line in Coconut source)


def test_properties(run):  #300 (line in Coconut source)
# (the seed settles which tests run)
    out = "\n".join(run(mconcat([prop("small", small), prop("equals", equals), prop("divides", divides)])))  #302 (line in Coconut source)
    assert re.search(r"1\) small\n +Falsifi\w+ \(after \d+ tests? and \d+ shrinks?\):\n +10\n", out)  #303 (line in Coconut source)
    assert "expected: 0\n" in out and "but got: 1\n" in out  #304 (line in Coconut source)
    assert "uncaught exception: ZeroDivisionError" in out, _coconut_assert_msg('"uncaught exception: ZeroDivisionError" in out', 'out', out)  #305 (line in Coconut source)
    runs = unIO(newIORef(0))  #306 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _coconut_lambda_2(_: int):  #307 (line in Coconut source)
        return _coconut_tail_call_of(ioProperty)((seqM)(modifyIORef(runs, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), return_(True)))  #307 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #307 (line in Coconut source)



    counted = _coconut_lambda_2  #307 (line in Coconut source)
    assert summary(modifyMaxSuccess(const(7), it("x", qc_property(counted)))) == Summary(1, 0)  #308 (line in Coconut source)
    assert unIO(readIORef(runs)) == 7  #309 (line in Coconut source)
    assert summary(xprop("x", small)) == Summary(1, 0)  #310 (line in Coconut source)



def test_do_notation():  #313 (line in Coconut source)
    @do  #314 (line in Coconut source)
    async def spec() -> Spec:  #315 (line in Coconut source)
        n = await runIO(IO(lambda: 3))  #316 (line in Coconut source)
        await describe("a", it("x", (shouldBe)(n, 3)))  #317 (line in Coconut source)
        await mapM_(lambda i: it(str(i), i < n), [0, 1, 2])  #318 (line in Coconut source)
        return it("last", False)  #319 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(spec, None, lambda: {"Spec": lambda: Spec})  #314 (line in Coconut source)


    assert summary(spec()) == Summary(5, 1)  #321 (line in Coconut source)



def test_pending_and_focus():  #324 (line in Coconut source)
    boom = lambda: error("ran")  #325 (line in Coconut source)
    assert summary(mconcat([xit("a", boom), xdescribe("b", it("c", boom))])) == Summary(2, 0)  #326 (line in Coconut source)
    assert summary(mconcat([it("a", boom), fit("b", True)])) == Summary(1, 0)  #327 (line in Coconut source)
    assert summary(mconcat([it("a", boom), fdescribe("b", it("c", True), it("d", True))])) == Summary(2, 0)  #328 (line in Coconut source)
# an inner focus wins
    assert summary(fdescribe("a", it("b", boom), fit("c", True))) == Summary(1, 0)  #330 (line in Coconut source)
    focused = mconcat([it("a", True), it("b", True)])  #331 (line in Coconut source)
    assert summary(focused, plain._replace(configFocusedOnly=True)) == Summary(0, 0)  #332 (line in Coconut source)


# Hooks:



@pytest.fixture  #338 (line in Coconut source)
def log():  #339 (line in Coconut source)
    """A list of what happened, and an action that adds to it."""  #340 (line in Coconut source)
    ref = unIO(newIORef([]))  #341 (line in Coconut source)
    return (lambda: unIO(readIORef(ref)), lambda x: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #342 (line in Coconut source)



def test_before_and_after(log):  #345 (line in Coconut source)
    seen, say = log  #346 (line in Coconut source)
    spec = before((seqM)(say("before"), IO(lambda: 3)), after(lambda x: say(f"after {x}"),  #347 (line in Coconut source)
        it("a", lambda x: say(f"a {x}")),  #348 (line in Coconut source)
        it("b", lambda x: (seqM)(say("b"), ((shouldBe)(x, 4)))),  #349 (line in Coconut source)
        it("c", say("c"))))  #350 (line in Coconut source)
    assert summary(spec) == Summary(3, 1)  #352 (line in Coconut source)
    assert seen() == ["before", "a 3", "after 3", "before", "b", "after 3", "before", "c", "after 3"]  #353 (line in Coconut source)



def test_around(log):  #356 (line in Coconut source)
    seen, say = log  #357 (line in Coconut source)
    spec = around_(lambda act: (seqM)((seqM)(say("in"), act), say("out")),  #358 (line in Coconut source)
        before_(say("before"), after_(say("after"), it("a", say("a")))))  #359 (line in Coconut source)
    assert summary(spec) == Summary(1, 0)  #361 (line in Coconut source)
    assert seen() == ["in", "before", "a", "after", "out"]  #362 (line in Coconut source)
    subjects = mconcat([  #363 (line in Coconut source)
        around(lambda act: act(1), it("a", lambda x: x == 1), beforeWith(lambda x: return_(x + 1), it("b", lambda x: x == 2))),  #364 (line in Coconut source)
        before(IO(lambda: 5), mapSubject(str, it("c", lambda x: x == "5")), ignoreSubject(it("d", lambda x: x == ()))),  #365 (line in Coconut source)
        aroundWith(lambda act: lambda _: act("x"), it("e", lambda x: x == "x"))])  #366 (line in Coconut source)
    assert summary(subjects) == Summary(5, 0)  #368 (line in Coconut source)



def test_all_hooks(log):  #371 (line in Coconut source)
    seen, say = log  #372 (line in Coconut source)
    spec = describe("x",  #373 (line in Coconut source)
        beforeAll((seqM)(say("start"), IO(lambda: 7)), afterAll(lambda x: say(f"end {x}"),  #374 (line in Coconut source)
            it("a", lambda x: say(f"a {x}")),  #375 (line in Coconut source)
            describe("y", it("b", lambda x: say(f"b {x}"))))),  #376 (line in Coconut source)
        it("c", say("c")))  #378 (line in Coconut source)
    assert summary(spec) == Summary(3, 0)  #380 (line in Coconut source)
    assert seen() == ["start", "a 7", "b 7", "end 7", "c"]  #381 (line in Coconut source)



def test_around_all(log):  #384 (line in Coconut source)
    seen, say = log  #385 (line in Coconut source)
    spec = mconcat([  #386 (line in Coconut source)
        aroundAll(lambda act: (seqM)((seqM)(say("in"), act(1)), say("out")), it("a", lambda x: say(f"a {x}")), it("b", say("b"))),  #387 (line in Coconut source)
        aroundAll_(lambda act: (seqM)((seqM)(say("in_"), act), say("out_")), it("c", say("c")))])  #388 (line in Coconut source)
    assert summary(spec) == Summary(3, 0)  #390 (line in Coconut source)
    assert seen() == ["in", "a 1", "b", "out", "in_", "c", "out_"]  #391 (line in Coconut source)



def test_failing_hooks(run, log):  #394 (line in Coconut source)
    seen, say = log  #395 (line in Coconut source)
    out = run(beforeAll_(IO(lambda: error("broken")), it("a", True), it("b", True)))  #396 (line in Coconut source)
    assert out[1:4] == ["a [✘]", "b [‐]", "  # PENDING: exception in beforeAll_-hook (see previous failure)"]  #397 (line in Coconut source)
    assert out[-1] == "2 examples, 1 failure, 1 pending", _coconut_assert_msg('out[-1] == "2 examples, 1 failure, 1 pending"', 'out[-1]', out[-1])  #398 (line in Coconut source)
    after_out = run(afterAll_(IO(lambda: error("broken")), it("a", True), it("b", True)))  #399 (line in Coconut source)
    assert after_out[1:3] == ["a [✔]", "b [✘]"]  #400 (line in Coconut source)
    assert "       in afterAll-hook:" in after_out, _coconut_assert_msg('"       in afterAll-hook:" in after_out', 'after_out', after_out)  #401 (line in Coconut source)
    assert summary(aroundAll(lambda act: (seqM)(act(1), IO(lambda: error("no"))), it("a", True))) == Summary(1, 1)  #402 (line in Coconut source)
# a hook still runs after an example that fails
    assert summary(after_(say("after"), it("a", lambda: error("x")))) == Summary(1, 1)  #404 (line in Coconut source)
    assert seen() == ["after",]  #405 (line in Coconut source)



def test_hooks_run_for_each_test_of_a_property(log):  #408 (line in Coconut source)
    seen, say = log  #409 (line in Coconut source)
    def _coconut_lambda_3(_: int):  #410 (line in Coconut source)
        return True  #410 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"int": lambda: int})  #410 (line in Coconut source)



    spec = before_(say("reset"), modifyMaxSuccess(const(5), it("a", qc_property(_coconut_lambda_3))))  #410 (line in Coconut source)
    assert summary(spec) == Summary(1, 0)  #411 (line in Coconut source)
    assert seen() == ["reset",] * 5  #412 (line in Coconut source)
    failing = before_(say("reset"), it("a", qc_property(small)))  #413 (line in Coconut source)
    assert summary(failing) == Summary(1, 1)  #414 (line in Coconut source)
    assert summary(before_(IO(lambda: error("no")), it("a", qc_property(small)))) == Summary(1, 1)  #415 (line in Coconut source)


# Running:



def test_fail_fast(log):  #421 (line in Coconut source)
    seen, say = log  #422 (line in Coconut source)
    spec = afterAll_(say("cleanup"), it("a", say("a")), it("b", False), it("c", say("c")))  #423 (line in Coconut source)
    assert summary(spec, plain._replace(configFailFast=True)) == Summary(2, 1)  #424 (line in Coconut source)
    assert seen() == ["a", "cleanup"]  #425 (line in Coconut source)



def test_parallel(run):  #428 (line in Coconut source)
    waits = [describe(str(i), it("waits", threadDelay(200000))) for i in range(8)]  #429 (line in Coconut source)
    config = plain._replace(configConcurrentJobs=Just(8), configFormatter=Just(specdoc))  #430 (line in Coconut source)
    import time  #431 (line in Coconut source)
    start = time.monotonic()  #432 (line in Coconut source)
    out = run(parallel(*waits), config)  #433 (line in Coconut source)
    assert time.monotonic() - start < 1.2  #434 (line in Coconut source)
    assert [x for x in out if x in "01234567" and x] == list("01234567")  #435 (line in Coconut source)



def test_config_options(run):  #438 (line in Coconut source)
    spec = mconcat([describe("foo", it("a", True), it("b", False)), it("", True), fit("c", pending)])  #439 (line in Coconut source)
    everything = mconcat([describe("foo", it("a", True), it("b", False)), it("c", pending)])  #440 (line in Coconut source)
    assert summary(everything, plain._replace(configFilterPredicate=Just(lambda path: path[1] == "a"))) == Summary(1, 0)  #441 (line in Coconut source)
    assert summary(everything, plain._replace(configSkipPredicate=Just(lambda path: path[1] == "b"))) == Summary(2, 0)  #442 (line in Coconut source)
    assert summary(everything, plain._replace(configDryRun=True)) == Summary(3, 0)  #443 (line in Coconut source)
    assert summary(everything, plain._replace(configFailOnPending=True)) == Summary(3, 2)  #444 (line in Coconut source)
    assert summary(spec, plain._replace(configFailOnFocused=True)) == Summary(1, 1)  #445 (line in Coconut source)
    assert summary(it("", True), plain._replace(configFailOnEmptyDescription=True)) == Summary(1, 1)  #446 (line in Coconut source)
    assert run(it("", True))[1] == "(unspecified behavior) [✔]"  #447 (line in Coconut source)



def test_randomize(log):  #450 (line in Coconut source)
    seen, say = log  #451 (line in Coconut source)
    spec = mconcat([it(str(i), say(i)) for i in range(20)])  #452 (line in Coconut source)
    config = plain._replace(configRandomize=True)  #453 (line in Coconut source)
    assert [summary(spec, config), summary(spec, config)] == [Summary(20, 0),] * 2  #454 (line in Coconut source)
    assert seen()[:20] == seen()[20:] != list(range(20))  #455 (line in Coconut source)
    assert sorted(seen()[:20]) == list(range(20))  #456 (line in Coconut source)



@pytest.fixture  #459 (line in Coconut source)
def command_line(tmp_path, monkeypatch, capsys):  #460 (line in Coconut source)
    """Runs a spec as a program with some arguments, giving its result and output."""  #461 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #462 (line in Coconut source)
    monkeypatch.setenv("HOME", str(tmp_path))  #463 (line in Coconut source)

    def go(spec, *args):  #465 (line in Coconut source)
        done = []  #466 (line in Coconut source)
        exc = raised(lambda: done.append(unIO(withArgs(list(args), hspecResult(spec)))))  # NOQA (a test's own list)  #467 (line in Coconut source)
        out, err = capsys.readouterr()  #468 (line in Coconut source)
        return (done[0] if done else None, exc, normalized(out), err)  #469 (line in Coconut source)


    return go  #471 (line in Coconut source)



two = mconcat([describe("foo", it("a", True)), describe("bar", it("b", False))])  #474 (line in Coconut source)


def test_command_line(command_line, tmp_path, monkeypatch):  #477 (line in Coconut source)
    assert command_line(two)[0] == Summary(2, 1)  #478 (line in Coconut source)
    assert command_line(two, "--match", "foo")[0] == Summary(1, 0)  #479 (line in Coconut source)
    assert command_line(two, "-m", "foo", "-m", "/bar/b/")[0] == Summary(2, 1)  #480 (line in Coconut source)
    assert command_line(two, "--skip=bar", "--no-color")[0] == Summary(1, 0)  #481 (line in Coconut source)
    assert command_line(two, "--format=silent")[2] == []  #482 (line in Coconut source)
    assert command_line(two, "-f", "progress", "--no-color")[2][0] == ".F"  #483 (line in Coconut source)
    assert command_line(two, "--dry-run")[0] == Summary(2, 0)  #484 (line in Coconut source)
    assert command_line(it("x", pending), "--strict")[0] == Summary(1, 1)  #485 (line in Coconut source)
    assert command_line(it("x", pending), "--fail-on=pending,empty", "--no-fail-on", "pending")[0] == Summary(1, 0)  #486 (line in Coconut source)
    (tmp_path / ".hspec").write_text("--match foo  # a comment\n--format=silent\n")  #487 (line in Coconut source)
    assert command_line(two)[0] == Summary(1, 0)  #488 (line in Coconut source)
    assert command_line(two, "--ignore-dot-hspec")[0] == Summary(2, 1)  #489 (line in Coconut source)
    assert command_line(two, "--format=progress")[2] != []  #490 (line in Coconut source)
    (tmp_path / ".hspec").unlink()  #491 (line in Coconut source)
    monkeypatch.setenv("HSPEC_DRY_RUN", "yes")  #492 (line in Coconut source)
    assert command_line(two)[0] == Summary(2, 0)  #493 (line in Coconut source)
    assert command_line(two, "--no-dry-run")[0] == Summary(2, 1)  #494 (line in Coconut source)
    monkeypatch.setenv("HSPEC_DRY_RUN", "maybe")  #495 (line in Coconut source)
    assert "invalid argument `maybe' for `HSPEC_DRY_RUN'" in command_line(two)[3]  #496 (line in Coconut source)



def test_bad_command_lines(command_line):  #499 (line in Coconut source)
    def outcome(*args):  #500 (line in Coconut source)
        _, err, _, message = command_line(two, *args)  #501 (line in Coconut source)
        return (  #502 (line in Coconut source)
            type(err), err.code if (isinstance)(err, SystemExit) else None, message.partition(": ")[2].partition("\n")[0])  #503 (line in Coconut source)


    assert outcome("--jobs=x")[1:] == (1, "invalid argument `x' for `--jobs'")  #506 (line in Coconut source)
    assert outcome("--format=x")[1:] == (1, "invalid argument `x' for `--format'")  #507 (line in Coconut source)
    assert outcome("--nope")[1:] == (1, "unrecognized option `--nope'")  #508 (line in Coconut source)
    assert outcome("stray")[1:] == (1, "unexpected argument `stray'")  #509 (line in Coconut source)
    assert outcome("--match=nothing", "--fail-on=empty")[1] == 1  #510 (line in Coconut source)
    _, _, out, _ = command_line(two, "--help")  #511 (line in Coconut source)
    assert any(("--[no-]fail-fast" in line for line in out)) and any(("--match=PATTERN" in line for line in out))  #512 (line in Coconut source)



def test_exit_status(command_line):  #515 (line in Coconut source)
    exc = raised(lambda: unIO(withArgs(["--format=silent",], hspec(two))))  #516 (line in Coconut source)
    assert (isinstance)(exc, SystemExit) and exc.code == 1  #517 (line in Coconut source)
    assert unIO(withArgs(["--format=silent", "--match=foo"], hspec(two))) == ()  #518 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs(["--format=silent",], hspecWith(plain, two)))), SystemExit)  #519 (line in Coconut source)



def test_rerun(command_line):  #522 (line in Coconut source)
    args = ("--failure-report=report", "--format=silent")  #523 (line in Coconut source)
    fixed = mconcat([describe("foo", it("a", True)), describe("bar", it("b", True))])  #524 (line in Coconut source)
    assert command_line(two, *args)[0] == Summary(2, 1)  #525 (line in Coconut source)
    assert command_line(two, *args, "--rerun")[0] == Summary(1, 1)  #526 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun")[0] == Summary(1, 0)  #527 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun")[0] == Summary(2, 0)  #528 (line in Coconut source)
    assert command_line(two, *args)[0] == Summary(2, 1)  #529 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun", "--rerun-all-on-success")[0] == Summary(2, 0)  #530 (line in Coconut source)


# Megaparsec:



def test_megaparsec():  #536 (line in Coconut source)
    number = L.decimal  #537 (line in Coconut source)
    parse = lambda s: M.parse(number, "", s)  #538 (line in Coconut source)
    passing = [  #539 (line in Coconut source)
        (HM.shouldParse)(parse("12"), 12),  #540 (line in Coconut source)
        (HM.parseSatisfies)(parse("12"), (_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ()))),  #541 (line in Coconut source)
        (HM.shouldFailOn)(parse, "x"),  #542 (line in Coconut source)
        (HM.shouldSucceedOn)(parse, "1"),  #543 (line in Coconut source)
        (HM.shouldFailWith)(parse("x"), HM.err(0, (_coconut_op_U3c_U3e)(HM.utok("x"), HM.elabel("integer")))),  #544 (line in Coconut source)
        (HM.succeedsLeaving)(M.runParser_(number, HM.initialState("12ab")), "ab"),  #545 (line in Coconut source)
        (HM.failsLeaving)(M.runParser_(C.string("abc"), HM.initialState("xyz")), "xyz")]  #546 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #548 (line in Coconut source)
    assert failure((HM.shouldParse)(parse("x"), 1)).startswith("expected: 1\nbut parsing failed with error:\n  1:1:\n")  #549 (line in Coconut source)
    assert failure((HM.shouldParse)(parse("1"), 2)) == "expected: 2\n but got: 1"  #550 (line in Coconut source)
    assert failure((HM.parseSatisfies)(parse("1"), (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())))) == "the value did not satisfy the predicate: 1"  #551 (line in Coconut source)
    assert failure((HM.shouldFailOn)(parse, "1")) == "the parser is expected to fail, but it parsed: 1"  #552 (line in Coconut source)
    assert failure((HM.shouldSucceedOn)(parse, "x")).startswith(  #553 (line in Coconut source)
        "the parser is expected to succeed, but it failed with:\n")  #554 (line in Coconut source)
    assert "but it failed with:\n" in failure((HM.shouldFailWith)(parse("x"), HM.err(0, HM.utok("y"))))  #556 (line in Coconut source)
    assert failure((HM.succeedsLeaving)(M.runParser_(number, HM.initialState("12ab")), "b")) == (  #557 (line in Coconut source)
        'the parser is expected to leave unconsumed input: "b"\nbut it left this: "ab"')  #558 (line in Coconut source)
