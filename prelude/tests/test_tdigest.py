#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb31653e2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_tdigest.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.TDigest (the tdigest package).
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



import math  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from bisect import bisect_left  #7 (line in Coconut source)
from random import Random  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

import prelude.Data.TDigest as Tree  #12 (line in Coconut source)
import prelude.Data.TDigest.NonEmpty as NE  #13 (line in Coconut source)
import prelude.Data.TDigest.Vector as Vec  #14 (line in Coconut source)
from prelude import mappend  #15 (line in Coconut source)
from prelude import mconcat  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Binary import decode  #17 (line in Coconut source)
from prelude.Data.Binary import encode  #17 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #18 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import HistBin  #19 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogram  #19 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogramFromCentroids  #19 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import totalWeight  #19 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import validateHistogram  #19 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)


both = pytest.mark.parametrize("D", [Tree, Vec])  #29 (line in Coconut source)


def _numbers(n: int, seed: int=1) -> T.List[float]:  #32 (line in Coconut source)
    rng = Random(seed)  #33 (line in Coconut source)
    return [rng.gauss(0, 1) for _ in range(n)]  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #32 (line in Coconut source)


def _normal_cdf(x: float) -> float:  #37 (line in Coconut source)
    return (1 + math.erf(x / math.sqrt(2))) / 2  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_cdf)  #37 (line in Coconut source)


@both  #40 (line in Coconut source)
@_coconut_lazy_annotated  #41 (line in Coconut source)
def test_few_numbers(D: T.Any) -> None:  #41 (line in Coconut source)
    td = D.tdigest(25, [3, 1, 2])  #42 (line in Coconut source)
    assert (list)(D.getCentroids(td)) == [(1.0, 1.0), (2.0, 1.0), (3.0, 1.0)]  #43 (line in Coconut source)
    assert (D.median(td), D.mean(td), D.variance(td)) == (  #44 (line in Coconut source)
        Just(2.0),  #45 (line in Coconut source)
        Just(2.0),  #46 (line in Coconut source)
        Just(1.0))  #47 (line in Coconut source)
    assert D.stddev(td) == Just(1.0)  #49 (line in Coconut source)
    assert (D.minimumValue(td), D.maximumValue(td), D.size(td)) == (1.0, 3.0, 3)  #50 (line in Coconut source)
    assert (D.quantile(0, td), D.quantile(1, td)) == (Just(1.0), Just(3.0))  #51 (line in Coconut source)
    assert (D.cdf(0.5, td), D.cdf(3, td), D.cdf(2, td)) == (0, 1, 0.5)  #52 (line in Coconut source)
    assert D.quantile(1 / 3, td) == Just(1.5)  #53 (line in Coconut source)



@both  #56 (line in Coconut source)
@_coconut_lazy_annotated  #57 (line in Coconut source)
def test_nothing_and_one_number(D: T.Any) -> None:  #57 (line in Coconut source)
    td = D.emptyTDigest(25)  #58 (line in Coconut source)
    assert (D.median(td), D.mean(td), D.size(td)) == (nothing, nothing, 0)  #59 (line in Coconut source)
    assert D.cdf(1, td) == 1  #60 (line in Coconut source)
    assert (D.minimumValue(td), D.maximumValue(td)) == (math.inf, -math.inf)  #61 (line in Coconut source)
    one = D.singleton(25, 5)  #62 (line in Coconut source)
    assert (D.median(one), D.mean(one), D.totalWeight(one)) == (Just(5.0), Just(5.0), 1)  #63 (line in Coconut source)
    assert math.isnan(D.variance(one).x)  #64 (line in Coconut source)
    assert (D.cdf(4, one), D.cdf(5, one), D.cdf(6, one)) == (0, 1, 1)  #65 (line in Coconut source)



@both  #68 (line in Coconut source)
@pytest.mark.parametrize("shape", ["random", "sorted", "reversed"])  #69 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
def test_many_numbers(D: T.Any, shape: str) -> None:  #70 (line in Coconut source)
    given = _numbers(20000)  #71 (line in Coconut source)
    xs = {  #72 (line in Coconut source)
        "random": given, "sorted": sorted(given), "reversed": sorted(given, reverse=True)  #73 (line in Coconut source)
        }[shape]  #74 (line in Coconut source)
    td = D.tdigest(50, xs)  #75 (line in Coconut source)
    assert D.valid(td)  #76 (line in Coconut source)
    assert D.totalWeight(td) == pytest.approx(20000)  #77 (line in Coconut source)
    assert D.size(td) < 5000  #78 (line in Coconut source)
    ordered = sorted(xs)  #79 (line in Coconut source)
    qs = [0.001, 0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99, 0.999]  #80 (line in Coconut source)
    # what's really below what it says
    actual = [bisect_left(ordered, D.quantile(q, td).x) / 20000 for q in qs]  #82 (line in Coconut source)
    assert all(  #83 (line in Coconut source)
        (abs(a - q) < 0.01 * max(4 * q * (1 - q), 0.05) for a, q in zip(actual, qs)))  #84 (line in Coconut source)
    assert D.cdf(1, td) == pytest.approx(_normal_cdf(1), abs=0.01)  #86 (line in Coconut source)
    assert D.mean(td).x == pytest.approx(sum(xs) / 20000, abs=1e-6)  #87 (line in Coconut source)
    assert D.stddev(td).x == pytest.approx(1, abs=0.02)  #88 (line in Coconut source)
    assert D.valid(D.forceCompress(td))  #89 (line in Coconut source)



@both  #92 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
def test_monoid(D: T.Any) -> None:  #93 (line in Coconut source)
    parts = [D.tdigest(25, _numbers(1500, i)) for i in range(4)]  #94 (line in Coconut source)
    td = mconcat(parts)  #95 (line in Coconut source)
    assert D.valid(td)  #96 (line in Coconut source)
    assert D.totalWeight(td) == pytest.approx(6000)  #97 (line in Coconut source)
    assert D.median(td).x == pytest.approx(0, abs=0.05)  #98 (line in Coconut source)
    assert (D.median)(mappend(D.emptyTDigest(25), parts[0])) == D.median(parts[0])  #99 (line in Coconut source)
    assert (D.mean)(mconcat([D.tdigest(25, [1, 2]), D.tdigest(25, [])])) == Just(1.5)  #100 (line in Coconut source)



@both  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
def test_the_same_number_again(D: T.Any) -> None:  #104 (line in Coconut source)
    td = D.tdigest(10, [7,] * 5000)  #105 (line in Coconut source)
    assert D.valid(td)  #106 (line in Coconut source)
    assert (D.median(td), D.quantile(0.99, td)) == (Just(7.0), Just(7.0))  #107 (line in Coconut source)



def test_inserting_one_at_a_time() -> None:  #110 (line in Coconut source)
    xs = _numbers(3000)  #111 (line in Coconut source)
    td = reduce(lambda td, x: Tree.insert(x, td), xs, Tree.emptyTDigest(5))  #112 (line in Coconut source)
    assert Tree.validate(td) == Right(td)  #113 (line in Coconut source)
    assert Tree.size(td) <= 1000  #114 (line in Coconut source)
    assert T.cast(T.Any, Tree.median(td)).x == pytest.approx(sorted(xs)[1500], abs=0.05)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inserting_one_at_a_time)  #110 (line in Coconut source)


def test_binary() -> None:  #118 (line in Coconut source)
    td = Tree.tdigest(25, _numbers(100))  #119 (line in Coconut source)
    assert decode(Tree.TDigest, encode(td)) == td  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary)  #118 (line in Coconut source)


def test_nonempty() -> None:  #123 (line in Coconut source)
    td = NE.tdigest(25, NonEmpty(1, [2, 6]))  #124 (line in Coconut source)
    assert (NE.median(td), NE.mean(td), NE.variance(td)) == (2.75, 3.0, 7.0)  #125 (line in Coconut source)
    assert NE.stddev(td) == math.sqrt(7)  #126 (line in Coconut source)
    assert NE.quantile(1, NE.insert(9, td)) == 9  #127 (line in Coconut source)
    assert NE.cdf(1.5, td) == 1 / 3  #128 (line in Coconut source)
    assert NE.totalWeight(mappend(td, NE.singleton(25, 1))) == 4  #129 (line in Coconut source)
    assert NE.valid(td)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty)  #123 (line in Coconut source)


def test_histograms() -> None:  #133 (line in Coconut source)
    bins = histogramFromCentroids([(1.0, 2.0), (3.0, 1.0), (4.0, 5.0)])  #134 (line in Coconut source)
    assert bins == [  #135 (line in Coconut source)
        HistBin(1, 2, 1, 2, 0), HistBin(2, 3.5, 3, 1, 2), HistBin(3.5, 4, 4, 5, 3)]  #136 (line in Coconut source)
    assert totalWeight(bins) == 8  #138 (line in Coconut source)
    assert histogram(Tree.tdigest(25, [1, 2])).__fmap__(len) == Just(2)  #139 (line in Coconut source)
    assert histogram([]) == nothing  #140 (line in Coconut source)
    assert validateHistogram(bins) == Right(bins)  #141 (line in Coconut source)
    assert "gap" in validateHistogram([bins[0], bins[2]]).x  #142 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: histogram(3)), TypeError)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histograms)  #133 (line in Coconut source)


def test_validating() -> None:  #146 (line in Coconut source)
    td = Tree.tdigest(25, range(5))  #147 (line in Coconut source)
    tree: T.Any = td.tree  #148 (line in Coconut source)
    assert Tree.validate(td._replace(tree=tree._replace(size=7))).x == "invalid sizes"  #149 (line in Coconut source)
    assert Tree.validate(td._replace(tree=tree._replace(total=0))).x == "invalid weights"  #150 (line in Coconut source)
    assert (  #151 (line in Coconut source)
        Tree.validate(td._replace(tree=tree._replace(center=100))).x  #152 (line in Coconut source)
        == "invalid ordering")  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validating)  #146 (line in Coconut source)
