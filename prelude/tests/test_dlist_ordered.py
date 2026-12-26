#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81bd5320

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_dlist_ordered.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.DList and Data.List.Ordered."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from collections import Counter  #4 (line in Coconut source)


from prelude import Just  #7 (line in Coconut source)
from prelude import compare  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import mconcat  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import traverse  #7 (line in Coconut source)
from prelude import fmap  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import foldr  #7 (line in Coconut source)
from prelude import toList  #7 (line in Coconut source)
from prelude.Control.Monad.Writer import execWriter  #21 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #21 (line in Coconut source)
from prelude.Control.Monad import mapM_  #22 (line in Coconut source)
import prelude.Data.DList as D  #23 (line in Coconut source)
import prelude.Data.List.Ordered as O  #24 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #25 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #25 (line in Coconut source)
from prelude import unIO  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def holds(prop: T.Any) -> bool:  #29 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckResult(prop)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #29 (line in Coconut source)


def test_dlist() -> None:  #32 (line in Coconut source)
    xs = D.fromList([1, 2, 3])  #33 (line in Coconut source)
    assert (  #34 (line in Coconut source)
        D.toList(D.cons(0, D.snoc(xs, 4)))  #35 (line in Coconut source)
        == [0, 1, 2, 3, 4]  #36 (line in Coconut source)
        == toList(D.cons(0, D.snoc(xs, 4))))  #37 (line in Coconut source)
    assert D.toList((mappend)((mappend)(xs, D.empty), xs)) == [1, 2, 3] * 2  #39 (line in Coconut source)
    assert D.toList(mconcat([D.singleton(i) for i in range(5)])) == list(range(5))  #40 (line in Coconut source)
    assert D.toList(D.concat([])) == [] and D.toList((mappend)(mempty, xs)) == [1, 2, 3]  #41 (line in Coconut source)
    assert (D.head(xs), D.tail(xs), D.apply(xs, [9,])) == (1, [2, 3], [1, 2, 3, 9])  #42 (line in Coconut source)
    assert D.toList(D.replicate(3, "a")) == ["a",] * 3  #43 (line in Coconut source)
    assert D.unfoldr(lambda n: Just((n, n - 1)) if n else nothing, 3) == D.fromList([3, 2, 1])  #44 (line in Coconut source)
    assert D.foldr((_coconut_minus), 0, xs) == 2 == foldr((_coconut_minus), 0, xs)  #45 (line in Coconut source)
    assert D.intercalate(D.fromList([0, 0]), [xs, D.singleton(7), xs]) == D.fromList(  #46 (line in Coconut source)
        [1, 2, 3, 0, 0, 7, 0, 0, 1, 2, 3])  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dlist)  #32 (line in Coconut source)


def test_dlist_instances() -> None:  #51 (line in Coconut source)
    xs = D.fromList([1, 2, 3])  #52 (line in Coconut source)
    assert show(xs) == "fromList [1,2,3]" and show(Just(xs)) == "Just (fromList [1,2,3])"  #53 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), xs) == D.fromList([2, 3, 4]) == D.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), xs)  #54 (line in Coconut source)
    assert D.toList((bind)(xs, (lambda x: D.replicate(x, x)))) == [1, 2, 2, 3, 3, 3]  #55 (line in Coconut source)
    assert traverse(lambda x: Just(x * 2) if x else nothing, xs) == Just(  #56 (line in Coconut source)
        D.fromList([2, 4, 6]))  #57 (line in Coconut source)
    assert xs < D.fromList([1, 3]) and not D.empty and xs  #59 (line in Coconut source)
    assert len({xs, D.cons(1, D.fromList([2, 3]))}) == 1  #60 (line in Coconut source)
    # however long it is, and whichever way it's nested
    assert D.toList(reduce(D.snoc, range(50000), D.empty)) == list(range(50000))  #62 (line in Coconut source)
    assert (  #63 (line in Coconut source)
        D.toList(reduce(lambda acc, x: D.cons(x, acc), range(50000), D.empty))  #64 (line in Coconut source)
        == list(range(50000))[::-1])  #65 (line in Coconut source)
    out: T.Any = execWriter(mapM_(lambda x: tell(D.singleton(x)), range(1000)))  #67 (line in Coconut source)
    assert D.toList(out) == list(range(1000))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dlist_instances)  #51 (line in Coconut source)


def test_ordered_sets_and_bags() -> None:  #71 (line in Coconut source)
    cases = [  #72 (line in Coconut source)
        (O.isect, [3, 4], [1, 2, 2]),  #73 (line in Coconut source)
        (O.union, [1, 2, 3, 4, 5, 6], [1, 1, 1, 2, 2, 2]),  #74 (line in Coconut source)
        (O.minus, [1, 2], [2,]),  #75 (line in Coconut source)
        (O.minus_, [1, 2], []),  #76 (line in Coconut source)
        (O.xunion, [1, 2, 5, 6], [1, 1, 2]),  #77 (line in Coconut source)
        (O.merge, [1, 2, 3, 3, 4, 4, 5, 6], [1, 1, 1, 1, 2, 2, 2, 2, 2])]  #78 (line in Coconut source)
    assert [list(func([1, 2, 3, 4], [3, 4, 5, 6])) for func, _, _ in cases] == [  #80 (line in Coconut source)
        sets for _, sets, _ in cases]  #81 (line in Coconut source)
    assert [list(func([1, 2, 2, 2], [1, 1, 1, 2, 2])) for func, _, _ in cases if func is not O.isect] == [  #83 (line in Coconut source)
        bags for func, _, bags in cases if func is not O.isect]  #84 (line in Coconut source)
    assert list(O.isect([1, 2, 2, 2], [1, 1, 1, 2, 2])) == [1, 2, 2]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ordered_sets_and_bags)  #71 (line in Coconut source)


def test_ordered_against_counters() -> None:  #89 (line in Coconut source)
    def agree(xs: T.List[int], ys: T.List[int]) -> bool:  #90 (line in Coconut source)
        a, b = sorted(xs), sorted(ys)  #91 (line in Coconut source)
        c, d = Counter(xs), Counter(ys)  #92 (line in Coconut source)
        return (  #93 (line in Coconut source)
            list(O.isect(a, b)) == sorted((c & d).elements())  #94 (line in Coconut source)
            and list(O.union(a, b)) == sorted((c | d).elements())  #95 (line in Coconut source)
            and list(O.minus(a, b)) == sorted((c - d).elements())  #96 (line in Coconut source)
            and list(O.merge(a, b)) == sorted(xs + ys)  #97 (line in Coconut source)
            and list(O.xunion(a, b)) == sorted(((c - d) + (d - c)).elements())  #98 (line in Coconut source)
            and O.subset(a, b) == (not c - d)  #99 (line in Coconut source)
            and O.nubSort(xs) == sorted(set(xs)) == list(O.nub(a)))  #100 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(agree, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #90 (line in Coconut source)


    def all_agree(xss: T.List[T.List[int]]) -> bool:  #103 (line in Coconut source)
        lists = sorted((sorted(xs) for xs in xss if xs))  #104 (line in Coconut source)
        most = reduce((_coconut.operator.or_), (Counter(xs) for xs in lists), Counter())  #105 (line in Coconut source)
        return (  #106 (line in Coconut source)
            list(O.mergeAll(lists)) == sorted(flatten(lists))  #107 (line in Coconut source)
            and list(O.unionAll(lists)) == sorted(most.elements()))  #108 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_agree, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #103 (line in Coconut source)


    assert holds(agree) and holds(all_agree)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ordered_against_counters)  #89 (line in Coconut source)


def test_ordered_infinite_lists() -> None:  #114 (line in Coconut source)
    evens, odds = count(0, 2), count(1, 2)  #115 (line in Coconut source)
    assert list(_coconut_iter_getitem(O.merge(evens, odds), _coconut.slice(None, 5))) == [0, 1, 2, 3, 4]  #116 (line in Coconut source)
    composites = O.unionAll((count(n * n, n) for n in count(2)))  #117 (line in Coconut source)
    primes = O.minus(count(2), composites)  #118 (line in Coconut source)
    assert list(_coconut_iter_getitem(primes, _coconut.slice(None, 10))) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]  #119 (line in Coconut source)
    # (they can be gone through again)
    assert list(_coconut_iter_getitem(primes, _coconut.slice(None, 3))) == [2, 3, 5]  #121 (line in Coconut source)
    assert list(_coconut_iter_getitem(O.mergeAll((count(n, 3) for n in count(1))), _coconut.slice(None, 6))) == [1, 2, 3, 4, 4, 5]  #122 (line in Coconut source)
    assert O.member(7, odds) and not O.member(8, odds) and O.has(evens, 8)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ordered_infinite_lists)  #114 (line in Coconut source)


def test_a_list_in_terms_of_itself() -> None:  #126 (line in Coconut source)
    # (Hamming's numbers, whose only factors are 2, 3, and 5)
    hamming: T.Any = reiterable(hammings(lambda: hamming))  #128 (line in Coconut source)
    assert list(_coconut_iter_getitem(hamming, _coconut.slice(None, 12))) == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_list_in_terms_of_itself)  #126 (line in Coconut source)


def hammings(again: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #132 (line in Coconut source)
    yield 1  #133 (line in Coconut source)
    yield from O.unionAll([map((_coconut_complex_partial(_coconut.operator.mul, {1: k}, 2, ())), again()) for k in (2, 3, 5)])  #134 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hammings)  #132 (line in Coconut source)


def test_ordered_the_rest() -> None:  #137 (line in Coconut source)
    by_first = lambda a, b: compare(a[0], b[0])  #138 (line in Coconut source)
    assert O.insertBag(2, [1, 2, 3]) == [1, 2, 2, 3] and O.insertSet(2, [1, 2, 3]) == [  #139 (line in Coconut source)
        1, 2, 3]  #140 (line in Coconut source)
    assert O.insertSetBy(by_first, (2, "new"), [(1, "a"), (2, "b")]) == [  #142 (line in Coconut source)
        (1, "a"), (2, "new")]  #143 (line in Coconut source)
    assert O.insertBagBy(by_first, (2, "new"), [(1, "a"), (2, "b")]) == [  #145 (line in Coconut source)
        (1, "a"), (2, "new"), (2, "b")]  #146 (line in Coconut source)
    assert (  #148 (line in Coconut source)
        O.isSorted([1, 1, 2])  #149 (line in Coconut source)
        and not O.isSorted([2, 1])  #150 (line in Coconut source)
        and O.isSorted([])  #151 (line in Coconut source)
        and not O.isSortedBy((_coconut.operator.lt), [1, 1]))  #152 (line in Coconut source)
    assert list(O.nub([2, 0, 1, 3, 3])) == [2, 3]  #154 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        O.nubSortOn(lambda x: x % 3, [5, 1, 4, 3, 2]) == [3, 1, 5]  #156 (line in Coconut source)
        and O.sortOn_((_coconut_minus), [1, 3, 2]) == [3, 2, 1])  #157 (line in Coconut source)
    assert O.nubSortBy(lambda a, b: compare(b, a), [1, 2, 2]) == [2, 1]  #159 (line in Coconut source)
    assert O.foldt(lambda a, b: f"({a}{b})", "", "abcde") == "(((ab)(cd))e)"  #160 (line in Coconut source)
    assert O.foldt_((_coconut.operator.add), 0, []) == 0  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _coconut_lambda_0(a: T.Any, b: T.Any):  #162 (line in Coconut source)
        return _coconut_tail_call_of(compare)(len(a), b)  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #162 (line in Coconut source)



    assert O.memberBy((_coconut_lambda_0), "ab", T.cast(T.Any, [1, 2])) and O.hasBy(  #162 (line in Coconut source)
        compare, [1, 2], 1)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ordered_the_rest)  #137 (line in Coconut source)
