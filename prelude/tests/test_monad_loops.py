#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde9327e1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_monad_loops.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Extra and Control.Monad.Loops."""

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

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import compare  #5 (line in Coconut source)
from prelude import fmap  #5 (line in Coconut source)
from prelude.Control.Monad.Extra import loop  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whileM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whileJustM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import untilJustM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whenJust  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whenJustM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import pureIf  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whenMaybe  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whenMaybeM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import maybeM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import fromMaybeM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import eitherM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import guarded  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import guardedA  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import whenM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import unlessM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import notM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import orM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import andM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import findM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import firstJustM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import partitionM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import concatMapM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import mconcatMapM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import mapMaybeM  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import fold1M  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import replicateM_  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import _coconut_op_U7c_U7c_U5e  #6 (line in Coconut source)
from prelude.Control.Monad.Extra import _coconut_op_U26_U26_U5e  #6 (line in Coconut source)
import prelude.Control.Monad.Loops as L  #40 (line in Coconut source)
from prelude.Control.Monad.State import State  #41 (line in Coconut source)
from prelude.Control.Monad.State import state  #41 (line in Coconut source)
from prelude.Control.Monad.State import runState  #41 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #41 (line in Coconut source)
from prelude.Control.Monad.State import execState  #41 (line in Coconut source)
from prelude.Control.Monad.State import modify  #41 (line in Coconut source)
from prelude.Control.Monad.State import get  #41 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #50 (line in Coconut source)


tick: State = state(lambda n: (n, n + 1))  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


def test_loop() -> None:  #56 (line in Coconut source)
    assert loop(lambda n: Left(n - 1) if n > 0 else Right("done"), 10**4) == "done"  #57 (line in Coconut source)
    count_down = lambda n: Left(n - 1) if n > 0 else Right("done")  #58 (line in Coconut source)
    n = 20000  #59 (line in Coconut source)
    assert loopM(_coconut_base_compose(count_down, (Just, 0, False)), n) == Just("done")  #60 (line in Coconut source)
    assert loopM(_coconut_base_compose(count_down, (Identity, 0, False)), n) == Identity("done")  #61 (line in Coconut source)
    assert loopM(_coconut_base_compose(count_down, (Right, 0, False)), n) == Right("done")  #62 (line in Coconut source)
    assert loopM(lambda n: Left("bad") if n == 5 else Right(Left(n + 1)), 0) == Left("bad")  #63 (line in Coconut source)
    assert unIO(loopM(lambda n: IO(lambda: count_down(n)), n)) == "done"  #64 (line in Coconut source)
    assert runState(loopM(lambda k: (fmap)(lambda _: count_down(k), tick), n), 0) == (  #65 (line in Coconut source)
        "done", n + 1)  #66 (line in Coconut source)
    assert loopM(lambda n: [Right(n),] if n >= 2 else [Left(n + 1), Right(-n)], 0) == [  #68 (line in Coconut source)
        2, -1, 0]  #69 (line in Coconut source)
    assert (  #71 (line in Coconut source)
        unIO(  #72 (line in Coconut source)
            ((lambda m: (then_)(IO(lambda: 0), m)))((fmap)(ident, loopM(_coconut_base_compose(count_down, (pure, 0, False)), 5))))  #73 (line in Coconut source)
        == "done")  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loop)  #56 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def then_(m: T.Any, m2: T.Any) -> T.Any:  #79 (line in Coconut source)
    return _coconut_tail_call_of(((lambda mm: IO(lambda: unIO(unIO(mm))))))(  #82 (line in Coconut source)
        (fmap)(const(m2), m))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(then_)  #79 (line in Coconut source)


def test_state_loops() -> None:  #86 (line in Coconut source)
    below = lambda n: (fmap)((_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ())), tick)  #87 (line in Coconut source)
    assert runState(whileM(below(5)), 0) == ((), 6)  #88 (line in Coconut source)
    assert (  #89 (line in Coconut source)
        runState(whileJustM((fmap)(lambda n: Just([n,]) if n < 3 else nothing, tick)), 0)  #90 (line in Coconut source)
        == ([0, 1, 2], 4))  #91 (line in Coconut source)
    assert (  #93 (line in Coconut source)
        evalState(untilJustM((fmap)(lambda n: Just(n) if n > 6 else nothing, tick)), 0) == 7)  #94 (line in Coconut source)
    assert runState(L.whileM((fmap)((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), get), tick), 0) == ([0, 1, 2], 3)  #96 (line in Coconut source)
    assert execState(L.whileM_((fmap)((_coconut_complex_partial(_coconut.operator.lt, {1: 30000}, 2, ())), get), tick), 0) == 30000  #97 (line in Coconut source)
    assert runState(L.untilM(tick, (fmap)((_coconut_complex_partial(_coconut.operator.ge, {1: 3}, 2, ())), get)), 0) == ([0, 1, 2], 3)  #98 (line in Coconut source)
    assert runState(L.untilM_(tick, (fmap)((_coconut_complex_partial(_coconut.operator.ge, {1: 3}, 2, ())), get)), 5) == ((), 6)  #99 (line in Coconut source)
    assert runState(L.iterateWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), tick), 0) == (3, 4)  #100 (line in Coconut source)
    assert L.iterateUntilM((_coconut_complex_partial(_coconut.operator.gt, {1: 100}, 2, ())), lambda x: Just(x * 2), 1) == Just(128)  #101 (line in Coconut source)
    assert L.iterateM_(lambda x: Left(x) if x > 5 else Right(x + 1), 0) == Left(6)  #102 (line in Coconut source)
    ticks = (fmap)(lambda n: Just(n) if n < 3 else nothing, tick)  #103 (line in Coconut source)
    assert (  #104 (line in Coconut source)
        runState(L.whileJust(ticks, lambda n: (fmap)(const(n * 10), modify((_coconut_complex_partial(_coconut.operator.add, {1: 0}, 2, ()))))), 0)  #105 (line in Coconut source)
        == ([0, 10, 20], 4))  #106 (line in Coconut source)
    assert runState(L.whileJust_(ticks, lambda _: tick), 0) == ((), 5)  #108 (line in Coconut source)
    assert (runState(L.unfoldM(ticks), 0), runState(L.unfoldM_(ticks), 0)) == (  #109 (line in Coconut source)
        ([0, 1, 2], 4), ((), 4))  #110 (line in Coconut source)
    assert (  #112 (line in Coconut source)
        evalState(L.untilJust((fmap)(lambda n: Just(n) if n > 2 else nothing, tick)), 0) == 3)  #113 (line in Coconut source)
    assert evalState(L.unfoldWhileM((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ())), tick), 0) == [0, 1]  #115 (line in Coconut source)
    assert L.unfoldrM(lambda n: Just(Just((n, n - 1)) if n else nothing), 3) == Just(  #116 (line in Coconut source)
        [3, 2, 1])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state_loops)  #86 (line in Coconut source)


def test_conditions() -> None:  #121 (line in Coconut source)
    assert (whenJust(Just(1), lambda x: [x,]), whenJustM([Just(1), nothing], lambda x: [x,])) == ([1,]  #122 (line in Coconut source)
        , [1, ()])  #123 (line in Coconut source)
    assert (((lambda m: [2,] if m == pure(2) else []))((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pureIf(True, 1))), whenMaybe(True, [1,])) == ([2,]  #125 (line in Coconut source)
        , [Just(1),])  #126 (line in Coconut source)
    assert whenMaybeM([True, False], [1, 2]) == [Just(1), Just(2), nothing]  #128 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        (maybeM([0,], lambda x: [x,], [Just(1), nothing]), fromMaybeM([0,], [Just(1), nothing]))  #130 (line in Coconut source)
        == ([1, 0], [1, 0]))  #131 (line in Coconut source)
    assert eitherM(lambda x: [x,], lambda x: [-x,], [Left(1), Right(2)]) == [1, -2]  #133 (line in Coconut source)
    assert [n for n in (1, 5) if guarded((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), n) == pure(n)] == [5,]  #134 (line in Coconut source)
    assert guardedA(lambda x: [x > 2,], 5) == [pure(5),]  #135 (line in Coconut source)
    assert (whenM([True,], [5,]), unlessM([True,], [5,]), notM([True, False])) == (  #136 (line in Coconut source)
        [5,], [(),], [False, True])  #137 (line in Coconut source)
    assert (((_coconut_op_U7c_U7c_U5e)(Just(True), nothing)), ((_coconut_op_U7c_U7c_U5e)(Just(False), nothing)), ((_coconut_op_U26_U26_U5e)(Just(False), nothing))) == (  #139 (line in Coconut source)
        Just(True), nothing, Just(False))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conditions)  #121 (line in Coconut source)


def test_lists() -> None:  #144 (line in Coconut source)
    even = lambda x: (fmap)(const(x % 2 == 0), tick)  #145 (line in Coconut source)
    assert runState(anyM(even, [1, 2, 3, 4]), 0) == (True, 2)  #146 (line in Coconut source)
    assert runState(allM(even, [2, 3, 4]), 0) == (False, 2)  #147 (line in Coconut source)
    assert (runState(anyM(even, [1,]), 0), runState(allM(even, [2,]), 0)) == (  #148 (line in Coconut source)
        (False, 1), (True, 1))  #149 (line in Coconut source)
    assert (orM([Just(False), Just(True), nothing]), andM([Just(True), nothing])) == (  #151 (line in Coconut source)
        Just(True), nothing)  #152 (line in Coconut source)
    assert runState(findM(even, [1, 2, 3]), 0) == (Just(2), 2)  #154 (line in Coconut source)
    assert firstJustM(lambda x: [Just(x * 10) if x > 1 else nothing,], [1, 2, 3]) == [Just(20),]  #155 (line in Coconut source)
    assert partitionM(lambda x: Just(x > 1), [1, 2, 3, 0]) == Just(([2, 3], [1, 0]))  #156 (line in Coconut source)
    assert concatMapM(lambda x: Just([x, x]), [1, 2]) == Just([1, 1, 2, 2])  #157 (line in Coconut source)
    assert mconcatMapM(lambda x: Just(str(x)), [1, 2]) == Just("12")  #158 (line in Coconut source)
    assert mapMaybeM(lambda x: Just(Just(x) if x > 1 else nothing), [1, 2, 3]) == Just([2, 3])  #159 (line in Coconut source)
    assert fold1M(lambda x, y: Just(x - y), [5, 2, 1]) == Just(2)  #160 (line in Coconut source)
    assert unIO(allM(lambda x: IO(lambda: x >= 0), range(20000)))  #161 (line in Coconut source)
    assert execState(replicateM_(3, tick), 0) == 3  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #144 (line in Coconut source)


def test_monad_loops_lists() -> None:  #165 (line in Coconut source)
    assert L.concatM([lambda x: [x, x + 1], lambda x: [x * 2,]])(1) == [2, 4]  #166 (line in Coconut source)
    assert (L.anyPM([lambda x: Just(x > 5), lambda x: Just(x < 2)], 1), L.allPM([lambda x: Just(x > 5),], 1)) == (  #167 (line in Coconut source)
        Just(True), Just(False))  #168 (line in Coconut source)
    small = lambda x: Just(x < 3)  #170 (line in Coconut source)
    assert L.takeWhileM(small, [1, 2, 3, 1]) == Just([1, 2])  #171 (line in Coconut source)
    assert L.dropWhileM(small, [1, 2, 3, 1]) == Just([3, 1])  #172 (line in Coconut source)
    assert (L.dropWhileM(small, [1,]), L.trimM(small, [1, 3, 1, 4, 2])) == (  #173 (line in Coconut source)
        Just([]), Just([3, 1, 4]))  #174 (line in Coconut source)
    size = lambda x: Just(len(x))  #176 (line in Coconut source)
    words = ["bb", "a", "ccc", "c", "ddd"]  #177 (line in Coconut source)
    assert (L.minimaOnM(size, words), L.maximaOnM(size, words)) == (  #178 (line in Coconut source)
        Just(["a", "c"]), Just(["ccc", "ddd"]))  #179 (line in Coconut source)
    assert (L.minimumOnM(size, words), L.maximumOnM(size, words), L.minimumOnM(size, [])) == (  #181 (line in Coconut source)
        Just(Just("a")), Just(Just("ccc")), pure(nothing))  #182 (line in Coconut source)
    assert (L.minimumByM(_coconut_base_compose(compare, (Just, 0, False)), [2, 1]), L.maximumByM(_coconut_base_compose(compare, (Just, 0, False)), [2, 1])) == (  #184 (line in Coconut source)
        Just(Just(1)), Just(Just(2)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monad_loops_lists)  #165 (line in Coconut source)


def test_concurrent() -> None:  #189 (line in Coconut source)
    results = unIO(L.forkMapM(lambda x: IO(lambda: 6 // x), [1, 0, 2]))  #190 (line in Coconut source)
    assert (results[0], results[2], (isinstance)(results[1].x, ZeroDivisionError)) == (  #191 (line in Coconut source)
        Right(6), Right(3), True)  #192 (line in Coconut source)
    assert unIO(L.forkMapM_(lambda x: IO(lambda: x), [1, 2])) == [nothing, nothing]  #194 (line in Coconut source)
    ready = iter([False, True])  #195 (line in Coconut source)
    assert unIO(L.waitFor(IO(lambda: next(ready)))) == ()  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrent)  #189 (line in Coconut source)
