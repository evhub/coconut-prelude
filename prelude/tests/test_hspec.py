#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78e1c340

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_hspec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Hspec, against what hspec itself prints."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #22 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.System.Environment import withArgs  #24 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #25 (line in Coconut source)
from prelude.Test.QuickCheck import property as qc_property  #26 (line in Coconut source)
from prelude.Test.QuickCheck import ioProperty  #26 (line in Coconut source)
import prelude.Text.Megaparsec as M  #27 (line in Coconut source)
import prelude.Text.Megaparsec.Char as C  #28 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #29 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Hspec")  # NOQA  #31 (line in Coconut source)
from prelude.Test.Hspec import *  # NOQA  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #31 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import modifyMaxSuccess  #32 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import xprop  #32 (line in Coconut source)
from prelude.Test.Hspec.Runner import runSpec  #33 (line in Coconut source)
from prelude.Test.Hspec.Runner import hspecWith  #33 (line in Coconut source)
from prelude.Test.Hspec.Runner import hspecResult  #33 (line in Coconut source)
from prelude.Test.Hspec.Runner import defaultConfig  #33 (line in Coconut source)
from prelude.Test.Hspec.Runner import Summary  #33 (line in Coconut source)
from prelude.Test.Hspec.Formatters import specdoc  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import progress  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import silent  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import getFailCount  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import getTotalCount  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import writeLine  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import formatRequirement  #40 (line in Coconut source)
from prelude.Test.Hspec.Formatters import joinPath  #40 (line in Coconut source)
import prelude.Test.Hspec.Megaparsec as HM  #50 (line in Coconut source)

from prelude.tests.helpers import posix  #52 (line in Coconut source)
from prelude.tests.helpers import raised  #52 (line in Coconut source)


plain = defaultConfig._replace(  #55 (line in Coconut source)
    configColorMode=Just(False), configUnicodeMode=Just(True), configSeed=Just(0))  #56 (line in Coconut source)


def normalized(out: str) -> list[str]:  #60 (line in Coconut source)
    """The lines of some output, without times or this file's line numbers."""  #61 (line in Coconut source)
    return re.sub(r"(?<=test_hspec\.coco:)\d+", "N", re.sub(r"\S*(?=test_hspec\.coco)", "", re.sub(  #62 (line in Coconut source)
        r"\d\.\d{4} seconds", "0.0000 seconds", out  #63 (line in Coconut source)
        ))).split("\n")[:-1]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalized)  #60 (line in Coconut source)


@pytest.fixture  #67 (line in Coconut source)
def run(capsys):  #68 (line in Coconut source)
    """Runs a spec, giving the lines that it prints."""  #69 (line in Coconut source)

    @_coconut_tco  #71 (line in Coconut source)
    def go(spec, config=plain):  #71 (line in Coconut source)
        unIO(runSpec(spec, config))  #72 (line in Coconut source)
        return _coconut_tail_call_of(normalized)(capsys.readouterr().out)  #73 (line in Coconut source)


    return go  #75 (line in Coconut source)



@_coconut_tco  #78 (line in Coconut source)
def failure(action):  #78 (line in Coconut source)
    """The message that an expectation fails with."""  #79 (line in Coconut source)
    exc = raised(lambda: unIO(action))  #80 (line in Coconut source)
    assert (isinstance)(exc, HUnitFailure)  #81 (line in Coconut source)
    return _coconut_tail_call_of(str)(exc)  #82 (line in Coconut source)


# Expectations:



def test_expectations():  #88 (line in Coconut source)
    passing = [  #89 (line in Coconut source)
        (shouldBe)(1, 1),  #90 (line in Coconut source)
        (shouldSatisfy)(3, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))),  #91 (line in Coconut source)
        (shouldStartWith)("abc", "ab"),  #92 (line in Coconut source)
        (shouldEndWith)([1, 2, 3], [3,]),  #93 (line in Coconut source)
        (shouldContain)("abcd", "bc"),  #94 (line in Coconut source)
        (shouldContain)([1, 2, 3, 4], [2, 3]),  #95 (line in Coconut source)
        (shouldMatchList)([1, 2, 2], [2, 1, 2]),  #96 (line in Coconut source)
        (shouldReturn)(IO(lambda: 3), 3),  #97 (line in Coconut source)
        (shouldNotBe)(1, 2),  #98 (line in Coconut source)
        (shouldNotSatisfy)(1, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))),  #99 (line in Coconut source)
        (shouldNotContain)([1, 2], [2, 1]),  #100 (line in Coconut source)
        (shouldNotReturn)(IO(lambda: 3), 4)]  #101 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #103 (line in Coconut source)
    assert failure((shouldBe)(1, 2)) == "expected: 2\n but got: 1"  #104 (line in Coconut source)
    assert failure((shouldBe)("a", "b")) == 'expected: "b"\n but got: "a"'  #105 (line in Coconut source)
    assert failure((shouldSatisfy)(1, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())))) == "predicate failed on: 1"  #106 (line in Coconut source)
    assert failure((shouldStartWith)([1, 2], [2,])) == "[1,2] does not start with [2]"  #107 (line in Coconut source)
    assert failure((shouldEndWith)([1, 2], [1,])) == "[1,2] does not end with [1]"  #108 (line in Coconut source)
    assert failure((shouldContain)("abc", "x")) == '"abc" does not contain "x"'  #109 (line in Coconut source)
    assert failure((shouldNotContain)("abc", "b")) == '"abc" does contain "b"'  #110 (line in Coconut source)
    assert failure((shouldReturn)(IO(lambda: 3), 4)) == "expected: 4\n but got: 3"  #111 (line in Coconut source)
    assert failure((shouldNotReturn)(IO(lambda: 3), 3)) == "not expected: 3"  #112 (line in Coconut source)
    assert failure((shouldNotSatisfy)(1, (_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ())))) == "predicate succeeded on: 1"  #113 (line in Coconut source)
    assert failure((shouldMatchList)([1, 2], [2, 3, 3])) == "\n".join([  #114 (line in Coconut source)
        "Actual list is not a permutation of expected list!",  #115 (line in Coconut source)
        "  expected elements: [2,3,3]",  #116 (line in Coconut source)
        "  actual elements:   [1,2]",  #117 (line in Coconut source)
        "  missing elements:  [3,3]",  #118 (line in Coconut source)
        "  extra elements:    [1]"])  #119 (line in Coconut source)



def test_should_throw():  #123 (line in Coconut source)
    passing = [  #124 (line in Coconut source)
        (shouldThrow)((lambda: int("x")), ValueError),  #125 (line in Coconut source)
        (shouldThrow)((lambda: error("oh no")), errorCall("oh no")),  #126 (line in Coconut source)
        (shouldThrow)((lambda: error("oh no")), anyErrorCall),  #127 (line in Coconut source)
        (shouldThrow)(IO(lambda: 1 // 0), anyArithException),  #128 (line in Coconut source)
        (shouldThrow)((lambda: open("/nonexistent")), anyIOException),  #129 (line in Coconut source)
        (shouldThrow)((lambda: {}["k"]), KeyError("k")),  #130 (line in Coconut source)
        (shouldThrow)((lambda: {}["k"]), (lambda e: e.args == ("k",))),  #131 (line in Coconut source)
        (shouldThrow)((lambda: 1 // 0), anyException)]  #132 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #134 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        failure((shouldThrow)((lambda: 1), ValueError))  #136 (line in Coconut source)
        == "did not get expected exception: ValueError")  #137 (line in Coconut source)
    assert failure((shouldThrow)((lambda: error("a")), errorCall("b"))) == (  #139 (line in Coconut source)
        "predicate failed on expected exception: ErrorCall\na")  #140 (line in Coconut source)
    assert (  #142 (line in Coconut source)
        (isinstance)(  #144 (line in Coconut source)
        raised(lambda: unIO((shouldThrow)((lambda: 1 // 0), ValueError))),  #143 (line in Coconut source)
        ZeroDivisionError))  #144 (line in Coconut source)


# Output:



nested = mconcat([  #151 (line in Coconut source)
    describe("List as a Monoid",  #152 (line in Coconut source)
        describe("mappend", it("is associative", True)),  #153 (line in Coconut source)
        describe(  #154 (line in Coconut source)
            "mempty", it("is a left identity", True), it("is a right identity", True))),  #155 (line in Coconut source)
    describe("Maybe as a Monoid", describe("mappend", it("is associative", True)))])  #158 (line in Coconut source)


def test_checks(run):  #162 (line in Coconut source)
    assert run(it("foo", True)) == [  #163 (line in Coconut source)
        "", "foo [✔]", "", "Finished in 0.0000 seconds", "1 example, 0 failures"]  #164 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        run(it("foo", True), plain._replace(configUnicodeMode=Just(False)))[1]  #167 (line in Coconut source)
        == "foo [v]")  #168 (line in Coconut source)
    assert (  #170 (line in Coconut source)
        run(it("foo", False), plain._replace(configUnicodeMode=Just(False)))[1]  #171 (line in Coconut source)
        == "foo [x]")  #172 (line in Coconut source)
    assert run(it("foo", pendingWith("later")))[1:3] == ["foo [‐]", "  # PENDING: later"]  #174 (line in Coconut source)
    assert run(it("foo", pending)) == [  #175 (line in Coconut source)
        "", "foo [‐]", "  # PENDING: No reason given", "",  #176 (line in Coconut source)
        "Finished in 0.0000 seconds", "1 example, 0 failures, 1 pending"]  #177 (line in Coconut source)



def test_specdoc(run):  #181 (line in Coconut source)
    assert run(nested, plain._replace(configFormatter=Just(specdoc))) == [  #182 (line in Coconut source)
        "",  #183 (line in Coconut source)
        "List as a Monoid",  #184 (line in Coconut source)
        "  mappend",  #185 (line in Coconut source)
        "    is associative",  #186 (line in Coconut source)
        "  mempty",  #187 (line in Coconut source)
        "    is a left identity",  #188 (line in Coconut source)
        "    is a right identity",  #189 (line in Coconut source)
        "Maybe as a Monoid",  #190 (line in Coconut source)
        "  mappend",  #191 (line in Coconut source)
        "    is associative",  #192 (line in Coconut source)
        "",  #193 (line in Coconut source)
        "Finished in 0.0000 seconds",  #194 (line in Coconut source)
        "4 examples, 0 failures"]  #195 (line in Coconut source)



def test_empty_groups_are_left_out(run):  #199 (line in Coconut source)
    spec = mconcat(  #200 (line in Coconut source)
        [describe("foo", it("a", True)), describe("bar"), describe("baz", it("b", True))])  #201 (line in Coconut source)
    assert run(spec)[1:5] == ["foo", "  a [✔]", "baz", "  b [✔]"]  #203 (line in Coconut source)



def test_failures(run):  #206 (line in Coconut source)
    spec = describe("Example",  #207 (line in Coconut source)
        it("compares", (shouldBe)("foo bar", "foo baz")),  #208 (line in Coconut source)
        it("raises", lambda: {}["key"]),  #209 (line in Coconut source)
        it("asserts", lambda: assert_equal(1, 2)),  #210 (line in Coconut source)
        it("is false", False))  #211 (line in Coconut source)
    assert run(spec) == [  #213 (line in Coconut source)
        "",  #214 (line in Coconut source)
        "Example",  #215 (line in Coconut source)
        "  compares [✘]",  #216 (line in Coconut source)
        "  raises [✘]",  #217 (line in Coconut source)
        "  asserts [✘]",  #218 (line in Coconut source)
        "  is false [✘]",  #219 (line in Coconut source)
        "",  #220 (line in Coconut source)
        "Failures:",  #221 (line in Coconut source)
        "",  #222 (line in Coconut source)
        "  test_hspec.coco:N: ",  #223 (line in Coconut source)
        "  1) Example compares",  #224 (line in Coconut source)
        '       expected: "foo baz"',  #225 (line in Coconut source)
        '        but got: "foo bar"',  #226 (line in Coconut source)
        "",  #227 (line in Coconut source)
        '  To rerun use: --match "/Example/compares/" --seed 0',  #228 (line in Coconut source)
        "",  #229 (line in Coconut source)
        "  test_hspec.coco:N: ",  #230 (line in Coconut source)
        "  2) Example raises",  #231 (line in Coconut source)
        "       uncaught exception: KeyError",  #232 (line in Coconut source)
        "       'key'",  #233 (line in Coconut source)
        "",  #234 (line in Coconut source)
        '  To rerun use: --match "/Example/raises/" --seed 0',  #235 (line in Coconut source)
        "",  #236 (line in Coconut source)
        "  test_hspec.coco:N: ",  #237 (line in Coconut source)
        "  3) Example asserts",  #238 (line in Coconut source)
        "       1 isn't 2",  #239 (line in Coconut source)
        "",  #240 (line in Coconut source)
        '  To rerun use: --match "/Example/asserts/" --seed 0',  #241 (line in Coconut source)
        "",  #242 (line in Coconut source)
        "  test_hspec.coco:N: ",  #243 (line in Coconut source)
        "  4) Example is false",  #244 (line in Coconut source)
        "",  #245 (line in Coconut source)
        '  To rerun use: --match "/Example/is false/" --seed 0',  #246 (line in Coconut source)
        "",  #247 (line in Coconut source)
        "Randomized with seed 0",  #248 (line in Coconut source)
        "",  #249 (line in Coconut source)
        "Finished in 0.0000 seconds",  #250 (line in Coconut source)
        "4 examples, 4 failures"]  #251 (line in Coconut source)



def assert_equal(x, y):  #255 (line in Coconut source)
    # (not an assert, since pytest changes those)
    if x != y:  #257 (line in Coconut source)
        raise AssertionError(f"{x} isn't {y}")  #258 (line in Coconut source)



def test_locations(capsys):  #261 (line in Coconut source)
    line = sys._getframe().f_code.co_firstlineno  #262 (line in Coconut source)
    first = it("a", (shouldBe)(1, 2))  #263 (line in Coconut source)
    second = it("b", lambda: assert_equal(1, 2))  #264 (line in Coconut source)
    unIO(runSpec(describe("x", first, second), plain))  #265 (line in Coconut source)
    found = [  #266 (line in Coconut source)
        int(n) for n in re.findall(r"test_hspec\.coco:(\d+)", capsys.readouterr().out)]  #267 (line in Coconut source)
    with open(  #269 (line in Coconut source)
        posix(__file__).replace("/prelude/", "/prelude-source/").removesuffix(".py")  #270 (line in Coconut source)
        + ".coco",  #271 (line in Coconut source)
        encoding="utf-8"  #272 (line in Coconut source)
        ) as file:  #273 (line in Coconut source)
        source = file.read().splitlines()  #274 (line in Coconut source)
    assert line > 0 and len(found) == 2  #275 (line in Coconut source)
    assert "shouldBe" in source[found[0] - 1] and "raise AssertionError" in source[  #276 (line in Coconut source)
        found[1] - 1]  #277 (line in Coconut source)



def test_colors(capsys):  #281 (line in Coconut source)
    unIO(  #282 (line in Coconut source)
        runSpec(  #283 (line in Coconut source)
            it("x", (shouldBe)("foo bar", "foo baz")),  #284 (line in Coconut source)
            plain._replace(configColorMode=Just(True))))  #285 (line in Coconut source)
    out = capsys.readouterr().out  #288 (line in Coconut source)
    assert "x [\x1b[31m✘\x1b[0m]" in out, TYPE_CHECKING or _coconut_assert_msg('"x [\\x1b[31m\u2718\\x1b[0m]" in out', 'out', out)  #289 (line in Coconut source)
    assert '\x1b[31m       expected: \x1b[0m"foo \x1b[32mbaz\x1b[0m"' in out, TYPE_CHECKING or _coconut_assert_msg('\'\\x1b[31m       expected: \\x1b[0m"foo \\x1b[32mbaz\\x1b[0m"\' in out', 'out', out)  #290 (line in Coconut source)
    assert '\x1b[31m        but got: \x1b[0m"foo \x1b[31mbar\x1b[0m"' in out, TYPE_CHECKING or _coconut_assert_msg('\'\\x1b[31m        but got: \\x1b[0m"foo \\x1b[31mbar\\x1b[0m"\' in out', 'out', out)  #291 (line in Coconut source)
    assert "\x1b[31m1 example, 1 failure\n\x1b[0m" in out, TYPE_CHECKING or _coconut_assert_msg('"\\x1b[31m1 example, 1 failure\\n\\x1b[0m" in out', 'out', out)  #292 (line in Coconut source)



def test_long_diffs(run):  #295 (line in Coconut source)
    lines = [str(n) for n in range(20)]  #296 (line in Coconut source)
    spec = it(  #297 (line in Coconut source)
        "x",  #298 (line in Coconut source)
        expectationFailureOf(  #299 (line in Coconut source)
            "\n".join(lines), "\n".join(lines[:10] + ["ten",] + lines[11:])))  #300 (line in Coconut source)
    out = run(spec)  #303 (line in Coconut source)
    start = out.index("       expected: @@ 7 lines omitted @@")  #304 (line in Coconut source)
    indent = " " * 17  #305 (line in Coconut source)
    assert out[start + 1:start + 9] == [  #306 (line in Coconut source)
        indent + x  #307 (line in Coconut source)
        for x in ["7", "8", "9", "10", "11", "12", "13", "@@ 6 lines omitted @@"]]  #308 (line in Coconut source)



def expectationFailureOf(expected, actual):  #312 (line in Coconut source)
    from prelude.Test.HUnit import ExpectedButGot  #313 (line in Coconut source)

    def fail():  #315 (line in Coconut source)
        raise HUnitFailure(ExpectedButGot(Nothing(), expected, actual))  #316 (line in Coconut source)


    return fail  #318 (line in Coconut source)



def test_other_formatters(run):  #321 (line in Coconut source)
    spec = mconcat([it("a", True), it("b", False), it("c", pending)])  #322 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(progress)))[0] == ".F."  #323 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(silent))) == []  #324 (line in Coconut source)
    counts = silent._replace(formatterDone=(bind)(getFailCount,  #325 (line in Coconut source)
        (lambda n: (bind)(getTotalCount, (lambda m: writeLine(f"{n} of {m}"))))))  #326 (line in Coconut source)
    assert run(spec, plain._replace(configFormatter=Just(counts))) == ["1 of 3",]  #328 (line in Coconut source)



def test_requirements():  #331 (line in Coconut source)
    assert formatRequirement((("Data", "List"), "works")) == "Data.List works"  #332 (line in Coconut source)
    assert formatRequirement(((), "works")) == "works"  #333 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        formatRequirement((("reverse", "of a list"), "works"))  #335 (line in Coconut source)
        == "reverse, of a list, works")  #336 (line in Coconut source)
    assert joinPath((("a", "b"), "c")) == "/a/b/c/"  #338 (line in Coconut source)


# Examples:



@_coconut_tco  #344 (line in Coconut source)
def summary(spec, config=plain):  #344 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #344 (line in Coconut source)
        runSpec(spec, config._replace(configFormatter=Just(silent))))  #345 (line in Coconut source)



def test_kinds_of_examples():  #349 (line in Coconut source)
    def _coconut_lambda_0(x: int):  #358 (line in Coconut source)
        return x == x  #358 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #350 (line in Coconut source)
        lambda: {"int": lambda: int})  #358 (line in Coconut source)



    good = [  #350 (line in Coconut source)
        True,  #351 (line in Coconut source)
        (shouldBe)(1, 1), lambda: None, lambda: True,  #352 (line in Coconut source)
        lambda: (shouldBe)(1, 1),  #355 (line in Coconut source)
        [(shouldBe)(1, 1), (shouldBe)(2, 2)], [],  #356 (line in Coconut source)
        qc_property(_coconut_lambda_0), IO(lambda: 3)]  #358 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #366 (line in Coconut source)
        return x < 5  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #360 (line in Coconut source)
        lambda: {"int": lambda: int})  #366 (line in Coconut source)



    bad = [  #360 (line in Coconut source)
        False,  #361 (line in Coconut source)
        (shouldBe)(1, 2), lambda: False, lambda: (shouldBe)(1, 2),  #365 (line in Coconut source)
        [(shouldBe)(1, 1),  #362 (line in Coconut source)
        (shouldBe)(2,  #364 (line in Coconut source)
        1)],  #365 (line in Coconut source)
        qc_property(_coconut_lambda_1), lambda: 1 // 0]  #366 (line in Coconut source)
    assert summary(mconcat([it("x", e) for e in good])) == Summary(len(good), 0)  #368 (line in Coconut source)
    assert summary(mconcat([it("x", e) for e in bad])) == Summary(len(bad), len(bad))  #369 (line in Coconut source)



def small(x: int):  #372 (line in Coconut source)
    return x < 10  #372 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #372 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def equals(x: int):  #373 (line in Coconut source)
    return _coconut_tail_call_of((shouldBe))((x + 1), x)  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(equals)  #373 (line in Coconut source)


def divides(x: int):  #374 (line in Coconut source)
    return 1 // x == x  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divides)  #374 (line in Coconut source)


def test_properties(run):  #377 (line in Coconut source)
    # (the seed settles which tests run)
    out = "\n".join(  #379 (line in Coconut source)
        run(  #380 (line in Coconut source)
            mconcat(  #381 (line in Coconut source)
                [prop("small", small), prop("equals", equals), prop("divides", divides)])))  #382 (line in Coconut source)
    assert re.search(  #386 (line in Coconut source)
        r"1\) small\n +Falsifi\w+ \(after \d+ tests? and \d+ shrinks?\):\n +10\n", out)  #387 (line in Coconut source)
    assert "expected: 0\n" in out and "but got: 1\n" in out  #389 (line in Coconut source)
    assert "uncaught exception: ZeroDivisionError" in out, TYPE_CHECKING or _coconut_assert_msg('"uncaught exception: ZeroDivisionError" in out', 'out', out)  #390 (line in Coconut source)
    runs = unIO(newIORef(0))  #391 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _coconut_lambda_2(_: int):  #392 (line in Coconut source)
        return _coconut_tail_call_of(ioProperty)((seqM)(modifyIORef(runs, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), return_(True)))  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #392 (line in Coconut source)



    counted = _coconut_lambda_2  #392 (line in Coconut source)
    assert summary(modifyMaxSuccess(const(7), it("x", qc_property(counted)))) == Summary(  #393 (line in Coconut source)
        1, 0)  #394 (line in Coconut source)
    assert unIO(readIORef(runs)) == 7  #396 (line in Coconut source)
    assert summary(xprop("x", small)) == Summary(1, 0)  #397 (line in Coconut source)



def test_do_notation():  #400 (line in Coconut source)
    @do  #401 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Spec": lambda: not TYPE_CHECKING and Spec})  #402 (line in Coconut source)
    async def spec() -> Spec:  #402 (line in Coconut source)
        n = await runIO(IO(lambda: 3))  #403 (line in Coconut source)
        await describe("a", it("x", (shouldBe)(n, 3)))  #404 (line in Coconut source)
        await mapM_(lambda i: it(str(i), i < n), [0, 1, 2])  #405 (line in Coconut source)
        return it("last", False)  #406 (line in Coconut source)


    assert summary(spec()) == Summary(5, 1)  #408 (line in Coconut source)



def test_pending_and_focus():  #411 (line in Coconut source)
    boom = lambda: error("ran")  #412 (line in Coconut source)
    assert summary(mconcat([xit("a", boom), xdescribe("b", it("c", boom))])) == Summary(  #413 (line in Coconut source)
        2, 0)  #414 (line in Coconut source)
    assert summary(mconcat([it("a", boom), fit("b", True)])) == Summary(1, 0)  #416 (line in Coconut source)
    assert (  #417 (line in Coconut source)
        summary(mconcat([it("a", boom), fdescribe("b", it("c", True), it("d", True))]))  #418 (line in Coconut source)
        == Summary(2, 0))  #419 (line in Coconut source)
    # an inner focus wins
    assert summary(fdescribe("a", it("b", boom), fit("c", True))) == Summary(1, 0)  #422 (line in Coconut source)
    focused = mconcat([it("a", True), it("b", True)])  #423 (line in Coconut source)
    assert summary(focused, plain._replace(configFocusedOnly=True)) == Summary(0, 0)  #424 (line in Coconut source)


# Hooks:



@pytest.fixture  #430 (line in Coconut source)
def log():  #431 (line in Coconut source)
    """A list of what happened, and an action that adds to it."""  #432 (line in Coconut source)
    ref = unIO(newIORef([]))  #433 (line in Coconut source)
    return (lambda: unIO(readIORef(ref)), lambda x: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #434 (line in Coconut source)



def test_before_and_after(log):  #437 (line in Coconut source)
    seen, say = log  #438 (line in Coconut source)
    spec = before((seqM)(say("before"), IO(lambda: 3)), after(lambda x: say(f"after {x}"),  #439 (line in Coconut source)
        it("a", lambda x: say(f"a {x}")),  #440 (line in Coconut source)
        it("b", lambda x: (seqM)(say("b"), ((shouldBe)(x, 4)))),  #441 (line in Coconut source)
        it("c", say("c"))))  #442 (line in Coconut source)
    assert summary(spec) == Summary(3, 1)  #444 (line in Coconut source)
    assert seen() == [  #445 (line in Coconut source)
        "before", "a 3", "after 3", "before", "b", "after 3", "before", "c", "after 3"]  #446 (line in Coconut source)



def test_around(log):  #450 (line in Coconut source)
    seen, say = log  #451 (line in Coconut source)
    spec = around_(lambda act: (seqM)((seqM)(say("in"), act), say("out")),  #452 (line in Coconut source)
        before_(say("before"), after_(say("after"), it("a", say("a")))))  #453 (line in Coconut source)
    assert summary(spec) == Summary(1, 0)  #455 (line in Coconut source)
    assert seen() == ["in", "before", "a", "after", "out"]  #456 (line in Coconut source)
    subjects = mconcat([  #457 (line in Coconut source)
        around(  #458 (line in Coconut source)
            lambda act: act(1),  #459 (line in Coconut source)
            it("a", lambda x: x == 1),  #460 (line in Coconut source)
            beforeWith(lambda x: return_(x + 1), it("b", lambda x: x == 2))),  #461 (line in Coconut source)
        before(  #463 (line in Coconut source)
            IO(lambda: 5),  #464 (line in Coconut source)
            mapSubject(str, it("c", lambda x: x == "5")),  #465 (line in Coconut source)
            ignoreSubject(it("d", lambda x: x == ()))),  #466 (line in Coconut source)
        aroundWith(lambda act: lambda _: act("x"), it("e", lambda x: x == "x"))])  #468 (line in Coconut source)
    assert summary(subjects) == Summary(5, 0)  #470 (line in Coconut source)



def test_all_hooks(log):  #473 (line in Coconut source)
    seen, say = log  #474 (line in Coconut source)
    spec = describe("x",  #475 (line in Coconut source)
        beforeAll((seqM)(say("start"), IO(lambda: 7)), afterAll(lambda x: say(f"end {x}"),  #476 (line in Coconut source)
            it("a", lambda x: say(f"a {x}")),  #477 (line in Coconut source)
            describe("y", it("b", lambda x: say(f"b {x}"))))),  #478 (line in Coconut source)
        it("c", say("c")))  #480 (line in Coconut source)
    assert summary(spec) == Summary(3, 0)  #482 (line in Coconut source)
    assert seen() == ["start", "a 7", "b 7", "end 7", "c"]  #483 (line in Coconut source)



def test_around_all(log):  #486 (line in Coconut source)
    seen, say = log  #487 (line in Coconut source)
    spec = mconcat([  #488 (line in Coconut source)
        aroundAll(  #489 (line in Coconut source)
            lambda act: (seqM)((seqM)(say("in"), act(1)), say("out")),  #490 (line in Coconut source)
            it("a", lambda x: say(f"a {x}")),  #491 (line in Coconut source)
            it("b", say("b"))),  #492 (line in Coconut source)
        aroundAll_(lambda act: (seqM)((seqM)(say("in_"), act), say("out_")), it("c", say("c")))])  #494 (line in Coconut source)
    assert summary(spec) == Summary(3, 0)  #496 (line in Coconut source)
    assert seen() == ["in", "a 1", "b", "out", "in_", "c", "out_"]  #497 (line in Coconut source)



def test_failing_hooks(run, log):  #500 (line in Coconut source)
    seen, say = log  #501 (line in Coconut source)
    out = run(beforeAll_(IO(lambda: error("broken")), it("a", True), it("b", True)))  #502 (line in Coconut source)
    assert out[1:4] == [  #503 (line in Coconut source)
        "a [✘]",  #504 (line in Coconut source)
        "b [‐]",  #505 (line in Coconut source)
        "  # PENDING: exception in beforeAll_-hook (see previous failure)"]  #506 (line in Coconut source)
    assert out[-1] == "2 examples, 1 failure, 1 pending", TYPE_CHECKING or _coconut_assert_msg('out[-1] == "2 examples, 1 failure, 1 pending"', 'out[-1]', out[-1])  #508 (line in Coconut source)
    after_out = run(afterAll_(IO(lambda: error("broken")), it("a", True), it("b", True)))  #509 (line in Coconut source)
    assert after_out[1:3] == ["a [✔]", "b [✘]"]  #510 (line in Coconut source)
    assert "       in afterAll-hook:" in after_out, TYPE_CHECKING or _coconut_assert_msg('"       in afterAll-hook:" in after_out', 'after_out', after_out)  #511 (line in Coconut source)
    assert (  #512 (line in Coconut source)
        summary(aroundAll(lambda act: (seqM)(act(1), IO(lambda: error("no"))), it("a", True)))  #513 (line in Coconut source)
        == Summary(1, 1))  #514 (line in Coconut source)
    # a hook still runs after an example that fails
    assert summary(after_(say("after"), it("a", lambda: error("x")))) == Summary(1, 1)  #517 (line in Coconut source)
    assert seen() == ["after",]  #518 (line in Coconut source)



def test_hooks_run_for_each_test_of_a_property(log):  #521 (line in Coconut source)
    seen, say = log  #522 (line in Coconut source)
    def _coconut_lambda_3(_: int):  #525 (line in Coconut source)
        return True  #525 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #523 (line in Coconut source)
        lambda: {"int": lambda: int})  #525 (line in Coconut source)



    spec = before_(  #523 (line in Coconut source)
        say("reset"),  #524 (line in Coconut source)
        modifyMaxSuccess(const(5), it("a", qc_property(_coconut_lambda_3))))  #525 (line in Coconut source)
    assert summary(spec) == Summary(1, 0)  #527 (line in Coconut source)
    assert seen() == ["reset",] * 5  #528 (line in Coconut source)
    failing = before_(say("reset"), it("a", qc_property(small)))  #529 (line in Coconut source)
    assert summary(failing) == Summary(1, 1)  #530 (line in Coconut source)
    assert (  #531 (line in Coconut source)
        summary(before_(IO(lambda: error("no")), it("a", qc_property(small))))  #532 (line in Coconut source)
        == Summary(1, 1))  #533 (line in Coconut source)


# Running:



def test_fail_fast(log):  #540 (line in Coconut source)
    seen, say = log  #541 (line in Coconut source)
    spec = afterAll_(  #542 (line in Coconut source)
        say("cleanup"), it("a", say("a")), it("b", False), it("c", say("c")))  #543 (line in Coconut source)
    assert summary(spec, plain._replace(configFailFast=True)) == Summary(2, 1)  #545 (line in Coconut source)
    assert seen() == ["a", "cleanup"]  #546 (line in Coconut source)



def test_parallel(run):  #549 (line in Coconut source)
    waits = [describe(str(i), it("waits", threadDelay(200000))) for i in range(8)]  #550 (line in Coconut source)
    config = plain._replace(configConcurrentJobs=Just(8), configFormatter=Just(specdoc))  #551 (line in Coconut source)
    import time  #552 (line in Coconut source)
    start = time.monotonic()  #553 (line in Coconut source)
    out = run(parallel(*waits), config)  #554 (line in Coconut source)
    assert time.monotonic() - start < 1.2  #555 (line in Coconut source)
    assert [x for x in out if x in "01234567" and x] == list("01234567")  #556 (line in Coconut source)



def test_config_options(run):  #559 (line in Coconut source)
    spec = mconcat(  #560 (line in Coconut source)
        [describe("foo", it("a", True), it("b", False)), it("", True), fit("c", pending)])  #561 (line in Coconut source)
    everything = mconcat(  #563 (line in Coconut source)
        [describe("foo", it("a", True), it("b", False)), it("c", pending)])  #564 (line in Coconut source)
    assert (  #566 (line in Coconut source)
        summary(  #567 (line in Coconut source)
            everything,  #568 (line in Coconut source)
            plain._replace(configFilterPredicate=Just(lambda path: path[1] == "a")))  #569 (line in Coconut source)
        == Summary(1, 0))  #571 (line in Coconut source)
    assert (  #573 (line in Coconut source)
        summary(  #574 (line in Coconut source)
            everything, plain._replace(configSkipPredicate=Just(lambda path: path[1] == "b")))  #575 (line in Coconut source)
        == Summary(2, 0))  #577 (line in Coconut source)
    assert summary(everything, plain._replace(configDryRun=True)) == Summary(3, 0)  #579 (line in Coconut source)
    assert summary(everything, plain._replace(configFailOnPending=True)) == Summary(3, 2)  #580 (line in Coconut source)
    assert summary(spec, plain._replace(configFailOnFocused=True)) == Summary(1, 1)  #581 (line in Coconut source)
    assert (  #582 (line in Coconut source)
        summary(it("", True), plain._replace(configFailOnEmptyDescription=True))  #583 (line in Coconut source)
        == Summary(1, 1))  #584 (line in Coconut source)
    assert run(it("", True))[1] == "(unspecified behavior) [✔]"  #586 (line in Coconut source)



def test_randomize(log):  #589 (line in Coconut source)
    seen, say = log  #590 (line in Coconut source)
    spec = mconcat([it(str(i), say(i)) for i in range(20)])  #591 (line in Coconut source)
    config = plain._replace(configRandomize=True)  #592 (line in Coconut source)
    assert [summary(spec, config), summary(spec, config)] == [Summary(20, 0),] * 2  #593 (line in Coconut source)
    assert seen()[:20] == seen()[20:] != list(range(20))  #594 (line in Coconut source)
    assert sorted(seen()[:20]) == list(range(20))  #595 (line in Coconut source)



@pytest.fixture  #598 (line in Coconut source)
def command_line(tmp_path, monkeypatch, capsys):  #599 (line in Coconut source)
    """Runs a spec as a program with some arguments, giving its result and output."""  #600 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #601 (line in Coconut source)
    monkeypatch.setenv("HOME", str(tmp_path))  #602 (line in Coconut source)

    def go(spec, *args):  #604 (line in Coconut source)
        done = []  #605 (line in Coconut source)
        exc = raised(lambda: done.append(unIO(withArgs(list(args), hspecResult(spec)))))  # NOQA (a test's own list)  #606 (line in Coconut source)
        out, err = capsys.readouterr()  #607 (line in Coconut source)
        return (done[0] if done else None, exc, normalized(out), err)  #608 (line in Coconut source)


    return go  #610 (line in Coconut source)



two = mconcat([describe("foo", it("a", True)), describe("bar", it("b", False))])  #613 (line in Coconut source)


def test_command_line(command_line, tmp_path, monkeypatch):  #616 (line in Coconut source)
    assert command_line(two)[0] == Summary(2, 1)  #617 (line in Coconut source)
    assert command_line(two, "--match", "foo")[0] == Summary(1, 0)  #618 (line in Coconut source)
    assert command_line(two, "-m", "foo", "-m", "/bar/b/")[0] == Summary(2, 1)  #619 (line in Coconut source)
    assert command_line(two, "--skip=bar", "--no-color")[0] == Summary(1, 0)  #620 (line in Coconut source)
    assert command_line(two, "--format=silent")[2] == []  #621 (line in Coconut source)
    assert command_line(two, "-f", "progress", "--no-color")[2][0] == ".F"  #622 (line in Coconut source)
    assert command_line(two, "--dry-run")[0] == Summary(2, 0)  #623 (line in Coconut source)
    assert command_line(it("x", pending), "--strict")[0] == Summary(1, 1)  #624 (line in Coconut source)
    assert (  #625 (line in Coconut source)
        command_line(  #626 (line in Coconut source)
            it("x", pending), "--fail-on=pending,empty", "--no-fail-on", "pending"  #627 (line in Coconut source)
        )[0]  #628 (line in Coconut source)
        == Summary(1, 0))  #629 (line in Coconut source)
    (tmp_path / ".hspec").write_text("--match foo  # a comment\n--format=silent\n")  #631 (line in Coconut source)
    assert command_line(two)[0] == Summary(1, 0)  #632 (line in Coconut source)
    assert command_line(two, "--ignore-dot-hspec")[0] == Summary(2, 1)  #633 (line in Coconut source)
    assert command_line(two, "--format=progress")[2] != []  #634 (line in Coconut source)
    (tmp_path / ".hspec").unlink()  #635 (line in Coconut source)
    monkeypatch.setenv("HSPEC_DRY_RUN", "yes")  #636 (line in Coconut source)
    assert command_line(two)[0] == Summary(2, 0)  #637 (line in Coconut source)
    assert command_line(two, "--no-dry-run")[0] == Summary(2, 1)  #638 (line in Coconut source)
    monkeypatch.setenv("HSPEC_DRY_RUN", "maybe")  #639 (line in Coconut source)
    assert "invalid argument `maybe' for `HSPEC_DRY_RUN'" in command_line(two)[3]  #640 (line in Coconut source)



def test_bad_command_lines(command_line):  #643 (line in Coconut source)
    def outcome(*args):  #644 (line in Coconut source)
        _, err, _, message = command_line(two, *args)  #645 (line in Coconut source)
        return (  #646 (line in Coconut source)
            type(err),  #647 (line in Coconut source)
            err.code if (isinstance)(err, SystemExit) else None,  #648 (line in Coconut source)
            message.partition(": ")[2].partition("\n")[0])  #649 (line in Coconut source)


    assert outcome("--jobs=x")[1:] == (1, "invalid argument `x' for `--jobs'")  #652 (line in Coconut source)
    assert outcome("--format=x")[1:] == (1, "invalid argument `x' for `--format'")  #653 (line in Coconut source)
    assert outcome("--nope")[1:] == (1, "unrecognized option `--nope'")  #654 (line in Coconut source)
    assert outcome("stray")[1:] == (1, "unexpected argument `stray'")  #655 (line in Coconut source)
    assert outcome("--match=nothing", "--fail-on=empty")[1] == 1  #656 (line in Coconut source)
    _, _, out, _ = command_line(two, "--help")  #657 (line in Coconut source)
    assert any(("--[no-]fail-fast" in line for line in out)) and any(  #658 (line in Coconut source)
        ("--match=PATTERN" in line for line in out))  #659 (line in Coconut source)



def test_exit_status(command_line):  #663 (line in Coconut source)
    exc = raised(lambda: unIO(withArgs(["--format=silent",], hspec(two))))  #664 (line in Coconut source)
    assert (isinstance)(exc, SystemExit) and exc.code == 1  #665 (line in Coconut source)
    assert unIO(withArgs(["--format=silent", "--match=foo"], hspec(two))) == ()  #666 (line in Coconut source)
    assert (  #667 (line in Coconut source)
        (isinstance)(  #669 (line in Coconut source)
        raised(lambda: unIO(withArgs(["--format=silent",], hspecWith(plain, two)))),  #668 (line in Coconut source)
        SystemExit))  #669 (line in Coconut source)



def test_rerun(command_line):  #673 (line in Coconut source)
    args = ("--failure-report=report", "--format=silent")  #674 (line in Coconut source)
    fixed = mconcat([describe("foo", it("a", True)), describe("bar", it("b", True))])  #675 (line in Coconut source)
    assert command_line(two, *args)[0] == Summary(2, 1)  #676 (line in Coconut source)
    assert command_line(two, *args, "--rerun")[0] == Summary(1, 1)  #677 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun")[0] == Summary(1, 0)  #678 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun")[0] == Summary(2, 0)  #679 (line in Coconut source)
    assert command_line(two, *args)[0] == Summary(2, 1)  #680 (line in Coconut source)
    assert command_line(fixed, *args, "--rerun", "--rerun-all-on-success")[0] == Summary(  #681 (line in Coconut source)
        2, 0)  #682 (line in Coconut source)


# Megaparsec:



def test_megaparsec():  #689 (line in Coconut source)
    number = L.decimal  #690 (line in Coconut source)
    parse = lambda s: M.parse(number, "", s)  #691 (line in Coconut source)
    passing = [  #692 (line in Coconut source)
        (HM.shouldParse)(parse("12"), 12),  #693 (line in Coconut source)
        (HM.parseSatisfies)(parse("12"), (_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ()))),  #694 (line in Coconut source)
        (HM.shouldFailOn)(parse, "x"),  #695 (line in Coconut source)
        (HM.shouldSucceedOn)(parse, "1"),  #696 (line in Coconut source)
        (HM.shouldFailWith)(parse("x"), HM.err(0, (_coconut_op_U3c_U3e)(HM.utok("x"), HM.elabel("integer")))),  #697 (line in Coconut source)
        (HM.succeedsLeaving)(M.runParser_(number, HM.initialState("12ab")), "ab"),  #698 (line in Coconut source)
        (HM.failsLeaving)(M.runParser_(C.string("abc"), HM.initialState("xyz")), "xyz")]  #699 (line in Coconut source)
    assert [unIO(x) for x in passing] == [(),] * len(passing)  #701 (line in Coconut source)
    assert failure((HM.shouldParse)(parse("x"), 1)).startswith(  #702 (line in Coconut source)
        "expected: 1\nbut parsing failed with error:\n  1:1:\n")  #703 (line in Coconut source)
    assert failure((HM.shouldParse)(parse("1"), 2)) == "expected: 2\n but got: 1"  #705 (line in Coconut source)
    assert (  #706 (line in Coconut source)
        failure((HM.parseSatisfies)(parse("1"), (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))))  #707 (line in Coconut source)
        == "the value did not satisfy the predicate: 1")  #708 (line in Coconut source)
    assert (  #710 (line in Coconut source)
        failure((HM.shouldFailOn)(parse, "1"))  #711 (line in Coconut source)
        == "the parser is expected to fail, but it parsed: 1")  #712 (line in Coconut source)
    assert failure((HM.shouldSucceedOn)(parse, "x")).startswith(  #714 (line in Coconut source)
        "the parser is expected to succeed, but it failed with:\n")  #715 (line in Coconut source)
    assert "but it failed with:\n" in failure(  #717 (line in Coconut source)
        (HM.shouldFailWith)(parse("x"), HM.err(0, HM.utok("y"))))  #718 (line in Coconut source)
    assert failure((HM.succeedsLeaving)(M.runParser_(number, HM.initialState("12ab")), "b")) == (  #720 (line in Coconut source)
        'the parser is expected to leave unconsumed input: "b"\nbut it left this: "ab"')  #721 (line in Coconut source)
