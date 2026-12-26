#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x604dd7c5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_vector_algorithms.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Vector.Algorithms."""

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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Data.Vector.Algorithms.Common as Common  #8 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Heap as Heap  #9 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Insertion as Insertion  #10 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Intro as Intro  #11 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Merge as Merge  #12 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Optimal as Optimal  #13 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Radix as Radix  #14 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Search as Search  #15 (line in Coconut source)
import prelude.Data.Vector.Algorithms.Tim as Tim  #16 (line in Coconut source)
from prelude import compare  #17 (line in Coconut source)
from prelude import unIO  #17 (line in Coconut source)
from prelude.Data.Ord import comparing  #18 (line in Coconut source)
from prelude.Data.Vector import modify  #19 (line in Coconut source)
from prelude.Data.Vector.Algorithms import nub  #20 (line in Coconut source)
from prelude.Data.Vector.Algorithms import nubBy  #20 (line in Coconut source)
from prelude.Data.Vector.Mutable import slice  #21 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #21 (line in Coconut source)
from prelude.Data.Vector.Mutable import thaw  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)


xs = (3, 1, 4, 1, 5, 9, 2, 6, 5, 3)  #25 (line in Coconut source)
down = lambda x, y: compare(y, x)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def frozen(mv: T.Any) -> T.Any:  #29 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(freeze(mv))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frozen)  #29 (line in Coconut source)


@pytest.mark.parametrize("module", [Intro, Merge, Heap, Tim, Insertion])  #32 (line in Coconut source)
def test_sorting(module: T.Any) -> None:  #33 (line in Coconut source)
    assert modify(module.sort, xs) == tuple(sorted(xs))  #34 (line in Coconut source)
    assert modify(_coconut_partial(module.sortBy, down), xs) == tuple(sorted(xs)[::-1])  #35 (line in Coconut source)
    mv = unIO(thaw(xs))  #36 (line in Coconut source)
    assert frozen(unIO(module.sortUniq(mv))) == tuple(sorted(set(xs)))  #37 (line in Coconut source)
    assert frozen(unIO(module.sortUniqBy(comparing((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ()))), unIO(thaw(xs))))) == (3, 1, 5)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sorting)  #32 (line in Coconut source)


def test_ranges() -> None:  #41 (line in Coconut source)
    assert modify(_coconut_complex_partial(Intro.sortByBounds, {0: compare, 2: 1, 3: 5}, 4, ()), xs) == (  #42 (line in Coconut source)
        3, 1, 1, 4, 5, 9, 2, 6, 5, 3)  #43 (line in Coconut source)
    assert modify(_coconut_complex_partial(Insertion.sortByBounds_, {0: compare, 2: 1, 3: 3, 4: 5}, 5, ()), xs) == (  #45 (line in Coconut source)
        3, 1, 1, 4, 5, 9, 2, 6, 5, 3)  #46 (line in Coconut source)
    assert sorted(modify(_coconut_complex_partial(Intro.select, {1: 3}, 2, ()), xs)[:3]) == [1, 1, 2]  #48 (line in Coconut source)
    assert modify(_coconut_complex_partial(Intro.partialSort, {1: 3}, 2, ()), xs)[:3] == (1, 1, 2)  #49 (line in Coconut source)
    assert modify(_coconut_complex_partial(Intro.partialSortByBounds, {0: down, 2: 2, 3: 4, 4: 8}, 5, ()), xs)[4:6] == (9, 6)  #50 (line in Coconut source)
    assert "bounds" in str(  #51 (line in Coconut source)
        raised(lambda: modify(_coconut_complex_partial(Intro.sortByBounds, {0: compare, 2: 1, 3: 99}, 4, ()), xs)))  #52 (line in Coconut source)
    # a slice shares its elements with the whole
    mv = unIO(thaw(xs))  #55 (line in Coconut source)
    unIO(Intro.sort(slice(2, 4, mv)))  #56 (line in Coconut source)
    assert frozen(mv) == (3, 1, 1, 4, 5, 9, 2, 6, 5, 3)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges)  #41 (line in Coconut source)


def test_optimal() -> None:  #60 (line in Coconut source)
    assert modify(_coconut_complex_partial(Optimal.sort2ByOffset, {0: compare, 2: 0}, 3, ()), xs)[:2] == (1, 3)  #61 (line in Coconut source)
    assert modify(_coconut_complex_partial(Optimal.sort2ByIndex, {0: compare, 2: 5, 3: 0}, 4, ()), xs)[:6] == (9, 1, 4, 1, 5, 3)  #62 (line in Coconut source)
    assert modify(_coconut_complex_partial(Optimal.sort3ByOffset, {0: compare, 2: 5}, 3, ()), xs)[5:8] == (2, 6, 9)  #63 (line in Coconut source)
    assert modify(_coconut_complex_partial(Optimal.sort4ByIndex, {0: compare, 2: 0, 3: 1, 4: 2, 5: 3}, 6, ()), xs)[:4] == (1, 1, 3, 4)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_optimal)  #60 (line in Coconut source)


def test_radix() -> None:  #67 (line in Coconut source)
    rand = random.Random(1)  #68 (line in Coconut source)
    words = tuple((rand.randrange(2**32) for _ in range(200)))  #69 (line in Coconut source)
    assert modify(_coconut_lambda_partial(Radix.sortBy, 4, 256, lambda i, x: x >> 8 * i & 255), words) == tuple(  #70 (line in Coconut source)
        sorted(words))  #71 (line in Coconut source)
    # it's stable
    pairs = ((2, "a"), (1, "b"), (2, "c"), (1, "d"))  #74 (line in Coconut source)
    assert modify(_coconut_lambda_partial(Radix.sortBy, 1, 3, lambda _, x: x[0]), pairs) == (  #75 (line in Coconut source)
        (1, "b"), (1, "d"), (2, "a"), (2, "c"))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_radix)  #67 (line in Coconut source)


def is_heap(ys: _coconut.typing.Sequence[T.Any]) -> bool:  #80 (line in Coconut source)
    return all(  #80 (line in Coconut source)
        (ys[(i - 1) // 4] >= ys[i] for i in range(1, len(ys))))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_heap)  #80 (line in Coconut source)


@pytest.mark.parametrize("n", range(0, 40))  #85 (line in Coconut source)
def test_heap(n: int) -> None:  #86 (line in Coconut source)
    rand = random.Random(n)  #87 (line in Coconut source)
    ys = tuple((rand.randrange(30) for _ in range(n)))  #88 (line in Coconut source)
    # (with something on each side of it, that has to stay there)
    mv = unIO(thaw((99, *ys, -99, 99)))  #90 (line in Coconut source)
    unIO(Heap.heapify(compare, mv, 1, n + 1))  #91 (line in Coconut source)
    heap = frozen(mv)  #92 (line in Coconut source)
    assert (heap[0], heap[n + 1:]) == (99, (-99, 99))  #93 (line in Coconut source)
    assert is_heap(heap[1:n + 1]) and sorted(heap[1:n + 1]) == sorted(ys)  #94 (line in Coconut source)
    unIO(Heap.heapInsert(compare, mv, 1, n + 1, 15))  #95 (line in Coconut source)
    more = frozen(mv)[1:n + 2]  #96 (line in Coconut source)
    assert is_heap(more) and sorted(more) == sorted((*ys, 15))  #97 (line in Coconut source)
    unIO(Heap.pop(compare, mv, 1, n + 1))  #98 (line in Coconut source)
    assert frozen(mv)[n + 1] == max((*ys, 15)) and is_heap(frozen(mv)[1:n + 1])  #99 (line in Coconut source)
    unIO(Heap.sortHeap(compare, mv, 1, 1, n + 1))  #100 (line in Coconut source)
    assert frozen(mv)[1:n + 2] == tuple(sorted((*ys, 15)))  #101 (line in Coconut source)
    assert (frozen(mv)[0], frozen(mv)[-1]) == (99, 99)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heap)  #85 (line in Coconut source)


def test_heap_partly_sorted() -> None:  #105 (line in Coconut source)
    mv = unIO(thaw(xs))  #106 (line in Coconut source)
    unIO(Heap.heapify(compare, mv, 0, 10))  #107 (line in Coconut source)
    unIO(Heap.sortHeap(compare, mv, 0, 7, 10))  #108 (line in Coconut source)
    assert frozen(mv)[7:] == (5, 6, 9) and sorted(frozen(mv)) == sorted(xs)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heap_partly_sorted)  #105 (line in Coconut source)


def test_searching() -> None:  #112 (line in Coconut source)
    ys = (1, 3, 3, 3, 7)  #113 (line in Coconut source)
    mv = unIO(thaw(ys))  #114 (line in Coconut source)
    each = lambda search: [unIO(search(mv, x)) for x in (0, 1, 3, 5, 7, 8)]  #115 (line in Coconut source)
    assert each(Search.binarySearchL) == [0, 0, 1, 4, 4, 5]  #116 (line in Coconut source)
    assert each(Search.binarySearchR) == [0, 1, 4, 4, 5, 5]  #117 (line in Coconut source)
    assert unIO(Search.binarySearchLByBounds(compare, mv, 3, 2, 4)) == 2  #118 (line in Coconut source)
    assert unIO(Search.binarySearchRByBounds(compare, mv, 3, 0, 2)) == 2  #119 (line in Coconut source)
    assert "bounds" in str(  #120 (line in Coconut source)
        raised(lambda: unIO(Search.binarySearchPBounds(const(True), mv, 0, 6))))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_searching)  #112 (line in Coconut source)


@pytest.mark.parametrize("n", [0, 1, 2, 7, 33])  #125 (line in Coconut source)
def test_galloping(n: int) -> None:  #126 (line in Coconut source)
    mv = unIO(thaw(range(n)))  #127 (line in Coconut source)
    searches = [  #128 (line in Coconut source)
        Search.binarySearchP, Search.gallopingSearchLeftP, Search.gallopingSearchRightP]  #129 (line in Coconut source)
    assert all(  #131 (line in Coconut source)
        ([unIO(search((_coconut_complex_partial(_coconut.operator.ge, {1: k}, 2, ())), mv)) for k in range(n + 1)] == list(range(n + 1))  #132 (line in Coconut source)
        for search in searches))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_galloping)  #125 (line in Coconut source)


def test_nub() -> None:  #137 (line in Coconut source)
    assert nub(xs) == (3, 1, 4, 5, 9, 2, 6)  #138 (line in Coconut source)
    assert nubBy(comparing((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ()))), xs) == (3, 1, 5)  #139 (line in Coconut source)
    assert nub(()) == ()  #140 (line in Coconut source)
    mv = unIO(thaw((1, 1, 2, 2, 2, 3)))  #141 (line in Coconut source)
    assert frozen(unIO(Common.uniqueMutableBy(compare, mv))) == (1, 2, 3)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nub)  #137 (line in Coconut source)
