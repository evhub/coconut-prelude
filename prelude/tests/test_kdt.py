#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x278db4f0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_kdt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.KdMap and Data.KdTree, whose answers are compared with going through every point."""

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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import fmap  #8 (line in Coconut source)
from prelude import foldr  #8 (line in Coconut source)
from prelude import mapM  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import toList  #8 (line in Coconut source)
from prelude.tests.helpers import raised  #9 (line in Coconut source)
import prelude.Data.KdMap.Dynamic as DM  #10 (line in Coconut source)
import prelude.Data.KdMap.Static as SM  #11 (line in Coconut source)
import prelude.Data.KdTree.Dynamic as DT  #12 (line in Coconut source)
import prelude.Data.KdTree.Static as ST  #13 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Point = _coconut.TypeAliasType("Point", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Point = _coconut_type_alias('Point', 'T.Tuple[int, ...]', _coconut.globals())  #15 (line in Coconut source)



def points(seed: int, n: int, dims: int, top: int) -> T.List[Point]:  #18 (line in Coconut source)
    _coconut_where_gen_0 = random.Random(seed)  #20 (line in Coconut source)


    return [tuple([_coconut_where_gen_0.randint(0, top) for _ in range(dims)]) for _ in range(n)]  #19 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(points)  #18 (line in Coconut source)


def dist(p: Point, q: Point) -> int:  #23 (line in Coconut source)
    return sum([(a - b)**2 for a, b in zip(p, q)])  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dist)  #23 (line in Coconut source)


def manhattan(p: Point, q: Point) -> int:  #25 (line in Coconut source)
    return sum([abs(a - b) for a, b in zip(p, q)])**2  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manhattan)  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def static(d: T.Any, pairs: T.Any) -> T.Any:  #28 (line in Coconut source)
    return _coconut_tail_call_of(SM.buildWithDist)(ident, d, pairs)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(static)  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def unbalanced(d: T.Any, pairs: T.Any) -> T.Any:  #31 (line in Coconut source)
    return _coconut_tail_call_of(SM.batchInsertUnbalanced)(  #31 (line in Coconut source)
        SM.buildWithDist(ident, d, pairs[:5]), pairs[5:])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unbalanced)  #31 (line in Coconut source)


def one_by_one(d: T.Any, pairs: T.Any) -> T.Any:  #36 (line in Coconut source)
    return reduce(  #36 (line in Coconut source)
        DM.insertPair, pairs, DM.emptyWithDist(ident, d))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_by_one)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def in_batches(d: T.Any, pairs: T.Any) -> T.Any:  #41 (line in Coconut source)
    return _coconut_tail_call_of(DM.batchInsert)(  #41 (line in Coconut source)
        DM.batchInsert(DM.emptyWithDist(ident, d), pairs[:-3]), pairs[-3:])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_batches)  #41 (line in Coconut source)


@pytest.mark.parametrize("d", [dist, manhattan])  #46 (line in Coconut source)
@pytest.mark.parametrize("make, M", [  #47 (line in Coconut source)
    (static, SM), (unbalanced, SM), (one_by_one, DM), (in_batches, DM)])  #48 (line in Coconut source)
@pytest.mark.parametrize("seed, n, dims, top", [  #50 (line in Coconut source)
    (0, 1, 2, 5), (1, 30, 1, 10), (2, 100, 2, 6), (3, 100, 3, 50), (4, 60, 2, 0)])  #51 (line in Coconut source)
@_coconut_lazy_annotated  #53 (line in Coconut source)
def test_against_every_point(  #53 (line in Coconut source)
    d: T.Any,  #54 (line in Coconut source)
    make: T.Any,  #55 (line in Coconut source)
    M: T.Any,  #56 (line in Coconut source)
    seed: int,  #57 (line in Coconut source)
    n: int,  #58 (line in Coconut source)
    dims: int,  #59 (line in Coconut source)
    top: int  #60 (line in Coconut source)
    ) -> None:  #61 (line in Coconut source)
    pairs = list(zip(points(seed, n, dims, top), count()))  #62 (line in Coconut source)
    kdm = make(d, pairs)  #63 (line in Coconut source)
    assert M.size(kdm) == n  #64 (line in Coconut source)
    assert sorted(M.assocs(kdm)) == sorted(pairs)  #65 (line in Coconut source)

    def agrees(q: Point) -> bool:  #67 (line in Coconut source)
        by_distance = sorted([d(p, q) for p, _ in pairs])  #68 (line in Coconut source)
        corner = tuple([x + 3 for x in q])  #69 (line in Coconut source)
        found = M.kNearest(kdm, 7, q)  #70 (line in Coconut source)
        return (  #71 (line in Coconut source)
            d(M.nearest(kdm, q)[0], q) == by_distance[0]  #72 (line in Coconut source)
            and [d(p, q) for p, _ in found] == by_distance[:7]  #73 (line in Coconut source)
            and set(found) <= set(pairs) and len(set(found)) == len(found)  #74 (line in Coconut source)
            and sorted(M.inRadius(kdm, 3, q)) == sorted(  #75 (line in Coconut source)
                [x for x in pairs if d(x[0], q) <= 9])  #76 (line in Coconut source)
            and sorted(M.inRange(kdm, q, corner)) == sorted([  #78 (line in Coconut source)
                x for x in pairs if all((a <= b <= c for a, b, c in zip(q, x[0], corner)))]))  #79 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(agrees, None, lambda: {"Point": lambda: Point, "bool": lambda: bool})  #67 (line in Coconut source)


    assert all([agrees(q) for q in points(seed + 100, 25, dims, top + 1)])  #83 (line in Coconut source)



def test_shape() -> None:  #86 (line in Coconut source)
    pairs = list(zip(points(5, 200, 3, 9), count()))  #87 (line in Coconut source)
    assert SM.isValid(SM.build(ident, pairs))  #88 (line in Coconut source)
    assert SM.isValid(unbalanced(dist, pairs))  #89 (line in Coconut source)
    assert DM.subtreeSizes(one_by_one(dist, pairs[:13])) == [1, 4, 8]  #90 (line in Coconut source)
    assert DM.subtreeSizes(in_batches(dist, pairs[:13])) == [1, 4, 8]  #91 (line in Coconut source)
    assert DM.subtreeSizes(DM.empty(ident)) == []  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shape)  #86 (line in Coconut source)


def test_many_in_order() -> None:  #95 (line in Coconut source)
    """Neither thousands in order nor thousands at the same place overflow the stack."""  #96 (line in Coconut source)
    line = [(i, i) for i in range(3000)]  #97 (line in Coconut source)
    sorted_ = ST.batchInsertUnbalanced(ST.empty(tuple), line)  #98 (line in Coconut source)
    assert ST.nearest(sorted_, (2500, 2501)) in [(2500, 2500), (2501, 2501)]  #99 (line in Coconut source)
    assert len(ST.inRadius(sorted_, 10, (1500, 1500))) == 15  #100 (line in Coconut source)
    same = ST.build(ident, [(1, 1),] * 5000)  #101 (line in Coconut source)
    assert (ST.size(same), ST.nearest(same, (0, 0))) == (5000, (1, 1))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_in_order)  #95 (line in Coconut source)


def test_instances() -> None:  #105 (line in Coconut source)
    pairs = [((0, 0), "a"), ((3, 4), "b"), ((6, 1), "c")]  #106 (line in Coconut source)

    def same_in(M: T.Any, kdm: T.Any) -> T.Any:  #108 (line in Coconut source)
        return (sorted(M.assocs(fmap(str.upper, kdm))),  #109 (line in Coconut source)
            sorted(toList(kdm)),  #110 (line in Coconut source)
            sorted(M.keys(kdm)),  #111 (line in Coconut source)
            fmap(_coconut_base_compose(sorted, (list, 0, False)), fmap(M.elems, mapM(lambda x: Just(x * 2), kdm))),  #112 (line in Coconut source)
            mapM(lambda x: nothing, kdm),  #113 (line in Coconut source)
            M.foldrWithKey(lambda pair, n: n + pair[0][0], 0, kdm),  #114 (line in Coconut source)
            sorted(foldr((_coconut.operator.add), "", kdm)),  #115 (line in Coconut source)
            M.null(kdm),  #116 (line in Coconut source)
            raised(lambda: M.nearest(M.empty(ident), (0, 0))) is not None,  #117 (line in Coconut source)
            M.kNearest(kdm, 0, (0, 0)))  #118 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_in, None, lambda: {"T": lambda: T})  #108 (line in Coconut source)


    expected = (  #121 (line in Coconut source)
        [((0, 0), "A"), ((3, 4), "B"), ((6, 1), "C")], ["a", "b", "c"],  #122 (line in Coconut source)
        [(0, 0), (3, 4), (6, 1)], Just(["aa", "bb", "cc"]), nothing, 9, ["a", "b", "c"],  #123 (line in Coconut source)
        False, True, [])  #124 (line in Coconut source)
    assert same_in(SM, SM.build(ident, pairs)) == expected  #126 (line in Coconut source)
    assert same_in(DM, DM.batchInsert(DM.empty(tuple), pairs)) == expected  #127 (line in Coconut source)
    assert show(SM.singleton(ident, pairs[0])) == 'KdMap [((0,0),"a")]'  #128 (line in Coconut source)
    assert show(DM.singletonWithDist(ident, dist, pairs[0])) == 'KdMap [((0,0),"a")]'  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #105 (line in Coconut source)


ORIGIN: Point = (0, 0)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


@pytest.mark.parametrize("tree", [  #135 (line in Coconut source)
    ST.build(ident, [(0, 0), (3, 4), (6, 1)]),  #136 (line in Coconut source)
    ST.insertUnbalanced(  #137 (line in Coconut source)
        ST.insertUnbalanced(ST.singleton(tuple, ORIGIN), (3, 4)), (6, 1)),  #138 (line in Coconut source)
    DT.insert(DT.insert(DT.singleton(tuple, ORIGIN), (3, 4)), (6, 1)),  #140 (line in Coconut source)
    DT.batchInsert(DT.emptyWithDist(ident, dist), [(0, 0), (3, 4), (6, 1)])])  #141 (line in Coconut source)
@_coconut_lazy_annotated  #143 (line in Coconut source)
def test_trees(tree: T.Any) -> None:  #143 (line in Coconut source)
    M: T.Any = ST if (isinstance)(tree, ST.KdTree) else DT  #144 (line in Coconut source)
    assert M.nearest(tree, (2, 2)) == (3, 4)  #145 (line in Coconut source)
    assert M.kNearest(tree, 2, (6, 0)) == [(6, 1), (3, 4)]  #146 (line in Coconut source)
    assert sorted(M.inRadius(tree, 3, (2, 2))) == [(0, 0), (3, 4)]  #147 (line in Coconut source)
    assert sorted(M.inRange(tree, (1, 1), (6, 4))) == [(3, 4), (6, 1)]  #148 (line in Coconut source)
    assert sorted(toList(tree)) == sorted(M.toList(tree)) == [(0, 0), (3, 4), (6, 1)]  #149 (line in Coconut source)
    assert (M.size(tree), M.null(tree), M.null(M.empty(tuple))) == (3, False, True)  #150 (line in Coconut source)
    assert show(M.singletonWithDist(ident, dist, (1, 2))) == "KdTree [(1,2)]"  #151 (line in Coconut source)
    assert ST.nearest(ST.buildWithDist(ident, manhattan, [(3, 3), (0, 5)]), (0, 0)) == (  #152 (line in Coconut source)
        0,  #153 (line in Coconut source)
        5)  #154 (line in Coconut source)
