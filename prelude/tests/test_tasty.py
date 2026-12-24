#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe590d2b2

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_tasty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Tasty, and its HUnit and QuickCheck providers."""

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



import re  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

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
from prelude.Test import Tasty  # (qualified, since pytest would take testCase for a test)  #14 (line in Coconut source)
import prelude.Test.Tasty.HUnit as HU  #15 (line in Coconut source)
import prelude.Test.Tasty.QuickCheck as QC  #16 (line in Coconut source)
from prelude.Test.Tasty.HUnit import _coconut_op_U40_U3f_U3d  #17 (line in Coconut source)
import prelude.Test.Tasty.Ingredients as I  #18 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Basic  #19 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import singleOption  #20 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #21 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #21 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #21 (line in Coconut source)
from prelude.Test.Tasty import Patterns  #22 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Parser import parseAwkExpr  #23 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #24 (line in Coconut source)
import prelude.Test.Tasty.Providers as P  #25 (line in Coconut source)
from prelude.Test.Tasty.QuickCheck import QuickCheckTests  #26 (line in Coconut source)
from prelude.Test.Tasty.Run import DependencyLoop  #27 (line in Coconut source)
from prelude.Test.Tasty.Run import launchTestTree  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def outcomes(tree: Tasty.TestTree, *options: IsOption) -> T.List[str]:  #31 (line in Coconut source)
    """The short descriptions of a tree's results, in order."""  #32 (line in Coconut source)
    from prelude.Test.Tasty.Ingredients.ConsoleReporter import _until_done  #33 (line in Coconut source)
    from prelude.Control.Monad import mapM  #34 (line in Coconut source)

    @do  #36 (line in Coconut source)
    async def watch(statuses) -> IO[T.Any]:  #37 (line in Coconut source)
        results = await mapM(lambda status: _until_done(status, lambda _: pure(())), statuses.values())  #38 (line in Coconut source)
        return pure(lambda _: IO.__pure__([r.resultShortDescription for r in results]))  #39 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(watch, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #36 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(launchTestTree(OptionSet({type(x): x for x in options}), tree, watch))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcomes)  #31 (line in Coconut source)


def run_main(capsys: T.Any, tree: Tasty.TestTree, *args: str) -> (_coconut.typing.Tuple[int, str]):  #44 (line in Coconut source)
    """The exit code and output of a test suite."""  #45 (line in Coconut source)
    exited = raised(lambda: unIO(withArgs(list(args), Tasty.defaultMain(tree))))  #46 (line in Coconut source)
    code = T.cast(T.Any, exited).code  #47 (line in Coconut source)
    return (code or 0, re.sub(r" \(\d+\.\d\ds\)", "", capsys.readouterr().out))  # (without the times)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_main)  #44 (line in Coconut source)


def reversing(xs: T.List[int]) -> bool:  #51 (line in Coconut source)
    return xs[::-1][::-1] == xs  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversing)  #51 (line in Coconut source)


def is_short(xs: T.List[int]) -> bool:  #54 (line in Coconut source)
    return len(xs) < 3  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_short)  #54 (line in Coconut source)


def test_output(capsys: T.Any) -> None:  #57 (line in Coconut source)
    tree = Tasty.testGroup("All", [  #58 (line in Coconut source)
        HU.testCase("adds", (_coconut_op_U40_U3f_U3d)(2 + 2, 4)),  #59 (line in Coconut source)
        Tasty.testGroup("Inside", [  #60 (line in Coconut source)
            HU.testCaseInfo("info", pure("more")),  #61 (line in Coconut source)
            HU.testCase("raises", IO(lambda: int("x"))),  #62 (line in Coconut source)
            HU.testCase("a message", HU.assertBool("no", False))]),  #63 (line in Coconut source)
        QC.testProperty("reversing", reversing)])  #65 (line in Coconut source)
    code, out = run_main(capsys, tree)  #67 (line in Coconut source)
    assert code == 1, _coconut_assert_msg('code == 1', 'code', code)  #68 (line in Coconut source)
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
"""  #85 (line in Coconut source)
    assert run_main(capsys, tree, "-p", "reversing", "--quickcheck-tests=3") == (  #86 (line in Coconut source)
        0, "All\n  reversing: OK\n    +++ OK, passed 3 tests.\n\nAll 1 tests passed\n")  #87 (line in Coconut source)
    assert run_main(capsys, tree, "-l") == (0, "".join((name + "\n" for name in [  #89 (line in Coconut source)
        "All.adds", "All.Inside.info", "All.Inside.raises", "All.Inside.a message", "All.reversing"])))  #90 (line in Coconut source)
    assert run_main(capsys, tree, "--quiet") == (1, "")  #92 (line in Coconut source)
    status, failures = run_main(capsys, tree, "--hide-successes", "-p", "/raises/ || /reversing/")  #93 (line in Coconut source)
    assert (status, failures.splitlines()[:3]) == (1, ["All", "  Inside", "    raises:  FAIL"])  #94 (line in Coconut source)
    assert "reversing:" not in failures, _coconut_assert_msg('"reversing:" not in failures', 'failures', failures)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output)  #57 (line in Coconut source)


def test_failed_properties_can_be_replayed(capsys: T.Any) -> None:  #98 (line in Coconut source)
    tree = QC.testProperty("short", is_short)  #99 (line in Coconut source)
    _, out = run_main(capsys, tree)  #100 (line in Coconut source)
    found = T.cast(T.Any, re.search(r'--quickcheck-replay="(\(\d+,\d+\))"', out))  #101 (line in Coconut source)
    assert "[0,0,0]" in out, _coconut_assert_msg('"[0,0,0]" in out', 'out', out)  #102 (line in Coconut source)
    _, again = run_main(capsys, tree, "--quickcheck-replay=" + found[1])  #103 (line in Coconut source)
    assert "(after 1 test" in again, _coconut_assert_msg('"(after 1 test" in again', 'again', again)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failed_properties_can_be_replayed)  #98 (line in Coconut source)


def test_steps(capsys: T.Any) -> None:  #107 (line in Coconut source)
    @do  #108 (line in Coconut source)
    async def steps(step) -> IO[Unit]:  #109 (line in Coconut source)
        await step("one")  #110 (line in Coconut source)
        await step("two")  #111 (line in Coconut source)
        await HU.assertFailure("oh no")  #112 (line in Coconut source)
        return step("three")  #113 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(steps, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #108 (line in Coconut source)


    _, out = run_main(capsys, HU.testCaseSteps("steps", steps))  #115 (line in Coconut source)
    lines = [line.strip() for line in out.splitlines()]  #116 (line in Coconut source)
    assert lines[:3] + lines[4:5] == ["steps: FAIL", "one", "two", "oh no"]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_steps)  #107 (line in Coconut source)


def test_patterns() -> None:  #120 (line in Coconut source)
    path = ["Lists", "sort by", "x1"]  #121 (line in Coconut source)
    cases = [  #122 (line in Coconut source)
        ("sort", True), ("Lists.sort by", True), ("rot", False), ("", True),  #123 (line in Coconut source)
        ("/sort/", True), ("!/sort/", False), ("/sort/ && /x2/", False), ("/sort/ || /x2/", True),  #124 (line in Coconut source)
        ("$1 == \"Lists\"", True), ("$2 == \"Lists\"", False), ("NF == 3", True), ("$NF == \"x1\"", True),  #125 (line in Coconut source)
        ("$9 == \"\"", True), ("$1 ~ /ist/", True), ("$1 !~ /ist/", False), ("length($1) == 5", True),  #126 (line in Coconut source)
        ("toupper($1) == \"LISTS\"", True), ("tolower($1) == \"lists\"", True), ("match($1, /st/) == 3", True),  #127 (line in Coconut source)
        ("substr($1, 2) == \"ists\"", True), ("substr($1, 2, 2) == \"is\"", True), ("1 + 2 - 4 == -1", True),  #128 (line in Coconut source)
        ("$1 $3 == \"Listsx1\"", True), ("NF > 3 ? /sort/ : /x1/", True), ("(1 < 2) + 1 == 2", True),  #129 (line in Coconut source)
        ("$(1 + 1) == \"sort by\"", True), ("substr($3, 2) < 10", True), ("length() == 16", True)]  #130 (line in Coconut source)
    parsed = [Patterns.parseExpr(text) for text, _ in cases]  #132 (line in Coconut source)
    assert [Patterns.exprMatches(e, path) for found in parsed for e in found] == [expected for _, expected in cases]  #133 (line in Coconut source)
# what's printed reads back as the same thing
    awk = [e for found in parsed[4:] for e in found]  #135 (line in Coconut source)
    assert [parseAwkExpr(printAwkExpr(e)) for e in awk] == [Just(e) for e in awk]  #136 (line in Coconut source)
    assert [Patterns.parseExpr(text) for text in ["$", "/a", "1 +", "foo(1)"]] == [nothing,] * 4  #137 (line in Coconut source)
    assert Patterns.parseTestPattern("") == Just(Patterns.TestPattern(nothing))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_patterns)  #120 (line in Coconut source)


def test_durations_and_options() -> None:  #141 (line in Coconut source)
    assert [parseDuration(text) for text in ["1", "1.5s", "20ms", "2m", "1h", "x", "1 day"]] == [  #142 (line in Coconut source)
        Just(10**6), Just(1500000), Just(20000), Just(120 * 10**6), Just(3600 * 10**6), nothing, nothing]  #143 (line in Coconut source)
    assert Tasty.mkTimeout(1500000) == TimeoutAfter(1500000, "1.5s")  #145 (line in Coconut source)
    assert lookupOption(QuickCheckTests, OptionSet()) == QuickCheckTests(100)  #146 (line in Coconut source)
    assert lookupOption(QuickCheckTests, singleOption(QuickCheckTests(3))) == QuickCheckTests(3)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_durations_and_options)  #141 (line in Coconut source)


class Retries(_coconut.typing.NamedTuple("Retries", [("count", 'int')]), IsOption):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('count',)  #150 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        count: int  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    __optionName__ = "retries"  #151 (line in Coconut source)
    __optionHelp__ = "How many retries"  #152 (line in Coconut source)

    @staticmethod  #154 (line in Coconut source)
    def __defaultValue__():  #155 (line in Coconut source)
        return Retries(1)  #155 (line in Coconut source)


    @staticmethod  #157 (line in Coconut source)
    def __parseValue__(text):  #158 (line in Coconut source)
        return (fmap)(Retries, safeRead(int, text))  #158 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #158 (line in Coconut source)

class NeedsRetries(_coconut.typing.NamedTuple("NeedsRetries", [("count", 'int')]), P.IsTest):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('count',)  #161 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        count: int  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    __testOptions__ = [Option(Retries),]  #162 (line in Coconut source)

    @_coconut_tco  #164 (line in Coconut source)
    def __run__(self, options, report):  #164 (line in Coconut source)
        retries = lookupOption(Retries, options).count  #165 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(P.testPassed("") if retries >= self.count else P.testFailed(f"only {retries}"))  #166 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #166 (line in Coconut source)

def test_new_kinds_of_tests_and_options(capsys: T.Any, monkeypatch: T.Any) -> None:  #169 (line in Coconut source)
    tree = Tasty.testGroup("all", [  #170 (line in Coconut source)
        P.singleTest("a", NeedsRetries(2)),  #171 (line in Coconut source)
        Tasty.localOption(Retries(2), P.singleTest("b", NeedsRetries(2))),  #172 (line in Coconut source)
        Tasty.adjustOption(Retries, lambda old: Retries(old.count + 4), P.singleTest("c", NeedsRetries(5))),  #173 (line in Coconut source)
        Tasty.askOption(Retries, lambda r: HU.testCase(f"with {r.count}", pure(())))])  #174 (line in Coconut source)
    assert outcomes(tree) == ["FAIL", "OK", "OK", "OK"]  #176 (line in Coconut source)
    assert Basic.testsNames(OptionSet(), tree) == ["all.a", "all.b", "all.c", "all.with 1"]  #177 (line in Coconut source)
    code, out = run_main(capsys, tree, "--retries", "3")  #178 (line in Coconut source)
    assert code == 0 and "with 3: OK" in out  #179 (line in Coconut source)
    monkeypatch.setenv("TASTY_RETRIES", "4")  #180 (line in Coconut source)
    assert "with 4: OK" in run_main(capsys, tree)[1]  #181 (line in Coconut source)
    assert "with 5: OK" in run_main(capsys, tree, "--retries=5")[1]  #182 (line in Coconut source)
    monkeypatch.setenv("TASTY_RETRIES", "many")  #183 (line in Coconut source)
    assert "TASTY_RETRIES='many'" in str(raised(lambda: unIO(withArgs([], Tasty.defaultMain(tree)))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_kinds_of_tests_and_options)  #169 (line in Coconut source)


def test_dependencies() -> None:  #187 (line in Coconut source)
    ok = lambda name: HU.testCase(name, pure(()))  #188 (line in Coconut source)
    bad = lambda name: HU.testCase(name, HU.assertFailure("bad"))  #189 (line in Coconut source)
    trees = [ok("a"), bad("b"), ok("c"), ok("d")]  #190 (line in Coconut source)
    assert outcomes(Tasty.dependentTestGroup("g", Tasty.AllSucceed(), trees)) == ["OK", "FAIL", "SKIP", "SKIP"]  #191 (line in Coconut source)
    assert outcomes(Tasty.dependentTestGroup("g", Tasty.AllFinish(), trees)) == ["OK", "FAIL", "OK", "OK"]  #192 (line in Coconut source)
    assert outcomes(Tasty.inOrderTestGroup("g", trees), NumThreads(4)) == ["OK", "FAIL", "OK", "OK"]  #193 (line in Coconut source)
    assert outcomes(Tasty.testGroup("g", [Tasty.after(Tasty.AllSucceed(), "b", ok("x")), Tasty.after(Tasty.AllFinish(), "b", ok("y")), bad("b")])) == [  #194 (line in Coconut source)
        "SKIP", "OK", "FAIL"]  #195 (line in Coconut source)
# selecting a test selects those it depends on, if that's how its group works
    only_c = OptionSet({Patterns.TestPattern: T.cast(T.Any, Patterns.parseTestPattern("/c/")).x})  #198 (line in Coconut source)
    assert Basic.testsNames(only_c, Tasty.dependentTestGroup("g", Tasty.AllSucceed(), trees)) == ["g.a", "g.b", "g.c"]  #199 (line in Coconut source)
    assert Basic.testsNames(only_c, Tasty.inOrderTestGroup("g", trees)) == ["g.c",]  #200 (line in Coconut source)
    loop = Tasty.testGroup(  #201 (line in Coconut source)
        "g", [Tasty.after(Tasty.AllFinish(), "bb", ok("aa")), Tasty.after(Tasty.AllFinish(), "aa", ok("bb"))])  #202 (line in Coconut source)
    with pytest.raises(DependencyLoop, match="cycles"):  #204 (line in Coconut source)
        outcomes(loop)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dependencies)  #187 (line in Coconut source)


def test_order(capsys: T.Any) -> None:  #208 (line in Coconut source)
    @do  #209 (line in Coconut source)
    async def go() -> IO[T.List[str]]:  #210 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #211 (line in Coconut source)
        say = lambda text: atomicModifyIORef_(log, lambda old: ([*old, text], ()))  #212 (line in Coconut source)
        slow_first = Tasty.inOrderTestGroup("g", [  #213 (line in Coconut source)
            HU.testCase("a", (seqM)(threadDelay(30000), say("a"))),  #214 (line in Coconut source)
            HU.testCase("b", say("b")),  #215 (line in Coconut source)
            HU.testCase("c", say("c"))])  #216 (line in Coconut source)
        await IO(lambda: outcomes(slow_first, NumThreads(3)))  #218 (line in Coconut source)
        return readIORef(log)  #219 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #209 (line in Coconut source)


    assert unIO(go()) == ["a", "b", "c"]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #208 (line in Coconut source)


def test_tests_run_at_once() -> None:  #224 (line in Coconut source)
    start = time.monotonic()  #225 (line in Coconut source)
    assert outcomes(  #226 (line in Coconut source)
        Tasty.testGroup("g", [HU.testCase(str(i), threadDelay(200000)) for i in range(8)]), NumThreads(8)  #227 (line in Coconut source)
        ) == ["OK",] * 8  #228 (line in Coconut source)
    assert time.monotonic() - start < 1.2  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tests_run_at_once)  #224 (line in Coconut source)


def test_resources() -> None:  #232 (line in Coconut source)
    @do  #233 (line in Coconut source)
    async def go(pattern: str, threads: int) -> IO[T.List[str]]:  #234 (line in Coconut source)
        log: IORef[T.List[str]] = await newIORef([])  #235 (line in Coconut source)
        say = lambda text: atomicModifyIORef_(log, lambda old: ([*old, text], ()))  #236 (line in Coconut source)
        tree = Tasty.testGroup("g", [  #237 (line in Coconut source)
            HU.testCase("before", say("before")),  #238 (line in Coconut source)
            Tasty.withResource((seqM)(say("acquire"), pure(5)), lambda n: say(f"release {n}"), lambda get: Tasty.testGroup("in", [  #239 (line in Coconut source)
                HU.testCase(name, (bind)(get, (lambda n: say(f"use {n}")))) for name in "ab"])),  #240 (line in Coconut source)
            HU.testCase("after", say("after"))])  #242 (line in Coconut source)
        found = T.cast(T.Any, Patterns.parseTestPattern(pattern)).x  #244 (line in Coconut source)
        results = await IO(lambda: outcomes(tree, found, NumThreads(threads)))  #245 (line in Coconut source)
        assert results == ["OK",] * len(results)  #246 (line in Coconut source)
        return readIORef(log)  #247 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"str": lambda: str, "int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #233 (line in Coconut source)


    assert unIO(go("", 1)) == ["before", "acquire", "use 5", "use 5", "release 5", "after"]  #249 (line in Coconut source)
    assert unIO(go("/in/", 4)) == ["acquire", "use 5", "use 5", "release 5"]  #250 (line in Coconut source)
# a resource that no test uses is never acquired
    assert unIO(go("before", 1)) == ["before",]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources)  #232 (line in Coconut source)


def test_resources_that_fail() -> None:  #255 (line in Coconut source)
    fail = IO(lambda: 1 // 0)  #256 (line in Coconut source)
    use = lambda get: Tasty.testGroup(  #257 (line in Coconut source)
        "g", [HU.testCase("a", (bind)(get, (lambda n: (_coconut_op_U40_U3f_U3d)(n, 5)))), HU.testCase("b", (bind)(get, (lambda n: (_coconut_op_U40_U3f_U3d)(n, 5))))])  #258 (line in Coconut source)
    assert outcomes(Tasty.withResource(fail, lambda _: pure(()), use)) == ["FAIL", "FAIL"]  #260 (line in Coconut source)
# (the last test to use it is the one that releases it)
    assert outcomes(Tasty.withResource(IO.__pure__(5), lambda _: fail, use)) == ["OK", "FAIL"]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources_that_fail)  #255 (line in Coconut source)


def test_timeouts_and_deadlocks() -> None:  #265 (line in Coconut source)
    forever_blocked = (bind)(newEmptyMVar, takeMVar)  #266 (line in Coconut source)
    assert outcomes(Tasty.testGroup("g", [  #267 (line in Coconut source)
        Tasty.localOption(Tasty.mkTimeout(50000), HU.testCase("slow", threadDelay(10**7))),  #268 (line in Coconut source)
        HU.testCase("fine", pure(())),  #269 (line in Coconut source)
        HU.testCase("exits", IO(lambda: exit(3)))  #270 (line in Coconut source)
        ])) == ["TIMEOUT", "OK", "FAIL"]  #271 (line in Coconut source)
    assert outcomes(HU.testCase("blocked", forever_blocked)) == ["FAIL",]  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts_and_deadlocks)  #265 (line in Coconut source)


def test_ingredients() -> None:  #275 (line in Coconut source)
    counting = I.TestReporter(  #276 (line in Coconut source)
        [], lambda _options, _tree: Just(lambda statuses: IO.__pure__(lambda _time: IO.__pure__(len(statuses) == 1))))  #277 (line in Coconut source)
    never = I.TestReporter([], lambda _options, _tree: nothing)  #279 (line in Coconut source)
    tree = HU.testCase("a", pure(()))  #280 (line in Coconut source)
    assert I.tryIngredients([never,], OptionSet(), tree) == nothing  #281 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        [unIO(run) for run in I.tryIngredients([never, I.composeReporters(counting, counting)], OptionSet(), tree)]  #283 (line in Coconut source)
        == [True,])  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ingredients)  #275 (line in Coconut source)
