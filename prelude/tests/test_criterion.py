#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1979b217

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_criterion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Criterion."""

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



import json  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import *  # NOQA (everything in the Prelude)  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #11 (line in Coconut source)
from prelude.Criterion import benchmarkWith_  #12 (line in Coconut source)
from prelude.Criterion.Analysis import classifyOutliers  #13 (line in Coconut source)
from prelude.Criterion.Analysis import countOutliers  #13 (line in Coconut source)
from prelude.Criterion.Analysis import outlierVariance  #13 (line in Coconut source)
from prelude.Criterion.Analysis import regress  #13 (line in Coconut source)
from prelude.Criterion.Analysis import validateAccessors  #13 (line in Coconut source)
from prelude.Criterion import Analysis  #14 (line in Coconut source)
from prelude.Criterion.IO import readJSONReports  #15 (line in Coconut source)
from prelude.Criterion.IO import readRecords  #15 (line in Coconut source)
from prelude.Criterion.IO import writeJSONReports  #15 (line in Coconut source)
from prelude.Criterion.IO import writeRecords  #15 (line in Coconut source)
from prelude.Criterion.Main import defaultConfig  #16 (line in Coconut source)
from prelude.Criterion.Main import defaultMainWith  #16 (line in Coconut source)
from prelude.Criterion.Main import makeMatcher  #16 (line in Coconut source)
from prelude.Criterion.Main.Options import Glob  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import IPattern  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import List  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import Pattern  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import Prefix  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import Run  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import RunIters  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import Version  #17 (line in Coconut source)
from prelude.Criterion.Main.Options import describe  #17 (line in Coconut source)
from prelude.Criterion.Measurement import measure as measureOnce  #20 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmark  #20 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmarkable  #20 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmarkable_  #20 (line in Coconut source)
from prelude.Criterion.Measurement import secs  #20 (line in Coconut source)
from prelude.Criterion.Measurement import threshold  #20 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Measured  #23 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureKeys  #23 (line in Coconut source)
from prelude.Criterion.Measurement.Types import rescale  #23 (line in Coconut source)
from prelude.Criterion.Monad import getGen  #24 (line in Coconut source)
from prelude.Criterion.Monad import withConfig  #24 (line in Coconut source)
from prelude.Criterion.Report import TemplateNotFound  #25 (line in Coconut source)
from prelude.Criterion.Report import formatReport  #25 (line in Coconut source)
from prelude.Criterion.Report import loadTemplate  #25 (line in Coconut source)
from prelude.Criterion.Report import tidyTails  #25 (line in Coconut source)
from prelude.Criterion.Types import KDE  #26 (line in Coconut source)
from prelude.Criterion.Types import Benchmarkable  #26 (line in Coconut source)
from prelude.Criterion.Types import Config  #26 (line in Coconut source)
from prelude.Criterion.Types import Outliers  #26 (line in Coconut source)
from prelude.Criterion.Types import Quiet  #26 (line in Coconut source)
from prelude.Criterion.Types import Report  #26 (line in Coconut source)
from prelude.Criterion.Types import Severe  #26 (line in Coconut source)
from prelude.Criterion.Types import Unaffected  #26 (line in Coconut source)
from prelude.Criterion.Types import Verbose  #26 (line in Coconut source)
from prelude.Criterion.Types import bench  #26 (line in Coconut source)
from prelude.Criterion.Types import benchNames  #26 (line in Coconut source)
from prelude.Criterion.Types import bgroup  #26 (line in Coconut source)
from prelude.Criterion.Types import env  #26 (line in Coconut source)
from prelude.Criterion.Types import envWithCleanup  #26 (line in Coconut source)
from prelude.Criterion.Types import nf  #26 (line in Coconut source)
from prelude.Criterion.Types import nfAppIO  #26 (line in Coconut source)
from prelude.Criterion.Types import nfIO  #26 (line in Coconut source)
from prelude.Criterion.Types import perBatchEnvWithCleanup  #26 (line in Coconut source)
from prelude.Criterion.Types import perRunEnv  #26 (line in Coconut source)
from prelude.Criterion.Types import perRunEnvWithCleanup  #26 (line in Coconut source)
from prelude.Criterion.Types import whnf  #26 (line in Coconut source)
from prelude.Criterion.Types import whnfAppIO  #26 (line in Coconut source)
from prelude.Criterion.Types import whnfIO  #26 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #39 (line in Coconut source)
from prelude.Data.Aeson import encode  #39 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #40 (line in Coconut source)
from prelude.Data.IORef import IORef  #41 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #41 (line in Coconut source)
from prelude.Data.IORef import readIORef  #41 (line in Coconut source)
from prelude.Options.Applicative import defaultPrefs  #42 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #42 (line in Coconut source)
from prelude.Options.Applicative import getParseResult  #42 (line in Coconut source)
from prelude.Options.Applicative import renderFailure  #42 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  #43 (line in Coconut source)
from prelude.Statistics.Types import cl95  #44 (line in Coconut source)
from prelude.Statistics.Types import estimateFromErr  #44 (line in Coconut source)
from prelude.Statistics.Types import mkCL  #44 (line in Coconut source)
from prelude.System.Environment import withArgs  #45 (line in Coconut source)
from prelude.System.Environment import withProgName  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)

quick = defaultConfig._replace(timeLimit=0.1, resamples=50, verbosity=Quiet())  #48 (line in Coconut source)


def example(name: str="a/b", exact: bool=False) -> Report:  #51 (line in Coconut source)
    """The report of made-up measurements, of 2 ms for each iteration and 1 ms besides."""  #52 (line in Coconut source)
    measured = [  #53 (line in Coconut source)
        Measured(0.002 * n + 0.001 + (0 if exact else (n * 7 % 5) * 1e-4), 0.002 * n, Nothing(), n)  #54 (line in Coconut source)
        for n in range(1, 60)]  #55 (line in Coconut source)
    found: Either[str, Report] = unIO(withConfig(quick, runExceptT(Analysis.analyseSample(3, name, measured))))  #57 (line in Coconut source)
    _coconut_case_match_to_0 = found  #58 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #59 (line in Coconut source)
        _coconut_match_set_name_report = _coconut_sentinel  #59 (line in Coconut source)
        report = _coconut_sentinel  #59 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #59 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #59 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_match_temp_0[0]  #59 (line in Coconut source)
            _coconut_case_match_check_0 = True  #59 (line in Coconut source)
    if _coconut_case_match_check_0:  #59 (line in Coconut source)
        report = _coconut_match_set_name_report  #59 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
        return report  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #61 (line in Coconut source)
            err = _coconut_sentinel  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #61 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            err = _coconut_match_set_name_err  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            raise AssertionError(err)  #62 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #58 (line in Coconut source)
                _coconut.match_already_handled()  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #58 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #58 (line in Coconut source)
            try: assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #58 (line in Coconut source)
            finally: pass  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #51 (line in Coconut source)


def test_secs() -> None:  #65 (line in Coconut source)
    assert [secs(t) for t in (0, 1.5, 12.346, 0.00123, 4.56e-5, 1.234e-7, 9.8e-10, -0.25, 12345, 5e-21)] == [  #66 (line in Coconut source)
        "0 s", "1.500 s", "12.35 s", "1.230 ms", "45.60 μs", "123.4 ns", "980.0 ps", "-250.0 ms",  #67 (line in Coconut source)
        "12345 s", "5e-21 s"]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_secs)  #65 (line in Coconut source)


def test_runs() -> None:  #72 (line in Coconut source)
# each kind does what it's given as often as it's told to:
    calls = IORef(0)  #74 (line in Coconut source)
    count_: IO[Unit] = modifyIORef(calls, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #75 (line in Coconut source)

    def called(_: T.Any) -> int:  #77 (line in Coconut source)
        unIO(count_)  #78 (line in Coconut source)
        return 1  #79 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(called, None, lambda: {"T": lambda: T, "int": lambda: int})  #77 (line in Coconut source)


    kinds = [  #81 (line in Coconut source)
        nf(called, 5),  #82 (line in Coconut source)
        whnf(called, 5),  #83 (line in Coconut source)
        nfIO(count_),  #84 (line in Coconut source)
        whnfIO(count_),  #85 (line in Coconut source)
        nfAppIO(lambda _: count_, 5),  #86 (line in Coconut source)
        whnfAppIO(lambda _: count_, 5),  #87 (line in Coconut source)
        perRunEnv(pure(5), lambda _: count_)]  #88 (line in Coconut source)

    def runs(bm: Benchmarkable) -> int:  #91 (line in Coconut source)
        before = unIO(readIORef(calls))  #92 (line in Coconut source)
        unIO(runBenchmarkable_(bm, 12))  #93 (line in Coconut source)
        return unIO(readIORef(calls)) - before  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"Benchmarkable": lambda: Benchmarkable, "int": lambda: int})  #91 (line in Coconut source)


    assert list(map(runs, kinds)) == [12,] * 7  #96 (line in Coconut source)
# nf goes all the way, and whnf doesn't:
    @_coconut_tco  #98 (line in Coconut source)
    def lazy(_: T.Any) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(map)(called, range(3))  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy, None, lambda: {"T": lambda: T})  #98 (line in Coconut source)


    assert [runs(nf(lazy, 0)), runs(whnf(lazy, 0))] == [36, 0]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runs)  #72 (line in Coconut source)


def test_environments() -> None:  #102 (line in Coconut source)
    log: IORef[T.List[T.Any]] = IORef([])  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def note(x: T.Any) -> IO[T.Any]:  #104 (line in Coconut source)
        return _coconut_tail_call_of((bind))(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))), (lambda _: pure(x)))  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #104 (line in Coconut source)


    def logged(io: IO[T.Any]) -> T.List[T.Any]:  #106 (line in Coconut source)
        before = len(unIO(readIORef(log)))  #107 (line in Coconut source)
        unIO(io)  #108 (line in Coconut source)
        return unIO(readIORef(log))[before:]  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #106 (line in Coconut source)


    batch = perBatchEnvWithCleanup(lambda n: note(("make", n)), lambda n, _: note(("clean", n)), lambda _: note("run"))  #111 (line in Coconut source)
    assert logged(runBenchmarkable_(batch, 2)) == [("make", 2), "run", "run", ("clean", 2)]  #112 (line in Coconut source)
    each = perRunEnvWithCleanup(note("make"), lambda _: note("clean"), lambda _: note("run"))  #113 (line in Coconut source)
    assert logged(runBenchmarkable_(each, 2)) == ["make", "run", "clean"] * 2  #114 (line in Coconut source)
# the results are combined:
    assert unIO(runBenchmarkable(each, 3, (_coconut.operator.add), lambda n, act: (bind)(act, (lambda _: pure(n))))) == 3  #116 (line in Coconut source)
# what goes wrong is still cleaned up after:
    failing = perRunEnvWithCleanup(note("make"), lambda _: note("clean"), lambda _: ioError(userError("no")))  #118 (line in Coconut source)
    assert logged(IO(lambda: raised(lambda: unIO(runBenchmarkable_(failing, 1))))) == ["make", "clean"]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_environments)  #102 (line in Coconut source)


def test_measuring() -> None:  #122 (line in Coconut source)
    measured, _ = unIO(measureOnce(whnf(sorted, range(1000)), 100))  #123 (line in Coconut source)
    assert measured.measIters == 100 and 0 < measured.measTime < 5 and measured.measCycles == Nothing()  #124 (line in Coconut source)
    collecting, _ = unIO(measureOnce(nfIO(IO(lambda: __import__("gc").collect())), 3))  #125 (line in Coconut source)
    assert fromJust(collecting.measNumGcs) >= 3  #126 (line in Coconut source)
    assert 0 < fromJust(collecting.measGcWallSeconds) <= collecting.measTime  #127 (line in Coconut source)
    one = rescale(measured)  #128 (line in Coconut source)
    assert one.measTime == measured.measTime / 100 and one.measIters == 100  #129 (line in Coconut source)
    samples, taken = unIO(runBenchmark(whnfIO(IO(lambda: sum(range(10000)))), 0.1))  #130 (line in Coconut source)
    assert taken >= 0.1 and sum((max(0, m.measTime - threshold) for m in samples)) >= 0  #131 (line in Coconut source)
    sizes = [m.measIters for m in samples]  #132 (line in Coconut source)
    assert sizes[:5] == [1, 2, 3, 4, 5] and sizes == sorted(set(sizes))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_measuring)  #122 (line in Coconut source)


def test_names() -> None:  #136 (line in Coconut source)
    group = bgroup("g", [  #137 (line in Coconut source)
        bench("one", whnf(abs, 1)),  #138 (line in Coconut source)
        env(  #139 (line in Coconut source)
            pure({"xs": [3, 1]}),  #140 (line in Coconut source)
            lambda e: bgroup("h", [bench("two", nf(sorted, e["xs"][:1])), bench("three", nf(len, e.xs))]))])  #141 (line in Coconut source)
    assert benchNames(group) == ["g/one", "g/h/two", "g/h/three"]  #144 (line in Coconut source)
    assert show(group) == 'BenchGroup "g"'  #145 (line in Coconut source)
    assert "can't be taken apart" in str(raised(lambda: benchNames(env(pure([1, 2]), lambda xs: bench("", nf(max, [*xs,]))))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #136 (line in Coconut source)


def matching(kind: T.Any, *names: str) -> T.List[str]:  #149 (line in Coconut source)
    _coconut_case_match_to_1 = makeMatcher(kind, names)  #150 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #151 (line in Coconut source)
        _coconut_match_set_name_is_wanted = _coconut_sentinel  #151 (line in Coconut source)
        is_wanted = _coconut_sentinel  #151 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #151 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #151 (line in Coconut source)
            _coconut_match_set_name_is_wanted = _coconut_match_temp_2[0]  #151 (line in Coconut source)
            _coconut_case_match_check_1 = True  #151 (line in Coconut source)
    if _coconut_case_match_check_1:  #151 (line in Coconut source)
        is_wanted = _coconut_match_set_name_is_wanted  #151 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #151 (line in Coconut source)
        return [x for x in ("fib/1", "fib/10", "Sort/fib", "sort") if is_wanted(x)]  #152 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #153 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #153 (line in Coconut source)
            err = _coconut_sentinel  #153 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #153 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                _coconut_case_match_check_1 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_1:  #153 (line in Coconut source)
            err = _coconut_match_set_name_err  #153 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #153 (line in Coconut source)
            return [err,]  #154 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #150 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #150 (line in Coconut source)
                _coconut.match_already_handled()  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #150 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #149 (line in Coconut source)


def test_matching() -> None:  #157 (line in Coconut source)
    assert matching(Prefix()) == ["fib/1", "fib/10", "Sort/fib", "sort"]  #158 (line in Coconut source)
    assert matching(Prefix(), "fib/1", "so") == ["fib/1", "fib/10", "sort"]  #159 (line in Coconut source)
    assert matching(Pattern(), "ort") == ["Sort/fib", "sort"]  #160 (line in Coconut source)
    assert matching(IPattern(), "SORT") == ["Sort/fib", "sort"]  #161 (line in Coconut source)
    assert matching(Glob(), "*/fib", "fib/?") == ["fib/1", "Sort/fib"]  #162 (line in Coconut source)
    assert "[" in matching(Glob(), "[")[0]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matching)  #157 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def parsed(*args: str) -> T.Any:  #166 (line in Coconut source)
    _coconut_case_match_to_2 = execParserPure(defaultPrefs, describe(defaultConfig), args)  #167 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
    if TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #168 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut_sentinel  #168 (line in Coconut source)
        failure = _coconut_sentinel  #168 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Failure):  #168 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #168 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_4[0]  #168 (line in Coconut source)
            _coconut_case_match_check_2 = True  #168 (line in Coconut source)
    if _coconut_case_match_check_2:  #168 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #168 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #168 (line in Coconut source)
        return renderFailure(failure, "bench")[0]  #169 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            result = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #170 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Failure, 1)[0] or Failure)  #170 (line in Coconut source)
            finally: pass  #170 (line in Coconut source)
        result = _coconut_case_match_to_2  #170 (line in Coconut source)
        return _coconut_tail_call_of(fromJust)(getParseResult(result))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #166 (line in Coconut source)


def test_options() -> None:  #174 (line in Coconut source)
    assert parsed() == Run(defaultConfig, Prefix(), [])  #175 (line in Coconut source)
    assert parsed("--list") == List() and parsed("--version") == Version()  #176 (line in Coconut source)
    assert parsed("-n", "10", "-m", "glob", "fib/*", "x") == RunIters(defaultConfig, 10, Glob(), ["fib/*", "x"])  #177 (line in Coconut source)
    given = parsed(  #178 (line in Coconut source)
        "--ci",  #179 (line in Coconut source)
        "0.9",  #180 (line in Coconut source)
        "-L",  #181 (line in Coconut source)
        "2.5",  #182 (line in Coconut source)
        "--resamples",  #183 (line in Coconut source)
        "20",  #184 (line in Coconut source)
        "--regress",  #185 (line in Coconut source)
        "cpuTime:iters",  #186 (line in Coconut source)
        "--regress",  #187 (line in Coconut source)
        "time:iters,numGcs",  #188 (line in Coconut source)
        "-o", "a.html", "--json", "b.json", "-v2")  #189 (line in Coconut source)
    assert given == Run(defaultConfig._replace(  #191 (line in Coconut source)
        confInterval=mkCL(0.9), timeLimit=2.5, resamples=20,  #192 (line in Coconut source)
        regressions=[(["iters",], "cpuTime"), (["iters", "numGcs"], "time")],  #193 (line in Coconut source)
        reportFile=Just("a.html"), jsonFile=Just("b.json"), verbosity=Verbose())  #194 (line in Coconut source)
        , Prefix(), [])  #195 (line in Coconut source)
    assert [parsed("--regress", x).splitlines()[0] for x in ("time", ":iters", "time:", "time:nope", "time:time")] == [  #196 (line in Coconut source)
        "option --regress: no predictors specified", "option --regress: no responder specified",  #197 (line in Coconut source)
        "option --regress: no predictors specified", 'option --regress: unknown metric "nope"',  #198 (line in Coconut source)
        'option --regress: duplicated metric "time"']  #199 (line in Coconut source)
    assert "outside range" in parsed("--ci", "2") and "not a number" in parsed("-L", "soon")  #201 (line in Coconut source)
    assert "peak megabytes allocated" in parsed("--help")  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #174 (line in Coconut source)


def test_outliers() -> None:  #205 (line in Coconut source)
    sample = [10.0, 11, 12, 11, 10, 12, 11, 10, 17, 30, -20]  #206 (line in Coconut source)
    found = classifyOutliers(sample)  #207 (line in Coconut source)
    assert found == Outliers(11, 1, 0, 1, 1) and countOutliers(found) == 3  #208 (line in Coconut source)
    assert classifyOutliers([]) == (asTypeOf)(mempty, found)  #209 (line in Coconut source)

    @_coconut_tco  #211 (line in Coconut source)
    def variance_of(mean_: float, stdev: float) -> T.Any:  #211 (line in Coconut source)
        return _coconut_tail_call_of(outlierVariance)(estimateFromErr(mean_, (0.0, 0.0), cl95), estimateFromErr(stdev, (0.0, 0.0), cl95), 50.0)  #212 (line in Coconut source)

# (computed with the formula of Haskell's Criterion.Analysis)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance_of, None, lambda: {"float": lambda: float, "T": lambda: T})  #211 (line in Coconut source)


    assert variance_of(1.0, 0.0).ovEffect == Unaffected()  #215 (line in Coconut source)
    small, large = variance_of(1.0, 0.0001), variance_of(1.0, 0.5)  #216 (line in Coconut source)
    assert small.ovFraction == pytest.approx(0.0196) and large.ovEffect == Severe() and 0.9 < large.ovFraction < 1  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_outliers)  #205 (line in Coconut source)


def test_analysis() -> None:  #220 (line in Coconut source)
    report = example(exact=True)  #221 (line in Coconut source)
    fit = report.reportAnalysis.anRegress[0]  #222 (line in Coconut source)
    assert fit.regCoeffs["iters"].estPoint == pytest.approx(0.002) and fit.regCoeffs["y"].estPoint == pytest.approx(  #223 (line in Coconut source)
        0.001)  #224 (line in Coconut source)
    assert fit.regRSquare.estPoint == pytest.approx(1)  #226 (line in Coconut source)
# those shorter than the threshold aren't in the samples
    assert report.reportOutliers.samplesSeen == len([n for n in range(1, 60) if 0.002 * n + 0.001 >= threshold])  #228 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def regression(predictors: _coconut.typing.Sequence[str], responder: str) -> T.Any:  #229 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withConfig(quick, runExceptT(  #229 (line in Coconut source)
            getGen_then(lambda gen: regress(gen, predictors, responder, report.reportMeasured)))))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(regression, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #229 (line in Coconut source)


    assert regression(["iters",], "cycles") == Left('no data available for "cycles"')  #232 (line in Coconut source)
    assert regression([], "time") == Left("no predictors specified")  #233 (line in Coconut source)
    assert (isinstance)(validateAccessors(["iters",], "time"), Right)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_analysis)  #220 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def getGen_then(func: T.Any) -> T.Any:  #237 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(getGen), func)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGen_then)  #237 (line in Coconut source)


def test_json(tmp_path) -> None:  #240 (line in Coconut source)
    report = example()  #241 (line in Coconut source)
    assert eitherDecode(Report, encode(report)) == Right(report)  #242 (line in Coconut source)
    path = str(tmp_path / "x.json")  #243 (line in Coconut source)
    unIO(writeJSONReports(path, [report,]))  #244 (line in Coconut source)
    assert unIO(readJSONReports(path)) == Right(("criterion", "1.6.5.0", [report,]))  #245 (line in Coconut source)
    root = json.loads((tmp_path / "x.json").read_text())  #246 (line in Coconut source)
    assert root[2][0]["reportMeasured"][0][:4] == [report.reportMeasured[0].measTime, 0.002, None, 1]  #247 (line in Coconut source)
    assert root[2][0]["reportKeys"] == measureKeys, _coconut_assert_msg('root[2][0]["reportKeys"] == measureKeys', 'root[2][0]["reportKeys"]', root[2][0]["reportKeys"], 'measureKeys', measureKeys)  #248 (line in Coconut source)
    raw = str(tmp_path / "x.raw")  #249 (line in Coconut source)
    unIO(writeRecords(raw, [report, report]))  #250 (line in Coconut source)
    assert unIO(readRecords(Report, raw)) == Right([report, report])  #251 (line in Coconut source)
    (tmp_path / "x.raw").write_bytes(b"other")  #252 (line in Coconut source)
    assert unIO(readRecords(Report, raw)) == Left("unexpected header, expected criterion version: 1.6.5.0")  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #240 (line in Coconut source)


def test_report(tmp_path) -> None:  #256 (line in Coconut source)
    report = example("</script><b>&")  #257 (line in Coconut source)
    page = unIO((bind)(loadTemplate([str(tmp_path),], "default"), (_coconut_partial(formatReport, [report,]))))  #258 (line in Coconut source)
    assert "</script><b>" not in page and "\\u003c/script\\u003e\\u003cb\\u003e\\u0026" in page  #259 (line in Coconut source)
    data = page.partition('id="report-data">')[2].partition("</script>")[0]  #260 (line in Coconut source)
    assert json.loads(data)[0]["reportName"] == "</script><b>&"  #261 (line in Coconut source)
    (tmp_path / "mine.tpl").write_text("<{{#include}}" + str(tmp_path / "part") + "{{/include}}>{{{json}}}")  #262 (line in Coconut source)
    (tmp_path / "part").write_text("{{x}}part")  #263 (line in Coconut source)
    assert unIO((bind)(loadTemplate([str(tmp_path),], "mine"), (_coconut_partial(formatReport, [])))) == "<part>[]"  #264 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(loadTemplate([str(tmp_path),], "other"))), TemplateNotFound)  #265 (line in Coconut source)
    assert tidyTails(KDE("time", [1, 2, 3, 4], [0, 5, 6, 0.01])) == KDE("time", [2, 3], [5, 6])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #256 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _fastest(report: Report) -> float:  #269 (line in Coconut source)
    """The least time per iteration (a busy machine makes some take longer, which changes the mean)."""  #270 (line in Coconut source)
    return _coconut_tail_call_of(min)((m.measTime / m.measIters for m in report.reportMeasured))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fastest)  #269 (line in Coconut source)


def test_program(tmp_path, capsys) -> None:  #274 (line in Coconut source)
    cleaned = IORef(0)  #275 (line in Coconut source)
    benchmarks = [  #276 (line in Coconut source)
        bgroup("sums", [bench(str(n), nf(sum, range(n))) for n in (10, 1000)]),  #277 (line in Coconut source)
        envWithCleanup(pure([3, 1, 2]), lambda _: modifyIORef(cleaned, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), lambda xs: bench("sort", nf(sorted, xs)))]  #278 (line in Coconut source)

    def main(*args: str, config: Config=quick) -> str:  #281 (line in Coconut source)
        unIO(withArgs(list(args), withProgName("bench", defaultMainWith(config, benchmarks))))  #282 (line in Coconut source)
        return capsys.readouterr().out  #283 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"str": lambda: str, "Config": lambda: Config})  #281 (line in Coconut source)


    assert main("--list") == "sort\nsums/10\nsums/1000\n"  #285 (line in Coconut source)
    files = {name: str(tmp_path / name) for name in ("a.html", "a.csv", "a.json", "a.xml", "a.raw")}  #286 (line in Coconut source)
    out = main(  #287 (line in Coconut source)
        "-v1", "sums", "--output", files["a.html"], "--csv", files["a.csv"], "--json", files["a.json"],  #288 (line in Coconut source)
        "--junit", files["a.xml"], "--raw", files["a.raw"], "--regress", "cpuTime:iters")  #289 (line in Coconut source)
    assert [line.split()[0] for line in out.splitlines()[:8]] == [  #291 (line in Coconut source)
        "benchmarking", "time", line_start(out, 2), "mean", "std", "cpuTime:", "iters", "y"]  #292 (line in Coconut source)
    assert unIO(readIORef(cleaned)) == 0  #294 (line in Coconut source)
    rows = (tmp_path / "a.csv").read_text().splitlines()  #295 (line in Coconut source)
    assert (  #296 (line in Coconut source)
        rows[0] == "Name,Mean,MeanLB,MeanUB,Stddev,StddevLB,StddevUB"  #297 (line in Coconut source)
        and [row.split(",")[0] for row in rows[1:]] == ["sums/10", "sums/1000"])  #298 (line in Coconut source)
    _coconut_case_match_to_3 = unIO(readJSONReports(files["a.json"]))  #300 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #301 (line in Coconut source)
    if TYPE_CHECKING:  #301 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #301 (line in Coconut source)
        _coconut_match_set_name_small = _coconut_sentinel  #301 (line in Coconut source)
        _coconut_match_set_name_large = _coconut_sentinel  #301 (line in Coconut source)
        small = _coconut_sentinel  #301 (line in Coconut source)
        large = _coconut_sentinel  #301 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right):  #301 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #301 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #301 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #301 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[2]  #301 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #301 (line in Coconut source)
                    _coconut_match_set_name_small = _coconut_match_temp_7[0]  #301 (line in Coconut source)
                    _coconut_match_set_name_large = _coconut_match_temp_7[1]  #301 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #301 (line in Coconut source)
    if _coconut_case_match_check_3:  #301 (line in Coconut source)
        small = _coconut_match_set_name_small  #301 (line in Coconut source)
        large = _coconut_match_set_name_large  #301 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #301 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, _, [small, large])):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #301 (line in Coconut source)
        assert _fastest(small) < _fastest(large)  #302 (line in Coconut source)
        assert unIO(readRecords(Report, files["a.raw"])) == Right([small, large])  #303 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #304 (line in Coconut source)
        other = _coconut_case_match_to_3  #304 (line in Coconut source)
        assert False, other  #305 (line in Coconut source)
    assert '<testcase name="sums/10" time="0.000' in (tmp_path / "a.xml").read_text()  #306 (line in Coconut source)
    assert "sums/1000" in (tmp_path / "a.html").read_text()  #307 (line in Coconut source)
# only running them:
    assert main("-n", "5", "-v1", "sort") == "benchmarking sort\n" and unIO(readIORef(cleaned)) == 1  #309 (line in Coconut source)
    failed = raised(lambda: main("nothing"))  #310 (line in Coconut source)
    assert (isinstance)(failed, SystemExit) and failed.code == 64  #311 (line in Coconut source)
    assert "none of the specified names matches" in capsys.readouterr().err  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_program)  #274 (line in Coconut source)


def line_start(out: str, i: int) -> str:  #315 (line in Coconut source)
    return out.splitlines()[i].split()[0]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_start)  #315 (line in Coconut source)


def test_interactively(capsys) -> None:  #318 (line in Coconut source)
    report = unIO(benchmarkWith_(quick, whnf(abs, 1)))  #319 (line in Coconut source)
    assert report.reportName == "function" and 0 < report.reportAnalysis.anMean.estPoint < 1e-3  #320 (line in Coconut source)
    assert capsys.readouterr().out == ""  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interactively)  #318 (line in Coconut source)


def test_constant_responses() -> None:  #324 (line in Coconut source)
# (an R² that isn't a number is still in the files)
    report = example()  #326 (line in Coconut source)
    fit = (either)(error, ident, unIO(withConfig(quick, runExceptT(  #327 (line in Coconut source)
        getGen_then(  #328 (line in Coconut source)
            lambda gen: regress(gen, ["iters",], "cpuTime", [m._replace(measCpuTime=0.0) for m in report.reportMeasured]))))))  #329 (line in Coconut source)
    assert fit.regRSquare.estPoint != fit.regRSquare.estPoint and fit.regCoeffs["iters"].estPoint == 0  #332 (line in Coconut source)
    decoded = eitherDecode(  #333 (line in Coconut source)
        Report, encode(report._replace(reportAnalysis=report.reportAnalysis._replace(anRegress=[fit,]))))  #334 (line in Coconut source)
    assert (isinstance)(decoded, Right) and b'"regRSquare":{"estPoint":null' in encode(fit)  #336 (line in Coconut source)
    assert encode([float("inf"), -float("inf")]) == b'["+inf","-inf"]'  #337 (line in Coconut source)
    assert eitherDecode(list[float], b'["+inf","-inf",1]') == Right([float("inf"), -float("inf"), 1])  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constant_responses)  #324 (line in Coconut source)
