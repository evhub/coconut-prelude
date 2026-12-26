#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x957f81f4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_foldl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Foldl."""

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



import math  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import liftA2  #6 (line in Coconut source)
from prelude import compare  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude import mappend  #6 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.Control.Comonad import extract  #8 (line in Coconut source)
from prelude.Control.Comonad import duplicate  #8 (line in Coconut source)
import prelude.Control.Foldl as L  #9 (line in Coconut source)
from prelude.Control.Lens import _Just  #10 (line in Coconut source)
from prelude.Control.Lens import traversed  #10 (line in Coconut source)
from prelude.Control.Lens import _2  #10 (line in Coconut source)
from prelude.Control.Monad.State import modify  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #11 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #12 (line in Coconut source)
from prelude.Data.Monoid import Sum  #13 (line in Coconut source)
from prelude.Pipes import each  #14 (line in Coconut source)
import prelude.Pipes.Prelude as P  #15 (line in Coconut source)


def test_folds() -> None:  #18 (line in Coconut source)
    xs = [3, 1, 4, 1, 5]  #19 (line in Coconut source)
    results: T.Any = [  #20 (line in Coconut source)
        (L.sum, 14),  #21 (line in Coconut source)
        (L.product, 60),  #22 (line in Coconut source)
        (L.length, 5),  #23 (line in Coconut source)
        (L.null, False),  #24 (line in Coconut source)
        (L.mean, 2.8),  #25 (line in Coconut source)
        (L.head, Just(3)),  #26 (line in Coconut source)
        (L.last, Just(5)),  #27 (line in Coconut source)
        (L.lastDef(0), 5),  #28 (line in Coconut source)
        (L.lastN(2), [1, 5]),  #29 (line in Coconut source)
        (L.maximum, Just(5)),  #30 (line in Coconut source)
        (L.minimum, Just(1)),  #31 (line in Coconut source)
        (L.elem(4), True),  #32 (line in Coconut source)
        (L.notElem(4), False),  #33 (line in Coconut source)
        (L.find((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ()))), Just(4)),  #34 (line in Coconut source)
        (L.findIndex((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ()))), Just(2)),  #35 (line in Coconut source)
        (L.elemIndex(9), nothing),  #36 (line in Coconut source)
        (L.index(1), Just(1)),  #37 (line in Coconut source)
        (L.index(9), nothing),  #38 (line in Coconut source)
        (L.list, xs),  #39 (line in Coconut source)
        (L.revList, xs[::-1]),  #40 (line in Coconut source)
        (L.nub, [3, 1, 4, 5]),  #41 (line in Coconut source)
        (L.eqNub, [3, 1, 4, 5]),  #42 (line in Coconut source)
        (L.set, frozenset(xs)),  #43 (line in Coconut source)
        (L.vector, tuple(xs)),  #44 (line in Coconut source)
        (L.all((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), True),  #45 (line in Coconut source)
        (L.any((_coconut_complex_partial(_coconut.operator.gt, {1: 9}, 2, ()))), False),  #46 (line in Coconut source)
        (L.maximumBy(compare), Just(5)),  #47 (line in Coconut source)
        (L.minimumBy(compare), Just(1)),  #48 (line in Coconut source)
        (L.premap(str, L.mconcat), "31415"), (L.foldMap(Sum, ((lambda _coconut_obj: _coconut_obj.getSum) if TYPE_CHECKING else _coconut.operator.attrgetter("getSum"))), 14)]  #49 (line in Coconut source)
    assert [L.fold(f, xs) for f, _ in results] == [expected for _, expected in results]  #51 (line in Coconut source)
    some: T.Any = (L.sum, L.length, L.null, L.head, L.mean, L.variance, L.lastN(3))  #52 (line in Coconut source)
    assert [L.fold(f, []) for f in some] == [0, 0, True, nothing, 0, 0, []]  #53 (line in Coconut source)
    assert (L.fold(L.and_, [True, False]), L.fold(L.or_, [True, False])) == (False, True)  #54 (line in Coconut source)
    assert (L.fold(L.variance, [1, 2, 3, 4]), L.fold(L.std, [2, 4])) == (1.25, 1.0)  #55 (line in Coconut source)
    assert math.isclose(L.fold(L.variance, [10**9 + n for n in range(4)]), 1.25)  #56 (line in Coconut source)
    assert L.fold(L.eqNub, [[1,], [2,], [1,]]) == [[1,], [2,]]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #18 (line in Coconut source)


def test_applicative() -> None:  #60 (line in Coconut source)
    assert L.fold(L.sum / L.length, iter([1, 2, 3, 4])) == 2.5  #61 (line in Coconut source)
    assert L.fold(liftA2((_coconut_comma_op), L.minimum, L.maximum), [2, 1, 3]) == (Just(1), Just(3))  #62 (line in Coconut source)
    assert L.fold(2 * L.sum + 1 - L.length, [5, 5]) == 19  #63 (line in Coconut source)
    assert L.fold((fmap)(str, L.sum), [1, 2]) == "3"  #64 (line in Coconut source)
    assert L.fold((mappend)(L.list, L.revList), [1, 2]) == [1, 2, 2, 1]  #65 (line in Coconut source)
    assert L.fold((mappend)(L.premap(Sum, L.mconcat), mempty), [1, 2]) == Sum(3)  #66 (line in Coconut source)
    assert (extract(L.sum), L.fold(L.fold(duplicate(L.sum), [1, 2]), [3,])) == (0, 6)  #67 (line in Coconut source)
    assert L.fold(-L.sum, [1, 2]) == -3  #68 (line in Coconut source)
    n = 100000  #69 (line in Coconut source)
    assert L.fold(L.sum / L.length, range(n)) == (n - 1) / 2  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative)  #60 (line in Coconut source)


def test_keys() -> None:  #73 (line in Coconut source)
    pairs = [("a", 1), ("b", 2), ("b", 20), ("a", 10)]  #74 (line in Coconut source)
    assert L.fold(L.foldByKeyMap(L.sum), pairs) == {"a": 11, "b": 22}  #75 (line in Coconut source)
    assert L.fold(L.groupBy(len, L.list), ["a", "bb", "c"]) == {1: ["a", "c"], 2: ["bb",]}  #76 (line in Coconut source)
    assert (L.fold(L.map, pairs), L.fold(L.lookup("b"), pairs)) == (  #77 (line in Coconut source)
        {"a": 10, "b": 20}, Just(2))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #73 (line in Coconut source)


def test_scans() -> None:  #82 (line in Coconut source)
    assert list(L.scan(L.length, "abc")) == [0, 1, 2, 3]  #83 (line in Coconut source)
    assert (L.prescan(L.sum, [1, 2, 3]), L.postscan(L.sum, (1, 2, 3))) == (  #84 (line in Coconut source)
        [0, 1, 3], (1, 3, 6))  #85 (line in Coconut source)
    assert L.postscan(L.sum, {"a": 1, "b": 2}) == {"a": 1, "b": 3}  #87 (line in Coconut source)
    assert list(_coconut_iter_getitem(L.scan(L.sum, count(1)), _coconut.slice(None, 4))) == [0, 1, 3, 6]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scans)  #82 (line in Coconut source)


def test_changing_input() -> None:  #91 (line in Coconut source)
    assert L.fold(L.premap(len, L.sum), ["a", "bb"]) == 3  #92 (line in Coconut source)
    assert L.fold(L.prefilter((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), L.sum), range(11)) == 40  #93 (line in Coconut source)
    assert L.fold(L.predropWhile((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), L.sum), [10, 9, 5, 9]) == 14  #94 (line in Coconut source)
    assert (  #95 (line in Coconut source)
        (L.fold(L.drop(3, L.sum), [10, 20, 30, 1, 2, 3]), L.fold(L.drop(10, L.sum), [1,]))  #96 (line in Coconut source)
        == (6, 0))  #97 (line in Coconut source)
    assert (  #99 (line in Coconut source)
        L.fold(L.either(L.sum, L.mconcat), [Left(1), Right("a"), Left(2), Right("b")])  #100 (line in Coconut source)
        == (3, "ab"))  #101 (line in Coconut source)
    assert L.fold(L.nest(L.sum), [Just(1), Just(2)]) == Just(3)  #103 (line in Coconut source)
    assert (L.fold(L.nest(L.sum), [Just(1), nothing]), L.fold(L.nest(L.sum), [[1, 2], [10, 20]])) == (  #104 (line in Coconut source)
        nothing, [11, 21, 12, 22])  #105 (line in Coconut source)
    assert L.fold(L.handles(_Just, L.sum), [Just(1), nothing, Just(2)]) == 3  #107 (line in Coconut source)
    assert (  #108 (line in Coconut source)
        L.fold(  #109 (line in Coconut source)
            L.handles(_coconut_forward_compose(traversed, traversed), L.sum),  #110 (line in Coconut source)
            [[nothing, Just(2)], [Just(13), nothing]])  #111 (line in Coconut source)
        == 15)  #113 (line in Coconut source)
    assert L.fold(L.handles(L.filtered(lambda n: n % 2 == 0), L.sum), range(1, 11)) == 30  #115 (line in Coconut source)
    assert L.foldOver(_coconut_forward_compose(_2, traversed), L.list, [(1, "a"), (2, "b")]) == ["a", "b"]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_input)  #91 (line in Coconut source)


def test_foldM() -> None:  #119 (line in Coconut source)
    logged = []  #120 (line in Coconut source)
    log = lambda x: IO(lambda: logged.append(x))  # NOQA (recording the order of effects)  #121 (line in Coconut source)
    assert unIO(L.foldM(L.mapM_(log), [1, 2])) == ()  #122 (line in Coconut source)
    assert unIO(L.foldM(liftA2((_coconut_comma_op), L.generalize(L.sum), L.mapM_(log)), [3, 4])) == (  #123 (line in Coconut source)
        7, ())  #124 (line in Coconut source)
    assert logged == [1, 2, 3, 4]  #126 (line in Coconut source)
    halve = lambda x: Just(x // 2) if x % 2 == 0 else nothing  #127 (line in Coconut source)
    halves = L.premapM(halve, L.generalize(L.sum))  #128 (line in Coconut source)
    assert (L.foldM(halves, [2, 4]), L.foldM(halves, [2, 3])) == (Just(3), nothing)  #129 (line in Coconut source)
    assert L.foldM(L.postmapM(halve, L.generalize(L.sum)), [2, 4]) == Just(3)  #130 (line in Coconut source)
    assert L.foldM(L.prefilterM(lambda x: Just(x > 2), L.generalize(L.sum)), [2, 4]) == Just(  #131 (line in Coconut source)
        4)  #132 (line in Coconut source)
    assert L.foldM(L.sink(lambda x: Just([x,])), [1, 2]) == Just([1, 2])  #134 (line in Coconut source)
    assert L.foldM(L.dropM(1, L.sink(lambda x: Just([x,]))), [1, 2]) == Just([2,])  #135 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        L.foldM(  #137 (line in Coconut source)
            L.eitherM(L.sink(lambda x: Just([x,])), L.sink(lambda x: Just(x))),  #138 (line in Coconut source)
            [Left(1), Right("a")])  #139 (line in Coconut source)
        == Just(([1,], "a")))  #141 (line in Coconut source)
    assert L.fold(L.simplify(L.generalize(L.sum)), [1, 2]) == 3  #143 (line in Coconut source)
    assert L.fold(L.simplify(L.sink(lambda x: Identity([x,]))), [1, 2]) == [1, 2]  #144 (line in Coconut source)
    assert L.foldM(L.hoists(lambda m: [*m, *m], L.sink(lambda x: [[x,],])), [1,]) != nothing  #145 (line in Coconut source)
    assert L.foldOverM(traversed, L.sink(lambda x: Just([x,])), [1, 2]) == Just([1, 2])  #146 (line in Coconut source)
    assert (  #147 (line in Coconut source)
        L.foldM(L.handlesM(_Just, L.sink(lambda x: Just([x,]))), [Just(1), nothing])  #148 (line in Coconut source)
        == Just([1,]))  #149 (line in Coconut source)
    assert runState(L.foldM(L.mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), [1, 2, 3]), 0) == ((), 6)  #151 (line in Coconut source)
    assert unIO(evalStateT(L.foldM(L.lifts(L.mapM_(log)), [5,]), 0)) == ()  #152 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        unIO(  #154 (line in Coconut source)
            ((lambda f: L.foldM(f, [2,])))(  #156 (line in Coconut source)
            unIO(L.foldM(L.duplicateM(L.sink(lambda x: IO(lambda: [x,]))), [1,]))))  #155 (line in Coconut source)
        == [1, 2])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldM)  #119 (line in Coconut source)


def test_random() -> None:  #162 (line in Coconut source)
    assert unIO(L.foldM(L.random, [])) == nothing  #163 (line in Coconut source)
    assert all((unIO(L.foldM(L.random, "abc")).x in "abc" for _ in range(20)))  #164 (line in Coconut source)
    chosen = unIO(L.foldM(L.randomN(3), range(100)))  #165 (line in Coconut source)
    assert len(set(chosen.x)) == 3 and unIO(L.foldM(L.randomN(3), [1,])) == nothing  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random)  #162 (line in Coconut source)


def test_purely() -> None:  #169 (line in Coconut source)
    assert L.purely(lambda step, begin, done: done(reduce(step, [1, 2], begin)), L.sum) == 3  #170 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        L.purely_(lambda step, begin: reduce(step, [1, 2], begin), L.sum / L.length) == 1.5)  #172 (line in Coconut source)
    summed: T.Any = L.purely(  #174 (line in Coconut source)
        lambda step, begin, done: _coconut_partial(P.fold, step, begin, done), L.sum / L.length)  #175 (line in Coconut source)
    assert unIO(summed(each([1, 2, 3, 4]))) == 2.5  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_purely)  #169 (line in Coconut source)
