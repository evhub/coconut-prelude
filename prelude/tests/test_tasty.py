#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a4ff4c3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_tasty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Tasty, and its HUnit and QuickCheck providers."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
import threading  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Unit  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #11 (line in Coconut source)
from prelude.Data.IORef import IORef  #12 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #12 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.System.Environment import withArgs  #13 (line in Coconut source)
import prelude.Test.Tasty as Tasty  # (qualified, since pytest would take testCase for a test)  #14 (line in Coconut source)
import prelude.Test.Tasty.HUnit as HU  #15 (line in Coconut source)
import prelude.Test.Tasty.QuickCheck as QC  #16 (line in Coconut source)
from prelude.Test.Tasty.HUnit import _coconut_op_U40_U3f_U3d  #17 (line in Coconut source)
import prelude.Test.Tasty.Ingredients as I  #18 (line in Coconut source)
import prelude.Test.Tasty.Ingredients.Basic as Basic  #19 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import singleOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #28 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #28 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #28 (line in Coconut source)
import prelude.Test.Tasty.Patterns as Patterns  #29 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Parser import parseAwkExpr  #30 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #31 (line in Coconut source)
import prelude.Test.Tasty.Providers as P  #32 (line in Coconut source)
from prelude.Test.Tasty.QuickCheck import QuickCheckTests  #33 (line in Coconut source)
from prelude.Test.Tasty.Run import DependencyLoop  #34 (line in Coconut source)
from prelude.Test.Tasty.Run import launchTestTree  #34 (line in Coconut source)
from prelude.tests.helpers import raised  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def outcomes(tree: Tasty.TestTree, *options: IsOption) -> T.List[str]:  #38 (line in Coconut source)
    """The short descriptions of a tree's results, in order."""  #39 (line in Coconut source)
    from prelude.Test.Tasty.Ingredients.ConsoleReporter import _until_done  #40 (line in Coconut source)
    from prelude.Control.Monad import mapM  #41 (line in Coconut source)

    @do  #43 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #44 (line in Coconut source)
    async def watch(statuses) -> IO[T.Any]:  #44 (line in Coconut source)
        results = await mapM(  #45 (line in Coconut source)
            lambda status: _until_done(status, lambda _: pure(())), statuses.values())  #46 (line in Coconut source)
        return pure(lambda _: IO.__pure__([r.resultShortDescription for r in results]))  #48 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(launchTestTree(OptionSet({type(x): x for x in options}), tree, watch))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcomes)  #38 (line in Coconut source)


def run_main(capsys: T.Any, tree: Tasty.TestTree, *args: str) -> (_coconut.typing.Tuple[int, str]):  #53 (line in Coconut source)
    """The exit code and output of a test suite."""  #54 (line in Coconut source)
    exited = raised(lambda: unIO(withArgs(list(args), Tasty.defaultMain(tree))))  #55 (line in Coconut source)
    code = T.cast(T.Any, exited).code  #56 (line in Coconut source)
    return (code or 0, re.sub(r" \(\d+\.\d\ds\)", "", capsys.readouterr().out))  # (without the times)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_main)  #53 (line in Coconut source)


def reversing(xs: T.List[int]) -> bool:  #60 (line in Coconut source)
    return xs[::-1][::-1] == xs  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversing)  #60 (line in Coconut source)


def is_short(xs: T.List[int]) -> bool:  #63 (line in Coconut source)
    return len(xs) < 3  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_short)  #63 (line in Coconut source)


def test_output(capsys: T.Any) -> None:  #66 (line in Coconut source)
    tree = Tasty.testGroup("All", [  #67 (line in Coconut source)
        HU.testCase("adds", (_coconut_op_U40_U3f_U3d)(2 + 2, 4)),  #68 (line in Coconut source)
        Tasty.testGroup("Inside", [  #69 (line in Coconut source)
            HU.testCaseInfo("info", pure("more")),  #70 (line in Coconut source)
            HU.testCase("raises", IO(lambda: int("x"))),  #71 (line in Coconut source)
            HU.testCase("a message", HU.assertBool("no", False))]),  #72 (line in Coconut source)
        QC.testProperty("reversing", reversing)])  #74 (line in Coconut source)
    code, out = run_main(capsys, tree)  #76 (line in Coconut source)
    assert code == 1, TYPE_CHECKING or _coconut_assert_msg('code == 1', 'code', code)  #77 (line in Coconut source)
    assert re.sub(r"\S*test_tasty\.\w+:\d+", "HERE", out) == """All
  adds:        OK
  Inside
    info:      OK
      more
    raises:    FAIL
      Exception: ValueError: invalid literal for int() with base 10: 'x'
      Use -p '/raises/' to rerun this test only.
    a message: FAIL
      HERE:
      no
      Use -p '/a message/' to rerun this test only.
  reversing:   OK
    +++ OK, passed 100 tests.

2 out of 5 tests failed
"""  #94 (line in Coconut source)
    assert run_main(capsys, tree, "-p", "reversing", "--quickcheck-tests=3") == (  #95 (line in Coconut source)
        0, "All\n  reversing: OK\n    +++ OK, passed 3 tests.\n\nAll 1 tests passed\n")  #96 (line in Coconut source)
    assert run_main(capsys, tree, "-l") == (0, "".join([name + "\n" for name in [  #98 (line in Coconut source)
        "All.adds",  #99 (line in Coconut source)
        "All.Inside.info",  #100 (line in Coconut source)
        "All.Inside.raises",  #101 (line in Coconut source)
        "All.Inside.a message",  #102 (line in Coconut source)
        "All.reversing"]]))  #103 (line in Coconut source)
    assert run_main(capsys, tree, "--quiet") == (1, "")  #105 (line in Coconut source)
    status, failures = run_main(  #106 (line in Coconut source)
        capsys, tree, "--hide-successes", "-p", "/raises/ || /reversing/")  #107 (line in Coconut source)
    assert (status, failures.splitlines()[:3]) == (  #109 (line in Coconut source)
        1, ["All", "  Inside", "    raises:  FAIL"])  #110 (line in Coconut source)
    assert "reversing:" not in failures, TYPE_CHECKING or _coconut_assert_msg('"reversing:" not in failures', 'failures', failures)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output)  #66 (line in Coconut source)


def test_failed_properties_can_be_replayed(capsys: T.Any) -> None:  #115 (line in Coconut source)
    tree = QC.testProperty("short", is_short)  #116 (line in Coconut source)
    _, out = run_main(capsys, tree)  #117 (line in Coconut source)
    found = T.cast(T.Any, re.search(r'--quickcheck-replay="(\(\d+,\d+\))"', out))  #118 (line in Coconut source)
    assert "[0,0,0]" in out, TYPE_CHECKING or _coconut_assert_msg('"[0,0,0]" in out', 'out', out)  #119 (line in Coconut source)
    _, again = run_main(capsys, tree, "--quickcheck-replay=" + found[1])  #120 (line in Coconut source)
    assert "(after 1 test" in again, TYPE_CHECKING or _coconut_assert_msg('"(after 1 test" in again', 'again', again)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failed_properties_can_be_replayed)  #115 (line in Coconut source)


def test_steps(capsys: T.Any) -> None:  #124 (line in Coconut source)
    @do  #125 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #126 (line in Coconut source)
    async def steps(step) -> IO[Unit]:  #126 (line in Coconut source)
        await step("one")  #127 (line in Coconut source)
        await step("two")  #128 (line in Coconut source)
        await HU.assertFailure("oh no")  #129 (line in Coconut source)
        return step("three")  #130 (line in Coconut source)


    _, out = run_main(capsys, HU.testCaseSteps("steps", steps))  #132 (line in Coconut source)
    lines = [line.strip() for line in out.splitlines()]  #133 (line in Coconut source)
    assert lines[:3] + lines[4:5] == ["steps: FAIL", "one", "two", "oh no"]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_steps)  #124 (line in Coconut source)


def test_patterns() -> None:  #137 (line in Coconut source)
    path = ["Lists", "sort by", "x1"]  #138 (line in Coconut source)
    cases = [  #139 (line in Coconut source)
        ("sort", True), ("Lists.sort by", True), ("rot", False), ("", True),  #140 (line in Coconut source)
        ("/sort/", True),  #141 (line in Coconut source)
        ("!/sort/", False),  #142 (line in Coconut source)
        ("/sort/ && /x2/", False),  #143 (line in Coconut source)
        ("/sort/ || /x2/", True),  #144 (line in Coconut source)
        ("$1 == \"Lists\"", True),  #145 (line in Coconut source)
        ("$2 == \"Lists\"", False),  #146 (line in Coconut source)
        ("NF == 3", True),  #147 (line in Coconut source)
        ("$NF == \"x1\"", True),  #148 (line in Coconut source)
        ("$9 == \"\"", True),  #149 (line in Coconut source)
        ("$1 ~ /ist/", True),  #150 (line in Coconut source)
        ("$1 !~ /ist/", False),  #151 (line in Coconut source)
        ("length($1) == 5", True),  #152 (line in Coconut source)
        ("toupper($1) == \"LISTS\"", True),  #153 (line in Coconut source)
        ("tolower($1) == \"lists\"", True),  #154 (line in Coconut source)
        ("match($1, /st/) == 3", True),  #155 (line in Coconut source)
        ("substr($1, 2) == \"ists\"", True),  #156 (line in Coconut source)
        ("substr($1, 2, 2) == \"is\"", True),  #157 (line in Coconut source)
        ("1 + 2 - 4 == -1", True),  #158 (line in Coconut source)
        ("$1 $3 == \"Listsx1\"", True),  #159 (line in Coconut source)
        ("NF > 3 ? /sort/ : /x1/", True),  #160 (line in Coconut source)
        ("(1 < 2) + 1 == 2", True),  #161 (line in Coconut source)
        ("$(1 + 1) == \"sort by\"", True),  #162 (line in Coconut source)
        ("substr($3, 2) < 10", True),  #163 (line in Coconut source)
        ("length() == 16", True)]  #164 (line in Coconut source)
    parsed = [Patterns.parseExpr(text) for text, _ in cases]  #166 (line in Coconut source)
    assert [Patterns.exprMatches(e, path) for found in parsed for e in found] == [  #167 (line in Coconut source)
        expected for _, expected in cases]  #168 (line in Coconut source)
    # what's printed reads back as the same thing
    awk = [e for found in parsed[4:] for e in found]  #171 (line in Coconut source)
    assert [parseAwkExpr(printAwkExpr(e)) for e in awk] == [Just(e) for e in awk]  #172 (line in Coconut source)
    assert (  #173 (line in Coconut source)
        [Patterns.parseExpr(text) for text in ["$", "/a", "1 +", "foo(1)"]]  #174 (line in Coconut source)
        == [nothing,] * 4)  #175 (line in Coconut source)
    assert Patterns.parseTestPattern("") == Just(Patterns.TestPattern(nothing))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_patterns)  #137 (line in Coconut source)


def test_durations_and_options() -> None:  #180 (line in Coconut source)
    assert [parseDuration(text) for text in ["1", "1.5s", "20ms", "2m", "1h", "x", "1 day"]] == [  #181 (line in Coconut source)
        Just(10**6),  #182 (line in Coconut source)
        Just(1500000),  #183 (line in Coconut source)
        Just(20000),  #184 (line in Coconut source)
        Just(120 * 10**6),  #185 (line in Coconut source)
        Just(3600 * 10**6),  #186 (line in Coconut source)
        nothing,  #187 (line in Coconut source)
        nothing]  #188 (line in Coconut source)
    assert Tasty.mkTimeout(1500000) == TimeoutAfter(1500000, "1.5s")  #190 (line in Coconut source)
    assert lookupOption(QuickCheckTests, OptionSet()) == QuickCheckTests(100)  #191 (line in Coconut source)
    assert (  #192 (line in Coconut source)
        lookupOption(QuickCheckTests, singleOption(QuickCheckTests(3)))  #193 (line in Coconut source)
        == QuickCheckTests(3))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_durations_and_options)  #180 (line in Coconut source)


class Retries(_coconut.NamedTuple("Retries", [("count", 'int')]), IsOption):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('count',)  #198 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        count: int  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #198 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #198 (line in Coconut source)
        __iter_getitem__ = None  #198 (line in Coconut source)
    __optionName__ = "retries"  #199 (line in Coconut source)
    __optionHelp__ = "How many retries"  #200 (line in Coconut source)

    @staticmethod  #202 (line in Coconut source)
    def __defaultValue__():  #203 (line in Coconut source)
        return Retries(1)  #203 (line in Coconut source)


    @staticmethod  #205 (line in Coconut source)
    def __parseValue__(text):  #206 (line in Coconut source)
        return (fmap)(Retries, safeRead(int, text))  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #206 (line in Coconut source)

class NeedsRetries(_coconut.NamedTuple("NeedsRetries", [("count", 'int')]), P.IsTest):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('count',)  #209 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        count: int  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #209 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #209 (line in Coconut source)
        __iter_getitem__ = None  #209 (line in Coconut source)
    __testOptions__ = [Option(Retries),]  #210 (line in Coconut source)

    @_coconut_tco  #212 (line in Coconut source)
    def __run__(self, options, report):  #212 (line in Coconut source)
        retries = lookupOption(Retries, options).count  #213 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(  #214 (line in Coconut source)
            P.testPassed("")  #215 (line in Coconut source)
            if retries >= self.count  #216 (line in Coconut source)
            else P.testFailed(f"only {retries}"))  #217 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #214 (line in Coconut source)

def test_new_kinds_of_tests_and_options(capsys: T.Any, monkeypatch: T.Any) -> None:  #221 (line in Coconut source)
    tree = Tasty.testGroup("all", [  #222 (line in Coconut source)
        P.singleTest("a", NeedsRetries(2)),  #223 (line in Coconut source)
        Tasty.localOption(Retries(2), P.singleTest("b", NeedsRetries(2))),  #224 (line in Coconut source)
        Tasty.adjustOption(  #225 (line in Coconut source)
            Retries, lambda old: Retries(old.count + 4), P.singleTest("c", NeedsRetries(5))),  #226 (line in Coconut source)
        Tasty.askOption(Retries, lambda r: HU.testCase(f"with {r.count}", pure(())))])  #228 (line in Coconut source)
    assert outcomes(tree) == ["FAIL", "OK", "OK", "OK"]  #230 (line in Coconut source)
    assert Basic.testsNames(OptionSet(), tree) == [  #231 (line in Coconut source)
        "all.a", "all.b", "all.c", "all.with 1"]  #232 (line in Coconut source)
    code, out = run_main(capsys, tree, "--retries", "3")  #234 (line in Coconut source)
    assert code == 0 and "with 3: OK" in out  #235 (line in Coconut source)
    monkeypatch.setenv("TASTY_RETRIES", "4")  #236 (line in Coconut source)
    assert "with 4: OK" in run_main(capsys, tree)[1]  #237 (line in Coconut source)
    assert "with 5: OK" in run_main(capsys, tree, "--retries=5")[1]  #238 (line in Coconut source)
    monkeypatch.setenv("TASTY_RETRIES", "many")  #239 (line in Coconut source)
    assert "TASTY_RETRIES='many'" in str(  #240 (line in Coconut source)
        raised(lambda: unIO(withArgs([], Tasty.defaultMain(tree)))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_kinds_of_tests_and_options)  #221 (line in Coconut source)


def test_dependencies() -> None:  #245 (line in Coconut source)
    ok = lambda name: HU.testCase(name, pure(()))  #246 (line in Coconut source)
    bad = lambda name: HU.testCase(name, HU.assertFailure("bad"))  #247 (line in Coconut source)
    trees = [ok("a"), bad("b"), ok("c"), ok("d")]  #248 (line in Coconut source)
    assert outcomes(Tasty.dependentTestGroup("g", Tasty.AllSucceed(), trees)) == [  #249 (line in Coconut source)
        "OK", "FAIL", "SKIP", "SKIP"]  #250 (line in Coconut source)
    assert outcomes(Tasty.dependentTestGroup("g", Tasty.AllFinish(), trees)) == [  #252 (line in Coconut source)
        "OK", "FAIL", "OK", "OK"]  #253 (line in Coconut source)
    assert outcomes(Tasty.inOrderTestGroup("g", trees), NumThreads(4)) == [  #255 (line in Coconut source)
        "OK", "FAIL", "OK", "OK"]  #256 (line in Coconut source)
    assert outcomes(Tasty.testGroup("g", [Tasty.after(Tasty.AllSucceed(), "b", ok("x")), Tasty.after(Tasty.AllFinish(), "b", ok("y")), bad("b")])) == [  #258 (line in Coconut source)
        "SKIP", "OK", "FAIL"]  #259 (line in Coconut source)
    # selecting a test selects those it depends on, if that's how its group works
    only_c = OptionSet(  #262 (line in Coconut source)
        {Patterns.TestPattern: T.cast(T.Any, Patterns.parseTestPattern("/c/")).x})  #263 (line in Coconut source)
    assert (  #265 (line in Coconut source)
        Basic.testsNames(  #266 (line in Coconut source)
            only_c, Tasty.dependentTestGroup("g", Tasty.AllSucceed(), trees))  #267 (line in Coconut source)
        == ["g.a", "g.b", "g.c"])  #269 (line in Coconut source)
    assert Basic.testsNames(only_c, Tasty.inOrderTestGroup("g", trees)) == ["g.c",]  #271 (line in Coconut source)
    loop = Tasty.testGroup(  #272 (line in Coconut source)
        "g", [  #273 (line in Coconut source)
            Tasty.after(Tasty.AllFinish(), "bb", ok("aa")),  #275 (line in Coconut source)
            Tasty.after(Tasty.AllFinish(), "aa", ok("bb"))])  #276 (line in Coconut source)
    with pytest.raises(DependencyLoop, match="cycles"):  #279 (line in Coconut source)
        outcomes(loop)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dependencies)  #245 (line in Coconut source)


def test_order(capsys: T.Any) -> None:  #283 (line in Coconut source)
    @do  #284 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #285 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #285 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #286 (line in Coconut source)
        say = lambda text: atomicModifyIORef_(log, lambda old: ([*old, text], ()))  #287 (line in Coconut source)
        slow_first = Tasty.inOrderTestGroup("g", [  #288 (line in Coconut source)
            HU.testCase("a", (seqM)(threadDelay(30000), say("a"))),  #289 (line in Coconut source)
            HU.testCase("b", say("b")),  #290 (line in Coconut source)
            HU.testCase("c", say("c"))])  #291 (line in Coconut source)
        await IO(lambda: outcomes(slow_first, NumThreads(3)))  #293 (line in Coconut source)
        return readIORef(log)  #294 (line in Coconut source)


    assert unIO(go()) == ["a", "b", "c"]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #283 (line in Coconut source)


def test_tests_run_at_once() -> None:  #299 (line in Coconut source)
    # (each waits for all of the others)
    everyone = threading.Barrier(8)  #301 (line in Coconut source)
    meet = (seqM)(IO(lambda: everyone.wait(30)), pure(()))  #302 (line in Coconut source)
    assert outcomes(  #303 (line in Coconut source)
        Tasty.testGroup("g", [HU.testCase(str(i), meet) for i in range(8)]),  #304 (line in Coconut source)
        NumThreads(8)  #305 (line in Coconut source)
        ) == ["OK",] * 8  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tests_run_at_once)  #299 (line in Coconut source)


def test_resources() -> None:  #309 (line in Coconut source)
    @do  #310 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #311 (line in Coconut source)
    async def go(pattern: str, threads: int) -> IO[T.List[str]]:  #311 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #312 (line in Coconut source)
        say = lambda text: atomicModifyIORef_(log, lambda old: ([*old, text], ()))  #313 (line in Coconut source)
        tree = Tasty.testGroup("g", [  #314 (line in Coconut source)
            HU.testCase("before", say("before")),  #315 (line in Coconut source)
            Tasty.withResource((seqM)(say("acquire"), pure(5)), lambda n: say(f"release {n}"), lambda get: Tasty.testGroup("in", [  #316 (line in Coconut source)
                HU.testCase(name, (bind)(get, (lambda n: say(f"use {n}")))) for name in "ab"])),  #317 (line in Coconut source)
            HU.testCase("after", say("after"))])  #319 (line in Coconut source)
        found = T.cast(T.Any, Patterns.parseTestPattern(pattern)).x  #321 (line in Coconut source)
        results = await IO(lambda: outcomes(tree, found, NumThreads(threads)))  #322 (line in Coconut source)
        assert results == ["OK",] * len(results)  #323 (line in Coconut source)
        return readIORef(log)  #324 (line in Coconut source)


    assert unIO(go("", 1)) == [  #326 (line in Coconut source)
        "before", "acquire", "use 5", "use 5", "release 5", "after"]  #327 (line in Coconut source)
    assert unIO(go("/in/", 4)) == ["acquire", "use 5", "use 5", "release 5"]  #329 (line in Coconut source)
    # a resource that no test uses is never acquired
    assert unIO(go("before", 1)) == ["before",]  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources)  #309 (line in Coconut source)


def test_resources_that_fail() -> None:  #334 (line in Coconut source)
    fail = IO(lambda: 1 // 0)  #335 (line in Coconut source)
    use = lambda get: Tasty.testGroup(  #336 (line in Coconut source)
        "g", [  #337 (line in Coconut source)
            HU.testCase("a", (bind)(get, (lambda n: (_coconut_op_U40_U3f_U3d)(n, 5)))),  #339 (line in Coconut source)
            HU.testCase("b", (bind)(get, (lambda n: (_coconut_op_U40_U3f_U3d)(n, 5))))])  #340 (line in Coconut source)
    assert outcomes(Tasty.withResource(fail, lambda _: pure(()), use)) == ["FAIL", "FAIL"]  #343 (line in Coconut source)
    # (the last test to use it is the one that releases it)
    assert outcomes(Tasty.withResource(IO.__pure__(5), lambda _: fail, use)) == ["OK", "FAIL"]  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources_that_fail)  #334 (line in Coconut source)


def test_timeouts_and_deadlocks() -> None:  #348 (line in Coconut source)
    forever_blocked = (bind)(newEmptyMVar, takeMVar)  #349 (line in Coconut source)
    assert outcomes(Tasty.testGroup("g", [  #350 (line in Coconut source)
        Tasty.localOption(  #351 (line in Coconut source)
            Tasty.mkTimeout(50000), HU.testCase("slow", threadDelay(10**7))),  #352 (line in Coconut source)
        HU.testCase("fine", pure(())),  #354 (line in Coconut source)
        HU.testCase("exits", IO(lambda: exit(3)))  #355 (line in Coconut source)
        ])) == ["TIMEOUT", "OK", "FAIL"]  #356 (line in Coconut source)
    assert outcomes(HU.testCase("blocked", forever_blocked)) == ["FAIL",]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts_and_deadlocks)  #348 (line in Coconut source)


def test_ingredients() -> None:  #360 (line in Coconut source)
    counting = I.TestReporter([],  #361 (line in Coconut source)
        lambda _options, _tree: Just(  #363 (line in Coconut source)
            lambda statuses: IO.__pure__(lambda _time: IO.__pure__(len(statuses) == 1))))  #364 (line in Coconut source)
    never = I.TestReporter([], lambda _options, _tree: nothing)  #367 (line in Coconut source)
    tree = HU.testCase("a", pure(()))  #368 (line in Coconut source)
    assert I.tryIngredients([never,], OptionSet(), tree) == nothing  #369 (line in Coconut source)
    assert ([  #370 (line in Coconut source)
            unIO(run)  #372 (line in Coconut source)
            for run in I.tryIngredients(  #373 (line in Coconut source)
                [never, I.composeReporters(counting, counting)], OptionSet(), tree)]  #374 (line in Coconut source)
        == [True,])  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ingredients)  #360 (line in Coconut source)
