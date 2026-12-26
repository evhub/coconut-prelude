#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6179f22d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_queues.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Heap and Data.OrdPSQ."""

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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude import traverse  #6 (line in Coconut source)
from prelude import toList  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
import prelude.Data.Heap as H  #7 (line in Coconut source)
from prelude.Data.Heap import Heap  #8 (line in Coconut source)
from prelude.Data.Heap import Entry  #8 (line in Coconut source)
from prelude.Data.HashPSQ import HashPSQ  #9 (line in Coconut source)
import prelude.Data.OrdPSQ as Q  #10 (line in Coconut source)
from prelude.tests.helpers import raised  #11 (line in Coconut source)


def test_heap() -> None:  #14 (line in Coconut source)
    heap = H.fromList([5, 3, 8])  #15 (line in Coconut source)
    assert (H.minimum(heap), list(heap), len(heap), H.size(H.empty), H.null(heap)) == (  #16 (line in Coconut source)
        3, [3, 5, 8], 3, 0, False)  #17 (line in Coconut source)
    assert H.uncons(H.insert(1, heap)) == Just((1, heap))  #19 (line in Coconut source)
    assert (H.uncons(H.empty), H.deleteMin(H.empty), H.adjustMin(_coconut_partial((_coconut.operator.add), 10), heap)) == (  #20 (line in Coconut source)
        nothing, H.empty, H.fromList([5, 8, 13]))  #21 (line in Coconut source)
    assert (H.union(heap, heap), (_coconut_op_U3c_U3e)(heap, heap), (sorted)(H.toUnsortedList(heap))) == (  #23 (line in Coconut source)
        H.fromList([3, 3, 5, 5, 8, 8]), H.fromList([3, 3, 5, 5, 8, 8]), [3, 5, 8])  #24 (line in Coconut source)
    assert raised(lambda: H.minimum(H.empty)) is not None  #26 (line in Coconut source)
    assert (repr(heap), show(Just(heap)), hash(heap) == hash(H.fromList([8, 5, 3])), heap == H.empty) == (  #27 (line in Coconut source)
        "fromList([3, 5, 8])", "Just (fromList [3,5,8])", True, False)  #28 (line in Coconut source)
    names = [  #30 (line in Coconut source)
        entry.payload  #31 (line in Coconut source)
        for entry in H.fromList([Entry(2, "World"), Entry(1, "Hello"), Entry(3, "!")])]  #32 (line in Coconut source)
    assert (names, fmap(len, Entry(1, "ab"))) == (["Hello", "World", "!"], Entry(1, 2))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heap)  #14 (line in Coconut source)


def test_heap_transformations() -> None:  #37 (line in Coconut source)
    heap = H.fromList([3, 5, 7, 12, 13, 16])  #38 (line in Coconut source)
    assert (H.map((_coconut_minus), heap), H.mapMonotonic((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), H.fromList([1, 2]))) == (  #39 (line in Coconut source)
        H.fromList([-3, -5, -7, -12, -13, -16]), H.fromList([2, 4]))  #40 (line in Coconut source)
    assert list(H.map((_coconut_minus), heap)) == [-16, -13, -12, -7, -5, -3]  #42 (line in Coconut source)
    assert H.break_(lambda x: x % 4 == 0, heap) == (  #43 (line in Coconut source)
        H.fromList([3, 5, 7]), H.fromList([12, 13, 16]))  #44 (line in Coconut source)
    assert (H.takeWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 6}, 2, ())), heap), H.dropWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 6}, 2, ())), heap), H.take(2, heap), H.drop(5, heap)) == (  #46 (line in Coconut source)
        H.fromList([3, 5]),  #47 (line in Coconut source)
        H.fromList([7, 12, 13, 16]),  #48 (line in Coconut source)
        H.fromList([3, 5]),  #49 (line in Coconut source)
        H.fromList([16,]))  #50 (line in Coconut source)
    assert H.split("h", H.fromList("hello")) == (  #52 (line in Coconut source)
        H.fromList("e"), H.fromList("h"), H.fromList("llo"))  #53 (line in Coconut source)
    assert (H.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), heap), H.partition((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), H.fromList([1, 6]))) == (  #55 (line in Coconut source)
        H.fromList([7, 12, 13, 16]), (H.fromList([6,]), H.fromList([1,])))  #56 (line in Coconut source)
    assert [list(same) for same in H.group(H.fromList("hello"))] == [  #58 (line in Coconut source)
        ["e",], ["h",], ["l", "l"], ["o",]]  #59 (line in Coconut source)
    assert (H.nub(H.fromList("hello")), H.replicate("a", 3)) == (  #61 (line in Coconut source)
        H.fromList("helo"), H.fromList("aaa"))  #62 (line in Coconut source)
    assert (H.intersect(H.fromList([1, 2, 2, 3]), H.fromList([2, 3, 4])), H.sort([2, 1])) == (  #64 (line in Coconut source)
        H.fromList([2, 3]), [1, 2])  #65 (line in Coconut source)
    assert (H.traverse(lambda x: Just(-x), heap), H.concatMap(lambda x: H.replicate(x, x), H.fromList([1, 2]))) == (  #67 (line in Coconut source)
        Just(H.map((_coconut_minus), heap)), H.fromList([1, 2, 2]))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heap_transformations)  #37 (line in Coconut source)


def test_big_heap() -> None:  #72 (line in Coconut source)
    xs = random.Random(0).sample(range(10**6), 20000)  #73 (line in Coconut source)
    assert list(H.fromList(xs)) == sorted(xs)  #74 (line in Coconut source)
    assert (  #75 (line in Coconut source)
        list(reduce(lambda heap, x: H.insert(x, heap), xs, T.cast(Heap[int], H.empty)))  #76 (line in Coconut source)
        == sorted(xs))  #77 (line in Coconut source)
    assert len(H.intersect(H.fromList(range(20000)), H.fromList([19999,]))) == 1  #79 (line in Coconut source)
    assert sorted(H.toUnsortedList(H.fromList(xs))) == sorted(xs)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_big_heap)  #72 (line in Coconut source)


def test_psq() -> None:  #83 (line in Coconut source)
    queue = Q.fromList([("ada", 3, "x"), ("alan", 1, "y"), ("kurt", 2, "z")])  #84 (line in Coconut source)
    assert (Q.findMin(queue), Q.lookup("ada", queue), Q.lookup("z", queue)) == (  #85 (line in Coconut source)
        Just(("alan", 1, "y")), Just((3, "x")), nothing)  #86 (line in Coconut source)
    assert (Q.findMin(Q.insert("ada", 0, "w", queue)), Q.size(Q.insert("ada", 0, "w", queue))) == (  #88 (line in Coconut source)
        Just(("ada", 0, "w")), 3)  #89 (line in Coconut source)
    assert (Q.member("ada", queue), Q.null(queue), Q.findMin(Q.empty), Q.keys(queue)) == (  #91 (line in Coconut source)
        True, False, nothing, ["ada", "alan", "kurt"])  #92 (line in Coconut source)
    assert Q.minView(queue) == Just(("alan", 1, "y", Q.delete("alan", queue)))  #94 (line in Coconut source)
    assert Q.atMostView(2, queue) == (  #95 (line in Coconut source)
        [("alan", 1, "y"), ("kurt", 2, "z")], Q.singleton("ada", 3, "x"))  #96 (line in Coconut source)
    assert Q.atMostView(0, queue) == ([], queue)  #98 (line in Coconut source)
    assert (Q.insertView("ada", 5, "w", queue)[0], Q.deleteView("no", queue), Q.deleteView("ada", queue)) == (  #99 (line in Coconut source)
        Just((3, "x")), nothing, Just((3, "x", Q.delete("ada", queue))))  #100 (line in Coconut source)
    assert Q.alter(lambda m: (m, nothing), "ada", queue) == (  #102 (line in Coconut source)
        Just((3, "x")), Q.delete("ada", queue))  #103 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        (Q.lookup)("bob", Q.alter(lambda m: (1, Just((9, "new"))), "bob", queue)[1])  #106 (line in Coconut source)
        == Just((9, "new")))  #107 (line in Coconut source)
    assert (Q.keys)(Q.alterMin(lambda m: (0, Just(("zed", 7, "q"))), queue)[1]) == [  #109 (line in Coconut source)
        "ada", "kurt", "zed"]  #110 (line in Coconut source)
    assert ((toList)(Q.map(lambda k, p, v: k[0] + v, queue)), (toList)(fmap(str.upper, queue))) == (  #112 (line in Coconut source)
        ["ax", "ay", "kz"], ["X", "Y", "Z"])  #113 (line in Coconut source)
    assert traverse(lambda v: Just(v * 2), queue) == Just(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), queue))  #115 (line in Coconut source)
    assert (Q.findMin)(Q.unsafeMapMonotonic(lambda _, p, v: (-p, v), queue)) == Just(  #116 (line in Coconut source)
        ("ada", -3, "x"))  #117 (line in Coconut source)
    assert (Q.fold_(lambda _, p, _v, acc: p + acc, 0, queue), show(Q.singleton(1, 2, 3)), HashPSQ is Q.OrdPSQ) == (  #119 (line in Coconut source)
        6, "fromList [(1,2,3)]", True)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_psq)  #83 (line in Coconut source)


def test_psq_against_a_dict() -> None:  #124 (line in Coconut source)
    rng = random.Random(1)  #125 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[T.Dict[int, int], T.Any]), _: int) -> (_coconut.typing.Tuple[T.Dict[int, int], T.Any]):  #127 (line in Coconut source)
        model, queue = state  #128 (line in Coconut source)
        key, priority = rng.randrange(200), rng.randrange(50)  #129 (line in Coconut source)
        if rng.random() < 0.4:  #130 (line in Coconut source)
            return ({k: p for k, p in model.items() if k != key}, Q.delete(key, queue))  #131 (line in Coconut source)
        return ({**model, key: priority}, Q.insert(key, priority, None, queue))  #132 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "int": lambda: int})  #127 (line in Coconut source)


    states = (list)(scan(step, range(3000), ({}, Q.empty)))  #134 (line in Coconut source)
    assert all((Q.valid(queue) for _, queue in states[::50]))  #135 (line in Coconut source)
    assert all(  #136 (line in Coconut source)
        ([(k, p) for k, p, _ in queue] == sorted(model.items())  #137 (line in Coconut source)
        and fmap((_coconut.operator.itemgetter((_coconut.slice(None, 2)))), Q.findMin(queue)) == (  #138 (line in Coconut source)
            Just(min(model.items(), key=lambda item: item[::-1])) if model else nothing)  #139 (line in Coconut source)
        for model, queue in states[::20]))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_psq_against_a_dict)  #124 (line in Coconut source)
