#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x70693935

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_tasty_bench.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Tasty.Bench."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import IO  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.Data.IORef import IORef  #7 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #7 (line in Coconut source)
from prelude.Data.IORef import newIORef  #7 (line in Coconut source)
from prelude.Data.IORef import readIORef  #7 (line in Coconut source)
from prelude.System.Environment import withArgs  #8 (line in Coconut source)
import prelude.Test.Tasty.Bench as B  #9 (line in Coconut source)
from prelude.Test.Tasty.Bench import Benchmark  #10 (line in Coconut source)
from prelude.Test.Tasty.Bench import Estimate  #10 (line in Coconut source)
from prelude.Test.Tasty.Bench import RelStDev  #10 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import mkTimeout  #11 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)


def fibo(n: int) -> int:  #16 (line in Coconut source)
    return n if n < 2 else fibo(n - 1) + fibo(n - 2)  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fibo)  #16 (line in Coconut source)


def run_main(capsys: T.Any, benchmarks: _coconut.typing.Sequence[Benchmark], *args: str) -> (_coconut.typing.Tuple[int, str]):  #19 (line in Coconut source)
    exited = raised(lambda: unIO(withArgs([*args,], B.defaultMain(benchmarks))))  #20 (line in Coconut source)
    return (T.cast(T.Any, exited).code or 0, capsys.readouterr().out)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_main)  #19 (line in Coconut source)


fast, slow = B.bench("fast", B.nf(fibo, 3)), B.bench("slow", B.nf(fibo, 14))  #24 (line in Coconut source)
time = r"[\d.]+ +[nμm]?s ± +[\d.]+ [nμmp]?s"  #25 (line in Coconut source)


def test_output(capsys: T.Any) -> None:  #28 (line in Coconut source)
    code, out = run_main(  #29 (line in Coconut source)
        capsys, [B.bgroup("fibo", [fast, B.bcompare("fast", slow)]),], "--stdev", "30")  #30 (line in Coconut source)
    assert re.fullmatch(f"""All
  fibo
    fast: OK
      {time}
    slow: OK
      {time}, [\\d.]+x

All 2 tests passed \\(.*\\)
""", out), out  #40 (line in Coconut source)
    assert (code, float(re.findall(r"([\d.]+)x", out)[0]) > 5) == (0, True)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output)  #28 (line in Coconut source)


def test_bcompare_within(capsys: T.Any) -> None:  #44 (line in Coconut source)
    codes = [  #45 (line in Coconut source)
        run_main(  #46 (line in Coconut source)
            capsys, [fast, B.bcompareWithin(low, high, "fast", slow)], "--stdev", "30"  #47 (line in Coconut source)
        )[0]  #48 (line in Coconut source)
        for low, high in [(2, 10**6), (0, 2)]]  #49 (line in Coconut source)
    assert codes == [0, 1]  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bcompare_within)  #44 (line in Coconut source)


def test_reports(capsys: T.Any, tmp_path: T.Any) -> None:  #54 (line in Coconut source)
    csv, svg = tmp_path / "a.csv", tmp_path / "a.svg"  #55 (line in Coconut source)
    code, _ = run_main(  #56 (line in Coconut source)
        capsys,  #57 (line in Coconut source)
        [fast, B.bench("a, <b>", B.whnf(fibo, 5))],  #58 (line in Coconut source)
        "--stdev",  #59 (line in Coconut source)
        "30",  #60 (line in Coconut source)
        "--csv",  #61 (line in Coconut source)
        str(csv),  #62 (line in Coconut source)
        "--svg",  #63 (line in Coconut source)
        str(svg))  #64 (line in Coconut source)
    lines = csv.read_text().splitlines()  #66 (line in Coconut source)
    assert (code, lines[0], len(lines)) == (0, "Name,Mean (ps),2*Stdev (ps)", 3)  #67 (line in Coconut source)
    assert re.fullmatch(r'"All.a, <b>",\d+,\d+', lines[2])  #68 (line in Coconut source)
    assert "a, &lt;b&gt; " in svg.read_text()  #69 (line in Coconut source)
    # against a baseline that's far too slow, and one that's far too fast
    def _coconut_lambda_0(mean: int):  #71 (line in Coconut source)
        return ident(  #71 (line in Coconut source)
            csv, side_effect=_coconut.operator.methodcaller("write_text", f"Name,Mean (ps),2*Stdev (ps)\nAll.fast,{mean},1\n"))  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #71 (line in Coconut source)



    for_baseline = _coconut_lambda_0  #71 (line in Coconut source)
    slower = run_main(  #74 (line in Coconut source)
        capsys,  #75 (line in Coconut source)
        [fast,],  #76 (line in Coconut source)
        "--stdev",  #77 (line in Coconut source)
        "30",  #78 (line in Coconut source)
        "--baseline",  #79 (line in Coconut source)
        str(for_baseline(1)),  #80 (line in Coconut source)
        "--fail-if-slower",  #81 (line in Coconut source)
        "50")  #82 (line in Coconut source)
    faster = run_main(  #84 (line in Coconut source)
        capsys, [fast,], "--stdev", "30", "--baseline", str(for_baseline(10**15)))  #85 (line in Coconut source)
    assert (slower[0], "FAIL" in slower[1], "% more than baseline" in slower[1]) == (  #87 (line in Coconut source)
        1, True, True)  #88 (line in Coconut source)
    assert (faster[0], "99% less than baseline" in faster[1]) == (0, True)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reports)  #54 (line in Coconut source)


def test_running_once(capsys: T.Any) -> None:  #93 (line in Coconut source)
    counts: IORef[int] = unIO(newIORef(0))  #94 (line in Coconut source)
    counting = atomicModifyIORef_(counts, lambda n: (n + 1, ()))  #95 (line in Coconut source)
    code, out = run_main(  #96 (line in Coconut source)
        capsys, [B.bench("once", B.whnfIO(counting)),], "--stdev", "Infinity")  #97 (line in Coconut source)
    assert (code, unIO(readIORef(counts)), "±" in out) == (0, 1, False)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running_once)  #93 (line in Coconut source)


def test_env(capsys: T.Any) -> None:  #102 (line in Coconut source)
    acquired: T.List[str] = []  #103 (line in Coconut source)
    setup = IO(  #104 (line in Coconut source)
        lambda: ident(list(range(100)), side_effect=lambda _: acquired.append("acquired")))  #105 (line in Coconut source)
    benchmarks = [B.envWithCleanup(setup, lambda _: IO(lambda: acquired.append("released")), lambda xs: B.bgroup("lists", [  #107 (line in Coconut source)
        B.bench("sum", B.nf(sum, xs)),  #108 (line in Coconut source)
        B.bench("first", B.nfAppIO(_coconut_base_compose(pure, (T.cast(T.Any, ident), 0, False)), (fmap)(_coconut.operator.itemgetter((0)), xs)))])),]  #109 (line in Coconut source)
    code, _ = run_main(capsys, benchmarks, "--stdev", "50", "--time-mode", "wall")  #111 (line in Coconut source)
    assert (code, acquired) == (0, ["acquired", "released"])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_env)  #102 (line in Coconut source)


def test_locating() -> None:  #115 (line in Coconut source)
    tree = B.bgroup("a", [B.bgroup("b", [fast,]), slow])  #116 (line in Coconut source)
    paths: T.List[T.Any] = []  #117 (line in Coconut source)
    _ = B.mapLeafBenchmarks(  #118 (line in Coconut source)
        lambda path, b: ident(b, side_effect=lambda _: paths.append(path)), tree)  #119 (line in Coconut source)
    assert paths == [["fast", "b", "a"], ["slow", "a"]]  #121 (line in Coconut source)
    assert (  #122 (line in Coconut source)
        printAwkExpr(B.locateBenchmark(["fast", "b"])) == '$(NF-0)=="fast"&&$(NF-1)=="b"')  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locating)  #115 (line in Coconut source)


def test_measuring() -> None:  #127 (line in Coconut source)
    mean, deviation = unIO(  #128 (line in Coconut source)
        B.measureCpuTimeAndStDev(mkTimeout(10**6), RelStDev(0.3), B.nf(fibo, 12)))  #129 (line in Coconut source)
    assert 1e-6 < mean < 0.1 and 0 <= deviation  #131 (line in Coconut source)
    assert [B.prettyEstimate(Estimate(n, d)) for n, d in [(5, 0), (9520, 205), (123456789, 10**7), (12 * 10**11, 10**9)]] == [  #132 (line in Coconut source)
        "  5  ps", "9.52 ns ± 410 ps", "123  μs ±  20 μs", "1.200 s ± 2.0 ms"]  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_measuring)  #127 (line in Coconut source)
