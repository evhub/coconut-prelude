#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c13da36

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Criterion/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Internal: running benchmarks.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from xml.sax.saxutils import escape as _escape  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import writeFile  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #12 (line in Coconut source)
from prelude.Control.Exception import evaluate  #13 (line in Coconut source)
from prelude.Control.Monad import foldM  #14 (line in Coconut source)
from prelude.Control.Monad import forM_  #14 (line in Coconut source)
from prelude.Control.Monad import mapM_  #14 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_ as finallyM  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #16 (line in Coconut source)
from prelude.Criterion.Analysis import analyseSample  #17 (line in Coconut source)
from prelude.Criterion.Analysis import noteOutliers  #17 (line in Coconut source)
from prelude.Criterion.IO import writeJSONReports  #18 (line in Coconut source)
from prelude.Criterion.IO import writeRecords  #18 (line in Coconut source)
from prelude.Criterion.IO.Printf import note  #19 (line in Coconut source)
from prelude.Criterion.IO.Printf import printError  #19 (line in Coconut source)
from prelude.Criterion.IO.Printf import prolix  #19 (line in Coconut source)
from prelude.Criterion.IO.Printf import writeCsv  #19 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmark  #20 (line in Coconut source)
from prelude.Criterion.Measurement import runBenchmarkable_  #20 (line in Coconut source)
from prelude.Criterion.Measurement import secs  #20 (line in Coconut source)
from prelude.Criterion.Monad import Criterion  #21 (line in Coconut source)
from prelude.Criterion.Monad import getConfig  #21 (line in Coconut source)
from prelude.Criterion.Measurement.Types import fakeEnvironment  #22 (line in Coconut source)
from prelude.Criterion.Report import report  #23 (line in Coconut source)
from prelude.Criterion.Types import Bench  #24 (line in Coconut source)
from prelude.Criterion.Types import BenchGroup  #24 (line in Coconut source)
from prelude.Criterion.Types import Benchmark  #24 (line in Coconut source)
from prelude.Criterion.Types import Benchmarkable  #24 (line in Coconut source)
from prelude.Criterion.Types import Config  #24 (line in Coconut source)
from prelude.Criterion.Types import DataRecord  #24 (line in Coconut source)
from prelude.Criterion.Types import Environment  #24 (line in Coconut source)
from prelude.Criterion.Types import Estimated  #24 (line in Coconut source)
from prelude.Criterion.Types import Measured  #24 (line in Coconut source)
from prelude.Criterion.Types import Measurement  #24 (line in Coconut source)
from prelude.Criterion.Types import Moderate  #24 (line in Coconut source)
from prelude.Criterion.Types import OutlierEffect  #24 (line in Coconut source)
from prelude.Criterion.Types import Quiet  #24 (line in Coconut source)
from prelude.Criterion.Types import Report  #24 (line in Coconut source)
from prelude.Criterion.Types import Severe  #24 (line in Coconut source)
from prelude.Criterion.Types import Slight  #24 (line in Coconut source)
from prelude.Criterion.Types import Unaffected  #24 (line in Coconut source)
from prelude.Criterion.Types import Verbose  #24 (line in Coconut source)
from prelude.Criterion.Types import addPrefix  #24 (line in Coconut source)
from prelude.Criterion.Types import benchNames  #24 (line in Coconut source)
from prelude.Statistics.Types import cl95  #46 (line in Coconut source)
from prelude.Statistics.Types import confidenceInterval  #46 (line in Coconut source)
from prelude.Statistics.Types import confidenceLevel  #46 (line in Coconut source)


@do  #49 (line in Coconut source)
@_coconut_lazy_annotated  #50 (line in Coconut source)
async def _measure(bm: Benchmarkable) -> Criterion[_coconut.typing.Sequence[Measured]]:  #50 (line in Coconut source)
    config = await getConfig  #51 (line in Coconut source)
    measured, taken = await liftIO(runBenchmark(bm, config.timeLimit))  #52 (line in Coconut source)
    await when(  #53 (line in Coconut source)
        taken > config.timeLimit * 1.25, prolix("measurement took %s\n", secs(taken)))  #54 (line in Coconut source)
    return pure(measured)  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def runOne(number: int, name: str, bm: Benchmarkable) -> Criterion[DataRecord]:  #59 (line in Coconut source)
    """
    runOne :: Int -> String -> Benchmarkable -> Criterion DataRecord
    -- only measures it
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda measured: Measurement(number, name, list(measured)), _measure(bm))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOne)  #59 (line in Coconut source)


@do  #67 (line in Coconut source)
@_coconut_lazy_annotated  #68 (line in Coconut source)
async def _analyse(  #68 (line in Coconut source)
    number: int,  #69 (line in Coconut source)
    name: str,  #70 (line in Coconut source)
    measured: _coconut.typing.Sequence[Measured]  #71 (line in Coconut source)
    ) -> Criterion[Maybe[Report]]:  #72 (line in Coconut source)
    """Says what was found, or what's wrong."""  #73 (line in Coconut source)
    config = await getConfig  #74 (line in Coconut source)
    await prolix("analysing with %d resamples\n", config.resamples)  #75 (line in Coconut source)
    result: Either[str, Report] = await runExceptT(analyseSample(number, name, measured))  #76 (line in Coconut source)
    _coconut_case_match_to_0 = result  #77 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #78 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #78 (line in Coconut source)
        err = _coconut.unmatched  #78 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #78 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #78 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #78 (line in Coconut source)
            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
    if _coconut_case_match_check_0:  #78 (line in Coconut source)
        err = _coconut_match_set_name_err  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
        await liftIO(printError("*** Error: %s\n", err))  #79 (line in Coconut source)
        return pure(Nothing())  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #81 (line in Coconut source)
            found = _coconut.unmatched  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #81 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_0:  #81 (line in Coconut source)
            found = _coconut_match_set_name_found  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            await _describe(config, found)  #82 (line in Coconut source)
            return pure(Just(found))  #83 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #77 (line in Coconut source)
                _coconut.match_already_handled()  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #77 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #77 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #77 (line in Coconut source)


@do  #86 (line in Coconut source)
@_coconut_lazy_annotated  #87 (line in Coconut source)
async def _describe(config: Config, found: Report) -> Criterion[Unit]:  #87 (line in Coconut source)
    analysis = found.reportAnalysis  #88 (line in Coconut source)
    first, *others = analysis.anRegress  #89 (line in Coconut source)
    await note(  #90 (line in Coconut source)
        "%s%s",  #91 (line in Coconut source)
        _estimate(secs, "time", first.regCoeffs["iters"]),  #92 (line in Coconut source)
        _estimate(_r2, "", first.regRSquare))  #93 (line in Coconut source)
    await note(  #95 (line in Coconut source)
        "%s%s",  #96 (line in Coconut source)
        _estimate(secs, "mean", analysis.anMean),  #97 (line in Coconut source)
        _estimate(secs, "std dev", analysis.anStdDev))  #98 (line in Coconut source)
    await forM_(others, lambda regression: note("%s%s", (  #100 (line in Coconut source)
        _estimate(_r2, regression.regResponder + ":", regression.regRSquare))  #101 (line in Coconut source)
        , "".join([_estimate((_coconut_complex_partial(format, {1: ".3g"}, 2, ())), "  " + name, x) for name, x in sorted(regression.regCoeffs.items())])))  #102 (line in Coconut source)
    await writeCsv((  #103 (line in Coconut source)
        found.reportName, analysis.anMean.estPoint, *confidenceInterval(analysis.anMean),  #104 (line in Coconut source)
        analysis.anStdDev.estPoint, *confidenceInterval(analysis.anStdDev)))  #105 (line in Coconut source)
    is_verbose = config.verbosity == Verbose()  #107 (line in Coconut source)
    await when(is_verbose, noteOutliers(found.reportOutliers))  #108 (line in Coconut source)
    variance = analysis.anOutlierVar  #109 (line in Coconut source)
    await when(is_verbose or (variance.ovEffect > Slight() and config.verbosity > Quiet()), note(  #110 (line in Coconut source)
        "variance introduced by outliers: %d%% (%s)\n",  #111 (line in Coconut source)
        round(variance.ovFraction * 100),  #112 (line in Coconut source)
        _inflated(variance.ovEffect)))  #113 (line in Coconut source)
    return note("\n")  #115 (line in Coconut source)



def _r2(x: float) -> str:  #118 (line in Coconut source)
    return f"{x:.3f} R²"  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_r2)  #118 (line in Coconut source)


def _estimate(shown: _coconut.typing.Callable[[float], str], name: str, e: Estimated) -> str:  #121 (line in Coconut source)
    """A line of the output."""  #122 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = confidenceInterval(e)  #124 (line in Coconut source)
    _coconut_where_cl_0 = e.estError.confIntCL  #125 (line in Coconut source)
    _coconut_where_level_0 = "" if _coconut_where_cl_0 == cl95 else f", ci {confidenceLevel(_coconut_where_cl_0):.3f}"  #126 (line in Coconut source)


    return f"{name:20} {shown(e.estPoint):10} ({shown(_coconut_where_low_0)} .. {shown(_coconut_where_high_0)}{_coconut_where_level_0})\n"  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimate)  #121 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _inflated(effect: OutlierEffect) -> str:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(effect, _coconut.unhandled_data_type(Unaffected, 0)[0] or Unaffected) or _coconut.isinstance(effect, _coconut.unhandled_data_type(Slight, 0)[0] or Slight) or _coconut.isinstance(effect, _coconut.unhandled_data_type(Moderate, 0)[0] or Moderate) or _coconut.isinstance(effect, _coconut.unhandled_data_type(Severe, 0)[0] or Severe):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(effect)  #129 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Unaffected, 'Unaffected', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Slight, 'Slight', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Moderate, 'Moderate', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Severe, 'Severe', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Unaffected, _coconut.typing.cast(Unaffected, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_0):  #131 (line in Coconut source)
            return "unaffected"  #131 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Slight, _coconut.typing.cast(Slight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_1):  #132 (line in Coconut source)
            return "slightly inflated"  #132 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Moderate, _coconut.typing.cast(Moderate, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_2):  #133 (line in Coconut source)
            return "moderately inflated"  #133 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Severe, _coconut.typing.cast(Severe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(effect, _coconut_case_instance_3):  #134 (line in Coconut source)
            return "severely inflated"  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('1 effect', {"effect": 'OutlierEffect', "return": 'str'})  #129 (line in Coconut source)
    def _inflated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Unaffected if TYPE_CHECKING or _coconut_type(Unaffected) is _coconut_type else _coconut_checkable(Unaffected)):  #131 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Unaffected, 'Unaffected', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Unaffected, 'Unaffected', 0, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)

                return "unaffected"  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Slight if TYPE_CHECKING or _coconut_type(Slight) is _coconut_type else _coconut_checkable(Slight)):  #132 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Slight, 'Slight', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #132 (line in Coconut source)
                        _coconut_match_check_0 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Slight, 'Slight', 0, ())  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)

                return "slightly inflated"  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Moderate if TYPE_CHECKING or _coconut_type(Moderate) is _coconut_type else _coconut_checkable(Moderate)):  #133 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Moderate, 'Moderate', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #133 (line in Coconut source)
                        _coconut_match_check_0 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Moderate, 'Moderate', 0, ())  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)

                return "moderately inflated"  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Severe if TYPE_CHECKING or _coconut_type(Severe) is _coconut_type else _coconut_checkable(Severe)):  #134 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Severe, 'Severe', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #134 (line in Coconut source)
                        _coconut_match_check_0 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Severe, 'Severe', 0, ())  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)

                return "severely inflated"  #134 (line in Coconut source)



        if not _coconut_match_check_0:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inflated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #129 (line in Coconut source)




@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def runAndAnalyseOne(  #138 (line in Coconut source)
    number: int,  #139 (line in Coconut source)
    name: str,  #140 (line in Coconut source)
    bm: Benchmarkable  #141 (line in Coconut source)
    ) -> Criterion[Maybe[Report]]:  #142 (line in Coconut source)
    """
    runAndAnalyseOne :: Int -> String -> Benchmarkable -> Criterion DataRecord
    -- Nothing if there was something wrong, which has been printed
    """  #146 (line in Coconut source)
    measured = await _measure(bm)  #147 (line in Coconut source)
    return _analyse(number, name, measured)  #148 (line in Coconut source)



@do  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
async def runAndAnalyse(select: _coconut.typing.Callable[[str], bool], benchmark: Benchmark) -> Criterion[Unit]:  #152 (line in Coconut source)
    """
    runAndAnalyse :: (String -> Bool) -> Benchmark -> Criterion ()
    -- the benchmarks whose names are selected, one after another, and then
    --  the files that the configuration asks for
    """  #157 (line in Coconut source)

    @do  #159 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "Report": lambda: not TYPE_CHECKING and  #160 (line in Coconut source)
        Report, "str": lambda: not TYPE_CHECKING and  #161 (line in Coconut source)
        str, "Benchmarkable": lambda: not TYPE_CHECKING and  #162 (line in Coconut source)
        Benchmarkable, "Criterion": lambda: not TYPE_CHECKING and  #163 (line in Coconut source)
        Criterion})  #164 (line in Coconut source)
    async def run(  #160 (line in Coconut source)
        reports: _coconut.typing.Sequence[Report],  #161 (line in Coconut source)
        name: str,  #162 (line in Coconut source)
        bm: Benchmarkable  #163 (line in Coconut source)
        ) -> Criterion[_coconut.typing.Sequence[Report]]:  #164 (line in Coconut source)
        await note("benchmarking %s\n", name)  #165 (line in Coconut source)
        found = await runAndAnalyseOne(len(reports), name, bm)  #166 (line in Coconut source)
        return pure((*reports, *found))  #167 (line in Coconut source)


    reports = await _for_each(select, run, (), "", benchmark)  #169 (line in Coconut source)
    config = await getConfig  #170 (line in Coconut source)
    await liftIO(mapM_(lambda write: write, [  #171 (line in Coconut source)
        write(path) for write, file in [  #172 (line in Coconut source)
            (_coconut_complex_partial(writeRecords, {1: reports}, 2, ()), config.rawDataFile),  #173 (line in Coconut source)
            (_coconut_complex_partial(writeJSONReports, {1: reports}, 2, ()), config.jsonFile),  #174 (line in Coconut source)
            (_coconut_complex_partial(writeFile, {1: _junit(reports)}, 2, ()), config.junitFile)  #175 (line in Coconut source)
        ] for path in file]))  #176 (line in Coconut source)
    return report(reports)  #178 (line in Coconut source)



@_coconut_tco  #181 (line in Coconut source)
def runFixedIters(  #181 (line in Coconut source)
    iters: int,  #182 (line in Coconut source)
    select: _coconut.typing.Callable[[str], bool],  #183 (line in Coconut source)
    benchmark: Benchmark  #184 (line in Coconut source)
    ) -> Criterion[Unit]:  #185 (line in Coconut source)
    """
    runFixedIters :: Int64 -> (String -> Bool) -> Benchmark -> Criterion ()
    -- does each a number of times, without measuring it
    """  #189 (line in Coconut source)

    @do  #191 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Unit": lambda: not TYPE_CHECKING and Unit, "str": lambda: not TYPE_CHECKING and str, "Benchmarkable": lambda: not TYPE_CHECKING and Benchmarkable, "Criterion": lambda: not TYPE_CHECKING and Criterion})  #192 (line in Coconut source)
    async def run(_done: Unit, name: str, bm: Benchmarkable) -> Criterion[Unit]:  #192 (line in Coconut source)
        await note("benchmarking %s\n", name)  #193 (line in Coconut source)
        return liftIO(runBenchmarkable_(bm, iters))  #194 (line in Coconut source)


    return _coconut_tail_call_of(_for_each)(select, run, (), "", benchmark)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFixedIters)  #181 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '_coconut.typing.Callable[[T.Any, str, Benchmarkable], Criterion[T.Any]]')  # type: _coconut.typing.TypeAlias  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '_coconut.typing.Callable[[T.Any, str, Benchmarkable], Criterion[T.Any]]', _coconut.globals())  #199 (line in Coconut source)



if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _for_each(select: _coconut.typing.Callable[[str], bool], step: _Step, so_far: T.Any, prefix: str, benchmark: Benchmark) -> Criterion[T.Any]:  #202 (line in Coconut source)
        """Folds over the benchmarks that are selected, making the environments of those that need one."""  #202 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #202 (line in Coconut source)
            if _coconut.isinstance(benchmark, _coconut.unhandled_data_type(Bench, 2)[0] or Bench) or _coconut.isinstance(benchmark, _coconut.unhandled_data_type(BenchGroup, 2)[0] or BenchGroup) or _coconut.isinstance(benchmark, _coconut.unhandled_data_type(Environment, 3)[0] or Environment):  #202 (line in Coconut source)
                pass  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut.match_must_be_total(benchmark)  #202 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Bench, 'Bench', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BenchGroup, 'BenchGroup', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Environment, 'Environment', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        if _coconut.isinstance(benchmark, Bench):  #211 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Bench)(benchmark))[0]  #211 (line in Coconut source)
            run = _coconut.data_fields_tuple(_coconut.fields_of(Bench)(benchmark))[1]  #211 (line in Coconut source)
            return (step(so_far, addPrefix(prefix, _coconut_case_name_0), run)  #212 (line in Coconut source)
                if select(addPrefix(prefix, _coconut_case_name_0))  #213 (line in Coconut source)
                else pure(so_far))  #214 (line in Coconut source)
        if _coconut.isinstance(benchmark, BenchGroup):  #216 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(BenchGroup)(benchmark))[0]  #216 (line in Coconut source)
            benchmarks = _coconut.data_fields_tuple(_coconut.fields_of(BenchGroup)(benchmark))[1]  #216 (line in Coconut source)
            return foldM(  #217 (line in Coconut source)
                lambda done, b: _for_each(select, step, done, addPrefix(prefix, _coconut_case_name_1), b),  #218 (line in Coconut source)
                so_far,  #219 (line in Coconut source)
                benchmarks)  #220 (line in Coconut source)
        if _coconut.isinstance(benchmark, Environment):  #222 (line in Coconut source)
            setup = _coconut.data_fields_tuple(_coconut.fields_of(Environment)(benchmark))[0]  #222 (line in Coconut source)
            cleanup = _coconut.data_fields_tuple(_coconut.fields_of(Environment)(benchmark))[1]  #222 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(Environment)(benchmark))[2]  #222 (line in Coconut source)
            return _in_environment(setup, cleanup, lambda x: _for_each(select, step, so_far, prefix, func(x))) if any(  #223 (line in Coconut source)
                (select(addPrefix(prefix, name)) for name in benchNames(func(fakeEnvironment)))  #224 (line in Coconut source)
                ) else pure(so_far)  #225 (line in Coconut source)


        raise _coconut.NotImplementedError  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('5 select, step, so_far, prefix, benchmark', {"select": '_coconut.typing.Callable[[str], bool]', "step": '_Step', "so_far": 'T.Any', "prefix": 'str', "benchmark": 'Benchmark', "return": 'Criterion[T.Any]'})  #202 (line in Coconut source)
    def _for_each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)
        """Folds over the benchmarks that are selected, making the environments of those that need one."""  #202 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("select" not in _coconut_match_kwargs) and ("step" not in _coconut_match_kwargs) and ("so_far" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_select = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[1]  #211 (line in Coconut source)
                _coconut_match_set_name_so_far = _coconut_match_args[2]  #211 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[3]  #211 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bench if TYPE_CHECKING or _coconut_type(Bench) is _coconut_type else _coconut_checkable(Bench)):  #211 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Bench, 'Bench', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_11[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_1 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #211 (line in Coconut source)
                        _coconut_match_check_1 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Bench, 'Bench', 2, ())  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                select = _coconut_match_set_name_select  #211 (line in Coconut source)
                step = _coconut_match_set_name_step  #211 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #211 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)
                run = _coconut_match_set_name_run  #211 (line in Coconut source)

                if select(addPrefix(prefix, name)):  #213 (line in Coconut source)
                    return _coconut_tail_call_of(step)(so_far, addPrefix(prefix, name), run)  #212 (line in Coconut source)
                return _coconut_tail_call_of(pure)(so_far)  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("select" not in _coconut_match_kwargs) and ("step" not in _coconut_match_kwargs) and ("so_far" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_select = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_set_name_so_far = _coconut_match_args[2]  #216 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[3]  #216 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[4]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, BenchGroup if TYPE_CHECKING or _coconut_type(BenchGroup) is _coconut_type else _coconut_checkable(BenchGroup)):  #216 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BenchGroup, 'BenchGroup', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #216 (line in Coconut source)
                        _coconut_match_set_name_benchmarks = _coconut_match_temp_13[1]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_1 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #216 (line in Coconut source)
                        _coconut_match_check_1 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, BenchGroup, 'BenchGroup', 2, ())  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                select = _coconut_match_set_name_select  #216 (line in Coconut source)
                step = _coconut_match_set_name_step  #216 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #216 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #216 (line in Coconut source)
                name = _coconut_match_set_name_name  #216 (line in Coconut source)
                benchmarks = _coconut_match_set_name_benchmarks  #216 (line in Coconut source)

                return _coconut_tail_call_of(foldM)(  #217 (line in Coconut source)
                    lambda done, b: _for_each(select, step, done, addPrefix(prefix, name), b),  #218 (line in Coconut source)
                    so_far,  #219 (line in Coconut source)
                    benchmarks)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("select" not in _coconut_match_kwargs) and ("step" not in _coconut_match_kwargs) and ("so_far" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                _coconut_match_set_name_select = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[1]  #222 (line in Coconut source)
                _coconut_match_set_name_so_far = _coconut_match_args[2]  #222 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[3]  #222 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[4]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Environment if TYPE_CHECKING or _coconut_type(Environment) is _coconut_type else _coconut_checkable(Environment)):  #222 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Environment, 'Environment', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_setup = _coconut_match_temp_15[0]  #222 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_15[1]  #222 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15[2]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #222 (line in Coconut source)
                        _coconut_match_check_1 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Environment, 'Environment', 3, ())  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                select = _coconut_match_set_name_select  #222 (line in Coconut source)
                step = _coconut_match_set_name_step  #222 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #222 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #222 (line in Coconut source)
                setup = _coconut_match_set_name_setup  #222 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #222 (line in Coconut source)
                func = _coconut_match_set_name_func  #222 (line in Coconut source)

                if any(  #223 (line in Coconut source)
                    (select(addPrefix(prefix, name)) for name in benchNames(func(fakeEnvironment)))):  #224 (line in Coconut source)
                    return _coconut_tail_call_of(_in_environment)(setup, cleanup, lambda x: _for_each(select, step, so_far, prefix, func(x)))  #223 (line in Coconut source)
                return _coconut_tail_call_of(pure)(so_far)  #225 (line in Coconut source)



        if not _coconut_match_check_1:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_each', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #202 (line in Coconut source)




@do  #228 (line in Coconut source)
@_coconut_lazy_annotated  #229 (line in Coconut source)
async def _in_environment(  #229 (line in Coconut source)
    setup: IO[T.Any],  #230 (line in Coconut source)
    cleanup: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #231 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], Criterion[T.Any]]  #232 (line in Coconut source)
    ) -> Criterion[T.Any]:  #233 (line in Coconut source)
    environment = await liftIO(setup)  #234 (line in Coconut source)
    await liftIO(evaluate(rnf(environment)))  #235 (line in Coconut source)
    return finallyM(use(environment), liftIO(cleanup(environment)))  #236 (line in Coconut source)



def _junit(reports: _coconut.typing.Sequence[Report]) -> str:  #239 (line in Coconut source)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'  #240 (line in Coconut source)
        + f'<testsuite name="Criterion benchmarks" tests="{len(reports)}">\n'  #241 (line in Coconut source)
        + "".join(  #242 (line in Coconut source)
            [f'  <testcase name="{_escape(r.reportName, _quotes)}" time="{r.reportAnalysis.anMean.estPoint:f}" />\n'  #243 (line in Coconut source)
            for r in reports])  #244 (line in Coconut source)
        + "</testsuite>\n")  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_junit)  #239 (line in Coconut source)


_quotes = {'"': "&quot;", "'": "&apos;"}  #250 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "runOne",  #254 (line in Coconut source)
    "runAndAnalyseOne",  #255 (line in Coconut source)
    "runAndAnalyse",  #256 (line in Coconut source)
    "runFixedIters"]  #257 (line in Coconut source)
