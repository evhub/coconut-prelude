#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77285235

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_prometheus.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prometheus-client, wai-middleware-prometheus, and wai-rate-limit."""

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



import os  #3 (line in Coconut source)
import random  #4 (line in Coconut source)
import re  #5 (line in Coconut source)
import threading  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import put  #17 (line in Coconut source)
from prelude.Data.Default import def_  #18 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #21 (line in Coconut source)
from prelude.Network.Wai import Application  #22 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #22 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #22 (line in Coconut source)
from prelude.Network.Wai import responseRaw  #22 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import PrometheusSettings  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import ignoreRawResponses  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import instrumentHandlerValue  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import instrumentHandlerValueWithFilter  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import instrumentIO  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import metricsApp  #23 (line in Coconut source)
from prelude.Network.Wai.Middleware.Prometheus import prometheus  #23 (line in Coconut source)
from prelude.Network.Wai.RateLimit import fixedWindow  #32 (line in Coconut source)
from prelude.Network.Wai.RateLimit import memoryBackendWith  #32 (line in Coconut source)
from prelude.Network.Wai.RateLimit import rateLimiting  #32 (line in Coconut source)
from prelude.Network.Wai.RateLimit import slidingWindow  #32 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #35 (line in Coconut source)
from prelude.Network.Wai.Test import request  #35 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #35 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Prometheus")  # NOQA (every name)  #36 (line in Coconut source)
from prelude.Prometheus import *  # NOQA (every name)  #36 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #36 (line in Coconut source)
from prelude.Prometheus.Registry import _globalRegistry  #37 (line in Coconut source)
from prelude.Prometheus.Metric.Histogram import emptyCounts  #38 (line in Coconut source)
from prelude.Prometheus.Metric.Histogram import insert  #38 (line in Coconut source)
from prelude.Prometheus.Metric.Proc import procMetrics  #39 (line in Coconut source)
from prelude.Prometheus.Metric.Python import pythonMetrics  #40 (line in Coconut source)
from prelude.tests.helpers import raised  #41 (line in Coconut source)


@pytest.fixture(autouse=True)  #44 (line in Coconut source)
@_coconut_lazy_annotated  #45 (line in Coconut source)
def registry() -> T.Any:  #45 (line in Coconut source)
    """Starts without any metrics, and gives what was registered before, which has the middleware's."""  #46 (line in Coconut source)
    before = unIO(readTVarIO(_globalRegistry))  #47 (line in Coconut source)
    unIO(unregisterAll)  #48 (line in Coconut source)
    yield before  #49 (line in Coconut source)
    unIO(atomically(writeTVar(_globalRegistry, before)))  #50 (line in Coconut source)



@pytest.fixture  #53 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
def with_middleware(registry) -> None:  #54 (line in Coconut source)
    unIO(atomically(writeTVar(_globalRegistry, registry)))  #55 (line in Coconut source)



@_coconut_tco  #58 (line in Coconut source)
def _exported() -> str:  #58 (line in Coconut source)
    return _coconut_tail_call_of(unIO(exportMetricsAsText).decode)()  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exported)  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _info(name: str) -> Info:  #61 (line in Coconut source)
    return _coconut_tail_call_of(Info)(name, "help")  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info)  #61 (line in Coconut source)


def test_counters() -> None:  #64 (line in Coconut source)
    c = unsafeRegister(counter(Info("requests", "How many\nrequests \\ there were")))  #65 (line in Coconut source)
    unIO(incCounter(c))  #66 (line in Coconut source)

    @do  #68 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bool": lambda: not TYPE_CHECKING and bool})  #69 (line in Coconut source)
    async def more() -> IO[(_coconut.typing.Tuple[bool, bool])]:  #69 (line in Coconut source)
        await incCounter(c)  #70 (line in Coconut source)
        added = await addCounter(c, 2.5)  #71 (line in Coconut source)
        not_added = await addCounter(c, -1)  #72 (line in Coconut source)
        return pure((added, not_added))  #73 (line in Coconut source)


    assert unIO(more()) == (True, False)  #75 (line in Coconut source)
    assert unIO(getCounter(c)) == 4.5  #76 (line in Coconut source)
    assert "negative" in str(raised(lambda: unsafeAddCounter(c, -1)))  #77 (line in Coconut source)
    assert _exported() == """\
# HELP requests How many\\nrequests \\\\ there were
# TYPE requests counter
requests 4.5
"""  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_counters)  #64 (line in Coconut source)


def test_exceptions_and_durations() -> None:  #85 (line in Coconut source)
    failures = unsafeRegister(counter(_info("failures")))  #86 (line in Coconut source)
    assert (  #87 (line in Coconut source)
        (isinstance)(  #89 (line in Coconut source)
        raised(lambda: unIO(countExceptions(failures, throwIO(KeyError("a"))))),  #88 (line in Coconut source)
        KeyError))  #89 (line in Coconut source)
    assert unIO(countExceptions(failures, IO.__pure__(1))) == 1  #91 (line in Coconut source)
    assert unIO(getCounter(failures)) == 1  #92 (line in Coconut source)
    g = unsafeRegister(gauge(_info("seconds")))  #93 (line in Coconut source)
    assert unIO(setGaugeToDuration(g, IO.__pure__("done"))) == "done"  #94 (line in Coconut source)
    assert 0 < unIO(getGauge(g)) < 1  #95 (line in Coconut source)
    assert unIO(addDurationToCounter(failures, IO.__pure__("done"))) == "done"  #96 (line in Coconut source)
    assert 1 < unIO(getCounter(failures)) < 2  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_and_durations)  #85 (line in Coconut source)


def test_gauges() -> None:  #100 (line in Coconut source)
    g = unsafeRegister(gauge(_info("temperature")))  #101 (line in Coconut source)

    @do  #103 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "float": lambda: not TYPE_CHECKING and float})  #104 (line in Coconut source)
    async def change() -> IO[float]:  #104 (line in Coconut source)
        await setGauge(g, 20)  #105 (line in Coconut source)
        await incGauge(g)  #106 (line in Coconut source)
        await decGauge(g)  #107 (line in Coconut source)
        await decGauge(g)  #108 (line in Coconut source)
        await addGauge(g, 0.5)  #109 (line in Coconut source)
        await subGauge(g, 10)  #110 (line in Coconut source)
        return getGauge(g)  #111 (line in Coconut source)


    assert unIO(change()) == 9.5  #113 (line in Coconut source)
    assert _exported().endswith("# TYPE temperature gauge\ntemperature 9.5\n")  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gauges)  #100 (line in Coconut source)


@pytest.mark.parametrize("name, message", [  #117 (line in Coconut source)
    ("", "Empty metric names"),  #118 (line in Coconut source)
    ("__a", "cannot start with '__'"),  #119 (line in Coconut source)
    ("1a", "invalid characters"),  #120 (line in Coconut source)
    ("a-b", "invalid characters"),  #121 (line in Coconut source)
    ("a\n", "invalid characters")])  #122 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
def test_names(name: str, message: str) -> None:  #124 (line in Coconut source)
    makers = [  #125 (line in Coconut source)
        counter, gauge, _coconut_complex_partial(summary, {1: defaultQuantiles}, 2, ()), _coconut_complex_partial(histogram, {1: defaultBuckets}, 2, ())]  #126 (line in Coconut source)
    assert all((message in str(raised(lambda: make(_info(name)))) for make in makers))  #128 (line in Coconut source)



def test_histograms() -> None:  #131 (line in Coconut source)
    h = unsafeRegister(histogram(_info("sizes"), [1, 2.5, 5]))  #132 (line in Coconut source)

    @do  #134 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #135 (line in Coconut source)
    async def several() -> IO[Unit]:  #135 (line in Coconut source)
        await observe(h, 1)  #136 (line in Coconut source)
        await observe(h, 1.5)  #137 (line in Coconut source)
        await observe(h, 2)  #138 (line in Coconut source)
        await observe(h, 100)  #139 (line in Coconut source)
        return pure(())  #140 (line in Coconut source)


    unIO(several())  #142 (line in Coconut source)
    assert unIO(getHistogram(h)) == {1.0: 1, 2.5: 2, 5.0: 0}  #143 (line in Coconut source)
    assert _exported() == """\
# HELP sizes help
# TYPE sizes histogram
sizes_bucket{le="1.0"} 1
sizes_bucket{le="2.5"} 3
sizes_bucket{le="5.0"} 3
sizes_bucket{le="+Inf"} 4
sizes_sum 104.5
sizes_count 4
"""  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histograms)  #131 (line in Coconut source)


def test_buckets() -> None:  #156 (line in Coconut source)
    assert linearBuckets(1, 2, 3) == [1, 3, 5]  #157 (line in Coconut source)
    assert exponentialBuckets(1, 2, 4) == [1, 2, 4, 8]  #158 (line in Coconut source)
    assert [*defaultBuckets,] == sorted(defaultBuckets)  #159 (line in Coconut source)
    assert all((raised(make) is not None for make in [  #160 (line in Coconut source)
        lambda: linearBuckets(1, 1, 0),  #161 (line in Coconut source)
        lambda: exponentialBuckets(1, 2, 0),  #162 (line in Coconut source)
        lambda: exponentialBuckets(1, 1, 2),  #163 (line in Coconut source)
        lambda: exponentialBuckets(0, 2, 2),  #164 (line in Coconut source)
        lambda: histogram(_info("a"), [1, 1])]))  #165 (line in Coconut source)
    assert insert(3, emptyCounts([1, 4])).histCountsPerBucket == {1.0: 0, 4.0: 1}  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_buckets)  #156 (line in Coconut source)


@pytest.mark.parametrize("order", ["shuffled", "up", "down", "same"])  #170 (line in Coconut source)
@pytest.mark.parametrize("n", [1, 5, 255, 256, 300, 20000])  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def test_summaries(order: str, n: int) -> None:  #172 (line in Coconut source)
    values = {  #173 (line in Coconut source)
        "shuffled": lambda: random.Random(1).sample(range(n), n),  #174 (line in Coconut source)
        "up": lambda: [*range(n),],  #175 (line in Coconut source)
        "down": lambda: [*range(n),][::-1],  #176 (line in Coconut source)
        "same": lambda: [7,] * n  #177 (line in Coconut source)
        }[order]()  #178 (line in Coconut source)
    s = unIO(summary(_info("latency"), defaultQuantiles).construct)[0]  #179 (line in Coconut source)
    consume(map(lambda x: unIO(observe(s, x)), values))  #180 (line in Coconut source)
    ranked = sorted(values)  #181 (line in Coconut source)
    # each estimate is a value whose rank is close enough
    assert all(  #183 (line in Coconut source)
        (ranked[max(0, int((q - eps) * n) - 1)] <= value <= ranked[  #184 (line in Coconut source)
            min(n - 1, int((q + eps) * n) + 1)]  #185 (line in Coconut source)
        for (q, value), (_, eps) in zip(unIO(getSummary(s)), defaultQuantiles)))  #187 (line in Coconut source)
    # and not many of them are kept
    assert len(unIO(readIORef(s.summaryState)).items) < 400  #190 (line in Coconut source)



def test_summary_export() -> None:  #193 (line in Coconut source)
    s = unsafeRegister(summary(_info("latency"), [(0.5, 0.05), (0.99, 0.001)]))  #194 (line in Coconut source)
    assert 'latency{quantile="0.5"} NaN\n' in _exported()  #195 (line in Coconut source)
    consume(map(lambda x: unIO(observe(s, x)), range(1, 101)))  #196 (line in Coconut source)
    assert _exported() == """\
# HELP latency help
# TYPE latency summary
latency{quantile="0.5"} 50.0
latency{quantile="0.99"} 99.0
latency_sum 5050.0
latency_count 100
"""  #204 (line in Coconut source)
    assert raised(lambda: summary(_info("a"), [(1.5, 0.1),])) is not None  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_summary_export)  #193 (line in Coconut source)


def test_vectors() -> None:  #208 (line in Coconut source)
    v = unsafeRegister(vector(("method", "path"), counter(_info("requests"))))  #209 (line in Coconut source)
    assert _exported() == ""  #210 (line in Coconut source)

    @do  #212 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "float": lambda: not TYPE_CHECKING and float})  #213 (line in Coconut source)
    async def several() -> IO[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, float])]]:  #213 (line in Coconut source)
        await withLabel(v, ("POST", "/é"), incCounter)  #214 (line in Coconut source)
        await withLabel(v, ("GET", 'a"b\\\n'), incCounter)  #215 (line in Coconut source)
        await withLabel(v, ("GET", 'a"b\\\n'), lambda c: addCounter(c, 2))  #216 (line in Coconut source)
        return getVectorWith(v, getCounter)  #217 (line in Coconut source)


    assert unIO(several()) == [(("GET", 'a"b\\\n'), 3.0), (("POST", "/é"), 1.0)]  #219 (line in Coconut source)
    assert _exported() == """\
# HELP requests help
# TYPE requests counter
requests{method="GET",path="a\\"b\\\\\\n"} 3.0
requests{method="POST",path="/é"} 1.0
"""  #225 (line in Coconut source)
    unIO(removeLabel(v, ("POST", "/é")))  #226 (line in Coconut source)
    assert len(unIO(getVectorWith(v, getCounter))) == 1  #227 (line in Coconut source)
    unIO(clearLabels(v))  #228 (line in Coconut source)
    assert unIO(getVectorWith(v, getCounter)) == []  #229 (line in Coconut source)
    assert raised(lambda: withLabel(v, ("GET",), incCounter)) is not None  # type: ignore  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vectors)  #208 (line in Coconut source)


def test_vector_of_histograms() -> None:  #233 (line in Coconut source)
    v = unsafeRegister(vector("page", histogram(_info("latency"), [1,])))  #234 (line in Coconut source)
    unIO(withLabel(v, "home", _coconut_complex_partial(observe, {1: 0.5}, 2, ())))  #235 (line in Coconut source)
    assert _exported() == """\
# HELP latency help
# TYPE latency histogram
latency_bucket{page="home",le="1.0"} 1
latency_bucket{page="home",le="+Inf"} 1
latency_sum{page="home"} 0.5
latency_count{page="home"} 1
"""  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_of_histograms)  #233 (line in Coconut source)


@pytest.mark.parametrize("name", ["instance", "job", "quantile", "", "a-b", "1", "a\n"])  #246 (line in Coconut source)
@_coconut_lazy_annotated  #247 (line in Coconut source)
def test_label_names(name: str) -> None:  #247 (line in Coconut source)
    assert raised(lambda: vector(name, counter(_info("a")))) is not None  #248 (line in Coconut source)



def test_other_monads() -> None:  #251 (line in Coconut source)
    c = unsafeRegister(counter(_info("a")))  #252 (line in Coconut source)

    @do  #254 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO})  #255 (line in Coconut source)
    async def stateful() -> StateT[int, IO, int]:  #255 (line in Coconut source)
        n = await get  #256 (line in Coconut source)
        await incCounter(c)  #257 (line in Coconut source)
        await put(n + 1)  #258 (line in Coconut source)
        await addCounter(c, 5)  #259 (line in Coconut source)
        return observeDuration(h, get)  #260 (line in Coconut source)


    h = unsafeRegister(histogram(_info("b"), [1,]))  #262 (line in Coconut source)
    assert unIO(evalStateT(stateful(), 1)) == 2  #263 (line in Coconut source)
    assert unIO(getCounter(c)) == 6  #264 (line in Coconut source)
    assert unIO(getHistogram(h)) == {1.0: 1}  #265 (line in Coconut source)

    @do  #267 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Monitor": lambda: not TYPE_CHECKING and Monitor})  #268 (line in Coconut source)
    async def pure_code(x: int) -> Monitor[int]:  #268 (line in Coconut source)
        await incCounter(c)  #269 (line in Coconut source)
        await withLabel(v, "x", incCounter)  #270 (line in Coconut source)
        return pure(x * 2)  #271 (line in Coconut source)


    v = unsafeRegister(vector("l", counter(_info("d"))))  #273 (line in Coconut source)
    result, updates = runMonitor(pure_code(4))  #274 (line in Coconut source)
    assert result == 8, TYPE_CHECKING or _coconut_assert_msg('result == 8', 'result', result)  #275 (line in Coconut source)
    assert unIO(getCounter(c)) == 6  #276 (line in Coconut source)
    unIO(updates)  #277 (line in Coconut source)
    unIO(updates)  #278 (line in Coconut source)
    assert unIO(getCounter(c)) == 8  #279 (line in Coconut source)
    assert unIO(getVectorWith(v, getCounter)) == [("x", 2.0),]  #280 (line in Coconut source)

    @do  #282 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #283 (line in Coconut source)
    async def over() -> StateT[int, T.Any, int]:  #283 (line in Coconut source)
        await incCounter(c)  #284 (line in Coconut source)
        return get  #285 (line in Coconut source)


    assert runMonitor(evalStateT(over(), 3))[0] == 3  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #251 (line in Coconut source)


def test_threads() -> None:  #290 (line in Coconut source)
    v = unsafeRegister(vector("l", counter(_info("a"))))  #291 (line in Coconut source)

    def work() -> None:  #293 (line in Coconut source)
        consume((unIO(withLabel(v, str(i % 3), incCounter)) for i in range(300)))  #294 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work)  #293 (line in Coconut source)


    threads = [threading.Thread(target=work) for _ in range(4)]  #296 (line in Coconut source)
    consume(map(((lambda _coconut_obj: _coconut_obj.start()) if TYPE_CHECKING else _coconut.operator.methodcaller("start")), threads))  #297 (line in Coconut source)
    consume(map(((lambda _coconut_obj: _coconut_obj.join()) if TYPE_CHECKING else _coconut.operator.methodcaller("join")), threads))  #298 (line in Coconut source)
    assert unIO(getVectorWith(v, getCounter)) == [  #299 (line in Coconut source)
        ("0", 400.0),  #300 (line in Coconut source)
        ("1", 400.0),  #301 (line in Coconut source)
        ("2", 400.0)]  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_threads)  #290 (line in Coconut source)


def test_runtime_metrics() -> None:  #306 (line in Coconut source)
    unsafeRegister(pythonMetrics)  #307 (line in Coconut source)
    unsafeRegister(procMetrics)  #308 (line in Coconut source)
    text = _exported()  #309 (line in Coconut source)
    assert 'python_gc_collections_total{generation="0"}' in text, TYPE_CHECKING or _coconut_assert_msg('\'python_gc_collections_total{generation="0"}\' in text', 'text', text)  #310 (line in Coconut source)
    assert re.search(r"^process_cpu_seconds_total [0-9]", text, re.M)  #311 (line in Coconut source)
    if os.path.exists("/proc/self/stat"):  #312 (line in Coconut source)
        assert re.search(r"^process_resident_memory_bytes [1-9]", text, re.M)  #313 (line in Coconut source)
        assert re.search(r"^process_start_time_seconds 1\.\d+e9$", text, re.M)  #314 (line in Coconut source)
    # every line is a comment, or a name, labels, and a number
    assert all(  #316 (line in Coconut source)
        (line.startswith("# ") or re.fullmatch(r"[a-z_]+(\{.*\})? [0-9.e+-]+", line)  #317 (line in Coconut source)
        for line in text.splitlines()))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runtime_metrics)  #306 (line in Coconut source)


_app: Application = lambda req, respond: respond(  #322 (line in Coconut source)
    responseLBS(status200 if [*req.pathInfo,] == ["a",] else status404, [], b"hi"))  #323 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _get(app: Application, path: str) -> T.Any:  #327 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSession(request(setPath(defaultRequest, path)), app))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #327 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _counts(text: str) -> dict[str, str]:  #331 (line in Coconut source)
    return _coconut_tail_call_of(dict)(re.findall(r"^http_request_duration_seconds_count\{(.*)\} (.*)$", text, re.M))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counts)  #331 (line in Coconut source)


def test_middleware(with_middleware) -> None:  #335 (line in Coconut source)
    app = prometheus(def_(PrometheusSettings))(_app)  #336 (line in Coconut source)
    assert _get(app, "/a").simpleBody == b"hi"  #337 (line in Coconut source)
    before = _counts(_get(metricsApp, "/").simpleBody.decode())  #338 (line in Coconut source)
    consume(map(_coconut_partial(_get, app), ["/a", "/a", "/b"]))  #339 (line in Coconut source)
    metrics = _get(app, "/metrics")  #340 (line in Coconut source)
    assert dict(metrics.simpleHeaders)[hContentType] == b"text/plain; version=0.0.4"  #341 (line in Coconut source)
    after = _counts(metrics.simpleBody.decode())  #342 (line in Coconut source)
    added = {  #343 (line in Coconut source)
        labels: float(n) - float(before.get(labels, 0)) for labels, n in after.items()}  #344 (line in Coconut source)
    assert added['handler="app",method="GET",status_code="200"'] == 2, TYPE_CHECKING or _coconut_assert_msg('added[\'handler="app",method="GET",status_code="200"\'] == 2', 'added[\'handler="app",method="GET",status_code="200"\']', added['handler="app",method="GET",status_code="200"'])  #346 (line in Coconut source)
    assert added['handler="app",method="GET",status_code="404"'] == 1, TYPE_CHECKING or _coconut_assert_msg('added[\'handler="app",method="GET",status_code="404"\'] == 1', 'added[\'handler="app",method="GET",status_code="404"\']', added['handler="app",method="GET",status_code="404"'])  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_middleware)  #335 (line in Coconut source)


def test_middleware_settings(with_middleware) -> None:  #350 (line in Coconut source)
    settings = PrometheusSettings(["a", "m"], False, False)  #351 (line in Coconut source)
    before = _counts(_get(metricsApp, "/").simpleBody.decode())  #352 (line in Coconut source)
    app = prometheus(settings)(_app)  #353 (line in Coconut source)
    assert _get(app, "/metrics").simpleBody == b"hi"  #354 (line in Coconut source)
    assert b"# TYPE" in _get(app, "/a/m").simpleBody or not before  #355 (line in Coconut source)
    assert _counts(_get(metricsApp, "/").simpleBody.decode()) == before  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_middleware_settings)  #350 (line in Coconut source)


def test_instrumenting(with_middleware) -> None:  #359 (line in Coconut source)
    raw: Application = lambda _req, respond: respond(  #360 (line in Coconut source)
        responseRaw(lambda _receive, _send: pure(()), responseLBS(status404, [], b"raw")))  #361 (line in Coconut source)
    first = lambda req: "/" + "".join(req.pathInfo[:1])  #363 (line in Coconut source)
    _get(instrumentHandlerValue(first, _app), "/x/y")  #364 (line in Coconut source)
    _get(instrumentHandlerValueWithFilter(ignoreRawResponses, const("raw"), raw), "/")  #365 (line in Coconut source)
    assert unIO(instrumentIO("work", IO.__pure__(3))) == 3  #366 (line in Coconut source)
    counts = _counts(_exported())  #367 (line in Coconut source)
    assert counts['handler="/x",method="GET",status_code="404"'] == "1", TYPE_CHECKING or _coconut_assert_msg('counts[\'handler="/x",method="GET",status_code="404"\'] == "1"', 'counts[\'handler="/x",method="GET",status_code="404"\']', counts['handler="/x",method="GET",status_code="404"'])  #368 (line in Coconut source)
    assert counts['handler="work",method="",status_code=""'] == "1", TYPE_CHECKING or _coconut_assert_msg('counts[\'handler="work",method="",status_code=""\'] == "1"', 'counts[\'handler="work",method="",status_code=""\']', counts['handler="work",method="",status_code=""'])  #369 (line in Coconut source)
    assert not any(('handler="raw"' in labels for labels in counts))  #370 (line in Coconut source)


# Rate limits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instrumenting)  #359 (line in Coconut source)


def _statuses(app: Application, times: int) -> _coconut.typing.Sequence[int]:  #376 (line in Coconut source)
    return [_get(app, "/a").simpleStatus.statusCode for _ in range(times)]  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statuses)  #376 (line in Coconut source)


def test_fixed_window() -> None:  #380 (line in Coconut source)
    now = unIO(newIORef(0.0))  #381 (line in Coconut source)
    backend = unIO(memoryBackendWith(readIORef(now)))  #382 (line in Coconut source)
    app = rateLimiting(fixedWindow(backend, 10, 3, const(IO.__pure__("k"))))(_app)  #383 (line in Coconut source)
    wait = lambda n: unIO(modifyIORef(now, (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))))  #384 (line in Coconut source)
    assert _statuses(app, 5) == [200, 200, 200, 429, 429]  #385 (line in Coconut source)
    wait(9)  #386 (line in Coconut source)
    assert _statuses(app, 1) == [429,]  #387 (line in Coconut source)
    wait(1)  #388 (line in Coconut source)
    assert _statuses(app, 4) == [200, 200, 200, 429]  #389 (line in Coconut source)
    assert unIO(backend.backendGetUsage("k")) == 4  #390 (line in Coconut source)
    assert unIO(backend.backendGetUsage("other")) == 0  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fixed_window)  #380 (line in Coconut source)


def test_sliding_window() -> None:  #394 (line in Coconut source)
    now = unIO(newIORef(0.0))  #395 (line in Coconut source)
    backend = unIO(memoryBackendWith(readIORef(now)))  #396 (line in Coconut source)
    app = rateLimiting(slidingWindow(backend, 10, 3, const(IO.__pure__("k"))))(_app)  #397 (line in Coconut source)
    wait = lambda n: unIO(modifyIORef(now, (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))))  #398 (line in Coconut source)
    assert _statuses(app, 1) == [200,]  #399 (line in Coconut source)
    wait(9)  #400 (line in Coconut source)
    assert _statuses(app, 1) == [200,]  #401 (line in Coconut source)
    wait(9)  #402 (line in Coconut source)
    assert _statuses(app, 2) == [200, 429]  #403 (line in Coconut source)
    wait(10)  #404 (line in Coconut source)
    assert _statuses(app, 1) == [200,]  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sliding_window)  #394 (line in Coconut source)


def test_forgetting() -> None:  #408 (line in Coconut source)
    now = unIO(newIORef(0.0))  #409 (line in Coconut source)
    backend = unIO(memoryBackendWith(readIORef(now)))  #410 (line in Coconut source)

    def use(key: int) -> None:  #412 (line in Coconut source)
        unIO(backend.backendIncAndGetUsage(key, 1))  #413 (line in Coconut source)
        unIO(backend.backendExpireIn(key, 1))  #414 (line in Coconut source)
        unIO(modifyIORef(now, (_coconut_complex_partial(_coconut.operator.add, {1: 0.01}, 2, ()))))  #415 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"int": lambda: int})  #412 (line in Coconut source)


    consume(map(use, range(3000)))  #417 (line in Coconut source)
    assert unIO(backend.backendGetUsage(2999)) == 1  #418 (line in Coconut source)
    assert unIO(backend.backendGetUsage(0)) == 0  #419 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forgetting)  #408 (line in Coconut source)
