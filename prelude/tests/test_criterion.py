#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaeceac30

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_criterion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Criterion."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import json  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #8 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #11 (line in Coconut source)
from prelude.Criterion import benchmarkWith_  #12 (line in Coconut source)
from prelude.Criterion.Analysis import classifyOutliers  #13 (line in Coconut source)
from prelude.Criterion.Analysis import countOutliers  #13 (line in Coconut source)
from prelude.Criterion.Analysis import outlierVariance  #13 (line in Coconut source)
from prelude.Criterion.Analysis import regress  #13 (line in Coconut source)
from prelude.Criterion.Analysis import validateAccessors  #13 (line in Coconut source)
import prelude.Criterion.Analysis as Analysis  #20 (line in Coconut source)
from prelude.Criterion.IO import readJSONReports  #21 (line in Coconut source)
from prelude.Criterion.IO import readRecords  #21 (line in Coconut source)
from prelude.Criterion.IO import writeJSONReports  #21 (line in Coconut source)
from prelude.Criterion.IO import writeRecords  #21 (line in Coconut source)
from prelude.Criterion.Main import defaultConfig  #27 (line in Coconut source)
from prelude.Criterion.Main import defaultMainWith  #27 (line in Coconut source)
from prelude.Criterion.Main import makeMatcher  #27 (line in Coconut source)
from prelude.Criterion.Main.Options import Glob  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import IPattern  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import List  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import Pattern  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import Prefix  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import Run  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import RunIters  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import Version  #28 (line in Coconut source)
from prelude.Criterion.Main.Options import describe  #28 (line in Coconut source)
from prelude.Criterion.Measurement import measure as measureOnce  #31 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmark  #31 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmarkable  #31 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmarkable_  #31 (line in Coconut source)
from prelude.Criterion.Measurement import secs  #31 (line in Coconut source)
from prelude.Criterion.Measurement import threshold  #31 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Measured  #39 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureKeys  #39 (line in Coconut source)
from prelude.Criterion.Measurement.Types import rescale  #39 (line in Coconut source)
from prelude.Criterion.Monad import getGen  #40 (line in Coconut source)
from prelude.Criterion.Monad import withConfig  #40 (line in Coconut source)
from prelude.Criterion.Report import TemplateNotFound  #41 (line in Coconut source)
from prelude.Criterion.Report import formatReport  #41 (line in Coconut source)
from prelude.Criterion.Report import loadTemplate  #41 (line in Coconut source)
from prelude.Criterion.Report import tidyTails  #41 (line in Coconut source)
from prelude.Criterion.Types import KDE  #47 (line in Coconut source)
from prelude.Criterion.Types import Benchmarkable  #47 (line in Coconut source)
from prelude.Criterion.Types import Config  #47 (line in Coconut source)
from prelude.Criterion.Types import Outliers  #47 (line in Coconut source)
from prelude.Criterion.Types import Quiet  #47 (line in Coconut source)
from prelude.Criterion.Types import Report  #47 (line in Coconut source)
from prelude.Criterion.Types import Severe  #47 (line in Coconut source)
from prelude.Criterion.Types import Unaffected  #47 (line in Coconut source)
from prelude.Criterion.Types import Verbose  #47 (line in Coconut source)
from prelude.Criterion.Types import bench  #47 (line in Coconut source)
from prelude.Criterion.Types import benchNames  #47 (line in Coconut source)
from prelude.Criterion.Types import bgroup  #47 (line in Coconut source)
from prelude.Criterion.Types import env  #47 (line in Coconut source)
from prelude.Criterion.Types import envWithCleanup  #47 (line in Coconut source)
from prelude.Criterion.Types import nf  #47 (line in Coconut source)
from prelude.Criterion.Types import nfAppIO  #47 (line in Coconut source)
from prelude.Criterion.Types import nfIO  #47 (line in Coconut source)
from prelude.Criterion.Types import perBatchEnvWithCleanup  #47 (line in Coconut source)
from prelude.Criterion.Types import perRunEnv  #47 (line in Coconut source)
from prelude.Criterion.Types import perRunEnvWithCleanup  #47 (line in Coconut source)
from prelude.Criterion.Types import whnf  #47 (line in Coconut source)
from prelude.Criterion.Types import whnfAppIO  #47 (line in Coconut source)
from prelude.Criterion.Types import whnfIO  #47 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #72 (line in Coconut source)
from prelude.Data.Aeson import encode  #72 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #73 (line in Coconut source)
from prelude.Data.IORef import IORef  #74 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #74 (line in Coconut source)
from prelude.Data.IORef import readIORef  #74 (line in Coconut source)
from prelude.Options.Applicative import defaultPrefs  #75 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #75 (line in Coconut source)
from prelude.Options.Applicative import getParseResult  #75 (line in Coconut source)
from prelude.Options.Applicative import renderFailure  #75 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  #81 (line in Coconut source)
from prelude.Statistics.Types import cl95  #82 (line in Coconut source)
from prelude.Statistics.Types import estimateFromErr  #82 (line in Coconut source)
from prelude.Statistics.Types import mkCL  #82 (line in Coconut source)
from prelude.System.Environment import withArgs  #83 (line in Coconut source)
from prelude.System.Environment import withProgName  #83 (line in Coconut source)
from prelude.tests.helpers import raised  #84 (line in Coconut source)

quick = defaultConfig._replace(timeLimit=0.1, resamples=50, verbosity=Quiet())  #86 (line in Coconut source)


def example(name: str="a/b", exact: bool=False) -> Report:  #89 (line in Coconut source)
    """The report of made-up measurements, of 2 ms for each iteration and 1 ms besides."""  #90 (line in Coconut source)
    measured = [  #91 (line in Coconut source)
        Measured(  #92 (line in Coconut source)
            0.002 * n + 0.001 + (0 if exact else (n * 7 % 5) * 1e-4),  #93 (line in Coconut source)
            0.002 * n,  #94 (line in Coconut source)
            Nothing(),  #95 (line in Coconut source)
            n)  #96 (line in Coconut source)
        for n in range(1, 60)]  #98 (line in Coconut source)
    found: Either[str, Report] = unIO(  #100 (line in Coconut source)
        withConfig(quick, runExceptT(Analysis.analyseSample(3, name, measured))))  #101 (line in Coconut source)
    _coconut_case_match_to_0 = found  #103 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #104 (line in Coconut source)
        _coconut_match_set_name_report = _coconut.unmatched  #104 (line in Coconut source)
        report = _coconut.unmatched  #104 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #104 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #104 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_match_temp_0[0]  #104 (line in Coconut source)
            _coconut_case_match_check_0 = True  #104 (line in Coconut source)
    if _coconut_case_match_check_0:  #104 (line in Coconut source)
        report = _coconut_match_set_name_report  #104 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
        return report  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #106 (line in Coconut source)
            err = _coconut.unmatched  #106 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #106 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                _coconut_case_match_check_0 = True  #106 (line in Coconut source)
        if _coconut_case_match_check_0:  #106 (line in Coconut source)
            err = _coconut_match_set_name_err  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
            raise AssertionError(err)  #107 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #103 (line in Coconut source)
                _coconut.match_already_handled()  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #103 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #103 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #89 (line in Coconut source)


def test_secs() -> None:  #110 (line in Coconut source)
    assert [secs(t) for t in (0, 1.5, 12.346, 0.00123, 4.56e-5, 1.234e-7, 9.8e-10, -0.25, 12345, 5e-21)] == [  #111 (line in Coconut source)
        "0 s",  #112 (line in Coconut source)
        "1.500 s",  #113 (line in Coconut source)
        "12.35 s",  #114 (line in Coconut source)
        "1.230 ms",  #115 (line in Coconut source)
        "45.60 μs",  #116 (line in Coconut source)
        "123.4 ns",  #117 (line in Coconut source)
        "980.0 ps",  #118 (line in Coconut source)
        "-250.0 ms",  #119 (line in Coconut source)
        "12345 s", "5e-21 s"]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_secs)  #110 (line in Coconut source)


def test_runs() -> None:  #124 (line in Coconut source)
    # each kind does what it's given as often as it's told to:
    calls = IORef(0)  #126 (line in Coconut source)
    count_: IO[Unit] = modifyIORef(calls, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #127 (line in Coconut source)

    def called(_: T.Any) -> int:  #129 (line in Coconut source)
        unIO(count_)  #130 (line in Coconut source)
        return 1  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(called, None, lambda: {"T": lambda: T, "int": lambda: int})  #129 (line in Coconut source)


    kinds = [  #133 (line in Coconut source)
        nf(called, 5),  #134 (line in Coconut source)
        whnf(called, 5),  #135 (line in Coconut source)
        nfIO(count_),  #136 (line in Coconut source)
        whnfIO(count_),  #137 (line in Coconut source)
        nfAppIO(lambda _: count_, 5),  #138 (line in Coconut source)
        whnfAppIO(lambda _: count_, 5),  #139 (line in Coconut source)
        perRunEnv(pure(5), lambda _: count_)]  #140 (line in Coconut source)

    def runs(bm: Benchmarkable) -> int:  #143 (line in Coconut source)
        before = unIO(readIORef(calls))  #144 (line in Coconut source)
        unIO(runBenchmarkable_(bm, 12))  #145 (line in Coconut source)
        return unIO(readIORef(calls)) - before  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"Benchmarkable": lambda: Benchmarkable, "int": lambda: int})  #143 (line in Coconut source)


    assert list(map(runs, kinds)) == [12,] * 7  #148 (line in Coconut source)
    # nf goes all the way, and whnf doesn't:
    @_coconut_tco  #150 (line in Coconut source)
    def lazy(_: T.Any) -> T.Any:  #150 (line in Coconut source)
        return _coconut_tail_call_of(map)(called, range(3))  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy, None, lambda: {"T": lambda: T})  #150 (line in Coconut source)


    assert [runs(nf(lazy, 0)), runs(whnf(lazy, 0))] == [36, 0]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runs)  #124 (line in Coconut source)


def test_environments() -> None:  #154 (line in Coconut source)
    log: IORef[T.List[T.Any]] = IORef([])  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def note(x: T.Any) -> IO[T.Any]:  #156 (line in Coconut source)
        return _coconut_tail_call_of((bind))(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))), (lambda _: pure(x)))  #156 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #156 (line in Coconut source)


    def logged(io: IO[T.Any]) -> T.List[T.Any]:  #158 (line in Coconut source)
        before = len(unIO(readIORef(log)))  #159 (line in Coconut source)
        unIO(io)  #160 (line in Coconut source)
        return unIO(readIORef(log))[before:]  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #158 (line in Coconut source)


    batch = perBatchEnvWithCleanup(  #163 (line in Coconut source)
        lambda n: note(("make", n)), lambda n, _: note(("clean", n)), lambda _: note("run"))  #164 (line in Coconut source)
    assert logged(runBenchmarkable_(batch, 2)) == [  #166 (line in Coconut source)
        ("make", 2), "run", "run", ("clean", 2)]  #167 (line in Coconut source)
    each = perRunEnvWithCleanup(note("make"), lambda _: note("clean"), lambda _: note("run"))  #169 (line in Coconut source)
    assert logged(runBenchmarkable_(each, 2)) == ["make", "run", "clean"] * 2  #170 (line in Coconut source)
    # the results are combined:
    assert (  #172 (line in Coconut source)
        unIO(runBenchmarkable(each, 3, (_coconut.operator.add), lambda n, act: (bind)(act, (lambda _: pure(n))))) == 3)  #173 (line in Coconut source)
    # what goes wrong is still cleaned up after:
    failing = perRunEnvWithCleanup(  #176 (line in Coconut source)
        note("make"), lambda _: note("clean"), lambda _: ioError(userError("no")))  #177 (line in Coconut source)
    assert logged(IO(lambda: raised(lambda: unIO(runBenchmarkable_(failing, 1))))) == [  #179 (line in Coconut source)
        "make", "clean"]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_environments)  #154 (line in Coconut source)


def test_measuring() -> None:  #184 (line in Coconut source)
    measured, _ = unIO(measureOnce(whnf(sorted, range(1000)), 100))  #185 (line in Coconut source)
    assert (  #186 (line in Coconut source)
        measured.measIters == 100  #187 (line in Coconut source)
        and 0 < measured.measTime < 5  #188 (line in Coconut source)
        and measured.measCycles == Nothing())  #189 (line in Coconut source)
    collecting, _ = unIO(measureOnce(nfIO(IO(lambda: __import__("gc").collect())), 3))  #191 (line in Coconut source)
    assert fromJust(collecting.measNumGcs) >= 3  #192 (line in Coconut source)
    assert 0 < fromJust(collecting.measGcWallSeconds) <= collecting.measTime  #193 (line in Coconut source)
    one = rescale(measured)  #194 (line in Coconut source)
    assert one.measTime == measured.measTime / 100 and one.measIters == 100  #195 (line in Coconut source)
    samples, taken = unIO(runBenchmark(whnfIO(IO(lambda: sum(range(10000)))), 0.1))  #196 (line in Coconut source)
    assert taken >= 0.1 and sum((max(0, m.measTime - threshold) for m in samples)) >= 0  #197 (line in Coconut source)
    sizes = [m.measIters for m in samples]  #198 (line in Coconut source)
    assert sizes[:5] == [1, 2, 3, 4, 5] and sizes == sorted(set(sizes))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_measuring)  #184 (line in Coconut source)


def test_names() -> None:  #202 (line in Coconut source)
    group = bgroup("g", [  #203 (line in Coconut source)
        bench("one", whnf(abs, 1)),  #204 (line in Coconut source)
        env(  #205 (line in Coconut source)
            pure({"xs": [3, 1]}),  #206 (line in Coconut source)
            lambda e: bgroup(  #207 (line in Coconut source)
                "h",  #208 (line in Coconut source)
                [bench("two", nf(sorted, e["xs"][:1])), bench("three", nf(len, e.xs))]))])  #209 (line in Coconut source)
    assert benchNames(group) == ["g/one", "g/h/two", "g/h/three"]  #213 (line in Coconut source)
    assert show(group) == 'BenchGroup "g"'  #214 (line in Coconut source)
    assert "can't be taken apart" in str(  #215 (line in Coconut source)
        raised(lambda: benchNames(env(pure([1, 2]), lambda xs: bench("", nf(max, [*xs,]))))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #202 (line in Coconut source)


def matching(kind: T.Any, *names: str) -> T.List[str]:  #220 (line in Coconut source)
    _coconut_case_match_to_1 = makeMatcher(kind, names)  #221 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #222 (line in Coconut source)
        _coconut_match_set_name_is_wanted = _coconut.unmatched  #222 (line in Coconut source)
        is_wanted = _coconut.unmatched  #222 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #222 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #222 (line in Coconut source)
            _coconut_match_set_name_is_wanted = _coconut_match_temp_2[0]  #222 (line in Coconut source)
            _coconut_case_match_check_1 = True  #222 (line in Coconut source)
    if _coconut_case_match_check_1:  #222 (line in Coconut source)
        is_wanted = _coconut_match_set_name_is_wanted  #222 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #222 (line in Coconut source)
        return [x for x in ("fib/1", "fib/10", "Sort/fib", "sort") if is_wanted(x)]  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #224 (line in Coconut source)
            err = _coconut.unmatched  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #224 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #224 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_3[0]  #224 (line in Coconut source)
                _coconut_case_match_check_1 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_1:  #224 (line in Coconut source)
            err = _coconut_match_set_name_err  #224 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
            return [err,]  #225 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #221 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #221 (line in Coconut source)
                _coconut.match_already_handled()  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #221 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #220 (line in Coconut source)


def test_matching() -> None:  #228 (line in Coconut source)
    assert matching(Prefix()) == ["fib/1", "fib/10", "Sort/fib", "sort"]  #229 (line in Coconut source)
    assert matching(Prefix(), "fib/1", "so") == ["fib/1", "fib/10", "sort"]  #230 (line in Coconut source)
    assert matching(Pattern(), "ort") == ["Sort/fib", "sort"]  #231 (line in Coconut source)
    assert matching(IPattern(), "SORT") == ["Sort/fib", "sort"]  #232 (line in Coconut source)
    assert matching(Glob(), "*/fib", "fib/?") == ["fib/1", "Sort/fib"]  #233 (line in Coconut source)
    assert "[" in matching(Glob(), "[")[0]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matching)  #228 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def parsed(*args: str) -> T.Any:  #237 (line in Coconut source)
    _coconut_case_match_to_2 = execParserPure(defaultPrefs, describe(defaultConfig), args)  #238 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #239 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #239 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut.unmatched  #239 (line in Coconut source)
        failure = _coconut.unmatched  #239 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #239 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #239 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_4[0]  #239 (line in Coconut source)
            _coconut_case_match_check_2 = True  #239 (line in Coconut source)
    if _coconut_case_match_check_2:  #239 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #239 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #239 (line in Coconut source)
        return renderFailure(failure, "bench")[0]  #240 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            result = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #241 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Failure, 1)[0] or Failure)  #241 (line in Coconut source)
        result = _coconut_case_match_to_2  #241 (line in Coconut source)
        return _coconut_tail_call_of(fromJust)(getParseResult(result))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #237 (line in Coconut source)


def test_options() -> None:  #245 (line in Coconut source)
    assert parsed() == Run(defaultConfig, Prefix(), [])  #246 (line in Coconut source)
    assert parsed("--list") == List() and parsed("--version") == Version()  #247 (line in Coconut source)
    assert parsed("-n", "10", "-m", "glob", "fib/*", "x") == RunIters(  #248 (line in Coconut source)
        defaultConfig, 10, Glob(), ["fib/*", "x"])  #249 (line in Coconut source)
    given = parsed(  #251 (line in Coconut source)
        "--ci",  #252 (line in Coconut source)
        "0.9",  #253 (line in Coconut source)
        "-L",  #254 (line in Coconut source)
        "2.5",  #255 (line in Coconut source)
        "--resamples",  #256 (line in Coconut source)
        "20",  #257 (line in Coconut source)
        "--regress",  #258 (line in Coconut source)
        "cpuTime:iters",  #259 (line in Coconut source)
        "--regress",  #260 (line in Coconut source)
        "time:iters,numGcs",  #261 (line in Coconut source)
        "-o", "a.html", "--json", "b.json", "-v2")  #262 (line in Coconut source)
    assert given == Run(defaultConfig._replace(  #264 (line in Coconut source)
        confInterval=mkCL(0.9), timeLimit=2.5, resamples=20,  #265 (line in Coconut source)
        regressions=[(["iters",], "cpuTime"), (["iters", "numGcs"], "time")],  #266 (line in Coconut source)
        reportFile=Just("a.html"), jsonFile=Just("b.json"), verbosity=Verbose())  #267 (line in Coconut source)
        , Prefix(), [])  #268 (line in Coconut source)
    assert [parsed("--regress", x).splitlines()[0] for x in ("time", ":iters", "time:", "time:nope", "time:time")] == [  #269 (line in Coconut source)
        "option --regress: no predictors specified",  #270 (line in Coconut source)
        "option --regress: no responder specified",  #271 (line in Coconut source)
        "option --regress: no predictors specified",  #272 (line in Coconut source)
        'option --regress: unknown metric "nope"',  #273 (line in Coconut source)
        'option --regress: duplicated metric "time"']  #274 (line in Coconut source)
    assert "outside range" in parsed("--ci", "2") and "not a number" in parsed(  #276 (line in Coconut source)
        "-L", "soon")  #277 (line in Coconut source)
    assert "peak megabytes allocated" in parsed("--help")  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #245 (line in Coconut source)


def test_outliers() -> None:  #282 (line in Coconut source)
    sample = [10.0, 11, 12, 11, 10, 12, 11, 10, 17, 30, -20]  #283 (line in Coconut source)
    found = classifyOutliers(sample)  #284 (line in Coconut source)
    assert found == Outliers(11, 1, 0, 1, 1) and countOutliers(found) == 3  #285 (line in Coconut source)
    assert classifyOutliers([]) == (asTypeOf)(mempty, found)  #286 (line in Coconut source)

    @_coconut_tco  #288 (line in Coconut source)
    def variance_of(mean_: float, stdev: float) -> T.Any:  #288 (line in Coconut source)
        return _coconut_tail_call_of(outlierVariance)(  #289 (line in Coconut source)
            estimateFromErr(mean_, (0.0, 0.0), cl95),  #290 (line in Coconut source)
            estimateFromErr(stdev, (0.0, 0.0), cl95),  #291 (line in Coconut source)
            50.0)  #292 (line in Coconut source)

    # (computed with the formula of Haskell's Criterion.Analysis)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance_of, None, lambda: {"float": lambda: float, "T": lambda: T})  #288 (line in Coconut source)


    assert variance_of(1.0, 0.0).ovEffect == Unaffected()  #296 (line in Coconut source)
    small, large = variance_of(1.0, 0.0001), variance_of(1.0, 0.5)  #297 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        small.ovFraction == pytest.approx(0.0196)  #299 (line in Coconut source)
        and large.ovEffect == Severe()  #300 (line in Coconut source)
        and 0.9 < large.ovFraction < 1)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_outliers)  #282 (line in Coconut source)


def test_analysis() -> None:  #305 (line in Coconut source)
    report = example(exact=True)  #306 (line in Coconut source)
    fit = report.reportAnalysis.anRegress[0]  #307 (line in Coconut source)
    assert fit.regCoeffs["iters"].estPoint == pytest.approx(0.002) and fit.regCoeffs["y"].estPoint == pytest.approx(  #308 (line in Coconut source)
        0.001)  #309 (line in Coconut source)
    assert fit.regRSquare.estPoint == pytest.approx(1)  #311 (line in Coconut source)
    # those shorter than the threshold aren't in the samples
    assert report.reportOutliers.samplesSeen == len(  #313 (line in Coconut source)
        [n for n in range(1, 60) if 0.002 * n + 0.001 >= threshold])  #314 (line in Coconut source)

    @_coconut_tco  #317 (line in Coconut source)
    def regression(  #317 (line in Coconut source)
        predictors: _coconut.typing.Sequence[str],  #318 (line in Coconut source)
        responder: str  #319 (line in Coconut source)
        ) -> T.Any:  #320 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withConfig(quick, runExceptT(  #320 (line in Coconut source)
            getGen_then(lambda gen: regress(gen, predictors, responder, report.reportMeasured)))))  #321 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(regression, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str,  #317 (line in Coconut source)
        "T": lambda: T})  #320 (line in Coconut source)


    assert regression(["iters",], "cycles") == Left('no data available for "cycles"')  #324 (line in Coconut source)
    assert regression([], "time") == Left("no predictors specified")  #325 (line in Coconut source)
    assert (isinstance)(validateAccessors(["iters",], "time"), Right)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_analysis)  #305 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def getGen_then(func: T.Any) -> T.Any:  #329 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(getGen), func)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGen_then)  #329 (line in Coconut source)


def test_json(tmp_path) -> None:  #332 (line in Coconut source)
    report = example()  #333 (line in Coconut source)
    assert eitherDecode(Report, encode(report)) == Right(report)  #334 (line in Coconut source)
    path = str(tmp_path / "x.json")  #335 (line in Coconut source)
    unIO(writeJSONReports(path, [report,]))  #336 (line in Coconut source)
    assert unIO(readJSONReports(path)) == Right(("criterion", "1.6.5.0", [report,]))  #337 (line in Coconut source)
    root = json.loads((tmp_path / "x.json").read_text("utf-8"))  #338 (line in Coconut source)
    assert root[2][0]["reportMeasured"][0][:4] == [  #339 (line in Coconut source)
        report.reportMeasured[0].measTime, 0.002, None, 1]  #340 (line in Coconut source)
    assert root[2][0]["reportKeys"] == measureKeys, TYPE_CHECKING or _coconut_assert_msg('root[2][0]["reportKeys"] == measureKeys', 'root[2][0]["reportKeys"]', root[2][0]["reportKeys"], 'measureKeys', measureKeys)  #342 (line in Coconut source)
    raw = str(tmp_path / "x.raw")  #343 (line in Coconut source)
    unIO(writeRecords(raw, [report, report]))  #344 (line in Coconut source)
    assert unIO(readRecords(Report, raw)) == Right([report, report])  #345 (line in Coconut source)
    (tmp_path / "x.raw").write_bytes(b"other")  #346 (line in Coconut source)
    assert unIO(readRecords(Report, raw)) == Left(  #347 (line in Coconut source)
        "unexpected header, expected criterion version: 1.6.5.0")  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #332 (line in Coconut source)


def test_report(tmp_path) -> None:  #352 (line in Coconut source)
    report = example("</script><b>&")  #353 (line in Coconut source)
    page = unIO(  #354 (line in Coconut source)
        (bind)(loadTemplate([str(tmp_path),], "default"), (_coconut_partial(formatReport, [report,]))))  #355 (line in Coconut source)
    assert (  #357 (line in Coconut source)
        "</script><b>" not in page  #358 (line in Coconut source)
        and "\\u003c/script\\u003e\\u003cb\\u003e\\u0026" in page)  #359 (line in Coconut source)
    data = page.partition('id="report-data">')[2].partition("</script>")[0]  #361 (line in Coconut source)
    assert json.loads(data)[0]["reportName"] == "</script><b>&"  #362 (line in Coconut source)
    (tmp_path / "mine.tpl").write_text(  #363 (line in Coconut source)
        "<{{#include}}" + str(tmp_path / "part") + "{{/include}}>{{{json}}}")  #364 (line in Coconut source)
    (tmp_path / "part").write_text("{{x}}part")  #366 (line in Coconut source)
    assert (  #367 (line in Coconut source)
        unIO((bind)(loadTemplate([str(tmp_path),], "mine"), (_coconut_partial(formatReport, []))))  #368 (line in Coconut source)
        == "<part>[]")  #369 (line in Coconut source)
    assert (  #371 (line in Coconut source)
        (isinstance)(  #373 (line in Coconut source)
        raised(lambda: unIO(loadTemplate([str(tmp_path),], "other"))),  #372 (line in Coconut source)
        TemplateNotFound))  #373 (line in Coconut source)
    assert tidyTails(KDE("time", [1, 2, 3, 4], [0, 5, 6, 0.01])) == KDE(  #375 (line in Coconut source)
        "time", [2, 3], [5, 6])  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #352 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _fastest(report: Report) -> float:  #380 (line in Coconut source)
    """The least time per iteration (a busy machine makes some take longer, which changes the mean)."""  #381 (line in Coconut source)
    return _coconut_tail_call_of(min)((m.measTime / m.measIters for m in report.reportMeasured))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fastest)  #380 (line in Coconut source)


def test_program(tmp_path, capsys) -> None:  #385 (line in Coconut source)
    cleaned = IORef(0)  #386 (line in Coconut source)
    benchmarks = [  #387 (line in Coconut source)
        bgroup("sums", [bench(str(n), nf(sum, range(n))) for n in (10, 1000)]),  #388 (line in Coconut source)
        envWithCleanup(  #389 (line in Coconut source)
            pure([3, 1, 2]),  #390 (line in Coconut source)
            lambda _: modifyIORef(cleaned, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))),  #391 (line in Coconut source)
            lambda xs: bench("sort", nf(sorted, xs)))]  #392 (line in Coconut source)

    def main(*args: str, config: Config=quick) -> str:  #396 (line in Coconut source)
        unIO(  #397 (line in Coconut source)
            withArgs(  #398 (line in Coconut source)
                list(args), withProgName("bench", defaultMainWith(config, benchmarks))))  #399 (line in Coconut source)
        return capsys.readouterr().out  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"str": lambda: str, "Config": lambda: Config})  #396 (line in Coconut source)


    assert main("--list") == "sort\nsums/10\nsums/1000\n"  #404 (line in Coconut source)
    files = {  #405 (line in Coconut source)
        name: str(tmp_path / name)  #406 (line in Coconut source)
        for name in ("a.html", "a.csv", "a.json", "a.xml", "a.raw")}  #407 (line in Coconut source)
    out = main(  #409 (line in Coconut source)
        "-v1",  #410 (line in Coconut source)
        "sums",  #411 (line in Coconut source)
        "--output",  #412 (line in Coconut source)
        files["a.html"],  #413 (line in Coconut source)
        "--csv",  #414 (line in Coconut source)
        files["a.csv"],  #415 (line in Coconut source)
        "--json",  #416 (line in Coconut source)
        files["a.json"],  #417 (line in Coconut source)
        "--junit", files["a.xml"], "--raw", files["a.raw"], "--regress", "cpuTime:iters")  #418 (line in Coconut source)
    assert [line.split()[0] for line in out.splitlines()[:8]] == [  #420 (line in Coconut source)
        "benchmarking",  #421 (line in Coconut source)
        "time",  #422 (line in Coconut source)
        line_start(out, 2),  #423 (line in Coconut source)
        "mean",  #424 (line in Coconut source)
        "std",  #425 (line in Coconut source)
        "cpuTime:",  #426 (line in Coconut source)
        "iters",  #427 (line in Coconut source)
        "y"]  #428 (line in Coconut source)
    assert unIO(readIORef(cleaned)) == 0  #430 (line in Coconut source)
    rows = (tmp_path / "a.csv").read_text("utf-8").splitlines()  #431 (line in Coconut source)
    assert (  #432 (line in Coconut source)
        rows[0] == "Name,Mean,MeanLB,MeanUB,Stddev,StddevLB,StddevUB"  #433 (line in Coconut source)
        and [row.split(",")[0] for row in rows[1:]] == ["sums/10", "sums/1000"])  #434 (line in Coconut source)
    _coconut_case_match_to_3 = unIO(readJSONReports(files["a.json"]))  #436 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #437 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #437 (line in Coconut source)
        _coconut_match_set_name_small = _coconut.unmatched  #437 (line in Coconut source)
        _coconut_match_set_name_large = _coconut.unmatched  #437 (line in Coconut source)
        small = _coconut.unmatched  #437 (line in Coconut source)
        large = _coconut.unmatched  #437 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #437 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #437 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #437 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3):  #437 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[2]  #437 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #437 (line in Coconut source)
                    _coconut_match_set_name_small = _coconut_match_temp_7[0]  #437 (line in Coconut source)
                    _coconut_match_set_name_large = _coconut_match_temp_7[1]  #437 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #437 (line in Coconut source)
    if _coconut_case_match_check_3:  #437 (line in Coconut source)
        small = _coconut_match_set_name_small  #437 (line in Coconut source)
        large = _coconut_match_set_name_large  #437 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #437 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, _, [small, large]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #437 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #437 (line in Coconut source)
        assert _fastest(small) < _fastest(large)  #438 (line in Coconut source)
        assert unIO(readRecords(Report, files["a.raw"])) == Right([small, large])  #439 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #440 (line in Coconut source)
        other = _coconut_case_match_to_3  #440 (line in Coconut source)
        assert False, other  #441 (line in Coconut source)
    assert '<testcase name="sums/10" time="0.000' in (tmp_path / "a.xml").read_text(  #442 (line in Coconut source)
        "utf-8")  #443 (line in Coconut source)
    assert "sums/1000" in (tmp_path / "a.html").read_text("utf-8")  #445 (line in Coconut source)
    # only running them:
    assert (  #447 (line in Coconut source)
        main("-n", "5", "-v1", "sort") == "benchmarking sort\n"  #448 (line in Coconut source)
        and unIO(readIORef(cleaned)) == 1)  #449 (line in Coconut source)
    failed = raised(lambda: main("nothing"))  #451 (line in Coconut source)
    assert (isinstance)(failed, SystemExit) and failed.code == 64  #452 (line in Coconut source)
    assert "none of the specified names matches" in capsys.readouterr().err  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_program)  #385 (line in Coconut source)


def line_start(out: str, i: int) -> str:  #456 (line in Coconut source)
    return out.splitlines()[i].split()[0]  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_start)  #456 (line in Coconut source)


def test_interactively(capsys) -> None:  #459 (line in Coconut source)
    report = unIO(benchmarkWith_(quick, whnf(abs, 1)))  #460 (line in Coconut source)
    assert (  #461 (line in Coconut source)
        report.reportName == "function"  #462 (line in Coconut source)
        and 0 < report.reportAnalysis.anMean.estPoint < 1e-3)  #463 (line in Coconut source)
    assert capsys.readouterr().out == ""  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interactively)  #459 (line in Coconut source)


def test_constant_responses() -> None:  #468 (line in Coconut source)
    # (an R² that isn't a number is still in the files)
    report = example()  #470 (line in Coconut source)
    fit = (either)(error, ident, unIO(withConfig(quick, runExceptT(  #471 (line in Coconut source)
        getGen_then(  #472 (line in Coconut source)
            lambda gen: regress(  #473 (line in Coconut source)
                gen,  #474 (line in Coconut source)
                ["iters",],  #475 (line in Coconut source)
                "cpuTime",  #476 (line in Coconut source)
                [m._replace(measCpuTime=0.0) for m in report.reportMeasured]))))))  #477 (line in Coconut source)
    assert (  #481 (line in Coconut source)
        fit.regRSquare.estPoint != fit.regRSquare.estPoint  #482 (line in Coconut source)
        and fit.regCoeffs["iters"].estPoint == 0)  #483 (line in Coconut source)
    decoded = eitherDecode(  #485 (line in Coconut source)
        Report,  #486 (line in Coconut source)
        encode(  #487 (line in Coconut source)
            report._replace(  #488 (line in Coconut source)
                reportAnalysis=report.reportAnalysis._replace(anRegress=[fit,]))))  #489 (line in Coconut source)
    assert (isinstance)(decoded, Right) and b'"regRSquare":{"estPoint":null' in encode(fit)  #493 (line in Coconut source)
    assert encode([float("inf"), -float("inf")]) == b'["+inf","-inf"]'  #494 (line in Coconut source)
    assert eitherDecode(list[float], b'["+inf","-inf",1]') == Right(  #495 (line in Coconut source)
        [float("inf"), -float("inf"), 1])  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constant_responses)  #468 (line in Coconut source)
